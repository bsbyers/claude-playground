# ADDENDUM: Agency Doesn't Translate to European

*Companion to `OUTLINE.md`. Kept short on purpose; the full numbers live in `FINDINGS.md`.*

## A. Input from Lucas and Matthias, and where it lands

- **Lucas, title:** "Agency doesn't translate to European: cultural diversity of a buzzword in the age of AI" (now title option 1; he also liked "The Agent Has No Agency" and "Lost in Agency").
- **Lucas, France:** *agentivité* sounds startup-nation (Macron's VivaTech speech, 15 Jun 2017; the phrase itself predates him) and no one would understand it; *pouvoir d'agir* is the better word, and needing two words may itself be the point. Data agrees: translators used *agentivité* in 0 of 52 sentences, *pouvoir d'agir* in 12% (section 4).
- **Lucas, Italian:** added throughout (EU Parliament, TED, papers, search). Italian *agentività* also appears 0 times in translation.
- **Lucas, Google Trends by language:** Figure 3 (US, DE, FR, IT, CH on one scale).
- **Matthias, the original question:** *Selbstbestimmung*, *Entscheidungsfreiheit* and *Entscheidungsgewalt* tested directly (Figure 6). They name different holders, and the local community holds none of them (at most 15% of sentences).

## B. Red-team notes

**Veracity, corrected before writing:** *Ermächtigung* does render "empowerment" (6 of 95 sentences, legal sense), not "never"; Italian "ai" is also a preposition, so Italian AI-mention shares were dropped; Google Trends ratios near the floor are unstable, so we say "more than 30 to 1"; causal phrasing removed ("coincides with"); "four times faster" changed to "four times as often".

**Veracity, still open:** small German, French and Italian samples (17–147 papers a year; 33–64 translated sentences); the embedding axis is partly built from the English sentences it measures; holder coding uses cue words, not a parser.

**Reader (startup, VC, R&D, tech policy):**
- "Words follow products." Concede it; the finding is what the word dropped (the principal) and how unevenly it arrived.
- "So what for my portfolio?" One diligence question: on whose behalf does the agent act, and who bears the cost when it errs?
- "Abstracts are not the market." Hence search, forums and news alongside papers; X only for quotes.
- "Embeddings are a black box." Lead with plain shares; the PCA map is illustration.
- "Sovereignty is also about China." Concede in one line; it is context, not the finding.
- Tone: no moralising; close on actions.

## C. Methods in brief (for the NLP question)

- **Sense of "agentic":** rule labeller (AI vs psychology cues around the word), hand-audited at 92–100% precision on English samples.
- **Drift (Figure 4):** every sentence using the word is encoded with a multilingual transformer (sentence-transformers *paraphrase-multilingual-mpnet-base-v2*), which puts EN, DE, FR and IT in one space; yearly averages are projected with PCA. German, French and Italian look "partial" because the words barely existed before 2025 (German *agentisch*: 1 paper in 2022, 0 in 2024, 145 in 2026). That absence is the finding.
- **Translation (Figure 5):** aligned sentences from EU Parliament speeches (Europarl), TED talks and Project Syndicate op-eds (OPUS); renderings matched by ordered rules per language.
- **Holders (Figure 6):** German cue words for person, local community, nation or state, EU, firm, in the sentence with the word; the same method on French *pouvoir d'agir* sentences.
- **Hypothesis tests (section G):** OpenAlex exact-phrase counts (machine vs human agency; AI-agent papers mentioning principal, human agency, oversight; sovereignty vs agent words by author country; local vs loan terms) and Google Trends controls ("ChatGPT", "generative AI"). Draft hypotheses; verdicts are "so far".

## D. Sources by type

- **Academic:** OpenAlex abstracts (EN, DE, FR, IT; includes SSRN records); Google Books Ngram.
- **Policy:** EU Parliament speeches (Europarl), Swiss Parliament business texts, EU AI Act (recital 27, four languages), US Federal Register.
- **News and pop:** Hacker News, The Guardian, GDELT news, TED talks, Project Syndicate op-eds, Google Trends, Wikipedia, X (quotes only).

## E. Figure index

| Outline | File | Shows |
|---|---|---|
| Figure 1 | `S1_handover` | Psychology hands "agentic" to software, 2011–2026 |
| Figure 2 | `S2_one_way_mirror` | Human-agency papers mention AI; AI-agent papers don't mention human agency |
| Figure 3 | `F19_trends_by_country` | Loanword vs local word in search, five countries |
| Figure 4 | `F18_pca_drift` | Drift path of agentic / agentique / agentisch / agentico |
| Figure 5 | `F20_agency_does_not_translate` | Agency, agentic and the state words into FR, DE, IT |
| Figure 6 | `F21_german_words_holders` | Whose agency each German word names |
| Figure 7 | `S3_atlantic_crossing` | Digital sovereignty went west over years; AI agents went east in months |
| A1–A5 | `F22`, `F24`, `F23`, `F16`, `F17` | Cultural lag by source type; sovereignty vs agents by author country; hypothesis test panel; human agency vs AI by language; drift tracks |

## F. Cut list

*Nachhaltigkeit* round trip; *Selbstbestimmung* spikes (Swiss vote, German gender law); sovereignty genealogy (food → energy → data → AI); crypto and "sovereign individual" detail; US federal "data sovereignty" as tribal; finance → tech shift in "sovereign".

## G. Hypotheses we tested (draft, not final)

The post is told as a story; these are the claims underneath it, kept here so a reader can check them.

| | Hypothesis | Verdict so far | Section |
|---|---|---|---|
| H1 | "Agentic" and "agency" drifted with AI | Supported for "agentic" (AI 1–4% to 84%); partly for "agency" (machine phrases 1.7% to 9.5%) | 1 |
| H2 | The agent framing sidelines human agency | Supported, reframed as a one-way mirror (principal <1%, human agency 0.5%, overseer 5%) | 2 |
| H3 | Europe says sovereignty where English says agency | Supported: European authors 1.7–6× the US ratio every year | 5 |
| H4 | The European lag is about the word, not the culture | Supported: no lag for "ChatGPT" or "generative AI"; Germany 4 months late on "agentic" | 3 |
| H5 | *(Lucas)* France has no working word for agency | Supported for France: *agentivité* 0 of 52; *pouvoir d'agir* mostly Québec "empowerment" | 4 |
| H6 | *(Matthias)* German agency words name different holders, none the local community | Supported: local community ≤15% in German, 9% for *pouvoir d'agir* | 4 |
| H7 | English should name the principal and the level | Recommendation, not a test | So What |

