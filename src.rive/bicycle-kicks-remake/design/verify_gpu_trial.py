"""Independently check the recorded inputs and stage-time ratios."""
import csv, hashlib, json, math, statistics, sys
from pathlib import Path

def summarize(runs):
    assert len(runs)==12
    ratios=[]
    for run in runs:
        row=run['rive']
        assert row['frames']==len(run['stamps'])==180 and row['p50']>=row['p10']>0
        assert '1280x720' in row['pass'] and '+depth' in row['pass']
        durations=[]
        for v0,v1,f0,f1 in run['stamps']:
            assert 0<v0<v1<2**64-1 and 0<f0<f1<2**64-1
            durations.append((v1-v0)+(f1-f0))
        assert len(set(map(tuple,run['stamps'])))==180
        durations.sort()
        ratios.append((durations[89]+durations[90])/(2e6*row['p50']))
    ordered=sorted(ratios)
    lo,hi=ordered[2],ordered[-3]
    outcome='within' if lo>=.9 and hi<=1.1 else 'faster' if hi<.9 else 'slower' if lo>1.1 else 'inconclusive'
    return ratios,lo,hi,outcome

if __name__=='__main__':
    data=json.loads(Path(sys.argv[1]).read_text())
    assert {s['name'] for s in data}=={p.stem for p in Path('design/frames').glob('*.bin')} and len(data)==9
    assert 1-2*sum(math.comb(12,i) for i in range(3))/4096 >.96
    with Path(sys.argv[2]).open('w') as out:
        writer=csv.writer(out)
        writer.writerow(['scene','pair','first','rive_gpu_ms','wgpu_vertex_median_ms','wgpu_fragment_median_ms','wgpu_gpu_ms','ratio'])
        for s in data:
            scene=s['name']
            assert s['sha']==hashlib.sha256((Path('design/frames')/(scene+'.bin')).read_bytes()).hexdigest()
            runs=s['trials']
            ratios,lo,hi,verdict=summarize(runs)
            assert all(a['first']!=b['first'] for a,b in zip(runs,runs[1:]))
            orders=[statistics.median(ratios[i::2]) for i in (0,1)]
            print(scene,verdict,'%.4f [%.4f,%.4f] order medians %.4f %.4f'%(statistics.median(ratios),lo,hi,*orders))
            for n,(run,ratio) in enumerate(zip(runs,ratios),1):
                r=run['rive']['p50']
                v,f=[statistics.median(t[i+1]-t[i] for t in run['stamps'])/1e6 for i in (0,2)]
                writer.writerow([scene,n,run['first'],r,v,f,r*ratio,ratio])
