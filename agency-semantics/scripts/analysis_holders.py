"""Matthias's question: Selbstbestimmung, Entscheidungsfreiheit, Entscheidungsgewalt are all 'in the perimeter of agency'
but very different notions in terms of enabling local communities. Whose agency does each German word name?

For every sentence that uses the word (EU Parliament speeches, German side of Europarl; Swiss Parliament business
texts, German), tag who appears with it, multi-label, by German cue words:
  person        a person or group of persons (Mensch, Bürger, Frau, Patient, Verbraucher, Kind, Familie …)
  local/community  Gemeinde, Kommune, Region, lokal, Gemeinschaft, Minderheit, Genossenschaft …
  people/nation    Volk/Völker, Nation, Land/Länder, Staat(en), Mitgliedstaat(en), Kanton(e), Regierung …
  EU/institution   EU, Union, Kommission, Parlament, Rat, Behörde, Institution …
  firm/market      Unternehmen, Markt, Wirtschaft, Arbeitgeber, Betrieb …
Output: data/clean/de_word_holders.csv (corpus, word, holder, share, n), data/clean/de_word_holder_examples.csv
"""
import gzip
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

ROOT = Path(__file__).parents[1]
WORDS = {"Selbstbestimmung": r"selbstbestimm", "Entscheidungsfreiheit": r"entscheidungsfreiheit", "Entscheidungsgewalt": r"entscheidungsgewalt",
         "Mündigkeit": r"\b(un)?mündig", "Eigenverantwortung": r"eigenverantwort", "Handlungsfähigkeit": r"handlungsfähig",
         "Mitbestimmung": r"mitbestimm", "Souveränität": r"souverän"}
HOLD = {
    "person": r"\b(mensch\w*|bürger\w*|person\w*|frau\w*|männer|mann|patient\w*|verbraucher\w*|konsument\w*|kind\w*|eltern|famili\w*|"
              r"individu\w*|einzeln\w*|arbeitnehmer\w*|beschäftigt\w*|behindert\w*|ältere\w*|jugendlich\w*|"
              r"informationell\w*|sexuell\w*|reproduktiv\w*|körper\w*|lebensende|sterben\w*)\b",
    "local / community": r"\b(gemeinde\w*|kommun\w*|region\w*|lokal\w*|örtlich\w*|vor ort|gemeinschaft\w*|minderheit\w*|genossenschaft\w*|"
                         r"quartier\w*|dorf|dörfer|städte|stadt|bevölkerung)\b",
    "people / nation / state": r"\b(volk\w*|völker\w*|nation\w*|staat\w*|mitgliedstaat\w*|länder|landes|land|kanton\w*|regierung\w*|bund\w*|"
                               r"eidgenossenschaft|schweiz\w*|souverän\w*)\b",
    "EU / institution": r"\b(eu|union|europäisch\w*|kommission|parlament\w*|rat|rates|behörde\w*|institution\w*|organ\w*|zentralbank\w*|agentur\w*)\b",
    "firm / market": r"\b(unternehm\w*|markt\w*|wirtschaft\w*|arbeitgeber\w*|betrieb\w*|firm\w*|konzern\w*|anbieter\w*)\b",
}
SPLIT = re.compile(r"(?<=[.!?])\s+")


def sentences():
    out = []
    for r in (l.rstrip("\n").split("\t") for l in gzip.open(ROOT / "data/raw/europarl/triples_hits.tsv.gz", "rt", encoding="utf-8")):
        out.append(("EU Parliament (DE)", r[1]))
    for l in gzip.open(ROOT / "data/raw/swiss/business_DE_subset.jsonl.gz", "rt", encoding="utf-8"):
        for s in SPLIT.split(json.loads(l).get("Title") or ""):
            out.append(("Swiss Parliament (DE)", s))
    return out


def main():
    sents = sentences()
    rows, ex = [], []
    for corpus in ("EU Parliament (DE)", "Swiss Parliament (DE)"):
        for w, wrx in WORDS.items():
            sub = [s for c, s in sents if c == corpus and re.search(wrx, s, re.I)]
            n = len(sub)
            for h, hrx in HOLD.items():
                hits = [s for s in sub if re.search(hrx, re.sub(wrx + r"\w*", " ", s, flags=re.I), re.I)]
                rows.append(dict(corpus=corpus, word=w, holder=h, share=len(hits) / n if n else None, n=n))
                ex += [dict(corpus=corpus, word=w, holder=h, sentence=s[:300]) for s in hits[:3]]
    df = pd.DataFrame(rows)
    df.to_csv(ROOT / "data/clean/de_word_holders.csv", index=False)
    pd.DataFrame(ex).to_csv(ROOT / "data/clean/de_word_holder_examples.csv", index=False)
    print(df.pivot_table(index=["corpus", "word"], columns="holder", values="share").round(2).to_string())
    print(df.groupby(["corpus", "word"]).n.first().to_string())


if __name__ == "__main__":
    main()
