"""F5 — What does 'sovereign / souverän / souverain' modify now? 100% stacked by year per language (+ Le Monde phrases)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import BUCKET, TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
ORDER = ["finance", "state / legal", "tech", "composure (DE: 'confident')", "other"]
COLS = {**BUCKET, "composure (DE: 'confident')": "#00b894"}


def main():
    g = pd.read_csv(C / "colloc_sovereign.csv")
    lm = pd.read_csv(C / "lemonde_terms.csv")
    fig, axes = plt.subplots(1, 4, figsize=(15, 5.6), gridspec_kw=dict(wspace=0.32, width_ratios=[1, 1, 1, 1.1]))
    titles = {"en": "English titles: 'sovereign ___'", "de": "German titles: 'souverän(e) ___'", "fr": "French titles: '___ souverain(e)'"}
    for ax, lang in zip(axes[:3], ["en", "de", "fr"]):
        pv = g[g.lang == lang].pivot(index="year", columns="bucket", values="share").reindex(columns=ORDER).fillna(0).loc[2010:2026]
        bottom = np.zeros(len(pv))
        for b in ORDER:
            if pv[b].sum() == 0:
                continue
            v = pv[b].values * 100
            ax.fill_between(pv.index, bottom, bottom + v, color=COLS[b], lw=0)
            ax.plot(pv.index, bottom + v, color="white", lw=1)
            mid = bottom[-1] + v[-1] / 2
            if v[-1] >= 7:
                ax.text(2025.7, mid, f"{v[-1]:.0f}%", ha="right", va="center", fontsize=9.5, color=TEXT if b in ("other", "finance") else "white",
                        fontweight="bold")
            bottom += v
        n = g[g.lang == lang].groupby("year").n.first().loc[2010:2026]
        ax.set_title(titles[lang], fontsize=11); ax.set_xlim(2010, 2026); ax.set_ylim(0, 100); ax.grid(False)
        ax.set_xticks([2010, 2014, 2018, 2022, 2026])
        ax.text(0, -0.1, f"n = {n.min()}–{n.max()} collocations/yr", transform=ax.transAxes, fontsize=9, color=TEXT2)
    axes[0].set_ylabel("share of collocates, %")
    # Le Monde phrase counts
    ax = axes[3]
    buck = {"finance": ["dette souveraine", "dettes souveraines", "fonds souverain", "fonds souverains", "notation souveraine", "risque souverain"],
            "state / legal": ["état souverain", "états souverains", "peuple souverain", "nation souveraine"],
            "tech": ["cloud souverain", "ia souveraine", "numérique souverain", "système d'exploitation souverain"]}
    for b, terms in buck.items():
        x = lm[lm.term.isin(terms)].groupby("period").agg(count=("count", "sum"), total=("total", "first")).loc[1990:2022]
        r = (x["count"].rolling(3, center=True, min_periods=1).sum() / x["total"].rolling(3, center=True, min_periods=1).sum() * 1e6)
        r = r.where(r > 0)
        ax.plot(r.index, r.values, color=COLS[b], lw=2)
        ax.text(2022.4, r.dropna().iloc[-1], b, fontsize=9.5, va="center", color=TEXT)
    ax.set_yscale("log"); ax.set_xlim(1990, 2022); ax.set_ylim(0.01, 30)
    ax.set_title("Le Monde: '___ souverain(e)', per million words", fontsize=11)
    ax.text(2010.5, 0.012, "'cloud souverain' appears 2011–12\n(state-backed Andromède project)", fontsize=9, color=TEXT2, ha="right")
    ax.text(2009, 14, "euro debt crisis", fontsize=9, color=TEXT2, ha="right")
    frame(fig, "English 'sovereign' is turning from a finance word into a tech word: debt / bond / wealth-fund fell from\n"
               "~60% of title collocates (2010–18) to 18% (2026), tech rose from 0% to ~23%. In German, 'souverän' mostly means 'confident'",
          "Word modified by the adjective in OpenAlex paper titles (200 sampled/yr/language; serial self-published records de-duplicated). 'Other' in 2026 "
          "is swollen by 'sovereign' used as a generic brand word (e.g. 'Sovereign Containment Architecture'). French press used 'cloud souverain' in 2011–12, "
          "a decade before US vendors' 'sovereign AI'.",
          "Source: OpenAlex titles (sampled, seed 42); Le Monde 1990–2022 via Gallicagram. Buckets by word lists in scripts/analysis_colloc.py. "
          "GDELT headline collocations (planned) were rate-limited from this environment.", top=0.82, extra_bottom_pt=34)
    fig.subplots_adjust(left=0.05, right=0.95)
    yb = fig.subplotpars.bottom - 0.105
    for i, b in enumerate(ORDER):
        fig.patches.append(plt.Rectangle((0.05 + i * 0.13, yb - 0.011), 0.01, 0.022, transform=fig.transFigure, color=COLS[b]))
        fig.text(0.063 + i * 0.13, yb, b, fontsize=10, va="center", color=TEXT)
    save(fig, "F5_what_sovereign_modifies", g)


if __name__ == "__main__":
    main()
