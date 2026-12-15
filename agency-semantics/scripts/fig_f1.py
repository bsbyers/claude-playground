"""F1 (hero) — Where do the ladder words sit, in three languages? Contextual-embedding map (PCA of term means)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from adjustText import adjust_text
from viz import LANG, TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"


def main():
    d = pd.read_csv(C / "f1_coords.csv")
    fit = pd.read_csv(C / "f1_ladder_fit.csv").set_index("lang")
    fig, ax = plt.subplots(figsize=(11, 8.6))
    for c, g in d.groupby("concept"):
        pts = g[["x", "y"]].values
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dist = ((pts[i] - pts[j]) ** 2).sum() ** 0.5
                ax.plot([pts[i][0], pts[j][0]], [pts[i][1], pts[j][1]], color="#a8a8a8" if dist > 0.3 else "#dcdcdc",
                        lw=1.0 if dist > 0.3 else 0.8, zorder=1)
    texts = []
    for _, r in d.iterrows():
        ax.plot(r.x, r.y, "o", ms=8, color=LANG[r.lang], mec="white", mew=1.5, zorder=3)
        bold = r.term in ("Mündigkeit", "agentic AI", "agency (human)", "Ermächtigung", "empowerment", "digital sovereignty")
        texts.append(ax.text(r.x, r.y, r.term, fontsize=10.5, color=TEXT, zorder=4, fontweight="bold" if bold else "normal"))
    adjust_text(texts, ax=ax, expand=(1.15, 1.35), force_text=(0.4, 0.6), arrowprops=dict(arrowstyle="-", color="#aaaaaa", lw=0.5))
    ax.set_xlabel("← parliamentary / political usage            academic / technical usage →   (PC1; partly source genre)", color=TEXT2)
    ax.set_ylabel("← institutional power            individual emancipation →   (PC2)", color=TEXT2)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#e0e0e0")
    for i, (l, n) in enumerate([("en", "English"), ("de", "German"), ("fr", "French")]):
        ax.plot([0.015], [0.97 - i * 0.04], "o", transform=ax.transAxes, color=LANG[l], ms=8, mec="white")
        ax.text(0.035, 0.97 - i * 0.04, n, transform=ax.transAxes, va="center", fontsize=11, color=TEXT)
    ax.text(0.015, 0.84, "grey lines join translations of the\nsame concept; darker = long distance\n(the concept does not travel)", transform=ax.transAxes, fontsize=9.5, color=TEXT2, va="top")
    ax.grid(False)
    frame(fig, "The agent in 'agentic AI' is a long way from human agency. Translators' words for the state rungs\n"
               "coincide across languages; the person-scale words (Mündigkeit, empowerment) drift apart",
          f"Each dot = one term, embedded in ~50 real sentences (multilingual MPNet) and averaged; PCA to 2D. cos(agentic AI, human agency) = 0.59; "
          f"cos(empowerment, Ermächtigung) = 0.64; cos(Mündigkeit, emancipation) = 0.70; state-rung translations ≥ 0.97. Ordering terms along the "
          f"capacity→sovereignty direction recovers the hand-built ladder in English (Spearman ρ = {fit.loc['en'].iloc[0]:.2f}), "
          f"partly in German (ρ = {fit.loc['de'].iloc[0]:.2f}), not in French (ρ = {fit.loc['fr'].iloc[0]:.2f}).",
          "Source: contexts from Europarl v8 (EN/DE/FR sides) and OpenAlex abstracts where Europarl lacks the sense (AI and digital-sovereignty "
          "terms, 'human agency', agentivité). Genre caveat: the horizontal axis partly separates parliament speech from academic prose. "
          "Model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2.")
    fig.subplots_adjust(left=0.05, right=0.98)
    save(fig, "F1_semantic_map", d)


if __name__ == "__main__":
    main()
