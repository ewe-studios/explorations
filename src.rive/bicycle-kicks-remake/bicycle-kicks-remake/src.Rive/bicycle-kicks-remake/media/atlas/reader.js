'use strict';
const el=id=>document.getElementById(id);
const ui=Object.fromEntries(['query','mode','group','list','count','tag','title','details','tabs','location','code','reset'].map(id=>[id,el(id)]));
function add(host,tag,text){const item=document.createElement(tag);item.textContent=text;host.append(item);return item}
const parts=new Map();
function storePart(start,sources){sources.forEach((value,i)=>parts.set(start+i,value))}
let request=0;
async function source(i,n=1){
 const current=++request;
 ui.location.textContent=atlas.files[i][1]+' · line '+n;
 if(!parts.has(i)){
  ui.code.textContent='Opening local source…';
  const s=document.createElement('script');
  s.src='part'+Math.floor(i/50)+'.js';
  try{await new Promise((ok,fail)=>{s.onload=ok;s.onerror=fail;document.head.append(s)})}
  catch{if(current===request)ui.code.textContent='Source chunk missing. Keep the atlas directory together.';return}
 }
 if(current!==request)return;
 const lines=parts.get(i).split('\n');
 ui.code.replaceChildren();
 const lo=Math.max(0,n-11),hi=Math.min(lines.length,n+85);
 if(lo)add(ui.code,'button','Show earlier lines').onclick=()=>source(i,Math.max(1,n-80));
 for(let j=lo;j<hi;j++){
  const span=add(ui.code,'span',String(j+1).padStart(5)+'   '+lines[j]);
  if(j+1===n)span.className='selected'
 }
 if(hi<lines.length)add(ui.code,'button','Show following lines').onclick=()=>source(i,hi+1);
 ui.code.scrollTop=0;
}
function describe(p){
 const count=p.count?' with length field '+p.count:'';
 switch(p.kind){
 case 'handle':return 'Reference to a '+p.tag+' held by the host. The number identifies it within this runtime.';
 case 'str':return 'Text address'+count+'. The length is passed separately.';
 case 'buf':return 'Input range of '+p.elem+count+'. Check the length unit in the wrapper.';
 case 'mutbuf':return 'Writable range of '+p.elem+count+'. Check the result before using output.';
 case 'addr':return (p.writes?'Writable':'Input')+' address for '+p.elem+'.';
 case 'pod':return 'Descriptor and byte count. Fields in four-byte slots starting at offset zero. '+atlas.pods.find(o=>o.name===p.pod).fields.map((f,i)=>f.name+' @ '+i*4+' ('+f.kind+')').join(', ');
 default:return {f32:'32-bit floating point number.',f64:'64-bit floating point number.',u32:'Unsigned 32-bit integer.',i32:'Signed 32-bit integer.'}[p.kind]
 }
}
function showRecord(row){
 const chain=[];
 let key=row.cls;
 while(riv.schema[key]&&!chain.includes(key)){chain.push(key);key=riv.schema[key][1]}
 const values=new Map((row.props||[]).map(prop=>[prop[0],prop]));
 const id=riv.schema[row.cls][3];
 add(ui.details,'p',(id===null?'Shared property accessors':'Type '+id)+' · '+chain.join(' → '));
 if(row.props)add(ui.details,'p',row.props.length+' stored fields. Offsets count from zero. The ending offset is the first byte after a value. Data for images, sounds and programs is summarized by length.');
 add(ui.details,'p','An initializer is the value written in the generated header. A constructor, binding or animation may change it later. Choose a field name to see its declaration.');
 const table=add(ui.details,'table','');
 for(const cls of chain){
  const [path,parent,keys]=riv.schema[cls];
  const file=atlas.files.findIndex(pair=>pair[1]==='../'+path);
  for(const [k,name,n,type,init] of keys){
   const tr=add(table,'tr',''),cell=add(tr,'td','');
   const button=add(cell,'button',name);button.onclick=()=>source(file,n);
   add(cell,'small',cls+' · key '+k);
   const v=values.get(k);
   const value=add(tr,'td',v?'Stored '+JSON.stringify(v[6]):row.props?'Omitted':'Definition');
   if(v)add(value,'small',v[2]+' · key at '+v[3]+' · data ['+v[4]+', '+v[5]+')');
   add(value,'small',init?type+' initializer '+init:riv.notes[k]);
  }
 }
 source(row.file,row.line)
}
function choose(row,btn){
 ++request;ui.list.querySelector('[aria-current]')?.removeAttribute('aria-current');btn.setAttribute('aria-current','true');
 ui.title.textContent=row.title;ui.tag.textContent=row.group;ui.tabs.replaceChildren();ui.details.replaceChildren();
 if(row.cls)return showRecord(row);
 const e=row.entry;
 if(!e){source(row.file,row.line);return}
 ui.tag.textContent+=' · '+(e.game?'Imported by Bicycle Kicks':'Outside this game’s imports');
 add(ui.details,'pre',e.declaration).id='signature';
 const [params,result]=e.signature;
 add(ui.details,'p','WebAssembly receives '+(params.join(', ')||'no arguments')+' and returns '+(result.join(', ')||'no direct value')+'. '+(e.guard?'Build condition '+e.guard+'. ':'')+(e.web?'The browser provides this operation directly.':''));
 const table=add(ui.details,'table','');
 for(const param of e.params){const r=add(table,'tr','');add(r,'td',param.name);add(r,'td',describe(param))}
 add(ui.details,'h3','Follow the implementation');
 for(const [title,file,n] of [['Native · '+e.impl,atlas.sources.cpp,e.cpp],['Browser',e.webFile,e.js],['C declaration',atlas.sources.header,e.line]]){
   add(ui.tabs,'button',title).onclick=()=>source(file,n)
 }
 source(atlas.sources.cpp,e.cpp)
}
let records=[];
function scope(){
 const mode=ui.mode.value;
 const schemaRow=cls=>{const [path,base,keys,id]=riv.schema[cls];return {cls,title:cls,sub:(id===null?'Channels':'Type '+id)+' · '+keys.map(k=>k[1]).join(', '),group:'Definitions',line:keys[0]?.[2]||1,file:atlas.files.findIndex(pair=>pair[1]==='../'+path)}};
 if(mode==='schema')records=Object.keys(riv.schema).sort().map(schemaRow);
 else if(mode==='record')records=riv.records.map(([start,end,id,cls,props])=>{
 const label=props.find(p=>p[1]==='name')?.[6];
 return {...schemaRow(cls),start,end,title:label?cls+' · '+label:cls,group:cls,sub:'Bytes ['+start+', '+end+') · '+props.map(p=>p[1]).join(', '),props};
 });
 else if(mode==='symbol')records=atlas.rows.map(([name,file,line,kind,owner,access])=>({title:owner?owner+' · '+name:name,file,line,group:atlas.files[file][0],sub:kind+' '+access+' · '+atlas.files[file][1]+':'+line}));
 else if(mode==='file')records=atlas.files.map(([group,title],file)=>({title,group,file,line:1}));
 else records=atlas.entries.filter(e=>mode==='all'||e.game).map(e=>({entry:e,group:e.module,title:e.name,sub:e.module+' · '+e.impl}));
 for(const r of records)r.find=[r.title,r.sub,r.group].join(' ').toLowerCase();
 ui.group.replaceChildren();add(ui.group,'option','All groups').value='';
 for(const name of [...new Set(records.map(r=>r.group))].sort())add(ui.group,'option',name).value=name;
}
function filter(){
 const q=ui.query.value.trim().toLowerCase();
 const isOffset=ui.mode.value==='record'&&/^\d+$/.test(q);
 const hits=records.filter(r=>(!ui.group.value||ui.group.value===r.group)&&(isOffset?(r.start<=Number(q)&&Number(q)<r.end):r.find.includes(q)));
 hits.sort((a,b)=>Number(b.title.toLowerCase()===q)-Number(a.title.toLowerCase()===q));
 ui.count.textContent=hits.length+' results';ui.list.replaceChildren();ui.details.replaceChildren();ui.tabs.replaceChildren();ui.code.replaceChildren();ui.location.textContent='';ui.tag.textContent='';ui.title.textContent='No matches';++request;
 let cursor=0;
 function more(){
  for(const row of hits.slice(cursor,cursor+80)){
    const btn=add(ui.list,'button',row.title);add(btn,'small',row.sub||row.group);
    btn.onclick=()=>choose(row,btn);if(cursor++===0)btn.click()
  }
  if(cursor<hits.length){const b=add(ui.list,'button','More results');b.onclick=()=>{b.remove();more()}}
 }
 more()
}
ui.mode.onchange=()=>{ui.query.value='';scope();filter()};ui.group.onchange=filter;ui.query.oninput=filter;
ui.reset.onclick=()=>{ui.query.value='';ui.mode.value='game';scope();filter()};
ui.query.value='node_bounds';scope();filter();
