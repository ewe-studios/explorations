# Build a moving street from the supplied geometry

The editable game puts a three dimensional street behind a two dimensional menu. Three children share one set of vertices. A vertex is a point with extra information such as the direction the surface faces. A second list connects points into triangles. Selecting another list lets the same people wear backpacks on the street and play without them on the pitch.

![Street one second after entering the editable intro, rendered in native wgpu before menu composition](../media/street.png)

This chapter describes Sunbreak Park. The [street investigation](04a-street.md) identifies the supplied data. The [runtime trace](04b-integration.md) separates findings about the original game from choices in this implementation. The steps below give you an independent way to test those choices.

## Rebuild the derived files from the original

The local derived assets suffice for playback. To repeat the conversion, keep the supplied file and the sibling runtime source in place. Run the following commands from the project root. They replace the derived assets. Keep a copy if you edited them by hand.

```sh
python3 design/extract.py
python3 design/geometry.py
python3 design/street.py
rive . --verify
rive inspect . --summary
rive . --test
```

The extractor checks the entire file against its name before using any internal layout. A digest is a short value computed from all the bytes. Here it identifies the exact revision used to infer the geometry. Another export may use different offsets or formats.

```python
root = Path(__file__).resolve().parents[1]
game = root / '81d175dcbcba3b321f014efdd2a4a13ff7d2ed97c809503e5df8c8fecddccd63.riv'
data = game.read_bytes()
if sha256(data).hexdigest() != game.stem:
```

The conversion drops some triangles and repacks values. Keep the original because those discarded details cannot be recovered from the shorter list.

The player buffer starts with two unsigned counts. The less than sign specifies little endian order. That order stores the least significant byte first. Each position and normal pair takes 24 bytes. Each attribute takes 16. Each vertex selects an attribute with two more bytes. Add the header and the length must be eight plus 26 times the point count plus 16 times the attribute count.

```python
n, m = unpack_from('<II', data)
assert len(data) == 8 + 26*n + 16*m
lookup = 8+24*n
indices = lookup + 16*m
verts = bytearray()
```

The converter expands each record to twelve floating point numbers. The first group of four carries position and a joint number. The next group carries the surface normal and material tag. The last group carries the blend weight, second joint and two texture coordinates.

```python
for i in range(n):
    attr, = unpack_from('<H',data,indices+i*2)
    assert attr < m
    xyz = unpack_from('<6f',data,8+24*i)
    weight, u, v, bone, tag, other = unpack_from('<fffBBH',data,lookup+16*attr)
    tags.append(tag)
    verts.extend(pack('<12f',*xyz[:3],bone,*xyz[3:],tag,weight,other,u,v))
```

This trade uses more memory to simplify the drawing code. Each of the 26,891 vertices now takes 48 bytes. Multiplication gives 1,290,768 bytes. A single upload supports both the street and the pitch. Read [the mesh chapter](17-mesh.md) for a smaller example with joint weights.

The gameplay index list excludes whole triangles associated with props. A list of indices is a sequence of point numbers. Each three numbers describe one triangle. Removing individual numbers would shift the grouping of every following triangle. The 16 trailing bytes sit outside the triangle stream.

```python
assert len(faces) == 141732*2+16
triangles = bytearray()
for tri in iter_unpack('<HHH',faces[:-16]):
    if all(tags[i]<32 or tags[i]>=49 for i in tri):
        triangles.extend(pack('<HHH',*tri))
(out/'Kids.bin').write_bytes(verts)
```

## Keep a local part of town

A 16 bit index can select 65,536 different values. The town has 146,495 positions. Each page starts its numbering again. Add the page base before you reuse a vertex. Otherwise vertex 12 of two different pages becomes the same point.

```python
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
```

The converter keeps a triangle if any corner enters the chosen volume. It then assigns a compact new number to each surviving source point. A large triangle can cross the volume with all corners outside it. This simple filter can lose that face. For a larger route, intersect each triangle with the volume or retain entire visible pages.

Street.bin also carries a screen rectangle and the ball. The combined result has 51,334 vertices and 129,603 indices. That leaves room for 14,202 more vertex numbers in a 16 bit stream. The current converter uses a stricter size assertion. Split the buffer before it reaches that boundary.

```mermaid
flowchart TD
 F[Forward records] --> K[Shared player vertex buffer]
 T[Triangle stream] --> W[Walk indices with props]
 T --> P[Pitch indices without props]
 U[Town pages] --> R[Remap visible vertices]
 R --> S[Street and Blocks]
 K --> A[Avenue shader]
 W --> A
 S --> A
 K --> B[Stadium shader]
 P --> B
```

## Move the world past the group

The intro lasts twelve seconds before a short fade hides the change back to the start. The clock continues while the match timer stays still. Use the first number in the camera row for the position along the road. At one second this number is 8.4. At five seconds it is 2. The street moves 6.4 units relative to the children.

```luau
    if g.intro then
        row(0,10-1.6*g.clock,0,0,g.dark)
        row(2,g.clock,0,0,0)
        return
    end
```

The children stay close to the origin. The buildings subtract the moving camera position. A small rotation changes the viewing angle. The projection returns four coordinates. The graphics device divides the first three by the fourth. A larger divisor makes a distant object look smaller.

```wgsl
fn project(p:vec3<f32>)->vec4<f32>{
    let t=frame.play.x;
    let side=twist(p.xz,.45+.065*sin(t*.63));
    let depth=1.-side.y/7.5;
    return vec4(side.x*.21,.378*(p.y-1.65)+.145*depth,depth-.12,depth);
}
```

For a point with rotated depth zero, one unit of sideways movement covers 0.21 times half the screen width. At 1280 pixels that gives 134.4 pixels. At depth minus 7.5 the divisor doubles. The same movement covers 67.2 pixels. This difference in apparent movement is parallax.

![Four seconds later the bench and lamp have changed position relative to the walkers](../media/stroll.png)

The distant picture follows a separate rule. A texture coordinate of zero selects the start of an image and one selects the end. Horizontal camera travel of 6.4 units shifts the lookup by 0.0576 image widths. This inexpensive layer supplies distant detail. It cannot reveal the hidden side of a house.

```wgsl
    let dark=frame.camera.w;
    let coord=v.clip.xy/vec2(1280.,720.);
    let farUV=vec2(.31+coord.x*.5+frame.camera.x*.009,coord.y*.94);
    let bg=mix(textureSampleLevel(day,linearSampler,farUV,0.).rgb,textureSampleLevel(night,linearSampler,farUV,0.).rgb,dark);
```

The road uses the reverse calculation. Start with the pixel, solve for a point on the ground and undo the camera rotation. Add the distance along the road before sampling the pattern. Without that addition the same pebble would remain under a foot as the town moved.

```wgsl
        let cameraZ=7.5*(1.-.624/max(.01,coord.y*2.-.855));
        let cameraX=(coord.x*2.-1.)*(1.-cameraZ/7.5)/.21;
        let ground=twist(vec2(cameraX,cameraZ),-.45-.065*sin(t*.63));
        let street=ground+vec2(frame.camera.x,0.);
        let grit=hash(floor(street*28.));
```

**Key insight.** The group can appear to travel without a long path for each person. Use a common moving reference point. Keep track of which calculations need absolute street coordinates. The ground pattern is an easy place to detect a mistake.

## Make a step read as walking

A phase measures progress through a repeating motion. The sine of a phase moves from zero to one, through zero to negative one and back. A full cycle covers about 6.283 radians. At about 6.283 radians per second one cycle takes one second. Each person adds 2.1 radians to the previous phase.

```wgsl
        let phase=t*6.2831853+f32(id)*2.1;
        let kit=kind>=32u && kind<=39u;
        let bike=kind>=40u && kind<=47u;
        let hair=kind==7u || kind==18u || (kind>=21u && kind<32u) || kind>=49u;
        let show=(id==0u && kind==49u) || (id==1u && kind==23u) || (id==2u && (kind==50u || kind==51u));
```

Bend the lower leg around the knee before moving the whole leg around the hip. Reversing the order makes the knee rotate around a point left behind by the thigh. A sign selects the leg. During contact the ankle moves backward by 0.8 units over 0.5 seconds in the rest frame. The two legs are half a cycle apart.

```wgsl
    if(joint>=4u && joint<=9u){
        let hip=vec2(0.,1.2)*w;
        let knee=vec2(0.,.66)*w;
        let cycle=fract(phase/6.2831853+select(0.,.5,signSide>0.));
        let swing=max(0.,cycle*2.-1.);
        let lift=sin(swing*3.14159);
        let dx=1.6*select(.25-cycle,.5*smoothstep(0.,1.,swing)-.25,cycle>.5);
        let dy=1.08-drop-.22*lift;
        let angle=acos(clamp(length(vec2(dx,dy))/1.08,.01,1.));
        let thigh=atan2(dx,dy)+angle;
        if(joint==6u || joint==9u){
            let ankle=vec2(0.,.12)*w;
            v=twist(v-ankle,2.*angle-thigh-.32*lift)+ankle;
        }
        if(joint!=4u && joint!=7u){
            v=twist(v-knee,-2.*angle)+knee;
        }
        v=twist(v-hip,thigh)+hip;
```

The same function transforms positions and normals. Give positions a fourth coordinate of one so joint translations apply. Give normals zero so a translation cannot tilt the surface. Blend the two joint results using the stored weight. A swinging bag receives an extra small vertical offset.

```wgsl
            let j=u32(position.w);
            let k=u32(data.y);
            p=mix(walk(p,j,phase,1.,id),walk(p,k,phase,1.,id),data.x);
            n=mix(walk(n,j,phase,0.,id),walk(n,k,phase,0.,id),data.x);
            if(kit){p.y+=.033*sin(phase*2.);}
            let shift=array<vec3<f32>,3>(vec3(-2.15,0.,-.16),vec3(0.,0.,.08),vec3(2.1,0.,-.06));
            p+=shift[id];
```

The bicycle rotates each wheel about a hub. Subtract the hub before rotation and add it back after rotation. A wheel radius of 0.297 scaled by 1.37 gives about 0.407 units. At 3.932 radians per second its rim travels about 1.6 units per second. The road travels 1.6. A perfectly rolling wheel with this assumed radius would need about 3.93 radians per second.

```wgsl
        if(bike){
            if(position.w>.5){
                let hub=vec2(select(-.47,.47,position.w>1.5),.297);
                p=vec3(hub+twist(p.xy-hub,t*3.932),p.z);
            }
            p=p*1.37+vec3(2.05,.02,.85);
```

The ball follows a repeated parabola. The fractional part goes from zero toward one. Its product with one minus itself peaks at one quarter. The height therefore ranges from 1.84 to 3.09. This is a staged toss. No hand collision controls the release. The same limitation applies to the bicycle grip and the feet. Watch for sliding when changing the camera angle.

```wgsl
        let cycle=fract(t*.56+.16);
        p=vec3(-.73-.12*sin(cycle*3.14159),1.84+cycle*(1.-cycle)*5.,.38)+p*.22;
        let rot=twist(n.xy,t*4.);
        o.tex=rot;
```

## Put the controls above the picture

![The same route under night lighting at nine seconds](../media/street-night.png)

The draw function chooses one pipeline. A pipeline holds the rules for turning vertices into pixels. Each pipeline supplies its own binding layout. A binding layout identifies the expected resources at numbered slots. Switching scenes rebuilds the group with the matching layout. The textures and uniform buffer survive the switch.

```luau
    local pipeline=if g.intro then f.avenue else f.pipeline
    if f.current~=pipeline then
        if f.day.width==0 or f.night.width==0 then return end
        f.group=GPUBindGroup.new({
            layout=pipeline:getBindGroupLayout(0),
            ubos={{slot=0,buffer=f.params}},
            textures={{slot=1,view=f.day:view()},{slot=2,view=f.night:view()}},
            samplers={{slot=3,sampler=GPUSampler.new({min='linear',mag='linear'})}},
        })
        f.current=pipeline
    end
```

One draw submits the environment. Another repeats the person geometry six times on the street. The first three copies supply bodies. The other three flatten the same moving poses against the ground. During play the count rises to sixteen for eight players. The finished color image then enters the normal Rive drawing sequence.

```luau
    pass:setPipeline(pipeline)
    pass:setBindGroup(0,f.group)
    local meshes=if g.intro then {f.street,f.walk} else {f.ground,f.kids}
    for _,m in ipairs(meshes) do
        pass:setVertexBuffer(0,m.vb)
        pass:setIndexBuffer(m.ib,'uint16')
        pass:drawIndexed(m.count,if m==f.kids then 16 elseif m==f.walk then 6 else 1)
    end
    pass:finish()
    r:drawImage(f.target.image,ImageSampler('clamp','clamp','bilinear'),'srcOver',1)
```

```mermaid
sequenceDiagram
 participant User
 participant Match
 participant Field
 participant View
 participant Park
 participant Renderer
 User->>Park: Right key
 Park->>Match: Select practice in shared state
 Park->>View: Draw on next frame
 View->>Field: Draw street from shared state
 Field->>Renderer: Draw canvas image
 View->>Renderer: Draw mode highlight
 User->>Park: Enter key
 Park->>Match: Start and reset formation
 Park->>View: Draw on next frame
 View->>Field: Draw pitch from shared state
 Field->>Renderer: Draw canvas image
 View->>Renderer: Draw score and controls
```

Entering the game resets the camera, score and players. The selected lighting survives. The match waits for the first action. A player can read the controls without losing possession. In practice the timer stays fixed, defenders move aside, interceptions stop and each goal returns the ball to the user.

```luau
function M.menu(g:any)
    g.intro,g.practice,g.playing,g.clock,g.keys,g.drag,g.looped=true,false,false,0,{},false,false
end

local function start(g:any,practice:boolean)
    g.sound('select',.72)
    g.intro,g.practice,g.playing=false,practice,false
    g.time,g.red,g.blue,g.clock,g.cam,g.depth,g.zoom=90,0,0,0,0,0,1
    M.reset(g,1)
end
```

For a final exercise change only the introductory speed in Field.luau. Predict the camera position at five seconds. Update the test expectation at one second. Regenerate the inputs and render the new street using [the measurement procedure](26-measure.md). If only the town moves faster, check the ground pattern and wheel rate. Restore the original speed before comparing the supplied samples.

## Isolate a sliding foot

Watch one shoe during the planted portion of [the walk](../media/street.mp4). Compare it with a nearby mark on the pavement. Camera motion shifts both. Subtracting their screen positions largely removes that shared movement when the marks lie at similar depth. During contact the difference should stay nearly constant. During the swing it should change.

For a simple side view, suppose the hip travels two units per second and contact lasts .3 seconds. The foot must travel .6 units backward relative to the hip. A .4 unit sweep leaves .2 units of slide. At 60 pixels per unit that is twelve visible pixels. Increasing knee bend alone cannot change the required displacement. Adjust the backward sweep or synchronize gait phase to distance traveled. Repeat after a stop and a turn, when distance and clock time disagree most. [The mesh chapter](17-mesh.md) connects the intended ankle position to joint rotation.
