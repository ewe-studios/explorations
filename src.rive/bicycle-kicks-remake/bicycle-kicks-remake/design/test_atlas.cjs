// Run the local search, links and data loader without a browser layout engine.
const vm=require('node:vm'), assert=require('node:assert/strict'), fs=require('node:fs');
const dir='src.Rive/bicycle-kicks-remake/media/atlas/';
class Element {
  constructor(){this.children=[];this.value='';this.textContent=''}
  append(child){this.children.push(child)}
  replaceChildren(){this.children=[];this.textContent=''}
  remove(){}
  querySelector(){return this.children.find(c=>c.selected)}
  setAttribute(){this.selected=true}
  removeAttribute(){this.selected=false}
  click(){this.onclick()}
}
const fields={};const run=name=>vm.runInContext(fs.readFileSync(dir+name,'utf8'),sandbox,{filename:name});
const sandbox=vm.createContext({document:{
 getElementById:id=>fields[id]??=new Element(),createElement:()=>new Element(),
 head:{append:s=>{run(s.src);s.onload()}}
}});
run('data.js');run('objects.js');fields.mode=new Element();fields.mode.value='game';run('reader.js');
(async()=>{
 const settle=()=>new Promise(r=>setImmediate(r));
 await settle();
 assert.equal(fields.title.textContent,'node_bounds');
 assert(fields.code.children.some(l=>l.textContent.includes('artboardNodeBoundsImpl')));
 const atlas=vm.runInContext('atlas',sandbox);
 assert.equal(atlas.entries.filter(e=>e.game).length,149);
 for(const f of fs.readdirSync(dir).filter(n=>/^part\d+\.js$/.test(n)))run(f);
 const parts=vm.runInContext('parts',sandbox);
 assert.equal(parts.size,atlas.files.length);
 const lines=Array.from(atlas.files,(_,i)=>parts.get(i).split('\n'));
 for(const e of atlas.entries){
   assert(lines[atlas.sources.cpp][e.cpp-1].includes(e.impl));
   assert(lines[e.webFile][e.js-1].includes("'"+e.name+"':"));
   assert.equal(lines[atlas.sources.header][e.line-1],e.declaration);
   for(const param of e.params)assert(vm.runInContext('describe',sandbox)(param))
 }
 const obj=vm.runInContext('riv',sandbox);
 assert.equal(obj.records.length,307);
 assert.equal(Object.keys(obj.notes).length,76);
 assert.equal(obj.records.flatMap(record=>record[4]).length,633);
 assert.equal(Object.values(obj.schema).filter(t=>t[3]!=null).length,368);
 assert.equal(Object.values(obj.schema).flatMap(v=>v[2]).length,700);
 for(const [file,base,keys] of Object.values(obj.schema)){
   const i=atlas.files.findIndex(r=>r[1]==='../'+file);assert(i>=0);
   for(const [key,name,n,t,init] of keys){
    assert(lines[i][n-1].includes(name+'PropertyKey'));
    assert(init || obj.notes[key]);
   }
 }
 for(const mode of ['record','schema','file','symbol','all']){
  fields.mode.value=mode;fields.query.value='';fields.mode.onchange();await settle();
  assert(fields.list.children.length>0);
  fields.list.children.at(-1).click();assert(fields.list.children.length>=160);
  if(mode==='record'){
   for (const [start,end,kind,cls] of obj.records){
    for(const pos of [start,end-1]){
     fields.query.value=String(pos);fields.query.oninput();
     assert.equal(fields.count.textContent,'1 results');
     assert(fields.title.textContent.startsWith(cls));
    }
   }
   fields.query.value='10030723';fields.query.oninput();await settle();
   assert.equal(fields.title.textContent,'LinearAnimation · Strike');
   assert(fields.details.children.some(el=>el.textContent.includes('3 stored fields')));
   assert(fields.code.children.some(c=>c.textContent.includes('m_Fps = 60')));
  }
 }
 fields.query.value='type_of';fields.query.oninput();fields.tabs.children[1].click();await settle();
 assert(fields.code.children.some(c=>c.textContent.includes('rive_core_type_of')));
 fields.reset.click();await settle();assert.equal(fields.count.textContent,'149 results');
 console.log('PASS',parts.size,'files,',atlas.rows.length,'symbols,',atlas.entries.length,'native, web and C locations. Search, modes, reset and chunk loader passed.');
})().catch(e=>{console.error(e);process.exitCode=1});
