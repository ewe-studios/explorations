"""Build the collection from this directory with python3 build.py."""
import os
import re
import runpy
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
shared = runpy.run_path(str(ROOT.parent / 'build.py'))
template = shared['HTML_TEMPLATE'].replace('class="theme-toggle"', 'class="nav-btn theme-toggle"')
template = template.replace("b.innerHTML = b.getAttribute('data-src')", "b.textContent = b.getAttribute('data-src')")
parser = shared['Md2Html']()
out = ROOT / 'html'
out.mkdir(exist_ok=True)
(out / 'styles.css').write_text((ROOT.parent / 'styles.css').read_text() + """
.prose pre {max-width:100%;overflow:auto}
.prose pre code.language-text {white-space:pre-wrap;overflow-wrap:anywhere}
.prose table {display:block;overflow:auto}
.prose {overflow-wrap:anywhere}
.nav-actions {display:flex;align-items:center;gap:.5rem}
.crumb {font-size:.75rem;opacity:.7;white-space:nowrap;max-width:11em;overflow:hidden;text-overflow:ellipsis}
details {padding:1rem;border:1px solid var(--line);border-radius:8px;margin:1rem 0}
summary {cursor:pointer;font-weight:600}
@media(max-width:1100px){.crumb{display:none}}
@media(max-width:600px){.nav-brand{display:none}.nav{padding:.5rem}.nav-btn{white-space:nowrap}}
""")

# Keep the same reading order in the site and the Markdown indexes.
home = ROOT / 'README.md'
pages = [home]
projects = re.findall(r'^- \[.+?\]\(([^/]+)/markdown/README.md\)', home.read_text(), re.M)
assert set(projects) == {p.parent.name for p in ROOT.glob('*/markdown')}
for project in projects:
    folder = ROOT / project / 'markdown'
    index = folder / 'README.md'
    chapters = [folder / name for name in re.findall(r'\]\((\d+[^)]+\.md)\)', index.read_text())]
    assert set(chapters) == set(folder.glob('[0-9]*.md')), project
    pages.extend([index, *chapters])
assert len(set(pages)) == len(pages)
files = {p: out / 'index.html' if p == home else p.parent.parent / 'html' /
         ('index.html' if p.name == 'README.md' else p.stem + '.html') for p in pages}


def render(i, p):
    dest = files[p]
    dest.parent.mkdir(exist_ok=True)

    def href(q):
        return os.path.relpath(files[q], dest.parent)

    def link(match):
        return '](' + href((p.parent / match[1]).resolve()) + ')'

    def button(q, label, extra=''):
        return f'<a class="nav-btn{extra}" href="{href(q)}">{label}</a>'

    parts = re.split(r'(^```\w*\n.*?^```$)', p.read_text(), flags=re.M | re.S)
    md = ''.join(part if j % 2 else re.sub(r'\]\(([^)\n]+\.md)\)', link, part)
                 for j, part in enumerate(parts))
    title = escape(md.splitlines()[0][2:])
    trail = ''.join(f'<a class="crumb" href="{href(q)}">{q.parent.parent.name if q.stem=="README" else q.stem}</a>'
                    for q in pages[max(1, i-3):i])
    prev = button(pages[i-1], '← prev') if i else ''
    nxt = button(pages[i+1], 'next →', ' nav-btn-next') if i+1 < len(pages) else ''
    content = parser.convert(md)
    # The shared converter leaves table cells as Markdown. Make course maps
    # and reference links inside cells usable in the standalone HTML too.
    content = re.sub(r'(<t[dh]>)([^<]+)(</t[dh]>)',
                     lambda m: m[1] + parser._inline(m[2]) + m[3], content)
    content = re.sub(r'<a href="(\.\./examples/[a-z]+\.json)">',
                     r'<a href="\1" download>', content)
    headings = re.findall(r'<h2>(.*?)</h2>', content)
    if len(headings) >= 5:
        ids = iter(range(len(headings)))
        content = re.sub('<h2>', lambda _: f'<h2 id="part-{next(ids)}">', content)
        links = ''.join(f'<li><a href="#part-{j}">{h}</a></li>' for j,h in enumerate(headings))
        content = content.replace('</h1>', f'</h1><details><summary>On this page</summary><ul>{links}</ul></details>', 1)
    if i and p.stem != 'README':
        content = button(p.parent/'README.md', p.parent.parent.name + ' guide') + content
    page = template.format(title=title, project='Zenflow', breadcrumbs=trail, prev_btn=prev,
                           next_btn=nxt, content=content)
    page = page.replace('href="index.html" class="nav-btn"', f'href="{href(home)}" class="nav-btn"')
    page = page.replace('href="styles.css"', f'href="{os.path.relpath(out / "styles.css", dest.parent)}"')
    dest.write_text('\n'.join(line.rstrip() for line in page.splitlines()) + '\n')


for i, p in enumerate(pages):
    render(i, p)
print(f'Built {len(files)} pages for {len(projects)} repositories')
