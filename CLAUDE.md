# Patron to Shareholder, data work

This file is the project hand-off. It replaces the earlier chat work. Treat every number from that work as unverified until this project reproduces it from raw files.

## 1. The project

Branno is writing an essay for a think tank, working name Zurich Institute, titled "Patron to Shareholder: The American State and Its Technology Bargains." He writes the prose. Claude does the data: collection, cleaning, normalizing, analysis, charts, and review.

### Thesis under test

Policy decisions shape how much new technology the state generates versus private actors, and that balance shapes procurement models. The hypothesis is that recent changes are producing venture-backed mega defense startups, the neo-primes, such as Anduril, Palantir and SpaceX. Show what led up to this, and whether the data supports or refutes it.

### The framework

The U.S. state has held five roles toward technology. Each became the principal instrument at a different date, and older ones persist.

- Producer. Arsenals and navy yards, about 1794 to 1945.
- Patron. Grants and federal R&D, principal from about 1940 to 1980.
- Licensor. Bayh-Dole and title to firms, about 1980 to 2015.
- Customer. Bespoke cost-plus buying from 1940 to 1994, then commercial items from 1994.
- Shareholder. Equity stakes, 2025 onward, so far only upstream at supply-chain chokepoints.
- Creditor is a candidate sixth role, seen in energy through DOE loans.

### The current claim chain

1. The state stopped funding the early, dual-use frontier at scale.
2. Prime concentration is a story of consolidation, not growth.
3. Policy opened a commercial way to buy, through commercial-item preference and Other Transaction Authority.
4. Venture capital took over early risk.
5. A few firms became neo-primes.
6. The shareholder role returned in 2025, upstream only.

### What would settle it

Set before the analysis. Keep them fixed.

- A startup share of Pentagon contract dollars above 5% by 2028 would confirm a shift. A stall under 2% would refute it.
- A neo-prime entering the DoD top ten by contract dollars.
- Production contracts rising as a share of startup awards.
- A U.S. equity stake in a prime or neo-prime would break the upstream-only claim.

### Scope

- Main body is U.S. dual-use technology, centered on defense.
- Health and biomedicine, and energy, get shorter sections built on the same five roles.
- France, Germany and Switzerland form one appendix.

## 2. Standing rules from Branno

- No p-hacking. Pre-register each analysis before looking at results, see section 5.
- Time series and graphic visuals, not point-in-time factoids.
- No weapon stockpiles or materials inventories.
- Keep defense R&D separate from general R&D. Never use total U.S. or total federal R&D as a stand-in for military R&D.
- Report readiness level or budget activity wherever R&D is discussed.
- No access to Crunchbase or PitchBook. Use public sources, or flag that a number depends on a paid source quoted secondhand.
- Prose written for him follows his style. No em or en dashes. No colons or parentheses in prose. Concise, active voice, no rhetorical flourishes, rule of three only when it earns its place. See `writing-style/`.
- Outline content goes in as succinct bullets only. He does the writing and synthesis.
- Do not drift from the thesis. Sharpen it.

## 3. Errors from the chat work, and the rule each one implies

1. Double counting. The AAAS agency file, TidyTuesday 2019-02-12, lists NIH both alone and inside HHS. Summing all rows counted NIH twice. Rule: check every hierarchy for parent and child rows before summing.
2. Mixed bases. The "DoD-funded share of U.S. R&D" series multiplied an AAAS constant-dollar budget share by an NCSES funding share. Rule: numerator and denominator from one source family. Rebuild from NCSES Federal Funds Survey DoD obligations over NCSES National Patterns total U.S. R&D, or drop it.
3. Model-summarized tables. Web fetches return an LLM summary, not the page. Rule: never take a number from a summarized fetch. Download the raw file and parse or transcribe it.
4. Guessed column order. Rule: verify column order against the actual xlsx or PDF.
5. Inconsistent denominators. Rule: one documented denominator per measure.
6. Inconsistent definitions. Defense venture 2025 appeared as $8.8B Crunchbase, $19B PitchBook A&D, $49.1B PitchBook broad. Rule: never place different universes side by side without definitions.
7. Conflicting figures for one quantity. DoD S&T FY2025 as $21.5B and $18.9B. Rule: resolve to one source and record why.
8. Unverified history. Rule: every date needs a primary source.
9. Undocumented judgment calls. Rule: every merger lineage assignment needs a dated M&A source, or goes in an "uncertain" class.
10. Backfilled identities. USAspending parent and recipient names reflect current registrations, not who owned a firm when the money moved. Rule: use the `_raw` as-reported fields for any contemporaneous roll-up, and treat current names as anachronistic.

## 4. Repository layout

```
data/raw/        untouched downloads, never edited, one folder per source
data/manual/     hand transcriptions of scans, each double-keyed
data/clean/      tidy long-format CSVs with documented units
src/             one script per source and one per figure
outputs/figures/ chart PNGs or SVGs plus chart-ready CSVs
outputs/claims.csv
docs/PREREG.md   analysis plan, written before results
docs/SOURCES.md  one row per source
docs/REVIEW.md   independent peer review
docs/REDTEAM.md  red team findings and responses
tests/           checks that recompute every claim
```

## 5. Protocol

### 5.1 Provenance

Every number traces to a row in `docs/SOURCES.md` with title, publisher, URL, retrieval date, file hash, table, page and cell, raw value as printed with units, nominal or real with deflator and base year, fiscal or calendar year, and transformations. Source-level metadata lives in `docs/SOURCES.md`; cell-level provenance lives in the clean CSVs as `source_id`, `page`, `table`, `row` columns.

One deflator throughout, the BEA GDP price index, NIPA table 1.1.4. Base year stated in every real-dollar output.

### 5.2 Raw first

- Download the file itself. Never edit `data/raw`.
- Parse tables with code. For scanned PDFs, OCR the file, then two independent passes transcribe the needed rows. Diff and resolve every mismatch against the page image.
- Record illegible cells as missing. Never impute.

### 5.3 Claims register

`outputs/claims.csv`, one row per number in the essay or charts: claim text, value, unit, script, output cell, source rows, tolerance. `tests/` recomputes each claim from clean data.

### 5.4 Pre-registration

Before running an analysis, write question, metric and definition, years, comparison, and the supporting and contrary results into `docs/PREREG.md`. Report every pre-registered result. Later analyses are marked exploratory.

### 5.5 Robustness

For each headline result, report the range across awards vs obligations, goods only vs all, parent roll-up vs contracting entity, narrow vs broad defense tech, nominal vs real, and alternative start and end years.

### 5.6 Charts

- One chart-ready CSV per chart in `outputs/figures`.
- Title states the finding with its number.
- Source line names files and years.
- Bars start at zero.
- No dual axes unless both series share units.
- Flag the DD350 awards to FPDS obligations break on every workstream A chart.

## 6. Work plan

A. Who holds DoD contract dollars, 1951 to 2026. DTIC "100 Companies" reports, then USAspending FY2008 onward, merger lineage, top-N shares, HHI, treemaps, goods only.
B. Startups and neo-primes in DoD contracting. Contract Signal Engine if Branno points to it, otherwise a public list from Form D, announcements and SBIR.
C. Other Transaction Authority obligations and recipients.
D. Defense R&D. NCSES Federal Funds by character of work and performer, R-1 by budget activity, DoD share of U.S. R&D on one base, BA to TRL mapping, IR&D.
E. Private capital, one public definition of defense tech, secondhand paid totals kept separate.
F. Health and biomedicine, shallow.
G. Energy, shallow.
H. Europe appendix, France, Germany, Switzerland.
I. Five-roles lane charts with a cited event and date for every boundary.

Full detail of each workstream is in the original hand-off; keep this list in sync with `docs/PREREG.md`.

## 7. Chat numbers to re-verify

Tracked in `docs/VERIFY.md`. Each is a hypothesis to reproduce or correct.

## 8. Independent peer review

After each workstream, a fresh-context subagent receives only the claims register, `docs/SOURCES.md`, `data/raw` and the code. It re-derives at least 30% of claims and every headline claim with its own code, checks units, years, deflation, denominators, double counting, chart to CSV agreement, and label accuracy. Output `docs/REVIEW.md`. A claim stays out of the essay until review passes it.

## 9. Red team

A second, separate subagent attacks the thesis using the thesis, claim chain, pre-registration and outputs. Required attacks: alternative explanations, endpoint sensitivity, neo-prime selection and survivorship, non-defense base rates, definitional dependence, reverse causality, the strongest case that primes are entrenching, and the upstream-only claim against every 2025 and 2026 federal equity deal. Output `docs/REDTEAM.md` with evidence, verdict, and required concessions. Do not soften it.

## 10. Definition of done per workstream

Raw files saved and hashed. Clean CSVs with units. Pre-registration written. Tests passing. Robustness ranges reported. Peer review passed. Red team answered. Chart CSVs and figures saved. Short bullet summary in Branno's style, supporting and contrary results side by side.

## 11. Environment notes

- `apps.dtic.mil` blocks this container's requests at the site's firewall. Do not try to get around that block. The Internet Archive DTIC collection (`archive.org/details/DTIC_<accession>`) mirrors the same PDFs and is the primary acquisition route. Record both the DTIC accession and the IA URL.
- Tesseract is installed via apt. Python packages via pip.
