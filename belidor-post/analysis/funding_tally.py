"""Tally announced 2024 to 2026 funding rounds for AI preconstruction tools.

Reads data/funding_rounds.csv. Inclusion rule for "core": the company's main product is
AI for estimating, takeoff, scoping, drawing or spec review, or bid management. "Adjacent"
rows are precon-relevant but mainly serve contract review, field documents or procurement.
Acquisitions with undisclosed terms are excluded (Procore and Datagrid, Jan 2026;
Bluebeam and Firmus, Sep 2025; Bluebeam and mbue, Jun 2026). Nomic's Sep 2026 strategic
round is excluded because no amount was disclosed.

The list is not exhaustive. It is a floor built from rounds found in Construction Dive
roundups and press coverage, Nov 2026. Rows marked "secondary search summary" were not
opened at the primary source.

Usage:  python3 funding_tally.py   writes data/funding_tally.md and prints the table
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "data" / "funding_rounds.csv")
df = df.sort_values(["scope", "announced"])
df["year"] = df["announced"].str[:4]

core = df[df.scope == "core"]
adj = df[df.scope == "adjacent"]

by_year = core.groupby("year")["amount_usd_m"].agg(["sum", "count"])
opened = core[core.verification == "opened and read"]["amount_usd_m"].sum()

lines = ["| Company | Announced | Round | $M | Category | Verification |",
         "|---|---|---|---|---|---|"]
for _, r in df.iterrows():
    lines.append(f"| {r.company} | {r.announced} | {r['round']} | {r.amount_usd_m:.1f} "
                 f"| {r.category} ({r.scope}) | {r.verification} |")
lines += ["",
          f"Core total, {len(core)} rounds: ${core.amount_usd_m.sum():.1f}M",
          f"  of which opened at source: ${opened:.1f}M",
          f"Adjacent total, {len(adj)} rounds: ${adj.amount_usd_m.sum():.1f}M",
          f"Core plus adjacent: ${df.amount_usd_m.sum():.1f}M",
          "",
          "Core by year"]
for y, row in by_year.iterrows():
    lines.append(f"  {y}: ${row['sum']:.1f}M across {int(row['count'])} rounds")

text = "\n".join(lines)
(HERE / "data" / "funding_tally.md").write_text(text + "\n")
print(text)
