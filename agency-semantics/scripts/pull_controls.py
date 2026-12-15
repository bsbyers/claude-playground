"""Control words for the 2025–26 OpenAlex jump: does every abstract word rise, or only 'sovereign'/'agency'?
Output: data/clean/openalex_controls.csv (lang, term, year, count, total, rate_per_10k)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pandas as pd
from common import CLEAN, MAILTO, get

C = {"en": ["democracy", "resilience", "autonomy", "security", "independence", "geopolitics", "dependency", "self-reliance", "sovereignty", "agency"],
     "de": ["Demokratie", "Resilienz", "Autonomie", "Sicherheit", "Abhängigkeit", "Souveränität"],
     "fr": ["démocratie", "résilience", "autonomie", "sécurité", "dépendance", "souveraineté"]}


def main():
    tot = pd.read_csv(CLEAN / "openalex_totals.csv")
    rows = []
    for lang, terms in C.items():
        for t in terms:
            d = get("openalex", "https://api.openalex.org/works", {"filter": f'title_and_abstract.search.exact:"{t}",language:{lang}',
                    "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
            for x in d["group_by"]:
                if x["key"].isdigit() and 2010 <= int(x["key"]) <= 2026:
                    rows.append(dict(lang=lang, term=t, year=int(x["key"]), count=x["count"]))
    df = pd.DataFrame(rows).merge(tot.rename(columns={"period": "year"}), on=["lang", "year"])
    df["rate_per_10k"] = df["count"] / df["total"] * 1e4
    df.to_csv(CLEAN / "openalex_controls.csv", index=False)
    print(df.pivot_table(index=["lang", "term"], columns="year", values="rate_per_10k").loc[:, [2018, 2022, 2024, 2025, 2026]].round(2).to_string())


if __name__ == "__main__":
    main()
