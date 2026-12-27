"""Verify source excerpts against the pinned Git blobs and measure documentation coverage."""
from pathlib import Path
import argparse
import json
import collections
import re
import subprocess

ROOT = Path(__file__).resolve().parent
SOURCE = Path('/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin')
BLOCK = re.compile(r'^Source `([^\n`]+):(\d+)`\n\n```[\w-]+\n(.*?)\n```', re.M | re.S)
PROJECTS = {p.parent.name: p.parent for p in sorted(ROOT.glob('*/spec.md'))}
EXTENSIONS = set('ts mts cts tsx rs go py js jsx mjs cjs blood ultra vue svelte astro sql sh proto'.split())


def revision(project):
    return re.search(r'Revision `([a-f0-9]{40})`', (project / 'spec.md').read_text())[1]


def tracked(base, name):
    path = base / name
    def git(*args):
        return subprocess.check_output(['git','-C',path,*args], text=True)
    sha = revision(PROJECTS[name])
    if git('rev-parse','HEAD').strip() != sha or git('status','--porcelain','--untracked-files=no'):
        raise ValueError(f'{name} must be clean at {sha}')
    return git('ls-files','-z').split('\0')[:-1]


def minimum(files):
    for low, pages, words in [(1000,25,50000),(500,20,30000),(200,15,20000),(50,10,10000),(0,6,5000)]:
        if files >= low:
            return pages,words


def inventory(name, items, base):
    project = PROJECTS[name]
    raw = (project/'html/symbols.js').read_text()
    if not raw.startswith('const sourceFiles = {') or not raw.endswith(',\n}\n'):
        raise ValueError(f'{name} has an invalid source index')
    entries = json.loads(raw[len('const sourceFiles = '):-4]+'}')
    if set(entries) != set(items):
        raise ValueError(f'{name} file inventory mismatch')
    docs = project/'markdown'
    index = (docs/'README.md').read_text()
    architecture = (docs/'01-architecture.md').read_text()
    if f'counts {len(items)} paths' not in architecture:
        raise ValueError(f'{name} tracked count mismatch')
    declarations = set()
    manifests = set()
    for doc in docs.glob('[0-9]*.md'):
        if f'({doc.name})' not in index:
            raise ValueError(f'{doc} absent from repository index')
        body = doc.read_text()
        for row in re.findall(r'Selected declarations and module names in source order include (.*)',body):
            declarations.update(re.findall(r'`([^`]+)`',row))
        for path, prefix in re.findall(r'Source `[^`]+?/([^`]+):1`. This page covers `[^`]+` at `([^`]+)`',body):
            if path not in entries or not revision(project).startswith(prefix) or path in manifests:
                raise ValueError(f'{doc} manifest mismatch')
            manifests.add(path)
    missing = {p for p in items if Path(p).name in
               {'Cargo.toml','package.json','package.blood','go.mod','pyproject.toml'}} - manifests
    if missing:
        raise ValueError(f'{name} missing package pages {sorted(missing)}')
    # A spelling check can find a typo, but cannot prove ownership or reachability.
    outstanding = declarations.copy()
    for path, entry in entries.items():
        if not outstanding:
            break
        if not entry:
            continue
        content = (base/name/path).read_text(errors='replace')
        outstanding = {t for t in outstanding if t not in content and t != Path(path).stem}
    if outstanding:
        raise ValueError(f'{name} missing declaration names {outstanding}')
    return len(manifests),len(declarations)


def inspect(base):
    files = {name:tracked(base,name) for name in PROJECTS}
    package_counts = [inventory(n,paths,base) for n,paths in files.items()]
    print(f'{sum(x for x,y in package_counts)} package pages, '
          f'{sum(y for x,y in package_counts)} selected names by repository.')
    counts = collections.Counter()
    snippets = set()
    paths = set()
    problems = []
    for doc in sorted(ROOT.glob('**/markdown/[0-9]*.md')):
        if doc.parent.parent not in [ROOT,*PROJECTS.values()]:
            continue
        body = doc.read_text()
        excerpts = BLOCK.findall(body)
        if len(excerpts)<3 or body.count('```mermaid')<2:
            problems.append(f'{doc} needs more diagrams or excerpts')
        for path,line,code in excerpts:
            i = int(line)-1
            name,file = path.split('/',1)
            if file not in files[name] or (base/path).is_symlink():
                raise ValueError(f'{doc} references untracked file {path}')
            lines = (base/path).read_text().splitlines()
            actual = '\n'.join(l.rstrip() for l in lines[i:i+len(code.splitlines())])
            if actual!=code.rstrip():
                problems.append(f'{doc.name} {path}:{line} mismatch')
            snippets.add((path,line))
            paths.add(path)
            counts[name]+=1
    if problems:
        raise ValueError('\n'.join(problems))
    print(f'{len(files)} pinned checkouts, {sum(map(len,files.values()))} tracked files, '
          f'{sum(counts.values())} excerpts, {len(snippets)} distinct starts across {len(paths)} files.')
    return files,counts


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',nargs='?',type=Path,default=SOURCE)
    files,counts=inspect(parser.parse_args().base)
    for name,items in files.items():
        code=[p for p in items if Path(p).suffix[1:] in EXTENSIONS]
        chapters=list((PROJECTS[name]/'markdown').glob('[0-9]*.md'))
        words=sum(len(re.sub(r'```.*?```','',p.read_text(),flags=re.S).split()) for p in chapters)
        docs,goal=minimum(len(code))
        print(f'{name:27} {len(code):5} source paths   {len(chapters):3}/{docs} chapters  '
              f'{words:6}/{goal} words outside fences  {counts[name]} excerpts')
