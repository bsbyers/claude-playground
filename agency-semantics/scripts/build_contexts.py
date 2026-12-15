"""F1 inputs: up to 50 real sentences per term (in context), from Europarl (matching language side) and,
where Europarl is thin or pre-dates the sense, from OpenAlex abstracts (sampled, language-filtered).
Output: data/clean/f1_contexts.csv (concept, lang, term, rung, sentence, origin)
"""
import gzip
import random
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import MAILTO, get  # noqa: E402

ROOT = Path(__file__).parents[1]
N = 50
# concept, rung (1..7 or None), lang, label, regex (matched on sentence), openalex phrase (for top-up)
T = [
    ("capacity", 1, "en", "agency (human)", r"\b(human|individual|personal|own|moral|political|collective) agency\b", '"human agency"'),
    ("capacity", 1, "de", "Handlungsfähigkeit", r"handlungsfähigkeit", '"Handlungsfähigkeit"'),
    ("capacity", 1, "fr", "pouvoir d'agir", r"pouvoir d.agir|capacité d.agir", '"pouvoir d\'agir"'),
    ("capacity", 1, "fr", "agentivité", r"agentivité", '"agentivité"'),
    ("empowerment", 1, "en", "empowerment", r"\bempowerment\b", '"empowerment"'),
    ("empowerment", 1, "de", "Ermächtigung", r"ermächtigung", '"Ermächtigung"'),
    ("empowerment", 1, "fr", "autonomisation", r"autonomisation", '"autonomisation"'),
    ("choice", 2, "en", "freedom of choice", r"freedom of choice", '"freedom of choice"'),
    ("choice", 2, "de", "Entscheidungsfreiheit", r"entscheidungsfreiheit", '"Entscheidungsfreiheit"'),
    ("choice", 2, "fr", "libre arbitre", r"libre arbitre", '"libre arbitre"'),
    ("maturity", 3, "de", "Mündigkeit", r"mündigkeit|\bmündige", '"Mündigkeit"'),
    ("maturity", 3, "en", "emancipation", r"\bemancipation\b", '"emancipation"'),
    ("maturity", 3, "fr", "émancipation", r"émancipation", '"émancipation"'),
    ("self-determination", 4, "en", "self-determination", r"self-determination", '"self-determination"'),
    ("self-determination", 4, "de", "Selbstbestimmung", r"selbstbestimmung", '"Selbstbestimmung"'),
    ("self-determination", 4, "fr", "autodétermination", r"autodétermination", '"autodétermination"'),
    ("autonomy", 4, "en", "autonomy", r"\bautonomy\b", '"autonomy"'),
    ("autonomy", 4, "de", "Autonomie", r"\bautonomie\b", '"Autonomie"'),
    ("autonomy", 4, "fr", "autonomie", r"\bautonomie\b", '"autonomie"'),
    ("co-determination", 5, "en", "co-determination", r"co-?determination", '"co-determination"'),
    ("co-determination", 5, "de", "Mitbestimmung", r"mitbestimmung", '"Mitbestimmung"'),
    ("co-determination", 5, "fr", "cogestion", r"cogestion", '"cogestion"'),
    ("power to decide", 6, "en", "decision-making power", r"decision-making powers?", '"decision-making power"'),
    ("power to decide", 6, "de", "Entscheidungsgewalt", r"entscheidungsgewalt|entscheidungsbefugnis", '"Entscheidungsgewalt"'),
    ("power to decide", 6, "fr", "pouvoir de décision", r"pouvoirs? de décision", '"pouvoir de décision"'),
    ("sovereignty", 7, "en", "sovereignty", r"\bsovereignty\b", '"sovereignty"'),
    ("sovereignty", 7, "de", "Souveränität", r"souveränität", '"Souveränität"'),
    ("sovereignty", 7, "fr", "souveraineté", r"souveraineté", '"souveraineté"'),
    ("responsibility", None, "de", "Eigenverantwortung", r"eigenverantwortung", '"Eigenverantwortung"'),
    ("responsibility", None, "en", "ownership", r"\bownership\b", '"ownership"'),
    ("AI agent", None, "en", "agentic AI", r"agentic|ai agents?", '"agentic AI"'),
    ("AI agent", None, "de", "KI-Agent", r"ki-agent|agentische", '"KI-Agenten"|"KI-Agent"|"agentische KI"'),
    ("AI agent", None, "fr", "IA agentique", r"agentique|agents? (d.)?ia", '"IA agentique"|"agents IA"|"agent IA"'),
    ("digital sovereignty", None, "en", "digital sovereignty", r"digital sovereignty|sovereign (ai|cloud)", '"digital sovereignty"|"sovereign AI"'),
    ("digital sovereignty", None, "de", "digitale Souveränität", r"digitale[n]? souveränität|souveräne[n]? (ki|cloud)", '"digitale Souveränität"'),
    ("digital sovereignty", None, "fr", "souveraineté numérique", r"souveraineté numérique|(ia|cloud) souverain", '"souveraineté numérique"'),
]
IDX = {"en": 0, "de": 1, "fr": 2}


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if 30 < len(s.strip()) < 400]


def main():
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(ROOT / "data/raw/europarl/triples_hits.tsv.gz", "rt", encoding="utf-8")]
    rnd = random.Random(42)
    out = []
    for concept, rung, lang, label, rx, oa in T:
        r = re.compile(rx, re.I)
        ep = [x[IDX[lang]] for x in rows if r.search(x[IDX[lang]])]
        if label in ("agency (human)",):
            ep = []  # Europarl 'agency' is the organisation sense (see F7)
        rnd.shuffle(ep)
        got = [(s, "europarl") for s in ep[:N]]
        if len(got) < N:
            d = get("openalex", "https://api.openalex.org/works",
                    {"filter": f"title_and_abstract.search.exact:{oa},language:{lang}", "per_page": 200, "sample": 200, "seed": 7,
                     "select": "id,abstract_inverted_index,title", "mailto": MAILTO}, min_interval=0.12)
            cand = []
            for w in d.get("results", []):
                ab = w.get("abstract_inverted_index") or {}
                txt = " ".join(x for _, x in sorted((p, word) for word, ps in ab.items() for p in ps))
                cand += [s for s in sentences(txt) if r.search(s)]
            rnd.shuffle(cand)
            got += [(s, "openalex") for s in cand[: N - len(got)]]
        for s, o in got:
            out.append(dict(concept=concept, rung=rung, lang=lang, term=label, sentence=s, origin=o))
        print(f"{lang} {label:24s} {len(got):3d}  (europarl {min(len(ep), N)})", flush=True)
    pd.DataFrame(out).to_csv(ROOT / "data/clean/f1_contexts.csv", index=False)


if __name__ == "__main__":
    main()
