"""Recover art and sound inputs from the local, user-supplied runtime export."""
import ast
import sys
from hashlib import sha256
from pathlib import Path
from subprocess import check_output

root = Path(__file__).resolve().parents[1]
game = root / '81d175dcbcba3b321f014efdd2a4a13ff7d2ed97c809503e5df8c8fecddccd63.riv'
data = game.read_bytes()
if sha256(data).hexdigest() != game.stem:
    raise ValueError('The source export has changed')
(root/'build').mkdir(exist_ok=True)
entries = check_output([sys.executable, root/'design/inventory.py', game], text=True)
paths = {'Park':'assets/Park.jpg', 'Floodlit':'assets/Floodlit.jpg',
         'Town':'build/Town.bin','TownFaces':'build/TownFaces.bin','TownNear':'build/TownNear.bin',
         'Forward':'build/Forward.bin', 'Triangles':'build/Triangles.bin',
         'Barlow':'assets/Barlow.ttf', 'Bangers':'assets/Bangers.ttf'}
for name in 'street street2 street3 grass grass2 grass3 parkAir trap kick perfect steal save goal dash bounce net'.split():
    paths[name] = 'assets/'+name+'.flac'
paths['select']='assets/select.wav'
pending = None
for line in entries.splitlines()[1:]:
    offset, kind, fields = line.split(' ', 2)
    if kind in ('ImageAsset','BlobAsset','FontAsset','AudioAsset'):
        pending = paths.get(ast.literal_eval(fields)['name'])
    elif kind == 'FileAssetContents' and pending:
        length, prefix = ast.literal_eval(fields)['bytes']
        start = data.index(bytes.fromhex(prefix), int(offset), int(offset)+24)
        (root/pending).write_bytes(data[start:start+length])
        pending = None
