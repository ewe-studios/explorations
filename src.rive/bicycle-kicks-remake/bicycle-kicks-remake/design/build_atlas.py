"""Create a local, searchable source companion. No network or running game is needed."""
from pathlib import Path
import re, json, subprocess, sys, collections, os
root=Path(__file__).resolve().parents[1]
os.chdir(root)
sys.dont_write_bytecode=True
from check_bindings import entries,gen,runtime,wasm
out=root/'src.Rive/bicycle-kicks-remake/media/atlas'
out.mkdir(exist_ok=True)
registry=next((Path.home()/'.cargo/registry/src').glob('*/wgpu-30.0.2'))
trees={'runtime':runtime/'include/rive','core':runtime/'src','renderer':runtime/'renderer/include','drawing':runtime/'renderer/src',
       'browser':root.parent/'rive-wasm/js/src','wasm':root.parent/'rive-wasm/wasm/src','glue':root.parent/'rive-wasm/wasm/js',
       'wgpu':registry/'src','upstream':root.parent/'wgpu/wgpu/src/api','game':root}
suffixes={'.hpp','.h','.cpp','.inl','.cc','.mm','.c','.m','.js','.ts','.mjs','.rs','.glsl','.glslh','.frag','.vert','.metal','.wgsl','.as','.luau','.rml','.py'}
paths=[]
for area,folder in trees.items():
    if area=='game':
        members=[*root.glob('*.*'),*(root/'offline').glob('*.*'),*(root/'design').glob('*.luau'),root/'design/shader-check/src/main.rs',*(root/'native/src').glob('*'),root/'design/live_cost.rs',root/'design/live_cost.py',root/'design/gpu_trial.rs',root/'design/gpu_trial.py',root/'design/build_gpu_trial.py',root/'design/verify_gpu_trial.py']
    else:
        members=folder.rglob('*')
    paths.extend((area,p) for p in sorted(members) if p.is_file() and p.suffix in suffixes)
def public_path(p):
    return 'wgpu-30.0.2/'+str(p.relative_to(registry)) if registry in p.parents else os.path.relpath(p)
files=[(area,public_path(p)) for area,p in paths]
ids={str(p):i for i,(_,p) in enumerate(paths)}
ids_by_path={key:i for i,(_,key) in enumerate(files)}
rows=[]
codes=[]
for i,(_,path) in enumerate(paths):
    code=path.read_text(errors='replace')
    codes.append(code.splitlines())
    if path.suffix in ('.wgsl','.luau','.as','.glsl','.vert','.frag','.glslh','.metal'):
        for n,line in enumerate(codes[-1],1):
            match=re.search(r'\b(?:fn|function|void|float|float[234]|vec[234]|bool)\s+([\w.]+)\s*\(',line)
            if not match and path.suffix=='.as':
                match=re.match(r'    (?:override |async )?(\w+)\(',line)
            if match:rows.append([match[1],i,n,'function','',''])
    if i%50==49 or i==len(paths)-1:
        lo=i//50*50
        (out/f'part{lo//50}.js').write_text('storePart('+str(lo)+','+json.dumps(['\n'.join(c) for c in codes[lo:]],ensure_ascii=True)+');')
args=['ctags','--output-format=json','--sort=no','--fields=+aneKSt','--kinds-C++=+p','-f','-','-L','-']
tags=subprocess.run(args,input=''.join(str(p)+'\n' for _,p in paths if p.suffix not in ('.as','.luau','.wgsl','.glsl','.vert','.frag','.glslh','.metal','.rml')),text=True,stdout=subprocess.PIPE,check=True)
for line in tags.stdout.splitlines():
    tag=json.loads(line)
    if tag.get('_type')!='tag' or tag.get('kind') in ('parameter','local','label') or tag['name'].startswith('__anon'):continue
    i=ids[tag['path']]
    scope=tag.get('scope','')
    if scope.startswith('__anon'):scope=''
    rows.append([tag['name'],i,tag['line'],tag['kind'],scope,tag.get('access','')])
defs={r[0]:r[2] for r in rows if r[1]==ids[str(wasm/'wasm_scripting_vm.cpp')] and r[3]=='function'}
header=gen.emit_header().splitlines()
decl={(m[1],m[2]):(i+2,header[i+1]) for i,s in enumerate(header) if (m:=re.search('RIVE_BINDING_IMPORT\\("([^"]+)", "([^"]+)"',s))}
native=ids[str(wasm/'wasm_scripting_vm.cpp')]
web=ids[str(wasm/'web/rive_module_imports.mjs')]
tools=ids[str(wasm/'web/rive_module_tools_imports.mjs')]
webmap={}
module=None
for n,s in enumerate(codes[web],1):
    if m:=re.search(r"'(rive_\w+_v1)'\s*:",s):module=m[1]
    if module and (m:=re.match(r"            '(\w+)':",s)):webmap[module,m[1]]=n
for n,s in enumerate(codes[tools],1):
    if m:=re.search(r"'(rive_\w+_v1)'\s*:",s):module=m[1]
    if m:=re.match(r"                '(\w+)':",s):webmap[module,m[1]]=n
for e in entries:
    key=e['module'],e['name']
    e['line'],e['declaration']=decl[key]
    e['cpp']=defs.get(e['impl'])
    if not e['cpp']:
        e['cpp']=next(i for i,l in enumerate(codes[native],1) if re.match(r'^\w+ '+e['impl']+r'\(',l))
    e['js']=webmap.get(key)
    e['webFile']=tools if e['module'] in ('rive_core_v1','rive_editor_v1') else web
    assert e['js'] and "'"+e['name']+"':" in codes[e['webFile']][e['js']-1],key
    assert e['impl'] in codes[native][e['cpp']-1],e['impl']
sources={'cpp':native,'js':web,'header':ids[str(runtime/'include/rive/wasm/rive_bindings_v1.h')]}
(out/'data.js').write_text('const atlas='+json.dumps(dict(files=files,rows=rows,entries=entries,sources=sources,pods=gen.PODS),separators=(',',':'))+';')
for name,p in [('runtime',runtime/'LICENSE'),('browser',root.parent/'rive-wasm/LICENSE'),('wgpu',registry/'LICENSE.MIT'),('upstream',root.parent/'wgpu/LICENSE.MIT')]:
    if p.exists():(out/(name+'.txt')).write_bytes(p.read_bytes())
print('Files',collections.Counter(a for a,_ in paths),'symbols',len(rows),'native',len(entries),'web entries',len(webmap))
print('Missing browser',[(e['module'],e['name']) for e in entries if not e['js']][:8])
