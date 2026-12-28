"""Keep the visible section of the exported town. Remap its 16-bit pages."""
from pathlib import Path
import struct
from math import pi,sin,cos
base=Path(__file__).resolve().parents[1]
data=base/'build'
out=base/'assets'
town=(data/'Town.bin').read_bytes()
faces=(data/'TownFaces.bin').read_bytes()
count,attributes=struct.unpack_from('<II',town)
assert (count,attributes)==(146495,30342)
positions=list(struct.iter_unpack('<fff',town[8:8+count*12]))
start=8+count*12
table=list(struct.iter_unpack('<HH4B',town[start:start+8*attributes]))
lookup=struct.unpack_from('<146495H',town,start+8*attributes)
verts=bytearray()
indices=bytearray()
def point(p,kind,n=(0,1,0),info=(0,0,0,0)):
    j=len(verts)//48
    verts.extend(struct.pack('<12f',*p,0,*n,kind,*info))
    return j
def quad(corners,tag):
    a,b,c,d=[point(p,tag,p) for p in corners]
    indices.extend(struct.pack('<6H',a,b,c,a,c,d))
quad([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],100)
def ball(i,j):
    a,b=i*pi/14,j*pi/16
    return cos(a)*cos(b),sin(b),sin(a)*cos(b)
for j in range(-8,8):
    for i in range(28):
        quad([ball(i,j),ball(i+1,j),ball(i+1,j+1),ball(i,j+1)],101)
off=44
seen={}
for page in range(4):
    first,size=struct.unpack_from('<II',faces,4+page*8)
    for tri in struct.iter_unpack('<HHH',faces[off:off+size*2]):
        ids=[first+x for x in tri]
        coords=[positions[i] for i in ids]
        if not any(-24<x<21 and -42<z< -18 and y<20 for x,y,z in coords):continue
        for i in ids:
            if i not in seen:
                u,v,r,g,b,t=table[lookup[i]]
                seen[i]=point(positions[i],110+t,(r/255,g/255,b/255),(u/65535,v/65535,0,0))
            indices.extend(struct.pack('<H',seen[i]))
    off+=size*2
assert len(verts)//48<65536
print('Town vertices',len(verts)//48,'indices',len(indices)//2)
(out/'Street.bin').write_bytes(verts)
(out/'Blocks.bin').write_bytes(indices)
(out/'Walk.bin').write_bytes((data/'Triangles.bin').read_bytes()[:-16])
