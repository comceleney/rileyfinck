# Riley Finck: personal site

Static site (plain HTML + CSS, no build step), published with GitHub Pages from the `main` branch root at https://comceleney.github.io/rileyfinck/

## Files

- `index.html`: the whole page, including Open Graph and structured-data metadata
- `styles.css`: colors, fonts, layout (colors are variables at the top)
- `404.html`: not-found page (GitHub Pages serves it automatically)
- `favicon.svg`: "RF" monogram
- `assets/riley.jpg`: hero photo; `assets/og.jpg`: 1200×630 link-preview image
- `assets/riley-finck.vcf`: "Save contact" card (name, email, website, Instagram, photo)
- `assets/*-dark.svg`: dark-mode copies of the illustrations, made by `scripts/make-dark-svgs.py`

## Still needed from Riley (search index.html for TODO)

- Optional: outcomes for each role (age groups, group sizes, programs she built), licensure status, what roles she's open to

- `assets/palma-map.svg`: Mallorca map in the au pair entry, drawn from Natural Earth coastline data (public domain) via world-atlas; `assets/palma-map.build.mjs` regenerates it

- `assets/cws-building.svg`: illustration of the Chicago Waldorf School building in the Waldorf entry, drawn from the City of Chicago landmark report's description; `assets/cws-building.build.py` regenerates it


## Dark mode

The site follows the visitor's device setting. Dark colors live in the `prefers-color-scheme: dark` block in `styles.css`; most of it is new values for the same color variables. After regenerating either illustration, run `python3 scripts/make-dark-svgs.py` to refresh its dark copy.

## Cache busting

Links to CSS, SVGs, the favicon, the résumé and the vCard end in `?v=<hash>` so browsers fetch the new file after a change. Don't edit those by hand:

- `python3 scripts/bust-cache.py` rewrites them all from the files' contents (`--check` only reports).
- To cache-bust a new file, link it with `?v=0` and run the script.
- Once per clone, `git config core.hooksPath scripts/hooks` makes this run on every commit.
- On every push to `main`, a GitHub Action also runs it and commits any fix, so edits made on github.com are covered too.

## Checks (CI)

`.github/workflows/site.yml` runs on every push and pull request: hashes current, dark SVGs current, valid HTML, no broken links, axe accessibility (WCAG 2.1 AA) plus horizontal-overflow checks in light and dark mode at 320 to 1280px, and Lighthouse (performance 90+, accessibility 95+, best practices 90+, SEO 90+).

To run them locally: `npm ci`, `npx playwright install chromium`, start `npm run serve` in one terminal, then `npm run check:html`, `check:links`, `check:a11y` and `check:lighthouse` (stop the server before Lighthouse; it starts its own).

## Editing

Edit, commit, push to `main`. Pages redeploys in a minute or two. If the site ever moves to a custom domain, update the canonical, og:url, og:image and JSON-LD URLs in `index.html` and the `/rileyfinck/` paths in `404.html`.
