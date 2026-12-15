"""RQ6b inset: do 'high agency' comments on HN co-occur with AI / agent talk? (Algolia AND semantics.)
Output: data/clean/hn_highagency_overlap.csv
"""
import calendar
import datetime as dt
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get  # noqa: E402

Q = {"all": '"high agency"', "with AI": '"high agency" AI', "with agent(s)": '"high agency" agents', "with agentic": '"high agency" agentic',
     "with LLM": '"high agency" LLM'}


def main():
    rows = []
    for y in range(2019, 2027):
        a = calendar.timegm(dt.datetime(y, 1, 1).timetuple())
        b = calendar.timegm(dt.datetime(y + 1, 1, 1).timetuple())
        for k, q in Q.items():
            n = get("hn", "https://hn.algolia.com/api/v1/search", {"query": q, "tags": "comment", "hitsPerPage": 0, "advancedSyntax": "true",
                                                                  "typoTolerance": "false", "numericFilters": f"created_at_i>={a},created_at_i<{b}"},
                    min_interval=0.2)["nbHits"]
            rows.append(dict(year=y, subset=k, count=n))
    d = pd.DataFrame(rows)
    d.to_csv(Path(__file__).parents[1] / "data/clean/hn_highagency_overlap.csv", index=False)
    print(d.pivot(index="year", columns="subset", values="count"))


if __name__ == "__main__":
    main()
