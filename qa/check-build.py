"""Offline release gate: all local links, media and edition anchors must exist."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json

root=Path(__file__).resolve().parents[1]
out=root/'dist'
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.ids=set()
        self.refs=[]
        self.path=path
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        props=dict(attrs)
        if key:=props.get('id'):
            assert key not in self.ids,(self.path.name,key)
            self.ids.add(key)
        for key in ('src','href','poster'):
            if value:=props.get(key):self.refs.append(value)

pages={p:Page(p) for p in out.glob('*.html')}
assert len(pages)==18,len(pages)
for p,page in pages.items():
    for ref in page.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc:continue
        path=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert path.is_relative_to(out),ref
        assert path.is_file(),(p.name,ref)
        if u.fragment and path in pages:
            assert unquote(u.fragment) in pages[path].ids,(p.name,ref)
assert {'evidence','visual-lesson','nasa-date','map-retry'}<=pages[out/'atlas.html'].ids
assert 'v11.0' in (out/'index.html').read_text(encoding='utf-8')
corpus=json.loads((root/'content/fulltexts.json').read_text(encoding='utf-8'))['documents']
for form in corpus[3:]:
    name=form['key']
    assert {f'{name}-{i}' for i in range(1,len(form['sections'])+1)}<=pages[out/f'reader-{name}.html'].ids
routes=json.loads((root/'content/connections-v9.json').read_text(encoding='utf-8'))
assert len(routes)==6
assert {f'thread-{route["id"]}' for route in routes}<=pages[out/'connections.html'].ids
workshop=json.loads((root/'content/creed-workshop-v10.json').read_text(encoding='utf-8'))
assert len(workshop['cases'])==6 and {f'case-{case["id"]}' for case in workshop['cases']}<=pages[out/'discernment.html'].ids
for key,dossier in workshop['dossiers'].items():
    assert len(dossier['stops'])==4 and {f'{key}-station-{i}' for i in range(1,5)}<=pages[out/f'{key}-study.html'].ids
assert len(json.loads((root/'content/history-v5.json').read_text(encoding='utf-8'))['timeline'])==9
assert (out/'media/creeds-24s.mp4').stat().st_size>10000
print('Verified 18 pages, all local links, six independent originals, study routes, doctrine cases and history stations.')

