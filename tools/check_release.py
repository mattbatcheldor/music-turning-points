"""Release gating tests. Run from the repository root: python tools/check_release.py

Proves that only editions listed under "published" can reach production output, that
the committed docs/ tree matches the published manifest, and that no private fields,
unapproved routes or unapproved assets leak. Builds into temporary directories.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIVATE_MARKERS = ['evidence_confidence', 'record_status', 'verification_status', 'candidate_hypothesis', 'rights_note',
                   'last_checked', 'source-claim', 'conflict-resolution', 'youtube_documentary', 'catalogue_text', 'thumbnail_candidate']
CHANNEL = 'https://www.youtube.com/@TurningPointsFilms'
failures = []


def check(ok, message):
    print(('PASS ' if ok else 'FAIL ') + message)
    if not ok:
        failures.append(message)


def load_edition(n, content=ROOT / 'content'):
    return json.loads((content / f'edition-{n}.json').read_text(encoding='utf-8'))


def expected_routes(numbers, content=ROOT / 'content'):
    routes = {'', 'editions', 'the-index'}
    for n in numbers:
        routes.add(f'edition-{n}')
        routes |= {c['id'].lower() for c in load_edition(n, content)['cases']}
    return routes


def routes_in(tree):
    return {p.parent.relative_to(tree).as_posix().replace('.', '') for p in tree.rglob('index.html')}


def build(release, out, preview=False, content=ROOT / 'content'):
    cmd = [sys.executable, str(ROOT / 'build.py'), '--release', str(release), '--content', str(content), '--out', str(out)]
    if preview:
        cmd.append('--preview')
    return subprocess.run(cmd, capture_output=True, text=True)


def all_text(tree):
    return {p: p.read_text(encoding='utf-8', errors='ignore') for p in tree.rglob('*') if p.is_file() and p.suffix in {'.html', '.js', '.css', '.svg'}}


def main():
    release = json.loads((ROOT / 'content/release.json').read_text())
    review, published = release['review'], release['published']
    check(set(published) <= set(review), 'published editions are a subset of review editions')
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # 1. Production build from the real manifest
        if published:
            r = build(ROOT / 'content/release.json', tmp / 'prod')
            check(r.returncode == 0, 'production build from the real manifest succeeds: ' + r.stderr[-200:])
            check(routes_in(tmp / 'prod') == expected_routes(published), 'production routes equal the published manifest exactly')
        # 2. Committed docs tree equals the published manifest
        docs = ROOT / 'docs'
        utility = {'', 'editions', 'the-index'}
        live = routes_in(docs)
        check(live - utility == expected_routes(published) - utility, 'committed docs/ edition and case routes equal the published manifest exactly')
        check({'', 'the-index'} <= live <= utility | expected_routes(published), 'committed docs/ has its home and index pages and nothing unapproved')
        held = sorted(set(review) - set(published))
        for n in held:
            ids = [c['id'].lower() for c in load_edition(n)['cases']]
            imgs = {c.get('image') or c['motif'] + '.webp' for c in load_edition(n)['cases']}
            check(not any((docs / i).exists() for i in ids), f'docs/ has no routes for held edition {n}')
            check(not any((docs / 'assets' / i).exists() for i in imgs), f'docs/ has no assets for held edition {n}')
            check(not (docs / f'edition-{n}').exists(), f'docs/ has no landing page for held edition {n}')
        # 3. Synthetic leak test: review lists 01 and 02, only 01 is published
        synth = tmp / 'release.json'
        synth.write_text(json.dumps({'review': ['01', '02'], 'published': ['01']}))
        r1 = build(synth, tmp / 'leak-prod')
        r2 = build(synth, tmp / 'leak-prev', preview=True)
        check(r1.returncode == 0 and r2.returncode == 0, 'synthetic review/published builds succeed')
        ids02 = [c['id'] for c in load_edition('02')['cases']]
        imgs02 = {c.get('image') or c['motif'] + '.webp' for c in load_edition('02')['cases']} | {load_edition('02')['cover_image']['image']}
        texts = all_text(tmp / 'leak-prod')
        leaked = [str(p.relative_to(tmp / 'leak-prod')) for p, t in texts.items() if any(i in t or i.lower() in t for i in ids02) or 'Edition 02' in t]
        check(not leaked, f'unapproved Edition 02 absent from production pages, nav, index and search data {leaked[:3]}')
        check(not any((tmp / 'leak-prod/assets' / i).exists() for i in imgs02), 'unapproved Edition 02 assets are not copied to production')
        check(routes_in(tmp / 'leak-prod') == expected_routes(['01']), 'production routes with 02 held equal Edition 01 only')
        check(routes_in(tmp / 'leak-prev') == expected_routes(['01', '02']), 'preview routes include every review edition')
        # 4. Approval is explicit: a preview never grants publication
        bad = tmp / 'bad.json'
        bad.write_text(json.dumps({'review': ['01'], 'published': ['01', '02']}))
        check(build(bad, tmp / 'bad-out').returncode != 0, 'a published edition that is not under review is refused')
        empty = tmp / 'empty.json'
        empty.write_text(json.dumps({'review': ['01'], 'published': []}))
        check(build(empty, tmp / 'empty-out').returncode == 2, 'an empty published list exits before writing')
        check(not (tmp / 'empty-out').exists(), 'nothing is written when no edition is approved')
        # 5. No private fields, link invariants and provenance
        if published:
            check(not any(m in t for t in all_text(tmp / 'prod').values() for m in PRIVATE_MARKERS), 'no private or administrative fields in production output')
            pages = [t for p, t in all_text(tmp / 'prod').items() if p.suffix == '.html']
            check(all(CHANNEL in t for t in pages), 'official channel link is exact on every page')
            check(all(f'mattbatcheldor.github.io/{n.lower()}-turning-points/' in t for t in pages for n in ['Brand', 'Partnership', 'Creator', 'AI']),
                  'related archive links are retained on every page')
            check(not any(re.search(r'(href|src)="(/|https?://(?:www\.)?mattbatcheldor\.github\.io/music-turning-points)', t) for t in pages), 'no root relative or absolute internal URLs (project path safe)')
    register = json.loads((ROOT / 'content/assets.json').read_text())
    by_file = {a['file']: a for a in register}
    needed = {c.get('image') or c['motif'] + '.webp' for n in review for c in load_edition(n)['cases']} | {load_edition(n)['cover_image']['image'] for n in review if load_edition(n).get('cover_image')}
    check(needed <= set(by_file), f'every image in review editions has a provenance entry {sorted(needed - set(by_file))}')
    fields = ['file', 'case', 'creator', 'licence', 'attribution', 'modifications', 'ai_assisted', 'rights_basis']
    check(all(all(k in a for k in fields) for a in register), 'provenance entries record creator, licence, attribution, modification and AI status')
    print('\n' + ('ALL RELEASE CHECKS PASSED' if not failures else f'{len(failures)} FAILED'))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
