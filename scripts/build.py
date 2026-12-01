"""Build the WordPress snapshots and Markdown wiki as a static GitHub Pages site."""
from pathlib import Path
import argparse, shutil, html, re, json
from urllib.parse import quote
import markdown
from bs4 import BeautifulSoup
ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('--base-url', default='/hitim-blog', help='Empty for a custom domain or user site')
p.add_argument('--site-url', default='https://izdoc.github.io')
a = p.parse_args()
base = '/' + a.base_url.strip('/') if a.base_url.strip('/') else ''
site = a.site_url.rstrip('/') + base
out = ROOT / 'dist'
if out.exists(): shutil.rmtree(out)
out.mkdir()
shutil.copytree(ROOT / 'assets', out / 'assets')
def write(path, text):
    target = out / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text.replace('__BASE__', base).replace('__SITE__', site), encoding='utf-8')
for name, dest in [('home','index.html'),('cv','cv/index.html'),('who-am-i','who-am-i/index.html')]:
    write(dest, (ROOT / 'templates' / (name + '.html')).read_text())

def shell(title, body, path):
    soup = BeautifulSoup((ROOT/'templates/cv.html').read_text(), 'html.parser')
    soup.title.string = title + ' – Tim Nguyen'
    main = soup.find('main')
    main.clear()
    fragment = BeautifulSoup('<article class="wiki-content"><p class="wiki-breadcrumb"><a href="__BASE__/wiki/">Wiki</a></p><h1>'+html.escape(title)+'</h1>'+body+'</article>', 'html.parser')
    main.append(fragment)
    for tag in soup.select('meta[property="og:title"]'): tag['content'] = title
    for tag in soup.select('meta[property="og:url"]'): tag['content'] = '__SITE__/' + path
    for tag in soup.select('meta[name="description"], meta[property="og:description"]'): tag.decompose()
    write(path+'index.html', str(soup))

entries=[]
for f in sorted((ROOT/'wiki').rglob('*.md')):
    if f.name.startswith('_'): continue
    text=f.read_text(encoding='utf-8')
    title_match=re.search(r'^#\s+(.+)$',text,re.M)
    title=title_match[1] if title_match else f.stem.replace('-',' ').title()
    text=re.sub(r'^#\s+.+\n?', '', text, count=1, flags=re.M)
    slug=f.relative_to(ROOT/'wiki').with_suffix('').as_posix()
    path='wiki/'+slug+'/'
    rendered=markdown.markdown(text, extensions=['tables','fenced_code','toc','sane_lists'])
    soup=BeautifulSoup(rendered,'html.parser')
    # Markdown links are resolved relative to the source .md file.
    for link in soup.select('a[href]'):
        href=link['href']; target, sep, anchor=href.partition('#')
        if target.endswith('.md') and '://' not in target:
            dest=(f.parent/target).resolve()
            try: rel=dest.relative_to(ROOT/'wiki').with_suffix('').as_posix()
            except ValueError: continue
            link['href']='__BASE__/wiki/'+quote(rel)+'/'+('#'+anchor if sep else '')
    edit='https://github.com/izdoc/hitim-blog/edit/main/wiki/'+quote(f.relative_to(ROOT/'wiki').as_posix())
    shell(title, str(soup)+'<hr><p><a href="'+edit+'">Sửa bài này trên GitHub</a></p>',path)
    entries.append((title,slug))
listing='<p>Ghi chú, tài liệu học tập và kiến thức kỹ thuật của Tim.</p><ul class="wiki-list">'+''.join('<li><a href="__BASE__/wiki/'+quote(slug)+'/">'+html.escape(title)+'</a></li>' for title,slug in entries)+'</ul>'
shell('Wiki',listing,'wiki/')
shell('Không tìm thấy trang','<p>Trang anh tìm chưa tồn tại. <a href="__BASE__/">Về trang chủ</a>.</p>','404/')
shutil.copyfile(out/'404/index.html',out/'404.html')
(out/'.nojekyll').touch()
# Keep downloadable originals alongside rendered pages.
shutil.copytree(ROOT/'wiki',out/'wiki-source')
print(f'Built 3 original pages and {len(entries)} Markdown article(s) at {out}; base={base!r}')
