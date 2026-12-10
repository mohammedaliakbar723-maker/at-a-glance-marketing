"""Validate generated SEO metadata and sitemap consistency after build."""
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET

class Head(HTMLParser):
    def __init__(self):
        super().__init__(); self.canonical=[]; self.description=[]; self.titles=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='title': self.titles+=1
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href',''))
        if tag=='meta' and a.get('name')=='description': self.description.append(a.get('content',''))

root=Path('dist')
urls=[x.text for x in ET.parse(root/'sitemap.xml').findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert urls and len(urls)==len(set(urls)), 'Missing or duplicate sitemap URLs'
seen=[]
for p in sorted(root.rglob('*.html')):
    if p.relative_to(root).as_posix() in ('404.html','thanks.html'): continue
    h=Head(); h.feed(p.read_text(encoding='utf-8'))
    assert h.titles==1 and len(h.description)==1 and h.description[0].strip(), f'Metadata: {p}'
    assert len(h.canonical)==1 and h.canonical[0].startswith('https://'), f'Canonical: {p}'
    seen.extend(h.canonical)
assert sorted(seen)==sorted(urls), 'Canonical and sitemap URLs differ'
print(f'Validated {len(seen)} pages')
