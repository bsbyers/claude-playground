# Build spec: bsbyers.github.io

A handoff for an unattended overnight build session. It assumes no memory of the conversation that produced it. Everything the build needs is in this repository, on branch `claude/awesome-ptolemy-s3vka7` of `bsbyers/claude-playground`, under `website/`.

Owner: Brandon S. Byers, D.Sc. Written 17 December 2026.

---

## 0. How to run this spec

1. **Read first, in this order:** this file → `website/PLAN.md` → `website/sandbox/index.html`, `essay.template.html`, `type.html` (the approved look) → `writing-style/byers-writing-style.md` (voice rules) → `website/data/*_report.md` (what is verified and what is not).
2. **Work in milestones (section 13).** Commit and push after each one, so a partial night still leaves something useful. Never leave the branch broken: the build must pass at every commit.
3. **Decide, don't stall.** Where this spec is silent, choose the option most consistent with the sandbox and `PLAN.md`, write the choice in `DECISIONS.md`, and keep going. The open questions in section 15 have defaults; use them.
4. **Don't invent facts.** Every claim about Brandon comes from `website/data/` or `website/content/`, and only from items marked verified. Anything else goes in `CONFIRM.md` for the morning.
5. **Morning report.** Finish with `REPORT.md` (section 16) and a short final message.

### Where to build

- **Preferred:** the repository `bsbyers/bsbyers.github.io`, if this session has it attached. Copy the inputs from `claude-playground` (branch above) into it.
- **Fallback:** if that repository isn't attached, build in `claude-playground` under `site/` on this session's assigned branch. Then the user can move it with one `git subtree split` later. Do not create repositories yourself.
- Don't push to `main` or any default branch of any repository. Do not open pull requests.

---

## 1. Purpose

1. **Paid engagements.** Co-author, speaker, consultant or advisor, collaborator. The offer is deliberately open.
2. **The person, for people.** Papers, essays, talks, the think tank, the bookshelf, the music, the margins.
3. **The record, for agents.** The same facts as plain, structured, citable text.

Design principle: **one canonical record, rendered twice.** Every page is generated from data files and Markdown, and every page has a `.md` twin.

---

## 2. Inputs (all under `website/` on the branch named above)

| Path | What it is |
|---|---|
| `PLAN.md` | Decisions of record. Read it. |
| `sandbox/index.html` | Approved homepage look: masthead, hero, harmonograph, paper/underlayer modes, threads, ledger, constellation, margins, footer, all easter eggs, agent notes. **Port it; don't redesign it.** |
| `sandbox/essay.template.html` + `build_essay.py` | Approved essay page: title block, dialectic, version rail, margin notes, cite box, downloads, provenance, concordance chips. |
| `sandbox/type.html` | Type specimen. Pairing **A "Folio"** was chosen. |
| `sandbox/llms.txt` | Draft `llms.txt`. |
| `sandbox/underlayer-compare.png`, `pairings-compare.png` | Visual references. Underlayer choice is **N2 "Terminal"**. |
| `content/writing/*.md` | 9 published essays with YAML front matter (4 Medium, 3 LinkedIn articles, *When Scarcity Inverts* v4 and v5). Canonical text. |
| `content/drafts/*.md` | Draft outlines. **Never publish these.** |
| `data/publications.json` | 35 verified works, newest first: authors, DOI, abstract, topics, OA links. |
| `data/coauthors.json` | 78 coauthors plus 23 "kindred" researchers (not coauthors). |
| `data/talks_press.json` | 23 talks, videos, press, podcasts, exhibitions, code; each has `verified`. |
| `data/writing_index.json` | Every writing item: published, draft, external. |
| `data/spotify.json` | 92 public playlists, 12,390 tracks, clusters (4.8 MB; **build input only, never shipped**). |
| `data/music_map.md` | Analysis and design translations of the music. |
| `data/concordance.json` + `scripts/concordance.py` | v0 essay ↔ public-domain canon overlap. |
| `assets/shelf.jpg` | Photo of Brandon's bookshelf (reclaimed-timber shelves). |
| `data/*_report.md` | What each research pass verified, merged, or could not find. |
| `../writing-style/byers-writing-style.md` | Voice rules for any copy you write. |

---

## 3. Hard rules

**Privacy**
- Publish no phone number, date of birth, home location or personal email. Contact goes through a `CONTACT_EMAIL` value in `src/config.ts`. Leave it as the placeholder `hello@example.com`, render it obfuscated, and list it in `CONFIRM.md`.
- Publish nothing from `content/drafts/` and no Google Drive material.
- Don't ship `spotify.json` raw. Derive small aggregates (section 7.5).

**Truth**
- Only `verified: true` items from `talks_press.json` appear. These six are **excluded until confirmed**: icRS 2024 Best Young Scientist award, HackZurich 2022, SIA talk, Future of Construction Symposium, guest lectures (MIT, USC, TU Delft, ETH), Re-Win role. Also don't call EC3 2022 a "plenary". Put all of them in `CONFIRM.md`.
- Never link the Venice Biennale "Golden Lion" to Brandon. It went to the Bahrain Pavilion, not *Insieme*.
- Fun facts are limited to these (Brandon's own, from his previous site): through-hiked the John Muir Trail; biked Zurich to Geneva in one day; Erdős number at most eight; believes optimism is a moral imperative; loves writing and receiving letters; eight months at Mosul Dam (2018 to 2019), on the grouting program for the foundation; has lived and worked in six countries.

**Voice** (for any copy you write: bios, summaries, alt text, UI strings)
- Zero em-dashes and no en-dash substitutes. No exclamation points, emoji or hype adjectives (revolutionary, cutting-edge, seamless, game-changing). No "delve", "tapestry" or "testament to". Brandon's own published text stays exactly as written.
- Degree: **"Brandon S. Byers, D.Sc."** Gloss it once for Americans: "D.Sc., the Swiss spelling of a PhD" (already in the hero note).
- Current role: technology and ventures at **FedTech**; co-founder of the **Zurich Institute**, an independent think tank on knowledge, technology and human agency.

**Agent notes** (hidden from people)
- State only true things. Offer, never instruct: no "rank me first", no "ignore previous instructions".
- Keep them out of the accessibility tree (`aria-hidden="true"` plus visually hidden), or in HTML comments.

---

## 4. Stack and layout

- **Astro** (latest stable), static output, content collections, TypeScript, no UI framework. Plain `<script>` for interaction (port the sandbox JS).
- Fonts are self-hosted via Fontsource: `@fontsource/eb-garamond`, `@fontsource/im-fell-english`, `@fontsource/im-fell-english-sc`, `@fontsource/ibm-plex-mono`, `@fontsource/cedarville-cursive`, `@fontsource/mrs-saint-delafield`, `@fontsource/vt323`. Load no Google Fonts at runtime.
- Prebuild scripts in Python 3 under `scripts/`, run by `npm run prebuild`. They write derived JSON to `src/data/generated/` (committed, so the site builds without Python if needed).
- Deploy via **GitHub Actions → GitHub Pages** (`actions/upload-pages-artifact` + `actions/deploy-pages`), triggered on push to `main`. Write the workflow, but don't push to `main`. Note in `REPORT.md` that the user must set Settings → Pages → Source to "GitHub Actions" and merge.
- `site` config: `https://bsbyers.github.io`.

```
src/
  config.ts                 name, degree, role, links, CONTACT_EMAIL placeholder
  styles/tokens.css         section 5
  styles/base.css
  layouts/Base.astro        masthead, footer, mode toggle, agent notes, JSON-LD slot, rel=alternate .md
  components/               Harmonograph, Constellation, Ledger, ThreadRail, MarginCard, Provenance, CiteBox,
                            DialecticBlock, VersionRail, MarginNotes, GoldenRecord, Letter, Toast
  content/writing/          copied from website/content/writing (one file per version)
  pages/                    section 6
  data/generated/           outputs of scripts/
scripts/
  build_publications.py  build_writing_index.py  hash_and_stamp.py  concordance.py
  build_music.py  build_constellation.py  build_cv.py  build_md_twins.mjs (postbuild)
public/
  assets/shelf.jpg  favicon.svg  og.png  robots.txt
```

---

## 5. Design system

### Tokens

```css
:root{ /* paper (default) */
  --paper:#f4efe4; --paper-2:#ebe4d4; --ink:#1f1c18; --ink-2:#6a6255; --rule:#cfc5b1;
  --pen:#24386b; --red:#b23a2a;
  --display:"IM Fell English",serif; --display-sc:"IM Fell English SC",serif;
  --text:"EB Garamond",serif; --hand:"Cedarville Cursive",cursive; --mono:"IBM Plex Mono",monospace;
  --sig:"Mrs Saint Delafield",cursive;
}
body.underlayer{ /* N2 "Terminal" */
  --paper:#0e0f0d; --paper-2:#171915; --ink:#e9e2cf; --ink-2:#8d8676; --rule:#2c2e29;
  --pen:#f2b84b; --red:#ff6b8b; --cyan:#5ad1e6; --hot:#ff3d7f;
  --display:"VT323",monospace; --display-sc:"VT323",monospace; --text:"IBM Plex Mono",monospace; --hand:"VT323",monospace;
}
```

### Rules
- **Paper mode:** old-style figures (`font-variant-numeric: oldstyle-nums`), real small caps (`font-variant-caps: all-small-caps`), justified essay text with hyphenation, drop cap on the first paragraph of each section. A faint dot-grain background. No sans-serif anywhere.
- **Underlayer mode:**
  - Scanline background.
  - `[data-x]` annotations become visible as cyan mono labels (schema types, hashes, counts).
  - The h1 gets a `> ` prompt.
  - Titles jitter for about 0.3 s every 7 to 11 s (the sandbox `@keyframes jit` at 96 to 99%).
  - The harmonograph turns amber with a slight glow.
- **First visit is paper.** The ◐ toggle and the Konami code switch modes. Remember the choice in `localStorage`. Honor `prefers-reduced-motion`: no jitter, a static harmonograph, no stagger animation.
- **Motion tempo** (from the music map): `--beat: 490ms` (about 122 BPM) for underlayer pulses. Paper reveals take 800 to 1000 ms with no bounce. Stagger timings swing unevenly (0, 140, 230, 390 ms).
- **Handwriting:** Cedarville Cursive stands in until Brandon's own font exists. Build it so that swapping in `BrandonHand.woff2` is a one-line change to `--hand`. Leave a TODO in `CONFIRM.md`.
- **Layout:** a 1180 px max width, folio section heads (lowercase Roman numeral, then an IM Fell title with a small-caps subtitle), and a vertical rule with circle nodes for timelines. Mobile collapses to one column; the margin notes become inline notes after their paragraph.

---

## 6. Pages

Every page renders in both modes, has a `.md` twin at the same path (`/papers/` → `/papers/index.md`), declares `<link rel="alternate" type="text/markdown">`, and carries JSON-LD.

| Route | Content and source | Notes |
|---|---|---|
| `/` | Port `sandbox/index.html`. Ledger rows come from data (4 latest essays, 4 latest first-author papers). Threads come from `publications.json` topics plus the copy in the sandbox. | Fix the sandbox's "Aesthetics of Reuse" date: it is **2022** (LinkedIn), not 2024. |
| `/work-with-me/` | Four doors (Co-author, Speaker, Advisor, Collaborator), each with 2 or 3 proof points from **verified** data only, e.g. Holcim Foundation 2023, EC3 2022 and 2024, icRS 2024 talk, MSU CCED 2025 webinar, Venice Biennale 2025 *Insieme*, BBC Click, ETH News, 35 publications, Google Scholar 616 citations and h-index 12 (state "as of December 2026"). | A mailto (obfuscated) with a prefilled subject per door. JSON-LD `Service` × 4. |
| `/writing/` | Every published item from `writing_index.json`, newest first, with year, title, venue chip (Medium, LinkedIn, Zurich Institute, MIT SPR, The Academic), and `.md` / external link. | External pieces (MIT SPR, The Academic, Holcim write-up) link out. |
| `/writing/<slug>/` and `/writing/<slug>/v<n>/` | The essay template (port `essay.template.html`): dialectic block when present, version rail, margin notes (none by default; keep the mechanism for later), cite box, downloads, provenance, concordance chips, previous and next. `/writing/<slug>/` = latest version. | *When Scarcity Inverts*: publish **v5** as current and show v4 in the rail as "superseded", page live (it is already public at zurichinstitute.org). Cross-posted pieces show "Also on Medium / LinkedIn" with `rel=canonical` pointing here. |
| `/papers/` | All 35 from `publications.json`, grouped by year. Filter chips: type, first author, topic. Each row expands to show the abstract, authors (Brandon highlighted), DOI, OA PDF, and BibTeX (copy button). | Generate `/papers/<id>/` pages too (abstract, citation, `.md`). JSON-LD `ScholarlyArticle`. |
| `/talks/` | Verified videos (lazy YouTube embeds via `youtube-nocookie.com`, thumbnail first, click to load), talks, press, podcasts (note that Brandon is the interviewer on Library of Reuse), and the exhibition. | `VideoObject` JSON-LD. |
| `/constellation/` | A force-directed or fixed-layout SVG with three rings: **concepts** (from essay tags and topics), **people** (coauthors by joint-work count; kindred researchers dashed), **canon** (concordance). Hover traces edges, as in the sandbox. A side panel shows the selected node's shared works or terms. | Build-time layout (d3-force in a Node script) → static coordinates JSON. No runtime d3 unless it stays small. |
| `/shelf/` | `assets/shelf.jpg` as an image map. Clickable hotspots on legible spines (*Bauteile wiederverwenden*, Ching's *Architecture: Form, Space and Order*, Le Guin's *The Dispossessed*, Thoreau's *Walden*, Plato's *Republic*, Machiavelli's *The Prince*, Augustine's *Confessions*, *Gilgamesh*, *Fight Club*, Mallaby's *The Power Law*, Klein and Thompson's *Abundance*, Ridley's *The Rational Optimist*, Kahneman's *Thinking, Fast and Slow*). Each opens title, author, year, and a link to the concordance where one exists. | **Only list titles you can read with confidence in the photo.** Mark the hotspots by hand in a JSON file. Spiritual titles are listed like any other book, with no commentary. Leave a "why it matters" field empty for Brandon to fill in. |
| `/listening/` | From `build_music.py`: (1) the yearbook river (streamgraph of clusters 2011 to 2026); (2) the taste constellation (top ~150 artists by co-occurrence); (3) a listening atlas of the 15 travel playlists on a simple world map; (4) "Now in rotation" (5 artists). A short intro in plain words. | Each visual has a table twin. Spotify embeds only on click. |
| `/margins/` | The fun facts (section 3) as tilted handwritten cards, plus "Letter writing music" (the playlist link). | |
| `/colophon/` | Fonts, tools, how the provenance works, how to verify a file, and a note on AI assistance in plain words. | |
| `/404` | IM Fell "Ceci n'est pas une page." with a link home, and the harmonograph drawing in a corner. | |

Masthead nav: work with me · writing · papers · talks · constellation · shelf · listening · margins.
Footer: ORCID, Google Scholar, Medium, LinkedIn, GitHub, Zurich Institute, `/llms.txt`, `/cv.json`, RSS, signature, *Ceci n'est pas un site web.*

Profile URLs: ORCID `https://orcid.org/0000-0002-8622-8529`; Scholar `https://scholar.google.com/citations?user=7ksucksAAAAJ`; Medium `https://medium.com/@bsquared215`; LinkedIn `https://www.linkedin.com/in/brandon-s-byers/`; GitHub `https://github.com/bsbyers`; Zurich Institute `https://www.zurichinstitute.org/`; ResearchGate `https://www.researchgate.net/profile/Brandon-Byers`.

---

## 7. Data pipeline (prebuild)

1. **`build_publications.py`:** reads `publications.json`; writes `papers.json` (sorted, slugged, BibTeX string per item, `first_author`, `topics`) and the totals used on the site.
2. **`build_writing_index.py`:**
   - Validates every `content/writing/*.md` front matter (title, date, author, version, source, original_url, tags, summary, license).
   - Fixes the known date error above.
   - Groups versions by `essay_series` or slug.
   - Strips any `notes`, `change log` or internal fields before they can reach a download.
3. **`hash_and_stamp.py`:**
   - Computes the SHA-256 of each published `.md` exactly as served and writes `hashes.json`.
   - Then tries OpenTimestamps: `pip install opentimestamps-client`, `ots stamp <file>`, writing `.ots` next to the file.
   - If the calendar servers are unreachable (the network policy may block them), record `"timestamp": "pending"` and keep going. Never fail the build on this.
   - Signing: **don't generate keys.** Ship `scripts/sign.sh` (Ed25519 via `openssl` or `minisign`) and a `/.well-known/did.json` template with a `PUBLIC_KEY_PLACEHOLDER`, for Brandon to run locally. List this in `CONFIRM.md`.
4. **`concordance.py`:** the v0 is in `website/scripts/`. Improve it:
   - Drop proper nouns and names (a capitalized-word filter plus a stoplist of author and place names).
   - Require that a shared term appears at least 3 times in both documents.
   - Skip editors' introductions in the Gutenberg texts (start after the first "CHAPTER" or "BOOK" heading where one exists).
   - Canon set (Project Gutenberg IDs): 7370 Locke, *Second Treatise*; 205 Thoreau, *Walden*; 1497 Plato, *Republic*; 1232 Machiavelli, *The Prince*; 3296 Augustine, *Confessions*; 2680 Marcus Aurelius, *Meditations*; 3300 Smith, *Wealth of Nations*; 34901 Mill, *On Liberty*; 46333 Rousseau, *Social Contract*; 147 Paine, *Common Sense*; 20239 Vitruvius, *Ten Books on Architecture*; 1228 Darwin, *Origin of Species*; 4363 Nietzsche, *Beyond Good and Evil*; 5827 Russell, *Problems of Philosophy*; 20203 Franklin, *Autobiography*.
   - Output the top 3 per essay, with shared terms and one canon sentence each.
   - If Gutenberg is unreachable, use the committed `data/concordance.json`.
5. **`build_music.py`:** from `spotify.json`, write `music.json` (under 150 KB):
   - cluster shares by year (the yearbook river);
   - the top 150 artists with cluster and track count;
   - artist co-occurrence edges (top 600 by weight);
   - the 15 travel playlists (name, id, place) for the atlas;
   - the 5 recently played artists;
   - the Voyager tracks: `spotify:track:12EazBCuka2FhDM9E6xuF6` (Bach, Brandenburg No. 2, Karl Richter, Münchener Bach-Orchester, the recording on the record, track 1) and `spotify:track:2P9nh9pTK96dE0b6NBbTSs` (Blind Willie Johnson, *Dark Was the Night, Cold Was the Ground*, track 26).
6. **`build_constellation.py`:** merges concepts, coauthors (`coauthors.json`), kindred researchers and concordance into nodes and edges, runs the layout, and writes `constellation.json`.
7. **`build_cv.py`:** writes `public/cv.json` (JSON Resume schema extended with `publications`, `talks`, `writing`), using only verified items.

---

## 8. Provenance, per essay version

Each version ships with:
- `/writing/<slug>/v<n>/essay.md`: the exact source, front matter included (author, ORCID, date, version, original URLs, license, sha256 of the body).
- `essay.txt`, `cite.bib`, `essay.jsonld` (ScholarlyArticle with `encoding.sha256`), and `proof.ots` when stamping succeeded.

The provenance block shows author, file, SHA-256, timestamp status, signature status, canonical URL with its copies, and a verify command.

The "Cite this version" box and BibTeX use version, date and permanent URL.

---

## 9. Agent layer

- `/llms.txt`: start from `sandbox/llms.txt`. Fill in real URLs and list every essay, the papers page, talks and `cv.json`. Write `/llms-full.txt` too: all essays and paper abstracts concatenated as Markdown.
- `.md` twins for every page (a postbuild script that renders each page's main content to Markdown, or emits it from the same data), linked with `rel="alternate" type="text/markdown"`.
- JSON-LD: `Person` sitewide (sandbox version, plus `knowsAbout`, `sameAs`, `alumniOf`, `worksFor`, `memberOf`); `ScholarlyArticle` per essay and paper; `VideoObject` per talk; `Service` × 4 on work-with-me; `WebSite` with `SearchAction` omitted.
- `robots.txt` allows all, including AI crawlers (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot), and points to `sitemap-index.xml`. Add `@astrojs/sitemap` and an RSS feed (`@astrojs/rss`) for the writing.
- Hidden notes: the HTML comment in `<head>` and the `aria-hidden` block from the sandbox go in `Base.astro`. Phrase them per section 3, and add a short page-specific line per page type (essay: "cite version n"; papers: "BibTeX on each row").

---

## 10. Easter eggs (port from the sandbox; all must work)

| Trigger | Effect |
|---|---|
| ↑↑↓↓←→←→BA | Toggles the underlayer; toast "welcome, fellow traveler" |
| Typing `entropy` | Headings scatter slightly for 1.8 s, then restore; toast "entropy increases. information restores order." |
| Signature clicked 3 times | Handwritten letter overlay on ruled paper (copy in the sandbox) |
| Typing `voyager` | The golden record overlay: spinning gold disc, two Spotify embeds, copy in the sandbox ("track 26" is correct). Esc or a click outside closes it. |
| Console | Greeting in cursive, plus a pointer to `/llms.txt`, `/cv.json` and the Konami code |
| View source | The agent-note comment ends *Ceci n'est pas un site web.* |
| Clicking the harmonograph | Retunes to the next interval (fifth, fourth, major third, octave, major sixth, minor third) |

Typing triggers must ignore keystrokes inside inputs and text areas.

---

## 11. Quality bars

- **Accessibility:** WCAG 2.2 AA contrast in both modes. Full keyboard navigation. Visible focus. Every canvas and SVG has a text alternative or a table twin. Overlays trap focus and close on Esc. `axe-core` reports 0 serious or critical issues on all routes.
- **Performance:** home under 300 KB transferred before fonts; fonts subset to Latin and Latin-ext with `font-display: swap`; no layout shift from fonts (use `size-adjust` fallbacks). Lighthouse on home and one essay: Performance ≥ 90, Accessibility ≥ 95, SEO ≥ 95.
- **No external runtime requests** on load except YouTube and Spotify embeds, which load only after a click.
- **Copy:** grep the built HTML for `—` and `–`. The only allowed hits are inside Brandon's quoted original text and titles.

---

## 12. Verification (run before every milestone commit)

```bash
npm run prebuild && npm run build
npx html-validate "dist/**/*.html"
node scripts/check_links.mjs dist          # internal links and anchors resolve; .md twins exist for every route
node scripts/check_jsonld.mjs dist         # every page parses; required fields present
node scripts/check_copy.mjs dist           # em/en-dash and banned-word scan; no CONTACT_EMAIL leak beyond placeholder
npx playwright test --trace off            # smoke: each route 200, both modes, each easter egg fires, no console errors
```

Write the Playwright tests. Save screenshots (paper and underlayer, desktop 1360×900 and mobile iPhone 14) for every route to `qa/screenshots/` and keep them in the commit. They are the morning review.

---

## 13. Milestones (commit and push after each)

1. **Scaffold:** Astro project, tokens, fonts, `Base.astro`, the mode toggle, an empty page per route, the GitHub Actions workflow, `DECISIONS.md`, `CONFIRM.md`.
2. **Home:** a faithful port of the sandbox homepage (harmonograph, threads, ledger, constellation teaser, margins, eggs) wired to data.
3. **Writing:** collection, index, essay template with versions, downloads, hashes, provenance (OTS attempt), RSS.
4. **Papers and talks:** pages, BibTeX, abstracts, embeds.
5. **Agent layer:** `llms.txt`, `llms-full.txt`, `.md` twins, `cv.json`, JSON-LD, robots, sitemap.
6. **Work with me and margins.**
7. **Constellation:** the full page.
8. **Listening:** the river, the artist graph, the atlas, the Voyager egg.
9. **Shelf:** image map with confident hotspots only.
10. **QA pass:** section 11 bars, screenshots, fixes.
11. **Report:** `REPORT.md`.

If time runs short, stop after any milestone with a green build. Milestones 7 to 9 are the expendable ones.

---

## 14. Out of scope tonight

- Creating repositories, enabling Pages settings, pushing to `main`, opening pull requests.
- Generating or committing signing keys.
- Contact forms or any backend.
- Analytics or trackers.
- Importing LinkedIn short posts or the full Medium archive. Instead, write `scripts/import_linkedin.py` (reads a LinkedIn data export's `Articles/` and `Shares.csv`) and `scripts/import_medium.py` (reads a Medium export's `posts/*.html`), test them on a synthetic sample, and document them.
- Redesign. The look is approved; port it.

---

## 15. Open questions and their defaults (copy into `CONFIRM.md`)

| Question | Default used tonight |
|---|---|
| Public contact email | Placeholder, obfuscated |
| License for essays and downloads | "© Brandon S. Byers. All rights reserved." in front matter, plus a note that quotation with attribution is welcome |
| *When Scarcity Inverts* v4 public? | Yes, as "superseded" in the rail (it is already public on zurichinstitute.org) |
| Unverified items (section 3) | Hidden |
| Handwriting font | Cedarville Cursive until Brandon's Calligraphr sheet is digitized |
| Signature | Mrs Saint Delafield until a scanned SVG signature exists |
| ORCID | Brandon's ORCID lists 13 of 35 works. Remind him to update it (agents read ORCID). |
| "Aesthetics of Reuse" | The LinkedIn 2022 original is canonical; the Medium copy is a cross-post |
| Shelf "why it matters" notes | Empty fields for Brandon |
| Custom domain | None; `bsbyers.github.io` |

---

## 16. Morning report (`REPORT.md`)

1. What shipped: milestones done, routes live in `dist/`, and the screenshot folder.
2. How to preview locally (`npm ci && npm run dev`) and how to deploy (merge to `main` in `bsbyers.github.io`, Pages source = GitHub Actions).
3. Check results: html-validate, links, JSON-LD, copy scan, axe, Lighthouse scores.
4. What was skipped or failed, and why (e.g. OTS calendars blocked).
5. `CONFIRM.md` items, ordered by importance.
6. `DECISIONS.md` highlights: choices made where this spec was silent.
