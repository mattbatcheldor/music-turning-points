"""Generate static pages and an optional self-contained, offline editorial proof."""
import argparse
import base64
import json
import os
import re
import shutil
from html import escape as h
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
FAMILY = ['Brand','Partnership','Creator','AI']
def link(route, label, cls=''):
    return f'<a class="{cls}" href="@{route}">{label}</a>'

def art(c):
    return f'<figure class="art"><img src="~{h(c["motif"])}.webp" alt="{h(c["alt"])}" width="750" height="500"><figcaption>Editorial illustration · {h(c["caption"])}</figcaption></figure>'

def track(c):
    info = h(" ".join(c[k] for k in ["id","title","year","country","verb"]).lower())
    return f'<a class="track" href="@{c["id"]}" data-search="{info}" data-country="{h(c["country"])}"><span class="year">{h(c["year"])}</span><img loading="lazy" class="thumb" width="110" height="68" src="~{c["motif"]}.webp" alt=""><div><span class="k">{h(c["verb"])}</span><h3>{h(c["title"])}</h3><span class="meta">{h(c["country"])}</span></div><span aria-hidden="true" class="rowend">↗</span></a>'

def build(editions, dest, offline):
    pages = {}
    all_cases = []
    first = editions[0]
    first_route = 'edition-'+first['number']
    nav = '<header>'+link('home','<span class="mark" aria-hidden="true"></span>Music Turning Points','logo')+'<nav class="navlinks" aria-label="Main">'+link(first_route,'Editions')+link('index','Case index')+'</nav></header>'
    family = ''.join(f'<a href="https://mattbatcheldor.github.io/{name.lower()}-turning-points/">{name}</a>' for name in FAMILY)
    footer = '<footer><span>Turning Points · Founded by Matthew Batcheldor</span><nav class="navlinks" aria-label="Related archives">'+family+'<a href="https://www.youtube.com/@TurningPointsFilms">YouTube ↗</a></nav></footer>'
    for ei,ed in enumerate(editions):
        n = ed['number']
        cs = sorted(ed['cases'],key=lambda c:(int(re.search(r'\d{4}',c['year'])[0]),c['id']))
        all_cases.extend(cs)
        er = 'edition-'+n
        intro = f'<p class="k">Edition {n} &nbsp; / &nbsp; {h(cs[0]["year"])} — {h(cs[-1]["year"])}</p>'
        ednav = [link('edition-'+other['number'],arrow+' Edition '+other['number']) for ix,arrow in [(ei-1,'←'),(ei+1,'→')] if 0<=ix<len(editions) for other in [editions[ix]]]
        pages[er]=(ed['title'],f'<section class="hero"><div>{intro}<h1>{h(ed["title"])}.</h1><p class="dek">{h(ed["intro"])}</p></div>{art(cs[0])}</section><div class="sectionhead"><h2>Inside the edition</h2><span class="k">Chronological sequence</span></div>'+''.join(map(track,cs))+'<nav class="pager" aria-label="Edition navigation">'+''.join(ednav)+link('index','Browse the case index →')+'</nav>')
        for i,c in enumerate(cs):
            blocks=''.join(f'<section><h2>{h(t)}</h2><p>{h(p)}</p></section>' for t,p in c['sections'])
            refs=''.join(f'<li><a href="{h(url)}">{h(name)} ↗</a></li>' for name,url in c['sources'])
            prev=link(cs[i-1]['id'],'← '+h(cs[i-1]['verb'])) if i else link(er,'← Edition '+n)
            nxt=link(cs[i+1]['id'],h(cs[i+1]['verb'])+' →') if i+1<len(cs) else link('index','Case index →')
            pages[c['id']]=(c['title'],f'<article><div class="hero"><div><p class="k">{link(er,"Edition "+n)} &nbsp; / &nbsp; {h(c["id"])}</p><h1>{h(c["title"])}</h1><p class="dek">{h(c["lead"])}</p></div>{art(c)}</div><div class="paper"><div class="k">{h(c["year"])}<br>{h(c["country"])}</div><div class="story">{blocks}</div></div><section class="sources"><h2>Evidence &amp; listening</h2><p>{h(c["limit"])}</p><ul>{refs}</ul></section></article><nav class="pager" aria-label="Case navigation">{prev}{nxt}</nav>')
    pages['home']=('Music Turning Points',f'<section class="hero"><div><p class="k">The music archive &nbsp; / &nbsp; Edition {first["number"]}</p><h1>Music<br><em>Turning Points.</em></h1><p class="dek">{h(first["headline"])} Four encounters with the tools and people who made a performance repeatable.</p>{link(first_route,"Read the opening edition →","cta")}</div>{art(first["cases"][1])}</section><div class="sectionhead"><h2>{h(first["title"])}</h2><span class="k">The opening sequence</span></div>'+''.join(map(track,first['cases']))+'<nav class="pager">'+''.join(link("edition-"+e["number"],"Edition "+e["number"]+" · "+h(e["title"])) for e in editions)+'</nav>')
    opts=''.join(f'<option>{h(s)}</option>' for s in sorted({c['country'] for c in all_cases}))
    pages['index']=('Case index','<div class="archive-index"><div class="indexhead"><p class="k">Music Turning Points</p><h1>The case index.</h1></div><div class="filters"><label>Search cases<input type="search" placeholder="Name, year, topic or case ID"></label><label>Country<select><option value="">All countries</option>'+opts+'</select></label></div><p class="result" role="status"></p>'+''.join(map(track,sorted(all_cases,key=lambda c:(int(re.search(r'\d{4}',c['year'])[0]),c['id']))))+'</div>')
    paths={k:('index.html' if k=='home' else ('the-index' if k=='index' else k.lower())+'/index.html') for k in pages}
    css=(ROOT/'assets/journal.css').read_text()
    js=(ROOT/'assets/index.js').read_text()
    def doc(title,style,body,script):
        return f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="dark"><title>{h(title)} | Music Turning Points</title>{style}</head><body><a class="skip" href="#main">Skip to content</a>{nav}<main id="main" tabindex="-1">{body}</main>{footer}{script}</body></html>'
    def route(text,fn):
        return re.sub(r'href="@([^"]+)"',lambda m:'href="'+fn(m[1])+'"',text)
    assets=dest/'assets'
    assets.mkdir(parents=True)
    names={'journal.css','index.js'}|{c['motif']+'.webp' for c in all_cases}
    for name in names: shutil.copyfile(ROOT/'assets'/name,assets/name)
    for key,(title,body) in pages.items():
        path=dest/paths[key]
        path.parent.mkdir(exist_ok=True)
        rel=lambda target:os.path.relpath(target,path.parent)
        html=doc(title,'<link rel="stylesheet" href="~journal.css">',body,'<script src="~index.js"></script>')
        path.write_text(route(html,lambda k:rel(dest/paths[k])).replace('="~','="'+rel(assets)+'/'))
    (dest/'.nojekyll').touch()
    if offline:
        views=''.join(f'<div data-page="{k}" data-title="{h(title)}"'+('' if k=='home' else ' hidden')+'>'+body+'</div>' for k,(title,body) in pages.items())
        router="""function show(){const key=location.hash.slice(1)||'home';if(key==='main')return;const views=[...document.querySelectorAll('[data-page]')];const page=views.find(v=>v.dataset.page===key)||views.find(v=>v.dataset.page==='home');views.forEach(v=>v.hidden=v!==page);document.title=page.dataset.title+' | Music Turning Points';window.scrollTo(0,0);document.querySelector('main').focus({preventScroll:true})}addEventListener('hashchange',show);show();"""
        html=route(doc('Music Turning Points','<style>'+css+'</style>',views,'<script>'+js+router+'</script>'),lambda k:'#'+k)
        # Embed each image once and reuse its data URI in the standalone proof.
        data={c['motif']+'.webp':base64.b64encode((assets/(c['motif']+'.webp')).read_bytes()).decode() for c in all_cases}
        html=html.replace('src="~','data-art="').replace('</body>','<script>const pictures='+json.dumps(data)+';document.querySelectorAll("[data-art]").forEach(img=>img.src="data:image/webp;base64,"+pictures[img.dataset.art]);</script></body>')
        offline.write_text(html)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--preview",action="store_true")
    parser.add_argument("--offline",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    release=json.loads((ROOT/'content/release.json').read_text())
    numbers=release['review' if args.preview else 'published']
    if not numbers: parser.exit(2,'No approved editions for this build.\n')
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        output=Path(tmp)/'site'
        build([json.loads((ROOT/f'content/edition-{n}.json').read_text()) for n in numbers],output,args.offline)
        if args.out.exists(): parser.error("Choose a fresh output directory.")
        output.rename(args.out)
