"""F11 — How is each language's ladder mix changing? 100% stacked area per language (+ Swiss parliament by language)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import RUNG5, TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
GROUPS = ["capacity", "choice & maturity", "self-government", "co-decision & power", "sovereignty"]


def main():
    d = pd.read_csv(C / "ladder_mix.csv")
    panels = [("openalex", "en", "English · papers"), ("openalex", "de", "German · papers"), ("openalex", "fr", "French · papers")]
    if (d.source == "swiss_parliament").any():
        panels += [("swiss_parliament", "de", "CH parliament · DE speeches"), ("swiss_parliament", "fr", "CH parliament · FR speeches")]
    fig, axes = plt.subplots(1, len(panels), figsize=(3.1 * len(panels) + 1.5, 5.2), sharey=True)
    for ax, (src, lang, title) in zip(np.atleast_1d(axes), panels):
        g = d[(d.source == src) & (d.lang == lang)].pivot(index="period", columns="group", values="share").reindex(columns=GROUPS).fillna(0)
        g = g.loc[2000 if src == "openalex" else 1999: 2026]
        bottom = np.zeros(len(g))
        for i, grp in enumerate(GROUPS):
            v = g[grp].values * 100
            ax.fill_between(g.index, bottom, bottom + v, color=RUNG5[i], lw=0)
            ax.plot(g.index, bottom + v, color="white", lw=1)
            bottom += v
        n = d[(d.source == src) & (d.lang == lang)].groupby("period")["count"].sum()
        ax.set_title(title, fontsize=11)
        ax.set_xlim(g.index.min(), 2026); ax.set_ylim(0, 100); ax.grid(False)
        sov = g["sovereignty"] * 100
        ax.text(2025.6, 100 - sov.iloc[-1] / 2, f"{sov.iloc[-1]:.0f}%", color="white", fontsize=10, ha="right", va="center", fontweight="bold")
        ax.text(g.index.min() + 0.5, 100 - sov.iloc[0] / 2, f"{sov.iloc[0]:.0f}%", color="white", fontsize=10, ha="left", va="center", fontweight="bold")
        ax.text(0.0, -0.11, f"n = {int(n.loc[g.index.min():].min()):,}–{int(n.loc[g.index.min():].max()):,} mentions/yr", transform=ax.transAxes, fontsize=9, color=TEXT2)
    axes[0].set_ylabel("share of ladder-rung mentions, %")
    # legend: rung order bottom → top, ordinal ramp
    for i, grp in enumerate(GROUPS):
        fig.patches.append(plt.Rectangle((0.83 + 0.0, 0.2 + i * 0.07), 0.012, 0.035, transform=fig.transFigure, color=RUNG5[i]))
        fig.text(0.847, 0.218 + i * 0.07, grp, fontsize=10, va="center", color=TEXT)
    fig.text(0.83, 0.2 + 5 * 0.07, "ladder rung (bottom → top)", fontsize=10, color=TEXT2)
    fig.subplots_adjust(right=0.81, wspace=0.12, left=0.06)
    frame(fig, "French has always talked sovereignty: a third of its ladder vocabulary is 'souveraineté',\n"
               "twice the English and German share. In 2026 all three tilt further toward the top rung",
          "Share of mentions of each rung group per year (white figures: sovereignty share at start and end). English bare 'agency' excluded (mostly "
          "organisations). Swiss parliament 1999–2026: sovereignty is 27% of ladder mentions in German-language speeches (vs 12–17% in German papers) and "
          "39% in French-language speeches; Swiss French barely uses the capacity rung (1%). Early Swiss years have small n.",
          "Source: OpenAlex exact-phrase counts (titles+abstracts, language-filtered); Swiss Parliament transcripts (Amtliches Bulletin, 1999–2026, "
          "speeches by spoken language, substring match). 2026 = year to date.", top=0.9, bottom=0.05, extra_bottom_pt=14)
    save(fig, "F11_ladder_mix", d)


if __name__ == "__main__":
    main()
