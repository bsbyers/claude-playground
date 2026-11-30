# Belidor guest post research

Stat bank, findings and outline for a LinkedIn guest post on AI-to-AI scope exchange between GCs and subs.

- `stats.csv` holds every figure with data year, publication year, page reference and a strength rating
- `findings.md` has one paragraph per research task with the strongest supporting and refuting evidence
- `outline.md` gives section headings and bullets for drafting
- `charts/` holds two 1200 by 1200 PNG chart candidates
- `analysis/` holds the scripts, each runnable on its own with Python 3, pandas and matplotlib
  - `nist_restatement.py` restates the 2004 NIST figure. Pass `--refresh` to pull fresh FRED data
  - `funding_tally.py` sums AI precon rounds from `data/funding_rounds.csv`
  - `charts.py` renders both charts
