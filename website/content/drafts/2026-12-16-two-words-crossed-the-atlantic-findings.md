---
title: 'The semantics of agency: findings (research companion)'
subtitle: ''
date: '2026-12-16'
source: claude-playground
original_url: null
branch: claude/peaceful-davinci-gm8c8t
repo_path: agency-semantics/FINDINGS.md
tags:
- agency
- sovereignty
- ai
- language
- research-notes
summary: Numbers-first research notes behind the Two Words Crossed the Atlantic outline.
note: Research notes; references figures and CSVs that live only on the branch.
author: Brandon S. Byers, D.Sc.
status: draft
license: © Brandon S. Byers. All rights reserved.
word_count: 11676
---

# FINDINGS: the semantics of agency (EN / DE / FR, Swiss lens)

*Numbers-first companion to `OUTLINE.md`. Every figure is in `figures/` (SVG + PNG + CSV); every number below traces to a CSV in `data/clean/` or `figures/`. Data pulled 15 Dec 2026, so **2026 is year-to-date** throughout. Reproduce: see `scripts/README.md` (`OFFLINE=1 make -C scripts all` rebuilds every figure from cached raw data).*

---

## Hypotheses (draft v2, 16 Dec) and where they stand

| | Hypothesis | Evidence (sections) | Verdict |
|---|---|---|---|
| H1 | "Agentic" and "agency" drifted with AI | §2, §11g, §11h, §11i T1 | Supported for "agentic"; partly for "agency" |
| H2 | The agent framing sidelines human agency | §11b, §11i T2 | Supported, reframed: one-way mirror; human as overseer |
| H3 | Europe says sovereignty where English says agency | §3, §4, §11e, §11i T3 | Supported by language and by author country |
| H4 | The European lag is about the word, not the culture | §11h, §11i T4 | Supported: controls show no general lag |
| H5 | (Lucas) France has no working concept of agency | §11h, §11i T5 | Supported for France; the phrase lives in Québec |
| H6 | (Matthias) German agency words name different holders, none the local community | §11h, §11i T6 | Supported in German and French |
| H7 | English should name the principal and the level | follows from H2–H6 | Recommendation |

## 0. The short version

1. **The thesis's direction is backwards in Europe, and in English news too.** There was no 2023→26 climb "from agentic to sovereign". In German and French papers the tech-sovereignty vocabulary (*digitale Souveränität*, *souveraineté numérique*) outnumbered agent vocabulary every year 2016–2024: **5–55 to 1 in German, 1.4–13 to 1 in French**. The agent wave arrived from the US in 2025–26 and caught up (DE ratio 0.68, FR 1.02 in 2026). In English-language news, too, the tech-sovereignty family led every year to 2023 and was overtaken in 2024. Europe was "sovereign" first and became "agentic" second. *(RQ2, F4, F6)*
2. **Europe named digital sovereignty years before the US.** German-affiliated papers used "digital/data sovereignty" at **4× the US rate in 2018 and 8.5× in 2022**. The US crossed each usage threshold 2–4 years after Germany and France. *(RQ3, F6)*
3. **'Agentic' was a psychology word for 30 years, and AI took it over in 2025, not 2023.** The AI share of sampled English abstracts was 1–4% in 2018–22, 8% in 2023, 24% in 2024, **74% in 2025** and 84% in 2026. German *agentisch* and French *agentique* flipped in the same year. *(RQ1, F3)*
4. **English 'sovereign' is turning from a finance word into a tech word.** Debt/bond/wealth-fund collocates fell from 54–65% of paper-title uses (2010–18) to 18% (2026), and tech rose from 0% to ~23%. On Hacker News the tech share of "sovereign ___" rose from **11% (2018) to 82% (2026)**. *(RQ4, F5)*
5. **The ladder translates cleanly at the top and breaks apart at the bottom.** Professional translators render *sovereignty* one way (1.1–1.6 effective renderings) but *Mündigkeit* ~6.8 ways and "empowerment" ~6 ways. Swiss federal translation replicates this independently. **English "agency" in the capacity sense is essentially absent from 15 years of EU Parliament speech: 99.3% of 5,617 uses are organisations.** *(RQ5, F7, F1)*
6. **The human trait rose with the machine.** "High agency" on Hacker News went from 7 comments (2022) to 128 (2026), and **51% of 2026's mention AI** (0% before 2023). It is now a hiring keyword. It barely exists in papers and never appears untranslated in German or French papers. *(RQ6b, F4b)*
7. **Selbstbestimmung is three words in one coat.** It spikes for a Swiss sovereignty vote (2018, 157× baseline Wikipedia attention) and a German gender-identity law (2024–25, 39×), and its data-protection sense is fading (−78% Wikipedia views 2021→2026). In Swiss debate the personal/body sense (300 speeches) outnumbers the national one (258). *(RQ6, F8)*
8. **The sustainability template holds for the Brundtland phrase but not for the root word.** *Développement durable* and *nachhaltige Entwicklung* are ~50% below peak, while "sustainable development" and "sustainability" are still at their maximum in 2022. German *Nachhaltigkeit* itself is only 5% below peak. Plain *sovereignty* shows the same split: FR/DE peaked 1994–2000, EN not until 2017. *(RQ9, F10)*

9. **Beyond frequency (U1–U3):** sovereignty belongs to **the state** in Swiss parliament (64–65% of sentences), to **Indigenous nations** in US federal text (92%), and to Europe or **the customer** on Hacker News, where 31% of sentences aim it at US Big Tech. The "agent" almost never acts **on someone's behalf** (≤4% of sentences in any venue). US regulators frame it as a security risk (58%), and a human appears in only 6–21% of sentences about agents. *(§11b, U1, U2, U3)*

10. **Crypto got to tech sovereignty first, at least on Hacker News, but the two vocabularies barely touch.** Crypto-style sovereignty ("self-sovereign", "sovereign individual") outnumbered the AI/cloud/digital/data family on HN until 2023 (2018: 60 vs 14 comments; 2022: 163 vs 76). The AI/state family overtook it in 2024 and leads 821 to 75 in 2026. Inside the AI/digital sentences, though, only 2–4% mention crypto, keys or wallets, and "sovereign individual" itself stays under 30 comments a year. Over the same years HN's sovereignty holders moved from private (customer, person) to collective (state, EU): **61% → 33%** private. *(§11c, F13)*

11. **Check on our own AI lens: AI is the newest branch of both words, not the root.** In books to 2022, "food sovereignty" (credited to La Vía Campesina, 1996) built the "sovereignty over a sector" template. French *souveraineté alimentaire* was still 3× *souveraineté numérique* in 2022. Machine "agents" had a first boom around 2003, and human-agency vocabulary (*sense of agency*, *Selbstwirksamkeit*, *agentivité*) grew for 30 years without AI. In 2022–26 papers, data, digital and tech/AI compounds account for about a quarter of the rise in English "sovereign(ty)". The word rose together with *resilience*, *dependency*, *autonomy* and *strategic autonomy*, while *democracy* fell: a vocabulary of dependence, not just of AI. *(§11d, F14)*

12. **Public search agrees with the papers on Germany, and adds a sense we had missed.** Of five regions, Germany is the only one where *digitale Souveränität* still outsearches *KI-Agent* (2026: 26 vs 18 within one Trends request; the US leans to agents ×29). Worldwide the most-searched sovereignty is the US "sovereign citizen" movement, not crypto or AI, and German *Souveränität* peaked when Russia invaded Ukraine (Feb 2022). *(§11e, T1)*

13. **Agency, not sovereignty, is where the languages differ most (refocus, §11g).** English *drifted* into the machine sense of "agentic" over 2022–25 (AI share 70% by 2025Q1); French *flipped* in one year; German and Italian *imported* the finished meaning, and the public in Germany and Italy searches the English loanword, not a translation (France is the exception). Human agency is now written about against AI: 38% of English human-agency papers mention AI in 2026, against 9% in German and 4% in French. *(F15–F17)*

**What surprised us** (details §11): the reversed direction (1); that agentic's AI takeover is a 2025 event; that the Europarl "agency" null is total; that German *souverän* mostly means "confident"; that "sovereignty-washing" is already a term of art (CISPE, Mar 2026); that German policy now *defines* digital sovereignty as *Handlungsfähigkeit*, so the top rung is defined by the bottom one.

---

## 1. Sources: what worked, what didn't

| Source | Coverage used | Status | Used for |
|---|---|---|---|
| OpenAlex (api.openalex.org) | 1900–2026, `title_and_abstract.search.exact`, language-filtered; totals per language-year; author-country filters; 200-abstract samples/yr | ✅ | RQ1, RQ2, RQ3, RQ4, RQ8, F1 contexts, F3, F4, F5, F6, F11 |
| Google Books Ngram (unofficial JSON) | en / de / fr 2022 corpora, 1800–2022, case-insensitive | ✅ (4-grams like *pouvoir d'agir* below threshold) | RQ9, F2, F10 |
| Hacker News (Algolia) | monthly 2016-01 → 2026-12-15, story titles and comments; denominator from HN item-ID differences | ✅ | RQ2, RQ4, RQ6b, F4, F4b, timing |
| Wikipedia pageviews | daily Jul 2015 → 14 Dec 2026, 44 requested titles in de / fr / en / it; redirects resolved for de, exact titles elsewhere (MediaWiki API throttled this IP); 3 titles have no article | ✅ | RQ3, RQ6, F8, F4 (DE/FR online), timing |
| Europarl v8 (OPUS) | 1.82 M EN–DE–FR sentence triples (joined on identical English), 17,386 with ladder terms | ✅ | RQ5, F7, F1 contexts |
| Swiss Parliament OData | 69,265 business items × DE/FR/IT (1970s → Dec 2026); transcripts 1999 → 2026 by spoken language | ✅ | RQ5 (Swiss), RQ6, F4, F8, F11 (Swiss) |
| Le Monde via Gallicagram | 1945–2022 yearly phrase counts | ✅ (added; not in spec) | RQ3, RQ4 (FR press), F5 |
| GDELT DOC 2.0 | 2017-01 → 2026-12 monthly | ⚠️ **partial**: English-language family series only; German / French / Swiss slices, rung and collocation queries refused (HTTP 429) from this shared egress IP | RQ2 (EN news), RQ6b, F4 |
| arXiv API | n/a | ❌ internal server errors on date-range queries | dropped; OpenAlex covers CS preprints |
| Sentence-transformers (HF) | `paraphrase-multilingual-mpnet-base-v2` | ✅ | F1 |
| Crypto-sovereignty probe (HN Algolia, OpenAlex) | 2010–2026 yearly: "self-sovereign", "sovereign individual", sovereignty AND crypto/bitcoin/blockchain, vs the AI/cloud/digital/data family | ✅ (added after review) | §11c, F13 inset |
| Google Trends | 11 requests, monthly 2018-01 → 2026-11, US / worldwide / DE / FR / CH; via the Trends web endpoints (pytrends was refused with HTTP 429) | ✅ | §11e, T1 |
| X / Twitter via Grok | two passes: 28 recent posts, then 32 posts in dated windows 2019–2026 (prompts in `social/`); no volume counts (Grok's X search returns at most 10 posts per query and no totals) | ⚠️ **qualitative only**: 58 posts verified (post-ID timestamp + X oEmbed text check); 1 mismatch dropped, 1 truncated | §11f |

---

## 2. RQ1 · Did *agentic* get taken over by AI usage?: **Supported (but later than assumed)**

- **EN (OpenAlex, 200 sampled abstracts/yr, rule labels):** AI/computing share of "agentic" = 1% (2018), 2% (2019), 4% (2020–21), 3% (2022), **8% (2023), 24% (2024), 74% (2025), 84% (2026)**. Psychology/social science was 70–88% every year 1996–2023 (Bandura's agentic perspective; "agentic vs communal" traits in gender and leadership research). `data/clean/sense_agentic_by_year.csv`
- **Volume (EN, language-filtered):** 530 (2018) → 765 (2022) → 943 (2023) → 1,302 (2024) → 5,872 (2025) → 31,697 (2026 YTD). Any-language counts reproduce the spec's preliminary numbers exactly: 959 / 1,317 / 5,973 / 32,305.
- **Rule precision (hand audit, 2 rounds):** initial rules mislabelled psychology as AI (13/25 correct), so they were fixed. Final rules: AI label 23/25 (92%), non-AI label 25/25 (100%) on a fresh sample. `data/clean/sense_samples/agentic_en_hand_audit.csv`
- **EN vs DE vs FR:** same timing in all three. *agentique* (FR) AI share 7% (2024, n=15) → 79% (2025, n=14) → 87% (2026, n=98). *agentisch* (DE) had no AI uses before 2025 and then 65% (2025, n=17) → 72% (2026, n=145). DE/FR samples are tiny; the timing match, not the shares, is the finding. Milgram's "agentic state" (1974) is the ironic ancestor (verified, §13).
- Figure: **F3**.

## 3. RQ2 · Is there a drift from *agentic* toward *sovereign*?: **Not supported as stated; the data supports the reverse ordering in Europe**

Ratio of sovereign-tech family to agent family (OpenAlex, own-language papers):

| | 2016 | 2018 | 2020 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| EN | 0.07 | 0.13 | 0.23 | 0.44 | **0.54** | 0.49 | 0.30 | 0.16 |
| DE | 14 | 18 | **55** | 25 | 5.3 | 6.4 | 1.2 | 0.68 |
| FR | n/a | 2.8 | 12.7 | 5.3 | 6.5 | 1.4 | 2.7 | 1.02 |

- **EN:** sovereign-tech grew faster than agentic from 2016 to 2023, *before* the agentic wave, and then was swamped. 2025→26 growth: "agentic" ×4.2 (rate 6.2 → 26.0 per 10k), "sovereign AI" ×8.4 (0.10 → 0.84 per 10k; but 18% of 2026 "sovereign AI" works are one self-published serial record set, see §10), "digital sovereignty" ×1.9.
- **HN (EN, comments per 100k items):** agent family 1.9 → 538 (2022 → 2026); sovereign-tech 1.8 → 20.
- **News (GDELT, English-language sources, per million articles):** sovereign-tech 12.4 (2017) → 31.9 (2022) → 41.5 (2023) → 54.5 (2024) → 170 (2025) → 334 (2026); agent family 5.8 → 7.5 → 23.9 → **112** → 688 → 1,794. **Sovereign-tech led the agent family in English news every year 2017–2023** (ratio 2.1 → 4.3 in 2022); the agent family overtook it in 2024 (ratio 0.49) and kept going (0.19 in 2026). Even in English the order was sovereign first, agentic second. PELT changepoints for **both** families fall in **March 2025** (agent also Feb 2023; sovereign also Aug 2020). They coincide; neither leads.
- **Swiss parliament:** *digitale Souveränität* items 3 (2024) → 21 (2025) → 24 (2026); FR/IT versions mirror it. Agent vocabulary is essentially absent (7 DE items in all years combined). "Artificial intelligence" rose 27 → 49 (DE, 2023 → 2026).
- **What differs EN/DE/FR:** English papers were agent-heavy throughout, but English news was sovereign-heavy until 2023; both are now agent-heavy with a rising secondary sovereign strand. German and French were sovereign-heavy and are now becoming agentic. The Swiss parliament talks sovereignty, not agents.
- Lead–lag on monthly differenced HN series (agent vs sovereign-tech): peak |r| = 0.25 at −9 months, permutation p = 0.72. **No lead–lag.** `data/clean/timing_leadlag.csv`
- Figures: **F4**, F6.

## 4. RQ3 · Did the AI sense of *sovereign* start in Europe and move to the US?: **Supported for "digital/data sovereignty"; not testable for the exact phrase "sovereign AI"**

- Papers per 10k from each country (OpenAlex, author affiliation), digital/data-sovereignty family:

| | 2018 | 2020 | 2022 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| DE | 0.31 | 1.16 | 2.21 | 2.56 | 4.58 | 5.22 |
| FR | 0.22 | 1.10 | 1.13 | 1.01 | 2.42 | 3.66 |
| EU27 | 0.15 | 0.57 | 1.00 | 1.41 | 2.96 | 4.45 |
| US | 0.08 | 0.13 | 0.26 | 0.65 | 1.33 | 3.05 |

  First year above 0.25 / 1.0 / 2.0 per 10k: **DE 2017 / 2020 / 2022; FR 2019 / 2020 / 2025; US 2021 / 2025 / 2026**; CN 2025 / 2026 / –; IN 2023 / 2025 / 2025.
- The agent family runs the other way: the US led at every point (2026: US 74.6 vs EU27 28.3 per 10k).
- **"Sovereign AI" (exact phrase)** is too sparse in papers to rank (2026: US 28, EU27 27, IN 22, GB 13 papers). Highest 2026 rate: India 0.39 per 10k.
- **French press was first with a tech "souverain":** *cloud souverain* appears in *Le Monde* in 2011–12 (the state-backed Andromède / Cloudwatt / Numergy project), 12 years before Nvidia's "sovereign AI" pitch (World Governments Summit, 12 Feb 2024, verified).
- **US vendor language:** "sovereign" is now something US actors sell to states (OpenAI for Countries, May 2025; White House "American AI Exports Program", Feb 2026, pitches the "American AI stack" as a route to sovereignty; both verified).
- **Wikipedia, which language had the article first:** German *Digitale Souveränität* and French *Souveraineté numérique* have pageviews from the start of the API (Jul 2015). English *Digital sovereignty* first appears in **Sep 2021**, and *Sovereign AI* in **Jul 2026**. PELT breaks in public attention: **DE May 2019, FR Oct 2019 (the Gaia-X month), EN Jun 2025**. The agent articles run the other way: English *Agentic AI* and German *KI-Agent* both start on 7 Jan 2025, French *IA agentique* in Mar 2026.
- Monthly lead–lag on differenced series shows **no significant lead in any pair** (block-permutation p ≥ 0.06; bootstrap lag CIs span ±12 months): Wikipedia DE vs EN digital sovereignty (r = 0.33 at +4 mo, p = 0.96), FR vs EN (p = 0.77), DE vs FR (contemporaneous r = 0.45, p = 0.064), DE Wikipedia vs HN sovereign-tech (p = 0.77). The European lead is visible in levels and dates (years), not in month-to-month co-movement. `data/clean/timing_leadlag.csv`, `timing_changepoints.csv`
- Figure: **F6**.

## 5. RQ4 · Has the sense of *sovereign* shifted?: **Supported in English; partly in French and German**

- **EN paper titles** (OpenAlex, ~190 collocations/yr): finance 54–65% (2010–18) → 41–47% (2021–24) → 36% (2025) → **18% (2026)**; tech 0–1% (≤2017) → 2–9% (2018–22) → 11–14% (2023–24) → **24% (2025), 23% (2026)**; state/legal 13–26% → 9%. 2026 "other" (50%) is swollen by "sovereign" as a generic brand word in self-published grey literature ("Sovereign Containment Architecture", "Sovereign Security Stack").
- **HN comments:** tech share of *sovereign* phrases (tech vs sovereign debt / wealth fund) = 19% (2016), 11% (2018), 42% (2022), 60% (2024), 70% (2025), **82% (2026)**.
- **FR paper titles** (`___ souverain(e)`, ~50–125/yr): state/legal 33–55% dominant through 2025 (*État/peuple/pouvoir/cour souverain*, *le souverain*), falling to 21% in 2026; finance 9–29%; tech 0–5% → **12% (2026)**. *Le Monde*: finance phrases peaked with the euro crisis (2011); *cloud souverain* from 2011.
- **DE paper titles:** the largest sense of *souverän* (25–69% of collocates, median ~50%, every year) is **"confident, composed"** (*souverän auftreten*, *souverän meistern*, *souveräner Sieg*), not political. Tech uses appear only in 2026 (13%, n=85). Germans reach for *Souveränität* (the noun) for politics and tech, and use the adjective for poise.
- Figure: **F5**. GDELT headline collocations (planned) pending, §12.

## 6. RQ5 · Do the German and French words carve agency differently?: **Strongly supported**

Europarl (1996–2011), 1.82 M EN–DE–FR triples; effective number of renderings = 2^entropy (higher = the concept does not map cleanly):

| Source term | → DE | → FR | Top rendering |
|---|---|---|---|
| sovereignty | 1.60 | **1.13** | Souveränität 89% / souveraineté 98% |
| self-determination | 1.31 | 1.78 | Selbstbestimmung 95% / autodétermination 85% |
| autonomy | 2.35 | 1.21 | Autonomie 77% / autonomie 96% |
| emancipation | 2.22 | 1.45 | Emanzipation 76% / émancipation 91% |
| co-determination | 1.77 | 4.30 | Mitbestimmung 87% / participation 34% |
| capacity to act | 2.16 | 2.76 | Handlungsfähigkeit 60% / capacité d'action 28% |
| freedom of choice | 4.20 | 2.03 | Wahlfreiheit 46% / liberté de choix 80% |
| decision-making power | 4.20 | 4.48 | Entscheidungsbefugnis 46% / pouvoir de décision 38% |
| **empowerment** | **5.98** | **6.40** | Stärkung 22% / habiliter 15% (also *Empowerment* loan, *autonomisation*) |

| German source → | EN | FR | Top rendering |
|---|---|---|---|
| Selbstbestimmung | 2.18 | 2.43 | self-determination 80% / autodétermination 76% |
| Entscheidungsfreiheit | 4.52 | 4.53 | freedom of choice 38% |
| Mitbestimmung | 4.95 | 4.10 | participation 29%, codecision 25%, co-determination 23% |
| Eigenverantwortung | 4.55 | 4.48 | **ownership 30%** / appropriation |
| Handlungsfähigkeit | 5.13 | 4.66 | ability to act 28% |
| Entscheidungsgewalt | 5.35 | 4.18 | decision-making power 22% (n = 80) |
| **Mündigkeit / mündig** | **6.81** | 5.36 | responsible 22%, mature 20%, informed, adult, grown-up… |
| Souveränität (added) | **1.30** | 1.28 | sovereignty 95% (n = 2,045) / souveraineté 95% |
| Autonomie (added) | 2.34 | 2.14 | autonomy 56%, paraphrase 40% (n = 1,500) / autonomie 59% |

- **Swiss replication** (business items, DE→FR document-level): *Souveränität* → *souveraineté* 98% (1.15 effective renderings); *digitale Souveränität* 95% (1.23); but *Selbstbestimmung* → *autodétermination* only 52% (*autonomie* 24%; 4.23); *Handlungsfähigkeit* 4.72 (no standard rendering in 51% of documents); *Mündigkeit* 4.72 (none in 46%); *Eigenverantwortung* 4.53; *Mitbestimmung* 4.49. `data/clean/swiss_alignment.csv`
- **English "agency":** 5,617 Europarl uses, ≥5,579 (99.3%) mean an EU body or agency work; ≤8 match capacity-sense patterns, of which ~2 are genuine ("human agency" in environmental causation). The English capacity sense is absent from EU political speech.
- **Ermächtigung ≠ empowerment (corrected 15 Dec):** when *Ermächtigung* appears it means legal authorisation. The English noun "empowerment" becomes *Ermächtigung* in 6 of 95 Europarl sentences, almost all legal or institutional ("an empowerment clause", "the empowerment of the President"); the verb "empowered (to)" becomes *ermächtigt* in 41 of 305, again as legal delegation. An earlier version of this line said "never"; that was wrong. In embeddings, cos(empowerment, Ermächtigung) = 0.64 vs cos(empowerment, autonomisation) = 0.91.
- **Mündigkeit has no home in English:** its nearest embedding neighbour is *Entscheidungsfreiheit* (0.87), not "emancipation" (0.70). In Europarl it attaches to consumers and citizens (*der mündige Verbraucher*).
- **What differs:** French maps the state rungs most cleanly (sovereignty 1.13, autonomy 1.21) but spreads *co-determination* over participation / cogestion / codécision. German maps co-determination cleanly (it is a German institution) but scatters choice and power words. English lacks a word for *Mündigkeit* and sends *Eigenverantwortung* to "ownership".
- Figures: **F12** (the German rungs as a rope that frays: one ribbon per English rendering, main text), **F7** (all source terms as bars, appendix), **F1**.

## 7. RQ6 · Do the ladder words spike on different kinds of events?: **Supported**

- **Wikipedia (de), weekly views:** *Selbstbestimmungsinitiative* article: median 23/week; vote week (to 25 Nov 2018) **3,621 (157×)**. *Selbstbestimmungsgesetz* article: median 228/week; week of the Bundestag vote (12 Apr 2024) **8,955 (39×)**; also 6,196 (week to 27 Aug 2023), 5,287 (entry into force, Nov 2024), 8,672 (week to 26 Oct 2025, trigger UNVERIFIED). *Informationelle Selbstbestimmung*: no large spikes (max 1,861 vs median 812), with yearly views falling from 54.5k (2021) to 11.8k (2026 YTD, −78%).
- German Wikipedia has **no article for bare *Selbstbestimmung*** (it redirects to *Autonomie*); *Entscheidungsfreiheit* redirects to *Freier Wille*; *Datensouveränität* to *Datenhoheit*.
- **Swiss parliament** (German-language speeches with *Selbstbestimmung*, n = 633, 1999–2026; rules hand-audited 19/20 on a fresh sample): personal/body/identity **300**, national/political **258**, data **48**, other 27. National dominates only in 2018 (83 of 98 speeches, the initiative debate); personal senses (disability, care, assisted dying, reproduction, sexual criminal law) dominate every other year.
- **Souveränität / digitale Souveränität** spike on geopolitics and tech: German Wikipedia *Digitale Souveränität* yearly views 731 (2015) → 7,093 (2020) → 3,568 (2023) → 8,196 (2026); Swiss parliament *Souveränität* items 30 (2024) → 71 (2025).
- **What differs:** the national sense is Swiss, the identity sense German (federal law), and the data sense German-constitutional (1983 census ruling). French *autodétermination* is mostly about peoples (Western Sahara, Timor in Europarl) and rarely personal.
- Figure: **F8**.

## 8. RQ6b · Trait vs machine: did "high agency" rise with "agentic AI", in the same community?: **Supported on HN; not in papers; absent in DE/FR**

- **HN comments:** "high agency" 3 (2018), 7 (2022), 10 (2023), 37 (2024), 103 (2025), **128 (2026)**; "agentic" 12 (2022), 98, 505, 4,807, **13,043**. Rate per 100k items: high agency 0.31 → 5.75 (×18); agentic 0.27 → 293 (×1,000). PELT changepoint for "high agency": May 2024.
- **Same community:** share of "high agency" comments that also contain "AI": 0% (2019–22), 10% (2023), 8% (2024), **41% (2025), 51% (2026)**. In a 30-comment sample (2024–26), all use the trait sense, roughly a third are résumés / "who's hiring" posts, and one applies the trait to an AI model ("a high agency model").
- **News (GDELT, EN):** flat, 3–7 per million articles 2017–2026 (4.1 in 2017, 7.3 in 2026). The trait's rise is specific to the online tech community.
- **Papers (EN):** 0.04 → 0.08 per 10k (2022 → 2026); trait-sense precision ~61%; a third are principal–agent finance ("high agency costs").
- **DE / FR papers:** untranslated "high agency": **0** works 2015–2026 in both languages. The trait sense has not been borrowed into German or French academic writing.
- Origins: Eric Weinstein (Tim Ferriss podcast, Jan 2016) is the commonly cited origin; George Mack's "High Agency" essay is dated variously early 2024 / 2025 (exact date UNVERIFIED).
- Figure: **F4b**.

## 9. RQ8 · Borrow or translate?: **Translate, mostly; no naturalisation trend yet**

- **German papers**, English loan share in the agent family (*agentic*, *AI agent* vs *agentisch*, *KI-Agent*, *agentische KI*): **17% (2025, n = 103), 26% (2026, n = 491)**. The calque *agentische KI* appears from 2026 (76 works). The loan share is rising, not falling.
- **French papers:** **22% (2025, n = 23), 21% (2026, n = 188)**; native *agentique* and *agents IA* dominate. *IA agentique* has 10 works in 2026.
- **Sovereign family:** native forms dominate in both languages (*digitale Souveränität* 200 vs *sovereign AI* 4 in German-language 2026 works; *souveraineté numérique* 133 vs 1 in French). *Souveräne KI* (6) and *IA souveraine* (4) are still rare: the European phrase is "digital sovereignty", not "sovereign AI".
- **Trait sense:** "high agency" is not borrowed at all (0).
- **Books (Ngram, to 2022):** German *Empowerment* (loan) peaked 2010 (1.79/M); the French loan *empowerment* peaked 2004 (0.41/M), when the native *autonomisation* took over.
- **Wikipedia:** German got a *KI-Agent* article the same day English got *Agentic AI* (7 Jan 2025); French *IA agentique* followed 14 months later (Mar 2026).
- **What differs:** French is not faster to naturalise than German for the agent terms (loan shares are similar and flat), contrary to the hypothesis that French terminology bodies would speed it up. Both prefer native forms from the start.
- Figure: F3 (right panel).

## 10. RQ9 · Do buzzwords have different life cycles by language?: **Mixed**

Ngram (3-year centred mean; peak year · 2022 level as % of peak):

| | EN | DE | FR |
|---|---|---|---|
| root word | sustainability 2022 · 100% | Nachhaltigkeit 2011 · 95% | (durabilité 2009 · 86%, polluted by "durability") |
| Brundtland phrase | sustainable development 2022 · 100% | nachhaltige Entwicklung **2003 · 48%** | développement durable **2009 · 47%** |
| sovereignty (plain) | 2017 · 97% | Souveränität 1994 · 50% | souveraineté 2000 · 54% |
| digital sovereignty | 2022 · 100% | 2022 · 100% | 2021 · 100% (raw 2022 = 79%) |
| greenwashing | 2022 · 100% | 2022 · 100% | 2022 · 100% (écoblanchiment 2022) |

- **Supported:** the Brundtland-era phrase has halved in German and French while English is still at its maximum; plain sovereignty shows the same continental-first peak.
- **Not supported:** German *Nachhaltigkeit* itself has not tired (−5%; the spec's preliminary "−20%" does not reproduce with case-insensitive smoothing; raw 2022 is −11%). "Origin language tires first" holds for the translated phrase, not the native root.
- **Too early:** digital sovereignty is at its maximum in all three languages in the book data, which ends in 2022. The 2023–26 data (OpenAlex, Swiss parliament, Wikipedia) shows it still rising everywhere. There is no peak yet, so no "-washing" phase is visible in the data, but the word "sovereignty-washing" is already in industry use (CISPE letter, Mar 2026, verified).
- *Nachhaltigkeit* in print through the 1800s at 2–5% of its 2011 peak; English and French sustainability terms ~0 before 1970. "Sustained yield" (the English rendering of *nachhaltiger Ertrag*) peaked 1986, the year before Brundtland.
- Figures: **F10**, F2.

## 11. Within-language ladders (§3b) and what surprised us

**Ladder mix (F11, share of rung mentions in papers):**

| | sovereignty share 2000 → 2025 → 2026 | biggest rung | notable shift |
|---|---|---|---|
| EN | 16% → 13% → 16% | self-government (~50%) | capacity rung (human agency + empowerment) 24% → 34% (2024) |
| DE | 14% → 12% → 17% | self-government (~60%) | capacity (*Handlungsfähigkeit*) 9% → 22% (2026) |
| FR | **35% → 34% → 41%** | self-government (32–45%) | capacity (*agentivité, pouvoir d'agir*) 1% → 15–19% |

French has always talked sovereignty (about one-third of ladder mentions, twice EN/DE); all three tilt toward the top rung in 2026.

**Swiss centre (parliament speeches, 1999–2026, by spoken language):** sovereignty = **27%** of ladder mentions in German-language speeches (German papers: 12–17%) and **39%** in French-language speeches (French papers: ~34%). Capacity rung: 10.8% (CH-DE, mostly *Handlungsfähigkeit*) vs 1.1% (CH-FR). Swiss German does not behave like Germany: it sits between German and French on the sovereignty rung. Both Swiss communities peak around 2010 (DE 40%, FR 46%) and again in 2025 (39% / 43%). Genre caveat: parliament vs papers. `data/clean/ladder_mix.csv` The French capacity rung grew from nothing, which is the arrival of "agency" in French via calque (*agentivité*) and the Québec translation of empowerment (*pouvoir d'agir*).

**Embedding map (F1):** ordering terms along the capacity → sovereignty direction recovers the hand-built ladder in English (Spearman ρ = 0.86, p = 0.003), partly in German (0.64, p = 0.06), not in French (0.41, p = 0.24). cos(agentic AI, human agency) = **0.59**; cos(KI-Agent, Handlungsfähigkeit) = 0.43. The machine sense is far from the human sense in all three languages. **Fallback check (hand placement, `f1_hand_placement.csv`):** we placed all 36 terms by hand on *scale* (individual → state) and *mode* (freedom-from → power-to), with a one-line rationale each. A leave-one-out linear readout from the embeddings recovers both hand axes (Spearman ρ = 0.90 for scale, 0.88 for mode; n = 36). PC2 tracks scale (ρ = −0.59), which supports F1's "institutional power ↔ individual emancipation" axis label; PC1 does not track mode (ρ = 0.21), consistent with PC1 being partly a genre axis.

**What surprised us (complications to the thesis):**
1. **Direction.** Europe started at "sovereign" and is arriving at "agentic". The US went the other way only in vendor marketing.
2. **Timing.** Agentic's AI takeover is a 2025 event in all three languages, not a 2023–24 one.
3. **The Europarl null.** English political speech has no "agency" in the human sense at all, so the paradox is mostly an Anglo-American academic and tech phenomenon.
4. **German *souverän* = "confident".** The adjective's everyday sense is personal poise, which complicates any "sovereignty-washing" story in German: *souveräne KI* will also read as "assured AI".
5. **The top rung defined by the bottom.** German-language papers ("*Digitale Souveränität ist gleichzusetzen mit Handlungsfähigkeit*") and the Swiss Federal Council's Nov 2025 report both define digital sovereignty as the *capacity to act*. The ladder folds.
6. **The prediction partly happened already.** "Sovereignty-washing" was used by 25 European cloud CEOs (via CISPE) against the Commission in March 2026, months before the Cloud and AI Development Act proposal (3 Jun 2026).
7. **Swiss parliament speaks sovereignty, not agents.** Seven agent-vocabulary items in all years combined.


## 11b. Beyond frequency: what the words imply (U1–U3)

*Added after review: the question is not only how often the words appear but how they are used: whose sovereignty, on whose behalf the agent acts, and who acts in the sentence.* Corpus: every sentence mentioning a tech-sovereignty term or an AI-agent term (with its preceding sentence as context) from OpenAlex abstracts (EN / DE / FR, sampled 2018–23 and 2024–26), Hacker News comments, Swiss Parliament speeches and business items (DE / FR), and US Federal Register documents (full text via GovInfo). 3,231 sovereignty and 2,410 AI-agent sentences after removing 694 psychology-sense "agentic" sentences. `data/clean/usage_sentences.csv`, `usage_coded.csv`, `usage_actor.csv`.

**Whose sovereignty? (U1)** Holder = explicit possessive form first ("European digital sovereignty", "*Souveränität der Schweiz*"), else the nearest holder word.

| Venue | n | state / nation | Europe / EU | organisation / customer | individual | community / Indigenous | unspecified | against US / Big Tech | framed as goal | framed as product |
|---|---|---|---|---|---|---|---|---|---|---|
| Swiss parliament · DE | 203 | **64%** | 3% | 2% | 0% | 0% | 30% | 7% | 44% | 4% |
| Swiss parliament · FR | 187 | **65%** | 3% | 2% | 2% | 0% | 28% | 6% | **57%** | 9% |
| Papers · DE | 445 | 9% | 8% | 6% | 9% | 0% | 68% | 2% | 18% | 3% |
| Papers · FR | 428 | 14% | **17%** | 2% | 3% | 3% | 61% | 7% | 40% | 1% |
| Papers · EN | 587 | 22% | 7% | 6% | 3% | 11% | 51% | 4% | 24% | 7% |
| Hacker News · EN | 1,355 | 18% | **20%** | **17%** | 7% | 1% | 37% | **31%** | 11% | 10% |
| US Federal Register | 26 | 4% | 0% | 0% | 0% | **92%** | 4% | 15% | 38% | 4% |

- Swiss parliament, in both languages, treats digital sovereignty as **the state's** and as **a policy goal** (44–57% of sentences carry goal language: *stärken*, *renforcer*, strategy).
- In **US federal text**, "data sovereignty" is almost entirely **Indigenous / tribal data sovereignty** (NIH tribal consultations, Native American programme policy). The European sense of the phrase is absent from US federal regulation.
- On **Hacker News** the holder is split between Europe, the state and **the customer** (17%; "your sovereign cloud"), and 31% of sentences define sovereignty **against US Big Tech** (hyperscalers, the CLOUD Act, Microsoft / AWS / Google). The sovereignty debate is staged in US tech forums, with the US as the counterpart.
- **French papers** name Europe as the holder more than any other venue (17%) and frame sovereignty as a goal 40% of the time; German papers mostly leave the holder unstated (68%) and sometimes make it the individual's (9%, digital competence: *digitale Souveränität* of teachers and learners).
- Over what? Data dominates everywhere (US federal 96%, papers EN/DE ~32–39%); Swiss French speeches stress infrastructure / cloud (22%) and security (17%).
- "Sovereignty-washing" or open scepticism is rare (≤2% of sentences in any venue).

**How is the agent framed? (U2)** Multi-label share of AI-agent sentences.

| Venue | n | acts on someone's behalf | acts autonomously | assists | is overseen / controlled | replaces people | risk / security | no framing (technical only) |
|---|---|---|---|---|---|---|---|---|
| Papers · DE | 254 | 2% | 12% | 11% | 7% | 5% | 4% | 68% |
| Papers · FR | 189 | 1% | 4% | 9% | **15%** | 3% | 10% | 65% |
| Papers · EN | 402 | 4% | 9% | 9% | **15%** | 1% | 5% | 65% |
| Hacker News · EN | 1,487 | 2% | 2% | 7% | 4% | 4% | 4% | **80%** |
| US Federal Register | 72 | **0%** | 12% | 14% | 6% | 1% | **58%** | 26% |

- **The principal–agent meaning is gone:** acting *on someone's behalf* (the original sense of "agent") appears in **at most 4%** of sentences in any venue. The industry's agent is framed as a capability, not as a representative.
- US regulators frame agents as a **security problem** (58%: NIST's RFI on AI-agent security, FDIC IT exams); papers in English and French frame them through **oversight** (15%); online talk mostly carries no framing at all (80%).
- Swiss parliament has only 6 AI-agent sentences in all its records (3 DE, 3 FR; 2024–26; about cybersecurity risk, recent agent incidents and affected professions).

**Who acts? (U3)** Dependency parse of each AI-agent sentence.

| Venue | n | AI is the actor | described | used / acted on | named only | actor share of clause mentions | a human appears at all |
|---|---|---|---|---|---|---|---|
| Papers · DE | 254 | 12% | 2% | 8% | 78% | **53%** | 10% |
| Papers · FR | 189 | 11% | 2% | 9% | 79% | **50%** | 6% |
| Papers · EN | 402 | 18% | 2% | 26% | 54% | 39% | 17% |
| Hacker News · EN | 1,487 | 24% | 4% | 32% | 40% | 40% | 21% |
| US Federal Register | 72 | 10% | 3% | 24% | 64% | 27% | 21% |

- When the AI agent appears in a clause, it is the grammatical actor in **half** of German and French paper sentences, against about 40% in English papers and online and 27% in US federal text, where it is mostly the object of security measures.
- **Humans are mostly absent:** a user, worker, developer or other person appears in only **6–21%** of sentences about agents. Where both appear in a clause online, the AI is the sole actor in 22% and the human in 18% (both act: 20%; n = 176).
- Most paper mentions name the agent only in a title or list (54–79%): in academic writing the agent is still a topic more than an actor.
- An earlier version of this analysis showed English papers moving from 22% to 36% "AI as actor" between 2018–23 and 2024–26; that trend disappeared once psychology-sense "agentic" sentences were removed (37% → 40%), so it is not reported as a finding.

**Audits** (`data/clean/sense_samples/usage_audit_summary.csv`): sovereignty holder 43/56 agreement on the first pass (implicit-state and Indigenous-context errors fixed afterwards); agent framing ~85% label precision; agent grammatical role 35/50 first pass, 26/30 (87%) on a fresh sample after fixes; **agent principal ("on whose behalf") only 8/18 correct, so it is not reported**, and the delegation framing (explicit "on behalf of / for you / *im Auftrag* / *pour le compte de*") is used instead. Caveats: dictionaries can miss implicit holders; US Federal Register n is small (26 sovereignty, 72 agent sentences); HN is English-only and US-centred; papers are sampled (≤200 per language × family × period).

## 11c. Crypto sovereignty, and the compass (F13)

**Question (Brandon):** is English tech-sovereignty also a crypto idea (*The Sovereign Individual*, 1997; self-sovereign identity; "not your keys, not your coins"), not only an AI/state one? `scripts/pull_crypto.py` → `data/clean/crypto_sov.csv`.

| HN comments per year | 2016 | 2018 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026* |
|---|---|---|---|---|---|---|---|---|---|
| "self-sovereign" | 6 | 58 | 64 | 84 | 142 | 72 | 36 | 70 | 68 |
| "sovereign individual" | 5 | 2 | 15 | 28 | 21 | 5 | 6 | 8 | 7 |
| sovereignty AND crypto/bitcoin/blockchain | 14 | 35 | 34 | 92 | 97 | 41 | 25 | 40 | 50 |
| sovereign AI / cloud, digital / data sovereignty | 15 | 14 | 49 | 59 | 76 | 67 | 102 | 394 | 821 |

\*2026 to 15 Dec. The AND row can overlap the first two.

- **On HN the crypto vocabulary came first.** Crypto-style phrases ("self-sovereign" + "sovereign individual") led the AI/state family every year 2017–2022 and were still slightly ahead in 2023 (77 vs 67). The AI/state family took over in 2024 (102 vs 42) and the gap is now 11 to 1. The crypto peak (2021–22) coincides with the 2021 crypto boom and its aftermath.
- **In papers the crypto strand is real but small.** "Self-sovereign identity" grew from 17 papers (2018) to 392 (2026); sovereignty + blockchain/bitcoin/crypto from 21 to 660. The AI/cloud/digital/data family went from 64 to 6,320. "Sovereign individual" is in 7–29 papers a year (we did not check how many cite the book).
- **The vocabularies run in parallel; they don't mix.** Among the 1,355 HN sentences with an AI/cloud/digital/data sovereignty phrase, only 3.5% (2018–23) and 1.7% (2024–26) mention crypto, blockchain, keys, wallets or "self-sovereign". So crypto did not shape what "digital sovereignty" means. It held the **individual** pole of tech sovereignty on HN until the state pole took over.
- **The holder shift fits that story.** Among HN sentences with a named holder, the private share (a person, firm or customer rather than a state, the EU or a community) fell from **61% (2018–23, n = 169, 95% CI 53–68%) to 33% (2024–26, n = 686, 30–37%)**. This coincides with the handover; it does not show that one caused the other.

**The compass (F13)** puts each venue on the two dichotomies Brandon liked: whose sovereignty (private ↔ collective holder, x) and who acts (AI agent as grammatical subject ↔ used / acted on, y). Different sentences feed each axis (sovereignty sentences for x, agent sentences for y), so a point is a profile of a venue, not of one sentence. 2024–26, with 95% Wilson intervals:

| Venue | Private holder share (n) | Agent is subject (n clauses) |
|---|---|---|
| Papers DE | **49%** [38–60] (76) | 54% [41–66] (56) |
| Papers FR | 14% [9–23] (97) | 50% [35–65] (40) |
| Papers EN | 18% [12–26] (118) | 40% [32–49] (127) |
| Hacker News | 33% [30–37] (686) | 42% [37–46] (461) |
| US Federal Register | 0% [0–18] (17) | 27% [14–46] (26) |
| Swiss Parliament DE / FR | 4% / 5% (115 / 117) | n/a (no codable agent clauses) |

- The x-axis separates venues clearly: German papers give sovereignty to persons and organisations far more than any other venue (8 read out of 37 such sentences: data sovereignty that "stays with the users", patients and practitioners, firms, universities and libraries); governance texts almost never do.
- The y-axis does not: most intervals overlap, so "who acts" differs less between venues than the point estimates suggest. Only the US Federal Register (27%) is clearly lower than German papers.

## 11d. Check on our own lens: the non-AI senses (F14)

**Why:** the study was framed by the AI question ("agentic → sovereign"), and three choices narrowed it toward AI: (1) the term families were AI and tech compounds; (2) the usage corpora (U1–U3, F13) code only tech-sovereignty and AI-agent sentences; (3) the main social source, Hacker News, is a tech venue. This section measures everything else the two words do. Scripts: `pull_broad_senses.py` (OpenAlex, 2010–2026), `pull_ngram_senses.py` (Google Books, 1950–2022), `pull_controls.py` (control words). Compound counts overlap (e.g. "AI agent" / "AI agents"), so domain sums are upper bounds.

**Books, 1950–2022 (before ChatGPT; per million n-grams in 2022):**
- **Sovereignty is mostly about states, money and land.** In 2022: state 0.50, national 0.45, popular 0.43, sovereign debt 0.44, *souveraineté nationale* 0.86, *Volkssouveränität* 0.60. Data sovereignty was 0.09 and digital sovereignty 0.06.
- **The sector template came from food.** "Food sovereignty" (usually credited to La Vía Campesina, 1996; the exact origin is contested, Edelman 2013) reached 0.34 in English and 0.32 in French books by 2022: 3.6× data sovereignty and 5.7× digital sovereignty in English, 3.3× *souveraineté numérique* in French. Indigenous (0.08) and energy sovereignty (0.01) took off around 2013; the data and digital compounds around 2017–19 (F14 ticks).
- **"Strategic autonomy" is the EU's other word:** English 0.038 → 0.131 and French 0.024 → 0.080 between 2019 and 2022 (×3.4 each).
- **Machine agents are a revival:** "intelligent agents", "software agents" and "autonomous agents" peaked in 2003, the multi-agent-systems era.
- **Human agency grew by itself:** "sense of agency" 0.013 (1990) → 0.33 (2022); *Selbstwirksamkeit* (self-efficacy) 0.01 → 2.05; *agentivité* and *Handlungsmacht* rising; "bodily autonomy" 0.019 (2015) → 0.085 (2022). "Agentic" itself went 0.002 (1970) → 0.35 (2022) in books, all before the AI sense.

**Papers, per 10k English-language papers:**

| | 2018 | 2022 | 2024 | 2025 | 2026* |
|---|---|---|---|---|---|
| "sovereignty" (exact) | 8.7 | 8.5 | 10.5 | 16.4 | 23.3 |
| resilience | 33 | 50 | 97 | 179 | 175 |
| autonomy | 24 | 25 | 33 | 54 | 66 |
| dependency | 22 | 22 | 25 | 35 | 48 |
| independence | 31 | 33 | 40 | 49 | 57 |
| security | 129 | 148 | 203 | 239 | 207 |
| **democracy** (control) | 25 | 20 | 21 | 22 | **18** |
| agency | 50 | 48 | 54 | 70 | 85 |

- **Not a corpus artefact in English:** *democracy* fell while the dependence words rose. Some of the rise in *autonomy* and *dependency* will be AI and software uses ("autonomous agents", "software dependency"); we did not sample to split them.
- **German 2026 is inflated:** every German control word rose ×1.6–1.9 in 2026 (*Demokratie* 43 → 72), so German 2026 rates are only comparable with each other. French 2026 looks clean (*démocratie* 50 → 44).
- **What drove the rise in English "sovereign(ty)"** (root 13.1 → 36.8 per 10k, 2022 → 2026): the named compounds explain about 10.8 of the 23.7 points. Of those, data/digital + tech/AI give 5.9 (data sovereignty ×9.6, digital ×8.3, technological ×9.2, sovereign AI 0.003 → 0.84). The rest is strategic autonomy (×5.9), state/national (×1.7–2.0), finance (monetary ×4.6), Indigenous (×2.1), energy (×4.7), health (×7.8, from a tiny base) and food (×1.5). More than half the rise is in uses outside our compound list (plain "sovereignty", other "sovereign ___"). **So AI/tech is the largest single strand of the 2025–26 sovereignty wave, but about a quarter of it, not the whole.**
- **Data/digital + tech/AI share of all named sovereignty compounds:** EN 1% (2016) → 12% (2022) → 41% (2026); FR 6% → 18% → 39%; DE 24% → 57% → 79% (German had digital sovereignty early; 2026 inflated).
- **Agency:** human-agency compounds also grew 2022 → 2026 (human agency ×4.1, moral ×3.9, student ×5.0, collective ×3.3, bodily autonomy ×3.6), but machine compounds grew faster (AI agents ×37, "agentic" ×26). Summed counts: English human 1,774 → 11,635 and machine 317 → 41,845 (2016 → 2026, upper bounds). Part of the human-agency growth is probably inside AI papers ("human agency" versus AI); not yet sampled.

**What this changes in the argument:** the post should not say the sovereignty wave *is* about AI. It is a wider vocabulary of dependence (pandemic supply chains, energy after 2022, strategic autonomy, tariffs) that AI joined late and now leads. The European "sovereign first" finding (§3–4) still holds, but its roots are food, energy and strategic-autonomy talk as much as data. Likewise "agency": the human sense was growing on its own, and the AI sense overtook it only in 2025.

## 11e. Public search: Google Trends (T1)

Trends values are 0–100 **within one request**, so only terms pulled together are compared. Yearly means of monthly values, December 2026 dropped (partial); values below 1 set to 0.5. `scripts/pull_trends.py`, `data/clean/trends.csv`.

| Region (one request each) | agent terms, 2026 | sovereignty terms, 2026 | ratio |
|---|---|---|---|
| United States: AI agent + agentic AI vs sovereign AI + digital sovereignty | 75.5 | 2.6 | agents ×29 |
| Worldwide: same terms | 77.7 | 3.0 | agents ×26 |
| France: agent IA + IA agentique vs souveraineté numérique + IA souveraine | 75.6 | 8.9 | agents ×8.5 |
| Switzerland: KI-Agent + agent IA vs digitale Souveränität + souveraineté numérique | 27.0 | 10.9 | agents ×2.5 |
| **Germany: KI-Agent + agentische KI vs digitale Souveränität + souveräne KI** | 17.8 | **26.4** | **sovereignty ×1.5** |

- **Germany is the exception in public search, as in papers.** *Digitale Souveränität* led *KI-Agent* in German searches in 2024 and 2025 (11.8 vs 1.0 in 2025) and still leads in 2026, though the gap is closing. In the other four regions agents led clearly from 2025 (in 2024 both sides were near the floor).
- **"Sovereign AI" is a small public term.** In the US it averages 1.9 against 56.9 for "AI agent" (2026). In a separate US request it outsearches "sovereign cloud" (55 vs 20) and "sovereign individual" (9.7), and "self-sovereign identity" is at the floor (1.0).
- **Outside AI, the most-searched sovereignty worldwide is the "sovereign citizen" movement** (a US pseudo-legal movement): 39.6 in 2026, against sovereign debt 34.7, digital sovereignty 24.4, food sovereignty 21.0 and energy sovereignty 9.0. Digital sovereignty passed food sovereignty only in 2025. For the public, the *individual* pole of sovereignty is the sovereign-citizen movement more than crypto.
- **The plain words peak on geopolitics, not AI.** German *Souveränität* peaked in Feb–Mar 2022 (100 and 97, the months of Russia's full-scale invasion of Ukraine) and was nearly as high again in Feb–Apr 2026. French *souveraineté* peaks every October (2021–2024; cause not checked).
- **The human-agency echo:** worldwide searches for "human agency" rose from 2.0–2.6 (2018–24) to 12.7 (2026), in the same request where "agentic AI" went from 0 to 65. US searches for "high agency" rose from 1.0 to 6.7 over the same years. Both coincide with the agent wave (consistent with RQ6b).
- **Caveats:** Trends is a relative, sampled index; low values sit near Google's floor; "agency" and *Selbstbestimmung* are ambiguous plain words; *Energiesouveränität* and *Ernährungssouveränität* are at zero in German searches.

## 11f. X (via Grok): what it can and cannot support

**What came back:** 28 posts across 4 families × 3 languages, but 17 of them from a single day (15 Dec 2026) and 8 from 18 Dec 2023 – 1 Jan 2024; all 1,296 monthly volume cells are NA. Grok's X search returns at most 10 posts per query and no counts.

**Verification** (`social/x/x_verification.csv`): every post ID decodes (X snowflake timestamp) to the date Grok gave; all 28 URLs resolve through X's public oEmbed endpoint; 26 texts match. One post's text and coding belong to a different post (the real post is about a crypto project), so it is dropped; one long post is truncated in the embed, so the quoted part could not be checked and it is set aside.

**What it supports (illustration, not measurement):**
- **Tech sovereignty on X is defined against US Big Tech:** 8 of 10 sovereign-tech posts name the US or Big Tech as the counterpart, and 8 of 10 give sovereignty to a state or the EU. This is the same picture as Swiss parliament and the German/French papers (U1). Examples: netzpolitik.org on the federal government standardising on Apple devices "contrary to the stated goal" of digital sovereignty (Dec 2023); Golem on Windows applications slowing the move to Linux (Dec 2026).
- **Sovereignty as a customer product:** a Zeta Global / Palantir partnership post (Dec 2026) sells "Customer Data and AI Sovereignty" and "Sovereign AI Models Built on First-Party Data", the organisation/customer holder from HN (U1) in corporate form.
- **The crypto/individual pole is alive, separately:** 3 of 6 sovereign-individual posts are crypto (a German Bitcoin explainer: Bitcoin "teaches you to be *selbstsouverän*"; a meme-coin "Sovereign Individual Movement"). None of the 10 sovereign-tech posts mention crypto, which matches HN (2–4%).
- **"High agency" is a personal trait, also untranslated in German posts** ("high-agency Karriere"), and one English post uses it to cope with the pace of AI releases.
- **Second pass (dated windows, Top mode):** Grok's package carried only 9 posts in full (the per-language CSVs were not attached). The 8 identifiable ones are all verified (ID timestamp, oEmbed text, exact quote; `social/x/x2_verification.csv`). They give a quotable arc from **2019 Paris to 2025 Redmond**: Bruno Le Maire, then French economy minister (Jan 2019): *"La souveraineté numérique est vitale pour notre pays"*; France's national digital council in *Le Monde* (Aug 2019): limits on the tech giants "to protect the activities the state performs"; Nextcloud (Oct 2019): "Digital Sovereignty isn't the 'freedom' to choose who controls your data (choices: Microsoft, Google, Apple and maybe 2 more). Digital Sovereignty is being in control yourself"; Francesca Bria (Nov 2019): "Europe needs to reconquer its digital sovereignty and take back democratic control of data"; then Satya Nadella (Jun 2025): "With Microsoft Sovereign Cloud, we're committed to offering the most comprehensive set of sovereignty solutions for customers". Over six years the word went from a person "in control yourself" and "democratic control" to a product line sold by one of the firms it was defined against.
- **Full second-pass files (`social/x/x2_{en,de,fr}.csv`, 32 posts, all verified; `social/x/x2_verification_all.csv`):** many windows were thin (DE and FR mostly 2019 and 2024 only). Of 18 sovereign-tech posts, 9 name the US or Big Tech as the counterpart. **France 2019:** all 4 give sovereignty to the state, from ministers (Le Maire, Mahjoubi), the national digital council and a recap of Macron at VivaTech. **English:** the individual holders in 2019 are not crypto (Nextcloud; Bria's city manifesto on "citizens' digital rights"), but **from 2023 every post giving digital sovereignty to an individual is crypto/web3 marketing (4 of 4)**, while 2025–26 adds customers (Microsoft Sovereign Cloud; an enterprise "Sovereign AI" vendor) and states (a UK MP: "To deliver greater digital sovereignty the U.K. needs to back more homegrown tech", Dec 2026). The European Council President's account (Charles Michel, Feb 2021): "Digital sovereignty is key to achieving European strategic autonomy". The non-AI senses appear too: "national sovereignty" against "globalization" (2019), a sovereign citizen serving bogus legal notices on hospital staff (2021), Indigenous food sovereignty (2019). n is tiny and Top mode favours popular posts: illustration, not measurement.
- **Shares, timing and take-off months cannot be read from this sample.** A second Grok pass with dated windows would be needed (prompt: `social/GROK_PROMPT_v2.md`).

**Quoting:** quote institutional accounts (media, companies, governments) by name; posts by private individuals should be paraphrased or anonymised.

## 11g. Agency and agentic: recent change and rate of semantic change by language (F15–F17)

Added 15 Dec after the refocus. Scripts: `pull_agency_samples.py` (OpenAlex samples and counts), `analysis_drift.py` (embeddings), `build_europarl_quads.py` + `analysis_europarl.py::main_en4` (Italian), `pull_trends.py` (cross-country payloads).

**1. The handover, by quarter (English, 60 sampled papers a quarter).** AI share of "agentic": 0% (2022Q1), 26% (2024Q3), 49% (2024Q4), **70% (2025Q1)**, 91% (2025Q4), 98% (2026Q4). The biggest move took two quarters. The word also narrowed: mean distance of sentences to their period centroid fell from 0.43 (2024) to 0.35–0.38 (2026), i.e. one meaning crowded out the others.

**2. Three ways to arrive (F17).** Position on a human ↔ machine meaning axis (0 = psychology sense of "agentic", 1 = how papers write about AI agents; multilingual embeddings; yearly means):

| | 2016 | 2022 | 2024 | 2025 | 2026 | papers using the word (2022 / 2024 / 2025 / 2026) |
|---|---|---|---|---|---|---|
| EN *agentic* | 0.28 | 0.30 | 0.45 | 0.82 | 0.91 | 765 / 1,302 / 5,872 / 31,697 |
| FR *agentique* | | | 0.34 (n=17) | 0.81 (n=17) | 0.78 | 6 / 15 / 14 / 98 |
| DE *agentisch* | | | | 0.73 (n=17) | 0.86 | 1 / 0 / 17 / 145 |
| IT *agentico* | | | | | 0.79 | 0 / 0 / 6 / 40 |

- **English drifted:** a gradual move over three years, through a long mixed period.
- **French flipped:** *agentique* had a small pre-AI life (education research on learner "engagement agentique", psychology, gender and leadership studies) and jumped in one year (0.34 → 0.81).
- **German and Italian imported:** the words barely existed before 2025 and arrived already in the machine sense. In 2026 German and French sentences sit close to English ones (cosine of centroids 0.90 and 0.92).

**3. Public search imported the English word (Google Trends, weekly 2022–26, 4-week smoothing).** "Agentic AI" reached half its own peak in Nov 2025 in the US, France, Italy and Switzerland, and in **Mar 2026 in Germany** (four months later). Sep–Nov 2026, loanword vs local word in the same request: Germany "agentic AI" 17.2 vs *agentische KI* 0.3 (≈57×); Italy 34.3 vs *IA agentica* 0.9 (≈38×); **France 8.6 vs *IA agentique* 5.0 (≈1.7×)**. France is the only one of the four that searches its own word.

**4. The backflow: human agency written against AI (F16).** Share of papers using the human-agency words that also mention AI (exact phrases; `agency_counts.csv`):

| | 2016 | 2022 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| EN human / sense of / personal / individual agency | 0.2% (2 of 1,211) | 3.9% | 9.7% | 22.5% | **38.1% (2,795 of 7,336)** |
| DE *Handlungsfähigkeit* | 0% | 1.3% | 2.2% | 6.6% | 9.1% (60 of 662) |
| FR *agentivité*, *pouvoir d'agir* | 0% | 0% | 1.0% | 1.9% | 3.7% (16 of 432) |

Spot check: 30 of 40 sampled 2026 English titles name AI or a related technology outright; the rest discuss it in the abstract. Italian (*agentività*, 3–19 papers a year) is excluded: Italian "ai" is also a preposition, so the AI filter over-matches. In the embedding measure only English "human agency" moved toward the machine pole (0.29 in 2016, 0.33 in 2025, **0.44 in 2026**); *Handlungsfähigkeit* (0.29 → 0.35) and *agentivité* (0.30 → 0.35) barely moved.

**5. The translation fan from English (F15; Europarl EN–FR–DE–IT, 15,633 sentence sets).** Effective renderings FR / DE / IT: sovereignty 1.13 / 1.59 / 1.16; self-determination 1.78 / 1.31 / 1.30; autonomy 1.18 / 2.37 / 1.26; emancipation 1.49 / 2.28 / 1.20; freedom of choice 2.03 / 4.18 / 2.30; capacity to act 2.77 / 2.20 / 4.48; co-determination 4.32 / 1.83 / 3.69; decision-making power 4.49 / 4.28 / 2.89; **empowerment 6.42 / 6.07 / 4.77** (top rendering only 16% / 21% / 26%). German keeps co-determination clean (*Mitbestimmung* 85%) because it is a German institution; French and Italian split it three ways.

**6. The EU's own AI law splits "human agency" (verified 15 Dec, AI Act Service Desk, recital 27 in DE/FR/IT).** The first of the 2019 HLEG principles, "human agency and oversight", reads *menschliches Handeln und menschliche Aufsicht* (DE, "human acting"), *action humaine et contrôle humain* (FR, "human action") and *intervento e sorveglianza umani* (IT, "human intervention"). All three render a capacity as an act. Sources: https://ai-act-service-desk.ec.europa.eu/de/ai-act/recital-27, …/fr/…, …/it/… (EUR-Lex itself refused automated access).

**Caveats.** The human pole is built from 2010–19 psychology-sense "agentic" sentences, which overlap with the English 2016–19 baseline, so English starts near 0.25 rather than 0; read positions as relative. German, French and Italian adjective samples are small (n = 17–147 a year) and only exist from 2024–25. The rule labeller is audited for EN/DE/FR (§13–14), not for Italian. Trends values are relative within one request.

## 11h. Lucas and Matthias rounds: agency in translation, German holders, drift map, search by country (16 Dec)

**Human-sense "agency" in translation (TED2020 + News-Commentary v16, OPUS; organisation senses removed; `analysis_opus_agency.py`).** German n = 64, French 52, Italian 33.

| | rephrased / dropped | power / control | capacity to act | acting | self-determination | *agentivité* / *agentività* |
|---|---|---|---|---|---|---|
| German | 44% | 9% | 13% (*Handlungsfähigkeit*) | 16% | 11% | – |
| French | 38% | 38% (*pouvoir*, *contrôle*) | 12% (*pouvoir d'agir*) | 8% | – | **0** |
| Italian | 42% | 21% (*potere*, *controllo*) | 0% | 27% (*agire*, *protagonisti*) | – | **0** |

Example: "We have agency" → *Wir sind selbstbewusst* (DE, "we are self-confident"), *Nous avons la capacité d'agir* (FR), *Abbiamo voglia di fare* (IT, "we feel like doing things"). An economics op-ed's "agency problems" becomes "délégation de pouvoir" in French.

**Whose agency each German word names (`analysis_holders.py`; German side of Europarl, Swiss Parliament business texts).** Share of sentences naming each holder (multi-label), EU / Swiss: *Selbstbestimmung* nation/state 57% / 42%, person 30% / 54%; *Entscheidungsfreiheit* person 48% / 23%, nation/state 27% / 47%; *Entscheidungsgewalt* nation/state 59%, EU 48% (Swiss n = 4, not read); *Mündigkeit* person 73% / 70%; *Handlungsfähigkeit* EU 64% / nation 58%. **Local community at most 15% for any word in either parliament.**

**PCA drift map (F18).** Sentence embeddings (multilingual MPNet) of every sentence using the adjective, 2-D PCA fitted on all sentences plus AI-agent reference sentences (PC1 9% and PC2 4% of variance; embeddings are high-dimensional, so the share is low by construction). English yearly averages sit with the psychology sense through 2023, move in 2024 and reach the AI-agent cloud in 2025–26; German, French and Italian 2026 averages sit next to English 2025–26.

**Search by country (F19, Google Trends weekly, one shared scale via the common US series).** Half-peak of "agentic AI": Nov 2025 in the US, France, Italy and Switzerland; Mar 2026 in Germany. Loanword vs local word, Sep–Nov 2026: Germany and Italy more than 30 to 1 (exact ratios unstable near Google's floor: 38–75); France *IA agentique* about 60% of the loanword.

**Cultural lag (F22; `pull_lag.py`, `fig_lag.py`; quarterly sums, each series scaled to its own peak).** First signal (5% of peak) → half of peak: Hacker News 2024 Q4 → 2026 Q1; GDELT English news 2024 Q4 → 2025 Q4; US Google searches 2025 Q1 → 2025 Q4; papers (all fields) 2024 Q4 → 2026 Q1; computer-science papers 2025 Q1 → 2026 Q1; English Wikipedia ("AI agent") 2025 Q4 → 2026 Q1. Other languages: searches in France, Italy and Switzerland 2025 Q1 → 2025 Q4, Germany → 2026 Q1; German papers (*agentisch*) 2025 Q1 → 2026 Q3; French Wikipedia 2026 Q1 → Q2; German Wikipedia (*KI-Agent*) already at half-peak in 2025 Q1. At a 2% threshold Hacker News shows a faint first signal in 2024 Q2, after Andrew Ng's March 2024 talk, but on a handful of posts. **Reading: no long tech-to-mainstream lag in English; the lag sits between languages, in research and reference more than in search.** Dropped: US Federal Register (its search matches "agent" and "agency" too); The Guardian (test API key refused); GDELT German/French/Italian (HTTP 429).

**Verified moments.** AutoGPT 30 Mar 2023; Andrew Ng, "agentic workflows", Sequoia AI Ascent, 20 Mar 2024; Gartner names agentic AI the top trend for 2025, 21 Oct 2024; Anthropic computer use, Oct 2024; OpenAI Operator, 23 Jan 2025. Macron's "start-up nation" (VivaTech, 15 Jun 2017) popularised a phrase coined earlier (*Start-up Nation*, 2009, about Israel).

## 11i. Hypothesis tests, draft v2 (16 Dec; `pull_hypotheses.py`, `fig_tests.py`, Trends controls)

**T1, "agency" drifting toward machines (H1).** English papers with machine-agency phrases (machine / AI / artificial / algorithmic / technological agency, agency of AI, of machines, of algorithms) as a share of human-plus-machine agency phrases: 1.7% (2016), 2.7% (2022), 3.1% (2024), 5.7% (2025), **9.5% (2026)**.

**T2, the one-way mirror (H2; F23).** Among papers using AI-agent phrases (715 in 2022 → 38,387 in 2026), the share also mentioning: an explicit principal ("on behalf of") 0.3–1.0%; human agency 0.2–0.6%; "loss of agency" and similar 0% every year; **human oversight / "in the loop" 1.1% (2022) → 5.2% (2026)**; sovereignty 0.3% → 1.8%. Mirror: 38% of English human-agency papers mention AI (§11g).

**T3, sovereignty by author country (H3; F24).** Papers with tech-sovereignty phrases ÷ papers with AI-agent phrases, all languages: 2022 / 2026: Germany 1.25 / 0.19, Netherlands 0.55 / 0.22, France 0.44 / 0.24, UK 0.43 / 0.13, Italy 0.43 / 0.22, Switzerland 0.33 / 0.14, US 0.20 / 0.06, China 0.17 / 0.05. Every European country above the US every year (1.7–6×); every ratio fell with the agent wave.

**T4, word-specific vs general lag (H4).** Google Trends (weekly, 4-week mean, shared US series): "ChatGPT" reached 10% of its peak on 25 Dec 2022 (US), 15 Jan 2023 (DE, FR, CH), 26 Mar 2023 (IT); "generative AI" 23 Apr – 11 Jun 2023 across all five; "agentic AI" half-peak Nov 2025 (US, FR, IT, CH) vs Mar 2026 (DE). Local term ÷ loanword, Sep–Nov 2026: generative AI DE 0.29, FR 0.91, IT 0.19; agentic AI DE ≈0.02, FR ≈0.6, IT ≈0.03 (local terms near Google's floor). Papers, 2026, local vs loan: generative AI DE 88% local, FR 74%, IT 42%; agentic AI DE 78% local (*KI-Agent*, *agentische KI*), FR 72%, IT 18%. **Reading: no general techno-cultural lag; the delay and the loanword are specific to "agentic" in German and Italian search, while German academia translates.**

**T5, Lucas: France and agency (H5).** Papers using *pouvoir d'agir*, *agentivité* or *capacité d'agir* per 10k French-language papers, 2016–26, by author country: France 12.8, Belgium 14.3, Switzerland 17.2, **Canada (Québec) 41.9**. Titles show the empowerment sense (*développement du pouvoir d'agir*, neighbourhoods, social work).

**T6, Matthias, community holders across languages (H6).** Sentences with *pouvoir d'agir* (503 from 383 sampled French abstracts): person 33%, local community 9%, nation or state 2%. German words in parliament: local community ≤15% (§11h). Same cue-word method; papers vs parliament genres differ.

## 12. Not done / partial

- **GDELT news series:** blocked by HTTP 429 from the shared egress IP for ~90 minutes, then only the three English family series came through before the session ended. Missing: German / French / Swiss news slices, news rung shares (F11 news panels), headline collocations (F5 news panel) and monthly news lead–lag (F6). The puller (`pull_gdelt.py`) resumes from cache. BigQuery (the spec's fallback) needs a GCP project, which only Brandon can decide.
- **RQ7 / F9 (grammatical agency in headlines):** skipped. It depended on GDELT multilingual headlines; EN-only HN titles would not answer the cross-language question.
- **arXiv cross-check:** API returned internal errors; OpenAlex covers CS preprints.
- **Wikipedia (fr / en / it):** MediaWiki title resolution was throttled, so non-German titles were fetched as exact titles without redirect-following; *Agentivité* and *Sovranità digitale* returned no pageviews.
- **Italian:** only via Swiss business items (alignment DE→IT computed in `swiss_alignment.csv`, not discussed).
- **Social layer (X):** first Grok pass gave 28 posts and no volumes (§11f), enough for illustrations only. A dated second pass (`social/GROK_PROMPT_v2.md`) would allow shares by year. Google Trends is done (§11e).
- **LLM-assisted sense classification:** done as rules plus hand audits by the analyst (samples saved), not a separate model pass.

## 13. Verification of anecdotes (§9) and events (§7)

Full table with URLs: `data/clean/verification_notes.md`. Status summary:

| Anecdote | Status |
|---|---|
| 0. "Food sovereignty" coined by La Vía Campesina, 1996 (added) | VERIFIED as the usual attribution (NGO forum at the FAO World Food Summit, Rome, and the Tlaxcala conference, 1996); origin contested (Edelman 2013, https://www.iss.nl/sites/corporate/files/72_Edelman_2013.pdf) |
| 1. Carlowitz 1713 → sustained yield → Brundtland 1987 | VERIFIED (FAO / Unasylva, Grober WZB 2007). "Re-import into German as greenwashing": the data shows the Brundtland calque fading, not the root word |
| 2. "Liberal" transatlantic split, FDR 1930s | VERIFIED (US meaning shifted 1920s–30s; FDR claimed the label; Schlesinger 1956) |
| 3. Robot / *robota* / R.U.R. | VERIFIED (1920; word suggested by Josef Čapek; *robota* = forced labour) |
| 4. Informationelle Selbstbestimmung vs "right to be let alone" | VERIFIED (BVerfG 15 Dec 1983, BVerfGE 65, 1; Warren & Brandeis, HLR 15 Dec 1890, phrase from Cooley 1879) |
| 5. Kant 1784 *Unmündigkeit* translations | VERIFIED ("immaturity" Schmidt; "minority" Gregor; "tutelage" older translations) |
| 6. Agent etymology | VERIFIED via Etymonline (*agere*; "one who acts" late 15c; "deputy" 1590s); sociological "agency" first date UNVERIFIED |
| 7. Bandura 2001 / Milgram "agentic state" 1974 | VERIFIED (Annu Rev Psychol 52:1–26; Milgram's agentic state = seeing oneself as the instrument of an authority). Bandura also names **proxy agency**: relying on others to act on one's behalf |
| 7b. "High agency" meme | PARTLY VERIFIED (Weinstein 2016; Mack essay date conflicting) |
| 8. *Souverain* = supreme / *remède souverain* | VERIFIED (Académie 5e éd.: "efficace, infaillible"); Bodin 1576 work/date verified |
| 9. Swiss Selbstbestimmungsinitiative titles | VERIFIED (FR "initiative pour l'autodétermination", IT "Iniziativa per l'autodeterminazione"; 66.2% No) |

Events verified: Huang "sovereign AI" (12 Feb 2024), Ng agentic workflows (Sequoia AI Ascent, 20 Mar 2024), Gaia-X (29 Oct 2019), German SBGG (12 Apr / 1 Nov 2024), AI Act in force (1 Aug 2024), OpenAI for Countries (7 May 2025), AI Continent Action Plan (9 Apr 2025), EuroStack (Bertelsmann, Feb 2025), Mistral "Sovereign AI" / Mistral Compute, Swiss e-ID vote (28 Sep 2025, 50.39% yes), Swiss digital-sovereignty report (Nov 2025), NIST AI Agent Standards Initiative (17 Feb 2026), White House AI Exports Program at the India AI Impact Summit (Feb 2026), CISPE "sovereignty washing" (Mar 2026), EU Cloud and AI Development Act (3 Jun 2026). UNVERIFIED: Bellanger 2014 (not found by search), DeepSeek-R1 exact date, "greenwashing" coined by Westerveld 1986, Schrems II exact day (year verified), the Oct 2025 SBGG pageview spike trigger, the "agency will be abundant" reel (private).

## 14. Precision per term per source

`data/clean/precision_summary.csv`. HN "agentic", "sovereign AI", "high agency": 30/30 each in the intended sense. OpenAlex DE *digitale Souveränität*, FR *souveraineté numérique*, DE *KI-Agenten*: 30/30. OpenAlex EN "high agency": ~61% trait sense. OpenAlex "sovereign AI": right sense, but 188 of 1,053 works in 2026 (18%) are one self-published serial record set, and only 366 are typed "article". Swiss *Selbstbestimmung* senses: 95% on the final audit. Europarl "agency": ≥99.3% organisation sense.

## 15. Caveats that matter for the write-up

- 2026 is year-to-date (15 Dec) and OpenAlex indexing lags; 2026 rates are normalised by 2026 totals, which are also partial.
- OpenAlex language detection is imperfect: some "German" works have English abstracts, which inflates the loan share.
- Grey literature: OpenAlex 2025–26 includes self-published repositories in which "sovereign" and "agentic" are brand words. Serial records were de-duplicated in collocation analyses but not in raw counts.
- The F1 horizontal axis partly separates genre (parliament vs academic contexts); state-rung translations draw on overlapping (translated) Europarl sentences, which inflates their similarity.
- Correlation language only: nothing here shows that an event *caused* a word's rise.

## 11j. Story figures (outline v8)

The outline is now told as a story (agency first, sovereignty second); the hypothesis table moved to the addendum (section G). Three figures were redrawn for it from data already reported above; no new numbers.

- `S1_handover`: yearly sense shares of English "agentic" (§11 sense audit), 2011–2026, plotted at mid-year. AI share 8% (2023), 24% (2024), 74% (2025), 84% (2026); psychology 6% in 2026. Moments marked are the verified dates in §11h. The earlier draft mixed yearly and quarterly samples and showed a false spike in 2022; it now uses the yearly sample only.
- `S2_one_way_mirror`: human-agency papers mentioning AI vs AI-agent papers mentioning human agency or oversight (§11i, T2).
- `S3_atlantic_crossing`: EU-27 vs US author rates (superseded in §11k: now four panels, abstract-only denominators; lags 1.5 and 2.0 years west, about 9 months east).

## 11k. Round 9 (16 Dec): why "agentic", job ads, "agentic" vs "agentic AI", four words across the Atlantic, whose sovereignty

**Why computer science said "agentic" (`analysis_why_agentic.py`, Figure S4).** Cue words in English sentences that use "agentic", AI sense 2023–26 (647 sentences) vs psychology sense (2,829):

| Cue | AI sense | Psychology sense |
|---|---|---|
| acts on its own (autonomous, independently, without humans) | 14.5% | 3.2% |
| takes actions, uses tools | 12.2% | 5.3% |
| goals and plans | 5.9% | 3.7% |
| decides and chooses | 5.6% | 3.7% |
| will, intention, the self | 2.3% | 5.9% |
| human oversight, in the loop | 1.8% | 0.2% |
| acts for someone (on behalf of, a user, a principal) | 1.2% | 0.4% |

Brandon's hunch holds with one refinement: the AI sense keeps "acting on its own" and "deciding", and drops the will and intention that psychology attaches to it. Definitions found in abstracts: "systems that can make autonomous decisions and act in multi-step processes"; "systems that can make decisions on their own". Sources, verified: Wooldridge & Jennings (1995), the "weak notion of agency": agents "operate without the direct intervention of humans or others" (autonomy, reactivity, pro-activeness, social ability). Andrew Ng, The Batch, 12 Jun 2024: "Rather than arguing over which work to include or exclude as being a true agent, we can acknowledge that there are different degrees to which systems can be agentic", and the adjective, unlike the noun, lets the field "include all of them in this growing movement". The letter does not claim he coined the term.

**Job ads (`pull_jobs.py`, Figure F26).** Every top-level post in Hacker News "Ask HN: Who is hiring?" threads, Jan 2018 to Dec 2026 (59,014 openings). Share of postings per year:

| Year | Postings | "high agency" | "self-starter" | "agentic" | "AI / LLM agents" | "high / full ownership" |
|---|---|---|---|---|---|---|
| 2018 | 9,687 | 0 | 0.74% | 0 | 0 | 0.22% |
| 2022 | 7,577 | 0 | 0.41% | 0 | 0.04% | 0.36% |
| 2024 | 3,912 | 0.38% | 0.77% | 0.26% | 1.1% | 0.46% |
| 2025 | 4,018 | 0.80% | 0.65% | 3.9% | 6.5% | 2.1% |
| 2026 | 3,349 | 0.63% | 0.18% | 9.1% | 8.7% | 3.4% |

"High agency" first appears in 2024 and overtakes "self-starter" in 2025; "agentic" goes from 0 to 9.1% of openings. By region (header line, 2025–26): "agentic" US 6.3% (258 of 4,078) vs Europe 5.5% (72 of 1,310); "high agency" US 0.8% (32) vs Europe 0.6% (8). HN skews to US software startups writing in English; the "high agency" counts are small (68 posts in all).

**"Agentic" vs "agentic AI" in search (Figure F25, F20 rows).** One Trends request per country, Jul–Dec 2026 averages. "Agentic AI" is 42–56% of "agentic" searches in every country. Local words as a share of loanword + local word: France *agentique* 31%, *IA agentique* 34%; Germany *agentisch* 0%, *agentische KI* 1%; Italy *agentico* 2%, *IA agentica* 1%; Switzerland *agentisch* and *agentique* under 5% of "agentic". US row resolution is coarse because the request also held "agency".

**Four words across the Atlantic (Figure S3, four panels; `pull_openalex_regions.py`).** Correction: rates now divide by papers *with an abstract* from each region. All-record totals for US institutions jump in 2019–2022 (1.03 M to 1.70 M records, many without abstracts) and had deflated US rates. The earlier "agent" family also counted psychology "agentic"; the AI-agents family now uses AI phrases only. Per 10,000 papers, 2026 (EU-27 vs US): sovereignty (any) 23.8 vs 21.8, Europe ahead every year since 2018; human agency 9.8 vs 8.2, Europe ahead since 2020; digital / data sovereignty 5.5 vs 4.0, the US took 1.5 years (2019 level) and 2.0 years (2021 level) to catch up; AI agents 25.9 vs 75.4, Europe reached the US 2024 level in about 9 months but US papers still use the vocabulary 3× as often. These replace the S3 lags in §11j (1.8 / 3.0 years, 5 / 7 months).

**Whose sovereignty: general vs digital (`analysis_sov_general_vs_digital.py`).** 400 seeded abstracts per term and language, 2020–26, holder coded with the U1 dictionaries plus a "the people" class for popular sovereignty; shares of sentences naming a holder:

| Holder | General EN | General DE | General FR | Digital EN | Digital DE | Digital FR |
|---|---|---|---|---|---|---|
| state / nation | 56% | 50% | 57% | 48% | 32% | 35% |
| Europe / EU | 6% | 25% | 13% | 24% | 28% | 53% |
| individual / citizen | (13%)* | 10% | 7% | 15% | 20% | 4% |
| organisation / customer | 4% | 6% | 4% | 8% | 18% | 5% |
| the people (popular) | 10% | 1% | 9% | 0 | 0 | 1% |
| n named / all sentences | 278 / 457 | 123 / 281 | 231 / 514 | 313 / 633 | 121 / 366 | 137 / 343 |

\*About half the English general "individual" sentences are noise on audit ("persons with disabilities" as voters, "human beings" in theology), so that cell is not reported. The German digital "individual" sentences audit clean (teachers' and users' *digitale Souveränität* as competence). Reading: general sovereignty still belongs to the state; digital sovereignty moves up to Europe in English and French, and down to the person in German.

## 11l. Round 10 (16 Dec): who defines "agentic", and where agency meets sovereignty

**Definitions, verified where marked.** OpenAI, Shavit et al., "Practices for Governing Agentic AI Systems" (Dec 2023; Section 2.1 read in full from the PDF): "We define the degree of agenticness in a system as 'the degree to which a system can adaptably achieve complex goals in complex environments with limited direct supervision.'" Components: goal complexity, environmental complexity, adaptability, independent execution (example: level 3 autonomous driving). Agenticness is "a property rather than a category/classification"; it is "a distinct concept from consciousness, moral patienthood, or self-motivation"; agentic systems are conceptualised "as operating in pursuit of goals defined by humans". The paper credits Chan et al. (FAccT 2023, "Harms from Increasingly Agentic Algorithmic Systems") for the term; Chan et al. list underspecification, directness of impact, goal-directedness and long-term planning as traits that raise agency (from the abstract). Ng (The Batch, 12 Jun 2024, verified) argues for degrees but gives no scale. A quote attributed to Ng online, "degrees of agenticness, the extent to which they exhibit autonomous behavior", was not found in The Batch issue 323 (15 Oct 2025) and is not used. Anthropic, "Building effective agents" (19 Dec 2024, verified): workflows are "systems where LLMs and tools are orchestrated through predefined code paths"; agents are "systems where LLMs dynamically direct their own processes and tool usage"; both are "agentic systems". Hugging Face smolagents documentation: agency as "a continuous spectrum", rated with stars (documentation; reused by Mitchell et al., 2025). Kasirzadeh & Gabriel (2025): autonomy, efficacy, goal complexity, generality (abstract and secondary sources). Feng, McDonald & Zhang (2025): five levels by the user's role, operator, collaborator, consultant, approver, observer (abstract and paper table).

**Tie to our data.** The dimensions the definers chose match what usage kept: acting on its own (14.5% vs 3.2% of sentences), actions and tools (12.2% vs 5.3%), goals and plans (5.9% vs 3.7%). What OpenAI excluded by definition, self-motivation, is what usage lost (will and intention 5.9% to 2.3%). What OpenAI kept, "goals defined by humans", usage dropped: an explicit principal appears in under 1% of AI-agent papers (§11i, T2).

**Bodin, verified via the Stanford Encyclopedia of Philosophy ("Jean Bodin", rev. 30 Jul 2018), citing République I, 8:** "Majesty or sovereignty is the most high, absolute, and perpetual power over the citizens and subjects in a Commonwealth"; absolute sovereigns are those "whose authority is unquestionably their own, and not shared with any of their subjects" (II, 5); the sovereign is "not bound" by civil law but bound by natural and divine law. The French wording was not checked.

**Where agency meets sovereignty (`pull_bridge.py`, Figure S5).** OpenAlex, titles and abstracts; share of papers using the first vocabulary that also use the second, 2015–21 vs 2025–26:

| Pair | 2015–21 | 2025–26 |
|---|---|---|
| human agency → sovereignty | 0.84% | 2.88% |
| sovereignty → human agency | 0.16% | 0.65% |
| sovereignty → AI agents | 0.03% | 0.74% |
| AI agents → sovereignty | 1.49% (n = 941) | 0.87% |
| EN digital sovereignty → "agency" / "capacity to act" / "ability to act" | 2.21% | 5.25% |
| DE digitale Souveränität → Handlungsfähigkeit | 1.96% | 1.52% |
| FR souveraineté numérique → capacité / pouvoir d'agir | 0% | 0% |

Fused phrases ("sovereign agent(s)", "sovereign AI agent(s)", "agentic sovereignty", "agent sovereignty", "self-sovereign agent(s)"): 1–6 papers a year 2018–2024, 17 in 2025, 98 in 2026. Audit of the 102 papers matching any fused phrase in 2025–26: 60 computer science; 54 self-deposited on Zenodo, 10 SSRN, 6 arXiv; 5 with a ™ in the title; three are about delegation ("Afterlife Delegation Protocol: Speculative Design of Self-Sovereign Agents that Outlive Their Principals"; "Sovereign Agent Leases: ... Withdrawal of Delegated AI Authority"; "Revocable Delegation for Sovereign AI Agents ..."). Before 2024 the phrase was political theory and humanities ("Neighbourhoods as Sovereign Agents", El Alto; biopolitics in film). The German hinge word *Handlungsfähigkeit*: renders human "agency" in 12% of German TED / op-ed translations and "capacity to act" in 57% of Europarl sentences (F20), defines *digitale Souveränität* for the Swiss Federal Council (Nov 2025), and is held by the EU (64%) and the nation (58%) in parliament sentences (§11h).
