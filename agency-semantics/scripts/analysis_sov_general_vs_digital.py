"""Whose sovereignty? General 'sovereignty' vs 'digital sovereignty' in research papers (EN, DE, FR), 2020-2026.
Sample: OpenAlex, up to 400 abstracts per (term, language), seeded. Each sentence with the word is coded for its holder with the
same dictionaries as analysis_usage.py (explicit possessive first, else nearest holder word within 160 characters).
'General' sentences exclude digital / data / tech / cloud / AI sovereignty. Output: data/clean/sov_general_vs_digital.csv"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pandas as pd
from common import MAILTO, get
from analysis_usage import HOLDER, POSS, nearest
from build_usage_corpus import sents

C = Path(__file__).parents[1] / "data/clean"
WORD = {"en": r"sovereignty", "de": r"souveränität", "fr": r"souveraineté"}
DIGI = {"en": r"(?:digital|data|tech|technological|cloud|ai|cyber|information|internet|network|computing)[- ]sovereignty",
        "de": r"(?:digitale[nr]?\s+|daten|technologische[nr]?\s+|cloud-?|ki-?|cyber-?)souveränität",
        "fr": r"souveraineté\s+(?:numérique|des données|technologique|du cloud|informationnelle|cyber\w*)"}
POPULAR = r"popular sovereignty|sovereignty of the peoples?|peoples?'s? sovereignty|people power|\bthe people\b|volkssouveränität|souveränität des volkes|souveraineté (?:populaire|du peuple|nationale et populaire)|\bvoters?\b|\belectorate\b"
QUERY = {("general", "en"): '"sovereignty"', ("digital", "en"): '"digital sovereignty"',
         ("general", "de"): '"Souveränität"', ("digital", "de"): '"digitale Souveränität"',
         ("general", "fr"): '"souveraineté"', ("digital", "fr"): '"souveraineté numérique"'}


def main():
    rows = []
    for (kind, lang), q in QUERY.items():
        for seed in (11, 12):
            d = get("openalex", "https://api.openalex.org/works", {
                "filter": f"title_and_abstract.search.exact:{q},language:{lang},publication_year:2020-2026",
                "per_page": 200, "sample": 200, "seed": seed, "select": "id,title,publication_year,abstract_inverted_index", "mailto": MAILTO},
                min_interval=0.12)
            for w in d.get("results", []):
                ab = w.get("abstract_inverted_index") or {}
                txt = (w.get("title") or "") + ". " + " ".join(x for _, x in sorted((p, k) for k, ps in ab.items() for p in ps))
                for s in sents(txt):
                    m = re.search(WORD[lang], s, re.I)
                    if not m:
                        continue
                    is_digi = bool(re.search(DIGI[lang], s, re.I))
                    if (kind == "digital") != is_digi:
                        continue
                    span = m.span(); masked = s[:span[0]] + " " * (span[1] - span[0]) + s[span[1]:]
                    hold = "the people (popular sovereignty)" if re.search(POPULAR, s, re.I) else next((lab.split(" (")[0] for lab, p in POSS.items() if p.search(s)), None) or nearest(masked, span, HOLDER)
                    rows.append(dict(kind=kind, lang=lang, doc=w["id"], year=w["publication_year"], holder=hold, sentence=s))
    df = pd.DataFrame(rows).drop_duplicates(["doc", "sentence"])
    df.to_csv(C / "sov_general_vs_digital_sentences.csv.gz", index=False)
    named = df[df.holder != "unspecified"]
    tab = (named.groupby(["kind", "lang"]).holder.value_counts(normalize=True).mul(100).round(1).rename("share").reset_index()
           .merge(named.groupby(["kind", "lang"]).size().rename("n_named").reset_index())
           .merge(df.groupby(["kind", "lang"]).size().rename("n_all").reset_index()))
    tab.to_csv(C / "sov_general_vs_digital.csv", index=False)
    print(tab.pivot_table(index="holder", columns=["kind", "lang"], values="share").round(0).to_string())
    print(tab.groupby(["kind", "lang"])[["n_named", "n_all"]].first().to_string())


if __name__ == "__main__":
    main()
