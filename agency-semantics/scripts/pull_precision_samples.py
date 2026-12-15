"""Samples for hand precision checks (SPEC §4): 30 hits per term per source. Saved to data/clean/sense_samples/precision_*.csv"""
import html
import json
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import MAILTO, get  # noqa: E402

OUT = Path(__file__).parents[1] / "data/clean/sense_samples"


def hn(term, n=30):
    d = get("hn", "https://hn.algolia.com/api/v1/search", {"query": f'"{term}"', "tags": "comment", "hitsPerPage": n, "advancedSyntax": "true",
                                                         "typoTolerance": "false", "numericFilters": "created_at_i>=1704067200"}, min_interval=0.2)
    rows = []
    for h in d["hits"]:
        t = re.sub(r"<[^>]+>", " ", html.unescape(h.get("comment_text") or ""))
        m = re.search(re.escape(term).replace(r"\ ", r"[\s-]"), t, re.I)
        ctx = t[max(0, m.start() - 160): m.end() + 120] if m else t[:280]
        rows.append(dict(source="hn_comment", term=term, id=h["objectID"], created=h.get("created_at", "")[:10], context=ctx.replace("\n", " ")))
    return rows


def oa(term, lang, n=30):
    d = get("openalex", "https://api.openalex.org/works", {"filter": f'title_and_abstract.search.exact:"{term}",language:{lang},from_publication_date:2023-01-01',
                                                            "per_page": n, "sample": n, "seed": 3, "select": "id,title,abstract_inverted_index", "mailto": MAILTO})
    rows = []
    for w in d["results"]:
        ab = w.get("abstract_inverted_index") or {}
        t = (w.get("title") or "") + ". " + " ".join(x for _, x in sorted((p, k) for k, ps in ab.items() for p in ps))
        m = re.search(re.escape(term), t, re.I)
        ctx = t[max(0, m.start() - 160): m.end() + 120] if m else t[:280]
        rows.append(dict(source=f"openalex_{lang}", term=term, id=w["id"], created="", context=ctx))
    return rows


def main():
    rows = []
    for t in ["high agency", "sovereign AI", "agentic"]:
        rows += hn(t)
    for t, l in [("high agency", "en"), ("sovereign AI", "en"), ("digitale Souveränität", "de"), ("souveraineté numérique", "fr"), ("KI-Agenten", "de")]:
        rows += oa(t, l)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "precision_samples.csv", index=False)
    for (s, t), g in df.groupby(["source", "term"], sort=False):
        print(f"\n### {s} | {t} (n={len(g)})")
        for i, r in enumerate(g.itertuples()):
            print(i, r.context[:230])


if __name__ == "__main__":
    main()
