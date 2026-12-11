"""Build the private editorial desk for all imported editions. Never used by Pages."""
import json
import re
from collections import defaultdict
from html import escape as h
from pathlib import Path
import sys
from urllib.parse import urlsplit

p=Path(sys.argv[1])
desk=p/'desk'
desk.mkdir(exist_ok=True)
records=json.loads((p/'records.json').read_text())
groups=defaultdict(list)
for r in records: groups[r['edition']].append(r)
def page(title,body):
    return '<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+h(title)+'</title><style>body{max-width:66ch;margin:4vw auto;padding:1rem;color:#342235;background:#faf2e6;font:19px/1.6 Georgia}h1,h2{line-height:1.15}a{color:#663b4a}section{border-top:1px solid #ac908d;padding:1rem 0}small{font:14px system-ui}</style><main><small>PRIVATE EDITORIAL WORKING COPY</small><h1>'+h(title)+'</h1>'+body+'</main></html>'
index=[]
for n,cases in sorted(groups.items()):
    title=cases[0]['edition_name']
    cases.sort(key=lambda c:(int(re.search(r'\d{4}',c['date_year'])[0]),c['id']))
    entries=[]
    for r in cases:
        case=r['id']
        entry=f'<a href="{case}.html">{h(r["date_year"])} · {h(r["title"])}</a>'
        entries.append(entry)
        sections=''.join(f'<section><h2>{h(k.replace("_"," ").capitalize())}</h2><p>{h(r[k])}</p></section>' for k in ['historical_context','pivotal_decision','what_changed','why_it_mattered','documented_impact','long_term_legacy','original_editorial_insight','evidence_confidence'])
        refs=[u.strip() for k in ['primary_source_urls','secondary_source_urls'] for u in r[k].split('|') if urlsplit(u.strip()).scheme in ['http','https']]
        sources=''.join(f'<li><a href="{h(u)}">{h(urlsplit(u).netloc)}</a></li>' for u in refs)
        (desk/(case+'.html')).write_text(page(r['title'],f'<a href="edition-{n}.html">Edition {n}</a> · {case} · {h(r["country"])} · {h(r["date_year"])}'+sections+'<ul>'+sources+'</ul>'))
    index.append(f'<a href="edition-{n}.html">{n} · {h(title)} ({len(cases)})</a>')
    (desk/f'edition-{n}.html').write_text(page(title,'<a href="index.html">All editions</a><ol>'+''.join('<li>'+s+'</li>' for s in entries)+'</ol>'))
(desk/'index.html').write_text(page("Music editorial desk",'<ol>'+''.join('<li>'+s+'</li>' for s in index)+'</ol>'))
