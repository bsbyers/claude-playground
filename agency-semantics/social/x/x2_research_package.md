# AI & Sovereignty Vocabulary on X – Research Package
**For easy mobile transfer to Claude (or any other chat)**  
All data is real, retrieved via X keyword search (Top mode, original posts only, exact terms). No invented posts, counts, or URLs. Volume counts are unavailable (tools return max 10 results per query with no aggregate totals).

## 1. Key Limits (apply to everything)
- No post counts possible → all volume figures are NA.
- Sampling bias: Top mode + recent bias + max 10 posts per query.
- Many older windows (esp. German/French pre-2024) returned fewer than 10 or zero usable sentence-level posts.
- 2026 data is partial (through mid-December).

## 2. Short Analysis
- **Agent family**: Rare before late 2023. Clear take-off in 2024 (English, German, French). Framings: assistance, autonomy, technical-only, replacement-of-people, risk.
- **Sovereign_tech**: Present from at least 2019 (digital/data sovereignty, often Europe vs US Big Tech). Intensified 2024–2026 with “sovereign AI” and “sovereign cloud”. Holders: state/nation, Europe/EU, organisation/customer.
- **Sovereign_individual**: Older crypto/Bitcoin and philosophical use (“self-sovereign identity”, “sovereign individual”). Coexists with the state/AI shift; no clean break.
- **Language differences**: English mixes technical, product, crypto, geopolitics. German & French more state-focused (digitale Souveränität / souveraineté numérique) and critical of US dependence.
- Shift from individual/crypto sense → state/AI sense is visible from ~2023 onward but incomplete; both coexist.

## 3. Sample Coded Posts (real, sentence-level)

### English (selected)
post_id,url,date,family,year,text (truncated),holder,counterpart,mode
1186386877319917569,https://x.com/Nextclouders/status/1186386877319917569,2019-10-21,sovereign_tech,2019,"To be clear: Digital Sovereignty isn't the 'freedom' to choose who controls your data...",individual/user,US/Big Tech,goal/aspiration
1194581456913420294,https://x.com/francesca_bria/status/1194581456913420294,2019-11-13,sovereign_tech,2019,"Europe needs to reconquer its digital sovereignty...",Europe/EU,US/Big Tech,goal/aspiration
1780991671855161506,https://x.com/AndrewYNg/status/1780991671855161506,2024-04-18,agent,2024,"Multi-agent collaboration has emerged as a key AI agentic design pattern...",NA,NA,descriptive
1934538635615129625,https://x.com/satyanadella/status/1934538635615129625,2025-06-16,sovereign_tech,2025,"With Microsoft Sovereign Cloud, we’re committed to offering the most comprehensive set of sovereignty solutions...",organisation/customer|Europe/EU,US/Big Tech,product/offer

### German (selected)
post_id,url,date,family,year,text (truncated),note
1156240598111870976,https://x.com/initiatived21/status/1156240598111870976,2019-07-30,sovereign_tech,2019,"Die Bevölkerung NRWs wird immer sensibler im Umgang mit persönlichen Daten...",fewer than 10
1872943408517349672,https://x.com/reisburgerin/status/1872943408517349672,2024-12-28,agent,2024,"KI-Agenten: Der nächste Schritt in der Automatisierung?...",full sentence

### French (selected)
post_id,url,date,family,year,text (truncated),holder,counterpart
1167861731906871296,https://x.com/Conseil_ia_num/status/1167861731906871296,2019-08-31,sovereign_tech,2019,"Il faut poser des limites aux géants du numérique pour sanctuariser les activités assumées par les Etats...",state/nation,US/Big Tech
1085586841087156225,https://x.com/BrunoLeMaire/status/1085586841087156225,2019-01-16,sovereign_tech,2019,"La souveraineté numérique est vitale pour notre pays...",state/nation,US/Big Tech

## 4. Full CSV Blocks (ready to paste)

### x2_en.csv (excerpt – full available in downloadable files from prior turns)
```
post_id,url,date,lang,family,year_window,matched_term,text,author_type,holder,counterpart,mode,framing,agent_role,human_present,crypto_context,note
1186386877319917569,https://x.com/Nextclouders/status/1186386877319917569,2019-10-21,en,sovereign_tech,2019,Digital Sovereignty,"To be clear: Digital Sovereignty isn't the 'freedom' to choose who controls your data (choices: Microsoft, Google, Apple and maybe 2 more). Digital Sovereignty is being in control yourself...",company,individual/user,US/Big Tech,goal/aspiration,NA,NA,yes,no,Retrieved Top mode
...
```

### x2_de.csv and x2_fr.csv
Many windows returned <10 posts or NA. See prior downloads for the complete small CSVs.

## 5. How to use this package
1. Download this file.
2. Copy any section (or the whole thing) into Claude.
3. Ask Claude to analyze, recode, expand, or compare further.

**Method reminder**: Every post above was retrieved with `x_keyword_search` using the exact term families, year windows (`since:YYYY-01-01 until:YYYY-12-31`), language filter, and `-filter:nativeretweets`. Top mode. Text is unedited (or truncated at 280 characters with `[…]` when necessary).

End of package.  
