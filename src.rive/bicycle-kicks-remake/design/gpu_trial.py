"""Compare native Metal stage sums. Run build_gpu_trial.py first."""
import hashlib, json, os, re, shutil, subprocess, statistics, sys
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from PIL import Image

out=Path('build/gpu-trial').resolve()
scenes='cut street day street-night strike drive stroll net celebrate'.split()
median=statistics.median

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def instrument(folder,data,street):
    for p in [Path('scene.rml'),Path('rive.yaml'),*Path('.').glob('*.wgsl'),*Path('.').glob('*.luau')]:
        shutil.copy2(p,folder/p.name)
    shutil.copytree('assets',folder/'assets')
    p=folder/'Park.luau'
    s=p.read_text().replace('local view=', 'local _view=').replace('    view.draw(g,r)','    Field.draw(g,r)').replace('    M.advance(g,dt)','    -- frozen')
    p.write_text(s.replace('    M.menu(g)','    g.intro='+str(street).lower()))
    p=folder/'Field.luau'
    # Keep the original render pass, change only the source of its uniform.
    s=p.read_text().replace('    F.pack(g,f.data)',"""    if not g.benchLoaded then
        local hex='"""+data.hex()+"""'
        for j=0,303 do
            buffer.writeu8(f.data,j,assert(tonumber(string.sub(hex,j*2+1,j*2+2),16)))
        end
        local verify=''
        for j=0,303 do
            verify..=string.format('%02x',buffer.readu8(f.data,j))
        end
        print('BENCHBYTES '..verify)
        g.benchLoaded=true
    end""")
    p.write_text(s)
    for args in [[str(folder),'--verify'],['inspect',str(folder),'--summary']]:
        subprocess.run(['rive',*args],check=True,stdout=subprocess.DEVNULL)

def command(proc,cmd):
    print(cmd,file=proc.stdin,flush=True)
    line=proc.stdout.readline().strip()
    assert line.startswith('ok '), (cmd,line)
    return line

def measure_rive(proc):
    command(proc,'draw 60')
    stats=json.loads(command(proc,'measure paired 180').split(': ',1)[1])
    assert stats['release'] and len(stats['gpuMs'])==1
    row=stats['gpuMs'][0]
    assert row['frames']==180 and '1280x720' in row['pass'] and '+depth' in row['pass'] and row['p50']>0
    return row

def measure_rust(frame,street):
    env=dict(os.environ,MATCH_FRAME=str(frame))
    env.pop('STREET',None)
    if street: env['STREET']='1'
    result=subprocess.check_output([out/'target/release/shader-check'],env=env,text=True)
    assert 'Apple M5' in result and 'backend: Metal' in result
    stamps=[list(map(int,l.split()[1:])) for l in result.splitlines() if l.startswith('STAMP ')]
    assert len(stamps)==180
    return stamps

def run(name,idx):
    street=name in ('street','stroll','street-night')
    frame=Path('design/frames')/(name+'.bin')
    data=frame.read_bytes()
    assert len(data)==304
    trials=[]
    with TemporaryDirectory(dir=out) as folder, (out/(name+'.log')).open('w') as log:
        instrument(Path(folder),data,street)
        proc=subprocess.Popen(['rive',folder,'--release','--commands'],text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=log)
        try:
            command(proc,'wait-net')
            command(proc,'draw 3')
            command(proc,'screenshot '+str(out/(name+'-rive.png')))
            for j in range(12):
                first=(idx+j)%2==0
                if first: r=measure_rive(proc)
                stamps=measure_rust(frame,street)
                if not first: r=measure_rive(proc)
                trials.append(dict(first='rive' if first else 'wgpu',rive=r,stamps=stamps))
            command(proc,'quit')
        finally:
            proc.stdin.close()
            proc.wait(timeout=15)
    assert proc.returncode==0
    assert set(re.findall('BENCHBYTES ([a-f0-9]+)',(out/(name+'.log')).read_text()))=={data.hex()}
    shutil.copyfile(out/'frame.png',out/(name+'-wgpu.png'))
    a,b=[np.array(Image.open(out/(name+'-'+renderer+'.png')).convert('RGBA'),dtype=int) for renderer in ('rive','wgpu')]
    assert a.shape==b.shape==(720,1280,4)
    delta=abs(a-b)
    return dict(name=name,sha=digest(frame),mae=float(delta.mean()),over2=int((delta.max(2)>2).sum()),trials=trials)

def summary(scene):
    rs=[]; ws=[]; ratios=[]
    assert len(scene['trials'])==12
    for t in scene['trials']:
        assert len(t['stamps'])==t['rive']['frames']==180
        r=t['rive']['p50']
        w=median([(b-a+d-c)/1e6 for a,b,c,d in t['stamps']])
        rs.append(r); ws.append(w); ratios.append(w/r)
    low,high=sorted(ratios)[2],sorted(ratios)[9]
    verdict='within' if .9<=low<=high<=1.1 else ('faster' if high<.9 else ('slower' if low>1.1 else 'inconclusive'))
    print(f"| {scene['name']} | {median(rs):.4f} | {median(ws):.4f} | {median(ratios):.3f} | {low:.3f}–{high:.3f} | {verdict} | {100*scene['over2']/921600:.2f}% |",flush=True)

if __name__=='__main__':
    if '--read' in sys.argv:
        for scene in json.loads(Path(sys.argv[-1]).read_text()): summary(scene)
    else:
        records=[]
        for i,name in enumerate(scenes):
            scene=run(name,i)
            summary(scene)
            records.append(scene)
            (out/'trials.json').write_text(json.dumps(records,separators=(',',':')))
