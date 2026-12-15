"""Is English tech 'sovereignty' also a crypto idea? (The Sovereign Individual, 1997; self-sovereign identity; 'not your keys').
HN comments per month (Algolia) and OpenAlex papers per year for crypto-sovereignty phrases, next to the AI/state family.
Output: data/clean/crypto_sov.csv
"""
import calendar
import datetime as dt
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

from common import MAILTO, get

HN = {"self-sovereign": ['"self-sovereign"', '"self sovereign"'], "sovereign individual": ['"sovereign individual"'],
      "sovereignty + crypto": ['sovereignty bitcoin', 'sovereignty crypto', 'sovereignty blockchain'],
      "sovereign AI / cloud / digital": ['"sovereign AI"', '"sovereign cloud"', '"digital sovereignty"', '"data sovereignty"']}
OA = {"self-sovereign identity": '"self-sovereign identity"|"self sovereign identity"', "sovereign individual": '"sovereign individual"',
      "sovereignty + blockchain": '"sovereignty"', "sovereign AI / cloud / digital": '"sovereign AI"|"sovereign cloud"|"digital sovereignty"|"data sovereignty"'}


def hn_count(q, a, b):
    p = {"query": q, "tags": "comment", "hitsPerPage": 0, "typoTolerance": "false", "numericFilters": f"created_at_i>={a},created_at_i<{b}"}
    if '"' in q:
        p["advancedSyntax"] = "true"
    return get("hn", "https://hn.algolia.com/api/v1/search", p, min_interval=0.2)["nbHits"]


def main():
    rows = []
    for y in range(2010, 2027):
        a = calendar.timegm(dt.datetime(y, 1, 1).timetuple()); b = calendar.timegm(dt.datetime(y + 1, 1, 1).timetuple())
        for fam, qs in HN.items():
            rows.append(dict(source="hn_comment", family=fam, year=y, count=sum(hn_count(q, a, b) for q in qs)))
    for fam, phr in OA.items():
        f = f"title_and_abstract.search.exact:{phr}"
        if fam == "sovereignty + blockchain":
            f += ",title_and_abstract.search:blockchain|bitcoin|cryptocurrency"
        d = get("openalex", "https://api.openalex.org/works", {"filter": f, "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
        for x in d["group_by"]:
            if x["key"].isdigit() and 2010 <= int(x["key"]) <= 2026:
                rows.append(dict(source="openalex", family=fam, year=int(x["key"]), count=x["count"]))
    df = pd.DataFrame(rows)
    df.to_csv(Path(__file__).parents[1] / "data/clean/crypto_sov.csv", index=False)
    print(df.pivot_table(index=["source", "family"], columns="year", values="count", fill_value=0).loc[:, 2012:].astype(int).to_string())


if __name__ == "__main__":
    main()
