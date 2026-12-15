"""Usage corpus: every sentence (with its preceding sentence as context) that mentions a tech-sovereignty term or an
AI-agent term, in EN / DE / FR, from four kinds of source:
  papers   OpenAlex abstracts, sampled per language × family × period (2018–23, 2024–26)
  online   Hacker News comments (EN; US-centred tech community)
  ch_parl  Swiss parliament speeches + business items (DE / FR), local cache from pull_swiss.py
  us_fed   US Federal Register documents (executive rules / notices), full text
Output: data/clean/usage_sentences.csv  (family, source, lang, year, doc_id, sentence, context)
"""
import gzip
import html
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

from common import MAILTO, RAW, get

ROOT = Path(__file__).parents[1]
RX = {
    ("sov", "en"): r"sovereign (?:ai|cloud|compute|data|tech\w*|digital|infrastructure|models?|llms?|stack|platforms?)\b|digital sovereignty|data sovereignty|"
                   r"tech(?:nological|nology)? sovereignty|ai sovereignty|cyber ?sovereignty|cloud sovereignty|compute sovereignty",
    ("sov", "de"): r"digitale[nr]? souveränität|datensouveränität|technologische[nr]? souveränität|souveräne[nr]? (?:ki|cloud|daten|infrastruktur\w*|rechen\w*|plattform\w*|it)\b|"
                   r"ki-souveränität|it-souveränität|digitalsouveränität|souveränität im digitalen",
    ("sov", "fr"): r"souveraineté (?:numérique|technologique|des données|du cloud|de l.ia|algorithmique|digitale)|(?:ia|cloud|infrastructures?|données|solutions?|numérique|calcul)s? souverain(?:e|s|es)?\b",
    ("agent", "en"): r"\bagentic\b|\bai agents?\b|\bllm agents?\b|\bautonomous (?:ai )?agents?\b|\bcoding agents?\b",
    ("agent", "de"): r"ki-agent\w*|\bagentisch\w*|\bai-agent\w*|\bai agents?\b|\bagentic\b|autonome[n]? (?:ki-)?agenten",
    ("agent", "fr"): r"\bagents? (?:ia|d.ia|intelligents?|autonomes?)\b|\bagentique\w*|\bagentic\b",
}
RXC = {k: re.compile(v, re.I) for k, v in RX.items()}
OA_TERMS = {
    ("sov", "en"): ['"sovereign AI"', '"sovereign cloud"', '"digital sovereignty"', '"data sovereignty"', '"technological sovereignty"', '"tech sovereignty"', '"AI sovereignty"'],
    ("sov", "de"): ['"digitale Souveränität"', '"digitalen Souveränität"', '"Datensouveränität"', '"technologische Souveränität"', '"souveräne KI"', '"souveräne Cloud"'],
    ("sov", "fr"): ['"souveraineté numérique"', '"souveraineté technologique"', '"souveraineté des données"', '"IA souveraine"', '"cloud souverain"'],
    ("agent", "en"): ['"agentic"', '"AI agent"', '"AI agents"'],
    ("agent", "de"): ['"KI-Agent"', '"KI-Agenten"', '"agentische"', '"agentischen"', '"agentic"', '"AI agents"'],
    ("agent", "fr"): ['"agentique"', '"agents IA"', '"agent IA"', '"agents d\'IA"', '"agentic"'],
}
HN_TERMS = {"sov": ['"sovereign AI"', '"sovereign cloud"', '"digital sovereignty"', '"data sovereignty"', '"tech sovereignty"', '"AI sovereignty"'],
            "agent": ['"agentic"', '"AI agents"', '"AI agent"']}
FR_TERMS = {"sov": ['"digital sovereignty"', '"data sovereignty"', '"sovereign AI"', '"AI sovereignty"', '"sovereign cloud"', '"technological sovereignty"'],
            "agent": ['"agentic"', '"AI agent"', '"AI agents"', '"autonomous agents"']}


def sents(text):
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(text or ""))).strip()
    return [s for s in re.split(r"(?<=[.!?;])\s+(?=[A-ZÄÖÜÉÈÀ«\"(])", text) if 15 < len(s) < 900]


def extract(text, fam, lang, **meta):
    ss = sents(text)
    out = []
    for i, s in enumerate(ss):
        if RXC[(fam, lang)].search(s):
            out.append(dict(family=fam, lang=lang, sentence=s, context=(ss[i - 1] + " " if i else "") + s, **meta))
    return out


def papers():
    rows = []
    for (fam, lang), terms in OA_TERMS.items():
        for lo, hi, per in ((2018, 2023, "2018–23"), (2024, 2026, "2024–26")):
            d = get("openalex", "https://api.openalex.org/works", {
                "filter": "title_and_abstract.search.exact:" + "|".join(terms) + f",language:{lang},publication_year:{lo}-{hi}",
                "per_page": 200, "sample": 200, "seed": 11, "select": "id,title,publication_year,abstract_inverted_index", "mailto": MAILTO},
                min_interval=0.12)
            for w in d.get("results", []):
                ab = w.get("abstract_inverted_index") or {}
                txt = (w.get("title") or "") + ". " + " ".join(x for _, x in sorted((p, k) for k, ps in ab.items() for p in ps))
                rows += extract(txt, fam, lang, source="papers", year=w["publication_year"], doc_id=w["id"], period=per)
    return rows


def online():
    rows = []
    for fam, terms in HN_TERMS.items():
        for lo, hi, per in ((1514764800, 1704067200, "2018–23"), (1704067200, 1767225600 + 31536000, "2024–26")):
            for t in terms:
                for page in range(3):
                    d = get("hn", "https://hn.algolia.com/api/v1/search", {"query": t, "tags": "comment", "hitsPerPage": 100, "page": page,
                                                                         "advancedSyntax": "true", "typoTolerance": "false",
                                                                         "numericFilters": f"created_at_i>={lo},created_at_i<{hi}"}, min_interval=0.2)
                    for h in d["hits"]:
                        rows += extract(h.get("comment_text"), fam, "en", source="online", year=int(h["created_at"][:4]), doc_id="hn" + h["objectID"], period=per)
                    if page + 1 >= d.get("nbPages", 0):
                        break
    return rows


def ch_parl():
    rows = []
    sw = RAW / "swiss"
    for lang, files in (("de", ["digitale_Souveränität", "digitalen_Souveränität", "Datensouveränität", "künstliche_Intelligenz", "künstlichen_Intelligenz"]),
                        ("fr", ["souveraineté_numérique", "intelligence_artificielle", "agents_IA"])):
        for f in files:
            p = sw / f"tr_{lang.upper()}_{f}.json"
            if not p.exists():
                continue
            for x in json.loads(p.read_text()):
                if (x.get("LanguageOfText") or "").lower() != lang:
                    continue
                y = int(str(x["MeetingDate"])[:4])
                for fam in ("sov", "agent"):
                    rows += extract(x.get("Text"), fam, lang, source="ch_parl", year=y, doc_id=f"tr{x['ID']}", period="2018–23" if y < 2024 else "2024–26")
        sub = sw / f"business_{lang.upper()}_subset.jsonl.gz"
        for line in gzip.open(sub, "rt", encoding="utf-8").read().split("\n"):
            if not line.strip():
                continue
            x = json.loads(line)
            m = re.search(r"\((\-?\d+)", x.get("SubmissionDate") or "")
            y = pd.to_datetime(int(m.group(1)), unit="ms").year if m else int(str(x["ID"])[:4])
            for fam in ("sov", "agent"):
                rows += extract(x.get("Title"), fam, lang, source="ch_parl", year=y, doc_id=f"bus{x['ID']}", period="2018–23" if y < 2024 else "2024–26")
    return rows


def us_fed():
    """Full text from GovInfo's public copy (federalregister.gov full-text links return a bot check); API excerpts as fallback."""
    rows = []
    for fam, terms in FR_TERMS.items():
        seen = set()
        for t in terms:
            d = get("fedreg", "https://www.federalregister.gov/api/v1/documents.json",
                    {"conditions[term]": t, "conditions[publication_date][gte]": "2018-01-01", "per_page": 100,
                     "fields[]": ["document_number", "publication_date", "excerpts", "title"]}, min_interval=1.0)
            for x in d.get("results", []):
                if x["document_number"] in seen:
                    continue
                seen.add(x["document_number"])
                y = int(x["publication_date"][:4])
                url = f"https://www.govinfo.gov/content/pkg/FR-{x['publication_date']}/html/{x['document_number']}.htm"
                try:
                    txt = get("govinfo", url, as_json=False, min_interval=1.0, retries=2, ok_check=lambda s: "Request Access" not in s[:2000])
                except RuntimeError:
                    txt = x.get("excerpts") or ""
                got = extract(txt, fam, "en", source="us_fed", year=y, doc_id="fr" + x["document_number"], period="2018–23" if y < 2024 else "2024–26")
                if not got and x.get("excerpts"):
                    got = extract(x["excerpts"], fam, "en", source="us_fed", year=y, doc_id="fr" + x["document_number"], period="2018–23" if y < 2024 else "2024–26")
                rows += got
    return rows


def main():
    rows = []
    for name, fn in (("papers", papers), ("online", online), ("ch_parl", ch_parl), ("us_fed", us_fed)):
        r = fn()
        print(name, len(r), flush=True)
        rows += r
    df = pd.DataFrame(rows).drop_duplicates(subset=["family", "lang", "sentence"])
    df.to_csv(ROOT / "data/clean/usage_sentences.csv", index=False)
    print(df.groupby(["family", "source", "lang", "period"]).size().unstack(fill_value=0).to_string())


if __name__ == "__main__":
    main()
