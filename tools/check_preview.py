"""Rendered-page checks for the editorial preview. Everything expected is derived from
content/release.json and the edition files, never from fixed counts.

  python build.py --preview --out delivery/review --offline delivery/Music-Turning-Points-Review.html
  python tools/check_preview.py [--csv private/music-turning-points.csv]

--csv is optional and local only. It compares edition allocations with the private
research table, which never enters the repository.
"""
import argparse
import csv
import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser()
parser.add_argument('--root', type=Path, default=Path('delivery/review'))
parser.add_argument('--proof', type=Path, default=Path('delivery/Music-Turning-Points-Review.html'))
parser.add_argument('--shots', type=Path, default=Path('delivery/screens'))
parser.add_argument('--csv', type=Path)
args = parser.parse_args()
root, proof = args.root.resolve(), args.proof.resolve()
shots = args.shots
shots.mkdir(parents=True, exist_ok=True)

release = json.loads((ROOT / 'content/release.json').read_text())
editions = [json.loads((ROOT / f'content/edition-{n}.json').read_text(encoding='utf-8')) for n in sorted(release['review'])]
cases = [c for ed in editions for c in ed['cases']]
ed_of = {c['id']: ed['number'] for ed in editions for c in ed['cases']}
year = lambda c: int(re.search(r'\d{4}', c['year'])[0])
span = lambda c: ([int(c['sort_year'])] if 'sort_year' in c else []) + [int(y) for y in re.findall(r'\d{4}', c['year'])]
# Documented rule: start year, then end year of the displayed range, then case ID.
chron = lambda cs: sorted(cs, key=lambda c: (span(c)[0], max(span(c)), c['id']))
expected = {'index.html', 'editions/index.html', 'the-index/index.html'}
expected |= {f'edition-{ed["number"]}/index.html' for ed in editions} | {f'{c["id"].lower()}/index.html' for c in cases}
failures = []


def check(ok, message):
    if not ok:
        failures.append(message)
        print('FAIL', message)


# ---------- data integrity
check(len({c['id'] for c in cases}) == len(cases), 'case IDs are unique across all review editions')
check(len({' '.join(p for _, p in c['sections']) for c in cases}) == len(cases), 'no two cases share the same prose')
check(len({c['lead'] for c in cases}) == len(cases), 'no two cases share a lead')
openers = [' '.join(c['lead'].split()[:3]).lower() for c in cases]
check(len(set(openers)) == len(openers), 'lead paragraphs begin differently')
placeholder = re.compile(r'lorem|todo|tbd|placeholder|xxx|\bfixme\b', re.I)
for c in cases:
    blob = json.dumps(c)
    check(not placeholder.search(blob), f'{c["id"]} has no placeholder copy')
    check(len(c['sections']) >= 3 and all(len(p.split()) >= 25 for _, p in c['sections']), f'{c["id"]} has substantive sections')
    check(len(c['alt'].split()) >= (12 if ed_of[c['id']] != '01' else 8), f'{c["id"]} alt text describes the image')
    check(all(url.startswith('https://') for _, url in c['sources']), f'{c["id"]} sources are https')
    check(any('editorial reading' in t.lower() for t, _ in c['sections']), f'{c["id"]} labels its editorial interpretation')
    check(bool(c['limit']), f'{c["id"]} states where the evidence ends')
    if ed_of[c['id']] != '01':
        check('—' not in blob and '–' not in blob, f'{c["id"]} copy contains no em or en dashes')
if args.csv:
    rows = list(csv.DictReader(args.csv.open(encoding='utf-8-sig')))
    for ed in editions:
        want = sorted(r['id'] for r in rows if r['edition'] == ed['number'])
        check(want == sorted(c['id'] for c in ed['cases']), f'Edition {ed["number"]} case IDs match the research table exactly')
        for r in rows:
            if r['edition'] == ed['number']:
                c = next(c for c in ed['cases'] if c['id'] == r['id'])
                check(c['year'] == r['date_year'], f'{r["id"]} year label matches the table ({c["year"]} vs {r["date_year"]})')
                check(c['country'] == r['country'], f'{r["id"]} country matches the table')

# ---------- static HTML
files = {p.relative_to(root).as_posix(): p for p in root.rglob('*.html')}
check(set(files) == expected, f'rendered pages equal manifest routes: extra {sorted(set(files) - expected)} missing {sorted(expected - set(files))}')
links = 0


class Inspector(HTMLParser):
    def __init__(self, f):
        super().__init__()
        self.f, self.tags = f, []

    def handle_starttag(self, tag, attrs):
        global links
        a = dict(attrs)
        self.tags.append(tag)
        if tag == 'img':
            check('alt' in a, f'{self.f} img without alt')
            check(a.get('width') and a.get('height'), f'{self.f} img without intrinsic size')
        for name in ['src', 'href']:
            if name in a:
                url = urlsplit(a[name])
                if not url.netloc and url.path:
                    check((self.f.parent / url.path).exists(), f'{self.f} broken local reference {a[name]}')
                    links += 1


for rel, f in files.items():
    text = f.read_text(encoding='utf-8')
    ins = Inspector(f)
    ins.feed(text)
    check(text.count('<h1>') == 1, f'{rel} has one h1')
    check(all(t in ins.tags for t in ['header', 'nav', 'main', 'footer']), f'{rel} has landmarks')
    check('class="skip"' in text and 'lang="en-GB"' in text, f'{rel} has a skip link and a language')
    check('https://www.youtube.com/@TurningPointsFilms' in text, f'{rel} keeps the official channel link')
    check('href="/' not in text and 'src="/' not in text, f'{rel} avoids root relative URLs')
used = {re.search(r'src="[^"]*?([^/"]+)"', m)[1] for f in files.values() for m in re.findall(r'<img [^>]+>', f.read_text())}
check(used <= {p.name for p in (root / 'assets').iterdir()}, 'every image in the pages is copied to assets')
check({p.name for p in (root / 'assets').iterdir()} == used | {'journal.css', 'index.js'}, 'assets contain only what the review editions use')

for c in cases:
    if c.get('table'):
        html = (root / f'{c["id"].lower()}/index.html').read_text()
        t = c['table']
        check(html.count('<table class="evidence">') == 1 and f'<caption>{t["caption"]}</caption>' in html.replace('&quot;', '"'), f'{c["id"]} renders its evidence table with a caption')
        check(html.count('<th scope="col">') == len(t['head']) and html.count('<tr>') == len(t['rows']) + 1, f'{c["id"]} table has a header row and {len(t["rows"])} data rows')
for ed in editions:
    ci = ed.get('cover_image')
    if ci:
        page = (root / f'edition-{ed["number"]}/index.html').read_text()
        check(ci['image'] in page and ci['alt'] in page, f'Edition {ed["number"]} landing page uses its own cover image with alt text')
        check(len(ci['alt'].split()) >= 12, f'Edition {ed["number"]} cover alt text is descriptive')

# ---------- chronology, contents and navigation (static)
for ed in editions:
    page = (root / f'edition-{ed["number"]}/index.html').read_text()
    order = re.findall(r'class="track" href="\.\./(mus-\d+)/index\.html"', page)
    check(order == [c['id'].lower() for c in chron(ed['cases'])], f'Edition {ed["number"]} contents are chronological with stable ties')
    check(len(order) == len(ed['cases']), f'Edition {ed["number"]} lists every case once')
    seq = chron(ed['cases'])
    for i, c in enumerate(seq):
        html = (root / f'{c["id"].lower()}/index.html').read_text()
        nav = html.split('aria-label="Case navigation"')[1]
        prev = f'../{seq[i - 1]["id"].lower()}/index.html' if i else f'../edition-{ed["number"]}/index.html'
        check(f'href="{prev}"' in nav, f'{c["id"]} previous link is {prev}')
        if i + 1 < len(seq):
            check(f'href="../{seq[i + 1]["id"].lower()}/index.html"' in nav, f'{c["id"]} next link')
        check(f'Edition {ed["number"]}' in html and c['year'] in html and c['country'] in html, f'{c["id"]} shows edition, year and country')
idx = (root / 'the-index/index.html').read_text()
order = re.findall(r'class="track" href="\.\./(mus-\d+)/index\.html"', idx)
check(order == [c['id'].lower() for c in chron(cases)], 'case index is ordered by historical year with stable ties')
directory = (root / 'editions/index.html').read_text()
check(all(f'href="../edition-{ed["number"]}/index.html"' in directory for ed in editions), 'edition directory links to every review edition')
check('href="editions/index.html"' in (root / 'index.html').read_text(), 'homepage Editions link goes to the directory')

# ---------- rendered checks
chrome = shutil.which('google-chrome') or shutil.which('chromium') or '/usr/bin/chromium'
sample = cases[len(cases) // 2]
person_case = next(c for c in cases if c.get('people'))
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=chrome, args=['--no-sandbox'])
    errors = []
    shot_pages = [('home', root / 'index.html'), ('editions', root / 'editions/index.html'), ('index', root / 'the-index/index.html')]
    for ed in editions:
        seq = chron(ed['cases'])
        shot_pages.append((f'edition-{ed["number"]}', root / f'edition-{ed["number"]}/index.html'))
        for tag, c in [('first', seq[0]), ('mid', seq[len(seq) // 2]), ('last', seq[-1])]:
            shot_pages.append((f'{c["id"].lower()}', root / f'{c["id"].lower()}/index.html'))
    for width in [320, 390, 768, 1440]:
        p = b.new_page(viewport={'width': width, 'height': 900})
        p.on('pageerror', lambda err: errors.append(str(err)))
        p.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
        for rel, f in files.items():
            p.goto(f.as_uri())
            p.locator('main').wait_for()
            p.evaluate('document.querySelectorAll("img").forEach(i=>i.loading="eager")')
            p.wait_for_function('Array.from(document.images).every(i=>i.complete)')
            check(p.evaluate('document.documentElement.scrollWidth<=innerWidth'), f'no horizontal overflow {width}px {rel}')
            check(p.evaluate('Array.from(document.images).every(i=>i.naturalWidth>0)'), f'all images decode {width}px {rel}')
            check(p.evaluate('Array.from(document.querySelectorAll(".hero h1,.indexhead h1")).every(h=>h.scrollWidth<=h.clientWidth+1)'), f'headings not clipped {width}px {rel}')
        p.goto(proof.as_uri())
        p.locator('main').wait_for()
        check(p.evaluate('document.documentElement.scrollWidth<=innerWidth'), f'offline proof has no overflow at {width}px')
        # mobile navigation and homepage route to editions
        p.goto((root / 'index.html').as_uri())
        p.get_by_role('navigation', name='Main').get_by_role('link', name='Editions').click()
        check(p.locator('h1').inner_text().lower().startswith('the editions'), f'Editions link opens the directory at {width}px')
        for ed in editions:
            p.get_by_role('link', name=re.compile(re.escape(ed['title']))).first.click()
            check(f'edition {ed["number"]}' in p.locator('.hero .k').first.inner_text().lower(), f'directory opens Edition {ed["number"]} at {width}px')
            p.go_back()
        # index: search, edition, country, combined, zero results, clear, open
        p.goto((root / 'the-index/index.html').as_uri())
        count = lambda: p.locator('.track:visible').count()
        check(count() == len(cases), f'index starts with every case at {width}px')
        p.locator('input[type=search]').fill(sample['title'].split()[0])
        check(count() >= 1, 'title search finds a case')
        p.locator('input[type=search]').fill(sample['id'].lower())
        check(count() == 1, 'ID search finds exactly one case')
        p.locator('input[type=search]').fill(sample['year'].split()[-1] if sample['year'][-1].isdigit() else str(year(sample)))
        check(count() >= 1, 'year search works')
        p.locator('input[type=search]').fill(person_case['people'][0])
        check(count() >= 1 and p.locator(f'.track:visible[href$="{person_case["id"].lower()}/index.html"]').count() == 1, 'people search finds the case')
        p.locator('input[type=search]').fill('')
        for ed in editions:
            p.locator('.f-edition').select_option(ed['number'])
            check(count() == len(ed['cases']), f'edition filter {ed["number"]} shows {len(ed["cases"])} at {width}px')
        p.locator('.f-edition').select_option(ed_of[person_case['id']])
        p.locator('.f-country').select_option(person_case['country'])
        p.locator('input[type=search]').fill(person_case['people'][0])
        check(p.locator(f'.track:visible[href$="{person_case["id"].lower()}/index.html"]').count() == 1, 'search, edition and country combine')
        other = next((x for x in {c['country'] for c in cases} if x != person_case['country']), None)
        if other:
            p.locator('.f-country').select_option(other)
            check(count() == 0 and 'No cases match' in p.locator('.result').inner_text(), 'zero results message appears')
        p.locator('.clear').click()
        check(count() == len(cases) and p.locator('input[type=search]').input_value() == '', 'clear filters restores the full index')
        p.locator('input[type=search]').fill(sample['id'].lower())
        p.locator('.track:visible').click()
        check(sample['title'] in p.locator('h1').inner_text(), f'opening a search result reaches {sample["id"]}')
        for name, f in shot_pages:
            if True:
                p.goto(f.as_uri())
                p.evaluate('document.querySelectorAll("img").forEach(i=>i.loading="eager")')
                p.wait_for_function('Array.from(document.images).every(i=>i.complete)')
                p.screenshot(path=str(shots / f'{name}-{width}.png'), full_page=True)
        p.close()
    # keyboard and static reading
    p = b.new_page(viewport={'width': 390, 'height': 900})
    p.goto((root / f'{sample["id"].lower()}/index.html').as_uri())
    p.keyboard.press('Tab')
    check(p.evaluate('document.activeElement.classList.contains("skip")'), 'first Tab reaches the skip link')
    p.keyboard.press('Enter')
    check(p.evaluate('document.activeElement.id==="main"'), 'skip link moves focus to the main content')
    p.keyboard.press('Tab')
    outline = p.evaluate('getComputedStyle(document.activeElement).outlineStyle')
    check(outline != 'none', 'focused links show a visible outline')
    p.close()
    nojs = b.new_context(java_script_enabled=False, viewport={'width': 390, 'height': 900}).new_page()
    nojs.goto((root / 'the-index/index.html').as_uri())
    check(nojs.locator('.track:visible').count() == len(cases) and nojs.locator('.filters:visible').count() == 0, 'without JavaScript the index lists every case and hides inert filters')
    nojs.locator('.track').first.click()
    check(nojs.locator('article').count() == 1, 'without JavaScript a case article opens from the index')
    # colour contrast of body copy against its background (WCAG ratio)
    p = b.new_page()
    p.goto((root / f'{sample["id"].lower()}/index.html').as_uri())
    ratio = p.evaluate('''()=>{const lum=c=>{const [r,g,bl]=c.match(/\\d+/g).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*r+.7152*g+.0722*bl};
      const s=document.querySelector('.story p'),f=lum(getComputedStyle(s).color),bg=lum(getComputedStyle(s.closest('.paper')).backgroundColor);return (Math.max(f,bg)+.05)/(Math.min(f,bg)+.05)}''')
    check(ratio >= 7, f'story text contrast is {ratio:.1f}:1')
    check(not errors, f'no console or page errors: {errors[:3]}')
    b.close()

print(f'{len(files)} static pages; {len(cases)} cases across {len(editions)} editions; {links} internal references; 4 widths; offline proof, filters, keyboard, no-JS and contrast checked.')
if failures:
    print(len(failures), 'FAILED')
    raise SystemExit(1)
print('ALL PREVIEW CHECKS PASSED')
