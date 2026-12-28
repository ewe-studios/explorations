#!/bin/bash
set -eu
mkdir -p build
tmp=$(mktemp -d "$PWD/build/paired.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp -R assets scene.rml rive.yaml *.wgsl Match.luau Field.luau View.luau Park.luau "$tmp/"
python3 - "$tmp" <<'PY'
from pathlib import Path
import sys
d=Path(sys.argv[1])
p=d/'Park.luau'
s=p.read_text().replace('    view.draw(g,r)','    Field.draw(g,r)').replace('    M.menu(g)','''    M.key(g,262,true)
    M.advance(g,.62)
    M.key(g,264,true)
    M.key(g,32,true)
    M.advance(g,.37)''').replace('    M.advance(g,dt)','    -- hold the pose')
p.write_text(s)
p=d/'Field.luau'
s=p.read_text().replace('    f.params:write(f.data)', '''    if not g.dumped then
        for row=0,3 do
            local hex=''
            for i=row*76,row*76+75 do
                hex..=string.format('%02x',buffer.readu8(f.data,i))
            end
            print('PAIR '..row..' '..hex)
        end
        g.dumped=true
    end
    f.params:write(f.data)''')
p.write_text(s)
PY
rive "$tmp" --verify
rive inspect "$tmp" --summary
printf 'wait-net\ndraw 3\nscreenshot %s/build/rive-cut.png\nmeasure paired 120\nquit\n' "$PWD" | rive "$tmp" --commands >build/paired.log 2>&1
cat build/paired.log
MATCH_FRAME=design/frames/cut.bin FRAME_COUNT=120 design/shader-check/target/debug/shader-check > build/hardware.log
cat build/hardware.log
cp build/diagnostic.png build/metal-cut.png
python3 - <<'PY'
import numpy as np, re
from PIL import Image
from pathlib import Path
text=Path('build/paired.log').read_text()
rows=re.findall(r'PAIR (\d) ([a-f0-9]{152})',text)
assert len(set(rows))==4 and bytes.fromhex(''.join(h for _,h in sorted(set(rows))))==Path('design/frames/cut.bin').read_bytes(),rows
print('All 304 bytes identical.')
a,b=[np.array(Image.open('build/'+p+'-cut.png').convert('RGBA'),dtype=int) for p in ('rive','metal')]
assert a.shape==b.shape==(720,1280,4)
delta=np.abs(a-b)
print('Pixels with any difference above two levels', np.count_nonzero(delta.max(2)>2))
print('Mean absolute error per channel',delta.mean((0,1)),'maximum',delta.max(),'pixels differing',np.count_nonzero(delta.max(2)))
PY
