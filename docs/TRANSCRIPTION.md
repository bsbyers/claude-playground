# Transcription protocol, DoD 100 Companies reports

Applies to every hand transcription in `data/manual/dtic100/`.

## Why hand transcription

The reports are scans. IA's ABBYY text layer and a local Tesseract run both garble the 1950s to 1970s pages, dropping digits and decimal points, so neither can serve as a transcription pass. They are kept only as tie-breakers.

## Double keying

- Pass A and pass B are made by two separate agents with fresh contexts, on different models, from the same page images. Neither sees the other's output.
- `src/dtic100_diff.py` compares the passes cell by cell and runs the arithmetic checks below.
- Every mismatch, and every check failure, is resolved by a third look at a 300 dpi crop of the page, logged in `data/manual/dtic100/resolutions.csv` with the reason.
- Illegible cells stay missing as `?`. Never impute.

## What each pass records

### `firms_<key>.csv`, one row per printed line of the ranked table

| column | meaning |
|---|---|
| fiscal_year | the year in the page header. A file can hold two years |
| pdf_page | 1-based page index in the PDF |
| rank | the parent's rank, repeated on its component rows |
| row_type | `total` for the one row per ranked company that carries its total, percent and cumulative percent. `component` for the parent's own line and each subsidiary line |
| name | as printed, keeping spelling and case |
| dollars | digits as printed, commas and $ removed, decimal kept |
| pct | percent of total as printed |
| cum_pct | cumulative percent as printed, `total` rows only |
| note | footnote markers, illegible marks, anything odd |

- Single-line companies get one `total` row.
- Multi-line companies get one `component` row per printed line, then one `total` row with the parent name.
- A footnote marker in a value cell, such as `c/`, is written as the marker.

### `header_<key>.csv`, one row per field per fiscal year

Fields: `period_label`, `dollar_unit`, `grand_total_label`, `grand_total_dollars`, `grand_total_pct`, `top100_dollars`, `top100_pct`, `footnote_total_definition`, `footnote_other`, `coverage_threshold`.

Footnotes and coverage text are copied verbatim.

## Checks run by code

1. Cumulative percent rises with rank, and its step equals the row percent within 0.11 points, which allows two rounded values.
2. Dollars over grand total equal the printed percent within rounding.
3. Components sum to the company total within one unit of the last printed digit times the number of components.
4. The sum of the 100 totals equals the printed top-100 total within rounding.
5. Exactly 100 ranks, unless the page shows ties.

## Amendment 1, 2026-11-30

Reason. The first launch ran 20 agents at once and all stopped on a usage limit after about ten minutes. One agent also stopped on the FY1974 dot-matrix print, where 0 and 8 look alike even at 300 dpi.

Changes.

- Pass B is the full transcription, every line, as above.
- Pass A keys only the 100 company `total` rows and the header lines. Component lines are single-keyed and verified by check 3, components summing to the company total, instead of a second keying. The analysis uses company totals; components are used only to split lineage.
- Ambiguous glyphs. If a digit could be one of two characters, write `?` for that digit and put every candidate reading in `note` as `cands=1846288|1846208`. The checks pick the candidate that satisfies the cumulative, percent and sum constraints. Each such pick is logged in `resolutions.csv` with method `arithmetic_candidate`. A pick is made only between readings the transcriber saw on the page, never by solving for a free value.
- Both passes now run on the same model family, so pass independence rests on separate contexts and the arithmetic checks.
- Agents run in waves of about eight, two report years per full-pass agent.

Kept from before. Pass B outputs for files 1958, 1959, 1960 and 1966 finished before the limit and are kept. Partial outputs were deleted.
