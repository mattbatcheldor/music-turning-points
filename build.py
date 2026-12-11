"""Generate the static archive and an optional self-contained, offline editorial proof.

The set of editions is always read from content/release.json:
  review     editions included in a preview build (editorial proof)
  published  editions included in a production build (the public site)
An edition that is not listed for the chosen build never reaches its pages,
navigation, index, copied assets or search data.
"""
import argparse
import base64
import json
import mimetypes
import os
import re
import shutil
from html import escape as h
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
FAMILY = ['Brand', 'Partnership', 'Creator', 'AI']
REQUIRED_CASE = ['id', 'title', 'year', 'country', 'verb', 'alt', 'caption', 'lead', 'sections', 'limit', 'sources']
REQUIRED_EDITION = ['number', 'title', 'headline', 'intro', 'cases']


def link(route, label, cls=''):
    return f'<a class="{cls}" href="@{route}">{label}</a>'


def years(case):
    """Return (start, end) from a display label without inventing precision."""
    found = [int(y) for y in re.findall(r'\d{4}', case['year'])]
    start = int(case['sort_year']) if 'sort_year' in case else found[0]
    return start, max(found + [start])


def chronological(cases):
    return sorted(cases, key=lambda c: (years(c)[0], years(c)[1], c['id']))


def image_name(case):
    return case.get('image') or case['motif'] + '.webp'


def route_of(case):
    return case['id'].lower()


def validate(editions):
    seen = set()
    for ed in editions:
        missing = [k for k in REQUIRED_EDITION if k not in ed]
        assert not missing, f'Edition {ed.get("number")} lacks {missing}'
        if ed.get('cover_image'):
            ci = ed['cover_image']
            assert all(k in ci for k in ['image', 'alt', 'caption']) and (ROOT / 'assets' / ci['image']).is_file(), f'Edition {ed["number"]} cover image incomplete'
        for c in ed['cases']:
            missing = [k for k in REQUIRED_CASE if k not in c]
            assert not missing, f'{c.get("id")} lacks {missing}'
            assert 'image' in c or 'motif' in c, f'{c["id"]} has no image'
            assert c['id'] not in seen, f'Duplicate case {c["id"]}'
            seen.add(c['id'])
            assert (ROOT / 'assets' / image_name(c)).is_file(), f'{c["id"]} image missing'


def cover_of(ed, by_id, cs):
    """Lead artwork for an edition: its own cover_image, else a named case, else the first case."""
    if ed.get('cover_image'):
        return ed['cover_image']
    return by_id[ed['cover']] if ed.get('cover') else cs[0]


def art(c):
    kind = c.get('kind', 'Editorial illustration')
    credit = f'<br>{h(c["credit"])}' if c.get('credit') else ''
    return (f'<figure class="art"><img src="~{h(image_name(c))}" alt="{h(c["alt"])}" width="750" height="500">'
            f'<figcaption>{h(kind)} · {h(c["caption"])}{credit}</figcaption></figure>')


def track(c, edition):
    info = h(' '.join([c['id'], c['title'], c['year'], c['country'], c['verb'], 'edition ' + edition]
                      + c.get('people', []) + c.get('topics', [])).lower())
    return (f'<a class="track" href="@{route_of(c)}" data-search="{info}" data-country="{h(c["country"])}" data-edition="{edition}">'
            f'<span class="year">{h(c["year"])}</span><img loading="lazy" class="thumb" width="110" height="68" src="~{h(image_name(c))}" alt="">'
            f'<div><span class="k">{h(c["verb"])}</span><h3>{h(c["title"])}</h3><span class="meta">{h(c["country"])}</span></div>'
            f'<span aria-hidden="true" class="rowend">↗</span></a>')


def decades(cases):
    """Edition at a glance: cases grouped by decade, derived from the cases themselves."""
    groups = {}
    for c in chronological(cases):
        groups.setdefault(years(c)[0] // 10 * 10, []).append(c)
    cols = ''.join(
        f'<div class="decade"><h3>{d}s</h3><ol>' + ''.join(
            f'<li>{link(route_of(c), h(c["verb"]))}<span class="meta">{h(c["year"])}</span></li>' for c in cs) + '</ol></div>'
        for d, cs in groups.items())
    return f'<div class="decades">{cols}</div>'


def evidence_table(t):
    head = t['head']
    rows = ''.join('<tr>' + ''.join(f'<td data-label="{h(head[i])}">{h(v)}</td>' for i, v in enumerate(r)) + '</tr>' for r in t['rows'])
    cols = ''.join(f'<th scope="col">{h(x)}</th>' for x in head)
    return (f'<div class="tablewrap"><table class="evidence"><caption>{h(t["caption"])}</caption>'
            f'<thead><tr>{cols}</tr></thead><tbody>{rows}</tbody></table></div>')


def edition_range(ed):
    if ed.get('range'):
        return ed['range']
    cs = ed['cases']
    return f'{min(years(c)[0] for c in cs)} to {max(years(c)[1] for c in cs)}'


def build(editions, dest, offline):
    validate(editions)
    pages = {}
    all_cases = []
    nav = ('<header>' + link('home', '<span class="mark" aria-hidden="true"></span>Music Turning Points', 'logo')
           + '<nav class="navlinks" aria-label="Main">' + link('editions', 'Editions') + link('index', 'Case index') + '</nav></header>')
    family = ''.join(f'<a href="https://mattbatcheldor.github.io/{name.lower()}-turning-points/">{name}</a>' for name in FAMILY)
    footer = ('<footer><span>Turning Points · Founded by Matthew Batcheldor</span><nav class="navlinks" aria-label="Related archives">'
              + family + '<a href="https://www.youtube.com/@TurningPointsFilms">YouTube ↗</a></nav></footer>')
    by_id = {}
    for ed in editions:
        for c in ed['cases']:
            by_id[c['id']] = c
    for ei, ed in enumerate(editions):
        n = ed['number']
        cs = chronological(ed['cases'])
        all_cases.extend(cs)
        er = 'edition-' + n
        cover = cover_of(ed, by_id, cs)
        intro = f'<p class="k">Edition {n} &nbsp; / &nbsp; {h(edition_range(ed))} &nbsp; / &nbsp; {len(cs)} cases</p>'
        arc = f'<p class="arc">{h(ed["arc"])}</p>' if ed.get('arc') else ''
        ednav = [link('edition-' + editions[ix]['number'], arrow + ' Edition ' + editions[ix]['number'] + ' · ' + h(editions[ix]['title']))
                 for ix, arrow in [(ei - 1, '←'), (ei + 1, '→')] if 0 <= ix < len(editions)]
        pages[er] = (ed['title'],
                     f'<section class="hero"><div>{intro}<h1>{h(ed["title"])}.</h1><p class="dek">{h(ed["intro"])}</p>{arc}</div>{art(cover)}</section>'
                     f'<div class="sectionhead"><h2>The edition at a glance</h2><span class="k">By decade</span></div>{decades(cs)}'
                     f'<div class="sectionhead"><h2>Inside the edition</h2><span class="k">Chronological sequence</span></div>'
                     + ''.join(track(c, n) for c in cs)
                     + '<nav class="pager" aria-label="Edition navigation">' + ''.join(ednav) + link('editions', 'All editions →') + '</nav>')
        for i, c in enumerate(cs):
            tb = c.get('table')
            blocks = ''.join(f'<section><h2>{h(t)}</h2><p>{h(p)}</p>' + (evidence_table(tb) if tb and tb['after'] == k else '') + '</section>' for k, (t, p) in enumerate(c['sections']))
            refs = ''.join(f'<li><a href="{h(url)}">{h(name)} ↗</a></li>' for name, url in c['sources'])
            people = f'<p class="meta people">In this story: {h("; ".join(c["people"]))}</p>' if c.get('people') else ''
            prev = link(route_of(cs[i - 1]), '← ' + h(cs[i - 1]['verb'])) if i else link(er, '← Edition ' + n)
            if i + 1 < len(cs):
                nxt = link(route_of(cs[i + 1]), h(cs[i + 1]['verb']) + ' →')
            elif ei + 1 < len(editions):
                nxt = link('edition-' + editions[ei + 1]['number'], 'Edition ' + editions[ei + 1]['number'] + ' →')
            else:
                nxt = link('index', 'Case index →')
            pages[route_of(c)] = (c['title'],
                f'<article><div class="hero"><div><p class="k">{link(er, "Edition " + n)} &nbsp; / &nbsp; {h(c["id"])}</p><h1>{h(c["title"])}</h1>'
                f'<p class="dek">{h(c["lead"])}</p></div>{art(c)}</div><div class="paper"><div><div class="k">{h(c["year"])}<br>{h(c["country"])}</div>{people}</div>'
                f'<div class="story">{blocks}</div></div><section class="sources"><h2>Evidence &amp; listening</h2><p>{h(c["limit"])}</p><ul>{refs}</ul></section></article>'
                f'<nav class="pager" aria-label="Case navigation">{prev}{nxt}</nav>')
    lead_ed = editions[0]
    lead = by_id[lead_ed['home_cover']] if lead_ed.get('home_cover') else chronological(lead_ed['cases'])[0]
    total = len(all_cases)
    plural = lambda k, word: f'{k} {word}' + ('' if k == 1 else 's')
    pages['home'] = ('Music Turning Points',
        f'<section class="hero"><div><p class="k">The music archive &nbsp; / &nbsp; {plural(len(editions), "edition")} &nbsp; / &nbsp; {plural(total, "case")}</p>'
        f'<h1>Music<br><em>Turning Points.</em></h1><p class="dek">{h(lead_ed["headline"])} An independent archive of the people, machines and decisions that changed what music could be and who could hear it.</p>'
        f'{link("edition-" + lead_ed["number"], "Read the opening edition →", "cta")}</div>{art(lead)}</section>'
        f'<div class="sectionhead"><h2>The editions</h2><span class="k">{link("editions", "All editions →")}</span></div>'
        + ''.join(edition_row(ed, by_id) for ed in editions)
        + f'<div class="sectionhead"><h2>{h(lead_ed["title"])}</h2><span class="k">The opening sequence</span></div>'
        + ''.join(track(c, lead_ed['number']) for c in chronological(lead_ed['cases'])))
    pages['editions'] = ('Editions',
        '<div class="archive-index"><div class="indexhead"><p class="k">Music Turning Points</p><h1>The editions.</h1>'
        f'<p class="dek">{plural(len(editions), "edition")} and {plural(total, "case")}, each in chronological order.</p></div>'
        + ''.join(edition_row(ed, by_id) for ed in editions) + '</div>')
    eds = ''.join(f'<option value="{ed["number"]}">Edition {ed["number"]} · {h(ed["title"])}</option>' for ed in editions)
    opts = ''.join(f'<option>{h(s)}</option>' for s in sorted({c['country'] for c in all_cases}))
    ed_of = {c['id']: ed['number'] for ed in editions for c in ed['cases']}
    pages['index'] = ('Case index',
        '<div class="archive-index"><div class="indexhead"><p class="k">Music Turning Points</p><h1>The case index.</h1></div>'
        '<div class="filters" hidden><label>Search cases<input type="search" placeholder="Name, year, topic or case ID"></label>'
        f'<label>Edition<select class="f-edition"><option value="">All editions</option>{eds}</select></label>'
        f'<label>Country<select class="f-country"><option value="">All countries</option>{opts}</select></label>'
        '<button type="button" class="clear">Clear filters</button></div><p class="result" role="status"></p>'
        + ''.join(track(c, ed_of[c['id']]) for c in chronological(all_cases)) + '</div>')
    paths = {k: 'index.html' if k == 'home' else ('the-index' if k == 'index' else k.lower()) + '/index.html' for k in pages}
    css = (ROOT / 'assets/journal.css').read_text()
    js = (ROOT / 'assets/index.js').read_text()

    def doc(title, style, body, script, description=''):
        meta = f'<meta name="description" content="{h(description)}">' if description else ''
        return (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                f'<meta name="color-scheme" content="dark">{meta}<title>{h(title)} | Music Turning Points</title>{style}</head><body>'
                f'<a class="skip" href="#main">Skip to content</a>{nav}<main id="main" tabindex="-1">{body}</main>{footer}{script}</body></html>')

    def route(text, fn):
        return re.sub(r'href="@([^"]+)"', lambda m: 'href="' + fn(m[1]) + '"', text)

    assets = dest / 'assets'
    assets.mkdir(parents=True)
    names = {'journal.css', 'index.js'} | {image_name(c) for c in all_cases} | {ed['cover_image']['image'] for ed in editions if ed.get('cover_image')}
    for name in names:
        shutil.copyfile(ROOT / 'assets' / name, assets / name)
    descriptions = {route_of(c): c['lead'] for c in all_cases}
    for key, (title, body) in pages.items():
        path = dest / paths[key]
        path.parent.mkdir(parents=True, exist_ok=True)
        rel = lambda target: os.path.relpath(target, path.parent)
        html = doc(title, '<link rel="stylesheet" href="~journal.css">', body, '<script src="~index.js"></script>', descriptions.get(key, ''))
        path.write_text(route(html, lambda k: rel(dest / paths[k])).replace('="~', '="' + rel(assets) + '/'))
    (dest / '.nojekyll').touch()
    if offline:
        views = ''.join(f'<div data-page="{k}" data-title="{h(title)}"' + ('' if k == 'home' else ' hidden') + '>' + body + '</div>' for k, (title, body) in pages.items())
        router = ("function show(){const key=location.hash.slice(1)||'home';if(key==='main')return;const views=[...document.querySelectorAll('[data-page]')];"
                  "const page=views.find(v=>v.dataset.page===key)||views.find(v=>v.dataset.page==='home');views.forEach(v=>v.hidden=v!==page);"
                  "document.title=page.dataset.title+' | Music Turning Points';window.scrollTo(0,0);document.querySelector('main').focus({preventScroll:true})}"
                  "addEventListener('hashchange',show);show();")
        html = route(doc('Music Turning Points', '<style>' + css + '</style>', views, '<script>' + js + router + '</script>'), lambda k: '#' + k)
        # Embed each image once and reuse its data URI in the standalone proof.
        data = {}
        for name in names - {'journal.css', 'index.js'}:
            mime = mimetypes.guess_type(name)[0] or 'image/webp'
            data[name] = f'data:{mime};base64,' + base64.b64encode((assets / name).read_bytes()).decode()
        html = html.replace('src="~', 'data-art="').replace('</body>', '<script>const pictures=' + json.dumps(data)
                            + ';document.querySelectorAll("[data-art]").forEach(img=>img.src=pictures[img.dataset.art]);</script></body>')
        offline.write_text(html)


def edition_row(ed, by_id):
    cs = chronological(ed['cases'])
    cover = cover_of(ed, by_id, cs)
    return (f'<a class="track" href="@edition-{ed["number"]}"><span class="year">{ed["number"]}</span>'
            f'<img loading="lazy" class="thumb" width="110" height="68" src="~{h(image_name(cover))}" alt="">'
            f'<div><span class="k">{h(edition_range(ed))} · {len(cs)} cases</span><h3>{h(ed["title"])}</h3><span class="meta">{h(ed["headline"])}</span></div>'
            f'<span aria-hidden="true" class="rowend">↗</span></a>')


def select_editions(release, preview, content):
    numbers = release['review' if preview else 'published']
    assert set(release['published']) <= set(release['review']), 'Published editions must also be under review'
    return [json.loads((content / f'edition-{n}.json').read_text()) for n in sorted(numbers)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--offline", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--release", type=Path, default=ROOT / 'content/release.json')
    parser.add_argument("--content", type=Path, default=ROOT / 'content')
    args = parser.parse_args()
    release = json.loads(args.release.read_text())
    numbers = release['review' if args.preview else 'published']
    if not numbers:
        parser.exit(2, 'No approved editions for this build.\n')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    if args.out.exists():
        parser.error("Choose a fresh output directory.")
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        output = Path(tmp) / 'site'
        build(select_editions(release, args.preview, args.content), output, args.offline)
        output.rename(args.out)
