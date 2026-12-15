"""OpenAlex: exact-phrase counts per term × language × year, normalised per 10k works.

Outputs
  data/clean/openalex_terms.csv        tidy series (rate = per 10k works in that language-year)
  data/raw/openalex_samples/*.json     abstract/title samples for sense audits & collocations
"""
import json
import sys
from urllib.parse import quote

import pandas as pd

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import MAILTO, RAW, get, write_tidy  # noqa: E402
from terms import TERMS  # noqa: E402

BASE = "https://api.openalex.org/works"
LANGS = ["en", "de", "fr"]


def grouped(filt):
    d = get("openalex", BASE, {"filter": filt, "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
    return {int(x["key"]): x["count"] for x in d["group_by"] if x["key"].isdigit()}


def phrase_filter(variants):
    return "title_and_abstract.search.exact:" + "|".join('"%s"' % v for v in variants)


def main():
    totals = {l: grouped(f"language:{l}") for l in LANGS}
    totals["any"] = {}
    rows = []
    for t in TERMS:
        for scope in ([t["lang"]] + (["any"] if t["family"] in ("agent", "sovereign_tech", "trait", "agent_loan", "sovereign_loan") else [])):
            f = phrase_filter(t["variants"]) + ("" if scope == "any" else f",language:{scope}")
            for y, c in grouped(f).items():
                if 1900 <= y <= 2026:
                    rows.append(dict(source="openalex", lang=t["lang"], country="", term=t["term"], period=y, count=c,
                                     scope=scope, rung=t["rung"], family=t["family"]))
        print(t["lang"], t["term"], flush=True)
    df = pd.DataFrame(rows)
    df["total"] = [totals.get(s, {}).get(p) if s != "any" else None for s, p in zip(df.scope, df.period)]
    df["rate"] = df["count"] / df["total"] * 1e4
    tot = pd.DataFrame([dict(lang=l, period=y, total=c) for l in LANGS for y, c in totals[l].items()])
    tot.to_csv(RAW.parent / "clean" / "openalex_totals.csv", index=False)
    write_tidy(df.sort_values(["lang", "term", "scope", "period"]), "openalex_terms.csv")


def samples():
    """Abstract samples for the 'agentic' sense audit and title samples for 'sovereign' collocations."""
    out = RAW / "openalex_samples"
    out.mkdir(exist_ok=True, parents=True)
    sel = "id,title,publication_year,abstract_inverted_index,primary_topic,language"
    jobs = [("agentic_en", 'title_and_abstract.search.exact:"agentic",language:en', range(1985, 2027), 200),
            ("agentique_fr", 'title_and_abstract.search.exact:"agentique"|"agentiques"', range(1990, 2027), 200),
            ("agentisch_de", 'title_and_abstract.search.exact:"agentisch"|"agentische"|"agentischen"|"agentischer"|"agentisches"', range(1990, 2027), 200),
            ("sovereign_title_en", "title.search.exact:sovereign,language:en", range(2010, 2027), 200),
            ("souverain_title_fr", 'title.search.exact:"souverain"|"souveraine"|"souverains"|"souveraines"', range(2010, 2027), 200),
            ("souveraen_title_de", 'title.search.exact:"souverän"|"souveräne"|"souveränen"|"souveräner"|"souveränes"', range(2010, 2027), 200)]
    for name, filt, years, n in jobs:
        recs = []
        for y in years:
            d = get("openalex", BASE, {"filter": f"{filt},publication_year:{y}", "per_page": n, "sample": n, "seed": 42,
                                       "select": sel, "mailto": MAILTO}, min_interval=0.12)
            for w in d.get("results", []):
                ab = w.get("abstract_inverted_index") or {}
                pos = sorted((p, word) for word, ps in ab.items() for p in ps)
                recs.append(dict(id=w["id"], year=y, title=w.get("title") or "", lang=w.get("language"),
                                 topic=((w.get("primary_topic") or {}).get("display_name") or ""),
                                 field=((((w.get("primary_topic") or {}).get("field")) or {}).get("display_name") or ""),
                                 abstract=" ".join(x for _, x in pos), n_year=d["meta"]["count"]))
        (out / f"{name}.json").write_text(json.dumps(recs, ensure_ascii=False))
        print(name, len(recs), flush=True)


if __name__ == "__main__":
    main()
    samples()
