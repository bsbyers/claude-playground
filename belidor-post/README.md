# Belidor guest post research

Stat bank, findings and outline for a LinkedIn guest post on AI-to-AI scope exchange between GCs and subs.

- `stats.csv` holds every figure with data year, publication year, page reference and a strength rating
- `findings.md` has one paragraph per research task with the strongest supporting and refuting evidence
- `outline.md` gives a PEEL outline per paragraph, centered on the workflow change
- `charts/` holds four 1080 by 1350 figures exported at 2x, with HTML sources in `charts/src`
- `analysis/` holds the scripts, each runnable on its own with Python 3, pandas and matplotlib
  - `nist_restatement.py` restates the 2004 NIST figure. Pass `--refresh` to pull fresh FRED data
  - `funding_tally.py` sums AI precon rounds from `data/funding_rounds.csv`
  - `figures.py` builds the figures as HTML and renders them with `render.js`, which needs Node, Playwright and Chromium
