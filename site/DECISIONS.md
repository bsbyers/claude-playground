# Decisions made where the spec was silent

Each entry: what was decided, and why. Newest at the bottom of each section.

## Build and layout

- **Location.** `bsbyers/bsbyers.github.io` is not attached to this session, so the site is built in `claude-playground/site/` on branch `claude/bsbyers-site-build` (spec section 0 fallback). Move it later with `git subtree split --prefix site -b site-only` and push that branch to the new repository.
- **Astro 7.5.2** (latest stable on 17 December 2026), static output, `trailingSlash: 'always'`, directory URLs. No UI framework.
- **Inputs are copied into `site/`** (`data/`, `src/content/writing/`, `public/assets/shelf.jpg`) so the folder is self-contained after a subtree split. `data/spotify.json` (4.8 MB) is a build input only; nothing under `public/` contains it.
- **The deploy workflow sits at `site/.github/workflows/deploy.yml`.** It does nothing inside claude-playground (workflows only run from the repository root) and becomes active once the folder is the root of `bsbyers.github.io`.
- **Fonts.** Fontsource packages, Latin and Latin Extended subsets only, `font-display: swap`. Fallback faces with `size-adjust` (Georgia, Courier New) limit layout shift.
- **Contrast.** `--ink-2` on paper is `#635b4f` instead of the sandbox `#6a6255`, and on the underlayer `#9a9382` instead of `#8d8676`. Both nudges keep small grey labels above WCAG AA (4.5:1) on `--paper-2` as well as `--paper`. The look is unchanged to the eye.
- **Mode storage.** The chosen mode is stored in `localStorage` under `bsb-mode`. An inline script in `<body>` applies it before first paint, so there is no flash of paper for underlayer visitors.
- **Overlays** (letter, golden record) are real dialogs: `role="dialog"`, `aria-modal`, a visible close button, focus trapped inside, Esc and click-outside close, focus returns to where it was.
- **Typing eggs** ignore keystrokes in inputs, text areas, selects and content-editable elements.

## Writing pipeline

- **Essay images are self-hosted.** Remote images in the essays (Medium CDN, LinkedIn media, zurichinstitute.org) are downloaded once at prebuild, re-encoded as WebP at most 1200 px wide (14 MB became 2.4 MB), and committed under `public/assets/writing/<slug>/`. Pages make no external requests. The downloadable `essay.md` keeps the original URLs exactly as published.
- **Downloadable front matter.** `essay.md` carries title, subtitle, author, ORCID, date, version, permalink, original source and URL, cross-posts, tags, summary, dek and dialectic where present, license, and `sha256_body`. Dropped as internal: `notes`, change logs, `visibility`, `site_status`, `word_count`, `canonical: self`.
- **Single-version essays also get `/v1/`**, so every essay has a stable versioned permalink. `/writing/<slug>/` always shows the latest version.
