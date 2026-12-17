# Music map: what the Spotify profile says, and what it means for the site

Source: public Spotify profile `128892350` ("Brandon Byers"), fetched 2026-12-17. Raw data is in `data/spotify.json`. The method is at the end of this file.

## At a glance

| | |
|---|---|
| Public playlists | 92 (90 his own, 1 Spotify-generated, 1 owned by Cameron Byers) |
| Track entries captured | 12,390 (91 of 92 playlists complete) |
| Unique tracks in his own playlists | 8,762 |
| Unique artists | 5,697 |
| Profile | 84 followers, following 549 |
| "Recently played" on the profile when fetched | Rival Consoles, Lorn, Ryder Spot, OGRE Sound, VØJ (all dark, cinematic electronic) |
| Median release year | 2015 (classic jazz, blues, and the 60s and 70s pull the tail back to 1928) |
| Median tempo | 117 BPM; 51% of tracks are in a minor key |
| Oldest recording | Blind Willie Johnson, "Dark Was the Night, Cold Was the Ground" (1928) |

The library is organised in a deliberate way. There are two kinds of playlist:

1. **The yearbook.** "T-i-t-o" ("This is the one") runs every year from 2011 to 2026 with 200 to 516 tracks each, plus "Your Top Songs 2021". It is a 15-year diary of what was on repeat.
2. **The cabinet of curiosities.** About 75 named playlists, each built around a genre, a place, a mood, or a task. Examples: "Letter writing music", "dimly lit bar on a cold night in new york", "hacker boi: dark synthwave playlist when im zoomin through the metaverse", "uzumaki: aggro-rock for channeling chakra", "Sample Selection: OG songs that other songs I like have sampled", and 15 travel and heritage playlists, most titled with a flag (Egypt, Switzerland, Scotland, Japan, Singapore, India, the Middle East, Brazil, Latin America, Africa, Italy, Ottoman Turkey, the Norse world, Ukraine, Native America, sea shanties).

This classifying habit is the strongest design signal in the data. He collects music the way an encyclopedist sorts knowledge: by taxonomy, by place, and by purpose.

## The nine taste clusters

Shares are of the 8,762 unique tracks in his own playlists. A track takes the cluster of the themed playlists it sits in. Tracks that appear only in the yearbook take their artist's cluster. 8.5% could not be placed (mostly long-tail artists that appear only in the yearbook).

Mood columns are medians from Spotify's own audio attributes. "Plays" is the median Spotify play count, a rough measure of how obscure a cluster is.

| # | Cluster | Share | Median release | Tempo | Minor key | Plays (median) |
|---|---|---|---|---|---|---|
| 1 | Indie, psych and alt-rock | 15.7% | 2014 | 116 | 37% | 6.4M |
| 2 | Hip-hop and rap | 15.4% | 2017 | 111 | **72%** | 10.3M |
| 3 | Folk, Americana, blues, singer-songwriter | 13.5% | 2012 | 114 | **22%** | 5.0M |
| 4 | Electronic: house, future beats, chill | 12.0% | 2016 | 124 | 67% | 7.1M |
| 5 | Neo-soul, alt-R&B, funk | 10.8% | 2017 | 110 | 57% | 9.1M |
| 6 | Jazz: swing to bossa to new London jazz | 10.4% | 2013 (deep tail to the 1930s) | 110 | 51% | 2.7M |
| 7 | Dark electronic and cyber: synthwave, techno, phonk, aggro | 5.5% | 2018 | **130** | 62% | 10.6M |
| 8 | Classical, cinematic, sacred and choral | 4.3% | 2012* | **99** | 37% | 2.0M |
| 9 | World and traditional (travel playlists) | 3.9% | 2008 | 112 | 40% | **0.18M** (71% under 1M plays) |

\*These are release dates of recordings. The repertoire is Bach to Glass.

### 1. Indie, psych and alt-rock (15.7%)
- **Top artists:** King Krule, Rubblebucket, Tame Impala, Jadu Heart, Khruangbin, Dirty Projectors, Ty Segall, The Avalanches, Yves Tumor, Melody's Echo Chamber, STRFKR, Unknown Mortal Orchestra. The first yearbook adds Vampire Weekend, MGMT, Spoon, alt-J.
- **Playlists:** Indie kids (601 tracks, the largest playlist), Indie kids: the sequel, psych-rock, summer days several plays, femme fatale and Single-Car Garage (riot grrrl, DIY, garage punk), 80s are back, Seasoned classics (Velvet Underground, Stones, Faces).
- **Era:** 2010s blog-era indie, plus a 60s and 70s classic-rock root.
- **Mood:** bright and major-key, warm, analog, slightly woozy (psych).

### 2. Hip-hop and rap (15.4%)
- **Top artists:** Drake, A$AP Rocky, Kendrick Lamar, Kanye West, Wiki, J. Cole, Earl Sweatshirt, Travis Scott, Isaiah Rashad, EARTHGANG, Tyler the Creator, Joey Bada$$. Further down: A Tribe Called Quest, MF DOOM, Madvillain, Ghostface, Westside Gunn, The Alchemist.
- **Playlists:** That's a Rap (i) to (iv), described as "Acts". jazz rap: "Jazz is the mother of hip-hop. This apple did not fall far from the tree."
- **Era:** 2010s to 2020s, with a 90s boom-bap root.
- **Mood:** the most minor-key cluster (72%). Mid-tempo, dense, lyrical. He leans toward the abstract, drumless, jazz-sampling end (Earl, Wiki, Alchemist, Westside Gunn) more than toward pop rap.

### 3. Folk, Americana, blues, singer-songwriter (13.5%)
- **Top artists:** Bob Dylan, Saintseneca, Sufjan Stevens, Jeff Buckley, James Blake, Bon Iver, Sylvan Esso, Shakey Graves, The Districts, Mac DeMarco, Moses Sumney, Matt Corby. The blues playlist holds Robert Johnson, Son House, Howlin' Wolf, R.L. Burnside, and Blind Willie Johnson.
- **Playlists:** Downy Soft, Just some real quality stuff, Campin', Fall Folks, The Blues my Brothers, Roads be trippin'.
- **Era:** strongest in 2012 to 2016, his earliest period. It runs back to 1928.
- **Mood:** the brightest cluster (only 22% minor). Acoustic, intimate, autumnal, handmade.

### 4. Electronic: house, future beats, chill (12.0%)
- **Top artists:** Flume, KAYTRANADA, Little Dragon, Toro y Moi, Sango, Sam Gellaitry, Jamie xx, Fred again.., Disclosure, Empress Of, TOKiMONSTA.
- **Playlists:** It's Electr[on]ic! (498 tracks), ElectriChill, bangerz, On mah Tron Bike, Haus, Yazz-Haus (jazz house), Tropical House.
- **Era:** 2015 to the present. It is the largest single cluster in the 2026 yearbook (21%).
- **Mood:** the fastest of the "light" clusters (124 BPM), mostly minor but euphoric. Glossy, rhythmic, nocturnal.

### 5. Neo-soul, alt-R&B, funk (10.8%)
- **Top artists:** Hiatus Kaiyote, Smino, Anderson .Paak, Steve Lacy, BADBADNOTGOOD, Childish Gambino, Ravyn Lenae, FKA twigs, JMSN, Daniel Caesar, Masego, Erykah Badu, D'Angelo.
- **Playlists:** Alt+R+B ("hip-swayin, head-bobbin, mood-makin'"), My Sole Playlist, Black Excellence: R&B, funk?, Sample Selection (Isley Brothers, Ahmad Jamal, Labi Siffre, Minnie Riperton).
- **Era:** 2015 to 2021 at its peak, with a 1970s sample root.
- **Mood:** warm, swung, sensual, and harmonically rich (extended chords). This cluster is the bridge between the hip-hop and jazz clusters.

### 6. Jazz: swing to bossa to new London jazz (10.4%)
- **Top artists:** João Gilberto, Oscar Peterson, Antônio Carlos Jobim, Stan Getz, Astrud Gilberto, Louis Armstrong, John Coltrane, Bill Evans (Trio), Miles Davis, Chet Baker, Ella Fitzgerald, Jon Batiste. Contemporary: Christian Scott aTunde Adjuah, Makaya McCraven, Ezra Collective, Yussef Kamaal, Alfa Mist.
- **Playlists:** Let's get Classy! ("Classical Jazz"), jazz isn't dead it just smells funny, Samba-man!, Afro-Latin Jazz, jazzpan (Japanese jazz), international cafe jazz, Retro Euro Beach, dimly lit bar on a cold night in new york, Afro Jazz, Yazz-Haus.
- **Era:** the widest span of any cluster. Peaks in the 1950s and 60s (bossa nova and cool jazz) and again from 2015 (UK and LA new jazz).
- **Mood:** the bossa and cool-jazz side dominates. Brazilian artists hold 3 of the top 5 spots (João Gilberto, Jobim, Astrud Gilberto). Sophisticated, unhurried, intimate, smoky but not dark (51% minor). The share is rising: 5% of additions in 2012 to 2016, 13 to 14% since 2017.

### 7. Dark electronic and cyber (5.5% of the library, 12% of 2024 to 2026 additions)
- **Top artists:** $uicideboy$, Show Me the Body, XXXTENTACION, Emmure, Ghostemane, Deftones, Kublai Khan TX. Synthwave and techno: Perturbator, Gost, Lorn, Rival Consoles, OGRE Sound, Ryder Spot, Gesaffelstein, I Hate Models, 999999999, HEALTH.
- **Playlists:** named for anime and training: uchiha ("shadow-rap for tapping into my shadow side to lift"), uzumaki ("aggro-rock for channeling chakra"), tanjiro (phonk), genos, run forest run (techno for running), hacker boi ("dark synthwave… zoomin through the metaverse"), techno.
- **Era:** almost all from 2018 on, and growing fast. It went from 0% of additions in 2012 to 2016 to 12% in 2024 to 2026. All five "recently played" artists on the profile appear in the hacker boi playlist.
- **Mood:** the fastest cluster (130 BPM, the upper quartile is 145) with the shortest tracks (2:52 median). Aggressive, propulsive, neon-in-the-dark. It is music for exertion and for focus.

### 8. Classical, cinematic, sacred and choral (4.3%)
- **Top artists:** Claude Debussy, Yo-Yo Ma, J.S. Bach, Brahms, Max Richter, Beethoven, Dvořák, Hélène Grimaud, Chopin, Philip Glass, Ravel, Satie. Choral: Gaelic psalm singing, monastic chant, the Tabernacle Choir.
- **Playlists:** Soffisticated (195 tracks), Letter writing music (Glass, Richter, Satie, Jóhann Jóhannsson, Aphex Twin), Reflective Muisique, A quest? You'll need this… (Hans Zimmer, Max Richter, Zoë Keating, Hammock), War Ship and Aural (choral and spoken voice).
- **Repertoire:** the center is **French impressionism and piano** (Debussy's Clair de Lune, La cathédrale engloutie, Voiles, La mer, Arabesques; Ravel; Satie's Gymnopédies). Then **Bach for cello and keyboard** (Yo-Yo Ma's Cello Suites, the Goldberg Aria, the Well-Tempered Clavier, Brandenburg No. 2), then **minimalism and post-classical** (Glass, Richter). There is almost no opera and almost no Romantic symphony.
- **Mood:** the slowest cluster (99 BPM; many pieces sit around 65 to 75), mostly major, contemplative, luminous.

### 9. World and traditional (3.9%)
- **Top artists:** traditional Chinese ensembles (Chung Fu-Chuan, Chinese Classical Troupe of Beijing), Iraqi maqam (Hussein Al A'dhami, Rahim AlHaj, Munir Bashir), Scottish Gaelic (Brìghde Chaimbeul, Breabach), Francis Bebey, Umm Kulthum, Fairuz, Hariprasad Chaurasia, Nusrat Fateh Ali Khan, Wardruna, Swiss yodel and Mani Matter.
- **Playlists:** 15 flag-titled travel and heritage playlists, several started "in preparation for the visit".
- **Mood:** the most obscure cluster by far (median 177k plays). Modal, acoustic, place-specific. It works as a travel journal in sound.

## How the taste moved (yearbook analysis)

Share of tracks added to all playlists, by period (`added_by_year_cluster` in the JSON):

| Period | Leading clusters |
|---|---|
| 2012 to 2016 | Folk 32%, indie 26%, electronic 11%, hip-hop 9% |
| 2017 to 2020 | Hip-hop 21%, soul 17%, indie 16%, **jazz 14%** |
| 2021 to 2023 | Hip-hop 22%, indie 16%, electronic 15%, soul 13% |
| 2024 to 2026 | **Electronic 14%, jazz 13%, dark/cyber 12%**, hip-hop 12%, folk 9%, world 5%, classical 4% |

The story has three acts:
1. **Acoustic indie kid** (2011 to 2016).
2. **Hip-hop and neo-soul head who found jazz through samples** (2017 to 2023).
3. **The present: polyglot and nocturnal.** Jazz, house, and cinematic and cyber electronic lead, while classical and minimalism quietly grow. The 2025 and 2026 yearbooks hold Philip Glass, Satie, Max Richter, Chopin (Trifonov), and Caroline Shaw next to Westside Gunn, KAYTRANADA, Moses Yoofee Trio, and Ludwig Göransson.

## Does the data confirm the self-description?

| Self-description | Verdict | Evidence |
|---|---|---|
| Classical music | **Partly confirmed: it is a quiet core, not a large share.** | Only 4.3% of tracks. But a curated 195-track classical playlist has run since 2012, it recurs in nearly every recent yearbook, and there is a dedicated "Letter writing music" playlist. The taste is specific: impressionist piano, Bach's cello and keyboard works, and minimalism. Baroque counterpoint fits the Enlightenment framing; Debussy and Glass point to light, water, and repetition. |
| Jazz | **Confirmed and rising.** | 10.4%, with the widest historical span of any cluster. Nine dedicated jazz playlists. Bossa nova and cool jazz (Getz, Gilberto, Jobim, Chet Baker, Bill Evans) are the emotional center; he also tracks contemporary jazz. |
| Cyberpunk | **Confirmed, and it is the current obsession.** | Only 5.5% overall, but 12% of the last three years of additions and all five profile "recently played" artists (Rival Consoles, Lorn, Ryder Spot, OGRE Sound, VØJ), every one of them in "hacker boi". The "hacker boi" playlist is described as music for "zoomin through the metaverse". |
| Handwriting and cursive | **Indirectly confirmed.** | The "Letter writing music" playlist (marked with a candle) exists for the act of writing by hand. Its contents are Glass, Richter, Satie, Jóhannsson, and Aphex Twin. That playlist is effectively the score for the site's handwriting layer. |
| Architecture and Enlightenment | No direct musical signal. | The structural habit is the signal: taxonomies, numbered "Acts", annual volumes, and a lineage playlist (Sample Selection). It reads like an encyclopedia. |
| **Not in the self-description** | **Under-weighted** | Hip-hop (15%) and neo-soul (11%) are together the biggest strand in 2017 to 2023. Folk and indie dominate the early years. A site that is only "harpsichord + neon" would miss the groove: swing, boom-bap, and bossa. The **jazz-to-hip-hop sample lineage** is the bridge he draws himself ("Jazz is the mother of hip-hop"). |

## Design translations

These are written against the proposed "Folio" direction in `PLAN.md`: IM Fell English, EB Garamond, Cedarville Cursive, IBM Plex Mono; paper `#f4efe4` and iron-gall ink, with an "underlayer" of night `#0e0f0d`, phosphor `#f2b84b`, and cyan `#5ad1e6`. The data supports that pairing. The paper layer is classical, jazz, and folk; the underlayer is electronic and cyber. The suggestions below show where each cluster can surface.

| Cluster | Typography mood | Color | Motion and tempo | Texture | Interaction |
|---|---|---|---|---|---|
| **Classical** (impressionist, Bach, minimalism) | Garamond at its most bookish: generous leading, old-style figures, small caps for headings, hanging punctuation. Counterpoint as layout: two text voices (body and marginal gloss) that answer each other. | Paper and iron-gall ink; Debussy's water: a desaturated sea-glass `#7d9a9a` as a single accent for links in long reads. | ~60 to 72 BPM (largo to andante): fade-ins of 800 to 1000 ms with no bounce. One idea repeated and shifted (Glass): a slow-phasing harmonograph. | Laid paper, deckle edges, faint staff lines as a baseline grid. | Reading mode with marginalia; footnotes open in the margin, not as pop-ups. |
| **Jazz** (bossa, cool, Blue Note) | Contrast pairing: Garamond text with condensed display caps for section labels (Blue Note / Reid Miles energy), used sparingly. Italic for asides, as "solos". | Midnight blue `#1b2a4a` and tobacco `#a2683a` on paper; one brass accent (`#c9a227`). | Swing, not grid-locked: offset stagger timings by uneven amounts (e.g. 0, 140, 230, 390 ms) so reveals "lilt". Bossa at about 120 BPM for hover pulses. | Smoke and grain overlays at very low opacity; record-sleeve photo treatments (duotone). | Asymmetric "liner-notes" layout for essays: big title block offset, credits-style metadata (written / recorded / pressed = drafted / published / timestamped). |
| **Hip-hop and rap** | Mono (Plex Mono) for the machine and citation layer; numbered "Acts" and "Tracks" as section counters (his own convention: That's a Rap i to iv). | Ink black on paper, with Caran d'Ache red `#b23a2a` as the "sample marker". | Boom-bap at about 88 to 92 BPM for loops; a 4-bar loop motif for the ambient piece. | Crate-digging index cards; cut-and-paste collage for the "sources" panel. | **Sampling as citation:** every essay shows what it "samples" (cited works) and what samples it (pieces that cite it), drawn as a lineage strip. It is a natural match for the provenance pipeline. |
| **Neo-soul, R&B, funk** | Warmer weights; slightly looser tracking in pull quotes. | Warm amber and clay (`#d08a4a`, `#8a4b2f`) as hover warmth. | Gentle ease-in-out; nothing snaps. | Soft vignettes, no hard rules. | Hover states that bloom rather than switch. |
| **Folk, Americana, blues** | The cursive layer lives here: handwritten annotations, signatures, and dates in his own hand (Cedarville until his hand is digitized). | Pine `#ebe4d4`, oak, ink blue `#24386b`, and a faded field green. | Hand-drawn stroke animation (SVG path drawing) at writing speed. | Pencil, kraft paper, letterpress bite. | "Letters" easter egg: the signature-×3 egg opens a letter, scored by the Letter writing playlist. |
| **Indie and psych** | Rarely display. Use it only for playful moments (404, colophon) with a hand-set wobbly heading. | A sun-faded palette (`#e7b77a`, `#9bb7a6`). | Lazy wobble and chromatic drift on one image only. | Risograph misregistration on illustrations. | A colophon page that lists tools like liner notes. |
| **Electronic** (house, future beats) | Plex Mono labels, tabular numbers, metric spacing. | The underlayer cyan `#5ad1e6` as the primary "signal" color. | 120 to 125 BPM: the canonical pulse for the underlayer (one beat ≈ 490 ms) for blinking cursors, data ticks, and loading pulses. | Fine scanlines, dot grids. | The paper/underlayer toggle feels like a crossfader (a short sweep, not a hard cut). |
| **Dark and cyber** | Mono only, uppercase micro-labels, optional glitch on one glyph. | Night `#0e0f0d`, phosphor `#f2b84b`, cyan; a single hot magenta (`#ff3d7f`) reserved for warnings and easter eggs. | 130 to 145 BPM: fast ticks, scramble-text reveals (≤300 ms) for hashes, DIDs, and timestamps. | CRT bloom, wireframe architecture (blueprint lines of buildings: ties to circular construction and architecture). | The "underlayer" is the hacker-boi mode: schema labels, SHA-256 hashes, and graph edges; the Konami code drops you straight in. |
| **World and traditional** | Respectful native scripts where they appear (Arabic, CJK, Devanagari) via system fallbacks; no faux-exotic fonts. | Use each place's materials sparingly (indigo, saffron, lapis) only inside the music map, never as site chrome. | Free-time or modal: no strict pulse. | Map engraving, cartouches. | A world map of the travel playlists (15 places) as a small "listening atlas". |

### Synthesis
- **Two-layer site, confirmed by the data.** The *paper* layer (classical, jazz, folk: about 28% of the library, most of the "curated with care" playlists, and the bulk of recent jazz and classical growth) and the *underlayer* (electronic and cyber: about 18% of the library, but 26% of the last three years and everything on "recently played") map one-to-one onto the plan's two modes.
- **Groove is the missing third element.** Hip-hop, soul, and jazz together make up 37% of the library. Bring them in through *rhythm and citation*, not decoration: swung animation timings, numbered acts, and "sampling as citation" for the writing.
- **Tempo map for motion design:** classical about 65 to 100 BPM (reading pages), jazz and soul about 110 (index pages), electronic about 124 (underlayer pulse), cyber about 130 to 145 (easter eggs, the hash reveal). A single CSS custom property such as `--beat: 490ms` can drive this.
- **Key map for color temperature:** folk and classical are mostly major (warm paper); hip-hop, electronic, and cyber are 62 to 72% minor (night palette). The site's light/dark split follows his own modal split.
- **Harmonograph (from PLAN.md):** tune its frequency ratios to intervals that are actually common in his library. The top keys are C, G, and D major and A, E, and D minor, so use 3:2 (fifth), 4:3 (fourth), and 5:4 (third). On the underlayer, detune it slightly and let it run at the 124 BPM pulse.

## A "music map" on the site (`/listening`)

Four views, in order of value and effort:

1. **Taste constellation (force graph).** Nodes are about 150 to 300 artists, sized by track count and colored by cluster. Edges connect artists that share a playlist, weighted by co-occurrence, with optional MusicBrainz tag overlap. Expect three gravity wells (hip-hop–soul–jazz, indie–folk, electronic–cyber), with classical and world as satellites linked through Yo-Yo Ma, BADBADNOTGOOD, Max Richter, and Hiatus Kaiyote. It shares the visual language of the planned `/constellation` page.
   - *Data:* `artists[].{name, track_count, cluster, playlists, genres}`. Co-occurrence can be computed from `playlists[].tracks[].artists` at build time.
2. **The yearbook river (streamgraph, 2011 to 2026).** One band per cluster across the T-i-t-o volumes, showing the three acts above. It is honest, personal, and easy to read.
   - *Data:* `annual_cluster_mix`, or `added_by_year_cluster` for a smoother series.
3. **Lineage strip (jazz → soul → hip-hop).** Built from the Sample Selection playlist (sampled originals) and the jazz-rap playlist. Show original → sampled-by pairs on a timeline from 1928 to 2026. This is the "sampling as citation" motif in music form.
   - *Data:* Sample Selection tracks are already captured. Sampled-by pairs would need a manual list or WhoSampled data (not fetched).
4. **Listening atlas.** The 15 travel and heritage playlists on an engraved world map, with a 30-second preview per place (Spotify embed iframes are allowed).
   - *Data:* playlist ids, names, and descriptions (captured); country coordinates (manual).

Also cheap to add:
- **Tempo/key dial:** a circle-of-fifths wheel with track counts per key, which doubles as the harmonograph's tuning source.
- **"Now in rotation":** the five recently played artists, refreshed at build time.

Accessibility: every visualization needs a text or table twin (which fits the `.md` twin plan). Respect `prefers-reduced-motion` for the BPM-driven motion.

## Easter-egg material found in the data

- **The Voyager Golden Record overlap.** His library contains two Voyager tracks: Bach's Brandenburg Concerto No. 2 (first movement, the record's opening track) and Blind Willie Johnson's "Dark Was the Night, Cold Was the Ground" (his oldest track). A hidden "golden record" (for example, behind typing `voyager`) that plays those two and lists the overlap fits the Enlightenment-meets-cosmos tone. It also fits the "messages for whoever finds them" idea behind the agent notes.
- **Letter writing music** as the soundtrack link inside the signature-×3 letter egg.
- **Numbered acts** (i, ii, iii, iv) as the console greeting's section style.

## Method and limits

- No Spotify API token was used. The profile and every playlist page were rendered anonymously in headless Chromium (Playwright). The JSON and protobuf responses that Spotify's own web player loaded (`user-profile-view`, `fetchPlaylist`, `fetchPlaylistContents`) were recorded passively while scrolling.
- Plain `curl` of `open.spotify.com` returns only a JavaScript shell. The `/embed/playlist/<id>` page has `__NEXT_DATA__` but caps at 100 tracks and has no album or year data, so it was used only as a cross-check.
- Coverage: 91 of 92 playlists are complete. "merby cringus '19" has 75 of 80 tracks (5 are unavailable). "Your All-Time Top Songs" is personalised and renders empty to anonymous visitors. "Moves" belongs to another user and is excluded from the statistics.
- `year` is the release year of the album edition on Spotify. Remasters and compilations make old jazz, blues, and classical look newer. BPM and key come from Spotify's playlist audio attributes, and tempo detection can halve or double.
- Enrichment: MusicBrainz artist search (tags, country, life-span) for 180 artists: the top 130 by track count plus the 50 most frequent artists that appear only in the yearbook. 165 had tags. Two bad matches were corrected: "Steve Lacy" had matched the jazz saxophonist (fixed by hand and flagged), and "twilight" had matched a black-metal band (removed). Wikidata (SPARQL and API) was rate-limited (HTTP 429) through the shared proxy and was skipped.
- Cluster assignment is rule-based (`playlist name → cluster`; tag keywords → cluster). The rules are listed in `method_notes` in `spotify.json` and can be re-run.
- Better data the user could provide:
  - Spotify "Download your data", Extended streaming history: real play counts and hours, which would turn this playlist map into a listening map.
  - The "Your All-Time Top Songs" contents, via a share link while logged in.
  - A short list of sampled-by pairs for the lineage strip.
