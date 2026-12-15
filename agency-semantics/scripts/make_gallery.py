"""Build figures/index.html: every figure with its finding headline, caption, RQ tags and file links."""
import html
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

FIG = Path(__file__).parents[1] / "figures"
ITEMS = [
    ("F1_semantic_map", "F1 · hero", "The agent in 'agentic AI' is a long way from human agency; the state rungs coincide across languages, the person-scale words drift apart",
     "Contextual embeddings (~50 real sentences per term, multilingual MPNet), PCA to 2D. Grey lines join translations; darker = far apart.", "RQ5"),
    ("F3_agentic_senses", "F3", "'Agentic' was a psychology word for 30 years. AI took it over in 2025, not 2023",
     "OpenAlex sense audit (200 abstracts/yr, hand-audited) plus volume in each language and the English-loanword share in German and French papers.", "RQ1 · RQ8"),
    ("F4b_trait_vs_machine", "F4b", "The human trait rose with the machine: 'high agency' on HN went from ~7 comments a year to 128, and half now mention AI",
     "Hacker News comments and English papers; untranslated 'high agency' appears 0 times in German and French papers.", "RQ6b"),
    ("F7_translation_renderings", "F7", "Translators agree at the top of the ladder and scatter at the bottom: 'sovereignty' has one rendering, Mündigkeit and empowerment about six",
     "Europarl, 1.82 M EN–DE–FR sentence triples. Effective renderings = 2^entropy.", "RQ5"),
    ("F8_selbstbestimmung_spikes", "F8", "'Selbstbestimmung' is three words wearing one coat: a Swiss sovereignty vote, a German gender-identity law, and a fading data-protection sense",
     "German Wikipedia pageviews for three sense-specific articles; Swiss parliament speeches by sense.", "RQ6"),
    ("F4_agentic_vs_sovereign_grid", "F4", "No drift from 'agentic' to 'sovereign' in volume. In German and French papers 'sovereign' came first; Swiss parliament talks sovereignty, not agents",
     "Rows = language, columns = source; agent family vs tech-sovereignty family, log scales.", "RQ2"),
    ("F6_who_said_it_first", "F6", "Europe named digital sovereignty years before the US did; the agent vocabulary runs the other way",
     "OpenAlex by author-institution country, per 10k papers; first year above thresholds.", "RQ3"),
    ("F5_what_sovereign_modifies", "F5", "English 'sovereign' is turning from a finance word into a tech word; German 'souverän' mostly means 'confident'",
     "Collocates in OpenAlex titles (EN/DE/FR) and Le Monde phrases 1990–2022 ('cloud souverain' from 2011).", "RQ4 · RQ3"),
    ("F11_ladder_mix", "F11", "French has always talked sovereignty: a third of its ladder vocabulary; in 2026 all three languages tilt toward the top rung",
     "Share of ladder-rung mentions per year, by language (OpenAlex; Swiss parliament where available).", "within-language"),
    ("F10_sustainability_template", "F10", "The word's home language tires of it first: the Brundtland phrase is down ~50% in German and French, still at its maximum in English",
     "Google Books Ngram 1800–2022, each term indexed to its own peak; sustainability vs sovereignty vs digital sovereignty.", "RQ9"),
    ("F2_century_of_ladder_words", "F2", "Before AI, each language already leaned on different rungs",
     "Google Books Ngram, 1900–2022, per million words; one panel per concept.", "background"),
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
nav{columns:2;font-size:14px;margin:0 0 32px} nav a{display:block;text-decoration:none;padding:2px 0} nav a:hover{text-decoration:underline}
"""


def main():
    nav = "\n".join(f'<a href="#{fid}">{html.escape(tag)} — {html.escape(h[:90])}{"…" if len(h) > 90 else ""}</a>' for fid, tag, h, _, _ in ITEMS)
    body = []
    for fid, tag, head, cap, rq in ITEMS:
        if not (FIG / f"{fid}.png").exists():
            continue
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
