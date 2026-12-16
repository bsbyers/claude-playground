"""Where agency and sovereignty meet in research papers (OpenAlex, exact phrases in titles and abstracts, yearly 2015-2026).
1. Digital-sovereignty papers that also use capacity-to-act words (EN 'agency' / 'capacity to act' / 'ability to act';
   DE 'Handlungsfähigkeit'; FR 'capacité d'agir' / 'capacité d'action' / 'pouvoir d'agir').
2. Sovereignty papers (any) that also use agent vocabulary, and agent papers that also use sovereignty.
3. Merged phrases: 'sovereign agent(s)', 'agentic sovereignty', 'sovereign AI agent(s)', 'self-sovereign agent(s)'.
Output: data/clean/bridge_counts.csv"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pandas as pd
from common import MAILTO, get, write_tidy

BASE = "https://api.openalex.org/works"
F = {
    "digital sovereignty (EN)": '"digital sovereignty"|"data sovereignty"',
    "digitale Souveränität (DE)": '"digitale Souveränität"|"Datensouveränität"',
    "souveraineté numérique (FR)": '"souveraineté numérique"|"souveraineté des données"',
    "sovereignty (any)": '"sovereignty"|"Souveränität"|"souveraineté"',
    "AI agents": '"AI agent"|"AI agents"|"agentic AI"|"LLM agent"|"LLM agents"|"KI-Agent"|"KI-Agenten"|"agent IA"|"IA agentique"',
    "human agency": '"human agency"|"sense of agency"|"personal agency"|"individual agency"',
}
ACT = {"EN": '"agency"|"capacity to act"|"ability to act"', "DE": '"Handlungsfähigkeit"|"handlungsfähig"',
       "FR": '"capacité d\'agir"|"capacité d\'action"|"pouvoir d\'agir"'}
PAIRS = [
    ("digital sovereignty (EN)", "capacity to act (EN)", ACT["EN"]),
    ("digitale Souveränität (DE)", "Handlungsfähigkeit (DE)", ACT["DE"]),
    ("souveraineté numérique (FR)", "capacité / pouvoir d'agir (FR)", ACT["FR"]),
    ("sovereignty (any)", "AI agents", F["AI agents"]),
    ("sovereignty (any)", "human agency", F["human agency"]),
    ("AI agents", "sovereignty (any)", F["sovereignty (any)"]),
    ("human agency", "sovereignty (any)", F["sovereignty (any)"]),
]
MERGED = {"sovereign agent(s)": '"sovereign agent"|"sovereign agents"', "sovereign AI agent(s)": '"sovereign AI agent"|"sovereign AI agents"',
          "agentic sovereignty": '"agentic sovereignty"', "self-sovereign agent(s)": '"self-sovereign agent"|"self-sovereign agents"',
          "agent sovereignty": '"agent sovereignty"'}


def grouped(filt):
    d = get("openalex", BASE, {"filter": filt + ",publication_year:2015-2026", "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
    return {int(x["key"]): x["count"] for x in d["group_by"] if str(x["key"]).isdigit()}


def main():
    rows = []
    base = {k: grouped(f"title_and_abstract.search.exact:{v}") for k, v in F.items()}
    for a, blab, bq in PAIRS:
        both = grouped(f"title_and_abstract.search.exact:{F[a]},title_and_abstract.search.exact:{bq}")
        for y in range(2015, 2027):
            rows.append(dict(kind="co-mention", base=a, also=blab, year=y, count=both.get(y, 0), base_count=base[a].get(y, 0)))
    for k, v in MERGED.items():
        c = grouped(f"title_and_abstract.search.exact:{v}")
        for y in range(2015, 2027):
            rows.append(dict(kind="merged phrase", base=k, also="", year=y, count=c.get(y, 0), base_count=None))
    df = pd.DataFrame(rows)
    df["share"] = df["count"] / df["base_count"]
    write_tidy(df, "bridge_counts.csv")
    co = df[df.kind == "co-mention"].copy()
    co["per"] = co.year.map(lambda y: "2015-21" if y <= 2021 else "2022-24" if y <= 2024 else "2025-26")
    g = co.groupby(["base", "also", "per"])[["count", "base_count"]].sum()
    g["share%"] = (g["count"] / g.base_count * 100).round(2)
    print(g.to_string())
    print(df[df.kind == "merged phrase"].pivot_table(index="year", columns="base", values="count").loc[2020:].to_string())


if __name__ == "__main__":
    main()
