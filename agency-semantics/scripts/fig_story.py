"""Three hero figures for the storyline (16 Dec): the handover, the one-way mirror, the Atlantic crossing.
Shared look: few words on the canvas, direct labels, one accent colour per idea.
  human / psychology  #6a4ce2 (violet)   machine / AI  #ec4647 (coral)   Europe #0e3d7e (navy)   US #ec4647 (coral)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
HUMAN, MACHINE, OTHER, EU, US = "#6a4ce2", "#ec4647", "#d9d9d9", "#0e3d7e", "#ec4647"


def handover():
    """Who owns 'agentic' in English papers: psychology vs AI share by year (one consistent yearly sample)."""
    s = pd.read_csv(C / "sense_agentic_by_year.csv")
    s = s[(s["sample"] == "agentic_en") & (s.year.between(2010, 2026))]
    y = s.pivot_table(index="year", columns="label", values="share").fillna(0)
    ai, psy = y["AI / computing"], y["psychology / social science"]
    oth = 1 - ai - psy
    x = y.index.values.astype(float) + 0.5  # each year's share plotted at mid-year
    fig, ax = plt.subplots(figsize=(13, 6.6))
    ax.stackplot(x, psy.values, oth.values, ai.values, colors=[HUMAN, OTHER, MACHINE], alpha=0.95, lw=0)
    ax.set_xlim(2010.5, 2026.5); ax.set_ylim(0, 1)
    ax.set_yticks([0, 0.5, 1], ["0%", "50%", "100%"]); ax.grid(False)
    ax.set_xticks([2011.5, 2014.5, 2017.5, 2020.5, 2023.5, 2026.0], ["2011", "2014", "2017", "2020", "2023", "2026*"])
    ax.text(2012, 0.42, "psychology & social science", color="white", fontsize=16, fontweight="bold", va="center")
    ax.text(2012, 0.33, "Bandura's agentic perspective; 'agentic vs communal' traits", color="white", fontsize=11.5, va="center")
    ax.text(2026.75, 0.86, "AI & software", color=MACHINE, fontsize=14, fontweight="bold", va="center", clip_on=False)
    for yy, t in ((0.78, "2023:   8%"), (0.72, "2024: 24%"), (0.66, "2025: 74%"), (0.60, "2026: 84%")):
        ax.text(2026.75, yy, t, color=MACHINE, fontsize=12, va="center", clip_on=False, family="DejaVu Sans Mono")
    ax.text(2026.75, 0.12, "psychology", color=HUMAN, fontsize=12, fontweight="bold", va="center", clip_on=False)
    ax.text(2026.75, 0.06, "2026: 6%", color=HUMAN, fontsize=12, va="center", clip_on=False, family="DejaVu Sans Mono")
    for xx, lab, side in ((2023.25, "AutoGPT, Mar 2023", -1), (2024.22, "Ng: 'agentic workflows', Mar 2024", -1),
                          (2024.8, "Gartner top trend, Oct 2024", -1), (2025.06, "OpenAI Operator, Jan 2025", 1)):
        ax.plot([xx, xx], [0, 1], color="white", lw=0.9, ls=(0, (2, 2)), alpha=0.9)
        ax.text(xx + side * 0.06, 0.015, lab, rotation=90, ha="right" if side < 0 else "left", va="bottom", fontsize=9.5, color="white")
    frame(fig, "In one year, 'agentic' changed owners: a psychology word for decades became a software word in 2025",
          sub="Share of English research-paper uses of 'agentic' by sense, 2011–2026 (it was a psychology word back to the 1990s). Quarterly samples put the crossing at 2025 Q1.",
          source="Source: OpenAlex abstracts, up to 200 sampled papers a year; senses labelled by rules and hand-audited "
                 "(92–100% precision). *2026 = to 15 Dec.")
    fig.subplots_adjust(right=0.84)
    save(fig, "S1_handover", pd.DataFrame({"year": x, "ai": ai.values, "psychology": psy.values, "other": oth.values}))


def mirror():
    """Butterfly: AI-agent papers that mention human agency (left) vs human-agency papers that mention AI (right)."""
    a = pd.read_csv(C / "agency_counts.csv")
    a = a[(a.family == "human_agency_en") & a.measure.isin(["all", "with_ai"])].pivot_table(index="year", columns="measure", values="count")
    right = (a.with_ai / a["all"] * 100).loc[2018:2026]
    h = pd.read_csv(C / "hypothesis_counts.csv")
    t = h[h.test == "T2"].pivot_table(index="year", columns=["group", "measure"], values="count")
    ag = t[("agent papers", "all")]
    left = (t[("agent papers", "human agency")] / ag * 100).reindex(right.index).fillna(0)
    oversee = (t[("agent papers", "human oversight / in the loop")] / ag * 100).reindex(right.index).fillna(0)
    fig, ax = plt.subplots(figsize=(13, 7.2))
    ys = np.arange(len(right))[::-1]
    G = 2.6  # half-width of the centre column that holds the years
    ax.barh(ys, right.values, left=G, color=HUMAN, height=0.62)
    ax.barh(ys, -oversee.values, left=-G, color="#f6caca", height=0.62)
    ax.barh(ys, -left.values, left=-G, color=MACHINE, height=0.62)
    for yy, yr, r, l, o in zip(ys, right.index, right.values, left.values, oversee.values):
        ax.text(0, yy, f"{yr}*" if yr == 2026 else f"{yr}", va="center", ha="center", fontsize=11.5, color=TEXT2)
        ax.text(G + r + 0.6, yy, f"{r:.0f}%", va="center", fontsize=11.5, color=HUMAN, fontweight="bold" if yr == 2026 else "normal")
        if yr in (2024, 2026):
            ax.text(-G - o - 0.6, yy, f"{l:.1f}% human agency · {o:.0f}% 'oversight'", va="center", ha="right", fontsize=11,
                    color=MACHINE, fontweight="bold" if yr == 2026 else "normal")
    ax.set_xlim(-42, 42); ax.set_ylim(-0.7, len(right) - 0.2)
    ax.axis("off")
    ax.text(-G, len(right) - 0.05, "papers on AI agents that\nmention human agency ←", ha="right", va="bottom", fontsize=12.5,
            color=MACHINE, fontweight="bold")
    ax.text(G, len(right) - 0.05, "→ papers on human agency\nthat mention AI", ha="left", va="bottom", fontsize=12.5, color=HUMAN,
            fontweight="bold")
    frame(fig, "A one-way mirror: research on human agency now looks at AI, research on AI agents barely looks back",
          sub="Share of research papers in each group that mention the other side, by year. Light coral: AI-agent papers that "
              "mention human oversight or 'in the loop', the role the human is given instead.",
          source="Source: OpenAlex exact phrases in titles and abstracts. Human agency: English papers using 'human / personal / "
                 "individual agency' or 'sense of agency'. AI agents: 'AI agent(s)', 'agentic AI', 'LLM agents', 'autonomous agents' "
                 "(38,387 papers in 2026). *2026 = to 15 Dec.", top=0.80)
    save(fig, "S2_one_way_mirror", pd.DataFrame({"year": right.index, "human_agency_papers_mentioning_ai": right.values,
                                                  "agent_papers_mentioning_human_agency": left.values,
                                                  "agent_papers_mentioning_oversight": oversee.values}))


def crossing():
    """Two words, opposite directions: digital sovereignty EU→US (slow), AI agents US→EU (fast). Papers per 10k by region."""
    r = pd.read_csv(C / "openalex_regions.csv")
    fig, axes = plt.subplots(1, 2, figsize=(14, 6.8), gridspec_kw=dict(wspace=0.18))
    rows = []
    specs = [("data/digital sovereignty", "'Digital sovereignty' went west", "EU27", "US", 2014, (0.02, 8)),
             ("agent", "'AI agents' went east", "US", "EU27", 2016, (0.2, 120))]
    for ax, (term, title, lead, follow, x0, ylim) in zip(axes, specs):
        p = r[(r.term == term) & r.country.isin(["EU27", "US"])].pivot_table(index="period", columns="country", values="rate").loc[x0:2026]
        for cc, col, lab in (("EU27", EU, "EU authors"), ("US", US, "US authors")):
            s = p[cc].clip(lower=ylim[0])
            ax.plot(s.index, s.values, color=col, lw=3, solid_capstyle="round")
            ax.annotate(lab, (s.index[-1], s.values[-1]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=12,
                        color=col, fontweight="bold")
            rows += [dict(term=term, region=cc, year=int(k), per_10k=v) for k, v in p[cc].items()]
        # lag arrows: when does the follower reach the leader's level?
        for y_lead in ([2019, 2021] if lead == "EU27" else [2024, 2025]):
            lvl = p.loc[y_lead, lead]
            fl = p[follow]
            hit = fl[fl >= lvl].index.min()
            if pd.isna(hit):
                continue
            prev = fl[fl.index < hit]
            if len(prev):  # linear interpolation inside the year
                y1, y2 = prev.index.max(), hit
                v1, v2 = fl.loc[y1], fl.loc[y2]
                hit = y1 + (lvl - v1) / (v2 - v1) if v2 > v1 else y2
            ax.annotate("", xy=(hit, lvl), xytext=(y_lead, lvl), arrowprops=dict(arrowstyle="-|>", color=TEXT2, lw=1.4,
                                                                                    shrinkA=4, shrinkB=2))
            gap = hit - y_lead
            lab = f"{gap:.1f} yr" if gap >= 0.95 else f"{gap * 12:.0f} mo"
            if lead == "US":  # left of the arrow, above the leading line
                ax.text(y_lead - 0.12, lvl, lab, ha="right", va="center", fontsize=11.5, color=TEXT2, fontweight="bold")
            elif y_lead == 2019:  # past the arrow head, just above the follower's flat stretch
                ax.text(hit + 0.1, lvl * 1.2, lab, ha="left", va="bottom", fontsize=11.5, color=TEXT2, fontweight="bold")
            else:  # under the arrow, between the two lines
                ax.text(y_lead + 0.1, lvl * 0.86, lab, ha="left", va="top", fontsize=11.5, color=TEXT2, fontweight="bold")
        ax.set_yscale("log"); ax.set_ylim(*ylim); ax.set_xlim(x0, 2029.2)
        ticks = [v for v in (0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100) if ylim[0] < v <= ylim[1]]
        ax.set_yticks(ticks, [f"{v:g}" for v in ticks]); ax.minorticks_off()
        ax.set_xticks(range(x0, 2027, 2 if x0 % 2 == 0 else 3))
        ax.set_title(title, fontsize=14, color=TEXT, loc="left")
        ax.grid(axis="x", visible=False)
        ax.set_ylabel("papers per 10,000 (log)" if ax is axes[0] else "", fontsize=10.5)
        ax.spines["bottom"].set_bounds(x0, 2026)
    axes[0].annotate("Le Maire (2019):\n\"La souveraineté numérique\nest vitale pour notre pays\"", (2019, 0.24), xytext=(2014.3, 1.4),
                     fontsize=10, color=EU, style="italic", arrowprops=dict(arrowstyle="-", color="#9fb0d6"))
    axes[0].annotate("Microsoft (2025): \"the most\ncomprehensive set of\nsovereignty solutions\"", (2025, 1.33), xytext=(2019.6, 4.0),
                     fontsize=10, color=US, style="italic", arrowprops=dict(arrowstyle="-", color="#f2b0b0"))
    frame(fig, "Two words crossed the Atlantic in opposite directions: sovereignty went west over years, agents went east within months",
          sub="Research papers per 10,000 using each vocabulary, by the region of the authors' institutions. Arrows: how long the "
              "follower took to reach the leader's level.",
          source="Source: OpenAlex exact phrases (digital / data sovereignty; AI agent(s), agentic AI, LLM agents, autonomous agents), "
                 "all languages, EU-27 vs US author institutions; quotes from verified posts (FINDINGS §11f). 2026 = to 15 Dec.", top=0.80)
    save(fig, "S3_atlantic_crossing", pd.DataFrame(rows))


if __name__ == "__main__":
    handover()
    mirror()
    crossing()
