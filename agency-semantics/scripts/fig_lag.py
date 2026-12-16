"""Cultural lag: when 'agentic' took off in each kind of source (English unless noted), monthly 2022-01 → 2026-11.
Each row is scaled to its own peak (3-month rolling mean); rows are sorted by the month they first reached half of it.
Inputs: data/clean/lag_monthly.csv (pull_lag.py) and Google Trends 'agentic AI' (US) from data/clean/trends.csv.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
TYPE_COL = {"tech forum": "#ec4647", "academic": "#1757ac", "search": "#00b894", "news": "#f2a600", "policy": "#6a4ce2",
            "reference": "#9a9a9a"}
MOMENTS = [("2023-03-30", "AutoGPT"), ("2024-03-20", "Ng: 'agentic\nworkflows'"), ("2024-10-21", "Gartner"), ("2025-01-23", "Operator")]
LABEL = {"hn_story": "Hacker News stories", "hn_comment": "Hacker News comments", "openalex": "research papers",
         "guardian": "The Guardian", "gdelt": "news (GDELT)", "federal_register": "US Federal Register", "wikipedia": "Wikipedia views",
         "trends": "Google searches (US)"}


def series():
    d = pd.read_csv(C / "lag_monthly.csv")
    d = d[d.term.astype(str).str.fullmatch(r"agentic|agentic \(CS\)") | d.source.str.contains("wikipedia", case=False)]
    t = pd.read_csv(C / "trends.csv")
    t = t[(t.file == "xc_agentic_loan") & (t.geo == "US") & (t.term == "agentic AI")].copy()
    t["month"] = pd.to_datetime(t.period).dt.strftime("%Y-%m")
    t = t.groupby("month").interest.mean().reset_index().rename(columns={"interest": "count"})
    t["source"], t["source_type"], t["lang"], t["term"] = "trends", "search", "en", "agentic AI"
    return pd.concat([d, t], ignore_index=True)


def main():
    d = series()
    d["month"] = pd.to_datetime(d.month)
    d = d[(d.month >= "2022-01-01") & (d.month <= "2026-11-30")]
    rows, out = [], []
    for (src, typ, lang, term), g in d.groupby(["source", "source_type", "lang", "term"]):
        s = g.set_index("month")["count"].sort_index().rolling(3, min_periods=1).mean()
        if s.max() <= 0 or g["count"].sum() < 20:
            continue
        s = s / s.max()
        half = s[s >= 0.5].index.min(); tenth = s[s >= 0.1].index.min()
        name = LABEL.get(src.split("_")[0] if src.startswith("wikipedia") else src, src)
        if lang != "en":
            name += f" ({lang.upper()})"
        if term == "agentic (CS)":
            name = "research papers, computer science"
        rows.append((half, tenth, name, typ, s))
    rows.sort(key=lambda r: r[0])
    fig, ax = plt.subplots(figsize=(13, 0.75 * len(rows) + 3.2))
    for i, (half, tenth, name, typ, s) in enumerate(rows):
        y = -i
        col = TYPE_COL.get(typ, "#999999")
        ax.fill_between(s.index, y, y + 0.8 * s.values, color=col, alpha=0.35, lw=0, step="mid")
        ax.plot(s.index, y + 0.8 * s.values, color=col, lw=1.4)
        ax.plot([half], [y + 0.4], "o", color=col, ms=7, mec="white", zorder=4)
        ax.text(pd.Timestamp("2021-12-10"), y + 0.3, name, ha="right", va="center", fontsize=11.5, color=TEXT)
        ax.text(pd.Timestamp("2026-12-20"), y + 0.3, f"half-peak {half:%b %Y}", ha="left", va="center", fontsize=10.5, color=col)
        out += [dict(series=name, type=typ, month=k.date(), scaled=v, half_peak=half.date(), tenth_peak=tenth.date()) for k, v in s.items()]
    for k, (dte, lab) in enumerate(MOMENTS):
        ax.axvline(pd.Timestamp(dte), color="#9a9a9a", lw=0.8, ls=":", zorder=0)
        ax.text(pd.Timestamp(dte), 1.05 + (0.45 if k == 2 else 0), lab, ha="center", va="bottom", fontsize=9.5, color=TEXT2)
    ax.set_xlim(pd.Timestamp("2022-01-01"), pd.Timestamp("2026-12-01"))
    ax.set_ylim(-len(rows) + 0.6, 1.9)
    ax.set_yticks([]); ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    seen = []
    for _, _, _, typ, _ in rows:
        if typ not in seen:
            seen.append(typ)
    for k, typ in enumerate(seen):
        ax.text(1.0, -0.06 - 0.045 * k, f"■ {typ}", transform=ax.transAxes, ha="right", fontsize=10, color=TYPE_COL.get(typ, "#999"))
    frame(fig, "HEADLINE",
          sub="Monthly uses of 'agentic' in each kind of source, each row scaled to its own peak (3-month average). "
              "Rows are sorted by the month they reached half their peak (dot).",
          source="Sources: Hacker News (Algolia), OpenAlex, The Guardian Open Platform, GDELT, US Federal Register, Wikimedia "
                 "pageviews, Google Trends; pulled 16 Dec 2026. 2026 = to November.", top=0.86)
    fig.subplots_adjust(left=0.24, right=0.86)
    save(fig, "F22_cultural_lag", pd.DataFrame(out))
    for half, tenth, name, typ, s in rows:
        print(f"{name:40s} {typ:11s} 10%: {tenth:%Y-%m}  50%: {half:%Y-%m}")


if __name__ == "__main__":
    main()
