# Prompt to paste into Grok (X data pull for the "semantics of agency" study)

Copy everything between the lines into Grok. If Grok stops early, reply "continue with PART n" until all four parts are delivered. Save each CSV block as a file with the given name in `agency-semantics/social/x/`, then tell Claude "X data is in social/x".

---

You are helping with a research study on how the vocabulary of **agency** and **sovereignty** is used in AI and tech discourse on X, in **English, German and French**. Use only real posts you can retrieve with X search. **Never invent posts, counts or URLs.** If you cannot retrieve something, write `NA` and say why in the notes. Accuracy matters more than completeness.

## Term families (exact phrases, case-insensitive)

| family | English | German | French |
|---|---|---|---|
| agent | "agentic", "AI agent", "AI agents", "agentic AI" | "KI-Agent", "KI-Agenten", "agentische KI", "agentisch" | "agent IA", "agents IA", "IA agentique", "agentique" |
| sovereign_tech | "sovereign AI", "sovereign cloud", "digital sovereignty", "data sovereignty", "tech sovereignty" | "digitale Souveränität", "souveräne KI", "souveräne Cloud", "Datensouveränität" | "souveraineté numérique", "IA souveraine", "cloud souverain", "souveraineté des données" |
| sovereign_individual | "self-sovereign", "sovereign individual", "self-sovereign identity" | "selbstsouverän", "selbstbestimmte Identität" | "identité auto-souveraine", "individu souverain" |
| high_agency | "high agency", "high-agency" | "high agency" (untranslated) | "high agency" (untranslated) |

## PART 1: volume (file `x_volume.csv`)

For each family × language × month from 2018-01 to 2026-12, give the number of matching original posts (exclude reposts) if X search lets you count them, otherwise `NA`. Do not estimate or extrapolate.

```
family,lang,month,post_count,count_method,notes
```

## PART 2: post samples (file `x_posts.csv`)

For each family × language, give up to **60 posts from 2024-01 to 2026-12** and up to **30 posts from 2018-01 to 2023-12**, chosen as randomly as X search allows (not just the most popular). Prefer posts that use the term in a full sentence. One row per post:

```
post_id,url,date,lang,family,matched_term,text,author_type,author_country,likes,reposts
```

- `text`: the full post text, unedited (escape quotes for CSV).
- `author_type`: one of `person`, `company`, `government`, `politician`, `media`, `researcher`, `unknown`, based on the profile.
- `author_country`: ISO code if stated in the profile, else `NA`.

## PART 3: coding (file `x_coded.csv`)

Code every post from PART 2, by reading the sentence that contains the term:

```
post_id,holder,counterpart,mode,framing,agent_role,human_present,crypto_context,principal_explicit,coder_note
```

- `holder` (sovereignty families only; whose sovereignty is it?): `state/nation`, `Europe/EU`, `organisation/customer`, `individual/user`, `community/Indigenous`, `unspecified`.
- `counterpart` (whom it is defined against): `US/Big Tech`, `China`, `dependence-generic`, `none`. Several allowed, separated by `|`.
- `mode`: `goal/aspiration`, `product/offer`, `critique/scepticism` (including "sovereignty-washing"), `descriptive`.
- `framing` (agent family only; several allowed with `|`): `acts-on-someones-behalf`, `autonomy`, `assistance`, `oversight/control`, `replacement-of-people`, `risk/security`, `technical-only`.
- `agent_role` (agent family only; grammatical role of the agent in its sentence): `actor` (subject of an action verb), `described` (subject of "is/are"), `used/acted-on` (object, passive subject, "with/via agents"), `named-only` (hashtag, list, title).
- `human_present`: `yes` if a person (user, worker, developer, citizen…) appears in the same sentence, else `no`.
- `crypto_context`: `yes` if the post mentions bitcoin, crypto, blockchain, wallets / keys, web3 or DAOs, else `no`.
- `principal_explicit`: for agent posts, who the agent acts for if the post says so explicitly ("on behalf of …", "for you"), else `NA`.

## PART 4: short analysis (file `x_summary.md`, at most 600 words)

1. For each family × language: how volume changed over time, and the month it took off.
2. The three most common holders and framings per family × language, with shares.
3. How English, German and French posts differ, and how company / government / person accounts differ.
4. Whether the sovereignty vocabulary on X shifted from a crypto / individual sense ("self-sovereign", "sovereign individual") to a state / AI sense, and roughly when.
5. Limits of what you could retrieve (search caps, sampling bias, missing months).

Deliver each part as a fenced CSV or markdown block under its file name. Do not summarise inside the CSVs.

---
