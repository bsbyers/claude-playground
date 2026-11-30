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
