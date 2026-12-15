"""F7 — How do professional translators render the 'agency' words? (Europarl EN–DE–FR triples)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from viz import LANG, TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
RANK = ["#0e3d7e", "#1757ac", "#338ced", "#84b9f3"]  # ordinal by rank of rendering (validated 5-step ramp subset)
OTHER = "#dedede"


def main():
    r = pd.read_csv(C / "europarl_renderings.csv")
    e = pd.read_csv(C / "europarl_entropy.csv").dropna(subset=["entropy_bits"])
    order_en = ["sovereignty", "self-determination", "autonomy", "emancipation", "co-determination", "capacity to act",
                "freedom of choice", "decision-making power", "empowerment / empower"]
    order_de = ["Selbstbestimmung", "Entscheidungsfreiheit", "Mitbestimmung", "Eigenverantwortung", "Handlungsfähigkeit",
                "Entscheidungsgewalt", "Mündigkeit / mündig"]
    rows = [("en", t) for t in order_en] + [("de", t) for t in order_de]
    fig = plt.figure(figsize=(15, 10.5))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 0.42], wspace=0.08)
    axes = [fig.add_subplot(gs[i]) for i in range(3)]
    ny = len(rows) + 1  # gap row between blocks
    ypos = {}
    y = 0
    for i, row in enumerate(rows):
        if i == len(order_en):
            y += 1
        ypos[row] = y
        y += 1
    for col, ax in enumerate(axes[:2]):
        for (sl, term), yy in ypos.items():
            tl = ("de", "fr")[col] if sl == "en" else ("en", "fr")[col]
            sub = r[(r.source_term == term) & (r.target_lang == tl)].copy()
            n = int(sub.n.iloc[0])
            oth = sub[sub.rendering == "other / paraphrase"].share.sum()
            named = sub[sub.rendering != "other / paraphrase"].sort_values("share", ascending=False)
            left = 0
            for k, (_, s) in enumerate(named.iterrows()):
                if s.share <= 0:
                    continue
                col_ = RANK[min(k, 3)]
                ax.barh(yy, s.share * 100, left=left, color=col_, height=0.72, edgecolor="white", linewidth=1)
                room = s.share * 100 - 1.5
                full, short = s.rendering, s.rendering.split(" / ")[0].split(" (")[0]
                for cand in (f"{full} {s.share*100:.0f}%", f"{short} {s.share*100:.0f}%", f"{s.share*100:.0f}%"):
                    if s.share >= 0.10 and len(cand) * 1.5 <= room:
                        ax.text(left + 0.8, yy, cand, va="center", fontsize=9, color="white" if k < 3 else TEXT)
                        break
                left += s.share * 100
            ax.barh(yy, oth * 100, left=left, color=OTHER, height=0.72, edgecolor="white", linewidth=1)
            ax.text(101, yy, f"n={n}", va="center", fontsize=8.5, color=TEXT2)
        ax.set_xlim(0, 108); ax.set_ylim(ny - 0.4, -0.6); ax.grid(False)
        ax.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
        ax.spines["left"].set_visible(False)
        ax.set_yticks([])
    axes[0].set_title("→ German  (for German sources: → English)")
    axes[1].set_title("→ French")
    for (sl, term), yy in ypos.items():
        axes[0].text(-1.5, yy, ("EN  " if sl == "en" else "DE  ") + term, ha="right", va="center", fontsize=10.5, color=TEXT,
                     fontweight="bold" if term.startswith("Mündig") or term.startswith("empower") else "normal")
    axes[0].text(-1.5, -0.95, "English source term", ha="right", fontsize=10, color=TEXT2)
    axes[0].text(-1.5, ypos[("de", order_de[0])] - 0.95, "German source term", ha="right", fontsize=10, color=TEXT2)
    ax = axes[2]
    for (sl, term), yy in ypos.items():
        for j, tl in enumerate(["de", "fr"] if sl == "en" else ["en", "fr"]):
            v = e[(e.source_term == term) & (e.target_lang == tl)].effective_renderings.iloc[0]
            ax.plot([v], [yy + (j - 0.5) * 0.28], "o", color=LANG[tl], ms=7, mec="white", mew=1.2)
        ax.plot([1, 7], [yy, yy], color="#f0f0f0", lw=0.8, zorder=0)
    ax.set_xlim(1, 7.2); ax.set_ylim(ny - 0.4, -0.6); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.grid(False)
    ax.set_xticks([1, 2, 3, 4, 5, 6, 7])
    ax.set_title("Effective renderings")
    gap = ypos[("de", order_de[0])] - 1
    for i, (tl, lab) in enumerate([("en", "into English"), ("de", "into German"), ("fr", "into French")]):
        ax.plot([1.2], [gap - 0.35 + i * 0.35], "o", color=LANG[tl], ms=6, mec="white")
        ax.text(1.4, gap - 0.35 + i * 0.35, lab, fontsize=9.5, color=TEXT2, va="center")
    frame(fig, "Translators agree at the top of the ladder and scatter at the bottom: 'sovereignty' has one rendering,\n"
               "'Mündigkeit' and 'empowerment' have about six",
          "How EU Parliament translators rendered each term, 1996–2011 (segments = renderings ranked by share; grey = other wording or paraphrase).\n"
          "'Agency' itself is absent: 99% of 5,617 English uses mean an EU body (Agentur / agence); fewer than 10 use the 'capacity to act' sense.",
          "Source: Europarl v8 via OPUS; 1.82 M sentence triples joined on identical English sentences; categories by regex on the aligned sentence. "
          "Translation direction is unknown in this release.\nEffective renderings = 2^entropy over named renderings + 'other'.", top=0.84, bottom=0.08)
    fig.subplots_adjust(left=0.17, right=0.98)
    save(fig, "F7_translation_renderings", r)


if __name__ == "__main__":
    main()
