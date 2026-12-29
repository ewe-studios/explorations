"""Publish the guide and all repository indexes using the shared renderer."""
import html
from urllib.parse import quote
import os
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parent
SHARED = runpy.run_path(str(ROOT.parent / 'build.py'))
CSS = (ROOT.parent / 'styles.css').read_text() + """
.prose, .nav { overflow-wrap: anywhere; }
.nav-actions { flex-wrap: wrap; }
.nav-breadcrumb { max-width: 14rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.nav-brand { color: var(--fg); }
#lookup { box-sizing: border-box; width: 100%; padding: .75rem; border-radius: .45rem;
  font: inherit; color: var(--fg); background: var(--bg); border: 1px solid var(--line-strong); }
#matches { max-height: 24rem; overflow: auto; }
#matches small { display: block; color: var(--fg-soft); }
#files summary { cursor: pointer; padding: .7rem 0; font-weight: 600; }
#files small { display: block; font-weight: 400; color: var(--fg-soft); }
#files details { border-bottom: 1px solid var(--line); padding-bottom: .5rem; }
#files details div { display: grid; grid-template-columns: 4rem 1fr; margin-block: .65rem; }
#files details div small { grid-column: 2; }
#files code { white-space: pre-wrap; }
#search input, #search select, #search button, #more { font: inherit; padding: .35rem; max-width: 100%; }
.prose pre { overflow-x: auto; }
.prose table { display: block; overflow-x: auto; }
"""
LINK = re.compile(r'href="([^"]+)"')


def output(source):
    if source == ROOT / 'README.md':
        return ROOT / 'html/index.html'
    if source.name in ('spec.md', 'exploration.md', 'rust-revision.md'):
        return source.parent / 'html' / source.with_suffix('.html').name
    return source.parent.parent / 'html' / source.with_suffix('.html').name


def convert(source, text):
    def rewrite(match):
        url = match[1]
        if '://' in url:
            return match[0]
        target = (source.parent / url).resolve()
        if target.suffix == '.html' and not url.endswith('html/index.html'):
            original = target.with_suffix('.md')
            if not original.is_file():
                raise ValueError(f'{source}: missing {original}')
            target = output(original) if ROOT in original.parents else original
        return f'href="{os.path.relpath(target, output(source).parent)}"'

    text = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.S)
    body = SHARED['Md2Html']().convert(text)
    body = re.sub(r'<(td|th)>(.*?)</\1>', lambda m:
                  f'<{m[1]}>{SHARED["Md2Html"]()._inline(m[2])}</{m[1]}>', body)
    return LINK.sub(rewrite, body)


def search_box():
    rows = []
    for path in sorted(ROOT.glob('*/markdown/[0-9]*.md')):
        text = path.read_text()
        name = path.parents[1].name
        heading = html.escape(text.splitlines()[0][2:])
        summary = html.escape(text.splitlines()[2])
        url = os.path.relpath(output(path), ROOT / 'html')
        rows.append(f'<li hidden><a href="{url}">{name} / {heading}</a><small>{summary}</small></li>')
    return r"""<label for="lookup">Find a repository or package</label>
<input id="lookup" type="search" placeholder="Try Iceberg, FreeAgent or event-ingest">
<div role="status" id="count"></div><ul id="matches">""" + ''.join(rows) + r"""</ul>
<script>
const field = document.getElementById('lookup');
const entries = document.querySelectorAll('#matches li');
function filterPages() {
  const terms = field.value.trim().toLowerCase().split(/\s+/);
  let count = 0;
  for (const entry of entries) {
    entry.hidden = !terms[0] || !terms.every(term => entry.textContent.toLowerCase().includes(term));
    if (!entry.hidden) count++;
  }
  document.getElementById('count').textContent = terms[0] ? count + ' matches' : '';
}
field.addEventListener('input', filterPages);
filterPages();
</script>"""


def reference(project, folder):
    spec = (project / 'spec.md').read_text()
    remote = re.search(r'Remote `git@github.com:([^`]+)`', spec)[1].removesuffix('.git')
    rev = re.search(r'Revision `([a-f0-9]{40})`', spec)[1]
    body = f"""
<h1>{project.name} source index</h1>
<p>Search paths, declarations and fields at revision <code>{rev[:12]}</code>.
Select a file to expand it. Line numbers open the pinned source on GitHub.</p>
<form id="search">
<input type="search" id="filter" aria-label="Path or symbol" placeholder="File, field or function">
<select id="mode" aria-label="Extraction method">
<option>all</option><option>syntax</option><option>partial parse</option>
<option>patterns</option><option>path only</option></select>
<button>Search</button></form>
<p id="result" role="status"></p>
<div id="files" data-repo="https://github.com/{remote}/blob/{rev}/"></div>
<button id="more" hidden>Show 50 more</button>
<h2>How to read these results</h2>
<p>Syntax entries come from named declarations. A partial parse contains a syntax error or an unsupported construct.
Patterns identify possible declarations in other languages. Path only includes assets, specifications and unparsed formats.</p>
<p>Signatures omit bodies and may abbreviate long types. Notes are short excerpts from nearby source comments.
Route, flag and environment matches can include examples or tests. Check the enclosing function before treating one as a runtime setting.</p>
<script src="symbols.js"></script><script src="../../reference.js"></script>"""
    page = SHARED['HTML_TEMPLATE'].format(
        project=project.name, title=f'{project.name} source index', content=body,
        breadcrumbs='<a class="nav-btn" href="../../html/index.html">All repositories</a>',
        prev_btn='<a class="nav-btn" href="spec.html">← prev</a>', next_btn='')
    (folder/'source.html').write_text(re.sub(r'[ \t]+$', '', page, flags=re.M))


def publish(project):
    folder = project / 'html'
    folder.mkdir(exist_ok=True)
    (folder / 'styles.css').write_text(CSS)
    home = ROOT / 'html/index.html'
    library = os.path.relpath(home, folder)
    pages = sorted((project / 'markdown').glob('[0-9]*.md'),
                   key=lambda p: int(p.name.split('-')[0]))
    if project == ROOT:
        # Follow the course index, including the retail introduction, before the reference.
        links = re.findall(r'^- .*?\]\(([0-9]+-[^)]+\.md)\)', (ROOT / 'markdown/README.md').read_text(), re.M)
        ordered = [ROOT / 'markdown' / name for name in links]
        if set(ordered) != set(pages) or len(ordered) != len(pages):
            raise ValueError('List each guide chapter once in markdown/README.md')
        pages = ordered
        pages.insert(pages.index(ROOT / 'markdown/23-rust-model.md'), ROOT / 'rust-revision.md')
    pages.insert(0, project / 'markdown/README.md')
    pages.extend([project / 'exploration.md', project / 'spec.md'])
    if project == ROOT:
        pages.insert(0, ROOT / 'README.md')
    titles = [html.escape(re.search(r'^# (.+)$', p.read_text(), re.M)[1]) for p in pages]
    if project != ROOT:
        reference(project, folder)
    for i, source in enumerate(pages):
        def anchor(j, label, css='nav-btn'):
            return f'<a class="{css}" href="{output(pages[j]).name}">{label}</a>'
        body = convert(source, source.read_text())
        if source == ROOT / 'markdown/14-start.md':
            body = body.replace('<h2>Meet the rows</h2>', (ROOT/'classroom.html').read_text() + '<h2>Meet the rows</h2>')
            if 'id="bookingLab"' not in body:
                raise ValueError('Missing booking exercise')
        if project != ROOT:
            manifest = re.search(r'This page covers `([^`]+)`',source.read_text())
            query = '?q=' + quote(manifest[1]+'/') if manifest and manifest[1]!='.' else ''
            body = f'<a class="nav-btn" href="source.html{query}">Search source and fields</a>' + body
        if source.name == 'README.md':
            body += '<hr>' + anchor(-2, 'Exploration') + ' ' + anchor(-1, 'Review record')
        if source == ROOT / 'README.md':
            body = body.replace('href="index.html">HTML library', 'href="00-overview.html">engineering reference')
            guide = '\n'.join(re.findall(r'^- .*$', pages[1].read_text().split('## Choose a route')[0], re.M))
            body = body.replace('<h2>', search_box() + '<h2>Product guide</h2>' +
                                convert(pages[1], guide) + '<h2>', 1)
        page = SHARED['HTML_TEMPLATE'].format(
            project=project.name, title=f'{titles[i]} · {project.name}', content=body,
            breadcrumbs=''.join(anchor(k, titles[k], 'nav-breadcrumb') for k in range(max(0, i-3), i)),
            prev_btn=anchor(i-1, '← prev') if i else '',
            next_btn=anchor(i+1, 'next →', 'nav-btn nav-btn-next') if i+1 < len(pages) else
                     ('<a class="nav-btn nav-btn-next" href="source.html">next →</a>' if project != ROOT else ''))
        page = page.replace('<div class="nav-actions">', f'<div class="nav-actions"><a class="nav-btn" href="{library}">All repositories</a>')
        page = re.sub(r'[ \t]+$', '', page, flags=re.M)
        output(source).write_text(page)
        if project != ROOT and i == 0:
            (folder / 'index.html').write_text(page)


if __name__ == '__main__':
    projects = sorted(path.parent for path in ROOT.glob('*/markdown') if path.is_dir())
    for project in [ROOT, *projects]:
        publish(project)
    outputs = list(ROOT.rglob('html/*.html'))
    for page in outputs:
        for url in re.findall(r'(?:href|src)="([^"]+)"',page.read_text()):
            url = url.split('?')[0]
            if '://' not in url and not (page.parent / url).is_file():
                raise ValueError(f'Broken link from {page} to {url}')
    print(f'Checked {len(outputs)} pages across the guide and {len(projects)} repositories.')
