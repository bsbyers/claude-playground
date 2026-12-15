"""Semantic drift tracks: where 'agentic' (top) and the human-agency nouns (bottom) sit each year on a human ↔ machine
meaning axis, by language. 0 = the psychology sense of 'agentic' (2010–19), 1 = how research papers write about AI agents.
Data: data/clean/drift_periods.csv (analysis_drift.py). Dot size ∝ sentences; years with < 12 sentences not drawn.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_rgb
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
COL = {"en": "#257de0", "de": "#f47230", "fr": "#00b894", "it": "#6a4ce2"}
INK = {"en": "#1b64be", "de": "#a84a14", "fr": "#007a63", "it": "#6a3fb0"}
NAME_ADJ = {"en": "agentic", "de": "agentisch", "fr": "agentique", "it": "agentico"}
NAME_NOUN = {"en": "human agency", "de": "Handlungsfähigkeit", "fr": "agentivité", "it": "agentività"}
MIN_N = 12


def shade(c, t):  # t in [0,1]: 0 = pale, 1 = full colour
    return tuple(1 - (1 - x) * (0.25 + 0.75 * t) for x in to_rgb(c))


def lanes(ax, d, kinds, names, years, title, label_years):
    langs = [l for l in ["en", "fr", "de", "it"] if not d[(d.lang == l) & d.kind.isin(kinds) & (d.n >= MIN_N)].empty]
    rows = []
    for i, lang in enumerate(langs):
        y = -i
        g = d[(d.lang == lang) & d.kind.isin(kinds) & (d.n >= MIN_N)].copy()
        g["yr"] = g.period.str[:4].astype(int)
        g = g[g.yr.isin(years)].sort_values("yr").drop_duplicates("yr", keep="last")
        ax.plot([-0.05, 1.05], [y, y], color="#e6e6e6", lw=7, solid_capstyle="round", zorder=0)
        ax.text(-0.09, y, names[lang], ha="right", va="center", fontsize=13, fontweight="bold", color=INK[lang])
        if g.empty:
            ax.text(0.5, y, "too few papers", ha="center", va="center", fontsize=10, color=TEXT2, style="italic")
            continue
        t = (g.yr - min(years)) / (max(years) - min(years))
        ax.plot(g.s, [y] * len(g), color=COL[lang], lw=1.2, alpha=0.5, zorder=1)
        ax.scatter(g.s, [y] * len(g), s=30 + 2.2 * np.sqrt(g.n) * 6, c=[shade(COL[lang], v) for v in t], edgecolor="white", lw=1.2, zorder=3)
        show = [r for _, r in g.iterrows() if r.yr in label_years or r.yr in (g.yr.min(), g.yr.max())]
        prev = None
        for r in show:
            below = prev is not None and abs(r.s - prev) < 0.07
            ax.annotate(str(r.yr), (r.s, y), xytext=(0, -16 if below else 14), textcoords="offset points", ha="center",
                        va="center", fontsize=10, color=TEXT2)
            prev = None if below else r.s
        first, last = g.iloc[0], g.iloc[-1]
        txt = f"{last.yr}: {last.s:.2f}" if first.yr == last.yr else f"{first.yr} → {last.yr}: {first.s:.2f} → {last.s:.2f}"
        ax.text(1.09, y, txt, va="center", fontsize=10.5, color=TEXT)
        for _, r in g.iterrows():
            rows.append(dict(panel=title, lang=lang, year=r.yr, s=r.s, s_lo=r.s_lo, s_hi=r.s_hi, n=r.n, ai_share=r.ai_share,
                             spread=r.spread, to_en=r.to_en))
    ax.set_ylim(-len(langs) + 0.4, 0.75)
    ax.set_xlim(-0.5, 1.45)
    ax.axis("off")
    ax.text(-0.05, 0.62, "← human sense", fontsize=10.5, color=TEXT2, va="center")
    ax.text(1.05, 0.62, "machine sense →", fontsize=10.5, color=TEXT2, va="center", ha="right")
    ax.text(-0.5, 0.62, title, fontsize=12.5, fontweight="bold", color=TEXT, va="center", transform=ax.transData)
    return rows


def main():
    d = pd.read_csv(C / "drift_periods.csv", dtype={"period": str})
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(13, 9), gridspec_kw=dict(height_ratios=[4, 3], hspace=0.12))
    yrs_adj = list(range(2016, 2027))
    r1 = lanes(a1, d, ["adj_y", "adj_qy"], NAME_ADJ, yrs_adj, "The adjective", {2016, 2024, 2025, 2026})
    r2 = lanes(a2, d, ["noun_y"], NAME_NOUN, list(range(2016, 2027)), "The human noun", set())
    frame(fig, "English drifted, French flipped, German and Italian imported: 'agentic' reached the machine sense three ways, "
               "while only English 'human agency' began to move with it",
          sub="Each dot is one year of research-paper sentences using the word, placed between the old psychology sense of "
              "'agentic' (0) and the way papers write about AI agents (1); darker = later, bigger = more sentences. "
              "Multilingual sentence embeddings put all four languages on the same axis.",
          source="Sources: OpenAlex abstracts (samples of up to 200 papers a year, 60 a quarter); model "
                 "paraphrase-multilingual-mpnet-base-v2. Years with fewer than 12 sentences are not drawn (Italian agentività: too few). See FINDINGS §11g.",
          top=0.84)
    save(fig, "F17_drift_tracks", pd.DataFrame(r1 + r2))


if __name__ == "__main__":
    main()
