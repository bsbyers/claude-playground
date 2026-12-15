"""Europarl v8 (OPUS, moses format): build EN–DE–FR sentence triples by joining the de-en and en-fr
bitexts on the identical English sentence, then keep triples where any side contains a ladder term.
Input : data/raw/europarl/{de-en,en-fr}.txt.zip   (downloaded from object.pouta.csc.fi, ~210 MB each; gitignored)
Output: data/raw/europarl/triples_hits.tsv.gz      (en, de, fr)
Caveat: Moses files carry no speaker-language tag, so translation direction is unknown.
"""
import gzip
import io
import re
import sys
import zipfile
from pathlib import Path

D = Path(__file__).parents[1] / "data/raw/europarl"
URL = "https://object.pouta.csc.fi/OPUS-Europarl/v8/moses/{}.txt.zip"

EN = r"agency|empower\w*|self-determination|autonom\w*|sovereign\w*|freedom of choice|co-?determination|emancipat\w*|decision-making powers?|(?:ability|capacity|power) to act|self-government|self-reliance|agentic|maturity|freedom to choose|right to decide"
DE = r"handlungsf[äa]hig\w*|handlungsmacht|selbstbestimm\w*|entscheidungsfreiheit|entscheidungs(?:gewalt|befugnis\w*)|m[üu]ndig\w*|unm[üu]ndig\w*|mitbestimm\w*|souver[äa]n\w*|autonom\w*|eigenverantwort\w*|selbstverantwort\w*|erm[äa]chtig\w*|emanzipat\w*|gestaltungsmacht|wahlfreiheit"
FR = r"pouvoir d'agir|capacit[ée] d'agir|agentivit[ée]|autod[ée]termination|libre arbitre|libert[ée] de choix|autonom\w*|souverain\w*|cogestion|autogestion|[ée]mancipat\w*|pouvoirs? de d[ée]cision|pouvoir d[ée]cisionnel|autonomisation|responsabilis\w*"
RX = {k: re.compile(r"\b(?:" + v + r")", re.I) for k, v in (("en", EN), ("de", DE), ("fr", FR))}


def lines(zipname, member):
    with zipfile.ZipFile(D / zipname) as z, z.open(member) as f:
        for ln in io.TextIOWrapper(f, encoding="utf-8"):
            yield ln.rstrip("\n")


def main():
    for p in ("de-en", "en-fr"):
        if not (D / f"{p}.txt.zip").exists():
            sys.exit(f"download {URL.format(p)} to {D}")
    en2de = {}
    for en, de in zip(lines("de-en.txt.zip", "Europarl.de-en.en"), lines("de-en.txt.zip", "Europarl.de-en.de")):
        if en and de:
            en2de.setdefault(en, de)
    n_all = n_hit = 0
    with gzip.open(D / "triples_hits.tsv.gz", "wt", encoding="utf-8") as out:
        for en, fr in zip(lines("en-fr.txt.zip", "Europarl.en-fr.en"), lines("en-fr.txt.zip", "Europarl.en-fr.fr")):
            de = en2de.get(en)
            if not (de and fr):
                continue
            n_all += 1
            if RX["en"].search(en) or RX["de"].search(de) or RX["fr"].search(fr):
                n_hit += 1
                out.write("\t".join(s.replace("\t", " ") for s in (en, de, fr)) + "\n")
    (D / "triples_count.txt").write_text(f"{n_all}\t{n_hit}\n")
    print("triples", n_all, "with ladder terms", n_hit)


if __name__ == "__main__":
    main()
