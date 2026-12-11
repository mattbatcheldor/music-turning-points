from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect
import json,collections
root=Path('delivery/review').resolve()
proof=Path('delivery/Music-Turning-Points-Edition-01.html').resolve()
files=list(root.rglob('*.html')); assert len(files)==7
links=0
class Inspector(HTMLParser):
 def handle_starttag(self,tag,attrs):
  global links
  attrs=dict(attrs)
  if tag=='img':assert 'alt' in attrs
  for name in ['src','href']:
   if name in attrs:
    url=urlsplit(attrs[name])
    if not url.netloc and url.path:
     assert (f.parent/url.path).is_file(),(f,url)
     links+=1
for f in files:
 Inspector().feed(f.read_text())
 assert f.read_text().count('<h1>')==1
 assert 'MUS-002' not in f.read_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('shutil').which('google-chrome') or '/usr/bin/chromium',args=['--no-sandbox'])
 errors=[]
 for width in [320,390,768,1440]:
  p=b.new_page(viewport={'width':width,'height':900})
  p.on('pageerror',lambda err:errors.append(str(err)))
  for f in files+[proof]:
   p.goto(f.as_uri());p.locator('main').wait_for()
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,f)
   assert p.evaluate('Array.from(document.images).filter(i=>i.loading!=="lazy" && i.offsetWidth).every(i=>i.complete && i.naturalWidth)'),(width,f)
  p.get_by_role('link',name='Read the opening edition').click()
  p.get_by_role('link',name='Case index',exact=True).first.click()
  p.locator('input').fill('Caruso');assert p.locator('.track:visible').count()==1
  p.locator('select').select_option('France');assert p.locator('.track:visible').count()==0
  p.locator('input').fill('');assert p.locator('.track:visible').count()==1
  p.locator('.track:visible').click();expect(p.locator('h1:visible')).to_contain_text('Scott')
  if width in [390,1440]:
   p.goto((root/'index.html').as_uri());p.screenshot(path=f'delivery/home-{width}.png');p.locator('.cta').click();p.locator('.track').first.click();expect(p.locator('h1')).to_contain_text('Scott');p.screenshot(path=f'delivery/case-{width}.png')
  p.close()
 assert not errors,errors
print(len(files),'static pages;',links,'internal references; 32 viewport/page checks; offline routing and intersection of filters passed.')
