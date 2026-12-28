// Read-only tests for the real browser adapter. The host functions are test doubles.
import assert from 'node:assert/strict';
import {createRiveModuleImports} from '../../rive-runtime/src/wasm/web/rive_module_imports.mjs';
const memory=new WebAssembly.Memory({initial:1});
const heap=new Uint8Array(65536);
const counters={on:true,bytesStaged:0,bytesCopiedOut:0};
let stack=64,allocations=0,frees=0,entered=0,fail=false;
const host={
 counters,heapU8:()=>heap,stackSave:()=>stack,stackRestore:n=>stack=n,
 stackAlloc:n=>{const p=stack;stack+=n;return p},
 malloc:n=>{assert(n<=32768);allocations++;return 32768},
 free:p=>{assert.equal(p,32768);frees++},
 calls:{
  rive_artboard_node_bounds(node,world,out,count){
   entered++;if(fail)throw Error('probe failure');
   if(count<4)return;
   new Float32Array(heap.buffer,out,4).set([1,2,80,34]);
  },
  rive_blob_asset_read(object,name,len,offset,out,n){
   assert.equal(new TextDecoder().decode(heap.subarray(name,name+len)),'Town');
   const source=Uint8Array.of(3,5,7,9);
   const slice=source.subarray(offset,offset+n);
   heap.set(slice,out);return slice.length;
  }
 }
};
const adapter=createRiveModuleImports(host,()=>memory);
const bounds=n=>adapter.rive_artboard_v1.node_bounds(7,1,128,n);
const box=()=>new Float32Array(memory.buffer,128,4);
box().fill(-1);bounds(3);assert.deepEqual([...box()],[-1,-1,-1,-1]);
bounds(4);assert.deepEqual([...box()],[1,2,80,34]);
assert.equal(counters.bytesStaged,28);assert.equal(counters.bytesCopiedOut,28);
bounds(1024);assert.equal(allocations,0);
bounds(1025);assert.equal(allocations,1);assert.equal(frees,1);
fail=true;assert.throws(()=>bounds(1025),/probe failure/);fail=false;
assert.equal(frees,2);assert.equal(stack,64);
assert.throws(()=>bounds(20000),RangeError);assert.equal(entered,5);
memory.grow(1);
const bytes=new Uint8Array(memory.buffer);
bytes.set(new TextEncoder().encode('Town'),32);
bytes.fill(255,70000,70004);
const read=offset=>adapter.rive_blob_v1.asset_read(1,32,4,offset,70000,4);
assert.equal(read(2),2);assert.deepEqual([...bytes.slice(70000,70004)],[7,9,255,255]);
assert.equal(read(4),0);assert.equal(stack,64);
console.log('PASS bridge: short box, full box, 4096 and 4100 bytes, throw cleanup, range rejection, memory growth, partial read and end of asset');
