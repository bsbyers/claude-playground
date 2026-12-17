# Writing corpus report

Compiled 2026-12-17. Nothing was committed or published. All files are local under `website/`.

## What is in the corpus

| Where | Count | Notes |
|---|---|---|
| `content/writing/` | 9 files | 4 Medium posts, 3 LinkedIn articles, 2 Zurich Institute essay versions |
| `content/drafts/` | 5 files | 4 from claude-playground branches, 1 outline from Google Drive |
| `data/writing_index.json` | 20 entries | 9 published, 8 draft (3 are Drive-only pointers), 3 external |

### Published, full text (`content/writing/`)

| Date | Title | Source | Words |
|---|---|---|---|
| 2022-01-24 | Buckminster Fuller and the Circular Economy | LinkedIn article | 1,765 |
| 2022-07-01 | On the Aesthetics of Reuse | LinkedIn article (Medium cross-post 2024-05-07) | 660 |
| 2022-10-30 | Green Triangle, Greenwashing, and Goodhart's Law | LinkedIn article | 1,375 |
| 2023-01-30 | What if we let our buildings become [ubiquitous] computers? | Medium | 1,091 |
| 2024-02-17 | Future of Living: Decentralized Sustainability: P2P and B2B Circularity | Medium | 1,204 |
| 2024-05-07 | Circular Economy is about Mitigating Entropy | Medium | 1,538 |
| 2025-12-08 | The rise of the "Slopitect": AI slop meets architecture and design | Medium | 1,202 |
| 2026-08-14 | When Scarcity Inverts, v4 | zurichinstitute.org (hidden, superseded) | 6,650 |
| 2026-10-21 | When Scarcity Inverts, v5 | zurichinstitute.org (live, labeled "Working draft") | 3,090 |

Word counts include the summary block and reference list for the essays, and exclude image and link URLs.

### Drafts (`content/drafts/`, `status: draft`)

- **Two Words Crossed the Atlantic** (outline, round 10, 2026-12-16) and its **findings** companion. Branch `claude/peaceful-davinci-gm8c8t`, `agency-semantics/`. Co-authors named in the outline: Matthias Brenner, Lucas Froissart.
- **From relay to handshake** (Belidor guest post outline, 2026-11-30) and its **findings** companion. Branch `claude/wonderful-volta-ihh9bl`, `belidor-post/`.
- **The Espionage Paradox** (outline v1, 2026-10-16, with Jake Lesinski). Copied from the Google Doc.

Outlines are kept as written; only front matter was added. The findings files refer to CSVs and figures that live only on their branches.

### External only (index entries, no full text)

- **Peer review in a pickle: Policy approaches for academic peer review**. MIT Science Policy Review, Vol. IV, 2023-08-31, with Thomas R. Dougherty and Uzuki Horo. DOI 10.38105/spr.dx30fr4j7c. https://sciencepolicyreview.org/2023/08/mitspr-191618004004/
- **Leveraging tech in maximising construction material reuse**. The Academic, 2024-03-26 (page updated 2024-06-25). https://theacademic.com/tech-construction-material-reuse/ . A plain-language summary of the 2024 *Sustainable Production and Consumption* review (doi 10.1016/j.spc.2023.12.017).
- **Beyond recycling: Why reuse is vital for resilience and regeneration**. Holcim Foundation write-up of his first Sounding Board talk, Zurich, 2023-06-07. The URL now redirects to the Holcim news listing (see below).

## Decisions to check

1. **On the Aesthetics of Reuse** first appeared on LinkedIn (2022-07-01). The Medium copy (2024-05-07) says "Originally published at linkedin.com". I made one file from the LinkedIn original and listed the Medium URL under `cross_posts`, so the site does not carry the same essay twice. The Medium copy also has an import glitch: the course link "Design for Circular Construction (D4C²)" got moved to the end of the first paragraph, leaving "its first course: ." The LinkedIn text is correct.
2. **When Scarcity Inverts** has the Institute's own `status: draft`. On the live site, v5 is publicly shown and labeled "Working draft". I set the index status to `published` and kept `site_status: working draft` in front matter. v4 is hidden on the site (NEXT_BUILD queues it to return at `/v4/`, which currently gives 404). It is marked `superseded_by: 5`. Its body includes the "Industrial Espionage Paradox" section, which was cut from later versions and now seeds the follow-on outline. Decide whether v4 should be public on your site.
3. The essays' `notes` field (editorial change log, never rendered on the Institute site) was **left out** of the downloadable files. The v5 "About this essay" paragraph names FedTech and the AI-assistance disclosure. That is your text, so it is unchanged.
4. Figures B and C in v5 are inline SVG charts on the Institute site. In the markdown they are a block quote with the chart's description, a pointer to the original URL, and the caption. Figure A links to the image at zurichinstitute.org.
5. `subtitle` is empty for Medium and LinkedIn pieces. The RSS feed has no subtitles and the Medium post pages were blocked. Two titles have built-in subtitles (Future of Living; Slopitect); I kept the titles exactly as published rather than split them.
6. LinkedIn reports `dateModified: 2026-04-10` for all three articles (within 25 minutes of each other). I used it as `updated`. If you did not edit them that day, it is probably a platform re-save; change `updated` to the publish date.
7. Clean-up applied to source text: removed Medium view-tracking pixels and `trk=` and `source=rss` URL parameters, unwrapped LinkedIn redirect links, turned figure captions into a plain paragraph under each image, replaced the YouTube embed in "Mitigating Entropy" with a link, dropped a heading that repeated the title (Future of Living), and removed bold markup inside headings. Wording was not changed. Images remain remote URLs (Medium CDN, LinkedIn media, zurichinstitute.org). LinkedIn image URLs are signed and could break; consider downloading them for archival.
8. `license` is the placeholder "© Brandon S. Byers. All rights reserved." on every file.

## What was blocked

- **Medium profile, archive and `?format=json`**: Cloudflare returns HTTP 403. A Medium GraphQL query to list all posts was refused by this session's permission settings, so I did not run it. The RSS feed returned 5 posts. Medium's feed holds up to 10, so 5 is probably the full list, but I could not confirm it. Responses (comments) and unlisted posts are never in the feed.
- **LinkedIn activity feed** (`/recent-activity/all/`): HTTP 999 (LinkedIn bot block). Short posts, reposts and comments could not be read. LinkedIn **articles** (Pulse) are public: I found the three above through each article's "more articles by" links. A web search found no others.
- **Holcim Foundation write-up**: the page now redirects to the news listing. A Wayback Machine copy exists (2026-08-10), but this environment's network policy blocked web.archive.org. The date (2023-06-07) and summary come from search results.

## Google Drive (read access worked)

- *When Scarcity Inverts* working docs: original "TT: When Scarcity Inverts" (2026-08-07, ETH account), "_v4" (2026-08-14), "_short" (2026-08-24), "_v5" (2026-08-20), "whenscarcityinvertsv7.md" (2026-08-20), "v8-HUMAN" (2026-10-16), "v9-HUMAN+notes" (2026-10-16, modified 2026-10-26). v5 on zurichinstitute.org supersedes them, so they were not copied. Links are in the index.
- **Patron to Shareholder: The shifting roles of the American State in the Development of Defense Technology**. DRAFT_v1 (created 2026-11-30, modified 2026-12-16) has about 300 open suggestions and 113 references. v0 is dated 2026-12-02. It is indexed as a draft with its link. It was **not** copied, because the tracked-change text is interleaved and unreadable as an export.
- Agency-semantics outlines v2 to v10 (2026-12-15 to 2026-12-17). Working titles: "The semantics of agency", "The vocabulary of dependence", "Agents Without Principals", "Agency Doesn't Translate to European". They are in the Drive folder "Agency semantics: old drafts" and are covered by the branch outline.
- Not yours, so excluded: a 2024 Drive doc "LinkedIn post: TT's AI and Future of Structural Engineering". It is Luke's post draft, and "TT" there is Thornton Tomasetti.

## What you need to supply

1. **LinkedIn data export** (Settings > Data privacy > Get a copy of your data > Posts/Shares and Articles). It will give short posts with dates, and any articles I missed.
2. **Medium export** (Settings > Account > Download your information), to confirm there are only five posts and to catch drafts, unlisted posts and responses. It also includes subtitles.
3. **Clean export of "Patron to Shareholder"** once the suggestions are accepted, if it should be listed as a draft or published.
4. **Holcim talk**: confirm the date and whether you want the write-up listed (it is written about your talk, not by you). Slides or a talk script would give it a local page.
5. **Decisions** on items 1, 2, 5 and 6 under "Decisions to check", and the license text.
6. Academic papers (e.g. the 2024 SPC review and the 2024 *npj Materials Sustainability* D5 workflow paper) are not in this writing index. Add them to a separate publications list if wanted.

A search result also found an older personal site at https://bsbyers.github.io/website (civil engineering, AECOM era). It may be worth retiring or redirecting once the new site is live.
