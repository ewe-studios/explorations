"""Check this export's WebAssembly function imports and publish the local host contract."""
import hashlib, json, sys, subprocess
from pathlib import Path
from collections import Counter
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
runtime=(root.parent/'rive-runtime').resolve()
wasm=runtime/'src/wasm'
sys.path.insert(0,str(wasm/'idl'))
import generate as gen
from bindings import NAMESPACES
for label,emit in [('WEB_TOOLS',gen.emit_web_tools_imports),('HEADER',gen.emit_header),('HOST',gen.emit_host),('WEB',gen.emit_web_imports),
                   ('WEB_HOST',gen.emit_web_host),('CONTRACT',gen.emit_contract)]:
    relative=getattr(gen,label+'_PATH').relative_to(gen.PACKAGES/'runtime')
    assert (runtime/relative).read_bytes()==emit().encode(),relative
print('Six generated artifacts agree with the operation table.')
game,=root.glob('81d175dc*.riv')
data=game.read_bytes()
assert hashlib.sha256(data).hexdigest()==game.stem
binary=data[9259422:9259422+769705]
assert binary[:8]==b'\0asm\1\0\0\0'
class Reader:
    def __init__(self,buf):
        self.buf=buf
        self.pos=0
    def take(self,n):
        start=self.pos
        self.pos+=n
        assert self.pos<=len(self.buf)
        return self.buf[start:self.pos]
    def byte(self):
        return self.take(1)[0]
    def uint(self):
        value=0
        for shift in range(0,35,7):
            b=self.byte()
            value|=(b&127)<<shift
            if b<128:
                assert value < 2**32
                return value
        raise ValueError('unterminated length')
    def text(self):
        return self.take(self.uint()).decode()
    def types(self):
        names={127:'i32',126:'i64',125:'f32',124:'f64',123:'v128',112:'funcref',111:'externref'}
        return [names[self.byte()] for _ in range(self.uint())]
module=Reader(binary[8:])
types=[]
imports={}
while module.pos<len(module.buf):
    section=module.byte()
    body=Reader(module.take(module.uint()))
    if section==1:
        for _ in range(body.uint()):
            assert body.byte()==96
            types.append([body.types(),body.types()])
    elif section==2:
        for _ in range(body.uint()):
            key=(body.text(),body.text())
            assert body.byte()==0 and key not in imports
            imports[key]=types[body.uint()]
    else:
        continue
    assert body.pos==len(body.buf)
node='const b=require("fs").readFileSync(0);console.log(JSON.stringify(WebAssembly.Module.imports(new WebAssembly.Module(b))))'
independent=json.loads(subprocess.check_output(['node','-e',node],input=binary))
assert list(imports)==[(o['module'],o['name']) for o in independent]
assert len(imports)==149
entries=[]
for ns in NAMESPACES:
    for op in ns['ops']:
        key=ns['module'],op['name']
        params=gen.c_params(op['params'])
        args=['f32' if p.startswith('float ') else 'f64' if p.startswith('double ') else 'i32' for p in params]
        results=[] if not op['ret'] else ['i32' if op['ret']=='u32' else op['ret']]
        if key in imports and imports[key]!=[args,results]:
            print('DIFFERENT',key,imports[key],[args,results])
        name=gen.impl_name(ns,op)+'Impl'
        entries.append(dict(module=key[0],name=key[1],impl=name,params=op['params'],returnType=op['ret'],
            guard=op['guard'],web=op['web_js'],lanes=ns['lanes'] if op['lanes'] is None else op['lanes'],
            signature=[args,results],game=imports.get(key)))
missing=imports.keys()-{(e['module'],e['name']) for e in entries}
print('Missing',missing,'different',sum(e['game']!=e['signature'] for e in entries if e['game']))
assert not missing
print(len(entries),'operations in',len(NAMESPACES),'groups.',len(imports),'game imports in',len(set(n for n,k in imports)),'groups.')
(root/'build').mkdir(exist_ok=True)
(root/'build/bindings.json').write_text(json.dumps(entries))
assert all(e['game']==e['signature'] for e in entries if e['game'])
