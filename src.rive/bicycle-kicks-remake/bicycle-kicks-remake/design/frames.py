"""Save the exact uniform blocks returned by Rive's match tests."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
log = subprocess.check_output(['rive','.','--test'],cwd=root,stderr=subprocess.STDOUT,text=True)
out = root / 'design' / 'frames'
out.mkdir(exist_ok=True)
for label in ['day','drive','cut','strike','net','celebrate','street','stroll','street-night']:
    parts = re.findall(r'MATCH_FRAME '+label+r' (\d) ([0-9a-f]{152})',log)
    assert [int(i) for i,_ in parts] == list(range(4)), log
    (out/(label+'.bin')).write_bytes(bytes.fromhex(''.join(h for _,h in parts)))
print('Saved nine 304-byte frames to',out)
