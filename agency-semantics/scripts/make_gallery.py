"""Build figures/index.html: every figure with its finding headline, caption, RQ tags and file links."""
import html
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

FIG = Path(__file__).parents[1] / "figures"
ITEMS = [  # (file id, tag, headline, caption, RQ, section)
    ("S5_where_the_words_meet", "Figure 8 · where the words meet", "Agency and sovereignty are starting to meet in English, at the self-published edge first; German and French papers have not followed",
     "Fused phrases ('sovereign agent' and kin) by year; share of papers on one vocabulary that also use the other, 2015–21 vs 2025–26.", "bridge", "main"),
    ("S4_what_agentic_kept", "Figure 2 · what 'agentic' kept", "Computer science took 'agentic' to mean acting on its own; it left out the will behind the act, and it names almost no one the agent acts for",
     "Share of sentences using 'agentic' that also use each cue, AI sense 2023–26 vs psychology sense, English papers.", "agency", "main"),
    ("F26_jobs_high_agency", "Figure 4 · job ads", "Startups ask people to be 'high agency' while they build 'agentic' software",
     "Hacker News 'Who is hiring?' posts, 2018–2026: product words vs people words; US vs Europe postings 2025–26.", "agency", "main"),
    ("F25_agentic_vs_agentic_ai_search", "Figure 5 · search", "Europe searches the bare English adjective too: 'agentic' outsearches 'agentic AI' everywhere, and only France grows a word of its own",
     "Google Trends weekly, one request per country: 'agentic' and 'agentic AI' vs the local words.", "agency", "main"),
    ("S1_handover", "Figure 1 · handover", "In one year, 'agentic' changed owners: a psychology word for decades became a software word in 2025",
     "Share of English research-paper uses of 'agentic' by sense, 2011–2026, with the moments that coincide with the crossing.", "agency", "main"),
    ("S2_one_way_mirror", "Figure 3 · one-way mirror", "A one-way mirror: research on human agency now looks at AI, research on AI agents barely looks back",
     "Human-agency papers that mention AI (right) vs AI-agent papers that mention human agency or human oversight (left), by year.", "agency", "main"),
    ("S3_atlantic_crossing", "Figure 9 · two words crossed the Atlantic", "Two words crossed the Atlantic in opposite directions, and Europe now writes more about both sovereignty and human agency than the US does",
     "Papers per 10,000 (with an abstract) by EU-27 vs US author institutions: sovereignty, human agency, digital sovereignty, AI agents.", "sovereignty", "main"),
    ("F23_one_way_mirror", "A · hypothesis panel", "Human-agency research now writes about AI, but AI-agent research almost never writes about human agency; the human appears as an overseer",
     "Share of papers mentioning each phrase: human-agency papers mentioning AI vs AI-agent papers mentioning human agency, oversight, a principal, sovereignty.", "H2", "appendix"),
    ("F24_sovereignty_by_country", "A · sovereignty by country", "Authors in Europe weigh sovereignty against agents 1.7 to 6 times more than US authors, whatever language they write in",
     "Tech-sovereignty ÷ AI-agent papers by author country, 2022 vs 2026.", "H3", "appendix"),
    ("F22_cultural_lag", "A · lag", "When 'agentic' took off in forums, papers, search, news and policy",
     "Monthly uses of 'agentic' by source type, each scaled to its own peak; dots mark the month each reached half its peak.", "agency", "appendix"),
    ("F18_pca_drift", "A · drift", "English walked from the psychology sense to the AI-agent sense over three years; German, French and Italian arrived at the end of the path",
     "Yearly average of research-paper sentences using the word, multilingual sentence embeddings projected with PCA.", "agency", "appendix"),
    ("F19_trends_by_country", "A · search, one scale", "Europe searches the English word: Germany and Italy type 'agentic AI', only France also searches its own word, and Germany arrived four months late",
     "Google Trends weekly, US / Germany / France / Italy / Switzerland on one shared scale, loanword vs local word.", "agency", "appendix"),
    ("F20_agency_does_not_translate", "Figure 6 · translation", "Translators rephrase 'agency', the public imports 'agentic' and 'agentic AI' whole (France excepted), and only the state word 'sovereignty' crosses every border intact",
     "English words fanning into French, German and Italian: human-sense 'agency' (TED, op-eds), 'agentic' (search), the rest (EU Parliament).", "agency", "main"),
    ("F21_german_words_holders", "Figure 7 · Matthias's words", "Matthias's three words name three different agents, and none of them is the local community",
     "Share of sentences using each German agency word that also name a person, local community, nation or state, EU, or firm (EU and Swiss Parliament).", "agency", "main"),
    ("F15_translation_fan", "A · translation (Europarl)", "The state words cross every border as one word; the person words fray in every language",
     "How EU Parliament translators rendered each English word in French, German and Italian, on the same Europarl sentences (EN–FR–DE–IT). Ribbon width = share.", "agency", "appendix"),
    ("F17_drift_tracks", "A4 · drift tracks", "English drifted, French flipped, German and Italian imported: 'agentic' reached the machine sense three ways",
     "Each dot is one year of research-paper sentences placed on a human ↔ machine meaning axis (multilingual embeddings); top: agentic/agentique/agentisch/agentico; bottom: the human-agency nouns.", "agency", "appendix"),
    ("F16_human_agency_vs_ai", "A1 · human agency vs AI", "Human agency is now written about against the machine: in English, 38% of papers on it mention AI, four times the German share",
     "Share of research papers using each language's human-agency words that also mention AI, 2016–2026 (OpenAlex).", "agency", "appendix"),
    ("F1_semantic_map", "F1 · hero", "The agent in 'agentic AI' is a long way from human agency; the state rungs coincide across languages, the person-scale words drift apart",
     "Contextual embeddings (~50 real sentences per term, multilingual MPNet), PCA to 2D. Grey lines join translations; darker = far apart.", "RQ5", "appendix"),
    ("F3_agentic_senses", "A2 · agentic senses", "'Agentic' was a psychology word for 30 years. AI took it over in 2025, not 2023",
     "OpenAlex sense audit (200 abstracts/yr, hand-audited) plus volume in each language and the English-loanword share in German and French papers.", "RQ1 · RQ8", "appendix"),
    ("U2_agent_framing", "A2 · agent framing", "The 'agent' almost never acts for anyone: acting on someone's behalf appears in at most 4% of sentences; papers talk oversight, US regulators talk risk",
     "Framing of every AI-agent sentence in papers (EN/DE/FR), Hacker News and the US Federal Register. Multi-label; hand-audited.", "beyond frequency", "appendix"),
    ("F12_translation_rope", "F12 · translation", "Souveränität crosses into English as one word; Mündigkeit and Entscheidungsgewalt fray into five or more",
     "Each German word is a rung; ribbons carry it into English, width = share of Europarl sentence pairs using that rendering. Rungs sorted by effective renderings (2^entropy).", "RQ5", "appendix"),
    ("F8_selbstbestimmung_spikes", "F8", "'Selbstbestimmung' is three words wearing one coat: a Swiss sovereignty vote, a German gender-identity law, and a fading data-protection sense",
     "German Wikipedia pageviews for three sense-specific articles; Swiss parliament speeches by sense.", "RQ6", "appendix"),
    ("F4_agentic_vs_sovereign_grid", "F4", "No drift from 'agentic' to 'sovereign': the order was the reverse, and Swiss parliament talks sovereignty, not agents",
     "Rows = language, columns = source (papers, online, English news, Swiss parliament); agent family vs tech-sovereignty family, log scales.", "RQ2 · RQ3", "appendix"),
    ("U1_whose_sovereignty", "U1 · usage", "Whose sovereignty? The state's in Swiss parliament, Indigenous nations' in US federal text, Europe's or the customer's on Hacker News",
     "Holder, counterpart and goal-vs-product framing of every tech-sovereignty sentence, by venue and language. Hand-audited.", "beyond frequency", "appendix"),
    ("T1_public_search", "T1 · public search", "Of five regions, Germany is the only one where people still search 'digital sovereignty' more than 'AI agents'",
     "Google Trends, monthly 2024–2026, agent terms vs sovereignty terms compared within one request per region (US, worldwide, FR, CH, DE).", "social layer", "appendix"),
    ("F10_sustainability_template", "F10", "The word's home language tires of it first: the Brundtland phrase is down ~50% in German and French, still at its maximum in English",
     "Google Books Ngram 1800–2022, each term indexed to its own peak; sustainability vs sovereignty vs digital sovereignty.", "RQ9", "appendix"),
    ("F14_genealogy", "F14 · beyond AI", "AI is the newest branch, not the root: food, Indigenous and energy sovereignty came first, and machine 'agents' had their first boom around 2003",
     "Google Books 1950–2022, one ribbon per phrase (height ∝ √frequency), EN/DE/FR; right column = growth in OpenAlex papers per 10k, 2022→2026.", "lens check", "appendix"),
    ("F13_agency_compass", "F13 · usage", "Whose sovereignty, and who acts? Hacker News moved from the customer's sovereignty to the state's; German papers leave the most room for the person",
     "x: share of named sovereignty holders that are private (person, firm, customer) vs collective (state, EU, community). y: share of AI-agent clauses with the agent as grammatical subject. Crosshairs = 95% Wilson intervals; inset = crypto-style vs AI/state sovereignty on HN.", "beyond frequency · crypto", "appendix"),
    ("F4b_trait_vs_machine", "F4b", "The human trait rose with the machine: 'high agency' on HN went from ~7 comments a year to 128, and half now mention AI",
     "Hacker News comments and English papers; untranslated 'high agency' appears 0 times in German and French papers.", "RQ6b", "appendix"),
    ("F5_what_sovereign_modifies", "F5", "English 'sovereign' is turning from a finance word into a tech word; German 'souverän' mostly means 'confident'",
     "Collocates in OpenAlex titles (EN/DE/FR) and Le Monde phrases 1990–2022 ('cloud souverain' from 2011).", "RQ4", "appendix"),
    ("F6_who_said_it_first", "F6", "Europe named digital sovereignty years before the US did; the agent vocabulary runs the other way",
     "OpenAlex by author-institution country, per 10k papers; first year above thresholds.", "RQ3", "appendix"),
    ("F11_ladder_mix", "F11", "French has always talked sovereignty: a third of its ladder vocabulary; in 2026 all three languages tilt toward the top rung",
     "Share of ladder-rung mentions per year, by language (OpenAlex; Swiss parliament by spoken language).", "within-language", "appendix"),
    ("F2_century_of_ladder_words", "F2", "Before AI, each language already leaned on different rungs",
     "Google Books Ngram, 1900–2022, per million words; one panel per concept.", "background", "appendix"),
    ("F7_translation_renderings", "F7", "Translators agree at the top of the ladder and scatter at the bottom: 'sovereignty' has one rendering, Mündigkeit and empowerment about six",
     "Europarl, 1.82 M EN–DE–FR sentence triples. Effective renderings = 2^entropy.", "RQ5", "appendix"),
    ("U3_who_acts", "U3 · usage", "Who acts? In German and French papers the AI agent is the actor in half its clauses; a human appears in only 6–21% of sentences about agents",
     "Dependency parses (spaCy EN/DE/FR) of every AI-agent sentence: actor, described, used/acted on, or named only.", "beyond frequency", "appendix"),
]
CSS = """
:root{--surface:#fff;--text:#191919;--text2:#666;--rule:#ececec;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--surface:#191919;--text:#efefef;--text2:#9c9c9c;--rule:#2a2a2a}
 figure img{background:#fff;border-radius:4px}}
body{margin:0;background:var(--surface);color:var(--text);font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:1180px;margin:0 auto;padding:32px 20px 64px}
h1{font-size:26px;margin:0 0 6px} .lede{color:var(--text2);max-width:820px;margin:0 0 28px}
figure{margin:0 0 44px;padding-top:20px;border-top:1px solid var(--rule)}
.tag{font-size:12px;color:var(--text2);letter-spacing:.04em;text-transform:uppercase}
h2{font-size:18px;margin:4px 0 6px;line-height:1.3} figcaption p{color:var(--text2);margin:0 0 12px}
img{width:100%;height:auto;display:block} a{color:inherit} .links{font-size:13px;color:var(--text2);margin-top:8px}
h2.sec{font-size:22px;margin:40px 0 8px}
nav{columns:2;font-size:14px;margin:0 0 32px} nav a{display:block;text-decoration:none;padding:2px 0} nav a:hover{text-decoration:underline}
"""

ORDER = ["S1", "S4", "S2", "F26", "F25", "F20", "F21", "S5", "S3"]  # outline order for the main figures; appendix keeps file order
ITEMS = sorted(ITEMS, key=lambda x: (x[5] != "main", ORDER.index(x[0].split("_")[0]) if x[0].split("_")[0] in ORDER else 99))


def main():
    nav = "\n".join(f'<a href="#{fid}">{html.escape(tag)} — {html.escape(h[:90])}{"…" if len(h) > 90 else ""}</a>' for fid, tag, h, _, _, _ in ITEMS)
    body = []
    last = None
    for fid, tag, head, cap, rq, sec in ITEMS:
        if not (FIG / f"{fid}.png").exists():
            continue
        if sec != last:
            body.append("<h2 class='sec'>Main figures</h2>" if sec == "main" else "<h2 class='sec'>Appendix: supporting frequency figures</h2>")
            last = sec
        body.append(f"""<figure id="{fid}"><div class="tag">{html.escape(tag)} · {html.escape(rq)}</div>
<h2>{html.escape(head)}</h2><figcaption><p>{html.escape(cap)}</p></figcaption>
<a href="{fid}.svg"><img src="{fid}.png" alt="{html.escape(head)}" loading="lazy"></a>
<div class="links"><a href="{fid}.svg">SVG</a> · <a href="{fid}.png">PNG</a> · <a href="{fid}.csv">data (CSV)</a></div></figure>""")
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The semantics of agency: figure gallery</title>
<meta name="claude:search" content="A scrolling gallery of research figures on how the words for agency, autonomy and sovereignty are used in English, German and French. Each figure has a one-line finding as its headline, a caption and links to its SVG, PNG and CSV data. Charts cover papers, Hacker News, Wikipedia, news, EU Parliament translations and the Swiss parliament."><style>{CSS}</style></head><body><main>
<h1>The semantics of agency: figures</h1>
<p class="lede">Draft figures for the think-tank post (EN / DE / FR, Swiss lens). Each headline states the finding; each figure links to its data. Numbers and caveats: FINDINGS.md. Argument skeleton: OUTLINE.md. Data pulled 15 Dec 2026; 2026 is year to date.</p>
<nav>{nav}</nav>
{''.join(body)}
</main></body></html>"""
    (FIG / "index.html").write_text(doc)
    print("gallery:", len(body), "figures")


if __name__ == "__main__":
    main()
