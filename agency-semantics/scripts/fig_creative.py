"""Two non-standard figures.

F12 — Translation rope: each German word is a rung; ribbons carry it into English (Europarl DE→EN, width ∝ share).
F13 — Agency compass: venues placed by WHOSE sovereignty (collective ↔ private holder) and WHO ACTS in agent
       sentences (agent as grammatical subject vs used / acted on); 95% Wilson intervals as crosshairs.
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
GREY = "#cfcfcf"
INK_DE, INK_EN = "#a84a14", "#1b64be"
MIN_SHARE = 0.04


def ribbon(ax, x0, y0a, y0b, x1, y1a, y1b, color, alpha):
    """Filled band from vertical segment (x0, y0a..y0b) to (x1, y1a..y1b) with cubic-bezier edges."""
    xm = (x0 + x1) / 2
    verts = [(x0, y0a), (xm, y0a), (xm, y1a), (x1, y1a), (x1, y1b), (xm, y1b), (xm, y0b), (x0, y0b), (x0, y0a)]
    codes = [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.LINETO, MPath.CURVE4, MPath.CURVE4,
             MPath.CURVE4, MPath.CLOSEPOLY]
    ax.add_patch(PathPatch(MPath(verts, codes), facecolor=color, edgecolor="white", lw=0.6, alpha=alpha))


def clean(r):
    return r.replace(" (other)", "").replace("personal / individual responsibility", "personal responsibility")


def f12():
    r = pd.read_csv(C / "europarl_renderings.csv")
    e = pd.read_csv(C / "europarl_entropy.csv")
    r = r[(r.source_lang == "de") & (r.target_lang == "en")]
    e = e[(e.source_lang == "de") & (e.target_lang == "en")].dropna(subset=["effective_renderings"])
    order = e.sort_values("effective_renderings").source_term.tolist()
    fig, ax = plt.subplots(figsize=(12, 14))
    T, BAND = 0.56, 0.86            # ribbon thickness at the rung (=100%), vertical room for labels per rung
    XL, XR, X1 = 0.0, 3.3, 6.6      # ladder rails, ribbon end
    rows = []
    for i, term in enumerate(order):
        y = -i
        sub = r[r.source_term == term]
        n = int(sub.n.iloc[0])
        named = sub[(sub.rendering != "other / paraphrase") & (sub.share >= MIN_SHARE)].sort_values("share", ascending=False)
        rest = 1 - named.share.sum()
        parts = [(clean(s.rendering), s.share, RANK[min(k, 3)], 0.92) for k, (_, s) in enumerate(named.iterrows())]
        parts.append(("paraphrase / no single word", rest, GREY, 0.75))
        # source side: stacked, centred on the rung
        tops = y + T / 2 - np.cumsum([0] + [p[1] * T for p in parts])
        # target side: labels spread evenly over the band, ribbon ends centred on them
        k = len(parts)
        ty = [y + BAND / 2 - BAND * (j + 0.5) / k for j in range(k)] if k > 1 else [y]
        for j, (lab, sh, col, al) in enumerate(parts):
            h = sh * T
            ribbon(ax, XR, tops[j], tops[j] - h, X1, ty[j] + h / 2, ty[j] - h / 2, col, al)
            grey = col == GREY
            ax.text(X1 + 0.12, ty[j], f"{lab}", va="center", ha="left", fontsize=11.5 if not grey else 10.5,
                    color=INK_EN if not grey else TEXT2, style="italic" if grey else "normal",
                    fontweight="bold" if j == 0 and not grey else "normal")
            ax.text(X1 + 3.95, ty[j], f"{sh*100:.0f}%", va="center", ha="right", fontsize=11, color=TEXT2 if grey else TEXT)
            rows.append(dict(rung=i + 1, german=term, english=lab, share=round(sh, 4), n=n))
        eff = float(e[e.source_term == term].effective_renderings.iloc[0])
        # the rung itself
        ax.plot([XL, XR], [y, y], color="#8a6a55", lw=3.2, solid_capstyle="butt", zorder=3)
        ax.text((XL + XR) / 2, y + 0.04, term.replace(" / mündig", ""), ha="center", va="bottom", fontsize=13.5,
                fontweight="bold", color=INK_DE, zorder=4)
        ax.text((XL + XR) / 2, y - 0.07, f"{eff:.1f} effective renderings · n={n}", ha="center", va="top", fontsize=9.5,
                color=TEXT2, zorder=4)
        rows[-1]["effective_renderings"] = eff
    lo, hi = -(len(order) - 1) - 0.62, 0.62
    for x in (XL, XR):
        ax.plot([x, x], [lo, hi], color="#8a6a55", lw=4, solid_capstyle="round", zorder=2)
    ax.text(XL - 0.25, 0, "holds\ntogether", ha="right", va="center", fontsize=10.5, color=TEXT2)
    ax.text(XL - 0.25, -(len(order) - 1), "frays", ha="right", va="center", fontsize=10.5, color=TEXT2)
    ax.annotate("", xy=(XL - 0.6, -(len(order) - 1) + 0.25), xytext=(XL - 0.6, -0.35),
                arrowprops=dict(arrowstyle="-|>", color=TEXT2, lw=1))
    ax.text((XL + XR) / 2, hi + 0.1, "German source word", ha="center", va="bottom", fontsize=11, color=INK_DE)
    ax.text(X1 + 0.12, hi + 0.1, "How EU translators rendered it in English", ha="left", va="bottom", fontsize=11, color=INK_EN)
    ax.set_xlim(XL - 1.3, X1 + 4.1); ax.set_ylim(lo - 0.1, hi + 0.45)
    ax.axis("off")
    frame(fig, "Souveränität crosses into English as one word. Mündigkeit and Entscheidungsgewalt fray into five or more",
          sub="Each rung is a German word from Europarl speeches; ribbon width is the share of aligned English sentences "
              "using each rendering. Rungs are sorted by effective renderings (2^entropy): 1 means one word always, 6 means "
              "spread evenly over six. Renderings under 4% are folded into the grey strand.",
          source="Source: Europarl v8 via OPUS (speeches 1996–2011), 1.82 M EN–DE–FR sentence triples joined on identical English sentences; "
                 "renderings matched by ordered regex, audited on samples (FINDINGS §6, §14).", top=0.9, bottom=0.05)
    save(fig, "F12_translation_rope", pd.DataFrame(rows))


def wilson(k, n, z=1.96):
    if n == 0:
        return np.nan, np.nan
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


CAT = {"academic": "#1757ac", "governance": "#6a4ce2", "social": "#f2a600"}
VENUE = {("papers", "en"): ("Papers EN", "academic"), ("papers", "de"): ("Papers DE", "academic"),
         ("papers", "fr"): ("Papers FR", "academic"), ("online", "en"): ("Hacker News", "social"),
         ("us_fed", "en"): ("US Federal Register", "governance"), ("ch_parl", "de"): ("Swiss Parliament DE", "governance"),
         ("ch_parl", "fr"): ("Swiss Parliament FR", "governance")}
PRIVATE, PUBLIC = {"individual / citizen", "organisation / customer"}, {"state / nation", "Europe / EU", "community / Indigenous"}


def compass_table():
    c = pd.read_csv(C / "usage_coded.csv")
    a = pd.read_csv(C / "usage_actor.csv")
    s = c[c.family == "sov"]
    out = []
    for (src, lang), (name, cat) in VENUE.items():
        for per in ["2018–23", "2024–26"]:
            g = s[(s.source == src) & (s.lang == lang) & (s.period == per)]
            h = g.holder.fillna("unspecified").str.split("|").explode()
            h = h[h != "unspecified"]
            kx, nx = int(h.isin(PRIVATE).sum()), int(h.isin(PRIVATE | PUBLIC).sum())
            ga = a[(a.source == src) & (a.lang == lang) & (a.period == per)]
            role = ga.agent_role[ga.agent_role != "named only"]
            ky, ny = int((role == "actor").sum()), len(role)
            x_lo, x_hi = wilson(kx, nx)
            y_lo, y_hi = wilson(ky, ny)
            out.append(dict(venue=name, category=cat, source=src, lang=lang, period=per,
                            x_private_share=kx / nx if nx else np.nan, x_lo=x_lo, x_hi=x_hi, n_holders=nx,
                            y_agent_actor_share=ky / ny if ny else np.nan, y_lo=y_lo, y_hi=y_hi, n_agent_clauses=ny))
    return pd.DataFrame(out)


def f13():
    t = compass_table()
    cr = pd.read_csv(C / "crypto_sov.csv")
    fig, ax = plt.subplots(figsize=(13, 11))
    ax.set_xlim(-0.03, 0.75); ax.set_ylim(0.12, 0.72)
    ax.axvline(0.25, color="#d9d9d9", lw=1, zorder=0); ax.axhline(0.40, color="#d9d9d9", lw=1, zorder=0)
    ax.grid(False)
    # quadrant captions (what a venue in that corner sounds like)
    q = dict(fontsize=10.5, color="#9a9a9a", style="italic")
    ax.text(-0.02, 0.70, "the nation's AI acts", va="top", **q)
    ax.text(0.74, 0.70, "my agent acts", va="top", ha="right", **q)
    ax.text(-0.02, 0.135, "the nation deploys tools", va="bottom", **q)
    ax.text(0.74, 0.135, "I use tools", va="bottom", ha="right", **q)
    now = t[t.period == "2024–26"]
    MIN_N = 15
    lab_off = {"Papers DE": (12, 10), "Papers FR": (-12, 14), "Papers EN": (-16, -14), "Hacker News": (14, 12),
               "US Federal Register": (12, -4)}
    for _, row in now.iterrows():
        if row.n_agent_clauses < MIN_N or row.n_holders < MIN_N:
            continue
        col = CAT[row.category]
        ax.plot([row.x_lo, row.x_hi], [row.y_agent_actor_share] * 2, color=col, lw=1.4, alpha=0.45, zorder=2)
        ax.plot([row.x_private_share] * 2, [row.y_lo, row.y_hi], color=col, lw=1.4, alpha=0.45, zorder=2)
        size = 60 + 2.2 * np.sqrt(row.n_holders * row.n_agent_clauses)
        ax.scatter(row.x_private_share, row.y_agent_actor_share, s=size, color=col, edgecolor="white", lw=1.5, zorder=4)
        dx, dy = lab_off.get(row.venue, (10, 8))
        ax.annotate(f"{row.venue}\n{row.x_private_share*100:.0f}% private · {row.y_agent_actor_share*100:.0f}% agent acts",
                    (row.x_private_share, row.y_agent_actor_share), xytext=(dx, dy), textcoords="offset points",
                    ha="left" if dx > 0 else "right", va="bottom" if dy > 0 else "top", fontsize=11, color=TEXT, zorder=5)
    # movement 2018–23 → 2024–26 where both periods have enough sentences on both axes
    for name in ["Hacker News", "Papers EN"]:
        p = t[t.venue == name].set_index("period")
        if min(p.n_holders.min(), p.n_agent_clauses.min()) < MIN_N:
            continue
        x0, y0 = p.loc["2018–23", ["x_private_share", "y_agent_actor_share"]]
        x1, y1 = p.loc["2024–26", ["x_private_share", "y_agent_actor_share"]]
        col = CAT[p.category.iloc[0]]
        ax.scatter(x0, y0, s=70, facecolor="white", edgecolor=col, lw=1.8, zorder=4)
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=3,
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=2.2, shrinkA=6, shrinkB=11, connectionstyle="arc3,rad=0.18"))
        ax.annotate(f"2018–23\n{x0*100:.0f}% · {y0*100:.0f}%", (x0, y0), xytext=(10, -6),
                    textcoords="offset points", ha="left", va="top", fontsize=9.5, color=TEXT2)
    # Swiss parliament: sovereignty talk but no codable agent sentences → rug under the plot
    for _, row in now[now.source == "ch_parl"].iterrows():
        ax.plot([row.x_private_share], [0.185], marker="D", ms=8, color=CAT["governance"], mec="white", zorder=4, clip_on=False)
    sw = now[now.source == "ch_parl"]
    ax.annotate(f"Swiss Parliament (DE {sw.x_private_share.iloc[0]*100:.0f}%, FR {sw.x_private_share.iloc[1]*100:.0f}% private):\n"
                f"no codable agent sentences, so no height", (sw.x_private_share.max(), 0.185), xytext=(14, 0),
                textcoords="offset points", va="center", fontsize=10, color=TEXT2)
    ax.set_xticks([0, 0.25, 0.5, 0.75], ["0%", "25%", "50%", "75%"]); ax.set_yticks([0.2, 0.3, 0.4, 0.5, 0.6, 0.7], ["20%", "30%", "40%", "50%", "60%", "70%"])
    ax.set_xlabel("Whose sovereignty?  Share of named holders that are private (a person, firm or customer) rather than "
                  "collective (state, EU, community)  →", fontsize=11, color=TEXT, labelpad=10)
    ax.set_ylabel("Who acts?  Share of AI-agent clauses where the agent is the grammatical subject  →", fontsize=11, color=TEXT)
    # inset: the crypto handover on HN, the backdrop to the HN arrow
    ins = ax.inset_axes([0.62, 0.10, 0.36, 0.24])
    h = cr[cr.source == "hn_comment"].pivot(index="year", columns="family", values="count").loc[2016:2026]
    crypto = h["self-sovereign"] + h["sovereign individual"]
    ins.plot(h.index, crypto, color="#f2a600", lw=2)
    ins.plot(h.index, h["sovereign AI / cloud / digital"], color="#6a4ce2", lw=2)
    ins.set_yscale("log"); ins.set_xlim(2016, 2026.2); ins.grid(False)
    ins.set_xticks([2016, 2020, 2024, 2026], ["2016", "2020", "24", "26*"], fontsize=9)
    ins.tick_params(axis="y", labelsize=8.5)
    ins.set_facecolor("#fbfbfb")
    ins.set_title("Hacker News comments per year (log scale)", fontsize=9.5, color=TEXT2, fontweight="normal", loc="left")
    ins.text(2016.3, 260, "self-sovereign /\nsovereign individual", fontsize=9, color="#a87400", ha="left", va="bottom")
    ins.text(2024.7, 260, "sovereign AI / cloud /\ndigital / data", fontsize=9,
             color="#4a2fb5", ha="right", va="bottom")
    ax.annotate("HN moved from customers and\nindividuals to states and the EU\nas crypto-style sovereignty lost\nground (inset)",
                xy=(0.47, 0.405), xytext=(0.27, 0.27), fontsize=10, color=TEXT2, ha="left",
                arrowprops=dict(arrowstyle="-", color="#bbbbbb", lw=0.8))
    # category key
    for i, (k, col) in enumerate(CAT.items()):
        ax.scatter(0.275, 0.665 - i * 0.025, s=90, color=col, edgecolor="white", zorder=5)
        ax.text(0.287, 0.665 - i * 0.025, k, va="center", fontsize=10.5, color=TEXT)
    ax.text(0.27, 0.575, "dot = 2024–26\nopen ring = 2018–23\nlines = 95% interval", fontsize=9.5, color=TEXT2, va="center")
    frame(fig, "Hacker News moved from the customer's sovereignty to the state's; German papers leave the most room for the "
               "person. Who acts in agent sentences differs less than it looks",
          sub="Two codings of the same corpora, one per axis: the holder of 'sovereignty' in sovereign-tech sentences (x), "
              "and the grammatical role of 'AI agent' in agent sentences (y). Venues with fewer than 15 coded items on "
              "either axis are not plotted as points; US Federal Register has 17 named holders and 26 agent clauses, hence wide lines.",
          source="Sources: OpenAlex abstracts (academic), Hacker News comments via Algolia (social), US Federal Register via "
                 "GovInfo and Swiss Parliament speeches (governance). Holder: regex dictionary, audited (FINDINGS §11b); "
                 "agent role: spaCy dependency parse, 26 of 30 correct on a hand sample. *2026 = to mid-December.",
          top=0.86)
    save(fig, "F13_agency_compass", t)


if __name__ == "__main__":
    f12()
    f13()
