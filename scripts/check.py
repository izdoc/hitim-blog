"""Validate generated local navigation and all downloaded asset references."""
import argparse
from pathlib import Path
from urllib.parse import urlparse, unquote
from bs4 import BeautifulSoup
parser = argparse.ArgumentParser()
parser.add_argument('--base-url', help='Expected URL prefix, or an empty string for a root deployment')
args = parser.parse_args()
root=Path(__file__).resolve().parents[1]
out=root/'dist';errors=[];count=0
for f in out.rglob('*.html'):
    text=f.read_text();s=BeautifulSoup(text,'html.parser');count+=1
    if '__BASE__' in text or '__SITE__' in text: errors.append(f'{f}: unresolved template token')
    nav=s.select_one('nav[aria-label="Primary"]')
    if not nav or 'Wiki' not in nav.get_text():
        errors.append(f'{f}: missing Wiki menu')
        continue
    home = nav.select_one('a')['href'].rstrip('/')
    base = args.base_url.rstrip('/') if args.base_url is not None else home
    if home != base:
        errors.append(f'{f.relative_to(out)}: menu starts at {home!r}, expected {base!r}')
    for tag in s.select('img[src],link[href],script[src],a[href]'):
        value=tag.get('src') or tag.get('href')
        u=urlparse(value)
        if u.scheme or u.netloc or not u.path: continue
        path=unquote(u.path)
        if path.startswith('/'):
            if base and not path.startswith(base + '/'):
                errors.append(f'{f.relative_to(out)}: wrong base in {value}')
                continue
            path = path[len(base):]
            target = out / path.lstrip('/')
        else:
            target = f.parent / path
        if path.endswith('/'): target=target/'index.html'
        if not target.exists(): errors.append(f'{f.relative_to(out)}: missing {value}')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {count} HTML pages; local links/assets and Wiki menu verified.')
