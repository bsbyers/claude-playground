"""Cultural lag: when 'agentic' took off in each kind of source and language, quarterly 2022–2026 (to 2026 Q3).
Each row is scaled to its own peak quarter. Open dot = first quarter at 5% of peak (first signal); filled dot = 50%.
Inputs: data/clean/lag_monthly.csv (pull_lag.py) and Google Trends 'agentic AI' (one shared scale) from data/clean/trends.csv.
Excluded: US Federal Register (its search stems 'agentic' to 'agent'/'agency'); The Guardian (test key refused).
Quarterly sums smooth OpenAlex's January artefact (year-only publication dates are filed under 1 January).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
TYPE_COL = {"tech forum": "#ec4647", "academic": "#1757ac", "search": "#00b894", "news": "#f2a600", "reference": "#8a8a8a"}
MOMENTS = [("2023-03-30", "AutoGPT"), ("2024-03-20", "Ng: 'agentic\nworkflows'"), ("2024-10-21", "Gartner:\ntop trend"), ("2025-01-23", "Operator")]
ROWS = [  # (block, label, source, lang, term-or-geo, type)
    ("English", "Hacker News comments", "hn_comment", "en", "agentic", "tech forum"),
    ("English", "Hacker News stories", "hn_story", "en", "agentic", "tech forum"),
    ("English", "News (GDELT)", "gdelt", "en", "agentic", "news"),
    ("English", "Google searches, US", "trends", "US", None, "search"),
    ("English", "Papers, computer science", "openalex", "en", "agentic (CS)", "academic"),
    ("English", "Papers, all fields", "openalex", "en", "agentic", "academic"),
    ("English", "Wikipedia views", "wikipedia_en", "en", None, "reference"),
    ("Other languages", "Google searches, France", "trends", "FR", None, "search"),
    ("Other languages", "Google searches, Switzerland", "trends", "CH", None, "search"),
    ("Other languages", "Google searches, Italy", "trends", "IT", None, "search"),
    ("Other languages", "Google searches, Germany", "trends", "DE", None, "search"),
    ("Other languages", "Wikipedia views, German", "wikipedia_de", "de", None, "reference"),
    ("Other languages", "Papers, German (agentisch)", "openalex", "de", "agentisch", "academic"),
    ("Other languages", "Wikipedia views, French", "wikipedia_fr", "fr", None, "reference"),
]


def load():
    d = pd.read_csv(C / "lag_monthly.csv"); d["month"] = pd.to_datetime(d.month)
    t = pd.read_csv(C / "trends.csv")
    t = t[(t.file == "xc_agentic_loan") & (t.term == "agentic AI")].copy()
    t["month"] = pd.to_datetime(t.period).dt.to_period("M").dt.to_timestamp()
    t = t.groupby(["geo", "month"]).interest.mean()
    return d, t


def quarterly(s):
    q = s.resample("QS").sum()
    return q[(q.index >= "2022-01-01") & (q.index < "2026-10-01")]


def main():
    d, t = load()
    data = []
    for block, label, src, lang, key, typ in ROWS:
        if src == "trends":
            s = t.loc[lang]
        else:
            g = d[(d.source == src) & (d.lang == lang)]
            if key:
                g = g[g.term == key]
            s = g.set_index("month")["count"]
        q = quarterly(s)
        q = q / q.max()
        first = q[q >= 0.05].index.min(); half = q[q >= 0.5].index.min()
        data.append((block, label, typ, q, first, half))
    fig, ax = plt.subplots(figsize=(13.5, 11.5))
    y, out, prev_block = 0, [], None
    for block, label, typ, q, first, half in data:
        if block != prev_block:
            y -= 0.7 if prev_block else 0
            ax.text(pd.Timestamp("2021-08-01"), y + 0.55, block, fontsize=12.5, fontweight="bold", color=TEXT, ha="right")
            prev_block = block
        col = TYPE_COL[typ]
        ax.fill_between(q.index + pd.Timedelta(days=45), y, y + 0.8 * q.values, color=col, alpha=0.30, lw=0)
        ax.plot(q.index + pd.Timedelta(days=45), y + 0.8 * q.values, color=col, lw=1.5)
        for when, filled in ((first, False), (half, True)):
            ax.plot([when + pd.Timedelta(days=45)], [y + 0.2], "o", ms=8, mec=col, mfc=col if filled else "white", mew=1.8, zorder=4)
        ax.text(pd.Timestamp("2021-12-15"), y + 0.25, label, ha="right", va="center", fontsize=11, color=TEXT)
        ql = lambda ts: f"{ts.year} Q{(ts.month - 1) // 3 + 1}"
        ax.text(pd.Timestamp("2026-10-20"), y + 0.25, f"{ql(first)} → {ql(half)}", ha="left", va="center", fontsize=10.5, color=col)
        out += [dict(block=block, series=label, type=typ, quarter=k.date(), scaled=v, first_5pct=first.date(), half=half.date())
                for k, v in q.items()]
        y -= 1
    top = 1.0
    for k, (dte, lab) in enumerate(MOMENTS):
        ax.axvline(pd.Timestamp(dte), color="#9a9a9a", lw=0.8, ls=":", zorder=0)
        ax.text(pd.Timestamp(dte), top + (0.42 if k == 2 else 0), lab, ha="right" if k == 2 else ("left" if k == 3 else "center"),
                va="bottom", fontsize=9.5, color=TEXT2)
    ax.text(pd.Timestamp("2026-10-20"), top, "first signal →\nhalf of peak", fontsize=9.5, color=TEXT2, va="bottom")
    ax.set_xlim(pd.Timestamp("2022-01-01"), pd.Timestamp("2026-10-15"))
    ax.set_ylim(y + 0.6, 2.2)
    ax.set_yticks([]); ax.grid(axis="y", visible=False); ax.spines["left"].set_visible(False)
    for k, (typ, col) in enumerate(TYPE_COL.items()):
        ax.text(0.01 + 0.13 * k, -0.075, f"■ {typ}", transform=ax.transAxes, fontsize=10.5, color=col)
    frame(fig, "No long cultural lag in English: forums, news, search and papers took off within the same two quarters. "
               "The laggards are reference pages and research in other languages",
          sub="When 'agentic' took off, by kind of source and language. Each row is scaled to its own peak quarter. Open dot: "
              "first quarter at 5% of peak (first signal); filled dot: half of peak. Dotted lines: verified moments.",
          source="Sources: Hacker News (Algolia), GDELT news, Google Trends ('agentic AI', one shared scale), OpenAlex, Wikimedia "
                 "pageviews ('AI agent' article and its language versions). The US Federal Register was dropped (its search also "
                 "matches 'agent' and 'agency'). Quarterly sums, 2022 Q1 to 2026 Q3.", top=0.86, extra_bottom_pt=24)
    fig.subplots_adjust(left=0.25, right=0.84)
    save(fig, "F22_cultural_lag", pd.DataFrame(out))
    for block, label, typ, q, first, half in data:
        print(f"{label:32s} first {first.date()}  half {half.date()}")


if __name__ == "__main__":
    main()
