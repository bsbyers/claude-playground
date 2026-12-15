# Google Trends: manual export (the API refused this environment with HTTP 429)

Google Trends only gives relative interest (0–100 within one query), so compare **shapes and timing**, not levels. Five terms at most per comparison.

On https://trends.google.com/trends/explore, set **Time range: Custom, 2018-01-01 to 2026-12-14** and **Web search**. For each row below, enter the terms, choose the region, then use the download icon on the "Interest over time" chart (`multiTimeline.csv`). Rename the file as shown and save it in `agency-semantics/social/trends/`.

| file name | region | terms (comma = separate search terms) |
|---|---|---|
| `us_agent_vs_sov.csv` | United States | agentic AI, AI agent, sovereign AI, digital sovereignty, high agency |
| `ww_agent_vs_sov.csv` | Worldwide | agentic AI, AI agent, sovereign AI, digital sovereignty, self-sovereign |
| `de_terms.csv` | Germany | KI-Agent, agentische KI, digitale Souveränität, souveräne KI, Selbstbestimmung |
| `fr_terms.csv` | France | agent IA, IA agentique, souveraineté numérique, IA souveraine, autodétermination |
| `ch_terms.csv` | Switzerland | digitale Souveränität, souveraineté numérique, KI-Agent, agent IA, Selbstbestimmung |
| `us_crypto_vs_ai.csv` | United States | sovereign individual, self-sovereign identity, sovereign AI, sovereign cloud |

Tell Claude "trends files are in social/trends"; `scripts/load_social.py` reads them.
