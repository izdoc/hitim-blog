"""Validate generated local navigation and all downloaded asset references."""
from pathlib import Path
from urllib.parse import urlparse, unquote
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]
out=root/'dist';errors=[];count=0
for f in out.rglob('*.html'):
    text=f.read_text();s=BeautifulSoup(text,'html.parser');count+=1
    if '__BASE__' in text or '__SITE__' in text: errors.append(f'{f}: unresolved template token')
    nav=s.select_one('nav[aria-label="Primary"]')
    if not nav or 'Wiki' not in nav.get_text(): errors.append(f'{f}: missing Wiki menu')
    for tag in s.select('img[src],link[rel=stylesheet],a[href]'):
        value=tag.get('src') or tag.get('href');u=urlparse(value)
        if u.scheme or u.netloc or not u.path: continue
        path=unquote(u.path)
        if '/assets/' in path: target=out/'assets'/path.split('/assets/',1)[1]
        else:
            # Infer deployment base from Home navigation, works on custom domains and project sites.
            home=nav.select_one('a')['href'].rstrip('/')
            if home and path.startswith(home+'/'): path=path[len(home):]
            target=out/path.lstrip('/')
        if path.endswith('/'): target=target/'index.html'
        if not target.exists(): errors.append(f'{f.relative_to(out)}: missing {value}')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {count} HTML pages; local links/assets and Wiki menu verified.')
