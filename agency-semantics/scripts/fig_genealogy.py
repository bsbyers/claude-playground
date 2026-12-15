"""F14 — Genealogy: every kind of sovereignty and agency in print (Google Books 1950–2022), with the AI strand as one branch.

Left: one ribbon per phrase, height ∝ √(frequency per million n-grams), so rare phrases stay visible.
Rows sorted by the year each phrase first reached a quarter of its own peak.
Right: growth in research papers 2022 → 2026 (OpenAlex, per 10k papers in that language).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
DOM = {  # domain → (legend label, colour)
    "state/legal": ("state, people, law · human agency", "#6a4ce2"), "Europe": ("Europe / strategic autonomy", "#9d8af0"),
    "finance": ("finance", "#84b9f3"), "food": ("food, energy, body (things and sectors)", "#f2a600"),
    "energy": (None, "#f2a600"), "body": (None, "#f2a600"), "health": (None, "#f2a600"), "industrial": (None, "#f2a600"),
    "indigenous": ("Indigenous / tribal", "#00b894"), "crypto/individual": ("crypto / self-sovereign", "#a87400"),
    "data/digital": ("data, digital, tech, AI · machine agents", "#ec4647"), "tech/AI": (None, "#ec4647"),
    "human": (None, "#6a4ce2"), "machine": (None, "#ec4647"), "plain": ("'agentic' (all senses)", "#1757ac"),
}
INK = {"en": TEXT, "de": "#a84a14", "fr": "#007a63"}
SOV = ["sovereign immunity", "national sovereignty", "popular sovereignty", "state sovereignty", "tribal sovereignty",
       "souveraineté nationale", "Volkssouveränität", "sovereign debt", "dette souveraine", "food sovereignty",
       "souveraineté alimentaire", "Ernährungssouveränität", "Indigenous sovereignty", "sovereign wealth fund", "energy sovereignty",
       "strategic autonomy", "autonomie stratégique", "self-sovereign", "data sovereignty", "Datensouveränität",
       "digital sovereignty", "digitale Souveränität", "souveraineté numérique", "technological sovereignty"]
AGE = ["human agency", "moral agency", "political agency", "sense of agency", "collective agency", "Handlungsmacht",
       "Selbstwirksamkeit", "agentivité", "bodily autonomy", "intelligent agents", "software agents", "autonomous agents", "agentic"]
PAPER_NAME = {"agentic": "agentic"}  # ngram term → OpenAlex compound where names differ


def growth_table():
    b = pd.read_csv(C / "broad_senses.csv")
    b = b[~b.compound.str.contains("baseline")]
    p = b[b.year.isin([2022, 2026])].pivot_table(index=["lang", "compound"], columns="year", values=["rate_per_10k", "count"], aggfunc="first")
    out = p["rate_per_10k"].copy()
    out["n22"], out["n26"] = p["count"][2022], p["count"][2026]
    return out


def panel(ax, ng, rows, gt, title, ymax_rate):
    sub = ng[ng.term.isin(rows)]
    order = []
    for t in rows:
        s = sub[sub.term == t].sort_values("year")
        if s.empty:
            continue
        sm = s.rate.rolling(5, center=True, min_periods=3).mean()  # Ngram is noisy for rare phrases
        first = int(s.year[sm >= 0.25 * sm.max()].min())
        order.append((first, t))
    order.sort()
    H = 0.46
    out = []
    for i, (first, t) in enumerate(order):
        s = sub[sub.term == t].sort_values("year")
        lang, dom = s.lang.iloc[0], s.domain.iloc[0]
        col = DOM[dom][1]
        w = H * np.sqrt(np.clip(s.rate.values, 0, None) / ymax_rate)
        y = -i
        ax.fill_between(s.year, y - w, y + w, color=col, lw=0, alpha=0.9)
        ax.plot([1950, 2022], [y, y], color="#eeeeee", lw=0.6, zorder=0)
        tag = "" if lang == "en" else f"  {lang.upper()}"
        ax.text(1948, y, t + tag, ha="right", va="center", fontsize=10.5, color=INK[lang],
                fontweight="bold" if dom in ("data/digital", "tech/AI", "machine") else "normal")
        r22 = s[s.year == 2022].rate.iloc[0]
        ax.text(2023.3, y, f"{r22:.2f}", ha="left", va="center", fontsize=9.5, color=TEXT2)
        ax.plot([first], [y], marker="|", ms=9, color=TEXT2, mew=1)
        key = (lang, PAPER_NAME.get(t, t))
        g = ""
        if key in gt.index and gt.loc[key, "n22"] >= 5 and gt.loc[key, "n26"] >= 20:
            a, b = gt.loc[key, 2022], gt.loc[key, 2026]
            g = f"×{b / a:.1f}" if b / a < 100 else f"×{b / a:.0f}"
            ax.text(2034.5, y, g, ha="right", va="center", fontsize=10.5, color=col if dom in ("data/digital", "tech/AI", "machine") else TEXT,
                    fontweight="bold" if b / a >= 5 else "normal")
        out.append(dict(panel=title, term=t, lang=lang, domain=dom, quarter_peak_year=first, books_2022_per_million=round(r22, 4),
                        papers_growth_2022_2026=g))
    ax.set_xlim(1950, 2036); ax.set_ylim(-len(order) + 0.4, 1.3)
    ax.set_yticks([]); ax.grid(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.set_xticks([1950, 1970, 1990, 2010, 2022], ["1950", "1970", "1990", "2010", "2022"])
    ax.text(1950, 0.85, title, fontsize=12.5, fontweight="bold", color=TEXT, va="bottom")
    ax.text(2023.3, 0.85, "books\n2022", fontsize=9, color=TEXT2, va="bottom")
    ax.text(2034.5, 0.85, "papers\n2022→26", fontsize=9, color=TEXT2, va="bottom", ha="right")
    return out


def main():
    ng = pd.read_csv(C / "ngram_senses.csv")
    gt = growth_table()
    fig = plt.figure(figsize=(13, 17))
    gs = fig.add_gridspec(2, 1, height_ratios=[len(SOV) + 1.5, len(AGE) + 1.5], hspace=0.12)
    a1, a2 = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    rmax = ng[ng.term.isin(SOV + AGE)].rate.max()
    rows = panel(a1, ng, SOV, gt, "Sovereign / sovereignty", rmax) + panel(a2, ng, AGE, gt, "Agency / agentic", rmax)
    seen, handles = set(), []
    for k, (lab, col) in DOM.items():
        if lab and lab not in seen:
            seen.add(lab); handles.append(Patch(color=col, label=lab))
    fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.012, 0.035), ncol=3, fontsize=10, frameon=False,
               handlelength=1.2, columnspacing=1.2)
    frame(fig, "AI is the newest branch, not the root: food, Indigenous and energy sovereignty came first, and machine "
               "'agents' had their first boom around 2003",
          sub="Each ribbon is one phrase in Google Books (EN, DE, FR), 1950–2022; height ∝ √frequency so rare phrases stay "
              "visible; the tick marks the year it first reached a quarter of its own peak, and rows are sorted by that year. "
              "Right: growth in research papers per 10k papers, 2022 → 2026 (bold = ×5 or more; blank = under 5 papers in 2022 or 20 in 2026).",
          source="Sources: Google Books Ngram (2022 corpora, case-insensitive); OpenAlex exact-phrase counts by language. "
                 "German paper growth to 2026 is inflated: every German control word rose ×1.6–1.9 that year. 2026 = to 15 Dec.",
          top=0.9, bottom=0.1, extra_bottom_pt=70)
    fig.subplots_adjust(left=0.2, right=0.97)
    save(fig, "F14_genealogy", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
