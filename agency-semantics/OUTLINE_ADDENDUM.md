# ADDENDUM: Two Words Crossed the Atlantic

*Companion to `OUTLINE.md`. Kept short on purpose; the full numbers live in `FINDINGS.md`.*

## A. Input from Lucas and Matthias, and where it lands

- **Lucas, title:** "Agency doesn't translate to European" retired as the title (Brandon); the idea lives on as section 4. Lucas's other picks, "The Agent Has No Agency" and "Lost in Agency", stay in play.
- **Lucas, France:** *agentivité* sounds startup-nation and no one would understand it; *pouvoir d'agir* is better. Data agrees: translators used *agentivité* 0 of 52 times, *pouvoir d'agir* 12% (mostly Québec "empowerment" in papers). France is also the one country searching its own words (section 3).
- **Lucas, Italian:** added throughout. Italian *agentività* appears 0 times in translation; *agentico* is 2% of searches.
- **Matthias, the original question:** *Selbstbestimmung*, *Entscheidungsfreiheit* and *Entscheidungsgewalt* tested directly (Figure 7). Different holders; the local community holds none of them (at most 15%).

## B. Red-team notes

**Veracity, corrected:** EU vs US rates now divide by papers *with an abstract* (US record totals jump in 2019–22), and "AI agents" no longer counts psychology "agentic". Lags change: digital sovereignty 1.5–2 years (was 1.8–3), AI agents about 9 months (was 5–7). The Ng quote on "degrees of agenticness... autonomous behavior" circulating online could not be found in the cited issue; not used.

**Veracity, still open:** small German, French and Italian samples; holder and cue coding uses word lists, not a parser (English general-sovereignty "individual" holders are about half noise, so we do not report that cell); Hacker News job posts skew to US software startups, and "high agency" is only 68 posts.

**Reader (startup, VC, R&D, tech policy):**
- "Words follow products." Concede it; the finding is what the word dropped (the principal, the will) and how unevenly it arrived.
- "So what for my portfolio?" One diligence question: on whose behalf does the agent act, and who bears the cost when it errs?
- "You hire for high agency too." Yes, and that is the point: the human keeps the noun, the product gets the adjective.
- Tone: no moralising; close on actions.

## C. Methods in brief

- **Sense of "agentic":** rule labeller (AI vs psychology cues around the word), hand-audited at 92–100% precision.
- **What "agentic" kept (Figure 2):** cue words in sentences using "agentic", AI sense 2023–26 (647 sentences) vs psychology sense (2,829).
- **Job ads (Figure 4):** every top-level post in Hacker News "Who is hiring?" threads, Jan 2018 to Dec 2026 (59,014 openings); phrases matched in the post, region from its header line.
- **Search (Figure 5):** Google Trends, one request per country. **Translation (Figure 6):** Europarl, TED, op-eds (OPUS), ordered rules.
- **Holders (Figure 7, section 5):** holder cue words in the sentence; general vs digital sovereignty from 400 seeded abstracts per term and language, 2020–26.
- **Bridge (Figure 8):** OpenAlex co-mention (papers matching both phrase sets) and fused phrases ("sovereign agent(s)", "agentic sovereignty" and kin), 2015–26; titles of 2025–26 hits audited by field and venue.
- **Atlantic (Figure 9):** OpenAlex exact phrases by author-institution region, per 10,000 papers with an abstract.

## D. Sources by type

- **Academic:** OpenAlex abstracts (EN, DE, FR, IT; includes SSRN records); Google Books Ngram; Wooldridge & Jennings (1995).
- **Policy:** Europarl, Swiss Parliament, EU AI Act (recital 27), US Federal Register.
- **News and pop:** Hacker News (comments, job posts), Google Trends, TED, Project Syndicate, Wikipedia, The Batch (Ng, 12 Jun 2024), X (quotes only).
- **Definitions:** Chan et al. (FAccT 2023); Shavit et al., OpenAI (Dec 2023); Anthropic, "Building effective agents" (Dec 2024); Hugging Face smolagents docs; Kasirzadeh & Gabriel (2025); Feng, McDonald & Zhang (2025); Bodin via the Stanford Encyclopedia of Philosophy.

## E. Figure index

| Outline | File | Shows |
|---|---|---|
| Figure 1 | `S1_handover` | The handover |
| Figure 2 | `S4_what_agentic_kept` | What "agentic" kept and dropped |
| Figure 3 | `S2_one_way_mirror` | The one-way mirror |
| Figure 4 | `F26_jobs_high_agency` | Job ads |
| Figure 5 | `F25_agentic_vs_agentic_ai_search` | Search by country |
| Figure 6 | `F20_agency_does_not_translate` | Translation fan |
| Figure 7 | `F21_german_words_holders` | Matthias's holders |
| Figure 8 | `S5_where_the_words_meet` | Where the words meet |
| Figure 9 | `S3_atlantic_crossing` | Four words, EU vs US |
| A1–A5 | `F18`, `F19`, `F22`, `F24`, `F17` | Drift map; one-scale Trends; lag by source; sovereignty vs agents by country; drift tracks |

## F. Who defines "agentic", and does the definition keep the human?

| Source | What the dial measures | Human or principal in the definition? | Our data |
|---|---|---|---|
| Wooldridge & Jennings (1995) | autonomy, reactivity, pro-activeness, social ability | not as a principal | autonomy cue 14.5% vs 3.2% |
| Chan et al. (FAccT 2023) | underspecification, directness of impact, goal-directedness, long-term planning | no | goals and plans 5.9% vs 3.7% |
| OpenAI, Shavit et al. (Dec 2023) | goal complexity, environmental complexity, adaptability, independent execution; "a property rather than a category" | yes: "goals defined by humans"; excludes "self-motivation" | principal named in <1% of AI-agent papers; will 2.3% vs 5.9% |
| Ng, The Batch (Jun 2024) | "degrees" of agentic; no scale | no | the adjective took over: AI share 24% (2024) to 74% (2025) |
| Anthropic (Dec 2024) | who directs control flow: workflows (predefined code paths) vs agents (the model directs itself) | no | tools and actions cue 12.2% vs 5.3% |
| Hugging Face smolagents (Dec 2024) | stars by how much model output controls the program | no | |
| Kasirzadeh & Gabriel (2025) | autonomy, efficacy, goal complexity, generality | no | |
| Feng, McDonald & Zhang (2025) | five levels by the user's role: operator, collaborator, consultant, approver, observer | yes, the user's role is the scale | oversight cue 1.8% vs 0.2% |

Reading: the definitions measure how little the human is needed; two of eight keep a human in the definition; usage keeps fewer still. Only OpenAI and Feng et al. were read in full; the others are from their abstracts or documentation.

## G. Hypotheses we tested (draft, not final)

| | Hypothesis | Verdict so far | Section |
|---|---|---|---|
| H1 | "Agentic" and "agency" drifted with AI | Supported for "agentic" (AI 1–4% to 84%); partly for "agency" | 1 |
| H1b | *(Brandon)* CS took "agentic" for acting on its own, losing the will behind it | Supported: autonomy 14.5% vs 3.2%; will and intention 2.3% vs 5.9% | 1 |
| H2 | The agent framing sidelines human agency | Supported, as a one-way mirror; job ads ask people for "high agency" instead | 2 |
| H3 | Europe says sovereignty where English says agency | Partly: European authors weigh sovereignty against AI agents 1.7–6× more, but also use human "agency" more than US authors | 4, 6 |
| H4 | The European lag is about the word, not the culture | Supported: no lag for "ChatGPT" or "generative AI"; only France searches its own word | 3 |
| H5 | *(Lucas)* France has no working word for agency | Supported: *agentivité* 0 of 52; *pouvoir d'agir* mostly Québec "empowerment" | 4 |
| H6 | *(Matthias)* German agency words name different holders, none the local community | Supported: local community ≤15% | 4 |
| H8 | Agency and sovereignty converge | Partly: in English only, and at the self-published edge first | 5, 6 |
| H7 | English should name the principal and the level | Recommendation | So What |
