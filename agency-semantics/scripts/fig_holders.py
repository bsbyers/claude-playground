"""Matthias's words: whose agency does each German word name? Dot matrix, words × holders, EU vs Swiss Parliament.
Data: data/clean/de_word_holders.csv (analysis_holders.py). Dot area ∝ share of sentences naming that holder (multi-label).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
WORDS = ["Selbstbestimmung", "Entscheidungsfreiheit", "Entscheidungsgewalt", "Mündigkeit", "Eigenverantwortung",
         "Handlungsfähigkeit", "Mitbestimmung", "Souveränität"]
HOLD = [("person", "a person"), ("local / community", "local community"), ("people / nation / state", "people, nation, state"),
        ("EU / institution", "EU, institution"), ("firm / market", "firm, market")]
COL = {"person": "#1757ac", "local / community": "#00b894", "people / nation / state": "#6a4ce2", "EU / institution": "#9d8af0",
       "firm / market": "#f2a600"}
INK_DE = "#a84a14"


def main():
    d = pd.read_csv(C / "de_word_holders.csv")
    fig, axes = plt.subplots(1, 2, figsize=(14, 8.2), sharey=True, gridspec_kw=dict(wspace=0.05))
    for ax, corpus in zip(axes, ["EU Parliament (DE)", "Swiss Parliament (DE)"]):
        g = d[d.corpus == corpus]
        for i, w in enumerate(WORDS):
            for j, (h, _) in enumerate(HOLD):
                r = g[(g.word == w) & (g.holder == h)].iloc[0]
                few = r.n < 20
                ax.scatter(j, -i, s=40 + 2400 * r.share, facecolor="white" if few else COL[h], edgecolor=COL[h], lw=1.5,
                           alpha=0.9, zorder=3)
                if r.share >= 0.1 and not few:
                    ax.text(j, -i, f"{r.share*100:.0f}", ha="center", va="center", fontsize=9.5, color="white", fontweight="bold", zorder=4)
            n = int(g[g.word == w].n.iloc[0])
            ax.text(4.55, -i, f"n={n}" + (" (too few)" if n < 20 else ""), va="center", fontsize=9, color=TEXT2)
        ax.set_xticks(range(len(HOLD)), [lab for _, lab in HOLD], rotation=30, ha="right", fontsize=11)
        ax.set_xlim(-0.6, 5.3); ax.set_ylim(-len(WORDS) + 0.4, 0.7)
        ax.grid(False)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_visible(False)
        ax.set_title(corpus.replace(" (DE)", ", German"), fontsize=13, pad=10)
        ax.axhspan(-2.5, 0.5, color="#fff6ef", zorder=0)
    axes[0].set_yticks([-i for i in range(len(WORDS))], WORDS, fontsize=12.5)
    for lab in axes[0].get_yticklabels():
        lab.set_color(INK_DE)
        if lab.get_text() in WORDS[:3]:
            lab.set_fontweight("bold")
    frame(fig, "Matthias's three words name three different agents, and none of them is the local community: "
               "Entscheidungsgewalt belongs to states and the EU, Mündigkeit to the person",
          sub="Share of sentences using each German word that also name each kind of holder (several can appear in one sentence). "
              "Dot size and number = share in %. Matthias's three words are shaded.",
          source="Sources: German side of Europarl (EU Parliament speeches, 1996–2011) and Swiss Parliament business texts "
                 "(1970s–2026). Holders matched by German cue words (Bürger, Gemeinde, Volk, Staat, Kanton, Kommission, Unternehmen …); "
                 "see scripts/analysis_holders.py. Open circles: fewer than 20 sentences.", top=0.84, extra_bottom_pt=40)
    fig.subplots_adjust(left=0.17)
    save(fig, "F21_german_words_holders", d)


if __name__ == "__main__":
    main()
