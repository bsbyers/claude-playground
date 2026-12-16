# ADDENDUM: Two Words Crossed the Atlantic

*Companion to `OUTLINE.md`. Kept short on purpose; the full numbers live in `FINDINGS.md`.*

## A. Input from Lucas and Matthias, and where it lands

- **Lucas, title:** "Agency doesn't translate to European" retired as the title (Brandon); the idea lives on as section 4. Lucas's other picks, "The Agent Has No Agency" and "Lost in Agency", stay in play.
- **Lucas, France:** *agentivité* sounds startup-nation (Macron's VivaTech speech, 15 Jun 2017; the phrase predates him) and no one would understand it; *pouvoir d'agir* is the better word. Data agrees: translators used *agentivité* in 0 of 52 sentences, *pouvoir d'agir* in 12%. And France is the one country that searches its own words, *agentique* and *IA agentique* (section 3).
- **Lucas, Italian:** added throughout. Italian *agentività* appears 0 times in translation; *agentico* is 2% of searches.
- **Matthias, the original question:** *Selbstbestimmung*, *Entscheidungsfreiheit* and *Entscheidungsgewalt* tested directly (Figure 7). Different holders; the local community holds none of them (at most 15%).

## B. Red-team notes

**Veracity, corrected this round:** EU vs US rates now divide by papers *with an abstract*. All-record totals for US institutions jump in 2019–2022 (records without abstracts) and had deflated US rates. Lags change: digital sovereignty 1.5–2 years (was 1.8–3), AI agents about 9 months (was 5–7). The earlier "AI agents" family also counted psychology "agentic"; it now uses AI phrases only.

**Veracity, earlier:** *Ermächtigung* does render "empowerment" (6 of 95); Italian "ai" is also a preposition, so Italian AI-mention shares were dropped; Trends ratios near the floor are unstable ("more than 30 to 1"); causal phrasing removed.

**Veracity, still open:** small German, French and Italian samples; holder and cue coding uses word lists, not a parser (English general-sovereignty "individual" holders are about half noise, so we do not report that cell); Hacker News job posts skew to US software startups, and "high agency" is only 68 posts.

**Reader (startup, VC, R&D, tech policy):**
- "Words follow products." Concede it; the finding is what the word dropped (the principal, the will) and how unevenly it arrived.
- "So what for my portfolio?" One diligence question: on whose behalf does the agent act, and who bears the cost when it errs?
- "You hire for high agency too." Yes, and that is the point: the human keeps the noun, the product gets the adjective.
- "Sovereignty is also about China." Concede in one line; context, not the finding.
- Tone: no moralising; close on actions.

## C. Methods in brief

- **Sense of "agentic":** rule labeller (AI vs psychology cues around the word), hand-audited at 92–100% precision.
- **What "agentic" kept (Figure 2):** in sentences using "agentic", share that also use cue words for autonomy, actions and tools, goals, decisions, will and intention, oversight, acting for someone; AI sense 2023–26 (647 sentences) vs psychology sense (2,829).
- **Job ads (Figure 4):** every top-level post in Hacker News "Who is hiring?" threads, Jan 2018 to Dec 2026 (59,014 openings); phrases matched in the post, region from its header line.
- **Search (Figure 5):** Google Trends, one request per country holding "agentic", "agentic AI" and the local words on one scale.
- **Translation (Figure 6):** Europarl, TED talks and op-eds (OPUS); renderings matched by ordered rules per language.
- **Holders (Figure 7, section 5):** cue words for person, community, nation or state, EU, firm, in the sentence with the word. General vs digital sovereignty: 400 seeded abstracts per term and language, 2020–26.
- **Atlantic (Figure 8):** OpenAlex exact phrases by author-institution region, per 10,000 papers with an abstract.

## D. Sources by type

- **Academic:** OpenAlex abstracts (EN, DE, FR, IT; includes SSRN records); Google Books Ngram; Wooldridge & Jennings (1995).
- **Policy:** EU Parliament speeches (Europarl), Swiss Parliament, EU AI Act (recital 27, four languages), US Federal Register.
- **News and pop:** Hacker News (comments and job posts), Google Trends, TED talks, Project Syndicate op-eds, Wikipedia, The Batch (Ng, 12 Jun 2024), X (quotes only).

## E. Figure index

| Outline | File | Shows |
|---|---|---|
| Figure 1 | `S1_handover` | Psychology hands "agentic" to software, 2011–2026 |
| Figure 2 | `S4_what_agentic_kept` | What the AI sense kept (autonomy) and dropped (will, someone to act for) |
| Figure 3 | `S2_one_way_mirror` | Human-agency papers mention AI; AI-agent papers don't mention human agency |
| Figure 4 | `F26_jobs_high_agency` | "High agency" and "agentic" in startup job ads |
| Figure 5 | `F25_agentic_vs_agentic_ai_search` | "Agentic" vs "agentic AI" in search, loanword vs local word, five countries |
| Figure 6 | `F20_agency_does_not_translate` | Agency, agentic, agentic AI and the state words into FR, DE, IT |
| Figure 7 | `F21_german_words_holders` | Whose agency each German word names |
| Figure 8 | `S3_atlantic_crossing` | Sovereignty, agency, digital sovereignty, AI agents: EU vs US authors |
| A1–A5 | `F18`, `F19`, `F22`, `F24`, `F17` | Drift map; Trends on one shared scale; cultural lag by source; sovereignty vs agents by country; drift tracks |

## F. Cut list

*Nachhaltigkeit* round trip; *Selbstbestimmung* spikes; sovereignty genealogy (food → energy → data → AI); crypto detail; US federal "data sovereignty" as tribal; drift modes (English drifted, French flipped, German and Italian imported: appendix A1).

## G. Hypotheses we tested (draft, not final)

The post is told as a story; these are the claims underneath it.

| | Hypothesis | Verdict so far | Section |
|---|---|---|---|
| H1 | "Agentic" and "agency" drifted with AI | Supported for "agentic" (AI 1–4% to 84%); partly for "agency" | 1 |
| H1b | *(Brandon)* CS took "agentic" for acting on its own, losing the will behind it | Supported: autonomy 14.5% vs 3.2%; will and intention 2.3% vs 5.9% | 1 |
| H2 | The agent framing sidelines human agency | Supported, as a one-way mirror; job ads ask people for "high agency" instead | 2 |
| H3 | Europe says sovereignty where English says agency | Partly: European authors weigh sovereignty against AI agents 1.7–6× more, but also use human "agency" more than US authors | 4, 6 |
| H4 | The European lag is about the word, not the culture | Supported: no lag for "ChatGPT" or "generative AI"; only France searches its own word | 3 |
| H5 | *(Lucas)* France has no working word for agency | Supported: *agentivité* 0 of 52; *pouvoir d'agir* mostly Québec "empowerment" | 4 |
| H6 | *(Matthias)* German agency words name different holders, none the local community | Supported: local community ≤15% | 4 |
| H7 | English should name the principal and the level | Recommendation | So What |
