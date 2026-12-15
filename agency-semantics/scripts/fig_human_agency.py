"""Human agency, now defined against the machine: share of research papers on human agency that also mention AI,
by language and year (OpenAlex exact phrases). EN 'human agency' / 'sense of agency' / 'personal agency' / 'individual agency';
DE Handlungsfähigkeit; FR agentivité / pouvoir d'agir; IT agentività (too few papers: shown as open circles).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
FAM = {"human_agency_en": ("en", "English: human agency, sense of agency"), "handlungsfaehigkeit_de": ("de", "German: Handlungsfähigkeit"),
       "agentivite_fr": ("fr", "French: agentivité, pouvoir d'agir"), "agentivita_it": ("it", "Italian: agentività")}
COL = {"en": "#257de0", "de": "#f47230", "fr": "#00b894", "it": "#6a4ce2"}
INK = {"en": "#1b64be", "de": "#a84a14", "fr": "#007a63", "it": "#6a3fb0"}


def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def main():
    a = pd.read_csv(C / "agency_counts.csv")
    a = a[a.family.isin(FAM) & a.measure.isin(["all", "with_ai"])]
    p = a.pivot_table(index=["family", "year"], columns="measure", values="count").reset_index()
    p["share"] = p.with_ai / p["all"]
    lo, hi = zip(*[wilson(k, n) for k, n in zip(p.with_ai, p["all"])])
    p["lo"], p["hi"] = lo, hi
    fig, ax = plt.subplots(figsize=(12.5, 7.6))
    for fam, (lang, name) in FAM.items():
        g = p[p.family == fam].sort_values("year")
        if lang == "it":  # Italian 'ai' is also a preposition ('to the'), so the AI filter over-matches: not plotted
            continue
        ax.fill_between(g.year, g.lo * 100, g.hi * 100, color=COL[lang], alpha=0.15, lw=0)
        ax.plot(g.year, g.share * 100, color=COL[lang], lw=2.6, marker="o", ms=6, mec="white", zorder=4)
        last = g.iloc[-1]
        ax.annotate(f"{name}\n{last.share*100:.0f}% of {int(last['all']):,} papers", (last.year, last.share * 100), xytext=(12, 0),
                    textcoords="offset points", va="center", fontsize=11, color=INK[lang])
    ax.set_xlim(2015.6, 2029.4); ax.set_ylim(0, 45)
    ax.set_xticks(range(2016, 2027, 2), [str(y) for y in range(2016, 2026, 2)] + ["2026*"])
    ax.set_yticks([0, 10, 20, 30, 40], ["0%", "10%", "20%", "30%", "40%"])
    ax.spines["bottom"].set_bounds(2016, 2026)
    frame(fig, "Human agency is now written about against the machine: in English, 38% of papers on it mention AI, "
               "four times the German share",
          sub="Share of research papers using each language's human-agency words that also mention AI "
              "(artificial intelligence, AI, LLM, generative AI; KI, künstliche Intelligenz; IA, intelligence artificielle). "
              "Bands = 95% intervals.",
          source="Source: OpenAlex exact-phrase counts in titles and abstracts, by publication year; English restricted to "
                 "English-language papers. *2026 = to 15 Dec. Abbreviations such as AI/KI/IA can match unrelated senses; "
                 "the trend, not the level, is the finding. Italian (agentività) is left out: 3–19 papers a year, and Italian 'ai' is also a preposition.", top=0.84)
    save(fig, "F16_human_agency_vs_ai", p)


if __name__ == "__main__":
    main()
