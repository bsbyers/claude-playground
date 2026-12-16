"""Figures for two hypothesis tests (pull_hypotheses.py, pull_agency_samples.py).
F23 (H2) one-way mirror: human-agency papers that mention AI vs AI-agent papers that mention human agency / oversight / a principal.
F24 (H3) sovereignty vs agent vocabulary by author country, 2022 vs 2026 (all languages; mostly English-language papers).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"


def mirror():
    a = pd.read_csv(C / "agency_counts.csv")
    a = a[(a.family == "human_agency_en") & a.measure.isin(["all", "with_ai"])].pivot_table(index="year", columns="measure", values="count")
    h = pd.read_csv(C / "hypothesis_counts.csv")
    t = h[h.test == "T2"].pivot_table(index="year", columns=["group", "measure"], values="count")
    ag = t[("agent papers", "all")]
    series = [("Human-agency papers that mention AI", a.with_ai / a["all"], "#1757ac", "-"),
              ("AI-agent papers that mention human oversight / 'in the loop'", t[("agent papers", "human oversight / in the loop")] / ag, "#f2a600", "-"),
              ("AI-agent papers that mention sovereignty", t[("agent papers", "sovereignty")] / ag, "#6a4ce2", "--"),
              ("AI-agent papers that name a principal ('on behalf of')", t[("agent papers", "explicit principal")] / ag, "#8a8a8a", "--"),
              ("AI-agent papers that mention human agency", t[("agent papers", "human agency")] / ag, "#ec4647", "-")]
    fig, ax = plt.subplots(figsize=(12.5, 7.2))
    rows = []
    label_y = {0: None, 1: 7.0, 2: 4.8, 3: 2.6, 4: 0.4}
    for k, (name, s, col, ls) in enumerate(series):
        s = s[(s.index >= 2018) & (s.index <= 2026)] * 100
        ax.plot(s.index, s.values, ls, color=col, lw=2.6, marker="o", ms=5, mec="white")
        ly = s.iloc[-1] if label_y[k] is None else label_y[k]
        ax.annotate(f"{name}: {s.iloc[-1]:.1f}%", (s.index[-1], s.iloc[-1]), xytext=(2026.25, ly), textcoords="data",
                    va="center", fontsize=10.5, color=col, arrowprops=dict(arrowstyle="-", color=col, lw=0.6, relpos=(0, 0.5), shrinkA=2) if label_y[k] is not None else None)
        rows += [dict(series=name, year=int(y), share_pct=v) for y, v in s.items()]
    ax.set_xlim(2017.7, 2032.5); ax.set_ylim(-1, 42)
    ax.set_xticks(range(2018, 2027, 2), ["2018", "2020", "2022", "2024", "2026*"])
    ax.set_yticks([0, 10, 20, 30, 40], ["0%", "10%", "20%", "30%", "40%"]); ax.spines["bottom"].set_bounds(2018, 2026)
    frame(fig, "A one-way mirror: human-agency research now writes about AI, but AI-agent research almost never writes about "
               "human agency; the human appears as an overseer",
          sub="Share of research papers mentioning each phrase in title or abstract. Blue: English papers using human-agency "
              "phrases. Others: all papers using AI-agent phrases (AI agent(s), agentic AI, LLM agents, autonomous agents).",
          source="Source: OpenAlex exact-phrase counts by publication year; *2026 = to 15 Dec. 'Loss of agency' and similar "
                 "phrases appear in 0% of AI-agent papers in every year. 38,387 AI-agent papers in 2026.", top=0.84)
    save(fig, "F23_one_way_mirror", pd.DataFrame(rows))


def countries():
    h = pd.read_csv(C / "hypothesis_counts.csv")
    t = h[h.test == "T3"].pivot_table(index=["group", "year"], columns="measure", values="count").reset_index()
    t["ratio"] = t["sovereign-tech"] / t["agent"]
    name = {"DE": "Germany", "FR": "France", "IT": "Italy", "NL": "Netherlands", "CH": "Switzerland", "GB": "United Kingdom",
            "US": "United States", "CN": "China"}
    eu = {"DE", "FR", "IT", "NL"}
    p = t[t.year.isin([2022, 2026])].pivot_table(index="group", columns="year", values="ratio")
    p = p.sort_values(2022)
    fig, ax = plt.subplots(figsize=(12, 6.8))
    for i, (cc, r) in enumerate(p.iterrows()):
        col = "#6a4ce2" if cc in eu else ("#00b894" if cc in ("CH", "GB") else "#ec4647")
        ax.plot([r[2026], r[2022]], [i, i], color=col, lw=2, alpha=0.5)
        ax.scatter(r[2022], i, s=120, facecolor="white", edgecolor=col, lw=2, zorder=3)
        ax.scatter(r[2026], i, s=120, color=col, edgecolor="white", lw=1.5, zorder=3)
        ax.text(0.035, i, name[cc], ha="right", va="center", fontsize=12, color=TEXT)
        ax.text(r[2022] * 1.12, i, f"{r[2022]:.2f}", va="center", fontsize=10, color=TEXT2)
    ax.set_xscale("log"); ax.set_xlim(0.04, 2.2)
    ax.set_xticks([0.05, 0.1, 0.25, 0.5, 1, 2], ["0.05", "0.1", "0.25", "0.5", "1", "2"])
    ax.set_yticks([]); ax.grid(axis="y", visible=False); ax.spines["left"].set_visible(False)
    ax.set_xlabel("Sovereignty vocabulary per agent vocabulary in papers by authors in each country (log scale) →", fontsize=11, color=TEXT)
    ax.scatter([], [], s=90, facecolor="white", edgecolor="#555", lw=2, label="2022")
    ax.scatter([], [], s=90, color="#555", label="2026*")
    ax.legend(loc="lower right", fontsize=10.5)
    frame(fig, "Authors in Europe weigh sovereignty against agents 1.7 to 6 times more than US authors, whatever language "
               "they write in; the agent wave lowered every ratio but kept Europe above the US and China",
          sub="Papers using tech-sovereignty phrases divided by papers using AI-agent phrases, by country of the authors' "
              "institutions. Purple: EU countries; green: Switzerland and the UK; red: United States and China.",
          source="Source: OpenAlex exact phrases (digital / data / technological sovereignty, sovereign AI, AI sovereignty, sovereign "
                 "cloud; AI agent(s), agentic AI, LLM agents, autonomous agents), all languages. *2026 = to 15 Dec.", top=0.84)
    fig.subplots_adjust(left=0.16)
    save(fig, "F24_sovereignty_by_country", t)


if __name__ == "__main__":
    mirror()
    countries()
