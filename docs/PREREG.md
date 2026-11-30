# Pre-registration

Written 2026-11-30, before any table was transcribed or any share computed in this project. Committed to git before results, so the commit history is the timestamp.

Disclosure. While locating Table 2 in the FY1991 report, the introduction text on page 6 showed "the first five companies received 21.4 percent". That figure was already known from the chat work, V05 in `docs/VERIFY.md`. No other result had been seen.

Rules that apply to every analysis below.

- Every pre-registered result is reported, including those that cut against the thesis.
- Anything added after this file is marked EXPLORATORY with its date.
- Changes to this file after results exist go in the amendment log at the bottom, with reason and date, and never overwrite the original text.
- Real dollars use the BEA GDP price index, NIPA table 1.1.4, fiscal-year averages built from quarterly values, base FY2025 = 100.
- Thresholds stated here are fixed. If a result lands within measurement error of a threshold, it is reported as undetermined, not rounded toward support.

---

## Workstream A. Who holds DoD contract dollars

### A1. Does concentration rise over time

- Question. Did the share of DoD prime contract dollars held by the largest parent companies rise from the Cold War to today.
- Metrics.
  - CR5, CR10, CR25, CR100. Sum of the N largest parent-company dollar values over the report denominator.
  - HHI on parent shares in percent squared. Computed on the top 100 only, so it is a lower bound. The upper bound adds the residual share times the share of the 100th firm, which caps what firms outside the list could add. Both bounds are reported.
- Denominator, primary.
  - FY1958 to FY1997. The total the report itself uses for its percent column, as printed. Its definition, threshold and coverage are transcribed per year.
  - FY2001 onward. Total DoD contract obligations to all vendors in FPDS via USAspending, awarding agency DoD, net of deobligations.
- Why awarding agency, not funding agency. The DD350 reports exclude contracts made by other agencies with DoD funds, so awarding agency is the closer match. Funding agency DoD is reported as a robustness case. This departs from the hand-off wording and is flagged to Branno.
- Years. Every fiscal year with a report or FPDS data. Summary windows are FY1958 to FY1964, FY1985 to FY1990, FY1994 to FY1997, FY2010 to FY2014, FY2020 to FY2026.
- Comparison. Mean of each window. The pre-Last-Supper baseline is FY1985 to FY1990.
- Supports the thesis's concentration premise. CR5 in FY2020 to FY2026 exceeds the FY1985 to FY1990 mean by more than 3 percentage points.
- Cuts against it. CR5 in FY2020 to FY2026 is within 3 points of the baseline or below it.
- Break handling. DD350 awards to FY1997, FPDS obligations from FY2001. Every chart marks the break. If 100 Companies reports for FY1998 to FY2007 are found, overlap years FY2001 to FY2007 are used to estimate the splice gap, and the gap is reported. No series is spliced by adjustment.

### A2. Consolidation or growth

- Question. Is today's prime concentration the result of the big five absorbing firms that were already large, rather than the big five's combined lineage taking a larger share.
- Big five, fixed now. Lockheed Martin, RTX, General Dynamics, Boeing, Northrop Grumman. Chosen by convention before looking at FY2026 ranks. If any is not in the FY2026 top five by obligations, that is reported, and the set is not changed.
- Lineage. A firm in a given year belongs to a big-five lineage if a dated, sourced acquisition or merger chain links it, or the business unit that held the listed contracts, to one of the five. Every link carries an announcement or completion date and a citation in `data/manual/lineage.csv`. Partial acquisitions, divisions sold piecemeal and unsourced links go in an UNCERTAIN class.
- Metrics.
  - Lineage share. Sum of shares of all top-100 parents in the lineage in each year, sourced links only.
  - Upper lineage share. Adds the UNCERTAIN class.
  - Lineage firm count. Distinct top-100 parents in the lineage in each year.
- Comparison. Lineage share in FY2020 to FY2026 against FY1958 to FY1964 and FY1985 to FY1990.
- Supports claim 2, consolidation not growth. CR5 rises per A1, and lineage share in FY2020 to FY2026 is within 5 percentage points of the FY1985 to FY1990 mean, while lineage firm count falls.
- Cuts against it, growth. Lineage share in FY2020 to FY2026 exceeds the FY1985 to FY1990 mean by more than 5 points.
- Cuts against it, other. Lineage share falls more than 5 points, which would mean concentration came from firms outside the lineage.
- Robustness. Report with and without UNCERTAIN. Report for goods only once PSC data allow it, FY2001 onward.

### A3. Goods versus services

- Question. Has the services share of DoD contract dollars risen, and does concentration differ between goods and services.
- Metric. Product PSC, numeric first character, versus service and R&D PSC, alphabetic first character. Shares of net obligations. FY2001 onward.
- Comparison. CR5 for goods only against CR5 for all dollars, by year.
- No directional threshold. Descriptive, reported as a range.

### A robustness grid

Each A result is reported across these cases, as a range.

- Awards, DD350 era, versus obligations, FPDS era. Never merged into one line.
- Goods only versus all contract dollars. FPDS era only.
- Parent roll-up versus contracting entity. FPDS era, parent UEI versus recipient UEI.
- Nominal versus real. Shares are unit-free; real dollars apply to levels only.
- Alternative windows. Baseline FY1980 to FY1984 and FY1958 to FY1964. End window FY2015 to FY2019.
- Denominator. Report total versus total DoD prime awards including awards below threshold, where a report prints both.

---

## Workstream B. Startups and neo-primes in DoD contracting

Pending Branno's answer on the Contract Signal Engine. The definitions below hold either way. If the engine's list is used, its inclusion rule is documented and compared against the public rule.

### Definitions, fixed now

- Venture-backed firm, public rule. A U.S. firm with at least one SEC Form D filing listing an equity offering, or a primary-source announcement of a priced equity round led by a venture firm, dated before the award year. Founded 1995 or later. Not majority owned by a firm that was in the DoD top 100 before 2000.
- Neo-prime candidate. A venture-backed firm, founded 2000 or later, with net DoD obligations above $100M nominal in any single fiscal year.
- Named core set. SpaceX, Palantir, Anduril. Reported every year regardless of whether they meet the candidate rule.
- Survivorship. The candidate list is built from obligations data, not from a list of today's famous firms. Firms that crossed $100M and later failed or were acquired stay in.

### B1. Startup share of DoD contract dollars

- Metric. Net DoD obligations to venture-backed firms over total DoD obligations, awarding agency DoD. All dollars, and goods only.
- Years. FY2010 to FY2026, the last complete fiscal year.
- Thresholds, from the hand-off.
  - Confirms a shift. Share above 5%. The hand-off date is FY2028. Until then, FY2026 is reported against the threshold as an interim reading.
  - Refutes. Share under 2% with a stall. Stall means the mean annual change across FY2023 to FY2026 is below 0.25 percentage points.
  - Between 2% and 5%, or under 2% and rising faster than the stall rate, is undetermined.
- Robustness. Public rule versus engine list. Parent versus contracting entity. Include versus exclude SpaceX, since launch services may move with launch volume, not policy.

### B2. Neo-prime in the top ten

- Metric. Rank of each neo-prime candidate among parents by net DoD obligations, by year.
- Supports. Any candidate ranks in the top ten in any fiscal year through FY2026.
- Cuts against. No candidate in the top ten. Best rank is reported.
- Robustness. Awarding versus funding agency. Parent versus entity. Obligations including versus excluding OT agreements, since OTs are not FAR contracts and their FPDS coverage changed over time.

### B3. Production share of startup awards

- Metric. Share of venture-backed firms' obligations with a product PSC, against R&D PSCs, first character A, and other services. Second cut by contract type, firm-fixed-price versus cost-type.
- Years. FY2015 to FY2026.
- Supports. Product PSC share in FY2024 to FY2026 exceeds FY2015 to FY2017 by more than 10 percentage points.
- Cuts against. Product share flat within 10 points, or falling.

### B4. OTA share of startup dollars

- Metric. Share of venture-backed firms' DoD dollars that come through Other Transaction agreements, against the same share for the big five.
- Descriptive, no threshold. Coverage notes on OT reporting in FPDS are carried on every output.

---

## Workstream D. Defense R&D, kept separate from general R&D

All R&D results carry budget activity or character of work. Total federal R&D and total U.S. R&D appear only as denominators, never as stand-ins.

### D1. Did the state stop funding the early frontier at scale

This tests claim 1. It has two distinct readings, and the result decides which wording the essay may use.

- Metric 1, level. DoD basic plus applied research obligations, NCSES Federal Funds Survey historical tables, real FY2025 dollars, as far back as the tables go.
- Metric 2, level, budget basis. DoD S&T, BA 6.1 to 6.3, from R-1 exhibits, enacted or actual column fixed per year and documented, FY2000 onward, real.
- Metric 3, relative. DoD R&D obligations, NCSES Federal Funds, over total U.S. R&D performance, NCSES National Patterns. Both NCSES, both current dollars, so the ratio needs no deflator. This rebuilds the mixed-base series.
- Metric 4, internal mix. S&T, BA 6.1 to 6.3, as a share of DoD RDT&E, FY2000 onward.
- Readings, fixed now.
  - "Stopped funding at scale" is supported only if Metric 1 or 2 shows real DoD research below its prior peak by more than 20% in the latest five-year mean.
  - If real levels are within 20% of peak or above it, while Metric 3 falls, the supported wording is "was outgrown by private R&D", not "stopped funding". The essay must then change the claim.
  - If Metric 3 does not fall between the 1960s mean and the latest five-year mean, claim 1 is contradicted.
- Robustness. Obligations versus outlays where both exist. Basic only versus basic plus applied. R-1 request versus enacted versus actual. Alternative windows 1960s, 1980s, 2000s.

### D2. Who performs DoD R&D

- Metric. DoD R&D obligations by performer, industry, universities, intramural, FFRDCs, others, NCSES Federal Funds. Column order verified against the raw xlsx headers by code.
- Descriptive time series. Also universities' share of DoD basic research.

### D3. Development versus research

- Metric. Shares of RDT&E by BA 6.1 to 6.8, FY2000 onward. BA to readiness-level mapping documented as approximate with its DoD source, DoD FMR Volume 2B chapter 5.
- Descriptive. Reports whether BA 6.7, operational system development, rises as a share.

### D4. IR&D

- Metric. Contractor IR&D reimbursed or allowed, by year, from GAO and DCAA sources only. If only scattered years exist, they are shown as points, not a line, and labeled as such.

---

## Amendment log

### Amendment A-1, 2026-11-30, before any FPDS-era share was computed

- What changed. The FPDS-era parent roll-up. PREREG A1 said "parent UEI". USAspending's parent UEI and parent name, and even its recipient name, are backfilled from current registrations. FY2010 Sikorsky and Goodrich appear under RTX CORPORATION, and FY2010 Computer Sciences Corporation work appears under GENERAL DYNAMICS INFORMATION TECHNOLOGY. Using them would credit today's owners with past dollars, which builds consolidation into the data.
- Primary parent, now. The contemporaneous parent as reported on each transaction, `recipient_parent_name_raw`, normalized, with name variants merged by a documented rules file `data/manual/fpds_parent_rules.csv`. This matches the DD350 convention, corporate structure at fiscal year end, as closely as transaction data allow.
- Joint ventures. A 50/50 JV, such as United Launch Alliance or Bell Boeing, is split half to each parent, as the DD350 reports did per their footnotes.
- Robustness, now. The backfilled USAspending parent UEI is reported as an alternative case, labeled as anachronistic.
- Seen before this amendment. Top-15 lists of FY2010 and FY2024 parent IDs, viewed to diagnose the problem. No share, CR-N or HHI had been computed.
