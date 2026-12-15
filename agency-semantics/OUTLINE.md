# OUTLINE: Agents Without Principals

*Brandon Byers & Matthias Brenner, for comment; plans a ~2,000-word post. Numbers: `FINDINGS.md`; everything else, including red-team notes: `OUTLINE_ADDENDUM.md`. **[MB?]** Matthias, **[BB?]** Brandon, **[LF?]** Lucas.*

## Working titles

1. **Agents Without Principals**
2. **The Agency Inversion**
3. **Who Is the Agent Working For?**
4. **Sovereign States, Agentic Machines**
5. **Lost in Agency**

## Thesis

Europe answered its dependence on US technology with a state-sized word, *sovereignty*. The more consequential shift is in *agency* itself: within two years the word moved from people to software, at different speeds in each language, and human agency is now increasingly written about against the machine. We call this the *agency inversion*.

## Abstract

"Digital sovereignty" is, at its core, Europe's policy move to depend less on US technology. Agency is the harder case: in 2025 "agentic" stopped meaning a person who takes charge and started meaning software, English drifted while German and Italian imported the finished meaning, and by 2026 38% of English papers on human agency mention AI (German 9%, French 4%). The question is no longer whether agents act, more so on whose behalf.

## Hooks (pick one)

**(a) Imperative.** Read the next AI agent launch you see and look for the principal, the person the agent acts for. A travel agent knows exactly who the client is; in research papers on AI agents, fewer than 4% of sentences say.

**(b) Stat cold open.** In 2016, 2 of 1,211 English-language papers on human agency mentioned AI. In 2026, 2,795 of 7,336 did. Over the same years, "agentic" passed from psychologists to software vendors, and Europe started calling its own capacity to act "sovereignty".

## Sections (≈2,000 words)

### 1. Premise: sovereignty is agency at the scale of the state (≈300 words)

- **Claim:** "Digital sovereignty" is Europe's word for depending less on US platforms: Le Maire (2019), "La souveraineté numérique est vitale pour notre pays"; the European Council (2021), "key to achieving European strategic autonomy". By 2025 Microsoft sold "sovereignty solutions" back to Europe. *Confidence:* high.
- **Claim (the relation):** The state words cross every border intact, the person words do not. EU translators render "sovereignty" as one word in French (98%), German (89%) and Italian (97%), while no single rendering of "empowerment" covers more than 26% in any of the three. Even the EU's AI Act cannot keep it: its first ethical principle, "human agency and oversight" (recital 27), becomes "human acting" in German (*menschliches Handeln*), "human action" in French (*action humaine*) and "human intervention" in Italian (*intervento e sorveglianza umani*). A capacity becomes an act. *Confidence:* high (official texts).
- **Figure:** translation fan (Figure 1).
- **[MB?]** German policy now defines digital sovereignty as *Handlungsfähigkeit*, the capacity to act. Is that the bridge sentence?

### 2. The frame: agents and principals (≈250 words)

- **Frame:** In economics, an agent acts on behalf of a principal whose interests it may not share; the cost of that gap is called agency cost (Jensen & Meckling, 1976). Much of a VC term sheet is an answer to it: board seats, information rights, vesting.
- **Claim:** The AI "agent" is described without its principal. In 2,410 coded sentences about AI agents, explicit acting on someone's behalf ("on behalf of", "for you") appears in at most 4%, and a person appears at all in only 6–21%. *Confidence:* medium-high (hand-audited, ~85% precision).
- **Figure:** agent framing by venue (Figure 2).

### 3. The handover (≈350 words)

- **Claim:** "Agentic" was a psychology word for 30 years (Bandura's agentic perspective; "agentic versus communal" traits). The AI share of English uses was 8% in 2023, 24% in 2024 and 74% in 2025. The flip coincides with the 2025 wave of agent products, not with ChatGPT's launch in late 2022. *Confidence:* high.
- **Figure:** who uses "agentic" (Figure 3).

### 4. Three ways to arrive: drift, flip, import (≈400 words)

- **Claim:** English *drifted*: the AI share of "agentic" went from 26% to 70% in the two quarters to 2025Q1, after three years of mixed use, and the word narrowed to one meaning. French *flipped*: *agentique* had a small life in education research and jumped to the machine sense within a year. German and Italian *imported*: *agentisch* and *agentico* barely existed before 2025 and arrived with the finished meaning. *Confidence:* medium (multilingual embeddings; German, French and Italian samples of 17–147 papers a year).
- **Claim:** The public imported the English word itself. Searches for "agentic AI" reached half their peak in November 2025 in the US, France, Italy and Switzerland, and four months later in Germany. Germans search the loanword about 57 times as often as *agentische KI*, Italians 38 times as often as *IA agentica*; only France searches its own word (*IA agentique*, at about 60% of the loanword). *Confidence:* medium (Google Trends, relative index).
- **Figure:** drift tracks (Figure 4).
- **[LF?]** Is France's habit of translating tech terms (*courriel*, *logiciel*) what keeps *IA agentique* alive?

### 5. The backflow (≈350 words)

- **Claim:** Human agency is now written about against the machine: the share of human-agency papers that mention AI went from 0% (2016) to 10% (2024) and 38% (2026) in English, but only to 9% in German (*Handlungsfähigkeit*) and 4% in French (*agentivité*). *Confidence:* medium-high (counts; abbreviations can over-match).
- **Claim:** People are told to be "high agency" just as software is sold as agentic: Hacker News mentions went from 7 a year (2022) to 128 (2026), half of them now about AI. *Confidence:* medium.
- **Figure:** human agency against AI (Figure 5).
- **[BB?]** Link to "The Material Anchor": is agency decay visible in language before it is visible socially?

### 6. So What (≈350 words)

1. **For builders and investors: name the principal.** An agent spec without a principal is a term sheet without a counterparty.
2. **For policymakers: sovereignty secures the state's capacity to act, not the citizen's.** Kant called the citizen's version *Mündigkeit*, and translators scatter it over six renderings (paraphrase Kant until we pick a published translation).
3. **Prediction:** by 31 December 2027 an EU institutional text uses "sovereignty-washing" (European cloud CEOs already did, via CISPE, in March 2026). Second, quantitative: in 2027 papers, sovereign-tech vocabulary grows faster than agent vocabulary (2026: agent ×3.7, sovereign ×2.0).

## What surprised us

1. "Agentic" changed hands in 2025, not with ChatGPT.
2. The AI "agent" has lost its principal.
3. English papers write about human agency against AI four times as often as German ones.
4. Microsoft now sells "sovereignty solutions" to the continent that took up the word to depend less on firms like Microsoft.

## Guardrails

Correlation only; small non-English samples. Red-team notes: addendum.
