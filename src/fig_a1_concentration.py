"""Figure A1. Share of DoD prime contract dollars held by the largest 5, 10, 25 and 100 parents.

Reads outputs/figures/a1_concentration.csv only. Primary bases: report_parent for the
DD350 era, contemporaneous_parent for FPDS, scope all. The two eras are drawn as separate
line segments with a shaded gap; they are not spliced.

Writes outputs/figures/a1_concentration.png and a1_concentration_chart.csv (the exact
points plotted). Draft until all years are transcribed.
Usage: python3 -I src/fig_a1_concentration.py
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIG = ROOT / "outputs" / "figures"
SERIES = [("cr5", "Top 5", "#257de0"), ("cr10", "Top 10", "#f47230"),
          ("cr25", "Top 25", "#00b894"), ("cr100", "Top 100", "#6a4ce2")]


def main():
    d = pd.read_csv(FIG / "a1_concentration.csv")
    d = d[(d.scope == "all") & d.basis.isin(["report_parent", "contemporaneous_parent"])]
    plot = d[["fiscal_year", "era", "cr5", "cr10", "cr25", "cr100"]].sort_values("fiscal_year")
    plot.to_csv(FIG / "a1_concentration_chart.csv", index=False)

    first_fpds = plot[plot.era == "FPDS_obligations"].fiscal_year.min()
    last_dd = plot[plot.era == "DD350_awards"].fiscal_year.max()
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
    for col, label, color in SERIES:
        for era, g in plot.groupby("era"):
            # break the line wherever years are missing
            g = g.set_index("fiscal_year").reindex(range(g.fiscal_year.min(), g.fiscal_year.max() + 1))
            ax.plot(g.index, g[col], color=color, lw=2, label=label if era == "FPDS_obligations" else None)
        last = plot[plot.era == "FPDS_obligations"].iloc[-1]
        ax.annotate(f"{label} {last[col]:.0f}%", (last.fiscal_year, last[col]), xytext=(6, 0),
                    textcoords="offset points", va="center", fontsize=8, color="#191919")
    ax.axvspan(last_dd + 0.5, first_fpds - 0.5, color="#e9e9e9", zorder=0)
    ax.text((last_dd + first_fpds) / 2, 3, f"FY{last_dd + 1}-{first_fpds - 1}\nno data yet;\nDD350 and FPDS\nnot comparable", ha="center",
            fontsize=7, color="#666666")
    ax.text(last_dd, 96, "DD350 net awards", ha="right", fontsize=8, color="#666666")
    ax.text(first_fpds, 96, "FPDS net obligations", ha="left", fontsize=8, color="#666666")
    ax.set_ylim(0, 100)
    ax.set_xlim(plot.fiscal_year.min() - 1, plot.fiscal_year.max() + 9)
    ax.set_ylabel("Percent of DoD prime contract dollars")
    ax.grid(axis="y", color="#e5e5e5", lw=0.6)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    r60 = plot[plot.fiscal_year == 1960].iloc[0]
    r26 = plot[plot.fiscal_year == plot.fiscal_year.max()].iloc[0]
    ax.set_title(f"DRAFT. Top five held {r60.cr5:.1f}% of DoD prime awards in FY1960 and "
                 f"{r26.cr5:.1f}% of obligations in FY{int(r26.fiscal_year)}",
                 fontsize=10, loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0.0, 0.93), ncol=4)
    fig.text(0.01, 0.01,
             "Source. DoD/WHS 100 Companies reports FY1958-97 from IA scans, keyed per docs/TRANSCRIPTION.md, denominator as printed. "
             "USAspending award data FY2001-26, awarding agency DoD,\ncontemporaneous parent per PREREG A-1. "
             "Shaded years are missing or break between DD350 awards and FPDS obligations; the two eras are not spliced.",
             fontsize=6, color="#666666")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(FIG / "a1_concentration.png")
    print("saved")


if __name__ == "__main__":
    main()
