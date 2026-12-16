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


def lag(p, lead, follow, y_lead):
    """Years until the follower reaches the leader's level in y_lead (linear interpolation between years)."""
    lvl = p.loc[y_lead, lead]; fl = p[follow]
    hit = fl[fl >= lvl].index.min()
    if pd.isna(hit):
        return lvl, None
    prev = fl[fl.index < hit]
    if len(prev):
        y1, v1, v2 = prev.index.max(), prev.iloc[-1], fl.loc[hit]
        hit = y1 + (lvl - v1) / (v2 - v1) if v2 > v1 else hit
    return lvl, hit


def crossing():
    """Four words, EU-27 vs US authors: sovereignty, human agency (top); digital sovereignty, AI agents (bottom)."""
    r = pd.read_csv(C / "openalex_regions.csv")
    fig, axes = plt.subplots(2, 2, figsize=(14, 11), gridspec_kw=dict(wspace=0.16, hspace=0.42))
    rows = []
    specs = [  # term, title, ylim, kind, extra
        ("sovereignty (any)", "Sovereignty", (5, 30), "cross", None),
        ("agency (human sense)", "Agency (human sense)", (1, 12), "cross", None),
        ("data/digital sovereignty", "Digital sovereignty: went west, slowly", (0.02, 8), "lag", ("EU27", "US", [2019, 2021])),
        ("AI agents", "AI agents: went east within a year", (0.05, 100), "lag", ("US", "EU27", [2024, 2025])),
    ]
    for ax, (term, title, ylim, kind, extra) in zip(axes.flat, specs):
        p = r[(r.term == term) & r.country.isin(["EU27", "US"])].pivot_table(index="period", columns="country", values="rate").loc[2010:2026]
        for cc, col, lab in (("EU27", EU, "EU authors"), ("US", US, "US authors")):
            v = p[cc].clip(lower=ylim[0])
            ax.plot(v.index, v.values, color=col, lw=3, solid_capstyle="round")
            ax.annotate(lab, (v.index[-1], v.values[-1]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=11.5,
                        color=col, fontweight="bold")
            rows += [dict(term=term, region=cc, year=int(k), per_10k=x) for k, x in p[cc].items()]
        if kind == "cross":
            d = p["EU27"] > p["US"]
            yr = next(y for y in d.index if d.loc[y:].all())
            ax.axvspan(yr - 0.5, 2026.3, color=EU, alpha=0.06, lw=0)
            ax.text(yr - 0.3, ylim[0] * 1.08, f"Europe ahead\nsince {yr}", fontsize=11, color=EU, va="bottom")
        else:
            lead, follow, years = extra
            for y_lead in years:
                lvl, hit = lag(p, lead, follow, y_lead)
                if hit is None:
                    continue
                ax.annotate("", xy=(hit, lvl), xytext=(y_lead, lvl), arrowprops=dict(arrowstyle="-|>", color=TEXT2, lw=1.4, shrinkA=4, shrinkB=2))
                gap = hit - y_lead
                lab = f"{gap:.1f} yr" if gap >= 0.95 else f"{gap * 12:.0f} mo"
                if lead == "US":
                    ax.text(y_lead - 0.15, lvl, lab, ha="right", va="center", fontsize=11.5, color=TEXT2, fontweight="bold")
                else:
                    ax.text(hit + 0.15, lvl * 0.92, lab, ha="left", va="top", fontsize=11.5, color=TEXT2, fontweight="bold")
                rows.append(dict(term=term, region=f"lag {lead}->{follow} from {y_lead}", year=y_lead, per_10k=round(gap, 2)))
        ax.set_yscale("log"); ax.set_ylim(*ylim); ax.set_xlim(2010, 2029.6)
        ticks = [v for v in (0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100) if ylim[0] < v <= ylim[1]]
        ax.set_yticks(ticks, [f"{v:g}" for v in ticks]); ax.minorticks_off()
        ax.set_xticks([2010, 2014, 2018, 2022, 2026], ["2010", "2014", "2018", "2022", "2026*"])
        ax.set_title(title, fontsize=14, color=TEXT, loc="left", fontweight="bold")
        ax.grid(axis="x", visible=False)
        ax.spines["bottom"].set_bounds(2010, 2026)
        if ax in axes[:, 0]:
            ax.set_ylabel("papers per 10,000 (log)", fontsize=10.5)
    axes[1, 0].annotate("Microsoft (2025): \"the most\ncomprehensive set of\nsovereignty solutions\"", (2025, 2.12), xytext=(2010.4, 2.2),
                        fontsize=10, color=US, style="italic", arrowprops=dict(arrowstyle="-", color="#f2b0b0"))
    axes[1, 1].text(2010.4, 30, "In 2026, US papers still\nuse it 3× as often", fontsize=11, color=TEXT2, ha="left", va="center")
    frame(fig, "Two words crossed the Atlantic in opposite directions, and Europe now writes more about both sovereignty "
               "and human agency than the US does",
          sub="Research papers per 10,000 (papers with an abstract) by the region of the authors' institutions, any language. Top: the general words. "
              "Bottom: their tech compounds. Arrows: how long the follower took to reach the leader's level.",
          source="Source: OpenAlex exact phrases in titles and abstracts, EU-27 vs US author institutions. Sovereignty: sovereignty, "
                 "Souveränität, souveraineté, sovranità. Agency: human / personal / individual agency, sense of agency, agentivité, "
                 "pouvoir d'agir, Handlungsfähigkeit, agentività ('agency' alone mostly means an organisation). Digital: digital / data "
                 "sovereignty and translations. AI agents: AI / LLM agent(s), agentic AI, KI-Agent(en), agent(s) IA, IA agentique, "
                 "agente/i IA. *2026 = to 15 Dec.", top=0.84)
    save(fig, "S3_atlantic_crossing", pd.DataFrame(rows))


def meaning():
    """What 'agentic' means in each field: cue words in the same sentence, AI sense vs psychology sense (dumbbell)."""
    c = pd.read_csv(C / "why_agentic_cues.csv")
    p = c.pivot(index="cue", columns="group", values="share") * 100
    ai, psy = "AI sense, 2023–2026", "psychology sense, all years"
    order = ["acts on its own (autonomy, independently, without humans)", "takes actions, uses tools", "goals and plans",
             "decides and chooses", "will, intention, self (psychology core)", "human control (oversight, in the loop)",
             "acts for someone (on behalf of, user's, principal, delegate)"]
    nice = {order[0]: "acts on its own\n(autonomous, without humans)", order[1]: "takes actions, uses tools",
            order[2]: "has goals and plans", order[3]: "decides and chooses", order[4]: "will, intention, the self\n(the psychology core)",
            order[5]: "human oversight, in the loop", order[6]: "acts for someone\n(on behalf of, a user, a principal)"}
    p = p.loc[order]
    n = c.groupby("group").n.first()
    fig, ax = plt.subplots(figsize=(13, 7.4))
    ys = np.arange(len(p))[::-1]
    for y, (cue, row) in zip(ys, p.iterrows()):
        a, h = row[ai], row[psy]
        ax.plot([min(a, h), max(a, h)], [y, y], color="#d0d0d0", lw=6, solid_capstyle="round", zorder=1)
        ax.scatter([h], [y], s=170, color=HUMAN, zorder=3)
        ax.scatter([a], [y], s=170, color=MACHINE, zorder=3)
        lo, hi = (a, h) if a < h else (h, a)
        ax.text(hi + 0.45, y, f"{a:.1f}% vs {h:.1f}%" if a >= h else f"{a:.1f}% vs {h:.1f}%", va="center", fontsize=11, color=TEXT2)
    ax.set_yticks(ys, [nice[k] for k in p.index], fontsize=12)
    ax.set_xlim(0, 18); ax.set_xticks([0, 5, 10, 15], ["0%", "5%", "10%", "15%"])
    ax.grid(axis="y", visible=False)
    ax.scatter([], [], s=120, color=MACHINE, label=f"AI sense, 2023–2026 (n = {n[ai]:,} sentences)")
    ax.scatter([], [], s=120, color=HUMAN, label=f"psychology sense (n = {n[psy]:,})")
    ax.legend(loc="lower right", frameon=False, fontsize=11.5)
    frame(fig, "Computer science took 'agentic' to mean acting on its own; it left out the will behind the act, "
               "and it names almost no one the agent acts for",
          sub="Share of sentences using 'agentic' that also use each cue, English research papers. AI sentences talk about "
              "autonomy 4.5 times as often as psychology sentences; they mention will, intention or the self half as often, "
              "and name someone the agent acts for in about 1%.",
          source="Source: OpenAlex abstracts, sentences containing 'agentic', senses labelled by rules and hand-audited; cue words "
                 "matched by regular expressions (scripts/analysis_why_agentic.py). Psychology sentences span 1990s–2026.", top=0.8)
    fig.subplots_adjust(left=0.27, right=0.95)
    save(fig, "S4_what_agentic_kept", p.reset_index())


def bridge():
    """Where agency meets sovereignty: merged phrases by year (left) and co-mention shares, then vs now (right)."""
    d = pd.read_csv(C / "bridge_counts.csv")
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(15, 7), gridspec_kw=dict(width_ratios=[1, 1.1], wspace=0.62))
    m = d[d.kind == "merged phrase"].pivot_table(index="year", columns="base", values="count").fillna(0).loc[2018:2026]
    cols = [("sovereign agent(s)", "#3d2a7a"), ("sovereign AI agent(s)", "#6a4ce2"), ("agentic sovereignty", "#a594f0"),
            ("agent sovereignty", "#cfc6fa"), ("self-sovereign agent(s)", "#e6e1fd")]
    bottom = np.zeros(len(m))
    for c, col in cols:
        ax.bar(m.index, m[c].values, bottom=bottom, color=col, width=0.72, label=c)
        bottom += m[c].values
    for x, tot in zip(m.index, bottom):
        ax.text(x, tot + 1.5, f"{int(tot)}", ha="center", fontsize=11, color=TEXT2)
    ax.set_xticks(list(m.index[::2]) + ([2026] if 2026 not in m.index[::2] else []), [str(y) if y < 2026 else "2026*" for y in list(m.index[::2]) + ([2026] if 2026 not in m.index[::2] else [])])
    ax.legend(frameon=False, fontsize=10.5, loc="upper left")
    ax.grid(axis="x", visible=False)
    ax.set_ylabel("research papers", fontsize=10.5)
    ax.set_title("The words fuse: 'sovereign agent' and kin", fontsize=14, fontweight="bold", loc="left", color=TEXT)
    ax.text(2018, bottom.max() * 0.55, "2025–26: 60% computer science;\n54 of 102 self-deposited (Zenodo),\n5 with a ™ in the title",
            fontsize=10.5, color=TEXT2, va="top")
    co = d[d.kind == "co-mention"].copy()
    co["per"] = np.where(co.year <= 2021, "then", np.where(co.year >= 2025, "now", "mid"))
    g = co[co.per != "mid"].groupby(["base", "also", "per"])[["count", "base_count"]].sum()
    g = (g["count"] / g["base_count"] * 100).unstack("per")
    rows = [("human agency", "sovereignty (any)", "human agency → sovereignty"),
            ("sovereignty (any)", "human agency", "sovereignty → human agency"),
            ("sovereignty (any)", "AI agents", "sovereignty → AI agents"),
            ("AI agents", "sovereignty (any)", "AI agents → sovereignty"),
            ("digital sovereignty (EN)", "capacity to act (EN)", "EN digital sovereignty → agency, capacity to act"),
            ("digitale Souveränität (DE)", "Handlungsfähigkeit (DE)", "DE digitale Souveränität → Handlungsfähigkeit"),
            ("souveraineté numérique (FR)", "capacité / pouvoir d'agir (FR)", "FR souveraineté numérique → capacité d'agir")]
    ys = np.arange(len(rows))[::-1]
    out = []
    for y, (a, b_, lab) in zip(ys, rows):
        t, n = g.loc[(a, b_), "then"], g.loc[(a, b_), "now"]
        bx.plot([t, n], [y, y], color="#d0d0d0", lw=6, solid_capstyle="round", zorder=1)
        bx.scatter([t], [y], s=150, color="#b9b9b9", zorder=3)
        bx.scatter([n], [y], s=150, color=HUMAN, zorder=3)
        bx.text(max(t, n) + 0.15, y, f"{t:.2f}% → {n:.2f}%", va="center", fontsize=10.5, color=TEXT2)
        out.append(dict(pair=lab, then_2015_21=round(t, 3), now_2025_26=round(n, 3)))
    bx.set_yticks(ys, [r[2] for r in rows], fontsize=11)
    bx.set_xlim(0, 7); bx.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}%"))
    bx.grid(axis="y", visible=False)
    bx.scatter([], [], s=110, color="#b9b9b9", label="2015–21"); bx.scatter([], [], s=110, color=HUMAN, label="2025–26*")
    bx.legend(frameon=False, fontsize=11, loc="lower right")
    bx.set_title("The vocabularies meet, in English", fontsize=14, fontweight="bold", loc="left", color=TEXT)
    frame(fig, "Agency and sovereignty are starting to meet in English, at the self-published edge first; "
               "German and French papers have not followed",
          sub="Left: research papers using a phrase that fuses the two words. Right: A → B is the share of papers using A that also use B, "
              "2015–21 vs 2025–26.",
          source="Source: OpenAlex exact phrases in titles and abstracts (scripts/pull_bridge.py). Sovereignty: sovereignty, "
                 "Souveränität, souveraineté. AI agents: AI / LLM agent(s), agentic AI, KI-Agent(en), agent IA, IA agentique. "
                 "Human agency: human / personal / individual agency, sense of agency. Before 2024, 'sovereign agent' was a political "
                 "theory and humanities phrase. *2026 = to 15 Dec.", top=0.80)
    pa, pb = ax.get_position(), bx.get_position()
    ax.set_position([0.06, pa.y0, 0.29, pa.height]); bx.set_position([0.62, pb.y0, 0.28, pb.height])
    save(fig, "S5_where_the_words_meet", pd.DataFrame(out))


if __name__ == "__main__":
    handover()
    mirror()
    crossing()
    meaning()
    bridge()
