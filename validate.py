from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from collections import Counter
from model import d
class Scan(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.links=[];self.h1=0
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.append(d['id'])
  if t=='h1':self.h1+=1
  if t in ('a','link','script'):
   u=d.get('href') or d.get('src')
   if u:self.links.append(u)
pages={}
for p in Path('.').glob('*.html'):
 if p.name.startswith('google'):continue
 a=Scan();a.feed(p.read_text(encoding='utf-8'));assert a.h1==1,(p,'h1',a.h1)
 assert len(a.ids)==len(set(a.ids)),(p,Counter(a.ids).most_common(3))
 pages[p.name]=a
name_ids = {entry['key'] for entry in d['candidates']}
correction_targets = name_ids | {
  key for page in pages.values() for key in page.ids
}
for name,page in pages.items():
 for u in page.links:
  s=urlsplit(u)
  if s.scheme or s.netloc:continue
  p=s.path or name
  assert Path(p).is_file(),(name,u)
  if s.fragment and p in pages:
   if p=='names.html' and s.fragment in name_ids:continue
   if p=='contribute.html' and s.fragment in correction_targets:continue
   assert s.fragment in pages[p].ids,(name,u)
assert 'D7kgadDrrdnB3zpKI3mFbXgS_pk0qoxIMCq4gVQQ17U' in Path('index.html').read_text(encoding='utf-8')
print('PASS',len(pages),'HTML pages with valid local links and unique IDs; verification retained')
