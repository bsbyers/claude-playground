"""Google Books Ngram: the non-AI senses of 'sovereignty' and 'agency' in print, EN / DE / FR, 1950–2022.

A corrective to the AI framing: which kinds of sovereignty and agency were books talking about before and
around the AI wave? Same endpoint and settings as pull_ngram.py (case-insensitive, no smoothing).
Output: data/clean/ngram_senses.csv (lang, word, domain, term, year, rate per million n-grams)
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get, write_tidy  # noqa: E402

# (lang, word, domain, term)
Q = [
    # English sovereignty
    ("en", "sovereignty", "food", "food sovereignty"), ("en", "sovereignty", "energy", "energy sovereignty"),
    ("en", "sovereignty", "health", "health sovereignty"), ("en", "sovereignty", "indigenous", "tribal sovereignty"),
    ("en", "sovereignty", "indigenous", "Indigenous sovereignty"), ("en", "sovereignty", "body", "bodily sovereignty"),
    ("en", "sovereignty", "data/digital", "data sovereignty"), ("en", "sovereignty", "data/digital", "digital sovereignty"),
    ("en", "sovereignty", "tech/AI", "technological sovereignty"), ("en", "sovereignty", "finance", "sovereign debt"),
    ("en", "sovereignty", "finance", "sovereign wealth fund"), ("en", "sovereignty", "finance", "monetary sovereignty"),
    ("en", "sovereignty", "state/legal", "national sovereignty"), ("en", "sovereignty", "state/legal", "state sovereignty"),
    ("en", "sovereignty", "state/legal", "popular sovereignty"), ("en", "sovereignty", "state/legal", "parliamentary sovereignty"),
    ("en", "sovereignty", "state/legal", "sovereign immunity"), ("en", "sovereignty", "Europe", "European sovereignty"),
    ("en", "sovereignty", "Europe", "strategic autonomy"), ("en", "sovereignty", "fringe", "sovereign citizen"),
    ("en", "sovereignty", "crypto/individual", "self-sovereign"), ("en", "sovereignty", "crypto/individual", "sovereign individual"),
    # German
    ("de", "sovereignty", "food", "Ernährungssouveränität"), ("de", "sovereignty", "energy", "Energiesouveränität"),
    ("de", "sovereignty", "data/digital", "Datensouveränität"), ("de", "sovereignty", "data/digital", "digitale Souveränität"),
    ("de", "sovereignty", "tech/AI", "technologische Souveränität"), ("de", "sovereignty", "state/legal", "nationale Souveränität"),
    ("de", "sovereignty", "state/legal", "Volkssouveränität"), ("de", "sovereignty", "state/legal", "staatliche Souveränität"),
    ("de", "sovereignty", "Europe", "europäische Souveränität"), ("de", "sovereignty", "Europe", "strategische Autonomie"),
    # French
    ("fr", "sovereignty", "food", "souveraineté alimentaire"), ("fr", "sovereignty", "energy", "souveraineté énergétique"),
    ("fr", "sovereignty", "health", "souveraineté sanitaire"), ("fr", "sovereignty", "data/digital", "souveraineté numérique"),
    ("fr", "sovereignty", "tech/AI", "souveraineté technologique"), ("fr", "sovereignty", "industrial", "souveraineté industrielle"),
    ("fr", "sovereignty", "state/legal", "souveraineté nationale"), ("fr", "sovereignty", "state/legal", "souveraineté populaire"),
    ("fr", "sovereignty", "Europe", "souveraineté européenne"), ("fr", "sovereignty", "Europe", "autonomie stratégique"),
    ("fr", "sovereignty", "finance", "dette souveraine"), ("fr", "sovereignty", "finance", "fonds souverain"),
    # agency, human vs machine
    ("en", "agency", "human", "human agency"), ("en", "agency", "human", "sense of agency"), ("en", "agency", "human", "moral agency"),
    ("en", "agency", "human", "political agency"), ("en", "agency", "human", "collective agency"), ("en", "agency", "human", "women's agency"),
    ("en", "agency", "body", "bodily autonomy"), ("en", "agency", "machine", "autonomous agents"), ("en", "agency", "machine", "intelligent agents"),
    ("en", "agency", "machine", "software agents"), ("en", "agency", "plain", "agentic"),
    ("de", "agency", "human", "Handlungsfähigkeit"), ("de", "agency", "human", "Selbstwirksamkeit"), ("de", "agency", "human", "Handlungsmacht"),
    ("de", "agency", "machine", "intelligente Agenten"), ("de", "agency", "machine", "Softwareagenten"),
    ("fr", "agency", "human", "capacité d'agir"), ("fr", "agency", "human", "agentivité"), ("fr", "agency", "machine", "agents intelligents"),
]


def main():
    rows = []
    for lang, word, domain, term in Q:
        q = term.replace("'", " ' ") if lang == "fr" else term.replace("'s", " 's")
        d = get("ngram", "https://books.google.com/ngrams/json",
                {"content": q, "corpus": lang, "year_start": 1950, "year_end": 2022, "smoothing": 0, "case_insensitive": "true"},
                min_interval=1.5)
        ser = [x for x in d if x["ngram"].endswith("(All)")] or d
        if not ser:
            print("EMPTY", lang, term, flush=True)
            continue
        for i, v in enumerate(ser[0]["timeseries"]):
            rows.append(dict(lang=lang, word=word, domain=domain, term=term, year=1950 + i, rate=v * 1e6))
        print(lang, term, round(max(ser[0]["timeseries"]) * 1e6, 4), flush=True)
    write_tidy(pd.DataFrame(rows), "ngram_senses.csv")


if __name__ == "__main__":
    main()
