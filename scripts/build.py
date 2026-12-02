"""Build the WordPress snapshots and Markdown wiki as a static GitHub Pages site."""
from datetime import date
from hashlib import sha256
from pathlib import Path
import argparse, shutil, html, re
from urllib.parse import quote, urlsplit, urlunsplit
from zipfile import ZipFile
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
stylesheet_version = sha256((ROOT / 'assets/wiki.css').read_bytes()).hexdigest()[:12]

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
def write(path, text):
    target = out / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text.replace('__BASE__', base).replace('__SITE__', site), encoding='utf-8')
def site_template(name):
    soup = BeautifulSoup((ROOT / 'templates' / (name + '.html')).read_text(), 'html.parser')
    for listing in soup.select('header .wp-block-latest-posts__list'):
        listing.parent.decompose()
    social_list = soup.select_one("header .wp-block-social-links")
    if social_list:
        social_list.decompose()
    stylesheet = soup.select_one('link[href$="/assets/wiki.css"]')
    stylesheet['href'] += '?v=' + stylesheet_version

    sidebar = soup.select_one('.wp-site-blocks > .wp-block-group > .wp-block-columns > .wp-block-column')
    sidebar_content = sidebar.find('header')
    logo = sidebar_content.select_one('.wp-block-site-logo')
    title = sidebar_content.select_one('.wp-block-site-title')
    tagline = sidebar_content.select_one('.wp-block-site-tagline')
    identity = title.parent
    identity['class'] = ['sidebar-identity']
    identity.insert(0, logo.extract())
    spacer = identity.find_previous_sibling(class_='wp-block-spacer')
    if spacer:
        spacer.decompose()
    quote, attribution = tagline.get_text(strip=True).rsplit(' – ', 1)
    tagline.string = quote
    author = soup.new_tag('span', attrs={'class': 'sidebar-quote-author'})
    author.string = '– ' + attribution
    tagline.append(author)

    sidebar_content['id'] = 'site-sidebar-content'
    sidebar_content['class'].append('site-sidebar-content')
    sidebar['class'].append('site-sidebar')

    toggle = soup.new_tag('button', type='button', hidden=True)
    toggle.attrs.update({
        'class': 'site-sidebar-toggle',
        'aria-controls': 'site-sidebar-content',
        'aria-expanded': 'true',
        'aria-label': 'Collapse sidebar',
    })
    toggle.string = '‹'
    sidebar_content.insert_before(toggle)

    script = soup.new_tag('script')
    script.string = """
(() => {
    const toggle = document.querySelector('.site-sidebar-toggle');
    const content = document.getElementById('site-sidebar-content');
    toggle.addEventListener('click', () => {
        const collapsed = toggle.getAttribute('aria-expanded') === 'true';
        document.body.classList.toggle('site-sidebar-collapsed', collapsed);
        content.hidden = collapsed;
        toggle.setAttribute('aria-expanded', String(!collapsed));
        toggle.setAttribute('aria-label', collapsed ? 'Expand sidebar' : 'Collapse sidebar');
        toggle.textContent = collapsed ? '›' : '‹';
    });
    toggle.hidden = false;
})();
"""
    soup.body.append(script)
    return soup

def shell(title, body, path, breadcrumb='<a href="__BASE__/wiki/">Wiki</a>', content_lang=None, index_page=False):
    soup = site_template('cv')
    soup.title.string = title + ' – Tim Nguyen'
    main = soup.find('main')
    main.clear()
    if index_page:
        main['class'].append('wiki-index-main')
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
        'Tìm hiểu vai trò của Solutions Architect, các nguyên tắc thiết kế Solution Architecture và ứng dụng Generative AI, Agentic AI qua từng chương của sách.',
    ),
    'securities-wiki': (
        'Securities Wiki',
        'Tìm hiểu thị trường chứng khoán Việt Nam, quy trình giao dịch, nghiệp vụ môi giới và kiến trúc hệ thống qua các bài thực hành.',
    ),
    'database-wiki': (
        'Database Engineering Wiki',
        'Tìm hiểu Data Modeling, Transaction, tối ưu SQL, bảo mật và vận hành Database qua ví dụ tài chính và các bài lab SQL Server.',
    ),
    'network-fundamentals-wiki': (
        'Network Fundamentals Wiki',
        'Học từ IP Addressing, Routing đến cấu hình mạng trên Windows Server, kèm các bài lab và câu hỏi ôn tập.',
    ),
    'network-security-wiki': (
        'Network Security Wiki',
        'Tìm hiểu thiết kế mạng an toàn, Network Monitoring và System Hardening qua các bài lab và câu hỏi ôn tập.',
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

# Publish each standalone exam at a stable wiki URL.
with ZipFile(ROOT / 'wiki/aws-saa/exams.zip') as exams:
    for number, filename in enumerate(sorted(exams.namelist()), start=1):
        exam = exams.read(filename).decode('utf-8')
        css_start = exam.index('<style>') + len('<style>')
        css_end = exam.index('</style>', css_start)
        light_palette = {
            '#1c1d1f': '#ffffff', '#2d2f31': '#ffffff', '#3e4143': '#d6d6d6',
            '#1a2332': '#f7f7f7', '#1a1a2e': '#f4f4f4',
            '#e0e0e0': '#242424', '#d1d5db': '#242424', '#cbd5e1': '#242424',
            '#a0a0a0': '#575757', '#60a5fa': '#24568a', '#e2b714': '#563b14',
            'rgba(45,47,49,.6)': '#f7f7f7',
        }
        css = re.sub(
            '|'.join(re.escape(color) for color in light_palette),
            lambda match: light_palette[match[0]],
            exam[css_start:css_end],
        )
        exam = exam[:css_start] + css + """
body, .header h1, .start-screen h2 { color: #242424; }
.question-text, .answer-text, .explanation-body {
    font-family: Arial, "Segoe UI", "Helvetica Neue", Roboto, sans-serif;
    font-size: 18px;
}
""" + exam[css_end:]
        navigation = (
            '<nav aria-label="Primary" style="padding:8px 24px">'
            '<a style="color:#242424" href="__BASE__/">Trang chủ</a> · '
            '<a style="color:#242424" href="__BASE__/wiki/">Wiki</a> · '
            '<a style="color:#242424" href="__BASE__/wiki/aws-saa/">Danh sách đề</a></nav>'
        )
        write(f'wiki/aws-saa/de-{number}/index.html', exam.replace('<body>', '<body>' + navigation, 1))

# Publish the interactive ISTQB course alongside the Markdown collections.
istqb = ROOT / 'wiki/istqb'
for asset in ('data.js', 'app.js', 'style.css'):
    destination = out / 'wiki/istqb' / asset
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(istqb / asset, destination)
write('wiki/istqb/index.html', (istqb / 'index.html').read_text(encoding='utf-8'))
entries.append(('ISTQB Foundation Level (CTFL) – Học và luyện thi', 'istqb'))

wiki_cards = []
for title, slug in sorted(entries, key=lambda entry: entry[1] == 'bat-dau'):
    path = '__BASE__/wiki/' + quote(slug) + '/'
    collection = wiki_collections.get(slug.split('/', 1)[0])
    if collection:
        description = collection[1]
    elif slug == 'istqb':
        description = 'Học theo chương, ôn thuật ngữ với flashcards và làm đề thi thử có chấm điểm.'
    elif slug == 'aws-saa':
        title = 'AWS Certified Solutions Architect – Associate'
        description = 'Luyện đề thi trực tuyến bằng tiếng Việt, kèm đáp án và giải thích.'
    elif slug == 'bat-dau':
        title = 'Bắt đầu viết bài cho Wiki'
        description = 'Cách viết bài bằng Markdown, tạo liên kết giữa các trang và đăng bài lên Wiki.'
    else:
        description = ''
    summary = f'<p>{html.escape(description)}</p>' if description else ''
    wiki_cards.append(
        '<li class="wiki-index-item">'
        f'<a class="wiki-index-link" href="{path}">'
        f'<h2>{html.escape(title)}</h2>{summary}</a></li>'
    )
wiki_index = (ROOT/'templates/wiki-index.html').read_text(encoding='utf-8')
shell('Wiki', wiki_index.replace('<!-- WIKI_CARDS -->', ''.join(wiki_cards)), 'wiki/', index_page=True)
shell('Page not found','<p>The page you are looking for could not be found. <a href="__BASE__/">Back to Home</a>.</p>','404/')
shutil.copyfile(out/'404/index.html',out/'404.html')
(out/'.nojekyll').touch()
print(f'Built 3 site pages, {len(posts)} blog posts and {len(entries)} entries on the Wiki index at {out}; base={base!r}')
