"""Build Pi's single reading sequence with the repository's HTML template."""
from html import escape
import os
from pathlib import Path
import re
import runpy

root = Path(__file__).resolve().parent
shared = runpy.run_path(str(root.parent / "build.py"))
template = shared["HTML_TEMPLATE"].replace("b.innerHTML =", "b.textContent =")
template = template.replace('class="theme-toggle"', 'class="nav-btn theme-toggle"')
home = root / "README.md"
project = root / "pi"
guide = project / "exploration.md"
chapters = project / "markdown"
archive = chapters / "13-extensions-index.md"
out = root / "html"
out.mkdir(exist_ok=True)
(project / "html").mkdir(exist_ok=True)
(out / "styles.css").write_text((root.parent / "styles.css").read_text() + """
.prose {overflow-wrap:anywhere}
.prose table,.prose pre {display:block;max-width:100%;overflow:auto}
.prose td {min-width:10em}
.nav-actions {display:flex;align-items:center;gap:.5rem}
details {padding:.8rem;border:1px solid var(--line);border-radius:8px}
summary {cursor:pointer}
@media(max-width:600px){.nav-brand{display:none}.nav-btn{white-space:nowrap}}
""")


def linked(path, pattern):
    return [path.parent / name for name in re.findall(pattern, path.read_text())]


pages = [home, guide, *linked(guide, r"\]\((markdown/(?!13-extensions-index)\d\d-[^)]+\.md)\)"),
         project / "spec.md", archive, *linked(archive, r"\]\((13-ext-[^)]+\.md)\)")]
assert len(set(pages)) == len(pages)
assert set(pages) == set(root.rglob("*.md"))
dest = {p: project / "html" / (p.stem + ".html") for p in pages}
dest[home] = out / "index.html"
dest[guide] = project / "html/index.html"


class Converter(shared["Md2Html"]):
    def _inline(self, text):
        # Keep Markdown punctuation and angle brackets in code literal.
        tokens = []
        def code(m):
            tokens.append("<code>" + escape(m[1]) + "</code>")
            return f"@@CODE{len(tokens)-1}@@"
        value = super()._inline(escape(re.sub(r"`([^`]+)`", code, text), quote=False))
        return re.sub(r"@@CODE(\d+)@@", lambda m: tokens[int(m[1])], value)

    def _convert_block(self, text):
        # The shared parser leaves table cells as raw Markdown.
        text = re.sub(r"^\|.*\|$", lambda m: self._inline(m[0]), text, flags=re.M)
        return super()._convert_block(text)


def render(i, source):
    target = dest[source]
    def relative(path):
        return os.path.relpath(path, target.parent)

    def rewrite(match):
        url = match[1]
        if "://" in url or url.startswith("#"):
            return match[0]
        path = (source.parent / url).resolve()
        return "](" + relative(dest[path]) + ")"

    md = re.sub(r"\A---\n.*?\n---\n+", "", source.read_text(), flags=re.S)
    title = escape(md.splitlines()[0].removeprefix("# "))
    blocks = re.split(r"(^```\w*\n.*?^```$)", md, flags=re.M | re.S)
    md = "".join(part if n % 2 else re.sub(r"\]\(([^)\n]+)\)", rewrite, part)
                 for n, part in enumerate(blocks))
    content = Converter().convert(md)
    headings = re.findall("<h2>(.*?)</h2>", content)
    if len(headings) >= 4:
        ids = iter(range(len(headings)))
        content = re.sub("<h2>", lambda _: f'<h2 id="part-{next(ids)}">', content)
        links = "".join(f'<li><a href="#part-{j}">{h}</a></li>' for j, h in enumerate(headings))
        content = content.replace("</h1>", f"</h1><details><summary>On this page</summary><ul>{links}</ul></details>", 1)

    def button(index, label):
        if not 0 <= index < len(pages):
            return ""
        return f'<a class="nav-btn" href="{relative(dest[pages[index]])}">{label}</a>'

    html = template.format(title=title, project="pi", breadcrumbs="", content=content,
                           prev_btn=button(i-1, "← prev"), next_btn=button(i+1, "next →"))
    html = html.replace('href="styles.css"', f'href="{relative(out / "styles.css")}"')
    html = html.replace('href="index.html" class="nav-btn" title="Back to index"',
                        f'href="{relative(dest[guide])}" class="nav-btn" title="Pi guide"')
    target.write_text("\n".join(line.rstrip() for line in html.splitlines()) + "\n")


for index, page in enumerate(pages):
    render(index, page)
print(f"Built {len(pages)} pages")
