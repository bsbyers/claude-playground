"""Monthly counts of 'agentic' (+companions) across source types, 2022-01..2026-11.

Writes data/clean/lag_monthly.csv (source, source_type, lang, term, month, count).
Series that fail are skipped (reported on stderr). Cached via common.get.
Run: python3 -I scripts/pull_lag.py
"""
import calendar
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import requests  # noqa: E402
import pandas as pd  # noqa: E402
from common import get, MAILTO, CLEAN, UA  # noqa: E402

MONTHS = [f"{y}-{m:02d}" for y in range(2022, 2027) for m in range(1, 13) if (y, m) <= (2026, 11)]
rows, failed = [], {}


def bounds(mo):
    y, m = map(int, mo.split("-"))
    last = calendar.monthrange(y, m)[1]
    return y, m, last


def add(source, stype, lang, term, month, count):
    rows.append(dict(source=source, source_type=stype, lang=lang, term=term, month=month, count=count))


def run(name, fn):
    try:
        fn()
    except Exception as e:
        failed[name] = str(e)[:200]
        print(f"[SKIP] {name}: {e}", file=sys.stderr)


def hn():
    for tag, src in (("story", "hn_story"), ("comment", "hn_comment")):
        for mo in MONTHS:
            y, m, last = bounds(mo)
            a = int(datetime(y, m, 1, tzinfo=timezone.utc).timestamp())
            ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
            b = int(datetime(ny, nm, 1, tzinfo=timezone.utc).timestamp())
            d = get("lag_hn", "https://hn.algolia.com/api/v1/search",
                    {"query": '"agentic"', "tags": tag, "hitsPerPage": 0, "advancedSyntax": "true",
                     "typoTolerance": "false", "numericFilters": f"created_at_i>={a},created_at_i<{b}"},
                    min_interval=0.3)
            add(src, "tech forum", "en", "agentic", mo, d["nbHits"])


OA = [("en", "agentic", "agentic", ""),
      ("en", "agentic", "agentic (CS)", ",primary_topic.field.id:17"),
      ("de", "agentisch|agentische|agentischen|agentischer|agentisches", "agentisch", ""),
      ("fr", "agentique|agentiques", "agentique", ""),
      ("it", "agentico|agentica|agentici|agentiche", "agentico", "")]


def oa():
    for lang, q, term, extra in OA:
        for mo in MONTHS:
            y, m, last = bounds(mo)
            f = (f'title_and_abstract.search.exact:"{q}"' if "|" not in q else f'title_and_abstract.search.exact:{q}')
            f = f'title_and_abstract.search.exact:{q}' if "|" in q else f'title_and_abstract.search.exact:"{q}"'
            f += f",from_publication_date:{mo}-01,to_publication_date:{mo}-{last:02d},language:{lang}{extra}"
            d = get("lag_openalex", "https://api.openalex.org/works",
                    {"filter": f, "per_page": 1, "mailto": MAILTO}, min_interval=0.15)
            add("openalex", "academic", lang, term, mo, d["meta"]["count"])


def guardian():
    for q, term in (("agentic", "agentic"), ('"AI agent"', "AI agent(s)"), ('"AI agents"', "AI agent(s)")):
        for mo in MONTHS:
            y, m, last = bounds(mo)
            d = get("lag_guardian", "https://content.guardianapis.com/search",
                    {"q": q, "from-date": f"{mo}-01", "to-date": f"{mo}-{last:02d}", "page-size": 1,
                     "api-key": "test"}, min_interval=1.1, retries=2, backoff=3)
            add("guardian", "news", "en", term + ("" if term == "agentic" else f"|{q}"), mo, d["response"]["total"])


def fedreg():
    for mo in MONTHS:
        y, m, last = bounds(mo)
        d = get("lag_fedreg", "https://www.federalregister.gov/api/v1/documents.json",
                {"conditions[term]": "agentic", "conditions[publication_date][gte]": f"{mo}-01",
                 "conditions[publication_date][lte]": f"{mo}-{last:02d}", "per_page": 1}, min_interval=0.3)
        add("federal_register", "policy", "en", "agentic", mo, d["count"])


def wiki():
    api = "https://{}.wikipedia.org/w/api.php"
    targets = {}
    for title in ("Agentic_AI", "AI_agent"):
        d = None
        for i in range(6):
            try:
                d = get("lag_wiki", api.format("en"), {"action": "query", "titles": title, "redirects": 1,
                        "prop": "langlinks", "lllimit": 500, "format": "json"}, retries=1, backoff=0, min_interval=2)
                break
            except RuntimeError:
                time.sleep(20 * (i + 1))
        if d is None:
            raise RuntimeError(f"wiki API unavailable for {title}")
        page = next(iter(d["query"]["pages"].values()))
        res = page["title"]
        links = {l["lang"]: l["*"] for l in page.get("langlinks", []) if l["lang"] in ("de", "fr", "it")}
        targets[title] = (res, links)
        print(f"wiki {title} -> {res}; langlinks {links}", file=sys.stderr)
    seen = set()
    for orig, (res, links) in targets.items():
        for lang, t in [("en", res)] + list(links.items()):
            if (lang, t) in seen:
                continue
            seen.add((lang, t))
            art = t.replace(" ", "_")
            url = (f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/"
                   f"all-access/user/{requests.utils.quote(art, safe='')}/monthly/2022010100/2026113000")
            try:
                d = get("lag_wikipv", url, None, min_interval=0.3, retries=3, backoff=5)
            except RuntimeError as e:
                print(f"[SKIP] pageviews {lang}:{art}: {e}", file=sys.stderr)
                failed[f"wiki {lang}:{art}"] = str(e)[:120]
                continue
            got = {it["timestamp"][:4] + "-" + it["timestamp"][4:6]: it["views"] for it in d["items"]}
            for mo in MONTHS:  # months absent = article not yet existing / no views -> 0
                add(f"wikipedia_{lang}", "reference", lang, f"{res} [{lang}:{art}]", mo, got.get(mo, 0))


GD = [("english", "agentic", "en"), ("german", "agentic", "de"), ("french", "agentic", "fr"),
      ("italian", "agentic", "it"), ("german", "agentisch", "de"), ("french", "agentique", "fr"),
      ("italian", "agentico", "it")]


def gdelt(budget=900):
    t0 = time.time()
    s = 0
    for sl, word, lang in GD:
        q = f"{word} sourcelang:{sl}"
        got = None
        while time.time() - t0 < budget:
            try:
                d = get("lag_gdelt", "https://api.gdeltproject.org/api/v2/doc/doc",
                        {"query": q, "mode": "timelinevolraw", "format": "json",
                         "startdatetime": "20220101000000", "enddatetime": "20261130235959"},
                        retries=1, backoff=0, min_interval=20, space20=True)
                got = d
                break
            except RuntimeError as e:
                print(f"gdelt {q}: {str(e)[:100]}", file=sys.stderr)
                time.sleep(120 if "429" in str(e) else 20)
        if got is None:
            failed[f"gdelt {q}"] = "no success within 15 min budget (HTTP 429 rate limit)"
            break
        agg = {}
        for ser in got.get("timeline", []):
            for p in ser["data"]:
                mo = p["date"][:4] + "-" + p["date"][4:6]
                agg[mo] = agg.get(mo, 0) + p["value"]
        for mo in MONTHS:
            add("gdelt", "news", lang, word, mo, agg.get(mo, 0))


if __name__ == "__main__":
    which = sys.argv[1:] or ["hn", "oa", "guardian", "fedreg", "wiki", "gdelt"]
    for n in which:
        run(n, globals()[{"oa": "oa"}.get(n, n)])
    CLEAN.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows, columns=["source", "source_type", "lang", "term", "month", "count"])
    df.to_csv(CLEAN / "lag_monthly.csv", index=False)
    print(df.groupby(["source", "lang", "term"]).size())
    print("FAILED:", failed)
