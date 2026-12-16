"""Job postings (Hacker News 'Who is hiring?', 2018–2026): startups ask humans to be 'high agency' while the product is 'agentic'.
Left: share of monthly postings using each phrase (6-month window), product words and people words. Right: US vs Europe postings, 2025–26.
Output: figures/F26_jobs_high_agency.*"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
HUMAN, MACHINE, GREY, EU, US = "#6a4ce2", "#ec4647", "#9a9a9a", "#0e3d7e", "#ec4647"
MACH = [("agentic", "'agentic'", MACHINE, 3.2), ("AI agent(s)", "'AI / LLM agents'", "#f29a9a", 2.4)]
PEOPLE = [("high agency", "'high agency'", HUMAN, 3.2), ("self-starter", "'self-starter'", GREY, 2.4)]


def main():
    d = pd.read_csv(C / "jobs_hn_monthly.csv")
    d["month"] = pd.to_datetime(d.month)
    d = d.set_index("month").sort_index()
    fig = plt.figure(figsize=(15, 8.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[2.3, 1], wspace=0.3, hspace=0.45)
    axm, axp, bx = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])
    out = []
    for ax, lines, title in ((axm, MACH, "The product: words for the software"), (axp, PEOPLE, "The people: words asked of the hire")):
        for key, lab, col, lw in lines:
            share = (d[key].rolling(6, min_periods=3).sum() / d.postings.rolling(6, min_periods=3).sum() * 100)
            ax.plot(share.index, share.values, color=col, lw=lw)
            dy = -16 if key == "AI agent(s)" else (6 if key == "agentic" else 0)
            ax.annotate(lab, (share.index[-1], share.values[-1]), xytext=(8, dy), textcoords="offset points", va="center",
                        fontsize=11.5, color=col, fontweight="bold")
            out += [dict(series=key, month=k.date(), share_pct_6mo=round(v, 3)) for k, v in share.items()]
        ax.set_xlim(pd.Timestamp("2018-01-01"), pd.Timestamp("2028-09-01"))
        ax.spines["bottom"].set_bounds(mdates.date2num(pd.Timestamp("2018-01-01")), mdates.date2num(d.index.max()))
        ax.set_xticks(pd.to_datetime([f"{y}-01-01" for y in (2018, 2020, 2022, 2024, 2026)]), ["2018", "2020", "2022", "2024", "2026"])
        ax.set_ylabel("% of postings", fontsize=10.5)
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}%"))
        ax.set_title(title, fontsize=14, fontweight="bold", loc="left", color=TEXT)
    hi = d["high agency"].groupby(d.index.year).sum(); ss = d["self-starter"].groupby(d.index.year).sum()
    # right: where the phrases appear, 2025–26
    w = d.loc["2025-01":]
    rows = []
    for key, col in (("high agency", HUMAN), ("agentic", MACHINE)):
        for reg in ("US", "Europe"):
            k = f"{key} | {reg}"
            num = w[k].sum() if k in w else 0
            den = w[f"postings_{reg}"].sum()
            rows.append(dict(phrase=key, region=reg, share=num / den * 100 if den else 0, n=int(num), postings=int(den)))
    r = pd.DataFrame(rows)
    xs = {("high agency", "US"): 0, ("high agency", "Europe"): 1.1, ("agentic", "US"): 3.0, ("agentic", "Europe"): 4.1}
    for _, x in r.iterrows():
        xx = xs[(x.phrase, x.region)]
        bx.bar(xx, x.share, width=0.8, color=US if x.region == "US" else EU, alpha=0.9)
        bx.text(xx, x.share + 0.1, f"{x.share:.1f}%", ha="center", va="bottom", fontsize=11.5, color=TEXT, fontweight="bold")
        bx.text(xx, x.share + 0.55, f"{x.n} of {x.postings:,}", ha="center", va="bottom", fontsize=9, color=TEXT2)
    bx.set_xticks([0, 1.1, 3.0, 4.1], ["US", "Europe", "US", "Europe"])
    bx.text(0.55, 2.3, "'high agency'", ha="center", fontsize=12.5, color=HUMAN, fontweight="bold")
    bx.text(3.55, r.share.max() + 1.4, "'agentic'", ha="center", fontsize=12.5, color=MACHINE, fontweight="bold")
    bx.set_ylim(0, r.share.max() * 1.35); bx.grid(axis="x", visible=False)
    bx.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}%"))
    bx.set_title("US vs Europe postings, 2025–26", fontsize=14, fontweight="bold", loc="left", color=TEXT)
    frame(fig, "Startups ask people to be 'high agency' while they build 'agentic' software: the human word and the machine word "
               "rose in job ads together",
          sub="Hacker News 'Who is hiring?' threads, one post per job opening, Jan 2018 to Dec 2026. Region from the post's "
              "header line (company | role | location); remote-only posts are left out of the right panel. Posts a year: 'self-starter' "
              "72 (2018) to 6 (2026); 'high agency' 0 to 21.",
          source="Source: Hacker News via the public Algolia API (top-level comments in the monthly 'Ask HN: Who is hiring?' "
                 "threads), phrases matched by regular expressions (scripts/pull_jobs.py). HN skews to US software startups; "
                 "an illustration of startup hiring language, not of the labour market. Counts for 'high agency' are small (68 posts in all).",
          top=0.80, extra_bottom_pt=0)
    save(fig, "F26_jobs_high_agency", pd.concat([pd.DataFrame(out), r.assign(series="region 2025-26")], ignore_index=True))


if __name__ == "__main__":
    main()
