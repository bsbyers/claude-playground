"""Usage figures (beyond frequency):
U1 whose sovereignty (holder, counterpart, goal vs product) · U2 how the agent is framed · U3 who acts (grammatical roles)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
ROWS = [("ch_parl", "de", "Swiss parliament · German"), ("ch_parl", "fr", "Swiss parliament · French"), ("papers", "de", "Papers · German"),
        ("papers", "fr", "Papers · French"), ("papers", "en", "Papers · English"), ("online", "en", "Hacker News · English"), ("us_fed", "en", "US Federal Register")]
HOLD = [("state / nation", "#6a4ce2", "white"), ("Europe / EU", "#f2a600", TEXT), ("organisation / customer", "#257de0", "white"),
        ("individual / citizen", "#00b894", TEXT), ("community / Indigenous", "#ec4647", "white"), ("unspecified", "#e4e4e4", TEXT2)]


def u1():
    d = pd.read_csv(C / "usage_coded.csv")
    s = d[d.family == "sov"]
    fig = plt.figure(figsize=(15, 7.2))
    gs = fig.add_gridspec(1, 4, width_ratios=[3.2, 0.8, 0.8, 0.8], wspace=0.12)
    ax = fig.add_subplot(gs[0])
    out = []
    for i, (src, lang, lab) in enumerate(ROWS):
        x = s[(s.source == src) & (s.lang == lang)]
        left = 0
        for h, col, tc in HOLD:
            v = (x.holder == h).mean() * 100
            ax.barh(i, v, left=left, color=col, height=0.7, edgecolor="white", linewidth=1.5)
            if v >= 9:
                ax.text(left + v / 2, i, f"{v:.0f}%", ha="center", va="center", fontsize=11, color=tc, fontweight="bold")
            out.append(dict(row=lab, dim="holder", code=h, share=round(v, 1), n=len(x)))
            left += v
        ax.text(-1.5, i, lab, ha="right", va="center", fontsize=12, color=TEXT)
        ax.text(-1.5, i + 0.33, f"n = {len(x)} sentences", ha="right", va="center", fontsize=9, color=TEXT2)
    ax.set_xlim(0, 100); ax.set_ylim(len(ROWS) - 0.5, -0.6); ax.set_yticks([]); ax.grid(False)
    ax.spines["left"].set_visible(False); ax.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    ax.set_title("Whose sovereignty is it? (holder named in the sentence)", fontsize=13)
    from matplotlib.patches import Patch
    ax.legend([Patch(color=c) for _, c, _ in HOLD], [h for h, _, _ in HOLD], loc="upper left", bbox_to_anchor=(-0.01, -0.07), ncol=6, frameon=False,
              fontsize=10.5, handlelength=1.1, columnspacing=1.3, handletextpad=0.5)
    for j, (dim, code, title) in enumerate([("counterpart", "US / Big Tech", "…against US /\nBig Tech"), ("mode", "goal / aspiration", "…framed as\na goal"),
                                            ("mode", "product / offer", "…framed as\na product")]):
        a = fig.add_subplot(gs[j + 1])
        for i, (src, lang, lab) in enumerate(ROWS):
            x = s[(s.source == src) & (s.lang == lang)]
            v = x[dim].str.split("|").apply(lambda z: code in z).mean() * 100
            a.barh(i, v, color="#3d3d3d", height=0.45)
            a.text(v + 2, i, f"{v:.0f}%", va="center", fontsize=11, color=TEXT)
            out.append(dict(row=lab, dim=dim, code=code, share=round(v, 1), n=len(x)))
        a.set_xlim(0, 75); a.set_ylim(len(ROWS) - 0.5, -0.6); a.set_yticks([]); a.set_xticks([]); a.grid(False)
        a.spines["left"].set_visible(False); a.spines["bottom"].set_visible(False)
        a.set_title(title, fontsize=12)
    frame(fig, "Whose sovereignty? In Swiss parliament it belongs to the state; in US federal text, to Indigenous nations;\n"
               "on Hacker News it is Europe's or the customer's, and often aimed at US Big Tech",
          "Every sentence mentioning digital / data / tech sovereignty, sovereign AI or cloud (and DE / FR equivalents), coded for who holds the sovereignty, "
          "whom it is defined against, and whether it is framed as a policy goal or as something sold. Holder = explicit possessive form, else the nearest "
          "holder word (hand-audited: 77% before fixes). Papers mostly leave the holder unstated.",
          "Sources: OpenAlex abstracts (sampled 2018–26), Hacker News comments, Swiss Parliament speeches and business items, US Federal Register "
          "(full text via GovInfo). Code: scripts/analysis_usage.py.", extra_bottom_pt=30)
    fig.subplots_adjust(left=0.17, right=0.985)
    save(fig, "U1_whose_sovereignty", pd.DataFrame(out))


FRAMES = ["delegation (acts for someone)", "autonomy", "assistance / collaboration", "oversight / control", "replacement (instead of people)", "risk / security",
          "technical / descriptive only"]
FRAME_LAB = ["acts on\nsomeone's\nbehalf", "acts\nautonomously", "assists /\ncollaborates", "is overseen /\ncontrolled", "replaces\npeople", "is a risk /\nsecurity issue",
             "no framing:\ntechnical\nonly"]


def u2():
    s = pd.read_csv(C / "usage_summary_agent.csv")
    s = s[s.dim == "framing"]
    rows = [r for r in ROWS if r[0] != "ch_parl"]
    M = np.array([[s[(s.source == a) & (s.lang == b) & (s.code == f)].share.iloc[0] * 100 for f in FRAMES] for a, b, _ in rows])
    N = [int(s[(s.source == a) & (s.lang == b)].n.iloc[0]) for a, b, _ in rows]
    fig, ax = plt.subplots(figsize=(14, 7))
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("b", ["#f4f8fd", "#84b9f3", "#2370cd", "#0e3d7e"])
    ax.imshow(np.sqrt(M / 100), cmap=cmap, vmin=0, vmax=1, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            ax.text(j, i, f"{v:.0f}%", ha="center", va="center", fontsize=13, color="white" if v >= 30 else TEXT, fontweight="bold" if j == 0 or v >= 30 else "normal")
    ax.set_xticks(range(len(FRAMES)), FRAME_LAB, fontsize=11)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(rows)), [f"{lab}\n(n = {n})" for (_, _, lab), n in zip(rows, N)], fontsize=11.5)
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.add_patch(plt.Rectangle((-0.5, -0.5), 1, len(rows), fill=False, ec="#ec4647", lw=2.5))
    ax.axvline(len(FRAMES) - 1.5, color="white", lw=6)
    frame(fig, "The 'agent' almost never acts for anyone: acting on someone's behalf appears in at most 4% of sentences.\n"
               "Papers talk oversight, US regulators talk risk, and most mentions carry no framing at all",
          "Share of AI-agent sentences (agentic, AI agent, KI-Agent, agent IA…; psychology senses removed) that frame the agent each way; a sentence can carry "
          "several framings. Framing labels hand-audited at ~85% label precision. Swiss parliament omitted: only 6 agent sentences in total.",
          "Sources: OpenAlex abstracts, Hacker News comments, US Federal Register (via GovInfo), 2018–2026. Code: scripts/analysis_usage.py.",
          top=0.7, extra_bottom_pt=0)
    fig.subplots_adjust(left=0.2, right=0.98)
    save(fig, "U2_agent_framing", pd.DataFrame(M, columns=FRAMES, index=[r[2] for r in rows]).reset_index().rename(columns={"index": "row"}))


ROLES = [("actor", "#ec4647", "white", "AI acts"), ("described", "#f2a600", TEXT, "described ('agents are…')"),
         ("acted on / used", "#257de0", "white", "AI is used / acted on"), ("named only", "#e4e4e4", TEXT2, "named only (title, list)")]


def u3():
    r = pd.read_csv(C / "usage_actor.csv")
    rows = [x for x in ROWS if x[0] != "ch_parl"]
    fig = plt.figure(figsize=(15, 6.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[3.2, 1.1], wspace=0.1)
    ax = fig.add_subplot(gs[0])
    out = []
    for i, (src, lang, lab) in enumerate(rows):
        x = r[(r.source == src) & (r.lang == lang)]
        clause = x[x.agent_role != "named only"]
        left = 0
        for rl, col, tc, _ in ROLES:
            v = (x.agent_role == rl).mean() * 100
            ax.barh(i, v, left=left, color=col, height=0.66, edgecolor="white", linewidth=1.5)
            if v >= 7:
                ax.text(left + v / 2, i, f"{v:.0f}%", ha="center", va="center", fontsize=11, color=tc, fontweight="bold")
            out.append(dict(row=lab, role=rl, share=round(v, 1), n=len(x)))
            left += v
        act = (clause.agent_role == "actor").mean() * 100
        ax.text(-1.5, i, lab, ha="right", va="center", fontsize=12, color=TEXT)
        ax.text(-1.5, i + 0.32, f"n = {len(x)} · actor in {act:.0f}% of clauses", ha="right", va="center", fontsize=9, color=TEXT2)
    ax.set_xlim(0, 100); ax.set_ylim(len(rows) - 0.5, -0.6); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    ax.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    ax.set_title("Grammatical role of the AI agent in its sentence", fontsize=13)
    from matplotlib.patches import Patch
    ax.legend([Patch(color=c) for _, c, _, _ in ROLES], [n for _, _, _, n in ROLES], loc="upper left", bbox_to_anchor=(-0.01, -0.07), ncol=4, frameon=False,
              fontsize=10.5, handlelength=1.1, columnspacing=1.5, handletextpad=0.5)
    a = fig.add_subplot(gs[1])
    for i, (src, lang, lab) in enumerate(rows):
        x = r[(r.source == src) & (r.lang == lang)]
        v = x.human_present.mean() * 100
        a.barh(i, v, color="#3d3d3d", height=0.45)
        a.text(v + 1.5, i, f"{v:.0f}%", va="center", fontsize=11, color=TEXT)
        out.append(dict(row=lab, role="human mentioned", share=round(v, 1), n=len(x)))
    a.set_xlim(0, 40); a.set_ylim(len(rows) - 0.5, -0.6); a.set_yticks([]); a.set_xticks([]); a.grid(False)
    a.spines["left"].set_visible(False); a.spines["bottom"].set_visible(False)
    a.set_title("…and a human\nappears at all", fontsize=12)
    frame(fig, "Who acts? In German and French papers the AI agent is the actor in half its clauses; US regulators make it\n"
               "the object of security rules; and a human appears in only 6–21% of sentences about agents",
          "Dependency parse (spaCy, EN / DE / FR) of each AI-agent sentence: is the agent the subject of an action verb, described, or the thing being "
          "used or secured? Hand-audited: 87% agreement on agent-sense sentences after fixes. Most paper mentions name the agent only in a title or a list.",
          "Sources: OpenAlex abstracts, Hacker News comments, US Federal Register (via GovInfo), 2018–2026; psychology senses of 'agentic' removed. "
          "Code: scripts/analysis_actor.py.", extra_bottom_pt=30)
    fig.subplots_adjust(left=0.2, right=0.985)
    save(fig, "U3_who_acts", pd.DataFrame(out))


if __name__ == "__main__":
    u1()
    u2()
    u3()
