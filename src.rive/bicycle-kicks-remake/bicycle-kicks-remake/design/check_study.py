"""Verify the file map, event flags, exercise results, and offline edition from the game root."""
import ast
from collections import Counter
import csv
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import struct
import subprocess
import sys

book = Path('src.Rive/bicycle-kicks-remake')
pages = book/'markdown'
game, = Path('.').glob('81d175dc*.riv')
raw = game.read_bytes()
assert len(raw) == 10031746 and sha256(raw).hexdigest() == game.stem
lines = subprocess.check_output([sys.executable, 'design/inventory.py', game],text=True).splitlines()
assert lines[0] == 'Version 7 6 file id 0' and len(lines) == 308
objects = []
counts, sizes = Counter(), Counter()
for line in lines[1:]:
    offset, kind, payload = line.split(' ', 2)
    obj = ast.literal_eval(payload)
    objects.append((int(offset),kind,obj))
    if kind.endswith('Asset'):
        asset = kind
        counts[asset] += 1
    elif kind == 'FileAssetContents':
        sizes[asset] += obj['bytes'][0]
assert sum(sizes.values()) == 10027679
architecture = (pages/'01-architecture.md').read_text()
for asset, size in sizes.items():
    assert f'| {asset} | {counts[asset]} | {size:,} |' in architecture,asset
assert [o['name'] for _,k,o in objects if k=='Artboard']==['Bicycle Kicks','Home modes','Impact poses','Pass pennant']
mask, = [o['serializedImplementedMethods'] for _,k,o in objects if k=='ScriptAsset']
bits = [i for i in range(24) if mask & (1 << i)]
assert bits == [0,3,4,5,6,8,9,12,16,18,19,20]
assert str(mask) in architecture
print('Export, payload totals, four scenes and method flags verified.')
for name in ('Ground','Kids','Street'):
    assert (Path('assets')/(name+'.bin')).stat().st_size % 48 == 0
for vertex, index in [('Ground','Objects'),('Kids','Faces'),('Kids','Walk'),('Street','Blocks')]:
    count = (Path('assets')/(vertex+'.bin')).stat().st_size//48
    data = (Path('assets')/(index+'.bin')).read_bytes()
    assert len(data)%6 == 0 and max(i for i, in struct.iter_unpack('<H',data)) < count
print('Four indexed mesh pairs verified.')
for page in pages.glob('*.md'):
    text = page.read_text()
    html = (book/'html'/(page.stem+'.html')).read_text()
    for match in re.findall(r'(?m)^(\d{6,8} \w+ \{.*\})$',text):
        assert match in lines,(page,match)
    for code in re.findall(r'^`{3}\w*\n(.*?)^`{3}',text,re.M|re.S):
        assert code in unescape(html),page
    for link in re.findall(r'(?:src|href)="([^"]+)"',html):
        assert '://' not in link and (book/'html'/link.split('#')[0]).exists(),(page,link)
    assert (page.stem+'.html') in (book/'html/index.html').read_text()
print('Printed inventory records, offline links and every fenced example checked.')
with (book/'media/excerpts.tsv').open() as source:
    rows=list(csv.reader(source,delimiter='\t'))[1:]
assert sum(row[-1]=='exercise' for row in rows)==2
print(len(rows),'indexed source blocks including two original exercises.')

# The native walkthrough labels each listing with its exact file and line range.
from textwrap import dedent
from statistics import median
count = 0
for page in sorted(pages.glob('4[1-6]-native-*.md')):
    listings = re.findall(r'^`([^`]+)` lines (\d+)–(\d+)\n\n```\w+\n(.*?)^```', page.read_text(), re.M|re.S)
    assert len(listings) >= 3, page
    for path, first, last, listing in listings:
        original = Path(path).read_text().splitlines()[int(first)-1:int(last)]
        assert dedent('\n'.join(original)).strip() == listing.strip(), (page, path, first)
        count += 1
assert count == 52, count
with (book/'media/live-cost.csv').open() as source:
    trace = list(csv.DictReader(source))
assert [int(r['frame']) for r in trace] == list(range(230))
assert all(int(r['upload_bytes']) == 304 + 20 * int(r['vertices']) for r in trace)
assert sum(int(r['upload_bytes']) for r in trace) == 5645960
assert max(int(r['vertices']) for r in trace) == 1488
assert next(i for i,r in enumerate(trace) if float(r['goal']) > 0) == 120
with (book/'media/gpu-pairs.csv').open() as source:
    pairs = list(csv.DictReader(source))
assert len(pairs) == 108
assert round(100*(median(float(r['ratio']) for r in pairs)-1),2) == 14.97
print(count, 'native listings, 230 redraws and 108 GPU pairs checked.')
