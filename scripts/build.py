"""Build the WordPress snapshots and Markdown wiki as a static GitHub Pages site."""
from datetime import date
from pathlib import Path
import argparse, shutil, html, re
from urllib.parse import quote, urlsplit, urlunsplit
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

posts_dir = ROOT / 'posts'
posts = []
for source in sorted(posts_dir.glob('*.md'), reverse=True):
    if source.name.startswith('_'):
        continue
    match = re.fullmatch(r'(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)', source.stem)
    title, _, body = source.read_text(encoding='utf-8').partition('\n')
    if not match or not title.startswith('# ') or not title[2:].strip():
        raise ValueError(f'{source.name}: expected YYYY-MM-DD-slug.md and a # Title on the first line')
    published = date.fromisoformat(match[1])
    path = f'{published:%Y/%m/%d}/{match[2]}/'
    posts.append((source, published, path, title[2:].strip(), body))

post_routes = {source: path for source, _, path, _, _ in posts}
recent_posts = ''.join(
    f'<li><a class="wp-block-latest-posts__post-title" href="__BASE__/{path}">{html.escape(title)}</a></li>'
    for _, _, path, title, _ in posts[:5]
)
def write(path, text):
    target = out / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text.replace('__BASE__', base).replace('__SITE__', site), encoding='utf-8')
def site_template(name):
    soup = BeautifulSoup((ROOT / 'templates' / (name + '.html')).read_text(), 'html.parser')
    for listing in soup.select('.wp-block-latest-posts__list'):
        listing.clear()
        listing.append(BeautifulSoup(recent_posts, 'html.parser'))
    return soup

def shell(title, body, path, breadcrumb='<a href="__BASE__/wiki/">Wiki</a>', content_lang=None, index_page=False):
    soup = site_template('cv')
    soup.title.string = title + ' – Tim Nguyen'
    main = soup.find('main')
    main.clear()
    if index_page:
        fragment = BeautifulSoup(body, 'html.parser')
        soup.select_one('#wp-skip-link')['href'] = '#wp--skip-link--target'
    else:
        fragment = BeautifulSoup('<article class="wiki-content"><p class="wiki-breadcrumb">'+breadcrumb+'</p><h1>'+html.escape(title)+'</h1>'+body+'</article>', 'html.parser')
    if content_lang:
        fragment.h1['lang'] = content_lang
        fragment.select_one('.wiki-article-body')['lang'] = content_lang
    main.append(fragment)
    if main.select('code.language-mermaid'):
        script = soup.new_tag('script', type='module')
        script.string = """
import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11.12.0/dist/mermaid.esm.min.mjs';
for (const code of document.querySelectorAll('code.language-mermaid')) {
    const diagram = document.createElement('div');
    diagram.className = 'mermaid';
    diagram.textContent = code.textContent;
    code.parentElement.replaceWith(diagram);
}
mermaid.initialize({ startOnLoad: true, securityLevel: 'strict', theme: 'neutral' });
"""
        soup.body.append(script)
    for tag in soup.select('meta[property="og:title"]'): tag['content'] = title
    for tag in soup.select('meta[property="og:url"]'): tag['content'] = '__SITE__/' + path
    for tag in soup.select('meta[name="description"], meta[property="og:description"]'): tag.decompose()
    write(path+'index.html', str(soup))

home = site_template('home')
feed = home.select_one('.wp-block-post-template')
for source, published, path, title, body in posts:
    rendered = BeautifulSoup(markdown.markdown(body, extensions=['tables', 'fenced_code', 'toc', 'sane_lists']), 'html.parser')
    for node in rendered.select('a[href], img[src]'):
        attr = 'href' if node.name == 'a' else 'src'
        url = urlsplit(node[attr])
        if not url.path or url.scheme or url.netloc or url.path.startswith('/'):
            continue
        target = (source.parent / url.path).resolve()
        if target in post_routes:
            path_to_target = post_routes[target]
        elif target.is_relative_to(ROOT / 'assets'):
            path_to_target = quote(target.relative_to(ROOT).as_posix())
        else:
            continue
        node[attr] = urlunsplit(('', '', '__BASE__/' + path_to_target, url.query, url.fragment))
    display_date = f'{published.day} {published.strftime("%B")} {published.year}'
    time = f'<time datetime="{published.isoformat()}">{display_date}</time>'
    shell(title, f'<div class="wp-block-post-date">{time}</div>{rendered}', path,
          '<a href="__BASE__/">Home</a>')
    first_paragraph = rendered.find('p')
    excerpt = first_paragraph.get_text(' ', strip=True) if first_paragraph else ''
    if len(excerpt) > 260:
        excerpt = excerpt[:260].rsplit(' ', 1)[0] + '…'
    feed.append(BeautifulSoup(
        f'<li class="wp-block-post"><article class="post-preview">'
        f'<h2 class="wp-block-post-title has-2-x-large-font-size">'
        f'<a href="__BASE__/{path}">{html.escape(title)}</a></h2>'
        f'<div class="wp-block-post-date">{time}</div>'
        f'<p>{html.escape(excerpt)}</p><p><a href="__BASE__/{path}">Read article</a></p>'
        '</article></li>', 'html.parser'))
write('index.html', str(home))
for name in ('cv', 'who-am-i'):
    write(f'{name}/index.html', str(site_template(name)))

entries=[]
wiki_collections = {
    'solutions-architects-handbook-4e-vi': (
        'Solutions Architect’s Handbook',
        'Read the first three chapters in Vietnamese, covering the role of solutions architects, generative and agentic AI, and solution architecture design principles.',
    ),
    'securities-wiki': (
        'Securities Wiki',
        'Explore Vietnam’s securities markets, trading workflows, brokerage operations and system architecture, with workshops and practical exercises.',
    ),
    'database-wiki': (
        'Database Engineering Wiki',
        'Explore data modeling, transactions, SQL performance, security and database operations, with financial-domain examples and SQL Server labs.',
    ),
    'network-fundamentals-wiki': (
        'Network Fundamentals Wiki',
        'Learn networking from the ground up, from IP addressing and routing to Windows Server networking. Includes hands-on labs and review questions.',
    ),
    'network-security-wiki': (
        'Network Security Wiki',
        'Study secure network design, defensive monitoring and hardening, with practical labs and review questions.',
    ),
}
wiki_files = sorted(f for f in (ROOT/'wiki').rglob('*') if f.suffix in {'.md', '.sql'})
for f in wiki_files:
    if f.name.startswith('_'): continue
    relative = f.relative_to(ROOT/'wiki')
    if relative.parts[0] == 'securities-wiki' and (
        f.name in {'AGENTS.md', 'CONTRIBUTING.md', 'CHANGELOG.md'}
        or any(part in {'skills', 'templates'} for part in relative.parts[1:-1])
    ):
        continue
    text=f.read_text(encoding='utf-8')
    if relative.as_posix() == 'securities-wiki/README.md':
        text = re.sub(r'^## Source dự án\n.*?(?=^## Giới hạn và cập nhật)', '', text, flags=re.M|re.S)
    title_match=re.search(r'^#\s+(.+)$',text,re.M)
    title=title_match[1] if title_match else f.stem.replace('-',' ').title()
    text=re.sub(r'^#\s+.+\n?', '', text, count=1, flags=re.M)
    slug=f.relative_to(ROOT/'wiki').with_suffix('').as_posix()
    path='wiki/'+slug+'/'
    if f.suffix == '.sql':
        title = f.name
        rendered = '<pre><code class="language-sql">'+html.escape(f.read_text(encoding='utf-8'))+'</code></pre>'
    else:
        rendered=markdown.markdown(text, extensions=['tables','fenced_code','toc','sane_lists'])
    soup=BeautifulSoup(rendered,'html.parser')
    # Markdown links are resolved relative to the source .md file.
    for link in soup.select('a[href]'):
        href=link['href']; target, sep, anchor=href.partition('#')
        if relative.parts[0] == 'securities-wiki' and target == 'CHANGELOG.md':
            link.unwrap()
            continue
        if target.endswith(('.md', '.sql')) and '://' not in target:
            dest=(f.parent/target).resolve()
            try: rel=dest.relative_to(ROOT/'wiki').with_suffix('').as_posix()
            except ValueError: continue
            link['href']='__BASE__/wiki/'+quote(rel)+'/'+('#'+anchor if sep else '')
    for image in soup.select('img[src]'):
        url = urlsplit(image['src'])
        if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
            continue
        target = (f.parent / url.path).resolve()
        if not target.is_relative_to(ROOT / 'wiki') or not target.is_file():
            continue
        asset_path = Path('assets/wiki') / target.relative_to(ROOT / 'wiki')
        destination = out / asset_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(target, destination)
        image['src'] = urlunsplit(('', '', '__BASE__/' + quote(asset_path.as_posix()), url.query, url.fragment))
    body = '<div class="wiki-article-body">'+str(soup)+'</div>'
    section, _, article = slug.partition('/')
    if section in wiki_collections:
        collection_title, _ = wiki_collections[section]
        breadcrumb = '<a href="__BASE__/wiki/">Wiki</a>'
        if article != 'README':
            breadcrumb += f' / <a href="__BASE__/wiki/{section}/README/">{html.escape(collection_title)}</a>'
        shell(title, body, path, breadcrumb, content_lang='vi')
        if article == 'README':
            entries.append((collection_title, slug))
    else:
        shell(title, body, path)
        entries.append((title,slug))

wiki_cards = []
for title, slug in sorted(entries, key=lambda entry: entry[1] == 'bat-dau'):
    path = '__BASE__/wiki/' + quote(slug) + '/'
    collection = wiki_collections.get(slug.split('/', 1)[0])
    if collection:
        label, description, action = 'Learning path · Vietnamese', collection[1], 'Open learning path'
    elif slug == 'bat-dau':
        label = 'Contributor guide'
        description = 'Learn how to write, link and publish Wiki articles from Markdown files in this repository.'
        action = 'Read the guide'
    else:
        label, description, action = 'Wiki article', '', 'Read article'
    summary = f'<p class="wiki-card-summary">{html.escape(description)}</p>' if description else ''
    wiki_cards.append(
        '<li class="wiki-index-card">'
        f'<p class="wiki-card-label">{html.escape(label)}</p>'
        f'<h3><a href="{path}">{html.escape(title)}</a></h3>'
        f'{summary}<p class="wiki-card-action">{html.escape(action)}</p>'
        '</li>'
    )
wiki_index = (ROOT/'templates/wiki-index.html').read_text(encoding='utf-8')
shell('Wiki', wiki_index.replace('<!-- WIKI_CARDS -->', ''.join(wiki_cards)), 'wiki/', index_page=True)
shell('Page not found','<p>The page you are looking for could not be found. <a href="__BASE__/">Back to Home</a>.</p>','404/')
shutil.copyfile(out/'404/index.html',out/'404.html')
(out/'.nojekyll').touch()
print(f'Built 3 site pages, {len(posts)} blog posts and {len(entries)} entries on the Wiki index at {out}; base={base!r}')
