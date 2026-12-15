# Grok prompt, second pass: dated samples (paste everything between the lines)

The first pass returned 28 posts, mostly from one day, and no counts. This pass asks for small **dated** samples so shares can be compared across years. Paste Grok's CSV blocks back to Claude (or save as `social/x/x2_posts_coded.csv`).

---

Research task on X posts. Use only real posts you retrieve with X search. Never invent posts, text or URLs. Copy post text exactly; if a post is too long, copy the first 280 characters and add "[…]". If a window returns nothing, write one row with `post_id=NA` and a note.

**Windows:** for each family × language below, and for each year 2019, 2021, 2023, 2024, 2025, 2026, run ONE search restricted to that year with `since:YYYY-01-01 until:YYYY-12-31 lang:xx -filter:nativeretweets` in **Top** mode, and keep the first 10 original posts that use the term in a sentence (not only a hashtag).

| family | en | de | fr |
|---|---|---|---|
| sovereign_tech | "digital sovereignty" OR "data sovereignty" OR "sovereign AI" OR "sovereign cloud" | "digitale Souveränität" OR "Datensouveränität" OR "souveräne KI" | "souveraineté numérique" OR "IA souveraine" OR "cloud souverain" |
| sovereign_other | "food sovereignty" OR "energy sovereignty" OR "sovereign citizen" OR "national sovereignty" | "Ernährungssouveränität" OR "Energiesouveränität" OR "nationale Souveränität" | "souveraineté alimentaire" OR "souveraineté énergétique" OR "souveraineté nationale" |
| sovereign_individual | "self-sovereign" OR "sovereign individual" | "selbstsouverän" OR "souveränes Individuum" | "individu souverain" OR "auto-souverain" |
| agent | "agentic" OR "AI agent" OR "AI agents" | "KI-Agent" OR "KI-Agenten" OR "agentische KI" | "agent IA" OR "agents IA" OR "IA agentique" |

Work language by language (en, then de, then fr) and deliver one CSV block per language, named `x2_en.csv`, `x2_de.csv`, `x2_fr.csv`, with these columns:

```
post_id,url,date,lang,family,year_window,matched_term,text,author_type,holder,counterpart,mode,framing,agent_role,human_present,crypto_context,note
```

Coding (read the sentence with the term):
- `author_type`: person, company, government, politician, media, researcher, unknown.
- `holder` (sovereign families): state/nation, Europe/EU, organisation/customer, individual/user, community/Indigenous, unspecified.
- `counterpart` (sovereign families; `|` for several): US/Big Tech, China, Russia, dependence-generic, none.
- `mode`: goal/aspiration, product/offer, critique/scepticism, descriptive.
- `framing` (agent only; `|` for several): acts-on-someones-behalf, autonomy, assistance, oversight/control, replacement-of-people, risk/security, technical-only.
- `agent_role` (agent only): actor, described, used/acted-on, named-only.
- `human_present`, `crypto_context`: yes/no.

After the CSVs, one short paragraph per language: which windows returned fewer than 10 posts, and anything that limited the search.

---
