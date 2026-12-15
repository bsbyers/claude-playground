"""F6 — Who said it first, Europe or the US? Tech sense of 'sovereign' by author-institution country (OpenAlex)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save, stack_labels

C = Path(__file__).parents[1] / "data/clean"
COL = {"US": "#257de0", "EU27": "#6a4ce2"}
GREY = "#b9b9b9"


def crossings(d, fam, thresholds=(0.25, 1.0, 2.0)):
    out = []
    for reg, g in d[d.term == fam].groupby("country"):
        s = g.set_index("period").rate
        for th in thresholds:
            yrs = s[s >= th].index
            out.append(dict(family=fam, region=reg, threshold=th, first_year=int(yrs.min()) if len(yrs) else None))
    return pd.DataFrame(out)


def main():
    d = pd.read_csv(C / "openalex_regions.csv")
    fams = [("data/digital sovereignty", "Digital / data sovereignty (EN, DE, FR phrasings)"), ("agent", "Agent family (agentic, AI agent, KI-Agent, agentique)")]
    fig, axes = plt.subplots(1, 3, figsize=(14, 5.4), gridspec_kw=dict(width_ratios=[1, 1, 0.8], wspace=0.55))
    for ax, (fam, title) in zip(axes[:2], fams):
        g = d[(d.term == fam) & d.period.between(2012, 2026)]
        labs = []
        for reg, s in g.groupby("country"):
            s = s.set_index("period").rate
            col = COL.get(reg, GREY)
            ax.plot(s.index, s.values, color=col, lw=2.2 if reg in COL else 1.1, zorder=3 if reg in COL else 2)
            labs.append((s.iloc[-1], reg, col))
        ax.set_yscale("log"); ax.set_ylim(0.02, 120 if fam == "agent" else 10); ax.set_xlim(2012, 2026)
        top = ax.get_ylim()[1]
        import numpy as np
        # stack labels in log space
        lg = [(np.log10(max(y, 0.021)), t, c) for y, t, c in labs]
        lg = sorted(lg)
        ys = [v[0] for v in lg]
        for i in range(1, len(ys)):
            ys[i] = max(ys[i], ys[i - 1] + 0.11)
        for (y0, t, c), y in zip(lg, ys):
            ax.plot([2026, 2026.35, 2026.6], [10 ** y0, 10 ** y, 10 ** y], color=c, lw=0.8, clip_on=False)
            ax.text(2026.75, 10 ** y, t, fontsize=9.5, va="center", color=TEXT, fontweight="bold" if t in COL else "normal", clip_on=False)
        ax.set_title(title, fontsize=11)
        ax.set_ylabel("papers per 10,000 from that region (log)")
    axes[0].axvline(2019.8, color="#9a9a9a", lw=0.7); axes[0].text(2019.9, 0.025, "Gaia-X", fontsize=9, color=TEXT2)
    axes[0].axvline(2024.1, color="#9a9a9a", lw=0.7); axes[0].text(2024.2, 0.025, "Huang:\n'sovereign AI'", fontsize=9, color=TEXT2)
    cr = pd.concat([crossings(d, "data/digital sovereignty"), crossings(d, "agent", (1.0, 5.0, 20.0))])
    ax = axes[2]
    sub = cr[cr.family == "data/digital sovereignty"]
    regs = ["DE", "FR", "EU27", "CH", "GB", "US", "IN", "CN"]
    for i, reg in enumerate(regs):
        for j, th in enumerate([0.25, 1.0, 2.0]):
            y = sub[(sub.region == reg) & (sub.threshold == th)].first_year.iloc[0]
            if pd.notna(y):
                ax.plot([y], [i], "o", ms=[5, 7.5, 10][j], color=COL.get(reg, "#8f8f8f"), mfc=["white", COL.get(reg, "#8f8f8f"), COL.get(reg, "#8f8f8f")][j],
                        mew=1.4, alpha=[1, 0.75, 1][j])
        ax.text(2015.6, i, reg, va="center", ha="right", fontsize=10.5, color=TEXT)
    ax.set_yticks([]); ax.set_ylim(len(regs) - 0.4, -0.8); ax.set_xlim(2016, 2027); ax.spines["left"].set_visible(False)
    ax.set_title("First year above 0.25 / 1 / 2 per 10k\n(digital / data sovereignty)", fontsize=11)
    ax.text(2016.1, -0.75, "○ 0.25   ● 1.0   ⬤ 2.0", fontsize=9.5, color=TEXT2)
    frame(fig, "Europe named digital sovereignty years before the US did: German-affiliated papers used it at 4× the US rate\n"
               "in 2018 and 8× in 2022. The agent vocabulary runs the other way, led by the US",
          "Exact-phrase matches in titles+abstracts by author-institution country, per 10,000 papers from that country. The US crossed each "
          "threshold 2–4 years after Germany and France. 'Sovereign AI' as an exact phrase is too rare to rank (≤28 papers per region in 2026).",
          "Source: OpenAlex (any language; a paper counts for every country among its authors). 2026 = year to date. "
          "GDELT news series, the planned source for monthly lead–lag, were rate-limited from this environment (see FINDINGS 'Not done').")
    fig.subplots_adjust(left=0.06, right=0.98)
    save(fig, "F6_who_said_it_first", pd.concat([d, cr]))


if __name__ == "__main__":
    main()
