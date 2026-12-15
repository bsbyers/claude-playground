"""OpenAlex samples + counts for agency-related terms (agentic quarterly; human-agency yearly).

Outputs
  data/raw/openalex_samples/<job>.json   samples (same record format as pull_openalex.samples + date, period)
  data/clean/agency_counts.csv           lang, family, measure, year, count
"""
import calendar
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import pandas as pd  # noqa: E402
from common import MAILTO, RAW, CLEAN, get  # noqa: E402

BASE = "https://api.openalex.org/works"
SEL = "id,title,publication_year,publication_date,abstract_inverted_index,primary_topic,language"
X = "title_and_abstract.search.exact:"
DE_AG = '|'.join('"%s"' % v for v in ["agentisch", "agentische", "agentischen", "agentischer", "agentisches"])

A_JOBS = {  # quarterly
    "agentic_q_en": ('en', X + '"agentic",language:en'),
    "agentisch_q_de": ('de', X + DE_AG),
    "agentique_q_fr": ('fr', X + '"agentique"|"agentiques"'),
    "agentico_q_it": ('it', X + '"agentico"|"agentica"|"agentici"|"agentiche",language:it'),
}
B_JOBS = {  # yearly; (lang, phrase filter, AI filter terms)
    "human_agency_en": ('en', X + '"human agency"|"sense of agency"|"personal agency"|"individual agency",language:en',
                        '"artificial intelligence"|"AI"|"large language model"|"LLM"|"generative AI"'),
    "handlungsfaehigkeit_de": ('de', X + '"Handlungsfähigkeit"', '"künstliche Intelligenz"|"KI"|"Sprachmodell"'),
    "agentivite_fr": ('fr', X + '"agentivité"|"pouvoir d\'agir"', '"intelligence artificielle"|"IA"'),
    "agentivita_it": ('it', X + '"agentività",language:it', '"intelligenza artificiale"|"IA"|"AI"'),
}


def quarters():
    for y in range(2022, 2027):
        for q in range(1, 5):
            m0 = 3 * q - 2
            m1 = 3 * q
            end = calendar.monthrange(y, m1)[1]
            if (y, q) == (2026, 4):
                end = 15
            yield f"{y}Q{q}", f"{y}-{m0:02d}-01", f"{y}-{m1:02d}-{end:02d}"


def rec(w, period, n, year):
    ab = w.get("abstract_inverted_index") or {}
    pos = sorted((p, word) for word, ps in ab.items() for p in ps)
    pt = w.get("primary_topic") or {}
    return dict(id=w["id"], year=w.get("publication_year") or year, title=w.get("title") or "", lang=w.get("language"),
                topic=pt.get("display_name") or "", field=((pt.get("field")) or {}).get("display_name") or "",
                abstract=" ".join(x for _, x in pos), n_year=n, date=w.get("publication_date"), period=period)


def fetch(filt, n):
    return get("openalex", BASE, {"filter": filt, "per_page": n, "sample": n, "seed": 42, "select": SEL,
                                  "mailto": MAILTO}, min_interval=0.12)


def samples():
    out = RAW / "openalex_samples"
    out.mkdir(exist_ok=True, parents=True)
    for name, (_, filt) in A_JOBS.items():
        recs = []
        for per, a, b in quarters():
            d = fetch(f"{filt},from_publication_date:{a},to_publication_date:{b}", 60)
            recs += [rec(w, per, d["meta"]["count"], int(per[:4])) for w in d.get("results", [])]
        (out / f"{name}.json").write_text(json.dumps(recs, ensure_ascii=False))
        print(name, len(recs), flush=True)
    for name, (_, filt, _ai) in B_JOBS.items():
        recs = []
        for y in range(2016, 2027):
            d = fetch(f"{filt},publication_year:{y}", 120) if False else get(
                "openalex", BASE, {"filter": f"{filt},publication_year:{y}", "per_page": 120, "sample": 120, "seed": 42,
                                   "select": SEL, "mailto": MAILTO}, min_interval=0.12)
            recs += [rec(w, str(y), d["meta"]["count"], y) for w in d.get("results", [])]
        (out / f"{name}.json").write_text(json.dumps(recs, ensure_ascii=False))
        print(name, len(recs), flush=True)


def grouped(filt):
    d = get("openalex", BASE, {"filter": filt, "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
    return {int(x["key"]): x["count"] for x in d["group_by"] if x["key"].isdigit()}


def counts():
    rows = []

    def add(lang, fam, meas, filt):
        g = grouped(filt)
        for y in range(2016, 2027):
            rows.append(dict(lang=lang, family=fam, measure=meas, year=y, count=g.get(y, 0)))

    for name, (lang, filt, ai) in B_JOBS.items():
        add(lang, name, "all", filt)
        # AND of two exact filters is accepted by OpenAlex (count drops), so exact is used for the AI part
        add(lang, name, "with_ai", f"{filt},{X}{ai}")
    for name, (lang, filt) in A_JOBS.items():
        add(lang, name, "all", filt)
    add("it", "total", "all", "language:it")
    df = pd.DataFrame(rows)
    CLEAN.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN / "agency_counts.csv", index=False)
    print(len(df), "rows")


if __name__ == "__main__":
    samples()
    counts()
