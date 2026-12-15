"""T1 — Public search (Google Trends): agent words vs sovereignty words, by region and year.
Each comparison comes from ONE Trends payload, so the ratio is valid within region; regions are not compared on levels.
Score = log2(mean interest of agent terms / mean interest of sovereignty terms); December 2026 (partial) dropped.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
PAIRS = [("United States", "us_agent_vs_sov", ["AI agent", "agentic AI"], ["sovereign AI", "digital sovereignty"]),
         ("Worldwide", "ww_agent_vs_sov", ["AI agent", "agentic AI"], ["sovereign AI", "digital sovereignty"]),
         ("France", "fr_terms", ["agent IA", "IA agentique"], ["souveraineté numérique", "IA souveraine"]),
         ("Switzerland", "ch_terms", ["KI-Agent", "agent IA"], ["digitale Souveränität", "souveraineté numérique"]),
         ("Germany", "de_terms", ["KI-Agent", "agentische KI"], ["digitale Souveränität", "souveräne KI"])]
YEARS = {2024: "#84b9f3", 2025: "#338ced", 2026: "#0e3d7e"}


def main():
    t = pd.read_csv(C / "trends.csv")
    t = t[t.period < "2026-12"]
    t["year"] = t.period.str[:4].astype(int)
    rows = []
    for region, f, ag, sv in PAIRS:
        for y in YEARS:
            s = t[(t.file == f) & (t.year == y)]
            a = s[s.term.isin(ag)].groupby("term").interest.mean().sum()
            b = s[s.term.isin(sv)].groupby("term").interest.mean().sum()
            rows.append(dict(region=region, year=y, agent_interest=round(a, 2), sovereignty_interest=round(b, 2),
                             log2_ratio=np.log2(max(a, 0.25) / max(b, 0.25))))
    d = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(12, 6.8))
    lim = 5.5
    ax.axvspan(-lim, 0, color="#f6f3ff", zorder=0); ax.axvspan(0, lim, color="#f1f7ff", zorder=0)
    ax.axvline(0, color="#999999", lw=1)
    for i, (region, *_ ) in enumerate(PAIRS):
        s = d[d.region == region].sort_values("year")
        ax.plot(s.log2_ratio, [i] * len(s), color="#c9c9c9", lw=2, zorder=1)
        for _, r in s.iterrows():
            thin = max(r.agent_interest, r.sovereignty_interest) < 3  # near Google's floor: direction only
            ax.scatter(r.log2_ratio, i, s=150, facecolor="white" if thin else YEARS[r.year],
                       edgecolor=YEARS[r.year], lw=1.8, zorder=3)
        last = s.iloc[-1]
        x = last.log2_ratio
        lab = f"2026: agents {last.agent_interest:.0f} vs sovereignty {last.sovereignty_interest:.0f}"
        ax.annotate(lab, (x, i), xytext=(0, 13), textcoords="offset points", ha="center", fontsize=10, color=TEXT2)
    ax.set_yticks(range(len(PAIRS)), [p[0] for p in PAIRS], fontsize=12)
    ax.set_ylim(len(PAIRS) - 0.4, -0.7)
    ticks = [-4, -2, 0, 2, 4]
    ax.set_xticks(ticks, ["16× more\nsovereignty", "4×", "even", "4×", "16× more\nagents"])
    ax.set_xlim(-lim, lim); ax.grid(False)
    ax.text(-lim + 0.15, -0.55, "searches lean to sovereignty", fontsize=10.5, color="#6a4ce2", va="center")
    ax.text(lim - 0.15, -0.55, "searches lean to agents", fontsize=10.5, color="#1757ac", va="center", ha="right")
    for k, (y, c) in enumerate(YEARS.items()):
        ax.scatter(-lim + 0.3 + k * 0.9, len(PAIRS) - 0.55, s=90, color=c, edgecolor="white", zorder=4)
        ax.text(-lim + 0.45 + k * 0.9, len(PAIRS) - 0.55, str(y) + ("*" if y == 2026 else ""), fontsize=10, va="center", color=TEXT)
    frame(fig, "Of five regions, Germany is the only one where people still search 'digital sovereignty' more than 'AI agents'",
          sub="Google Trends, web search, monthly. Agent terms vs sovereignty terms in the local language, compared within "
              "one Trends request per region (levels are not comparable across regions). US/worldwide: AI agent + agentic AI "
              "vs sovereign AI + digital sovereignty; DE, FR, CH: the local equivalents.",
          source="Source: Google Trends (trends.google.com), pulled 15 Dec 2026; values below 1 set to 0.5. *2026 = Jan–Nov "
                 "(December partial, dropped). Open circle = both sides under 3 (near the floor; direction only).", top=0.8)
    save(fig, "T1_public_search", d)


if __name__ == "__main__":
    main()
