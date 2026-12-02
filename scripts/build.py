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
# Brand marks from Simple Icons (CC0). Profile URLs are maintained in Let's Connect.
social_icons = {
    "LinkedIn": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
    "GitHub": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
    "Credly": "M23.8 13.154a.299.299 0 0 0-.101-.024.407.407 0 0 0-.202.048c-.06.028-.092.08-.127.136-.087.128-.15.268-.226.4-.107.187-.246.351-.38.515-.135.156-.286.291-.424.44-.028.027-.072.043-.107.027-.028-.016-.036-.056-.032-.088.04-.38.075-.763.123-1.138.02-.172.043-.336.063-.512.028-.247.056-.487.087-.735l.234-1.824c.02-.128.032-.372-.135-.52a.446.446 0 0 0-.233-.116.46.46 0 0 0-.254.06c-.226.16-.297.504-.365.76-.142.603-.178 1.241-.471 1.804a1.772 1.772 0 0 1-.202.316.668.668 0 0 1-.186.18.332.332 0 0 1-.246.051.365.365 0 0 1-.238-.207.871.87 0 0 1-.063-.324 4.499 4.499 0 0 1 .24-1.585c.045-.132.089-.252.104-.383.028-.156.028-.38-.114-.516-.131-.128-.337-.18-.504-.128-.194.056-.31.244-.372.392-.198.463-.25.95-.317 1.446-.044.327-.127.64-.293.926a2.717 2.717 0 0 1-.603.72c-.118.087-.222.123-.328.107a.376.376 0 0 1-.278-.208.875.875 0 0 1-.095-.315 3.361 3.36 0 0 1-.036-.616c.004-.223 0-.44.044-.658.075-.39.678-1.937.808-2.345.135-.407.262-.823.353-1.246.08-.38.123-.767.11-1.15-.007-.277-.07-.576-.288-.736a.611.61 0 0 0-.603-.048.968.968 0 0 0-.455.428 2.53 2.53 0 0 0-.226.59 12.01 12.01 0 0 0-.266 1.29c-.071.429-.138.848-.206 1.268-.06.355-.206 1.614-.261 1.88-.06.272-.175.54-.301.787-.131.268-.258.536-.408.791a.694.694 0 0 1-.175.224c-.08.06-.182.088-.27.048-.102-.048-.146-.176-.166-.292-.075-.435-.012-.875.072-1.302.083-.431.44-2.4.519-2.851.099-.532.24-1.05.285-1.59.028-.388.09-.88-.202-1.187-.115-.136-.31-.16-.44-.136-.174.036-.31.176-.388.296-.1.128-.186.28-.258.467-.115.284-.186.615-.261.91l-.032.129c-.083.383-.143.77-.186 1.162a16.95 16.948 0 0 0-.06.632c-.008.1-.016.203-.027.307 0 .08.007.168-.028.244a.304.304 0 0 1-.052.068c-.08.072-.202.06-.31.056-.557-.016-1.045.3-1.35.755-.18.252-.281.542-.39.834-.01.048-.034.1-.054.152-.051.143-.13.327-.222.511a3.037 3.037 0 0 1-.317.46 3.285 3.285 0 0 1-.384.41 1.123 1.123 0 0 1-.515.26c-.174.04-.384-.043-.543-.203a.916.916 0 0 1-.206-.54c-.004-.055-.004-.115.028-.163.05-.068.146-.072.23-.076a1.623 1.623 0 0 0 1.375-1.015c.138-.34.178-.698.122-1.046a1.193 1.193 0 0 0-.19-.48.9.9 0 0 0-.396-.323c-.293-.14-.658-.127-1.01.004-.575.232-.951.74-1.134 1.562l-.02.088c-.114.487-.23 1-.582 1.354-.127.12-.261.163-.368.143-.044-.004-.08-.04-.103-.075-.096-.16.003-.532.15-1a4.1 4.1 0 0 0 .1-.366.925.925 0 0 0-.108-.495.783.783 0 0 0-.372-.324c-.143-.064-.31-.06-.468-.06h-.047c-.044 0-.103 0-.151-.012a.215.215 0 0 1-.147-.127.485.485 0 0 1 .016-.232c.004-.02.012-.048.016-.072a.368.368 0 0 0-.162-.412.509.509 0 0 0-.468-.036.768.768 0 0 0-.364.348.769.769 0 0 0-.103.48c.04.13.07.32.043.475-.055.28-.222.51-.384.74-.04.05-.072.106-.107.16a4.96 4.96 0 0 1-.706.825c-.372.335-.804.575-1.232.67-.745.165-1.506-.06-1.91-.734-.222-.38-.32-.827-.348-1.266a5.425 5.425 0 0 1 .424-2.516c.328-.76.816-1.52 1.715-1.614.353-.04.753.083.912.4.115.23.075.506 0 .75-.072.244-.175.49-.18.75-.003.26.124.54.37.616.238.072.495-.08.634-.29.138-.21.186-.46.245-.704a6.282 6.281 0 0 1 .662-1.634c.139-.236.297-.488.254-.76a.543.543 0 0 0-.373-.415.543.543 0 0 0-.535.144c-.134.148-.206.371-.387.43-.17.06-.35-.055-.507-.134-.6-.32-1.336-.312-1.963-.048-.634.25-1.146.735-1.526 1.294C.462 8.53.098 9.508.022 10.48c-.027.34-.031.695 0 1.038.036.46.1.854.214 1.206.139.423.317.79.547 1.094.266.34.587.6.94.747.372.148.784.22 1.192.208a3.172 3.172 0 0 0 1.177-.283 4.29 4.29 0 0 0 1.026-.68c.309-.26.594-.559.84-.89.162-.224.309-.46.44-.708a4.83 4.83 0 0 0 .178-.383c.044-.104.087-.215.202-.26.056-.043.15-.02.202.013.064.04.115.075.135.135.048.116.02.232-.004.332v.012c-.028.1-.055.203-.091.303-.14.424-.238.811-.16 1.195.045.207.128.387.25.527a.84.84 0 0 0 .504.264c.246.04.51-.028.725-.132.143-.068.278-.156.397-.26.06-.06.122-.12.174-.184.044-.06.087-.147.178-.143a.15.15 0 0 1 .107.064c.028.031.04.071.06.115.23.52.776.84 1.335.84h.07c.27 0 .556-.093.79-.22.27-.14.48-.348.7-.552.02-.016.045-.04.073-.044.035-.008.07.012.099.044a.26.26 0 0 1 .047.1c.135.34.46.6.824.66a1.1 1.1 0 0 0 .99-.356c.056-.06.104-.128.167-.176.064-.044.15-.076.222-.044.107.04.135.164.182.268.107.235.357.371.615.375.289 0 .554-.148.764-.34.195-.183.353-.399.516-.61a.328.328 0 0 1 .106-.096c.04-.024.096-.028.13 0 .033.024.045.06.06.091.163.4.587.652 1.01.648.417-.004.809-.224 1.103-.516.095-.092.194-.2.32-.21.14-.017.207.114.254.22.072.142.115.238.25.338.158.116.36.152.547.1.17-.04.34-.156.47-.316.072-.088.112-.204.19-.284.092-.087.132.028.136.1.016.116.016.236.008.352-.016.236-.052.471-.08.703-.011.068-.02.136-.063.188-.06.068-.166.08-.253.064a2.898 2.898 0 0 0-.321-.028l-.14-.016c-.201-.012-.4-.036-.61-.044h-.185c-.404 0-.733.048-1.03.16-.48.187-.852.57-1.003 1.018a1.305 1.305 0 0 0-.052.64c.04.203.13.403.282.587.265.315.68.515 1.149.543.408.02.852-.064 1.292-.26.848-.367 1.482-1.094 1.696-1.95 0-.02.01-.039.023-.043.298-.104.57-.248.813-.428.245-.187.467-.399.65-.643.09-.12.174-.243.253-.37.07-.125.13-.257.202-.38a.906.906 0 0 0 .13-.316.411.411 0 0 0-.05-.328.257.257 0 0 0-.135-.124m-13.68-1.63c.017-.071.045-.14.06-.206a1.9 1.9 0 0 1 .262-.504c.04-.048.08-.1.135-.136a.246.246 0 0 1 .186-.048c.107.02.183.128.202.236.032.18-.04.396-.114.555a1.097 1.097 0 0 1-.31.415c-.06.044-.114.088-.178.116-.028.008-.063.028-.115.028h-.016c-.055 0-.114-.028-.126-.088a.827.827 0 0 1 .015-.367m4.308-.184c-.004.072-.024.148-.028.223a4.91 4.91 0 0 0 0 .779c.012.152.047.3-.016.444a1.069 1.069 0 0 1-.567.643.555.555 0 0 1-.245.056c-.02 0-.04-.004-.06-.004-.12 0-.214-.092-.265-.18a.871.87 0 0 1-.1-.272 2.129 2.129 0 0 1 .072-1.122c.08-.22.202-.435.38-.594a.874.874 0 0 1 .563-.24.31.31 0 0 1 .206.064c.04.044.06.104.056.164a.05.05 0 0 1 .004.04m6.43 4.653c-.015.044-.06.104-.08.14-.042.08-.102.163-.161.235a2.562 2.562 0 0 1-.317.304c-.238.18-.503.311-.777.387a2.025 2.025 0 0 1-.487.072h-.04a.795.795 0 0 1-.515-.18.433.433 0 0 1-.158-.25.537.537 0 0 1 .047-.305.776.776 0 0 1 .38-.383c.326-.16.682-.176 1.019-.16.139.004.265.012.4.02.107.004.218.012.325.024.056 0 .115.004.17.012.044.004.092-.004.135.008.06.004.068.036.06.076",
    "HackerRank": "M0 0v24h24V0zm9.95 8.002h1.805c.061 0 .111.05.111.111v7.767c0 .061-.05.111-.11.111H9.95c-.061 0-.111-.05-.111-.11v-2.87H7.894v2.87c0 .06-.05.11-.11.11H5.976a.11.11 0 01-.11-.11V8.112c0-.06.05-.11.11-.11h1.806c.061 0 .11.05.11.11v2.869H9.84v-2.87c0-.06.05-.11.11-.11zm2.999 0h5.778c.061 0 .111.05.111.11v7.767a.11.11 0 01-.11.112h-5.78a.11.11 0 01-.11-.11V8.111c0-.06.05-.11.11-.11z",
    "Twitter": "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z",
    "500px": "M7.451 8.9995A3.0005 3.0005 0 1 0 10.4514 12a3.0275 3.0275 0 0 0-3.0006-3.0005Zm0 5.371A2.3554 2.3554 0 1 1 9.7912 12a2.3704 2.3704 0 0 1-2.3404 2.3704Zm6.448-5.371A3.0005 3.0005 0 1 0 16.8997 12a3.0005 3.0005 0 0 0-3.0005-3.0005Zm0 5.371A2.3554 2.3554 0 1 1 16.2396 12a2.3314 2.3314 0 0 1-2.3404 2.3704zM2.29 10.7997a2.0224 2.0224 0 0 0-1.5903.42V9.6297h2.7005c.09 0 .15-.03.15-.3 0-.2701-.12-.2701-.18-.2701H.3997a.27.27 0 0 0-.27.27V11.97c0 .15.09.18.24.21a.228.228 0 0 0 .27-.06A1.7073 1.7073 0 0 1 2.14 11.4 1.5603 1.5603 0 0 1 3.4902 12.72 1.5183 1.5183 0 0 1 2.17 14.4004h-.18a1.5303 1.5303 0 0 1-1.4103-.9901c-.03-.09-.09-.15-.33-.06-.2401.09-.2701.15-.2401.24a2.1274 2.1274 0 0 0 2.7005 1.2602A2.1274 2.1274 0 0 0 3.9703 12.15 2.1004 2.1004 0 0 0 2.29 10.7998zm16.65-1.7703a1.6263 1.6263 0 0 0-1.4403 1.6203v2.6704c0 .15.12.18.3.18s.3001-.03.3001-.18v-2.6704a1.0082 1.0082 0 0 1 .8702-1.0202.9872.9872 0 0 1 .7501.24.9572.9572 0 0 1 .33.7202 1.2002 1.2002 0 0 1-.21.57A.9452.9452 0 0 1 19 11.55c-.12 0-.21 0-.24.27 0 .1801 0 .2701.15.3001a1.4763 1.4763 0 0 0 .8701-.18 1.6113 1.6113 0 0 0 .8702-1.2602 1.5543 1.5543 0 0 0-1.4463-1.6803.8311.8311 0 0 1-.264.03zm3.9307 1.5602 1.0802-1.0801c.03-.03.12-.12-.06-.3301a.3.3 0 0 0-.2101-.12.156.156 0 0 0-.12.06l-1.0802 1.0802-1.0802-1.1102c-.09-.09-.18-.06-.33.06-.15.12-.15.24-.06.33l1.0801 1.0802-1.0862 1.1102a.228.228 0 0 0-.06.12.252.252 0 0 0 .12.2101.483.483 0 0 0 .21.12.318.318 0 0 0 .1501-.06l1.0802-1.0802 1.0802 1.0802a.156.156 0 0 0 .12.06.3.3 0 0 0 .21-.12c.09-.12.12-.24.03-.3z",
}
about_template = BeautifulSoup((ROOT / 'templates/who-am-i.html').read_text(), 'html.parser')
social_items = []
for profile in about_template.select('.about-social-links a'):
    label = profile.get_text(strip=True)
    url = html.escape(profile['href'], quote=True)
    social_items.append(
        f'<li class="wp-social-link has-theme-3-color wp-block-social-link">'
        f'<a class="wp-block-social-link-anchor" href="{url}" aria-label="{label}" title="{label}">'
        f'<svg aria-hidden="true" viewBox="0 0 24 24" width="24" height="24" fill="currentColor">'
        f'<path d="{social_icons[label]}"></path></svg></a></li>'
    )

def site_template(name):
    soup = BeautifulSoup((ROOT / 'templates' / (name + '.html')).read_text(), 'html.parser')
    for listing in soup.select('header .wp-block-latest-posts__list'):
        listing.parent.decompose()
    social_list = soup.select_one("header .wp-block-social-links")
    if name == "home":
        social_list.decompose()
    else:
        social_list.clear()
        social_list.append(BeautifulSoup("".join(social_items), "html.parser"))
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
        label, description = 'Lộ trình học', collection[1]
    elif slug == 'istqb':
        label = 'Luyện thi'
        description = 'Học theo chương, ôn thuật ngữ với flashcards và làm đề thi thử có chấm điểm.'
    elif slug == 'bat-dau':
        title = 'Bắt đầu viết bài cho Wiki'
        label = 'Hướng dẫn đóng góp'
        description = 'Cách viết bài bằng Markdown, tạo liên kết giữa các trang và đăng bài lên Wiki.'
    else:
        label, description = 'Bài viết', ''
    summary = f'<p class="wiki-card-summary">{html.escape(description)}</p>' if description else ''
    wiki_cards.append(
        '<li class="wiki-index-card">'
        f'<p class="wiki-card-label">{html.escape(label)}</p>'
        f'<h3><a href="{path}">{html.escape(title)}</a></h3>'
        f'{summary}</li>'
    )
wiki_index = (ROOT/'templates/wiki-index.html').read_text(encoding='utf-8')
shell('Wiki', wiki_index.replace('<!-- WIKI_CARDS -->', ''.join(wiki_cards)), 'wiki/', index_page=True)
shell('Page not found','<p>The page you are looking for could not be found. <a href="__BASE__/">Back to Home</a>.</p>','404/')
shutil.copyfile(out/'404/index.html',out/'404.html')
(out/'.nojekyll').touch()
print(f'Built 3 site pages, {len(posts)} blog posts and {len(entries)} entries on the Wiki index at {out}; base={base!r}')
