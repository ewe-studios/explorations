"""Pack the supplied player data and procedural park objects for the Rive GPU canvas."""
from pathlib import Path
from math import pi, sin, cos, sqrt
from random import Random
from struct import unpack_from, iter_unpack, pack

root = Path(__file__).resolve().parents[1]
out = root / 'assets'
data = (root/'build/Forward.bin').read_bytes()
faces = (root/'build/Triangles.bin').read_bytes()
n, m = unpack_from('<II', data)
assert len(data) == 8 + 26*n + 16*m
lookup = 8+24*n
indices = lookup + 16*m
verts = bytearray()
tags = []
for i in range(n):
    attr, = unpack_from('<H',data,indices+i*2)
    assert attr < m
    xyz = unpack_from('<6f',data,8+24*i)
    weight, u, v, bone, tag, other = unpack_from('<fffBBH',data,lookup+16*attr)
    tags.append(tag)
    verts.extend(pack('<12f',*xyz[:3],bone,*xyz[3:],tag,weight,other,u,v))
# The last four words are range metadata. Exclude bags and bicycles.
assert len(faces) == 141732*2+16
triangles = bytearray()
for tri in iter_unpack('<HHH',faces[:-16]):
    if all(tags[i]<32 or tags[i]>=49 for i in tri):
        triangles.extend(pack('<HHH',*tri))
(out/'Kids.bin').write_bytes(verts)
(out/'Faces.bin').write_bytes(triangles)
print('Player indices',len(triangles)//2)
verts.clear()
triangles.clear()

def point(p, normal, tag, *extra):
    verts.extend(pack('<12f',*p,0,*normal,tag,*extra,*([0]*(4-len(extra)))))

def surface(points, tag, normals=None):
    i = len(verts)//48
    for j,p in enumerate(points):
        point(p, normals[j] if normals else (0,1,0),tag)
    triangles.extend(pack('<6H',i,i+1,i+2,i,i+2,i+3))

surface([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],100)
# Ball surface uses unit normals as its local coordinates.
def unit(i,j):
    a,b = i*pi/16,j*pi/18
    return cos(a)*cos(b),sin(b),sin(a)*cos(b)
for i in range(32):
    for j in range(-9,9):
        patch=[unit(i,j),unit(i+1,j),unit(i+1,j+1),unit(i,j+1)]
        surface(patch,101,patch)

def rod(a,b,r,tag):
    dx,dy,dz=[y-x for x,y in zip(a,b)]
    length=sqrt(dx*dx+dy*dy+dz*dz)
    if length<1e-6: return
    u=(1,0,0) if dx==0 else (0,1,0)
    v=(-dz/length,0,dx/length) if dx else (0,dz/length,-dy/length)
    def normal(t):
        return tuple(cos(t)*x+sin(t)*y for x,y in zip(u,v))
    def offset(p,d):
        return tuple(x+r*y for x,y in zip(p,d))
    steps=8 if tag==102 else 3
    for i in range(steps):
        l,h=normal(i*2*pi/steps),normal((i+1)*2*pi/steps)
        surface([offset(a,l),offset(a,h),offset(b,h),offset(b,l)],tag,[l,h,h,l])

for d in (-1,1):
    x=16*d
    for z in (-3,3):
        rod((x,0,z),(x,2.5,z),.065,102)
        rod((x,2.5,z),(x+d,2.5,z),.035,102)
        rod((x+d,0,z),(x+d,2.5,z),.035,102)
        for i in range(1,5):
            rod((x+i*d/5,0,z),(x+i*d/5,2.5,z),.009,103)
        for j in range(13):
            rod((x,j*.2,z),(x+d,j*.2,z),.009,103)
    rod((x,2.5,-3),(x,2.5,3),.065,102)
    for i in range(31):
        z=i*.2-3
        rod((x,2.5,z),(x+d,2.5,z),.009,103)
        for j in range(5):
            rod((x+d,j*.5,z),(x+d,(j+1)*.5,z),.011,103)
    for i in range(13):
        h=i*.2
        for j in range(12):
            rod((x+d,h,j*.5-3),(x+d,h,j*.5-2.5),.011,103)
    for j in range(1,5):
        rod((x+j*d/5,2.5,-3),(x+j*d/5,2.5,3),.009,103)
rng=Random(92)
for i in range(10000):
    x,z=rng.uniform(-26,26),rng.uniform(-11,13)
    h=rng.uniform(.045,.16)*(2 if abs(z)>9 else 1)
    width=h*.23
    j=len(verts)//48
    for dx,dy in [(-width,0),(width,0),(width*1.8,h)]:
        point((x+dx,dy,z),(0,1,0),104,rng.random())
    triangles.extend(pack('<HHH',j,j+1,j+2))
assert len(verts)//48<65536
(out/'Ground.bin').write_bytes(verts)
(out/'Objects.bin').write_bytes(triangles)
print('Environment',len(verts)//48,len(triangles)//2)
