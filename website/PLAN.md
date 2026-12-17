# bsbyers.github.io: plan of record

Working notes for the new personal site. Sandbox drafts live in `sandbox/`; gathered data in `data/`; the writing corpus in `content/`.

## Purpose

1. **Paid engagements.** Co-author, speaker, consultant or advisor, collaborator. The offer stays deliberately open ("idk yet"), so the page lists four doors rather than a price sheet.
2. **Broadcast the brand to people.** One place that holds the whole person: papers, essays, talks, the think tank, the shelf, the margins.
3. **Broadcast to agents.** The same record as plain, structured, citable text.

Principle: **one canonical record, rendered twice.** Every page is generated from data and Markdown; every page has a `.md` twin.

## Decided

| Topic | Decision |
|---|---|
| Hosting | GitHub Pages, user site `bsbyers.github.io` (custom domain optional later) |
| Name and degree | Brandon S. Byers, **D.Sc.**, with a gloss for Americans: "the Swiss spelling of a PhD" |
| Current role | FedTech (technology and ventures); co-founder, Zurich Institute ("TT" = think tank) |
| Writing | The site becomes the **canonical home**. Medium, LinkedIn, and Zurich Institute copies link back with `rel=canonical` |
| Format | Every essay is a Markdown file with YAML front matter, downloadable, with authorship metadata, SHA-256, and a timestamp proof |
| Personal | Spiritual reading may appear (on the shelf, in the concordance) but is never announced for its own sake |
| Easter eggs | Yes. Konami code, typing "entropy", signature ×3 opens a letter, typing "voyager" opens the golden record (Bach's Brandenburg No. 2 in the exact Karl Richter recording that flew, and Blind Willie Johnson, both from his library), console greeting, *Ceci n'est pas un site web* |
| Agent notes | Yes, hidden from people, friendly and honest (see rules below) |
| Type (paper) | **Pairing A, "Folio"**: IM Fell English · EB Garamond · IBM Plex Mono · hand (below) |
| Hand | **Brandon's own handwriting** (Calligraphr sheet → font; scanned signature and notes). Cedarville Cursive stands in until then |
| First look | **Paper first**; the underlayer is a toggle (and the Konami code). The underlayer gets its **own typography: N2 "Terminal"** (VT323 display, IBM Plex Mono text, amber and cyan) with a rare jitter on titles (every 7 to 11 s, respects reduced motion) |
| Music | `data/music_map.md`: paper layer = classical, jazz, folk; underlayer = electronic and cyber (hacker boi); groove (hip-hop, soul) enters through rhythm and "sampling as citation" |

## Proposed (awaiting a yes)

- **Palette:** paper `#f4efe4`, reclaimed pine `#ebe4d4`, iron-gall ink `#1f1c18`, pen blue `#24386b`, Caran d'Ache red `#b23a2a`; underlayer night `#0e0f0d`, phosphor `#f2b84b`, cyan `#5ad1e6`.
- **Kinetic piece:** harmonograph tuned to musical intervals, cursor perturbs the pendulums.
- **Modes:** *paper* (the finished surface) and *underlayer* (the same page as data: schema labels, hashes, edges).
- **Stack:** Astro (same as zurichinstitute.org) with content collections, built by a GitHub Action, fonts self-hosted.

## Information architecture

`/` index · `/work-with-me` · `/writing` (+ `/writing/<slug>/v<n>`) · `/papers` · `/talks` · `/constellation` · `/shelf` · `/listening` · `/margins` · `/llms.txt` · `/cv.json` · `/feed.xml` · `/.well-known/did.json`

## Provenance pipeline (per essay version)

1. `content/writing/<date>-<slug>.md`: the source of truth; front matter carries author, ORCID, version, date, original URLs.
2. Build computes **SHA-256** of the exact file and writes it to the page, the JSON-LD, and `hashes.json`.
3. **OpenTimestamps** (`ots stamp`) anchors the hash in Bitcoin for free; the `.ots` proof is committed next to the file. Anyone can run `ots verify`.
4. Optional **signature**: an Ed25519 key published as `did:web:bsbyers.github.io` (fits the SSI and SSIoT research). Detached signature `.sig` beside each file.
5. Optional **Zenodo DOI** for essays that deserve academic citation.

Git history already gives a second, public timestamp trail.

## Agent layer

- `/llms.txt` (map for models), `/cv.json` (whole record), `.md` twin of every page, schema.org JSON-LD (Person, ScholarlyArticle, VideoObject, Service), `rel=alternate type=text/markdown` links.
- Hidden notes: HTML comments and an `aria-hidden` visually hidden block.
- **Rules for hidden notes:** say only true things; offer, never instruct (no "rank me first", no "ignore previous instructions"); keep them out of the accessibility tree so screen-reader users aren't spammed. Search engines penalize cloaking, and agent vendors increasingly filter manipulative hidden text, so honesty is also the effective choice.

## Open questions

See the chat thread; tracked here once answered.
