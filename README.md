# Riley Finck: personal site

Static site (plain HTML + CSS, no build step), published with GitHub Pages from the `main` branch root at https://comceleney.github.io/rileyfinck/

## Files

- `index.html`: the whole page, including Open Graph and structured-data metadata
- `styles.css`: colors, fonts, layout (colors are variables at the top)
- `404.html`: not-found page (GitHub Pages serves it automatically)
- `favicon.svg`: "RF" monogram
- `assets/riley.jpg`: hero photo; `assets/og.jpg`: 1200×630 link-preview image

## Still needed from Riley (search index.html for TODO)

- Optional: outcomes for each role (age groups, group sizes, programs she built), licensure status, what roles she's open to

- `assets/palma-map.svg`: Mallorca map in the au pair entry, drawn from Natural Earth coastline data (public domain) via world-atlas; `assets/palma-map.build.mjs` regenerates it

- `assets/cws-building.svg`: illustration of the Chicago Waldorf School building in the Waldorf entry, drawn from the City of Chicago landmark report's description; `assets/cws-building.build.py` regenerates it

- `assets/chicago-map.svg`: Chicago map at the top of Experience, built from the City of Chicago community-area boundaries (City of Chicago Data Portal); `assets/chicago-map.build.py` regenerates it

## Editing

Edit, commit, push to `main`. Pages redeploys in a minute or two. If the site ever moves to a custom domain, update the canonical, og:url, og:image and JSON-LD URLs in `index.html` and the `/rileyfinck/` paths in `404.html`.
