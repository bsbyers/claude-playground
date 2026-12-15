# Scripts: run order and reproduction

**One command, from cached raw data (no network, ~2 min):**

```bash
OFFLINE=1 make -C agency-semantics/scripts all
```

This re-derives every table in `data/clean/` and every figure in `figures/` (SVG + PNG + CSV) and rebuilds `figures/index.html`. With `OFFLINE=1`, every HTTP call is served from `data/raw/<source>/` (keyed by URL hash) and the run fails loudly if something is missing.

**Re-pull from the APIs** (network, slow, rate-limited): `make -C agency-semantics/scripts pull`. Europarl first needs the two OPUS zips (`de-en.txt.zip`, `en-fr.txt.zip` from `https://object.pouta.csc.fi/OPUS-Europarl/v8/moses/`) in `data/raw/europarl/`. The Swiss business dumps (~110–150 MB per language) are gitignored; `analysis_swiss.py` falls back to the committed compact subsets (`business_*_subset.jsonl.gz` + `*_totals.csv`), which reproduce the full-data outputs exactly.

Python ≥ 3.11; pinned versions in `requirements.txt` (torch / sentence-transformers are needed only to re-embed; the sentence embeddings are cached in `data/clean/f1_sentence_emb.npy`).

| Step | Script | Output |
|---|---|---|
| shared | `common.py` (cached GET, tidy writer), `terms.py` (term registry), `viz.py` (figure style) | — |
| pull | `pull_openalex.py` · `pull_openalex_regions.py` | `openalex_terms.csv`, `openalex_totals.csv`, `openalex_regions.csv`, abstract/title samples |
| pull | `pull_ngram.py` | `ngram.csv` |
| pull | `pull_hn.py` · `pull_hn_overlap.py` | `hn_terms.csv`, `hn_highagency_overlap.csv` |
| pull | `pull_wikipedia.py` (`NORESOLVE=1` skips the throttled MediaWiki API) | `wiki_pageviews.csv`, `wiki_titles.csv` |
| pull | `pull_lemonde.py` (Gallicagram) | `lemonde_terms.csv` |
| pull | `pull_europarl.py` | `data/raw/europarl/triples_hits.tsv.gz` |
| pull | `pull_swiss.py` | `data/raw/swiss/*` |
| pull | `pull_gdelt.py` | `gdelt_terms.csv` (partial: rate-limited) |
| pull | `build_contexts.py` · `pull_precision_samples.py` | `f1_contexts.csv`, `sense_samples/precision_samples.csv` |
| analysis | `analysis_senses.py` | RQ1 sense shares (`sense_agentic_by_year.csv`) |
| analysis | `analysis_europarl.py` | RQ5 renderings + entropy |
| analysis | `analysis_swiss.py` | Swiss alignment + usage series |
| analysis | `analysis_colloc.py` | RQ4 collocation buckets |
| analysis | `analysis_ladder.py` | F11 rung mix |
| analysis | `analysis_embed.py` | F1 coordinates, ladder fit, cross-language similarity |
| analysis | `analysis_timing.py` | lead–lag (permutation + block bootstrap), PELT changepoints |
| figures | `fig_f1.py` `fig_ngram.py` (F2, F10) `fig_f3.py` `fig_f4.py` `fig_f4b.py` `fig_f5.py` `fig_f6.py` `fig_f7.py` `fig_f8.py` `fig_f11.py` | `figures/` |
| gallery | `make_gallery.py` | `figures/index.html` |

Downloaded files are treated as untrusted data: run Python with `-I` (the Makefile does) and keep scripts outside the data folders.
