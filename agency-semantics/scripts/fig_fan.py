"""Translation fan: each English word (rows) fans out into French, German and Italian (columns), as EU Parliament
translators rendered it. Same Europarl sentences in all three languages (EN–DE–FR–IT quads). Ribbon width = share.
Rows sorted from 'one clean word' (top) to 'frays' (bottom) by mean effective renderings across the three languages.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MPath
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
RANK = ["#0e3d7e", "#1757ac", "#338ced", "#84b9f3"]
GREY = "#d4d4d4"
INK = {"en": "#1b64be", "fr": "#007a63", "de": "#a84a14", "it": "#6a3fb0"}
LNAME = {"fr": "French", "de": "German", "it": "Italian"}
MIN = 0.06   # renderings below 6% fold into the grey strand
MAXLAB = 3   # at most three named renderings per cell


def ribbon(ax, x0, ya, yb, x1, za, zb, color):
    xm = (x0 + x1) / 2
    v = [(x0, ya), (xm, ya), (xm, za), (x1, za), (x1, zb), (xm, zb), (xm, yb), (x0, yb), (x0, ya)]
    c = [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.LINETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.CLOSEPOLY]
    ax.add_patch(PathPatch(MPath(v, c), facecolor=color, edgecolor="white", lw=0.5, alpha=0.95))


def short(lab):
    lab = {"capacité / pouvoir d'agir": "pouvoir d'agir", "conferire / dare potere": "dare potere"}.get(lab, lab)
    lab = lab.split(" / ")[0]
    return lab.replace(" (loan)", " (English loan)").replace("Selbstbestimmung(srecht)", "Selbstbestimmung").replace("Entscheidungsbefugnis(se)", "Entscheidungsbefugnis")


def main():
    r = pd.read_csv(C / "europarl_renderings_en4.csv")
    e = pd.read_csv(C / "europarl_entropy_en4.csv")
    order = e.groupby("source_term").effective_renderings.mean().sort_values().index.tolist()
    langs = ["fr", "de", "it"]
    fig, ax = plt.subplots(figsize=(17, 15.5))
    ROWH, T, W = 1.0, 0.42, 1.8          # row height, ribbon thickness at source, ribbon length
    COLX = {"fr": 3.2, "de": 9.4, "it": 15.6}  # x where each language's ribbons start
    rows = []
    for i, src in enumerate(order):
        y = -i * ROWH
        n = int(r[r.source_term == src].n.iloc[0])
        ax.text(2.9, y + 0.05, src.replace("empowerment / empower", "empowerment"), ha="right", va="center", fontsize=14,
                fontweight="bold", color=INK["en"])
        ax.text(2.9, y - 0.25, f"n = {n} sentences", ha="right", va="center", fontsize=9.5, color=TEXT2)
        if i:
            ax.plot([0.2, 21.4], [y + ROWH / 2] * 2, color="#eeeeee", lw=0.8, zorder=0)
        for tl in langs:
            sub = r[(r.source_term == src) & (r.target_lang == tl)]
            named = sub[(sub.rendering != "other / paraphrase") & (sub.share >= MIN)].sort_values("share", ascending=False).head(MAXLAB)
            parts = [(short(s.rendering), s.share, RANK[k]) for k, (_, s) in enumerate(named.iterrows())]
            parts.append(("other / paraphrase", 1 - sum(p[1] for p in parts), GREY))
            x0 = COLX[tl]
            tops = y + T / 2 - np.cumsum([0] + [p[1] * T for p in parts])
            k = len(parts)
            band = 0.78
            ty = [y + band / 2 - band * (j + 0.5) / k for j in range(k)]
            ax.plot([x0 - 0.06, x0 - 0.06], [y - T / 2, y + T / 2], color=INK["en"], lw=3, solid_capstyle="butt")
            for j, (lab, sh, col) in enumerate(parts):
                h = sh * T
                ribbon(ax, x0, tops[j], tops[j] - h, x0 + W, ty[j] + h / 2, ty[j] - h / 2, col)
                grey = col == GREY
                ax.text(x0 + W + 0.1, ty[j], f"{lab}  {sh*100:.0f}%", va="center", ha="left", fontsize=11 if not grey else 10,
                        color=TEXT2 if grey else INK[tl], style="italic" if grey else "normal", fontweight="bold" if j == 0 and not grey else "normal")
                rows.append(dict(english=src, target_lang=tl, rendering=lab, share=round(sh, 3), n=n))
            eff = float(e[(e.source_term == src) & (e.target_lang == tl)].effective_renderings.iloc[0])
            rows[-1]["effective_renderings"] = eff
    for tl in langs:
        ax.text(COLX[tl], 0.75, f"→ {LNAME[tl]}", fontsize=15, fontweight="bold", color=INK[tl], va="bottom")
    ax.text(2.9, 0.75, "English source", fontsize=13, color=INK["en"], ha="right", va="bottom")
    ax.set_xlim(0, 21.6); ax.set_ylim(-(len(order) - 1) * ROWH - 0.6, 1.25)
    ax.axis("off")
    frame(fig, "The state words cross every border as one word; the person words fray in every language",
          sub="How EU Parliament translators rendered each English word in French, German and Italian, on the same sentences. "
              "Ribbon width = share of sentences; the three most common renderings are named, renderings under 6% fold into the "
              "grey strand. Rows run from the cleanest translation (top) to the most scattered (bottom).",
          source="Source: Europarl v8 via OPUS (speeches 1996–2011), EN–FR–DE–IT sentence sets joined on the identical English "
                 "sentence (15,633 sets with a term of interest); renderings matched by ordered rules, see FINDINGS §6.",
          top=0.9, bottom=0.05)
    save(fig, "F15_translation_fan", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
