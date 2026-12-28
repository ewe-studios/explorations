"""Build the offline reading edition using the shared documentation template."""
import re
from html import escape, unescape
import runpy
from pathlib import Path

root = Path(__file__).resolve().parent
# Extend this edition in memory. The shared builder on disk stays unchanged.
shared = runpy.run_path(str(Path.home()/'Dev/explorations/build.py'))
base = shared['Md2Html']

class Reader(base):
    def _inline(self, text):
        # Hide code while the shared formatter interprets emphasis and links.
        saved = []
        def keep(m):
            saved.append('<code>' + escape(m[1]) + '</code>')
            return f'@@literal{len(saved)-1}@@'
        protected = re.sub(r'`([^`]+)`', keep, text)
        html = super()._inline(escape(protected, quote=False))
        return re.sub(r'@@literal(\d+)@@', lambda m: saved[int(m[1])], html)

    def _convert_block(self, text):
        html = super()._convert_block(text)
        return re.sub(r'<(th|td)>(.*?)</\1>',
            lambda m: f'<{m[1]}>{self._inline(m[2])}</{m[1]}>', html)

build = shared['build']
build.__globals__['Md2Html'] = Reader
def reading_order(values, *args, **kwargs):
    items=sorted(values,*args,**kwargs)
    if items and isinstance(items[0],Path) and items[0].suffix=='.md':
        items.sort(key=lambda p:p.name!='README.md')
    return items
build.__globals__['sorted'] = reading_order
build(root)

for page in (root/'html').glob('*.html'):
    s=page.read_text()
    s=re.sub(r'<link [^>]*katex[^>]*>', '<script src="../vendor/mermaid.min.js"></script>', s)
    s=re.sub(r'var \{ default: m \} = await import\(.*?\);', 'var m = window.mermaid;',s)
    s=s.replace("b.innerHTML = b.getAttribute", "b.textContent = b.getAttribute")
    s=re.sub(r'<p>!<a href="(../media/[^"]+)">([^<]+)</a></p>',r'<figure><img src="\1" alt="\2" style="display:block;width:100%;height:auto;border-radius:12px"><figcaption>\2</figcaption></figure>',s)
    s=s.replace("Documentation for bicycle-kicks-remake.",'Follow a football game from the street to the pitch. <a href="README.html">Begin with the reading guide</a>.')
    s=s.replace('</head>', '<style>table{display:block;overflow-x:auto}td,th{min-width:7rem}td code{overflow-wrap:anywhere}.nav-actions{flex-wrap:wrap}figure{margin:1.5em 0}figcaption{font-size:.9em}p,li{overflow-wrap:anywhere}</style></head>')
    original=root/'markdown'/(page.stem+'.md')
    if original.exists():
        expected=re.findall(r'^`{3}\w*\n(.*?)^`{3}',original.read_text(),re.M|re.S)
        actual=[unescape(a or b) for a,b in re.findall(r'<pre><code[^>]*>(.*?)</code></pre>|<div class="mermaid">\n(.*?)\n</div>',s,re.S)]
        assert expected==actual, page.name
    page.write_text(s)
    for link in re.findall(r'(?:href|src)="([^"#]+)"',s):
        if '://' not in link and not (page.parent/link).exists():
            raise ValueError((page.name,link))
