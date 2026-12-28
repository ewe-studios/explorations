"""Check contiguous code excerpts and reproduce the measured screen coordinates."""
from pathlib import Path
import collections,re,bisect,csv,os
root=Path(__file__).resolve().parents[1]
book=root/'src.Rive/bicycle-kicks-remake'
pages=sorted((book/'markdown').glob('*.md'))
host=root.parent/'rive-wasm'
runtime=root.parent/'rive-runtime'
registry=next((Path.home()/'.cargo/registry/src').glob('*/wgpu-30.0.2')).parent
trees=[runtime/'src',runtime/'include',runtime/'renderer',host/'js/src',host/'wasm/src',host/'wasm/js',root.parent/'wgpu/examples',root/'design/shader-check/src',root/'offline']
trees+=list(registry.glob('wgpu*-30.0.*/src'))
trees.extend([runtime/'tests/unit_tests',root/'native/src'])
files=set(root.glob('*.*')) | set((root/'design').glob('*.rs')) | {root/'design/native_lab.cpp',root/'design/native_import.cpp',root/'design/Capture.luau',root/'design/OnePass.luau'}
for tree in trees:
    files.update(tree.rglob('*'))
norm=lambda s:re.sub(r'\s+','',s)
sources=collections.defaultdict(list)
types={'cpp':'.h .hpp .cpp .mm .inl','wgsl':'.wgsl','glsl':'.glsl .frag .vert .glslh','ts':'.ts','js':'.js .mjs','rust':'.rs','luau':'.luau','as':'.as'}
for f in sorted(files):
    for lang,ext in types.items():
        if f.suffix in ext.split() and f.is_file():
            sources[lang].append(f)
sources['wgsl'].append(root/'build/names.txt')
sources['js'].append(host/'wasm/src/bindings_webgpu.cpp')
sources['typescript']=sources['as']+sources['ts']
indexes={}
for lang,paths in sources.items():
    data=[]
    boundaries=[]
    locs=[]
    size=0
    for path in paths:
        lines=path.read_text(errors='replace').splitlines()
        body=norm(''.join(lines))
        if not body:continue
        data.append(body)
        boundaries.append(size)
        locs.append(path)
        size+=len(body)+1
    indexes[lang]=('\0'.join(data),boundaries,locs)
def locate(lang,body):
    text,starts,paths=indexes[lang]
    needle=norm(body)
    pos=text.find(needle)
    if pos<0:return None
    i=bisect.bisect_right(starts,pos)-1
    path=paths[i]
    offset=pos-starts[i]
    lineends=[]
    cursor=0
    for line in path.read_text(errors='replace').splitlines():
        cursor+=len(norm(line))
        lineends.append(cursor)
        if cursor>=offset+len(needle):break
    source=os.path.relpath(path,root) if registry not in path.parents else 'cargo-registry/'+str(path.relative_to(registry))
    return source,bisect.bisect_right(lineends,offset)+1,len(lineends),text.find(needle,pos+1)>=0
checked={('04b-integration','js'):'Node module inspection',('20-port','wgsl'):'Naga presentation test'}
rows=[]
matches=collections.Counter()
for p in pages:
    s=p.read_text()
    blocks=re.findall(r'^`{3}(\w*)\n(.*?)^`{3}',s,re.S|re.M)
    assert sum(l=='mermaid' for l,b in blocks)>=2 and sum(l!='mermaid' for l,b in blocks)>=3
    assert len(set(re.findall(r'\]\(([^)]*\.md)\)',s)))>=2
    assert re.search('aha|key insight',s,re.I)
    for index,(lang,body) in enumerate(blocks,1):
        if lang not in indexes:continue
        hit=locate(lang,body)
        if hit:
            rows.append((p.stem,index,lang,*hit))
        else:
            assert (p.stem,lang) in checked,(p.stem,index,lang,body[:90])
            rows.append((p.stem,index,lang,checked[p.stem,lang],'','','exercise'))
        matches[bool(hit)]+=1
with (book/'media/excerpts.tsv').open('w') as out:
    writer=csv.writer(out,delimiter='\t')
    writer.writerow(('chapter','block','language','first matching source or exercise','start','end','more matches'))
    writer.writerows(rows)
print('Multiple source matches',sum(r[-1] is True for r in rows))
print('Contiguous, whitespace-normalized',matches)
import struct
chapter=(book/'markdown/19-effects.md').read_text()
for name in ('day','drive','cut','strike','net','celebrate'):
    cam,depth,zoom,_,x,h,z=struct.unpack_from('<7f',(root/'design/frames'/(name+'.bin')).read_bytes())
    scale=zoom/(1-(z-depth)/38)
    row=f'| {name} | {640+(x-cam)*60*scale:.2f} | {415+((z-depth)*19-h*60)*scale:.2f} |'
    assert row in chapter,row
print('All six projected ball centers match saved inputs.')
