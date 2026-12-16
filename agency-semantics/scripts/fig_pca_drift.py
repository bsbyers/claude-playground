"""PCA drift map: the path each language's 'agentic' (and English 'human agency') takes through meaning space, year by year.

Method (NLP): every sentence using the word is encoded with a multilingual sentence-embedding model
(paraphrase-multilingual-mpnet-base-v2, 768 dimensions, same space for EN/DE/FR/IT); a 2-D PCA is fitted on all sentences;
each dot is the mean position of one year's sentences (≥12 sentences). Two reference clouds: psychology-sense 'agentic'
(2010–19) and research-paper sentences about AI agents.
Inputs: data/clean/drift_sentences.csv.gz and the embedding cache from analysis_drift.py (re-encodes if missing).
"""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Ellipse
from analysis_drift import embed
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
COL = {"en": "#257de0", "de": "#f47230", "fr": "#00b894", "it": "#6a4ce2"}
INK = {"en": "#1b64be", "de": "#a84a14", "fr": "#007a63", "it": "#6a3fb0"}
NAME = {"en": "agentic (EN)", "de": "agentisch (DE)", "fr": "agentique (FR)", "it": "agentico (IT)"}
MIN_N = 12


def main():
    d = pd.read_csv(C / "drift_sentences.csv.gz", dtype={"period": str})
    d = d[d.kind.isin(["adj_y", "adj_qy", "noun_y"])].reset_index(drop=True)
    E = embed(d.sentence)
    ag = pd.read_csv(C / "usage_sentences.csv")
    ag = ag[(ag.family == "agent") & (ag.source == "papers")].reset_index(drop=True)
    EA = embed(ag.sentence)
    allE = np.vstack([E, EA])
    mu = allE.mean(0)
    U, S, Vt = np.linalg.svd(allE - mu, full_matrices=False)
    P = Vt[:2].T
    var = (S[:2] ** 2) / (S ** 2).sum()
    xy = (E - mu) @ P
    xa = (EA - mu) @ P
    # orient so that x grows from the psychology cloud to the AI-agent cloud
    psy = xy[(d.kind == "adj_y").values & (d.year <= 2019).values & (d.sense == "psychology / social science").values]
    if xa[:, 0].mean() < psy[:, 0].mean():
        xy[:, 0] *= -1; xa[:, 0] *= -1
    if xa[:, 1].mean() < psy[:, 1].mean():
        xy[:, 1] *= -1; xa[:, 1] *= -1
    psy = xy[(d.kind == "adj_y").values & (d.year <= 2019).values & (d.sense == "psychology / social science").values]
    fig, ax = plt.subplots(figsize=(13, 10))
    for cloud, lab, col in ((psy, "psychology-sense 'agentic'\n(papers, 2010–19)", "#9d8af0"), (xa, "how papers write about\nAI agents (2018–26)", "#ec4647")):
        m, sd = cloud.mean(0), cloud.std(0)
        ax.add_patch(Ellipse(m, 2 * sd[0], 2 * sd[1], fc=col, alpha=0.10, ec=col, lw=1.2, ls="--", zorder=0))
        ax.text(m[0], m[1] + sd[1] * 1.02, lab, ha="center", va="bottom", fontsize=11, color=col, fontweight="bold")
    rows = []
    d["x"], d["y"] = xy[:, 0], xy[:, 1]
    d["yr"] = d.period.str[:4].astype(int)
    for kind, langs, ls in ((("adj_y", "adj_qy"), ["en", "fr", "de", "it"], "-"),):
        for lang in langs:
            g = d[d.kind.isin(kind) & (d.lang == lang) & (d.yr >= 2016)]
            c = g.groupby("yr").agg(x=("x", "mean"), y=("y", "mean"), n=("x", "size")).reset_index()
            c = c[c.n >= MIN_N]
            if c.empty:
                continue
            col = COL[lang]
            ax.plot(c.x, c.y, ls, color=col, lw=2.2 if ls == "-" else 1.8, alpha=0.9, zorder=2)
            if len(c) > 1:
                ax.annotate("", xy=(c.x.iloc[-1], c.y.iloc[-1]), xytext=(c.x.iloc[-2], c.y.iloc[-2]),
                            arrowprops=dict(arrowstyle="-|>", color=col, lw=2, shrinkA=0, shrinkB=7), zorder=3)
            ax.scatter(c.x, c.y, s=25 + np.sqrt(c.n) * 5, color=col, edgecolor="white", lw=1.2, zorder=4)
            noun = kind == ("noun_y",)
            show = {2016, 2026} if noun else ({2016, 2024, 2025, 2026} if lang == "en" else set(c.yr))
            for _, r in c.iterrows():
                if r.yr in show:
                    dy = -14 if noun else (12 if lang in ("fr",) else -12)
                    ax.annotate(str(int(r.yr)), (r.x, r.y), xytext=(6, dy), textcoords="offset points", fontsize=9.5, color=INK[lang] if noun else TEXT2)
            name = NAME[lang] if not noun else "human agency (EN), 2016 → 2026"
            last = c.iloc[-1]
            off = {"en": (16, -24), "fr": (-16, -16), "de": (14, 12), "it": (-16, 14)}[lang] if not noun else (0, -34)
            ax.annotate(name, (last.x, last.y), xytext=off, textcoords="offset points", fontsize=12, fontweight="bold", color=INK[lang],
                        ha="right" if off[0] < 0 else ("center" if off[0] == 0 else "left"))
            for _, r in c.iterrows():
                rows.append(dict(series=name, year=int(r.yr), pc1=r.x, pc2=r.y, n=int(r.n)))
    ax.set_xlabel(f"PC1 ({var[0]*100:.0f}% of variance): from the psychology sense toward the AI-agent sense →", fontsize=11, color=TEXT)
    ax.set_ylabel(f"PC2 ({var[1]*100:.0f}% of variance)", fontsize=11, color=TEXT)
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    frame(fig, "English walked from the psychology sense to the AI-agent sense over three years; German, French and Italian "
               "arrived at the end of the path",
          sub="Each dot is one year of research-paper sentences using the word, placed by a multilingual sentence-embedding "
              "model and projected to two dimensions (PCA). Arrows run from the earliest to the latest year. "
              "Shaded clouds: the two reference senses (±1 standard deviation).",
          source="Sources: OpenAlex abstracts (up to 200 papers a year, 60 a quarter from 2022); "
                 "model paraphrase-multilingual-mpnet-base-v2. Years with fewer than 12 sentences are not drawn; German, French "
                 "and Italian have almost no papers before 2025.", top=0.86)
    save(fig, "F18_pca_drift", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
