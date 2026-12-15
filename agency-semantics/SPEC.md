# Research spec: the semantics of agency (EN / DE / FR, with Switzerland at the centre)

> **How to use this file.** Start a new Claude Code session on `bsbyers/claude-playground`, then say:
> *"Read `agency-semantics/SPEC.md` and execute it end to end."*
> Everything the session needs is in this file. It should not need the original WhatsApp export.

---

## 0. Your job, in one paragraph

You are the research and data partner for a co-authored think-tank post by **Brandon Byers** and **Matthias Brenner** (Zurich Institute think tank, "TT"). The post is 1,000–3,000 words, a quick read, data-viz heavy, with genuinely interesting insights. Actionable is a bonus, not a requirement. Your job tonight: (1) pull the data, (2) run the analyses, (3) make the figures, (4) verify the historical anecdotes, and (5) produce a **skeleton outline** that Brandon will pass to Matthias for comments. **Do not write the finished essay.** Write claims, evidence and figure placements, plus a few short drafted passages where noted, so the two authors can argue over it and write it together.

---

## 1. Background (from the group chat, Dec 2026)

**Matthias, 14 Dec 2026** (verbatim):
> Had a very rough idea for a piece of writing. Reviewing the semantics of agency and related buzz words in the context of AI. Reviewing the words and synonyms used for the idea/aspect of agency in EN, D, FR, IT etc. Background: read more and more in German about „Selbstbestimmung" and „Entscheidungsfreiheit" oder „Entscheidungsgewalt" — all in the perimeter of agency but very different notions (in terms of enabling local communities).

**Brandon's reply:**
> I like this, and genuinely believe we could whip out a 1000–2000 word piece on this in a weekend… Get a fat pull of data, run some basic NLP and trends over time, and write some reflections. Could look at different data sources: academic abstracts, a handful of news sources, maybe some X feeds. Draw some correlations analysis.

**Brandon, 9 Dec 2026** (sharing a screenshot): *"We will/are seeing a semantic drift from agentic to sovereign…"*
**Marc:** *"Yeah I noticed Mistral leaned into that branding a few months ago. Makes more sense for them tbf but interesting it's bleeding into US semantics."*

**Lucas (French, Zurich-based), about a year earlier (late 2025):** when the group tried to define "agency" for the TT, Lucas kept insisting that **in French it's different**: the English concept doesn't map onto one French word. That was the first appearance of this piece's question, from the French side, a year before Matthias raised it from the German side. Treat it as a hypothesis to test (RQ5, F7), and quote it as the origin story if it holds.

**Related TT thread.** Matthias proposed a piece in Nov 2026, *"The Material Anchor: Why Physical Sovereignty Beats Digital Abundance."* Its thesis: as software marginal costs approach zero, human agency moves back to physical systems, and virtualization causes "agency decay" in local communities. This post is a cousin of that one. Link to it lightly and don't absorb it.

**The group:** US and European members (Zurich, Paris, NYC, DC). TT languages are **English, German and French**, with **Switzerland as the centre of the Venn diagram**. Italian appears only where it comes for free through Swiss data. The TT's stated pillars include *predict* and *provoke*, so one falsifiable prediction at the end is welcome.

**Audience:** smart generalists in tech, policy and research on both sides of the Atlantic. Assume no linguistics background.

---

## 2. The thesis (agreed with Brandon)

**Frame: "All buzzwords drift. The interesting question is where to, how, and why."**

**Hook: the agency paradox.**
- In English, *agent* means one who acts **on behalf of another** (principal–agent, travel agent, secret agent).
- *Agency* means the capacity to act **for oneself**.
- The AI industry adopted the first sense ("AI agents", "agentic workflows") while trading on the feel of the second.
- German and French separate the two meanings much more sharply:
  - **German:** *Agent* / *Vertreter* / *Beauftragter* vs *Handlungsfähigkeit* / *Handlungsmacht*.
  - **French:** *agent* / *mandataire* vs *pouvoir d'agir* / *capacité d'agir*. *Agentivité* is mostly an academic calque.
- So when Europeans want the political version of agency, they don't say "agency". They reach up a ladder.

**A second split inside English (Brandon): the trait vs the machine.**
- *Agency* as a **human trait**: "high-agency individual", "be high agency", the tech-culture virtue of people who make things happen without permission.
- *Agentic* as a **machine property**: "agentic AI", "agentic workflows".
- The two overlap in tech culture. The same circles that prize high-agency people sell agentic AI, and there's a live counter-claim that agents will make agency abundant: Brandon shared a reel in Oct 2026 arguing "agency will be abundant".
- The open question is whether the machine sense devalues the trait, or makes it the scarce thing everyone wants.
- Watch also whether "high agency" is borrowed untranslated into German and French tech talk. That would be evidence that the trait sense has no native home there.

**Body: the ladder of who decides.** Matthias's German words are not synonyms. They sit at different scales and ask different questions about who holds the power.

| Rung / question | EN | DE | FR |
|---|---|---|---|
| Can I act? (capacity) | agency | Handlungsfähigkeit, Handlungsmacht | capacité / pouvoir d'agir, agentivité |
| Am I free to choose? | freedom of choice | **Entscheidungsfreiheit** | liberté de choix, libre arbitre |
| Am I mature enough to choose for myself? | *(no clean word)* | **Mündigkeit** (Kant 1784) | *(majorité, émancipation)* |
| Do I govern myself? | autonomy, self-determination | **Selbstbestimmung**, Autonomie | autonomie, autodétermination |
| Do we decide together? | co-determination, participation | **Mitbestimmung** | cogestion, autogestion |
| Who holds the power to decide? | authority, decision-making power | **Entscheidungsgewalt**, -befugnis | pouvoir de décision |
| Who is the final authority? | sovereignty | Souveränität | souveraineté |

**Working hypothesis:** AI discourse climbed this ladder between roughly 2023 and 2026. It started at *agent/agentic* (what can the tool do for me?) and reached *sovereign* (who owns the stack: firm, state or community?). The climb started in European policy language and is now bleeding into US corporate language, where "sovereign" is increasingly something **US vendors sell to states**.

**Closing analogy and prediction: round-trip drift.**
1. *Nachhaltigkeit* was coined in German forestry in 1713 to mean harvest only what regrows.
2. It became English *sustained yield*, then *sustainability* via Brundtland in 1987, then a global buzzword.
3. It came back into German as a branding word, and the end state was greenwashing.

*Souveränität / souveraineté* looks like it's on the same arc at higher speed: *sovereign AI* → **sovereignty-washing**. The closing callback to Kant's *Mündigkeit* (Enlightenment as leaving self-imposed dependence on another's thinking) sets up the final question: is delegating to agents voluntary *Unmündigkeit*?

**Swiss lens.** Switzerland is literally a translation machine: federal law and parliamentary records exist in German, French and Italian. It runs on direct democracy, *Selbstbestimmung* is a live political word there (the 2018 *Selbstbestimmungsinitiative*), and it is neutral yet anxious about sovereignty. Use Swiss data as the place where the three languages meet.

> The thesis is a hypothesis. **If the data contradicts it, say so and propose the story the data does support.** Brandon explicitly wants real insights, not confirmation.

---

## 3. Research questions and what would falsify each

| # | Question | Supporting evidence | Falsifying evidence |
|---|---|---|---|
| RQ1 | Did *agentic* get taken over by AI usage? | Pre-2023 uses are mostly psychology (Bandura's "agentic perspective"); post-2024 mostly AI. | AI sense was already dominant before 2023, or the share of non-AI uses stayed stable. |
| RQ2 | Is there a drift from *agentic* toward *sovereign* in AI discourse? | *sovereign AI/cloud/compute* grows faster than *agentic* from 2025 on, in at least two source types. | *sovereign* grows only in academic or policy text; or *agentic* keeps accelerating faster. |
| RQ3 | Did the AI sense of *sovereign* start in Europe and move to the US? | EU/CH series lead US series by N months (lagged cross-correlation on differenced series); early US uses are vendor or marketing language. | US leads (e.g. Nvidia 2024), or there is no lead/lag at all. |
| RQ4 | Has the sense of *sovereign* shifted? | Share of *sovereign* + {debt, wealth fund, bond, immunity, state} falls while + {AI, cloud, compute, data, tech} rises. | Tech senses are still a rounding error in general news. |
| RQ5 | Do the German and French words really carve agency differently? | Europarl and Swiss trilingual alignment shows EN *agency/empower/self-determination* spread across several DE/FR words with distinct contexts. | Translators use one stable equivalent each time. |
| RQ6 | Do the ladder words spike on *different kinds* of events? | *Selbstbestimmung* spikes for national (2018 CH initiative), data (GDPR) and identity (2024 *Selbstbestimmungsgesetz*) events; *Souveränität* for geopolitics and tech. | Spikes are noise or all the same kind of event. |
| RQ6b | Did the human-trait sense ("high agency") rise alongside the machine sense ("agentic AI"), and in the same communities? | "high-agency" / "high agency" climbs on HN and in English news from ~2022–23, overlapping in time and in source with "agentic AI"; in DE/FR it shows up mostly as an untranslated English loanword. | "high agency" is flat or niche; or it shows up in completely different communities from "agentic AI". |
| RQ7 (stretch) | Is AI increasingly the grammatical *subject* (the one acting) in headlines? | Share of headlines where "AI/KI/IA" is the subject of an action verb rises 2018–2026. | Flat. |
| RQ8 | Borrow or translate? When the AI vocabulary arrives in German and French, does it come in as an English loanword or a native coinage, and does that change over time? | Ratios such as *KI-Agent* vs "AI agent", *agentisch* vs "agentic", *IA agentique* vs "agentic AI", *souveräne KI* vs "sovereign AI" inside DE/FR text. Loanwords dominate early and get "naturalised" later, faster in French (official terminology bodies) than in German. | No trend, or native forms from day one. |
| RQ9 | Do buzzwords have different life cycles in different languages? The sustainability round trip as a template for sovereignty. | *Nachhaltigkeit / sustainability / développement durable* rise and peak at different times by language (see the preliminary numbers in §9.1). *Souveränität*-family terms are on a comparable but compressed curve. | Life cycles are identical across languages, or sovereignty follows a different shape entirely. |

### 3b. Every question runs in all three languages

Brandon wants to see **evolution within each language and between languages**. Unless a question is inherently English-only (e.g. HN), run it for **EN, DE and FR in parallel**, with Swiss sources (CH-DE, CH-FR) as a fourth and fifth slice wherever the data allows.

| Comparison | What it shows | How |
|---|---|---|
| **Within a language: the ladder over time** | Which rungs each language talks about, and how the mix shifts (does German AI talk move from *Agent* toward *Souveränität* the way English moves from *agentic* toward *sovereign*?) | For each language, the share of ladder-rung mentions per year (rungs from §2, terms from §4). Same sources and normalisation across years. |
| **Within a language: sense drift of one word** | E.g. *souveraineté* moving from state/finance toward tech; *Selbstbestimmung* moving between national, data and identity senses | The sense audits and collocations (§6 steps 3–4) run separately per language. |
| **Between languages: same concept, different timing** | Who adopted *agentic / agentisch / agentique* or *sovereign AI / souveräne KI / IA souveraine* first, and how fast | Per-language series indexed to each one's own first-mention year or to 2023 = 100. Compare **shape and timing, not levels**: corpus sizes differ, so raw levels mislead. Lead–lag between language pairs (§6 step 5). |
| **Between languages: borrow vs translate** | RQ8 | Loanword share per year per language. |
| **Between languages: life-cycle template** | RQ9 | Sustainability terms 1800–2022 vs sovereignty terms, per language. |
| **Swiss centre** | Whether CH-DE behaves like Germany and CH-FR like France, or whether Swiss usage converges across its own languages | GDELT `sourcecountry:SZ` split by `sourcelang`, Swiss parliament records by language. |

Make every RQ1–RQ9 answer in FINDINGS.md say explicitly **what differs between EN, DE and FR**, even when the answer is "no difference".

---

## 4. Terms to track

Use exact-phrase or regex matching, case-insensitive unless noted. For each term, log the **senses to exclude**, and hand-check a random sample of 30–50 hits per term per source to estimate precision. Report precision.

**English**
- Trait sense: "high agency" · "high-agency" · "low agency" · "agency is" (sample to check it's about the trait) · "human agency"
- Machine sense: agentic · AI agent(s) · "agentic AI" · agency (exclude "Agency" capitalised mid-sentence and "agency for/of" + proper noun = an organisation)
- sovereign AI · sovereign cloud · sovereign compute · digital sovereignty · tech sovereignty · data sovereignty · strategic autonomy
- self-determination · autonomy · empowerment · co-determination
- Comparison baseline: sovereign debt · sovereign wealth fund

**German**
- KI-Agent(en) · agentisch / agentische KI · Agency (loanword) · "High Agency" (untranslated loanword)
- Handlungsfähigkeit · Handlungsmacht · Selbstbestimmung · informationelle Selbstbestimmung · Entscheidungsfreiheit · Entscheidungsgewalt · Mündigkeit / mündig · Mitbestimmung · Eigenverantwortung / Selbstverantwortung (Swiss)
- Souveränität · digitale Souveränität · technologische Souveränität · souveräne KI · souveräne Cloud · strategische Autonomie

**French**
- agent IA / agents IA · agentique / IA agentique · agentivité · « high agency » (untranslated loanword)
- pouvoir d'agir · capacité d'agir · autodétermination · libre arbitre · autonomie · émancipation · autogestion · cogestion
- souveraineté · souveraineté numérique · souveraineté technologique · IA souveraine · cloud souverain · autonomie stratégique

**Italian** (Swiss data only, optional): agentico · autodeterminazione · sovranità digitale · IA sovrana

---

## 5. Data sources

Brandon's session already checked reachability from the cloud container on 15 Dec 2026. All of these answered.

| Source | Coverage | Use for | How to query, and pitfalls |
|---|---|---|---|
| **OpenAlex** (`api.openalex.org`) | Papers, 1800s → now, multilingual | RQ1, RQ2, long tail of academic usage | Use `filter=title_and_abstract.search.exact:<term>&group_by=publication_year`. The plain `search=` **stems** ("agentic" matches "agent"), so avoid it. Filter `language:de` / `language:fr`. **Normalise** by total works per year per language. The current year is partial and indexing lags, so flag it. For RQ1 senses, pull a sample of abstracts per year (`per_page=200`, `sample=` + `seed=`) and classify AI vs psychology/sociology vs other. Add `mailto=` only with a generic address, never Brandon's. |
| **Google Books Ngram** (`books.google.com/ngrams/json?content=…&corpus=…&year_start=…&year_end=…`) | 1800–2022, separate EN, DE and FR corpora | Long-run backdrop (century view of the ladder words) | An unofficial JSON endpoint. Check the corpus codes (`en`, `de`, `fr`, or the `-2019` variants) and which years each covers. Use the smoothing=0 values and smooth yourself. Stops at 2022, so it can't show the AI turn; that's fine, it's the backdrop. |
| **GDELT DOC 2.0** (`api.gdeltproject.org/api/v2/doc/doc`) | Online news, multilingual, ~2017 → now | RQ2, RQ3, RQ4, RQ6 news series; source country US vs DE/FR/CH | `mode=timelinevol` (volume normalised by total coverage) with `sourcelang:` and `sourcecountry:` operators and `STARTDATETIME`/`ENDDATETIME`. Confirm how far back the API actually goes. `mode=artlist` gives headlines for sampling (RQ4 collocations, RQ7). Rate-limit politely. Fallback: GDELT on BigQuery (the `bq` CLI exists, but needs a GCP project; ask Brandon before using it). |
| **Hacker News via Algolia** (`hn.algolia.com/api/v1/search`) | 2007 → now | A stand-in for US tech-industry vocabulary | URL-encode `numericFilters` (e.g. `created_at_i%3E1704067200`). Use `restrictSearchableAttributes=title` for precision; `nbHits` gives counts. Normalise by total stories per period. |
| **Wikipedia pageviews** (`wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/{title}/daily/{start}/{end}`) | Jul 2015 → now, per language | RQ6 spikes around events; public attention vs elite usage | Use articles such as *Selbstbestimmung*, *Informationelle Selbstbestimmung*, *Digitale Souveränität*, *Souveraineté numérique*, *Agentic AI* / *KI-Agent*, *Mündigkeit*, *Mitbestimmung*. Check that titles exist; follow redirects. |
| **Europarl / OPUS** (`object.pouta.csc.fi/OPUS-Europarl/v8/moses/de-en.txt.zip`, also `en-fr`) | EU Parliament speeches with sentence-aligned professional translations, 1996–2011 | RQ5: how translators actually render the ladder words | Grep the EN side for the terms and tabulate the DE/FR renderings. **Most EN "agency" = an EU agency**, so filter those out. Also check newer OPUS sets (DGT, ELRC, EUbookshop) for post-2011 coverage. |
| **Swiss Parliament open data** (`ws.parlament.ch/odata.svc/`) and **Fedlex** (`fedlex.admin.ch`) | Swiss parliamentary business and federal law in DE/FR/IT | The Swiss lens: same documents in three languages; RQ5 and RQ6 | Explore the OData entities (Business, Transcript). Track *Souveränität / souveraineté / sovranità* and *Selbstbestimmung / autodétermination* over time. Look at the *Selbstbestimmungsinitiative* (vote 25 Nov 2018). |
| **arXiv API** (`export.arxiv.org`, follow the 301 to https) | CS preprints 2007 → now | Cross-check RQ1/RQ2 inside CS | Exact search with `abs:"agentic"`. Normalise by monthly submissions. |
| **Web search** | — | Verify events, dates, quotes, the Mistral / Nvidia / OpenAI branding timeline, and any 2026 events after the model's training data ends | Cite a URL for every factual claim that goes into the outline. |

**Out of scope unless cheap:** X/Twitter (expensive API, biased sample), Reddit, paywalled news archives, and earnings-call transcripts. You can cite published counts of "sovereign AI" mentions on earnings calls if you find a reputable source.

**Embeddings (for F1, the semantic map):** Hugging Face is reachable, so use `sentence-transformers` with a multilingual model (LaBSE or `paraphrase-multilingual-mpnet-base-v2`; multilingual-e5 is fine too). Embed each term **in context**: average its embedding over about 50 real sentences per term from Europarl, Swiss parliament or news, rather than embedding the bare word. Validate the layout against the hand-built ladder; if they disagree, show the disagreement.

---

## 6. Analysis plan

1. **Ingest.** One script per source in `agency-semantics/scripts/`. Raw pulls go to `data/raw/` (gitignore anything over about 20 MB), tidy long-format CSVs to `data/clean/` with columns `source, lang, country, term, period, count, total, rate`. Cache all API responses; make the scripts re-runnable.
2. **Normalise, per language.** Every series is computed **per language (and per country where possible)**, and is a **rate** (per million tokens, per 10k papers, or GDELT's normalised volume), never a raw count, unless the chart is explicitly about absolute volume.
3. **Sense audits** (RQ1, RQ4). Sample hits and classify senses. Use rules first, then LLM-assisted classification on samples you can show. Report each sense's share with its sample size, and keep the labelled samples in `data/clean/sense_samples/`.
4. **Collocations** (RQ4). In GDELT headlines and OpenAlex titles, find the word that follows *sovereign / souverän(e) / souverain(e)*. Bucket into: finance (debt, bond, wealth fund, rating), state/legal (state, immunity, nation), tech (AI, cloud, compute, data, tech, digital), other. Compute shares by year, US vs EU sources.
5. **Timing.** Series that trend together correlate spuriously. Use **first differences or growth rates**, then **cross-correlation with lags** (US vs EU *sovereign AI*; *agentic* vs *sovereign*). Use **changepoint detection** (`ruptures`, PELT) to date the breaks and compare them with the event timeline. Use the language "coincides with", never "caused by". Report correlation and lag with uncertainty (block bootstrap or a simple permutation test).
6. **Translation alignment** (RQ5). For each EN ladder term, count the distribution of DE and FR renderings in aligned sentences, and compute entropy (how many ways it gets translated). High entropy = the concept doesn't map cleanly. That entropy is a headline number.
7. **Semantic map** (F1). Embed terms in context, project with UMAP or PCA (fixed seed), and label the axes interpretively (individual → collective/state; freedom-from → power-to). Also give a plain 2D placement by Claude with a rationale as a fallback and sanity check.
8. **Stretch: grammatical agency** (RQ7). Run spaCy dependency parses (`en_core_web_sm`, `de_core_news_sm`, `fr_core_news_sm`) on samples of headlines mentioning AI/KI/IA per year, and measure the share where AI is `nsubj` of a non-copula verb. Skip it if time is short and say so.

---

## 7. Events to place on the timelines (verify every date; add any you find)

| Date | Event | Ladder word |
|---|---|---|
| 1784 | Kant, *Beantwortung der Frage: Was ist Aufklärung?* (Mündigkeit) | Mündigkeit |
| 1713 | Carlowitz, *Sylvicultura oeconomica* ("nachhaltende Nutzung") | analogy |
| 1918 | Wilson's Fourteen Points and the national self-determination debates | self-determination |
| 1976 | German Co-Determination Act (*Mitbestimmungsgesetz*) | Mitbestimmung |
| 1983-12-15 | German Constitutional Court census ruling: *informationelle Selbstbestimmung* | Selbstbestimmung |
| 1984 / 1998 / 2001 | Giddens on structure and agency; Emirbayer & Mische, "What Is Agency?"; Bandura, "Social Cognitive Theory: An Agentic Perspective" | agency / agentic |
| 1987 | Brundtland report, *Our Common Future* | analogy |
| 2014 | Bellanger, *La souveraineté numérique* | souveraineté numérique |
| 2018-05-25 | GDPR applies | Selbstbestimmung / sovereignty |
| 2018-11-25 | Swiss *Selbstbestimmungsinitiative* rejected (~66%) | Selbstbestimmung (national sense) |
| 2019-10 | Gaia-X announced | digitale Souveränität |
| 2020-07 | CJEU Schrems II | data sovereignty |
| 2022-11-30 | ChatGPT released | — |
| 2024-02 | Jensen Huang promotes "sovereign AI" (World Government Summit) | sovereign AI (US vendor) |
| 2024 | Andrew Ng and others popularise "agentic" workflows | agentic |
| 2024-04 / 2024-11 | German *Selbstbestimmungsgesetz* passed / in force | Selbstbestimmung (identity sense) |
| 2024-08-01 | EU AI Act enters into force | — |
| 2025-01 | DeepSeek R1; Stargate announced | sovereign / geopolitics |
| 2025 | "OpenAI for Countries"; EuroStack; EU "AI Continent" | sovereign AI |
| 2025–2026 | Mistral's sovereignty branding (Marc: "a few months ago" as of Dec 2026) | sovereign AI (EU vendor) |
| 2026 | **Find them:** any 2026 events that move these words (EU or Swiss sovereignty initiatives, US federal "sovereign" programmes, major agent launches) | — |

---

## 8. Figures (target 6–8 in the final post; make all of them, and the authors will cut)

Use the **`dataviz` skill** before writing any chart code. Export each figure as SVG and as PNG at deviceScaleFactor 2, with its CSV next to it. Every figure gets a **headline that states the finding** (not "Term frequency over time") and a one-line source note.

| ID | Question it answers | Data | Form | Notes |
|---|---|---|---|---|
| **F1 – hero** | Where do the ladder words sit, in three languages? | Contextual embeddings plus the hand-built ladder | Labelled 2D map, colour = language, faint connectors linking translations of the same concept | The image people screenshot. Keep it readable on mobile. |
| F2 | What did a century of these words look like before AI? | Ngram EN/DE/FR, 1900–2022 | Small multiples (one panel per concept, three language lines) | Annotate Kant, 1918, 1968, 1976, 1983, 1987. Shared y-scale only within a panel. |
| F3 | When did "agentic" stop being a psychology word, and when did *agentisch / agentique* appear? | OpenAlex exact matches (EN, DE, FR) plus the sense audit | EN: stacked area of senses with total volume as a line. DE/FR: small panels alongside showing first appearance and growth, with a loanword-vs-native split (RQ8) | Preliminary numbers: ~550–780 papers/yr in 2018–22 (mostly pre-AI senses) → 959 (2023) → 1,317 (2024) → 5,973 (2025) → 32,305 (2026). Recheck them. |
| F4 | Is the drift from agentic to sovereign real, in each language? | OpenAlex, GDELT (EN/DE/FR + CH), HN (EN only) | Grid: rows = language (EN, DE, FR), columns = source. Each cell has two indexed lines (2023 = 100, or log scale): the agent family vs the sovereign family in that language | Preliminary OpenAlex counts for "sovereign AI": 2 (2022) → 7 (2024) → 98 (2025) → 1,053 (2026). |
| F4b | Trait vs machine: did "high agency" and "agentic AI" rise together? | HN (titles plus comments), GDELT EN, OpenAlex; DE/FR counts of untranslated "high agency" | Two lines on a log scale, one panel per source, with a small inset of where each term appears (which domains or communities overlap) | Ties to the "agency will be abundant" claim. If the trait sense is flat, that is itself a finding. Preliminary HN comment counts (Algolia `nbHits`, approximate): "high agency" 7 (2022) → 10 → 37 → 103 → 128 (2026); "agentic" 12 (2022) → 98 → 505 → 4,807 → 13,043 (2026). Both rise from 2023–24, but the machine sense is ~100× larger. Recheck these and normalise by total comments. |
| F5 | What does "sovereign / souverän / souverain" modify now? | GDELT headline collocations, US, DE, FR and CH sources | 100% stacked area by year, one panel per language or country | Probably the clearest picture of the drift. The between-language comparison is the point: did French *souverain* turn tech first? |
| F6 | Who said it first, Europe or the US? | Differenced monthly series | Lead–lag bar or line of cross-correlation by lag, plus the two series overlaid with event markers | Show the uncertainty. |
| F7 | How do translators render "agency" words? | Europarl plus Swiss trilingual data | Heatmap: EN term × DE/FR rendering, cell = share; side bar = entropy | The data answer to Matthias's original question. |
| F8 | Why does *Selbstbestimmung* spike? | Wikipedia pageviews (de/fr), GDELT DE/CH | Line with annotated spikes, colour-coded by sense (national / data / identity) | Supports "very different notions". |
| F9 (stretch) | Is AI becoming the grammatical actor? | spaCy on headlines | Line per language | Include only if the signal is clear. |
| **F10** | The template: how did "sustainability" travel and age in each language? | Ngram EN/DE/FR 1800–2022: *sustainability, sustainable development / Nachhaltigkeit, nachhaltige Entwicklung / développement durable* (plus *durabilité*, flagged as ambiguous) | Three lines per panel on a shared index (each language's own peak = 100), with the Carlowitz → Brundtland → peak timeline annotated. Optional overlay: the sovereignty family in each language on the same index | Main analogy, made visual. Preliminary numbers in §9.1. Strong candidate for the closing figure. |
| **F11** | How is each language's ladder mix changing? | GDELT or OpenAlex per language, rung terms from §2/§4 | Small multiples, one panel per language (plus CH): 100% stacked area of rung shares by year | The "within language" view of the whole thesis. Pairs with F1. |

---

## 9. Anecdotes to verify (sources required; mark anything unconfirmed)

1. **Nachhaltigkeit → sustainability → greenwashing**: Carlowitz 1713, "sustained yield", Brundtland 1987, re-import into German. *Main analogy; Brandon's favourite; give it real space and F10.* Preliminary Ngram check (smoothing 0, 1800–2022; recheck):
   - German *Nachhaltigkeit* is already present in 1812 (forestry), peaks in **2010** and is ~20% below its peak by 2022.
   - English *sustainability* barely registers until ~1980, then rises every year to its maximum in **2022** (no peak yet).
   - French *développement durable* takes off ~1970s–80s and peaks in **2010**. *Durabilité* is polluted by the "durability of materials" sense, so don't use it as the main French series without a sense audit.
   - Reading to test: the word's origin language got tired of it first, while English is still riding it. Does *souveraineté / Souveränität* show the same "origin peaks first" pattern?
2. **"Liberal"**: meaning split across the Atlantic (US left-of-centre vs French/Swiss *libéral* = pro-market). When and why (FDR in the 1930s?).
3. **"Robot"**: Czech *robota* (forced labour), Čapek's *R.U.R.* (1920). Machines named for unfree labour.
4. **Informationelle Selbstbestimmung vs "the right to be let alone"**: Germany's 1983 census ruling vs Warren & Brandeis (1890). The same problem framed as a power to exercise vs a space to retreat into.
5. **Mündigkeit**: Kant 1784, "Ausgang des Menschen aus seiner selbstverschuldeten Unmündigkeit". Is there a good English translation? Note how translators handle it ("immaturity", "tutelage", "nonage").
6. **"Agent" etymology**: Latin *agere* (to drive, to do); first English uses for a person acting for another vs a person who acts; when "agency" gained its sociological sense.
7. **"Agentic" before AI**: Bandura's (and possibly Milgram's "agentic state", 1974) use. Note the irony: Milgram's "agentic state" is the state of **giving up** your autonomy to an authority. If confirmed, it's a gift for the paradox.
7b. **"High agency" as a tech-culture meme**: who popularised it and when (essays, podcasts, Twitter/X threads ~2020–2024; candidates to check include George Mack's *High Agency* essay). Find the earliest prominent uses, and whether the meme came before or after "agentic AI".
8. **"Souverain" in French vs "sovereign" in English**: Bodin's *Les six livres de la République* (1576); in French *souverain* also means "supreme" in everyday speech (*remède souverain*). Does that colour *IA souveraine*?
9. **Swiss specifics**: what *Selbstbestimmung* meant in the 2018 initiative's campaign; how the FR/IT versions were titled (*autodétermination*?) and whether the translations carried different connotations.

---

## 10. Deliverable: the skeleton outline (`agency-semantics/OUTLINE.md`)

**Co-authored by Brandon and Matthias.** Write in a neutral "we". **Do not** apply Brandon's personal writing-style skill to the whole thing; Matthias needs room to shape the voice. Structure:

- **Working title options** (5): mix plain and provocative ("The Agent Has No Agency", "From Agentic to Sovereign", "Lost in Agency"…).
- **One-sentence thesis** and a **three-sentence abstract**.
- **Two alternative opening hooks** (≤120 words each, drafted as prose): (a) the agent/agency paradox, (b) the Carlowitz sustainability round trip. The authors pick one.
- **Sections** (aim for 5–7). For each give:
  - Purpose (one line) and a word budget (the budgets add up to about 1,800–2,200).
  - 2–5 bullet **claims**, each tagged with its **evidence**. Where the evidence differs by language, say how (EN vs DE vs FR vs CH) (figure ID or source URL) and a confidence level (high / medium / speculative).
  - The **figure placement** and its proposed headline.
  - An `[MB?]` hook: a specific question for Matthias where his German/Swiss/policy knowledge should decide it (e.g. "Is *Entscheidungsgewalt* ever used positively for communities, or does it always read top-down?").
  - A `[BB?]` hook where Brandon's US/tech-transfer angle fits.
  - An `[LF?]` hook wherever a French-language reading needs a native check, for Lucas (Froissart, French, Zurich-based). E.g. "Does *IA souveraine* sound like marketing or like policy to a French ear?", "What's the everyday French for a 'high-agency' person: *débrouillard*? *entreprenant*? *qui se prend en main*?" Brandon may pull Lucas in as a reviewer.
- **The prediction**: one falsifiable, dated forecast (e.g. "By end of 2027, ≥X% of 'sovereign AI' mentions in US news will be in vendor/product context" or "a major EU institution will publicly criticise 'sovereignty-washing'"). Include how it would be checked.
- **What surprised us**: 3–5 findings that contradicted or complicated the thesis. This section is mandatory.
- **Cut list**: interesting findings that didn't fit.
- **Sources**: every URL used.

Also write **`agency-semantics/FINDINGS.md`**: a dense, numbers-first summary of every analysis (including null results), so the authors can trust the outline.

---

## 11. Repository layout

```
agency-semantics/
  SPEC.md            # this file
  OUTLINE.md         # the skeleton outline for Matthias's comments
  FINDINGS.md        # numbers-first results, including nulls and caveats
  figures/           # F1..F9 as .svg + .png, plus index.html gallery
  data/raw/          # cached API pulls (gitignore large files)
  data/clean/        # tidy CSVs used by the figures
  scripts/           # one script per source + analysis + figures; README with run order
```

- Python ≥3.11. Pin dependencies in `scripts/requirements.txt`.
- Treat downloaded files as untrusted: run Python with `-I` and keep scripts outside the data directories.
- Commit in logical chunks to branch `claude/zealous-ptolemy-qccu7t` (or the branch the session is told to use) and push.
- Build a small `figures/index.html` gallery (all figures with their headlines and captions). At the end, offer to publish it as a private artifact so Brandon can send Matthias one link.

---

## 12. Guardrails

- **No invented numbers, quotes or dates.** Every factual claim in OUTLINE.md traces to a figure, a CSV or a cited URL. If something can't be verified, mark it `UNVERIFIED`.
- **Events after the model's training data ends:** assume you don't know what happened in 2026. Search for it.
- **Polysemy is the main data risk** (agency = organisation, agent = travel/secret agent, sovereign = debt). Report hand-checked precision per term per source.
- **The current year is partial.** Mark 2026 as year-to-date, or annualise and say so.
- **Correlation language:** "coincides with" or "leads by ~N months (r=…, CI …)". Never causal.
- **Privacy:** don't send Brandon's or the group's names, email or chat content to any external service. API `mailto` / User-Agent fields get a generic client name.
- **Timebox:** aim to finish in one long session. If a source fights you for more than about 20 minutes, drop it, note it under "Not done" in FINDINGS.md, and move on. Priority order: F4, F5, F11, F10, F3, F4b, F7 > F1, F8 > F2, F6 > F9.
- **Don't stop to ask** unless blocked on something only Brandon can decide (e.g. paying for an API or enabling BigQuery). At the end, ask whether to also create a Google Doc version of OUTLINE.md for Matthias to comment on.

---

## 13. Definition of done

- [ ] FINDINGS.md answers RQ1–RQ9 (RQ7 optional), each stating what differs between EN, DE and FR, each with *supported / mixed / not supported* and the numbers behind it.
- [ ] At least six figures exported (SVG + PNG + CSV), each with a finding headline and a source line.
- [ ] Every anecdote in §9 is verified with a source or marked UNVERIFIED.
- [ ] OUTLINE.md follows §10, including the `[MB?]` hooks, a prediction and "what surprised us".
- [ ] Scripts re-run from cached raw data to the figures with one documented command.
- [ ] Everything committed and pushed; a final message to Brandon with: the 3 most interesting findings, what didn't work, and the gallery link (if published).
