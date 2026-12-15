"""Hacker News (Algolia): monthly exact-phrase counts in story titles and in comments.

Denominator: items created per month, from the difference in sequential HN item IDs at
month boundaries (Algolia's own nbHits for an empty query is approximate).
Output: data/clean/hn_terms.csv (rate = hits per 100k HN items that month).
"""
import calendar
import datetime as dt
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get, write_tidy  # noqa: E402

BASE = "https://hn.algolia.com/api/v1/search"
TERMS = {
    "agentic": ['"agentic"'], "AI agent(s)": ['"AI agent"', '"AI agents"'], "agentic AI": ['"agentic AI"'],
    "high agency": ['"high agency"', '"high-agency"'], "human agency": ['"human agency"'],
    "sovereign AI": ['"sovereign AI"'], "sovereign cloud": ['"sovereign cloud"'],
    "digital sovereignty": ['"digital sovereignty"'], "data sovereignty": ['"data sovereignty"'],
    "tech sovereignty": ['"tech sovereignty"', '"technological sovereignty"'],
    "sovereign debt": ['"sovereign debt"'], "sovereign wealth fund": ['"sovereign wealth fund"'],
    "self-determination": ['"self-determination"'],
}
FAMILY = {"agentic": "agent", "AI agent(s)": "agent", "agentic AI": "agent", "high agency": "trait",
          "human agency": "trait", "sovereign debt": "baseline", "sovereign wealth fund": "baseline",
          "self-determination": "ladder"}


def months(start=(2016, 1), end=(2026, 12)):
    y, m = start
    while (y, m) <= end:
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def ts(y, m):
    return calendar.timegm(dt.datetime(y, m, 1).timetuple())


def nb(query, tag, a, b, title_only):
    p = {"query": query, "tags": tag, "hitsPerPage": 0, "advancedSyntax": "true", "typoTolerance": "false",
         "numericFilters": f"created_at_i>={a},created_at_i<{b}"}
    if title_only:
        p["restrictSearchableAttributes"] = "title"
    return get("hn", BASE, p, min_interval=0.15)["nbHits"]


def last_id_before(t):
    d = get("hn", "https://hn.algolia.com/api/v1/search_by_date",
            {"tags": "comment", "hitsPerPage": 1, "numericFilters": f"created_at_i<{t}"}, min_interval=0.15)
    return int(d["hits"][0]["objectID"])


def main():
    today = dt.date(2026, 12, 15)
    ms = list(months())
    bounds = [ts(y, m) for y, m in ms] + [ts(2027, 1)]
    now = calendar.timegm(dt.datetime(2026, 12, 15).timetuple())
    ids = [last_id_before(min(b, now)) for b in bounds]
    rows = []
    for i, (y, m) in enumerate(ms):
        a, b = bounds[i], bounds[i + 1]
        total = ids[i + 1] - ids[i]
        for term, qs in TERMS.items():
            for tag, title_only in (("story", True), ("comment", False)):
                # OR across variants: Algolia advancedSyntax has no OR, so sum variants (overlap is negligible)
                c = sum(nb(q, tag, a, b, title_only) for q in qs)
                rows.append(dict(source=f"hn_{tag}", lang="en", country="", term=term, period=f"{y}-{m:02d}",
                                 count=c, total=total, rate=c / total * 1e5 if total else None,
                                 family=FAMILY.get(term, "sovereign_tech")))
        print(y, m, total, flush=True)
    df = pd.DataFrame(rows)
    df.loc[df.period == "2026-12", "partial"] = "to 2026-12-15"
    write_tidy(df, "hn_terms.csv")


if __name__ == "__main__":
    main()
