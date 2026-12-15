"""Extend Europarl EN-DE-FR ladder-term triples with Italian from the OPUS en-it bitext.
Input : data/raw/europarl/triples_hits.tsv.gz (en, de, fr), data/raw/europarl/en-it.txt.zip
Output: data/raw/europarl/quads_hits.tsv.gz (en, de, fr, it)
Matching is on the identical English sentence (first en-it occurrence wins).
Lines are read as in pull_europarl.py (TextIOWrapper, utf-8, rstrip("\\n")); never splitlines (U+2028).
Run: python3 -I scripts/build_europarl_quads.py
"""
import gzip
import io
import zipfile
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "data/raw/europarl"


def lines(zipname, member):
    with zipfile.ZipFile(D / zipname) as z, z.open(member) as f:
        for ln in io.TextIOWrapper(f, encoding="utf-8"):
            yield ln.rstrip("\n")


def main():
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(D / "triples_hits.tsv.gz", "rt", encoding="utf-8")]
    need = {r[0] for r in rows}
    en2it = {}
    for en, it in zip(lines("en-it.txt.zip", "Europarl.en-it.en"), lines("en-it.txt.zip", "Europarl.en-it.it")):
        if en and it and en in need:
            en2it.setdefault(en, it)
    n = m = 0
    with gzip.open(D / "quads_hits.tsv.gz", "wt", encoding="utf-8") as out:
        for r in rows:
            n += 1
            it = en2it.get(r[0])
            if it is None:
                continue
            m += 1
            out.write("\t".join(s.replace("\t", " ") for s in (*r, it)) + "\n")
    print(f"triples {n}  matched to Italian {m}  match rate {m / n:.4f}")


if __name__ == "__main__":
    main()
