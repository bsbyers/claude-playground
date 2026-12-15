"""Load the social-media layer when it arrives: Grok's X exports (social/x/*.csv) and manual Google Trends CSVs (social/trends/*.csv).
Writes tidy tables next to the other clean data. Safe to run before the files exist (does nothing)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

ROOT = Path(__file__).parents[1]


def trends():
    rows = []
    for p in sorted((ROOT / "social/trends").glob("*.csv")):
        df = pd.read_csv(p, skiprows=1)  # Google's export has a category line first
        df = df.rename(columns={df.columns[0]: "period"})
        for col in df.columns[1:]:
            term, _, geo = col.partition(": ")
            v = pd.to_numeric(df[col].astype(str).str.replace("<1", "0.5"), errors="coerce")
            rows += [dict(source="google_trends", file=p.stem, term=term, geo=geo.strip("()"), period=per, interest=x) for per, x in zip(df.period, v)]
    if rows:
        pd.DataFrame(rows).to_csv(ROOT / "data/clean/trends.csv", index=False)
    return len(rows)


def x():
    d = ROOT / "social/x"
    out = {}
    for name in ("x_volume", "x_posts", "x_coded"):
        p = d / f"{name}.csv"
        if p.exists():
            out[name] = pd.read_csv(p, dtype={"post_id": str})
    if "x_posts" in out and "x_coded" in out:
        m = out["x_posts"].merge(out["x_coded"], on="post_id", how="left")
        ver = d / "x_verification.csv"  # post-ID timestamp + X oEmbed check, done once on 15 Dec 2026
        if ver.exists():
            m = m.merge(pd.read_csv(ver, dtype={"post_id": str}), on="post_id", how="left")
        m.to_csv(ROOT / "data/clean/x_posts_coded.csv", index=False)
    if "x_volume" in out:
        out["x_volume"].to_csv(ROOT / "data/clean/x_volume.csv", index=False)
    return {k: len(v) for k, v in out.items()}


if __name__ == "__main__":
    print("trends rows:", trends(), "| x:", x())
