# Music Turning Points

An independent music archive founded by Matthew Batcheldor. The archive is built edition by edition. Edition 01 is published. Later editions are built under review and published only after Matthew Batcheldor approves them.

## Editorial proof

Run `mkdir -p delivery`, then `python build.py --preview --out delivery/review --offline delivery/Music-Turning-Points-Review.html`. Then run `python tools/check_release.py` and `python tools/check_preview.py`. Open the standalone HTML file or serve the review directory. The static site needs no runtime or paid services. Its articles and links work without JavaScript. JavaScript adds index filters.

## Production and release

The review workflow checks the rendered pages and attaches the proof and screenshots. The public build reads only the published edition numbers in content/release.json. It exits before writing when the list is empty. After editorial approval, list the approved edition, run `python build.py --out docs` with a fresh output path, and configure Pages on main /docs. Only the generated files belong in the Pages directory.

Edition files provide titles, dates, ordered narrative sections, illustrations, captions and sources. build.py generates edition, case and index routes and navigation. The same static templates can serve a further archive by replacing its masthead, theme and editorial data. Keep stable case IDs as routes.

## Research

The original Music-only CSV remains private. Import the consolidated package outside the repository with `python tools/import_music.py package.zip ../private-production`. Run `python tools/stage_editions.py ../private-production` to generate a private working desk for every edition. The desk and original research must stay outside the public repository. Only publication copy, art and reader-facing evidence go into content and assets.

## Illustration provenance

The four WebP plates were produced for this edition with OpenAI ImageGen in December 2026, then divided from a single four-panel original. They depict a trace on a recording surface, a foil cylinder, a record pressing and a tenor singing into an acoustic horn. All four are editorial interpretations. No archive photograph, sound recording, likeness claim or third-party image licence is used. Listening links open the source institution’s own player.


## Release control

content/release.json keeps two lists. `review` editions appear in preview builds. `published` editions appear in the public build and in docs/. A successful preview, test run or merge never changes `published`. Only a recorded editorial approval does. tools/check_release.py proves that held editions cannot reach production pages, navigation, the index, search data or copied assets.

## Edition 02 and later provenance

Edition 02 uses original diagrams drawn in code with AI assistance (tools/art/diagrams.py). They use no photograph, sleeve, screenshot or third party image. content/assets.json records creator, licence basis, attribution, modifications and AI status for every image. Scenes and generic instruments for performer, venue and instrument cases are drawn in tools/art/scenes.py. Run diagrams.py for an edition first and scenes.py last, because scenes.py replaces the diagram for the cases it covers.

## Ordering

Cases are ordered by the start year of their displayed date label, then the end year, then the case ID. Labels such as "mid 1980s" or "1948 to 1957" are shown exactly as supplied. No exact date is invented. A case may carry an optional `sort_year`, used only to place an imprecise label such as "mid 1980s" in sequence (for example 1985). It never changes the displayed label.
