# OUTLINE (skeleton for comments): the semantics of agency

*Co-authored draft skeleton, Brandon Byers & Matthias Brenner. For comment, not for publication. Claims tagged with evidence (figure IDs refer to `figures/`, numbers to `FINDINGS.md`) and confidence. Hooks: **[MB?]** for Matthias (German / Swiss / policy), **[BB?]** for Brandon (US / tech-transfer), **[LF?]** for a French-language check (Lucas Froissart).*

---

## Working title options

1. **The Agent Has No Agency**
2. **From Agentic to Sovereign, and Back Again**: what three languages say about who decides
3. **Lost in Agency**: why "agency" doesn't translate, and why that matters for AI
4. **Europe Said "Sovereign" First**
5. **Sovereignty-Washing Is Next**: lessons from the life of a buzzword

## One-sentence thesis

AI's vocabulary of agency means different things on each side of the Atlantic: English sells machines that act *for* us, while German and French debate who holds the power to decide. The words that translate cleanly are the ones about states, not people.

## Abstract (three sentences)

We tracked the words for agency across English, German and French in papers, forums, parliaments, translations and books, with Switzerland as the place where the three meet. "Agentic" stopped being a psychology word only in 2025, while Europe had been talking about "digital sovereignty" for years before Silicon Valley started selling "sovereign AI" to governments. Professional translators agree on *sovereignty* but scatter on the person-scale words (*Mündigkeit*, "empowerment", *Handlungsfähigkeit*), which suggests the hard question in AI is not who owns the stack but who is still able to decide.

---

## Two alternative opening hooks (pick one)

**(a) The agent/agency paradox** (~110 words)

> An *agent* acts on someone else's behalf: the travel agent, the estate agent, the secret agent. *Agency* is the capacity to act for yourself. The AI industry took the first word and sells it with the feel of the second. "Agentic AI" promises that the machine will act, and implies that you will be freer for it. For thirty years "agentic" belonged to psychologists, who used it for people who take charge of their lives. In 2025 it changed hands in a single year. German and French never had this problem, because they keep the two ideas in separate words. When Europeans want the political version of agency, they don't say agency at all.

**(b) The Carlowitz round trip** (~115 words)

> In 1713 a Saxon mining official, Hans Carl von Carlowitz, asked for forests to be used in a "continuous, steady and *nachhaltende*" way (our translation of *continuirliche beständige und nachhaltende Nutzung*): cut only what grows back. English borrowed the idea as "sustained yield", generalised it as "sustainable development" in 1987. By 2022 the German and French translations of the Brundtland phrase had fallen by half from their peaks, while English was still climbing. The word's home tired of it first. "Sovereignty" looks like it is on the same trip at higher speed: a European policy word in 2019, an American sales pitch by 2024, and by March 2026 European cloud firms were already complaining about "sovereignty-washing".

---

## Sections (≈1,950 words total)

### 1. The agent has no agency (≈250 words)

*Purpose:* set up the paradox and the ladder; promise data, not etymology.

- **Claim:** English *agent* (one who acts for another) and *agency* (capacity to act for oneself) pull in opposite directions; the AI industry adopted the first and markets the second. *Evidence:* Etymonline (*agere*; "deputy, representative" 1590s). *Confidence:* high (definitional).
- **Claim:** German and French split the two: *Agent / Vertreter* vs *Handlungsfähigkeit*; *agent / mandataire* vs *pouvoir d'agir*. *Evidence:* F7, F1. **EN vs DE vs FR:** English is the only language where one word family covers both. *Confidence:* high.
- **Claim:** Instead, Europeans have a ladder of distinct words that ask "who decides?" at different scales (the ladder table from the spec, shown as a small graphic). *Evidence:* hand-built; partly recovered by embeddings: in English the ladder order shows up in usage (ρ = 0.86), in German partly (0.64), in French not (0.41) (F1). *Confidence:* medium.
- **Figure:** a small ladder graphic (to draw; not yet made), or **F1** as the hero image here. Headline: *"The agent in 'agentic AI' is a long way from human agency."*
- **[MB?]** Is the seven-rung ladder right from a German policy view? Would you add *Eigenverantwortung / Selbstverantwortung* (very Swiss) as its own rung? Translators send it to English "ownership" 30% of the time (FINDINGS §6).
- **[BB?]** Which US framing should we name: "AI agents", "agentic workflows" (Andrew Ng, Sequoia, Mar 2024), or the "high agency" hiring culture?
- **[LF?]** Lucas's original point was that French has no single word for "agency". Does *agentivité* sound like jargon to a French ear, and is *pouvoir d'agir* the everyday equivalent (it is also the Québécois translation of "empowerment")?

### 2. A psychology word, captured in one year (≈300 words)

*Purpose:* show the semantic capture with data; introduce the trait vs machine split.

- **Claim:** "Agentic" was a psychology/sociology word from 1995 to 2023 (70–88% of sampled abstracts: Bandura, "agentic vs communal" traits). Its AI share went from 8% (2023) to 24% (2024), **74% (2025)** and 84% (2026). *Evidence:* F3; hand-audited precision 92% / 100%. **EN/DE/FR:** *agentisch* and *agentique* flip in the same year, 2025. *Confidence:* high (EN), medium (DE/FR, small n).
- **Claim:** The irony is older: Milgram's "agentic state" (1974) is the state of handing your conscience to an authority, and Bandura (2001) named "proxy agency", relying on others to act for you. *Evidence:* verified secondary sources (FINDINGS §13). *Confidence:* high.
- **Claim:** The human trait rose with the machine, in the same community. "High agency" on Hacker News: 7 comments (2022) → 128 (2026); half of 2026's mention AI (0% before 2023); a third are job ads and CVs. *Evidence:* F4b. **EN vs DE/FR:** the untranslated "high agency" appears **0 times** in German and French papers. The trait has no home outside English. *Confidence:* high (HN), medium (generalising beyond HN).
- **Figure:** **F3**, headline *"'Agentic' was a psychology word for 30 years. AI took it over in 2025, not 2023."* Optional second: **F4b**, *"The human trait rose with the machine."*
- **[BB?]** Does the "agency will be abundant" argument (your Oct 2026 reel) belong here? The data says the opposite of abundance: the trait word is spreading as a scarcity signal in hiring posts.
- **[LF?]** What is the everyday French for a "high-agency" person: *débrouillard*? *entreprenant*? *qui se prend en main*? Is the English term used untranslated in Paris tech circles even if it is absent from papers?

### 3. Lost in translation: the ladder breaks at the bottom (≈450 words)

*Purpose:* answer Matthias's original question with the translation data. This is the most original section.

- **Claim:** Professional translators agree on the state words and scatter on the person words. *Sovereignty*: 1.1–1.6 effective renderings (98% *souveraineté*). *Mündigkeit*: ~6.8 ("responsible", "mature", "informed", "adult", "grown-up"). "Empowerment": ~6 in both German and French. *Evidence:* F7 (Europarl, 1.82 M sentence triples). *Confidence:* high.
- **Claim:** Switzerland, which translates everything, replicates it independently: *Souveränität* → *souveraineté* 98%, but *Selbstbestimmung* → *autodétermination* only 52% of the time, and *Handlungsfähigkeit* has no standard French rendering in half of federal documents. *Evidence:* Swiss parliament business items (FINDINGS §6). *Confidence:* high.
- **Claim:** English "agency" in the human sense is absent from 15 years of European Parliament speech: 99.3% of 5,617 uses mean an EU body. The paradox is an Anglo-American academic and tech phenomenon, not a European political one. *Evidence:* FINDINGS §6. *Confidence:* high.
- **Claim:** False friends: *Ermächtigung* is legal authorisation, not empowerment (cos 0.64). *Mündigkeit*'s nearest neighbour is *Entscheidungsfreiheit*, not "emancipation". *Eigenverantwortung* becomes "ownership". *Evidence:* F1, F7. *Confidence:* medium (embeddings carry a genre confound).
- **Claim (box):** *Selbstbestimmung* is three words in one coat. It spikes for a Swiss sovereignty vote (2018, 157× baseline attention), for a German gender-identity law (2024–25, 39×) and, steadily but fading, for data protection. In Swiss debate the personal sense (care, disability, body) is the most common. *Evidence:* F8. **DE vs CH:** the national sense is Swiss, the identity sense German. *Confidence:* high.
- **Figures:** **F7** (*"Translators agree at the top of the ladder and scatter at the bottom"*), **F1** if not used in §1, **F8** as a sidebar.
- **[MB?]** Is *Entscheidungsgewalt* ever used positively for communities, or does it always read top-down? (In Europarl it clusters with "intergovernmental drift"; n = 80.)
- **[MB?]** The German *Mündigkeit* attaches to *der mündige Bürger / Verbraucher*. Is that a living political value in Germany and Switzerland today, or a Sunday-speech word?
- **[LF?]** Does *autodétermination* ever carry the personal sense in French (as *Selbstbestimmung* does in German), or is it always about peoples (Western Sahara, Timor in our data)?

### 4. Europe said "sovereign" first (≈450 words)

*Purpose:* test the "agentic → sovereign" drift and report the reversal honestly.

- **Claim:** There was no drift from agentic to sovereign in volume: the agent wave swamped everything in 2024–26 in every source we have (papers, HN, English news, Wikipedia). *Evidence:* F4. *Confidence:* high.
- **Claim:** In German and French the order was reversed. Tech-sovereignty vocabulary outnumbered agent vocabulary in papers every year 2016–2024 (German 5–55×, French 1.4–13×); agent terms only caught up in 2026. German-affiliated papers used "digital/data sovereignty" at 4× the US rate in 2018 and 8.5× in 2022; the US crossed each threshold 2–4 years later. *Evidence:* F6, FINDINGS §3–4. **EN too:** in English-language news (GDELT) tech-sovereignty phrases outnumbered agent phrases every year 2017–2023 (4.3× in 2022); agent overtook only in 2024 (F4). *Confidence:* high (papers, EN news); DE/FR news not available (rate-limited).
- **Claim:** Even Wikipedia shows the order. German and French had articles on digital sovereignty by 2015; English Wikipedia got *Digital sovereignty* only in Sep 2021 and *Sovereign AI* in Jul 2026. Public attention broke in May 2019 (DE) and Oct 2019 (FR, the Gaia-X month), but only in Jun 2025 in English. *Evidence:* FINDINGS §4 (pageviews, PELT changepoints). *Confidence:* high for dates; month-to-month lead–lag is not significant.
- **Claim:** France had a tech "souverain" a decade early: *cloud souverain* in *Le Monde* in 2011–12, twelve years before Nvidia's "every country needs sovereign AI" (Feb 2024). *Evidence:* F5 (Le Monde panel). *Confidence:* high.
- **Claim:** In English, "sovereign" is turning from a finance word into a tech word: finance fell from 54–65% to 18% of paper-title collocates and tech rose from 0 to ~23%; on Hacker News 82% of "sovereign ___" is now tech. **DE:** *souverän* mostly means "confident" (*souverän auftreten*). **FR:** *souverain* stays legal/political. *Evidence:* F5. *Confidence:* high (EN), medium (DE/FR).
- **Claim:** The direction of trade flipped: "sovereign" is now something US firms and the US government sell to states (OpenAI for Countries 2025; the White House "American AI stack" pitch, Feb 2026). Swiss parliament talks sovereignty, not agents: *digitale Souveränität* items rose sevenfold in 2025, and agent vocabulary is essentially absent. *Evidence:* FINDINGS §3, verification table. *Confidence:* high.
- **Claim:** The top rung is being defined by the bottom one. German policy writing and the Swiss Federal Council (Nov 2025) define digital sovereignty as *Handlungsfähigkeit*, the capacity to act. *Evidence:* OpenAlex sample; Swiss report (verified). *Confidence:* medium.
- **Figures:** **F6** (*"Europe named digital sovereignty years before the US did"*), **F5** (*"English 'sovereign' is turning from a finance word into a tech word"*). Optional: **F11** (*"French has always talked sovereignty"*).
- **[MB?]** Is the Swiss "sovereignty, not agents" pattern a choice (neutrality, the 2018 initiative's legacy) or just the parliamentary agenda? Does *digitale Souveränität* in Bern mean the state's capacity to act or the citizen's?
- **[BB?]** How do US vendors use "sovereign" in practice? Is it a compliance product (data residency) or a geopolitical one (national AI stacks)? Can we cite a published count of "sovereign AI" on earnings calls?
- **[LF?]** Does *IA souveraine* sound like marketing or like policy to a French ear? And does the everyday sense of *souverain* ("supreme", *remède souverain*) colour it?

### 5. The round trip: from *Nachhaltigkeit* to sovereignty-washing (≈300 words)

*Purpose:* the life-cycle template, then the prediction.

- **Claim:** *Nachhaltigkeit* (1713) → "sustained yield" → "sustainable development" (1987) → global buzzword. By 2022 the German and French Brundtland phrases (*nachhaltige Entwicklung*, *développement durable*) were ~50% below peak while English was still at its maximum. *Evidence:* F10. *Confidence:* high.
- **Complication (say it):** German *Nachhaltigkeit* itself has not tired (−5%). The template holds for the imported phrase, not the native root. *Evidence:* F10. *Confidence:* high.
- **Claim:** Plain *sovereignty* already shows the continental-first peak (FR 2000, DE 1994, EN 2017). Digital sovereignty is too young to have peaked in any language. *Evidence:* F10. *Confidence:* medium.
- **Claim:** The washing phase has a name already: 25 European cloud CEOs (via CISPE) warned the Commission against "sovereignty washing" in March 2026, before the Cloud and AI Development Act was proposed (June 2026). *Evidence:* The Register; heise. *Confidence:* high.
- **Figure:** **F10**, headline *"The word's home language tires of it first."*
- **[MB?]** Did *Nachhaltigkeit* come back into German as a branding word, as our framing assumes, or did it never leave forestry/administrative German? The data suggests the latter.

### 6. Closing: *Mündigkeit* and voluntary dependence (≈200 words)

*Purpose:* callback to Kant; end with the question, not an answer.

- **Claim:** Kant (1784) defined Enlightenment as leaving self-imposed *Unmündigkeit*, which he described as being unable to use one's own understanding without another's guidance (paraphrase; pick a published translation before quoting). English has no word for *Mündigkeit*: translators use "immaturity", "minority", "tutelage", and in Europarl six different words. *Evidence:* verification table; F7. *Confidence:* high.
- **Claim:** Delegating to agents is a choice about *Mündigkeit*, not about sovereignty. A state can own its whole stack while its citizens become less able to decide for themselves. *Evidence:* argument, not data. *Confidence:* speculative (an essay claim, flagged as such).
- **[MB?]** Does the "Material Anchor" piece want this line ("agency decay" ↔ voluntary *Unmündigkeit*)? Link lightly, as agreed.

---

## The prediction (pick one, or keep both)

1. **Quantitative.** *In 2027, the English tech-sovereignty family will grow faster than the agent family in research papers.* Check: OpenAlex exact-phrase rates per 10k English-language works (our `scripts/pull_openalex.py` families), 2027 vs 2026. In 2026, agent ×3.7 and sovereign-tech ×2.0 year-on-year. If the drift the thesis expected is real, it shows up as a reversal of these growth rates in 2027, measured with the same script on 31 Mar 2028.
2. **Institutional.** *By 31 Dec 2027, an official EU institution document (Commission communication, Parliament report or Council conclusions) will use "sovereignty-washing" or "sovereign-washing".* Check: EUR-Lex and European Parliament document search. As of Dec 2026 the term is used by industry (CISPE) but, as far as we found, not in an EU institutional text (UNVERIFIED: we did not search EUR-Lex exhaustively).

## What surprised us (mandatory)

1. **The direction was backwards.** German and French talked digital sovereignty first and are arriving at "agentic" now. Even English-language news carried more sovereignty than agent vocabulary until 2023 (F4, F6).
2. **"Agentic" changed hands in 2025, not with ChatGPT.** Even in 2024 three in four academic uses were still psychology (F3).
3. **The European Parliament never says "agency" in the human sense** (99.3% organisations). The paradox is an Anglo-American import (F7).
4. **German *souverän* mostly means "confident"**, so *souveräne KI* can read as "assured AI" (F5).
5. **The sustainability template fails for the native word.** *Nachhaltigkeit* hasn't tired; only the translated Brundtland phrase has (F10).

## Cut list (interesting, didn't fit)

- German Wikipedia has no article for *Selbstbestimmung* (redirects to *Autonomie*) or *Entscheidungsfreiheit* (redirects to *Freier Wille*).
- "Sovereign" as a generic brand word in self-published 2026 grey literature ("Sovereign Containment Architecture", "Sovereign Security Stack"); 18% of 2026 "sovereign AI" papers come from one serial record set.
- *Mitbestimmung* peaked in German books in 1974 and is down 80% (F2): the co-determination rung has faded in its home language.
- French "capacity" vocabulary (*agentivité*, *pouvoir d'agir*) grew from 1% to ~15% of French ladder mentions since 2000 (F11), so agency is arriving in French as a calque.
- India has the highest per-paper rate of "sovereign AI" in 2026 (0.39 per 10k).
- "Robot" comes from *robota*, forced labour (Čapek 1920): machines named for unfree work, now sold as agents.
- "Liberal" means opposite things in Washington and Zurich (FDR claimed the label in the 1930s): another transatlantic split, possibly for a footnote.
- *Informationelle Selbstbestimmung* (1983) vs "the right to be let alone" (Warren & Brandeis 1890): privacy as a power to exercise vs a space to retreat into.
- F2 (a century of ladder words) as a methods appendix.

## Sources

**Data (all pulled 15 Dec 2026; code in `scripts/`):** OpenAlex https://api.openalex.org · Google Books Ngram https://books.google.com/ngrams · Hacker News Algolia API https://hn.algolia.com/api · Wikimedia pageviews https://wikimedia.org/api/rest_v1/ · Europarl v8 via OPUS https://object.pouta.csc.fi/OPUS-Europarl/v8/moses/ · Swiss Parliament open data https://ws.parlament.ch/odata.svc/ · Gallicagram (Le Monde) https://shiny.ens-paris-saclay.fr/guni/ · GDELT DOC 2.0 https://api.gdeltproject.org/api/v2/doc/doc · Model: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2

**Verification (cited claims):**
- Carlowitz / Nachhaltigkeit: https://en.wikipedia.org/wiki/Hans_Carl_von_Carlowitz · https://www.waldwissen.net/de/lernen-und-vermitteln/forstgeschichte/300-jahre-sylvicultura-oeconomica · https://fao.org/4/i3364e/i3364e01.pdf · Grober, WZB 2007: https://hdl.handle.net/10419/50254
- Milgram agentic state: https://en.wikipedia.org/wiki/Milgram_experiment · https://forrt.org/open-social-psychology/chapter4.html
- Bandura 2001: https://pubmed.ncbi.nlm.nih.gov/11148297/
- Huang "sovereign AI", 12 Feb 2024: https://blogs.nvidia.com/blog/world-governments-summit/ · https://www.thestar.com.my/tech/tech-news/2024/02/12/nvidia-ceo-huang-says-countries-must-build-sovereign-ai-infrastructure
- Ng agentic workflows, Sequoia AI Ascent 2024: https://sequoiacap.com/article/ai-ascent-2024
- High agency: https://www.thenation.com/article/society/matthew-gallagher-silicon-valley-high-agency/ · https://theportal.wiki/wiki/High_Agency · https://www.inc.com/jessica-stillman/high-agency-is-the-new-hot-business-buzzword-heres-why-some-psychologists-hate-it/91156370
- Selbstbestimmungsinitiative: https://www.admin.ch/gov/en/start/documentation/votes/20181125/selbstbestimmungsinitiative.html · https://www.bj.admin.ch/fr/initiative-pour-l-autodetermination · https://www.parlament.ch/centers/documents/de/verhandlungen-17-046-2018-11-25.pdf
- Volkszählungsurteil 1983: https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/DE/1983/12/rs19831215_1bvr020983.html
- Warren & Brandeis 1890: https://en.wikipedia.org/wiki/The_Right_to_Privacy_(article)
- Selbstbestimmungsgesetz 2024: https://www.bpb.de/kurz-knapp/hintergrund-aktuell/555990/1-november-selbstbestimmungsgesetz-tritt-in-kraft/
- Kant translations: https://enlightenment.commons.gc.cuny.edu/files/2016/12/Kant-What-is-Enlightenment.pdf · https://philarchive.org/archive/FERATQ · https://germanhistorydocs.org/the-holy-roman-empire-1648-1815/immanuel-kant-quot-what-is-enlightenment-quot-1784
- Robot / R.U.R.: https://thereader.mitpress.mit.edu/origin-word-robot-rur
- Liberal: https://en.wikipedia.org/wiki/Liberalism_in_the_United_States · https://www.adamsmithworks.org/speakings/fdr-versus-liberalism-quotations-from-david-green-1987
- Agent etymology: https://www.etymonline.com/word/agent
- Bodin: https://plato.stanford.edu/entries/bodin/ · *remède souverain*: https://dictionnaire-academie.fr/article/A5R0817
- Gaia-X: https://www.computerbase.de/2019-10/europaeische-cloud-infrastruktur-bundesregierung-gaia-x/
- OpenAI for Countries: https://openai.com/global-affairs/openai-for-countries/ · https://openai.com/index/introducing-stargate-uae
- Mistral sovereign AI: https://mistral.ai/sovereign-ai/ · https://mistral.ai/news/regional-inference-open-models-new-compute/
- Sovereignty washing (CISPE, Mar 2026): https://www.theregister.com/2026/03/18/cispe_sovereignty_washing/ · https://www.heise.de/en/news/Cloud-25-European-CEOs-warn-EU-against-sovereignty-washing-11217755.html
- Cloud and AI Development Act (3 Jun 2026): https://oeil.europarl.europa.eu/oeil/en/procedure-file/pdf?reference=2026%2F0138%28COD%29 · https://www.globalpolicywatch.com/2026/06/the-eu-cloud-and-ai-development-act-in-depth/
- White House AI exports / sovereignty (Feb 2026): https://www.whitehouse.gov/releases/2026/02/u-s-promotes-ai-adoption-sovereignty-and-exports-at-india-ai-impact-summit/
- NIST AI Agent Standards Initiative: https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ai-agent-standards-federal-framework/
- Swiss digital sovereignty report / e-ID / Apertus: https://www.deza.eda.admin.ch/en/newnsb/2VPWG78YrVs4eAVeiklQx · https://www.swissinfo.ch/eng/swiss-politics/swiss-e-id-vote-digitalisation-must-serve-citizens-interests/89972123 · https://www.swissinfo.ch/eng/swiss-ai/switzerlands-uphill-climb-to-ai-sovereignty/90288140
- AI Continent Action Plan: https://digital-strategy.ec.europa.eu/en/factpages/ai-continent-action-plan
