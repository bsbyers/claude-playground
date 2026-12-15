"""F4 — Is the drift from agentic to sovereign real, in each language? Grid: rows = language, columns = source.
Each cell: agent family vs sovereign-tech family (same units within a cell, log scale)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
AG, SOV = "#ec4647", "#6a4ce2"
FAM = {"en": {"agent": ["agentic", "AI agent(s)"], "sov": ["sovereign AI", "sovereign cloud", "sovereign compute", "digital sovereignty", "tech sovereignty", "data sovereignty"]},
       "de": {"agent": ["agentisch", "KI-Agent(en)", "agentic (loan)", "AI agent (loan)"], "sov": ["souveräne KI", "souveräne Cloud", "digitale Souveränität", "technologische Souveränität", "Datensouveränität", "sovereign AI (loan)"]},
       "fr": {"agent": ["agentique", "agent(s) IA", "agentic (loan)", "AI agent (loan)"], "sov": ["IA souveraine", "cloud souverain", "souveraineté numérique", "souveraineté technologique", "souveraineté des données", "sovereign AI (loan)"]}}
WIKI = {"en": {"agent": ["Intelligent agent", "AI agent", "Agentic AI", "Agentic artificial intelligence"], "sov": ["Digital sovereignty", "Data sovereignty", "Sovereign AI"]},
        "de": {"agent": ["KI-Agent", "Intelligenter Agent", "Agentische künstliche Intelligenz"], "sov": ["Digitale Souveränität", "Datenhoheit", "Datensouveränität"]},
        "fr": {"agent": ["Agent intelligent", "IA agentique", "Agent conversationnel autonome"], "sov": ["Souveraineté numérique"]}}


def openalex():
    d = pd.read_csv(C / "openalex_terms.csv")
    d = d[d.scope != "any"]
    tot = pd.read_csv(C / "openalex_totals.csv").set_index(["lang", "period"]).total
    out = {}
    for l, f in FAM.items():
        for k, ts in f.items():
            c = d[(d.lang == l) & d.term.isin(ts)].groupby("period")["count"].sum().reindex(range(2016, 2027), fill_value=0)
            out[(l, k)] = c / [tot[(l, y)] for y in c.index] * 1e4
    return out


def hn():
    d = pd.read_csv(C / "hn_terms.csv")
    d = d[d.source == "hn_comment"]
    d["year"] = d.period.str[:4].astype(int)
    out = {}
    for k, ts in FAM["en"].items():
        x = d[d.term.isin(ts)].groupby("year")["count"].sum()
        tot = d[d.term == ts[0]].groupby("year").total.sum()
        out[("en", k)] = (x / tot * 1e5).loc[2016:2026]
    return out


def wiki():
    p = C / "wiki_pageviews.csv"
    if not p.exists():
        return None
    d = pd.read_csv(p)
    d["year"] = d.period.astype(str).str[:4].astype(int)
    out = {}
    for l, f in WIKI.items():
        for k, ts in f.items():
            x = d[(d.lang == l) & d.term.isin(ts)].groupby("year")["count"].sum()
            days = d[(d.lang == l)].groupby("year").period.nunique()
            out[(l, k)] = (x / days).reindex(range(2016, 2027)) if len(x) else None
    return out


def gdelt():
    p = C / "gdelt_terms.csv"
    if not p.exists():
        return {}
    d = pd.read_csv(p)
    d = d[(d.kind == "family") & d.slice.isin(["EN", "DE", "FR"])]
    d["year"] = d.period.str[:4].astype(int)
    out = {}
    for (sl, term), g in d.groupby(["slice", "term"]):
        if term not in ("agent", "sovereign_tech"):
            continue
        a = g.groupby("year").agg(c=("count", "sum"), t=("total", "sum"))
        out[(sl.lower(), "agent" if term == "agent" else "sov")] = (a.c / a.t * 1e6).loc[2017:2026]
    return out


def swiss():
    d = pd.read_csv(C / "swiss_business_terms.csv")
    out = {}
    for l, (ag, sv) in {"de": (["künstliche Intelligenz"], ["digitale Souveränität"]), "fr": (["intelligence artificielle"], ["souveraineté numérique"])}.items():
        for k, ts in (("ai", ag), ("sov", sv)):
            x = d[(d.lang == l) & d.term.isin(ts)].set_index("period")
            out[(l, k)] = x["rate"].loc[2016:2026]
    return out


def main():
    cols = [("Papers (OpenAlex), per 10k", openalex())]
    w = wiki()
    cols.append(("Online: HN comments (EN, per 100k) ·\nWikipedia daily views (DE, FR)", {**({k: v for k, v in w.items() if k[0] != "en"} if w else {}), **hn()}))
    cols.append(("News (GDELT), per million articles\n(DE/FR slices rate-limited)", gdelt()))
    cols.append(("Swiss parliament items, per 1,000\n(AI vs digital sovereignty)", swiss()))
    fig, axes = plt.subplots(3, 4, figsize=(16.5, 9.6), sharex=True)
    rows = []
    for j, (title, data) in enumerate(cols):
        for i, l in enumerate(["en", "de", "fr"]):
            ax = axes[i, j]
            keys = [(l, "agent"), (l, "sov")] if j < 3 else [(l, "ai"), (l, "sov")]
            drawn = False
            labs = []
            for key, col, lab in zip(keys, (AG, SOV), ("agent" if j < 3 else "'AI'", "sovereign-tech" if j < 3 else "digital sov.")):
                s = data.get(key) if data else None
                if s is None or s.dropna().empty:
                    continue
                s = s.where(s > 0).dropna()
                ax.plot(s.index, s.values, color=col, marker="o", ms=3)
                labs.append((s.iloc[-1], lab))
                rows += [dict(column=title.replace("\n", " "), lang=l, series=lab, year=int(k), value=v) for k, v in s.items()]
                drawn = True
            if drawn:
                ax.set_yscale("log")
                import numpy as np
                if len(labs) == 2:
                    lo, hi = sorted(labs)
                    gap = np.log10(hi[0]) - np.log10(lo[0])
                    if gap < 0.25:
                        hi = (lo[0] * 10 ** 0.25, hi[1])
                    labs = [lo, hi]
                for v, lab in labs:
                    ax.text(2026.3, v, lab, fontsize=9.5, color=TEXT, va="center")
            else:
                ax.text(0.5, 0.5, {0: "", 1: "(pending)", 2: "rate-limited\n(HTTP 429)", 3: "no English-language\nparliament series"}[j], transform=ax.transAxes, ha="center", va="center",
                        fontsize=10, color=TEXT2)
                ax.set_yticks([])
            ax.set_xlim(2016, 2026)
            ax.axvline(2024.1, color="#cccccc", lw=0.6)
            if i == 0:
                ax.set_title(title, fontsize=10.5)
            if j == 0:
                ax.set_ylabel({"en": "ENGLISH", "de": "GERMAN", "fr": "FRENCH"}[l], fontsize=11, color=TEXT, fontweight="bold")
    fig.subplots_adjust(wspace=0.55, hspace=0.3, left=0.06, right=0.95)
    frame(fig, "No drift from 'agentic' to 'sovereign': the order was the reverse. 'Sovereign' led in German and French papers to 2024\n"
               "and even in English news to 2023; the agent wave overtook it everywhere in 2024–26. Swiss parliament talks sovereignty, not agents",
          "Red = agent family (agentic, AI agent, KI-Agent, agentique…); violet = tech-sovereignty family (sovereign AI/cloud, digital/data sovereignty, "
          "digitale Souveränität, souveraineté numérique…). Swiss parliament has almost no agent vocabulary (≤7 items ever), so 'artificial intelligence' "
          "stands in. Grey rule = Feb 2024 (Huang's 'sovereign AI'). Log scales; compare shapes within a cell, not levels across cells.",
          "Sources: OpenAlex exact phrase, language-filtered; Hacker News (Algolia); Wikipedia pageviews (user agents); GDELT DOC 2.0 (English-language "
          "sources; German/French slices refused with HTTP 429 from this environment); Swiss Parliament business items (DE / FR versions). 2026 = year to date.")
    save(fig, "F4_agentic_vs_sovereign_grid", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
