# Music Turning Points

An independent music archive founded by Matthew Batcheldor. Edition 01 follows the origins of recorded sound through four cases, 1857–1902.

## Editorial proof

Run `mkdir -p delivery`, then `python build.py --preview --out delivery/review --offline delivery/Music-Turning-Points-Edition-01.html`. Open the standalone HTML file or serve the review directory. The static site needs no runtime or paid services. Its articles and links work without JavaScript. JavaScript adds index filters.

## Production and release

The review workflow checks the rendered pages and attaches the proof and screenshots. The public build reads only the published edition numbers in content/release.json. It exits before writing when the list is empty. After editorial approval, list the approved edition, run `python build.py --out docs` with a fresh output path, and configure Pages on main /docs. Only the generated files belong in the Pages directory.

Edition files provide titles, dates, ordered narrative sections, illustrations, captions and sources. build.py generates edition, case and index routes and navigation. The same static templates can serve a further archive by replacing its masthead, theme and editorial data. Keep stable case IDs as routes.

## Research

The original Music-only CSV remains private. Import the consolidated package outside the repository with `python tools/import_music.py package.zip ../private-production`. Run `python tools/stage_editions.py ../private-production` to generate a private working desk for every edition. The desk and original research must stay outside the public repository. Only publication copy, art and reader-facing evidence go into content and assets.

## Illustration provenance

The four WebP plates were produced for this edition with OpenAI ImageGen in December 2026, then divided from a single four-panel original. They depict a trace on a recording surface, a foil cylinder, a record pressing and a tenor singing into an acoustic horn. All four are editorial interpretations. No archive photograph, sound recording, likeness claim or third-party image licence is used. Listening links open the source institution’s own player.
