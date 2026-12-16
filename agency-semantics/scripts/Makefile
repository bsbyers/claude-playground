# Rebuild everything from cached raw data (no network):   OFFLINE=1 make -C scripts all
# Re-pull from the APIs (network, slow, rate-limited):      make -C scripts pull
PY ?= python3 -I
export OFFLINE ?= 1
S := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))

.PHONY: all pull clean-tables tables figures gallery

all: tables figures gallery

pull:
	OFFLINE=0 $(PY) $(S)pull_openalex.py
	OFFLINE=0 $(PY) $(S)pull_openalex_regions.py
	OFFLINE=0 $(PY) $(S)pull_ngram.py
	OFFLINE=0 $(PY) $(S)pull_hn.py
	OFFLINE=0 $(PY) $(S)pull_jobs.py
	OFFLINE=0 $(PY) $(S)pull_hn_overlap.py
	OFFLINE=0 $(PY) $(S)pull_lemonde.py
	OFFLINE=0 NORESOLVE=1 $(PY) $(S)pull_wikipedia.py
	OFFLINE=0 $(PY) $(S)pull_europarl.py       # needs the two OPUS zips in data/raw/europarl (see README)
	OFFLINE=0 $(PY) $(S)pull_swiss.py
	OFFLINE=0 $(PY) $(S)build_contexts.py
	OFFLINE=0 $(PY) $(S)pull_precision_samples.py
	OFFLINE=0 $(PY) $(S)build_usage_corpus.py
	OFFLINE=0 $(PY) $(S)pull_crypto.py
	OFFLINE=0 $(PY) $(S)pull_broad_senses.py
	OFFLINE=0 $(PY) $(S)pull_ngram_senses.py
	OFFLINE=0 $(PY) $(S)pull_controls.py
	OFFLINE=0 $(PY) $(S)pull_agency_samples.py
	OFFLINE=0 $(PY) $(S)pull_lag.py
	OFFLINE=0 $(PY) $(S)pull_hypotheses.py
	$(PY) $(S)build_opus_agency.py   # needs OPUS TED2020/News-Commentary zips in data/raw/opus
	$(PY) $(S)build_europarl_quads.py   # needs en-it.txt.zip in data/raw/europarl
	$(PY) $(S)pull_trends.py              # Google Trends web endpoints; may answer HTTP 429
	OFFLINE=0 $(PY) $(S)pull_gdelt.py          # 1 request / 20 s; hours; may be refused (HTTP 429)

tables:
	$(PY) $(S)pull_openalex.py
	$(PY) $(S)pull_openalex_regions.py
	$(PY) $(S)pull_ngram.py
	$(PY) $(S)pull_hn.py
	$(PY) $(S)pull_lemonde.py
	$(PY) $(S)analysis_europarl.py
	$(PY) $(S)analysis_senses.py
	$(PY) $(S)analysis_colloc.py
	$(PY) $(S)analysis_swiss.py
	$(PY) $(S)analysis_ladder.py
	$(PY) $(S)analysis_embed.py
	$(PY) $(S)analysis_handmap.py
	$(PY) $(S)analysis_timing.py
	$(PY) $(S)build_usage_corpus.py
	$(PY) $(S)analysis_usage.py
	$(PY) $(S)analysis_actor.py
	$(PY) $(S)pull_crypto.py
	$(PY) $(S)pull_broad_senses.py
	$(PY) $(S)pull_ngram_senses.py
	$(PY) $(S)pull_controls.py
	$(PY) $(S)clean_trends.py
	$(PY) $(S)pull_agency_samples.py
	$(PY) $(S)analysis_drift.py
	$(PY) $(S)analysis_opus_agency.py
	$(PY) $(S)analysis_holders.py
	$(PY) $(S)pull_hypotheses.py
	$(PY) $(S)analysis_why_agentic.py
	$(PY) $(S)analysis_sov_general_vs_digital.py
	$(PY) $(S)pull_jobs.py --offline
	$(PY) $(S)pull_bridge.py

figures:
	cd $(S) && for f in fig_f1 fig_ngram fig_f3 fig_f4 fig_f4b fig_f5 fig_f6 fig_f7 fig_f8 fig_f11 fig_usage fig_creative fig_genealogy fig_trends fig_fan fig_human_agency fig_drift fig_pca_drift fig_trends_lang fig_holders fig_lag fig_tests fig_story fig_trends_split fig_jobs; do $(PY) $$f.py || exit 1; done

gallery:
	$(PY) $(S)make_gallery.py
