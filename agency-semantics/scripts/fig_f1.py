"""F1 (hero) — Where do the ladder words sit, in three languages? Contextual-embedding map (PCA of term means).
Point labels in a darker step of each language's colour (≥5:1 contrast on white); axes as labelled poles."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Ellipse, FancyArrowPatch

from viz import LANG, TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
INK = {"en": "#1b64be", "de": "#a84a14", "fr": "#007a63"}  # darker steps of the language hues for text
# hand-placed label offsets (points) for the dense state/co-decision cluster; everything else sits 8 pt to the right
OFF = {"Souveränität": (-16, 8), "sovereignty": (-16, 0), "souveraineté": (-16, -14), "Autonomie": (-16, 2),
       "autonomie": (-16, 6), "autonomy": (-26, 22), "Eigenverantwortung": (10, 16), "Entscheidungsfreiheit": (-10, 8),
       "Mitbestimmung": (44, 16), "ownership": (10, -1), "cogestion": (10, -2), "co-determination": (10, -6),
       "pouvoir d'agir": (-12, 4), "Handlungsfähigkeit": (10, -6), "Entscheidungsgewalt": (-12, -2),
       "pouvoir de décision": (-12, -10), "decision-making power": (10, -16), "Ermächtigung": (10, 4),
       "souveraineté numérique": (10, 8), "digitale Souveränität": (10, 4), "digital sovereignty": (10, -6),
       "self-determination": (2, 18), "Selbstbestimmung": (10, 0), "autodétermination": (2, -18),
       "emancipation": (-10, 0), "émancipation": (8, 4), "agentivité": (-8, 10), "IA agentique": (-8, 10),
       "KI-Agent": (8, 2), "agentic AI": (8, -6), "Mündigkeit": (10, 4)}
FALSE_FRIENDS = {("empowerment", "Ermächtigung"), ("Mündigkeit", "emancipation"), ("Mündigkeit", "émancipation"), ("agency (human)", "Handlungsfähigkeit")}


def main():
    d = pd.read_csv(C / "f1_coords.csv")
    fit = pd.read_csv(C / "f1_ladder_fit.csv").set_index("lang")
    fig, ax = plt.subplots(figsize=(13, 12))
    xr = d.x.max() - d.x.min(); yr = d.y.max() - d.y.min()
    # connectors between translations of the same concept
    for c, g in d.groupby("concept"):
        for i, a in g.iterrows():
            for j, b in g.iterrows():
                if i < j:
                    ff = (a.term, b.term) in FALSE_FRIENDS or (b.term, a.term) in FALSE_FRIENDS
                    dist = np.hypot(a.x - b.x, a.y - b.y)
                    ax.plot([a.x, b.x], [a.y, b.y], color="#ec4647" if ff else ("#b8b8b8" if dist > 0.3 else "#e2e2e2"),
                            lw=1.6 if ff else 0.9, ls="-", zorder=1, alpha=0.9 if ff else 1)
    x0, x1 = d.x.min() - 0.2, d.x.max() + 0.16
    y0, y1 = d.y.min() - 0.2, d.y.max() + 0.1
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    agents = d[d.concept == "AI agent"]
    ax.add_patch(Ellipse((agents.x.mean() + 0.01, agents.y.mean()), 0.2, 0.15, fc="#fdeeee", ec="#f5bcbc", lw=1, zorder=0))
    for _, r in d.iterrows():
        ax.plot(r.x, r.y, "o", ms=10, color=LANG[r.lang], mec="white", mew=1.8, zorder=3)
        bold = r.term in ("Mündigkeit", "agentic AI", "agency (human)", "Ermächtigung", "empowerment", "digital sovereignty", "Souveränität")
        dx, dy = OFF.get(r.term, (8, 0))
        far = abs(dx) > 14 or abs(dy) > 12
        ax.annotate(r.term, (r.x, r.y), xytext=(dx, dy), textcoords="offset points", ha="right" if dx < 0 else "left",
                    va="center", fontsize=12, color=INK[r.lang], zorder=4, fontweight="bold" if bold else "normal",
                    arrowprops=dict(arrowstyle="-", color="#8a8a8a", lw=0.6, ls=":", shrinkA=0, shrinkB=5) if far else None)
    ax.annotate("AI agents: far from every\nhuman-agency word", xy=(agents.x.mean(), agents.y.max() + 0.07), xytext=(agents.x.mean() - 0.2, agents.y.max() + 0.24),
                fontsize=11.5, color="#c23b3c", arrowprops=dict(arrowstyle="-", color="#f5bcbc", lw=1))
    ax.text(0.80, 0.83, "red lines: false friends\n(empowerment ≠ Ermächtigung,\nMündigkeit ≠ emancipation,\nagency ≠ Handlungsfähigkeit)", fontsize=11, color="#c23b3c",
            transform=ax.transAxes, va="top")
    ax.text(0.015, 0.075, "bottom-left: the state rungs (sovereignty, self-determination,\npower to decide); their translations sit on top of each other",
            fontsize=11, color="#5a45c8", transform=ax.transAxes)
    # pole axes
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    yb = y0 + 0.02
    ax.add_patch(FancyArrowPatch((x0 + 0.01, yb), (x1 - 0.01, yb), arrowstyle="<->", mutation_scale=16, color="#9a9a9a", lw=1.2))
    ax.text((x0 + x1) / 2, yb + 0.012, "←  parliament & policy speech          academic & technical writing  →", fontsize=11.5, color=TEXT2, ha="center", va="bottom",
            bbox=dict(fc="white", ec="none", pad=1))
    xl = x0 + 0.012
    ax.add_patch(FancyArrowPatch((xl, y0 + 0.05), (xl, y1 - 0.01), arrowstyle="<->", mutation_scale=16, color="#9a9a9a", lw=1.2))
    ax.text(xl - 0.006, (y0 + y1) / 2, "institutional power & the state  ←        →  individual emancipation & choice", fontsize=11.5, color=TEXT2,
            rotation=90, ha="right", va="center")
    for i, (l, n) in enumerate([("en", "English"), ("de", "German"), ("fr", "French")]):
        ax.plot([0.80], [0.965 - i * 0.04], "o", transform=ax.transAxes, color=LANG[l], ms=11, mec="white")
        ax.text(0.82, 0.965 - i * 0.04, n, transform=ax.transAxes, va="center", fontsize=13, color=INK[l], fontweight="bold")
    frame(fig, "The agent in 'agentic AI' is a long way from human agency. The state words coincide across languages; "
               "the person-scale words (Mündigkeit, empowerment) drift apart",
          f"Each dot is a term, placed by the average meaning of ~50 real sentences that use it (multilingual MPNet embeddings, PCA). Lines join "
          f"translations of the same concept. cos(agentic AI, human agency) = 0.59; cos(empowerment, Ermächtigung) = 0.64; state-rung translations ≥ 0.97. "
          f"Along the capacity→sovereignty direction the hand-built ladder shows up in English (ρ = {fit.loc['en'].iloc[0]:.2f}), partly in German "
          f"(ρ = {fit.loc['de'].iloc[0]:.2f}), not in French (ρ = {fit.loc['fr'].iloc[0]:.2f}).",
          "Source: contexts from Europarl v8 and OpenAlex abstracts. The horizontal axis partly reflects genre (parliament vs academic prose). "
          "Model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2.")
    fig.subplots_adjust(left=0.04, right=0.99)
    save(fig, "F1_semantic_map", d)


if __name__ == "__main__":
    main()
