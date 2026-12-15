"""Google Books Ngram (unofficial JSON endpoint), corpora en / de / fr (2022 release), 1800–2022.

smoothing=0, case_insensitive=true; we keep the '(All)' aggregate per phrase.
Rate = occurrences per million n-grams of that length (Ngram's relative frequency × 1e6).
Tokenisation: hyphens and French elisions are split ('self - determination', "d ' agir").
Hyphenated words are queried unspaced (Ngram splits them itself; " - " is parsed as subtraction).
4-grams such as "pouvoir d ' agir" return nothing (below Google's threshold) — logged as a gap.
Output: data/clean/ngram.csv
"""
import sys
from pathlib import Path
from urllib.parse import quote

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get, write_tidy  # noqa: E402

# (concept, lang, display term, ngram query)
Q = [
    # ladder (F2)
    ("capacity", "en", "agency", "agency"), ("capacity", "de", "Handlungsfähigkeit", "Handlungsfähigkeit"),
    ("capacity", "fr", "agentivité", "agentivité"), ("capacity", "de", "Handlungsmacht", "Handlungsmacht"),
    ("choice", "en", "freedom of choice", "freedom of choice"), ("choice", "de", "Entscheidungsfreiheit", "Entscheidungsfreiheit"),
    ("choice", "fr", "libre arbitre", "libre arbitre"), ("choice", "fr", "liberté de choix", "liberté de choix"),
    ("maturity", "de", "Mündigkeit", "Mündigkeit"), ("maturity", "en", "emancipation", "emancipation"),
    ("maturity", "fr", "émancipation", "émancipation"),
    ("self-government", "en", "self-determination", "self-determination"), ("self-government", "de", "Selbstbestimmung", "Selbstbestimmung"),
    ("self-government", "fr", "autodétermination", "autodétermination"),
    ("autonomy", "en", "autonomy", "autonomy"), ("autonomy", "de", "Autonomie", "Autonomie"), ("autonomy", "fr", "autonomie", "autonomie"),
    ("co-decision", "en", "co-determination", "co-determination"), ("co-decision", "en", "codetermination", "codetermination"),
    ("co-decision", "de", "Mitbestimmung", "Mitbestimmung"), ("co-decision", "fr", "cogestion", "cogestion"),
    ("co-decision", "fr", "autogestion", "autogestion"),
    ("power to decide", "en", "decision-making power", "decision-making power"), ("power to decide", "de", "Entscheidungsgewalt", "Entscheidungsgewalt"),
    ("power to decide", "fr", "pouvoir de décision", "pouvoir de décision"),
    ("sovereignty", "en", "sovereignty", "sovereignty"), ("sovereignty", "de", "Souveränität", "Souveränität"),
    ("sovereignty", "fr", "souveraineté", "souveraineté"),
    ("empowerment", "en", "empowerment", "empowerment"), ("empowerment", "de", "Ermächtigung", "Ermächtigung"),
    ("empowerment", "fr", "autonomisation", "autonomisation"),
    ("agentic", "en", "agentic", "agentic"), ("agentic", "de", "agentisch", "agentisch"), ("agentic", "fr", "agentique", "agentique"),
    # sustainability template (F10)
    ("sustainability", "en", "sustainability", "sustainability"), ("sustainability", "en", "sustainable development", "sustainable development"),
    ("sustainability", "en", "sustained yield", "sustained yield"),
    ("sustainability", "de", "Nachhaltigkeit", "Nachhaltigkeit"), ("sustainability", "de", "nachhaltige Entwicklung", "nachhaltige Entwicklung"),
    ("sustainability", "fr", "développement durable", "développement durable"), ("sustainability", "fr", "durabilité", "durabilité"),
    ("greenwashing", "en", "greenwashing", "greenwashing"), ("greenwashing", "de", "Greenwashing", "Greenwashing"),
    ("greenwashing", "fr", "greenwashing", "greenwashing"), ("greenwashing", "fr", "écoblanchiment", "écoblanchiment"),
    # tech sovereignty (F10 overlay)
    ("digital sovereignty", "en", "digital sovereignty", "digital sovereignty"), ("digital sovereignty", "de", "digitale Souveränität", "digitale Souveränität"),
    ("digital sovereignty", "fr", "souveraineté numérique", "souveraineté numérique"),
    ("digital sovereignty", "en", "data sovereignty", "data sovereignty"), ("digital sovereignty", "de", "Datensouveränität", "Datensouveränität"),
    ("digital sovereignty", "fr", "souveraineté technologique", "souveraineté technologique"),
    ("loanword", "de", "Empowerment (loan)", "Empowerment"), ("loanword", "fr", "empowerment (loan)", "empowerment"),
    ("loanword", "de", "Agency (loan)", "Agency"), ("loanword", "fr", "agency (loan)", "agency"),
]


def main():
    rows = []
    for concept, lang, term, q in Q:
        d = get("ngram", "https://books.google.com/ngrams/json",
                {"content": q, "corpus": lang, "year_start": 1800, "year_end": 2022, "smoothing": 0, "case_insensitive": "true"},
                min_interval=1.5, space20=" - " in q)
        ser = [x for x in d if x["ngram"].endswith("(All)")] or d
        if not ser:
            print("EMPTY", lang, q)
            continue
        ts = ser[0]["timeseries"]
        for i, v in enumerate(ts):
            rows.append(dict(source="ngram", lang=lang, country="", term=term, period=1800 + i, count=None,
                             total=None, rate=v * 1e6, concept=concept))
    write_tidy(pd.DataFrame(rows), "ngram.csv")
    print("rows", len(rows))


if __name__ == "__main__":
    main()
