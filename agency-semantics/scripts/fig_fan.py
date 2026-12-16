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
    lab = {"capacité / pouvoir d'agir": "pouvoir d'agir", "conferire / dare potere": "dare potere",
           "pouvoir (power)": "pouvoir / contrôle (power)", "potere / controllo (power)": "potere / controllo (power)",
           "agentic AI (English loan)": "'agentic AI' (as is)", "agentic (English loan)": "'agentic' (as is)", "handeln / aktiv sein (acting)": "handeln / aktiv (acting)",
           "agire / azione / protagonisti (acting)": "agire / azione (acting)"}.get(lab, lab)
    if " / " in lab and not lab.endswith(")"):
        lab = lab.split(" / ")[0]
    return lab.replace(" (loan)", " (English loan)").replace("Selbstbestimmung(srecht)", "Selbstbestimmung").replace("Entscheidungsbefugnis(se)", "Entscheidungsbefugnis")


def main():
    r = pd.read_csv(C / "europarl_renderings_en4.csv")
    r["note"] = "EU Parliament speeches"
    # 'agency' in the human sense: TED talks and Project Syndicate op-eds (OPUS), coded in build step (FINDINGS §11h)
    o = pd.read_csv(C / "opus_agency_renderings.csv")
    o["rendering"] = o.rendering.replace({"rephrased / dropped": "other / paraphrase"})
    o["note"] = "TED talks and op-eds"
    # 'agentic' and 'agentic AI': what people search (Google Trends, Jul–Dec 2026, one request per country: loanword and
    # local word on one scale). The bare adjective and the phrase are separate rows.
    t = pd.read_csv(C / "trends.csv"); t["period"] = pd.to_datetime(t.period)
    win = (t.period >= "2026-07-01") & (t.period < "2026-12-16")
    ag = []
    for tl, geo, f, bare, phrase in (("fr", "FR", "fr_agentic_split", "agentique", "IA agentique"),
                                     ("de", "DE", "de_agentic_split", "agentisch", "agentische KI"),
                                     ("it", "IT", "it_agentic_split", "agentico", "IA agentica")):
        m = t[win & (t.file == f) & (t.geo == geo)].groupby("term").interest.mean()
        for src, loanw, native in (("agentic", "agentic", bare), ("agentic AI", "agentic AI", phrase)):
            tot = m[loanw] + m[native]
            ag += [dict(source_term=src, target_lang=tl, rendering=f"{loanw} (English loan)", share=m[loanw] / tot, n=0),
                   dict(source_term=src, target_lang=tl, rendering=native, share=m[native] / tot, n=0)]
    ag = pd.DataFrame(ag); ag["note"] = "Google searches, Jul–Dec 2026"
    r = pd.concat([o.rename(columns={"source_term": "source_term"}).assign(source_term="agency (human sense)"), ag, r], ignore_index=True)
    order = ["agency (human sense)", "agentic", "agentic AI", "empowerment / empower", "capacity to act", "freedom of choice",
             "self-determination", "autonomy", "sovereignty"]
    langs = ["fr", "de", "it"]
    fig, ax = plt.subplots(figsize=(17, 16))
    ROWH, T, W = 1.0, 0.42, 1.8          # row height, ribbon thickness at source, ribbon length
    COLX = {"fr": 3.2, "de": 9.4, "it": 15.6}  # x where each language's ribbons start
    rows = []
    for i, src in enumerate(order):
        y = -i * ROWH
        rr = r[r.source_term == src]
        note = rr.note.iloc[0]
        ns = "/".join(str(int(rr[rr.target_lang == l].n.iloc[0])) for l in langs) if src.startswith("agency") else str(int(rr.n.iloc[0]))
        sub_note = note if src.startswith("agentic") else f"{note}, n = {ns}"
        ax.text(2.9, y + 0.05, src.replace("empowerment / empower", "empowerment"), ha="right", va="center", fontsize=14,
                fontweight="bold", color=INK["en"])
        ax.text(2.9, y - 0.25, sub_note, ha="right", va="center", fontsize=9.5, color=TEXT2)
        if i:
            ax.plot([0.2, 21.4], [y + ROWH / 2] * 2, color="#eeeeee", lw=0.8, zorder=0)
        for tl in langs:
            sub = r[(r.source_term == src) & (r.target_lang == tl)]
            named = sub[(sub.rendering != "other / paraphrase") & (sub.share >= (0.0 if src.startswith("agentic") else MIN))].sort_values("share", ascending=False).head(MAXLAB)
            parts = [(short(s.rendering), s.share, RANK[k]) for k, (_, s) in enumerate(named.iterrows())]
            rest = 1 - sum(p[1] for p in parts)
            if rest > 0.005:
                parts.append(("other / paraphrase" if src != "agency (human sense)" else "rephrased or other", rest, GREY))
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
                rows.append(dict(english=src, source=note, target_lang=tl, rendering=lab, share=round(sh, 3)))
    for tl in langs:
        ax.text(COLX[tl], 0.75, f"→ {LNAME[tl]}", fontsize=15, fontweight="bold", color=INK[tl], va="bottom")
    ax.text(2.9, 0.75, "English source", fontsize=13, color=INK["en"], ha="right", va="bottom")
    ax.set_xlim(0, 21.6); ax.set_ylim(-(len(order) - 1) * ROWH - 0.6, 1.25)
    ax.axis("off")
    frame(fig, "Translators rephrase 'agency', the public imports 'agentic' and 'agentic AI' whole (France excepted), "
               "and only the state word 'sovereignty' crosses every border intact",
          sub="How each English word comes out in French, German and Italian. Ribbon width = share; the three most common "
              "renderings are named, renderings under 6% fold into the grey strand. Each row names its source: human-sense "
              "'agency' from TED talks and op-eds, 'agentic' and 'agentic AI' from what people search, the rest from EU Parliament speeches.",
          source="Sources: OPUS TED2020 and News-Commentary v16 (human-sense 'agency', organisation senses removed); Google Trends "
                 "(Jul–Dec 2026, one request per country); Europarl v8 via OPUS (speeches 1996–2011, EN–FR–DE–IT sentence sets joined on "
                 "the identical English sentence). Renderings matched by ordered rules, see FINDINGS §6 and §11h.",
          top=0.9, bottom=0.05)
    save(fig, "F20_agency_does_not_translate", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
