"""How translators render English 'agency' in the HUMAN sense (not organisations) into German, French and Italian.
Input: data/raw/opus/agency_parallel.tsv.gz (TED2020 + News-Commentary v16 via OPUS; build_opus_agency.py)
Output: data/clean/opus_agency_renderings.csv, data/clean/opus_agency_pairs.csv
Filter: human-sense cues around 'agency' in English; drop capitalised 'Agency', determiner + 'agency' used as a body,
and pairs whose translation contains an organisation word (Agentur/Behörde/agence/agenzia …).
"""
import gzip
import re
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

ROOT = Path(__file__).parents[1]
HUM = re.compile(r"\b(human|personal|individual|moral|political|collective|economic|women's|girls'|people's|children's|creative|own|"
                 r"sense of|lack of|loss of|have|has|had|give|gives|gave|giving|more|less|greater|real|any|no|with|without|exercise|"
                 r"exercising|claim|reclaim|restore|their|our|your) agency\b|\bagency (of|over|in|to|and)\b", re.I)
ORG_X = {"de": r"agentur|behörde|\bamt\b|amtes|stelle\b|einrichtung|dienst", "fr": r"agence|organisme|office|service|organisation",
         "it": r"agenzia|ente\b|organismo|ufficio|servizio"}
CAT = {"de": [("Handlungsfähigkeit / -macht / -spielraum", r"handlungs(fähig|macht|spielraum|freiheit)"),
              ("Macht / Einfluss / Kontrolle (power)", r"\bmacht\b|einfluss|kontroll|\bmächtig"),
              ("Selbstbestimmung / Selbstwirksamkeit", r"selbstbestimm|selbstwirks|eigenverantw|mündig"),
              ("Selbstbewusstsein / Selbstvertrauen (confidence)", r"selbstbewu|selbstvertrau"),
              ("handeln / aktiv sein (acting)", r"handel|\baktiv|tätig|\btun\b|gestalt"),
              ("entscheiden / Wahl (choice)", r"entscheid|wahl|wähl"), ("Agency (English loan)", r"\bagency\b")],
       "fr": [("capacité / pouvoir d'agir", r"(capacité|pouvoir) d.agir|capacité d.action|capables? d.agir"),
              ("pouvoir (power)", r"\bpouvoir|\bcontrôl|maîtris|emprise|influence"), ("agentivité", r"agentivit"),
              ("autonomie / libre arbitre", r"autonom|libre arbitre"), ("agir / action (acting)", r"\bagir\b|\baction|\bacteur|actif|active"),
              ("choix / décider (choice)", r"choi|décid"), ("agency (English loan)", r"\bagency\b")],
       "it": [("capacità di agire / d'azione", r"capacità d.(agire|azione)|capacità di azione|capaci di agire"),
              ("potere / controllo (power)", r"\bpoter|controll|influenz"), ("agentività", r"agentivit"), ("autonomia", r"autonom"),
              ("agire / azione / protagonisti (acting)", r"\bagire\b|\bazion|protagonist|autor|attiv|\bfare\b"),
              ("scelta / decidere (choice)", r"scelt|decid|sceglie"), ("agency (English loan)", r"\bagency\b")]}


def main():
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(ROOT / "data/raw/opus/agency_parallel.tsv.gz", "rt", encoding="utf-8")]
    rows = [r for r in rows if r[0] != "corpus"]
    keep = []
    for c, l, en, xx in rows:
        if not re.search(r"\bagency\b", en, re.I) or not HUM.search(en):
            continue
        if re.search(r"\bAgency\b", en) or re.search(r"\b(the|an|this|that|each|every|whose|its) agency\b(?! (of|over|in|to))", en, re.I):
            continue
        if re.search(ORG_X[l], xx, re.I):
            continue
        lab = next((k for k, rx in CAT[l] if re.search(rx, xx, re.I)), "rephrased / dropped")
        keep.append(dict(corpus=c, lang=l, rendering=lab, en=en, xx=xx))
    k = pd.DataFrame(keep)
    k.to_csv(ROOT / "data/clean/opus_agency_pairs.csv", index=False)
    out = []
    for l, g in k.groupby("lang"):
        for lab, v in Counter(g.rendering).most_common():
            out.append(dict(source_term="agency (human sense)", target_lang=l, rendering=lab, count=v, n=len(g), share=v / len(g)))
    pd.DataFrame(out).to_csv(ROOT / "data/clean/opus_agency_renderings.csv", index=False)
    print(pd.DataFrame(out).round(3).to_string())


if __name__ == "__main__":
    main()
