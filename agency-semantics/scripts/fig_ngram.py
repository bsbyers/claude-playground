"""F10 (sustainability round trip as a template for sovereignty) and F2 (a century of ladder words). Google Books Ngram."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from viz import LANG, TEXT2, end_label, frame, save, stack_labels, vline

C = Path(__file__).parents[1] / "data/clean"
SRC = "Source: Google Books Ngram (2022 corpora en / de / fr), case-insensitive, smoothing 0, then 3-year centred mean computed by us."


def load():
    d = pd.read_csv(C / "ngram.csv")
    d["sm"] = d.groupby(["lang", "term"]).rate.transform(lambda s: s.rolling(3, center=True, min_periods=1).mean())
    return d


def ser(d, lang, term):
    return d[(d.lang == lang) & (d.term == term)].set_index("period").sm


def f10(d):
    fig, axes = plt.subplots(1, 3, figsize=(14, 5.4), gridspec_kw=dict(width_ratios=[1.5, 1, 1], wspace=0.62))
    rows = []
    panels = [
        ("Sustainability: the root word vs the Brundtland phrase", 1940, [("de", "Nachhaltigkeit", "Nachhaltigkeit", "-"), ("en", "sustainability", "sustainability", "-"),
                                                                       ("fr", "développement durable", "développement durable", "-"),
                                                                       ("de", "nachhaltige Entwicklung", "nachhaltige Entwicklung", ":"), ("en", "sustainable development", "sustainable development", ":")]),
        ("Sovereignty (plain)", 1900, [("fr", "souveraineté", "souveraineté", "-"), ("de", "Souveränität", "Souveränität", "-"), ("en", "sovereignty", "sovereignty", "-")]),
        ("Digital sovereignty", 2005, [("fr", "souveraineté numérique", "souveraineté numérique", "-"), ("de", "digitale Souveränität", "digitale Souveränität", "-"),
                                       ("en", "digital sovereignty", "digital sovereignty", "-")]),
    ]
    for ax, (title, x0, items) in zip(axes, panels):
        ax.set_xlim(x0, 2022)
        labs = []
        for lang, term, lab, ls in items:
            s = ser(d, lang, term).loc[x0:]
            idx = s / s.max() * 100
            ax.plot(idx.index, idx.values, color=LANG[lang], lw=2 if ls == "-" else 1.4, ls=ls)
            pk = idx.idxmax()
            ax.plot([pk], [100], "o", color=LANG[lang], ms=5, mec="white", mew=1.2)
            for y, v in idx.items():
                rows.append(dict(panel=title, lang=lang, term=term, year=y, index_peak100=round(v, 2), per_million=s.loc[y]))
            labs.append((idx.iloc[-1], f"{lab}\npeak {pk} · now {idx.iloc[-1]:.0f}", LANG[lang]))
        ax.set_title(title); ax.set_ylim(0, 108)
        stack_labels(ax, 2022, labs, min_gap=12, hi=104, fontsize=7)
    axes[0].set_ylabel("index, each term's own 3-yr peak = 100")
    vline(axes[0], 1987, "Brundtland", y=0.62); vline(axes[0], 1992, "Rio", y=0.55)
    axes[0].text(1942, 88, "German forestry word since Carlowitz (1713):\n'Nachhaltigkeit' in print throughout the 1800s\n(index 2–5 of its 2011 peak); English and\nFrench terms ~0 before 1970", fontsize=7.5, color=TEXT2)
    vline(axes[2], 2014, "Bellanger,\nLa souveraineté\nnumérique", y=0.45); vline(axes[2], 2019.8, "Gaia-X", y=0.6)
    vline(axes[1], 1992, "Maastricht", y=0.25)
    for ax in axes:
        ax.margins(x=0)
    fig.subplots_adjust(right=0.88, left=0.05)
    frame(fig, "The word's home language tires of it first: 'développement durable' and 'nachhaltige Entwicklung' are\n"
               "down ~50% from peak while English 'sustainable development' is still at its maximum",
          "Each line indexed to its own 3-year peak (dot). Dotted = Brundtland-era phrase. Plain 'sovereignty' shows the same split (FR/DE peaked 1994–2000, EN 2017);\n"
          "'digital sovereignty' is too young to tell — all three still at their maximum in 2022",
          SRC + " Books stop in 2022; the AI turn is not visible here.", top=0.76, bottom=0.1)
    save(fig, "F10_sustainability_template", pd.DataFrame(rows))


def f2(d):
    concepts = [("capacity", [("en", "agency"), ("de", "Handlungsfähigkeit"), ("fr", "agentivité")]),
                ("choice", [("en", "freedom of choice"), ("de", "Entscheidungsfreiheit"), ("fr", "libre arbitre")]),
                ("maturity / emancipation", [("en", "emancipation"), ("de", "Mündigkeit"), ("fr", "émancipation")]),
                ("self-determination", [("en", "self-determination"), ("de", "Selbstbestimmung"), ("fr", "autodétermination")]),
                ("autonomy", [("en", "autonomy"), ("de", "Autonomie"), ("fr", "autonomie")]),
                ("co-decision", [("en", "co-determination"), ("de", "Mitbestimmung"), ("fr", "autogestion")]),
                ("power to decide", [("en", "decision-making power"), ("de", "Entscheidungsgewalt"), ("fr", "pouvoir de décision")]),
                ("sovereignty", [("en", "sovereignty"), ("de", "Souveränität"), ("fr", "souveraineté")]),
                ("empowerment", [("en", "empowerment"), ("de", "Empowerment (loan)"), ("fr", "autonomisation")])]
    fig, axes = plt.subplots(3, 3, figsize=(12.5, 9.5), sharex=True)
    rows = []
    for ax, (c, items) in zip(axes.flat, concepts):
        labs = []
        for lang, term in items:
            s = ser(d, lang, term).loc[1900:2022]
            ax.plot(s.index, s.values, color=LANG[lang], lw=1.6)
            labs.append((s.iloc[-1], term, LANG[lang]))
            rows += [dict(concept=c, lang=lang, term=term, year=y, per_million=v) for y, v in s.items()]
        ax.set_title(c); ax.set_xlim(1900, 2022); ax.set_ylim(bottom=0)
        top = ax.get_ylim()[1]
        stack_labels(ax, 2022, labs, min_gap=top * 0.11, hi=top * 0.98, fontsize=7, dx_frac=0.03)
        for x in (1918, 1968, 1976, 1983, 1987):
            ax.axvline(x, color="#e0e0e0", lw=0.7, zorder=0)
    for ax in axes[:, 0]:
        ax.set_ylabel("per million words")
    fig.subplots_adjust(right=0.9, hspace=0.38, wspace=0.62)
    frame(fig, "Before AI, each language already leaned on different rungs: German on Selbstbestimmung and\n"
               "Mitbestimmung (peak 1974, now −80%), English on empowerment; only English 'sovereignty' was still rising in 2022",
          "Blue = English, orange = German, aqua = French. Per million words; shared y-scale within a panel, not across panels.\n"
          "Vertical rules: 1918 Wilson's Fourteen Points · 1968 · 1976 Mitbestimmungsgesetz · 1983 census ruling (informationelle Selbstbestimmung) · 1987 Brundtland",
          SRC + "\n'agency' (EN) includes the organisation sense; French 'pouvoir d'agir' falls below Ngram's 4-gram threshold, so 'agentivité' stands in.",
          top=0.83, bottom=0.08)
    save(fig, "F2_century_of_ladder_words", pd.DataFrame(rows))


if __name__ == "__main__":
    d = load()
    f10(d)
    f2(d)
