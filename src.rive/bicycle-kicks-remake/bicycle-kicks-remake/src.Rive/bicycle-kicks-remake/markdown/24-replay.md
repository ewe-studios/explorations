# Follow a bicycle kick from launch to celebration

The supplied recording shows a close view of the goal around 22.5 seconds and a player around 24.5 seconds. Inspect design/shot-22.5.jpg and design/shot-24.5.jpg together. These images reveal the order of shots. They cannot tell us whether the original stores earlier frames or advances a separate celebration scene.

The editable remake uses one match and a moving camera. Select Quick Match and press B at kickoff to follow this example. See [the scene comparison](04-scenes.md) for the original material and [the simulation](21-simulation.md) for the ball trajectory.

## Tell a camera move from a replay

Use a toy ball and a phone camera. Roll the ball into the goal. Leave it there. Move the phone close to the ball, then turn toward the scorer. You showed two views of one finish without playing anything backward. To show the ball arriving again you would need a recording or enough saved positions to reconstruct the movement.

Watch the scoreboard as well as the ball. If the score rises twice when the same finish appears twice, the presentation may have accidentally repeated a scoring decision. Keeping the camera separate lets a single goal have several views.

## Read three clocks

A clock can count up or down. Here the animation clock counts up every step. Match time starts at 90 seconds and falls during timed play. Free Practice keeps that value. The street scene resets its clock every 12 seconds. A third timer counts down from 2.5 seconds after a goal. The order of updates determines which objects appear frozen.

`Match.luau:303–326`

```luau
local function step(g:any,dt:number)
    g.clock+=dt
    g.dark+=((if g.night then 1 else 0)-g.dark)*dt*5
    g.air-=dt
    if g.air<=0 then g.sound('parkAir',.72); g.air=5.6 end
    if g.intro then
        local function crossed(rate:number,offset:number):boolean
            return math.floor(g.clock*rate+offset)>math.floor((g.clock-dt)*rate+offset)
        end
        if crossed(2,0) then
            g.foot=g.foot%3+1
            g.sound(({'street','street2','street3'})[g.foot],.19)
        end
        if crossed(.56,.16) then g.sound('trap',.36) end
        g.looped=g.looped or g.clock>=12
        g.clock%=12
        return
    end
    local replay=g.goal>1.86
    local focus=if g.goal>0 and not replay then g.players[g.last] else g
    local tracking=if g.goal>0 then 1 else .82
    g.cam+=(focus.x*tracking-g.cam)*dt*(if g.goal>0 then 14 else 7)
    g.depth+=(focus.z*(if g.goal>0 then 1 else .55)-g.depth)*dt*7
    g.zoom+=((if replay then 2.2 elseif g.goal>0 then 1.75 elseif g.wind>0 then 1.3 else 1)-g.zoom)*dt*6
```

The first update also moves the darkness fraction toward a target. Selecting night changes that target to one. At 60 equal steps per second each update removes 5/60 of the remaining difference. One second later the fraction reaches approximately 0.9946. This happens even on the opening screen.

`Match.luau:327–336`

```luau
if g.goal>0 then
    g.goal-=dt
    if g.goal<=0 then
        M.reset(g,if g.practice then 1 else -g.players[g.last].d)
        g.cam,g.depth,g.zoom=0,0,1
    end
    return
end
if not g.playing or g.time<=0 then return end
if not g.practice then g.time=math.max(0,g.time-dt) end
```

During celebration the simulation step returns before movement, possession, flash decay or the match countdown. The outer update still calls animate. Player headings, shot timers and stride can change after that return. The camera and lighting have already advanced. At the end, the scorer's team direction determines who receives the restart. Practice always returns possession to player 4. The camera returns directly to the center.

```mermaid
flowchart TD
    A[Step begins] --> B[Advance clock and lighting and check ambience]
    B --> S{Street active?}
    S -->|Yes| T[Check street cues and wrap clock]
    T --> H
    S -->|No| C[Select subject and move camera]
    C --> D{Goal active?}
    D -->|Yes| E[Decrease celebration timer]
    E --> F{Timer expired?}
    F -->|Yes| G[Reset positions and camera]
    F -->|No| H[Return]
    G --> H
    D -->|No| I{Playing with time left?}
    I -->|No| H
    I -->|Yes| J[Decrease countdown in timed mode]
    J --> K[Prepare kick or update play]
```

## Raise the ball and release it

The bicycle button sets the preparation timer to 0.7 seconds when the local side owns the ball. Before the kick, the match decreases regular timers such as sprint time. It then modifies height and exits early.

`Match.luau:337–350`

```luau
g.lock-=dt
g.cool-=dt
g.burst=math.max(0,g.burst-dt)
g.flash=math.max(0,g.flash-dt)
if g.wind>0 then
    g.wind=math.max(0,g.wind-dt)
    local p=g.players[g.owner]
    local follow=math.min(1,dt*10)
    g.x+=(p.x+.59*math.cos(p.aim)-g.x)*follow
    g.z+=(p.z+.59*math.sin(p.aim)-g.z)*follow
    g.h=.3+2.1*math.sin((.7-g.wind)*2.7)
    if g.wind==0 then kick(g,0,true) end
    return
end
```

With 0.5 seconds elapsed, the height is 0.3 plus 2.1 times the sine of 1.35 radians. That gives about 2.35 units. The peak arrives near 0.582 seconds when the angle reaches half of pi. At release the ball is already descending from 2.4 toward 2.29 units.

`Match.luau:59–68`

```luau
g.sx,g.sz,g.sh=g.x,g.z,g.h
g.dx,g.dz=x-g.x,z-g.z
p.aim=math.atan2(g.dz,g.dx)
if power then p.recovery=.56 else p.shot=.34 end
g.sound(if power or g.charge>.85 then 'perfect' else 'kick',if to>0 then .56 else .83)
g.duration=math.max(.12,length(g.dx,g.dz)/(if to>0 then 26 elseif power then 38 else 21+g.charge*14))
if g.lob or g.lead then g.duration=math.max(.52,g.duration) end
g.flight,g.receiver,g.last,g.owner,g.power=g.duration,to,g.owner,0,power
g.charge,g.charging,g.warn=0,false,0
g.flash,g.burstX,g.burstZ=if power then .58 else .27,g.x,g.z
```

During windup the ball moves toward a point 0.59 units ahead along the kick direction. From kickoff the flight spans about 16.24 units. Dividing by 38 gives about 0.427 seconds. With no interception, expect a goal around 1.13 seconds after the button. Step boundaries can delay both release and arrival.

The kick preparation path returns immediately after launch. A fully charged normal shot launches earlier in the remaining control path than an automated shot during movement. The local variable named held records possession before that movement. An automated kick there begins its flight updates on the next step.

`Match.luau:351–361`

```luau
g.recover-=dt
g.pressTime-=dt
if g.charging then
    g.charge=math.min(1,g.charge+dt)
    if g.charge>=1 then kick(g,0,false) end
end
local held=g.owner>0
control(g,dt)
if held then return end
g.flight=math.max(0,g.flight-dt)
local t=1-g.flight/g.duration
```

## Animate a shared mesh

A mesh is a collection of connected triangles. The same shape can appear eight times with different positions and poses. Field.pack writes one row of position and running data per player. It writes a second row of four action values per player. Each row contains four numbers with 32 bits each.

`Field.luau:66–75`

```luau
for i=1,8 do
    local p=g.players[i]
    local flip=0
    if g.wind>0 and i==g.owner then flip=1-g.wind/.7
    elseif p.recovery>0 then flip=2-p.recovery/.56 end
    local cheer=if i==g.last and g.goal>0 then math.sin((2.5-g.goal)*math.pi/2.5) else 0
    local swing=if p.shot>0 then math.sin((1-p.shot/.34)*math.pi) else 0
    row(i+2,p.x,p.z,p.face,p.run)
    row(i+10,flip,cheer,p.stride,swing)
end
```

The first action approaches one at release. At a full 1/60 second step, animate already removes 1/60 from recovery before packing. The first recovery sample can therefore be 2 − (0.56 − 1/60)/0.56, about 1.030. A separate 0.56 second recovery advances the value toward two. The shader fades out the airborne pose and bends the knees on landing. A scoring event can arrive during recovery. Keeping recovery per player prevents that event from snapping the kicker upright.

`Stadium.wgsl:35–45`

```wgsl
let cycle=fract(state.w/6.2831853+select(0.,.5,side>0.));
let phase=state.w;
let kick=action.x;
let bike=smoothstep(.13,.96,kick)*(1.-smoothstep(1.06,1.85,kick));
let crouch=sin(3.14159*clamp(kick/.4,0.,1.))+sin(3.14159*clamp((kick-1.48)/.52,0.,1.));
let cheer=action.y;
let stride=action.z*(1.-bike)*(1.-cheer);
let shot=action.w;
let bounce=.5+.5*cos(phase*2.-2.13);
let rise=-(.115+.058*bounce)*stride+.012*sin(frame.play.x*3.+state.x)*(1.-stride);
let root=rise+.72*bike+.88*cheer*cheer-.19*crouch;
```

`Stadium.wgsl:47–68`

```wgsl
if (bone>=4u && bone<=9u) {
    // During stance the ankle moves backwards by the distance the pelvis travels.
    let swing=clamp((cycle-.34)/.66,0.,1.);
    let lift=sin(3.14159*swing);
    let reach=select(.5-cycle/.34,smoothstep(.12,.93,swing)-.5,cycle>.34);
    let footX=mix(side*.115,1.10*reach,stride);
    let footY=1.08+min(0.,root)-.53*lift*stride;
    let kneeAngle=acos(clamp(length(vec2(footX,footY))/1.08,.05,1.));
    let base=atan2(footX,footY)+kneeAngle;
    let scissor=select(-.83,1.12,side>0.)*smoothstep(.5,1.,kick);
    let forward=mix(base,.38+scissor,bike)+select(-.11,1.23,side>0.)*shot+side*.35*cheer;
    let bend=mix(-2.*kneeAngle,-.65+side*.54,bike);
    if(bone==6u || bone==9u){
        let ankle=vec2(0.,.12)*point;
        p=rotate(p-ankle,(-base+2.*kneeAngle-.49*lift*stride)*(1.-bike))+ankle;
    }
    if (bone==5u || bone==6u || bone==8u || bone==9u) {
        let knee=vec2(0.,.66)*point;
        p=rotate(p-knee,bend)+knee;
    }
    let hip=vec2(0.,1.2)*point;
    p=rotate(p-hip,forward)+hip;
```

A pivot is the point a joint rotates around. Subtracting the pivot places it at the origin. Rotate there and add the pivot back. For foot vertices the ankle correction comes first. The lower leg then bends about the knee. The whole leg then follows the hip. The two sides receive different kick angles. This creates a scissor motion.

`Stadium.wgsl:69–89`

```wgsl
} else {
    let pump=side*cos(phase+.35)*stride;
    twist=.19*sin(phase+.4)*stride+.21*shot;
    if(bone==3u){twist*=.36;}
    if (bone>=10u) {
        let shoulder=vec2(0.,1.79)*point;
        let elbow=vec2(0.,1.42)*point;
        let bend=.27+1.02*stride-.2*pump+.5*bike+.36*cheer;
        if (bone==11u || bone==13u) {p=rotate(p-elbow,bend)+elbow;}
        p=rotate(p-shoulder,-.18-.51*stride+.88*pump+side*(.85*bike-.58*shot))+shoulder;
        let socket=vec2(1.79,.305*side)*point;
        let raised=rotate(vec2(p.y,lateral)-socket,-side*2.51*cheer)+socket;
        p.y=raised.x;
        lateral=raised.y;
    }
    let waist=vec2(0.,1.16)*point;
    p=rotate(p-waist,-.045-.22*stride-.36*crouch+.21*shot)+waist;
}
let pivot=vec2(0.,1.23)*point;
p=rotate(p-pivot,1.37*bike)+pivot;
p.y+=point*root;
```

During a goal only the last kicker receives a cheer value. It reaches one when elapsed time equals half the celebration duration, 1.25 seconds. The shader raises that body by up to 0.88 local units and rotates the arms in opposite directions. The running contribution decreases as players stand still. At peak cheer the shader forces the stride contribution to zero. The squared cheer term matters. At half amplitude the vertical contribution is only 0.22 units. For another view of the transformation, see [the mesh chapter](17-mesh.md).

## Move attention from the net to the scorer

Ordinary tracking targets 82 percent of ball x and 55 percent of depth. This keeps midfield in view during an attack. Preparation changes the zoom target from one to 1.3. After a goal the camera tracks the full position of the chosen subject.

```mermaid
stateDiagram-v2
    [*] --> Play
    Play --> Prepare: Local possession and bicycle button
    Prepare --> Flight: Release after 0.7 seconds
    Flight --> Play: Interception
    Flight --> Net: Goal
    Net --> Scorer: Step starts with positive goal timer at most 1.86
    Scorer --> Restart: Timer expires
    Restart --> Play: Center camera and reset
```

The intended split is 0.64 seconds on the ball at target zoom 2.2, then 1.86 seconds on the scorer at target zoom 1.75. Zoom 2.2 means that a detail near the camera center can look 2.2 times as wide as usual.

The exact switch depends on step size. The code chooses a subject before subtracting time. At 60 equal steps the timer reads about 1.8667 after 38 decrements and 1.85 after 39. The fortieth camera update therefore targets the scorer. The picture can still show the net because camera movement takes time. Each change is gradual. Horizontal tracking during a goal removes 14/60 of the gap at each sixtieth of a second. Ten steps leave about seven percent. Zoom removes only 6/60 each step. This lets the camera approach the subject before it finishes magnifying the image.

The ball and goal net are separate pieces of geometry. The sign test chooses the net on the same side as the ball. The shader measures distance from the impact in height and depth.

`Stadium.wgsl:129–137`

```wgsl
}else if(tag==101u){
    p=frame.ball.xyz+p*.217;
    let rolled=rotate(n.xy,frame.ball.x*2.9);
    out.local=vec3(rolled,n.z);
}else if(tag==103u && frame.play.z>0. && p.x*frame.ball.x>0.){
    let d=distance(p.yz,frame.ball.yz);
    let t=2.5-frame.play.z;
    let border=smoothstep(0.,.52,min(3.-abs(p.z),min(p.y,2.5-p.y)));
    p.x+=sign(p.x)*border*exp(-d*d*.67-t*2.4)*(.91+.38*sin(20.*t-d*5.));
```

A smooth border factor anchors the edges of the net. The exponential term drops with squared distance and elapsed time. After half a second the time factor alone is about 0.30. The sine varies with distance, creating the appearance of a spreading ripple. No individual strand velocities need storage.

`Stadium.wgsl:185–193`

```wgsl
let day=textureSampleLevel(daylight,linearSampler,uv,0.).rgb;
let night=textureSampleLevel(floodlit,linearSampler,uv,0.).rgb;
var scene=mix(day,night,dark);
if(frame.play.z>0.){
    var glow=vec3(0.);
    for(var i=0;i<8;i++){
        let angle=f32(i)*.785398;
        let tap=uv+vec2(cos(angle),sin(angle))*.006;
        glow+=mix(textureSampleLevel(daylight,linearSampler,tap,0.).rgb,textureSampleLevel(floodlit,linearSampler,tap,0.).rgb,dark);
```

Eight additional samples around a circle soften the park textures during a goal. Both lighting variants participate. This extra work affects the background pass. The player faces and interface use separate drawing paths. A device benchmark should include the celebration.

`View.luau:112–120`

```luau
if g.flash>0 or g.goal>0 then
    local pos=if g.goal>0 then ball else world(g.burstX,g.burstZ,if g.power then 2 else .4)
    local t=if g.goal>0 then 1-(g.goal/2.5) else 1-g.flash/(if g.power then .58 else .27)
    for j=1,28 do
        local a=j*2.399
        local radius=(if g.goal>0 then 650 elseif g.power then 238 else 93)*(j%5+4)/8
        local dir=V(cos(a)*1.35,sin(a))
        line(pos+dir*(radius*t),pos+dir*(radius*(.32+t*.68)),(1-t)*8+.2,({gold,cream,0xff29ffce})[j%3+1])
    end
```

The script draws 28 rays. Their angles advance by 2.399 radians. The inner radius approaches the outer radius as line widths shrink. Their gap is 0.32 times the radius times the remaining fraction. Reset can remove the effect before a zero gap is drawn. The center comes from the projected ball during a goal. Keeping the center in world space until projection anchors the effect while the camera moves.

## Add actual slow motion in a port

**Key insight.** The local variable named replay chooses a camera target. The remake freezes match action and continues presentation. It stores no sequence of past player positions. The replay prompt at full time starts a fresh match.

`View.luau:142–147`

```luau
if g.goal>0 or g.time<=0 then
    local title=if g.goal>0 then 'GOAL!' elseif g.red==g.blue then 'DRAW' elseif g.red>g.blue then 'YOU WIN' else 'TIDE WINS'
    label(640,158,title,107,ink)
    label(637,150,title,107,gold)
    if g.goal<=0 then label(640,206,'ENTER  /  TAP TO REPLAY',24,cream) end
elseif not g.playing then
```

The separate Replay.luau test exports six match poses and three street poses for an independent renderer. Each MATCH_FRAME line carries a label, a chunk index and 76 bytes written as hexadecimal digits. Join chunks zero through three by label. The resulting 304 bytes reproduce the shader inputs for one instant. The test drives and turns before shooting. Its timestamps therefore differ from the kickoff example.

`Replay.luau:9–18`

```luau
local function pose(label:string)
    local data=buffer.create(304)
    Field.pack(g,data)
    for row=0,3 do
        local hex=''
        for i=row*76,row*76+75 do
            hex..=string.format('%02x',buffer.readu8(data,i))
        end
        print('MATCH_FRAME '..label..' '..row..' '..hex)
    end
```

## Lab — diagnose a missing camera cut

Run the following Python 3 experiment from the project root. The command extracts three snapshots from the remake tests. The first column after the label reads byte 40. The second deliberately reads the adjacent channel at byte 44. The third reads player 4's cheer. The little-endian format matches this capture.

`Field.luau:63–65`

```luau
row(0,g.cam,g.depth,g.zoom,g.dark)
row(1,g.x,g.h,g.z,g.flash)
row(2,g.clock,g.active-1,g.goal,g.wind)
```

```sh
python3 - <<'PY'
import subprocess, struct, re
raw = subprocess.check_output(["rive", ".", "--test"],
                              stderr=subprocess.STDOUT, text=True)
for label in ["strike", "net", "celebrate"]:
    chunks = dict(re.findall(r"MATCH_FRAME "+label+r" (\d) ([0-9a-f]+)", raw))
    data = bytes.fromhex("".join(chunks[str(i)] for i in range(4)))
    assert len(data) == 304
    def read(offset):
        return round(struct.unpack_from("<f", data, offset)[0], 3)
    print(label, read(40), read(44), read(228))
PY
```

| Pose | Goal timer | Preparation timer | Cheer |
|---|---:|---:|---:|
| strike | 0 | 0.020 | 0 |
| net | 2.187 | 0 | 0.384 |
| celebrate | 1.187 | 0 | 0.997 |

The first two timers occupy the third and fourth numbers of row 2. Row 14 holds player 4 actions because 4 + 10 = 14. Its second number begins at 14 × 16 + 4 = 228. A camera reading the fourth number instead of the third never sees a value above 1.86. Restore offset 40. The middle pose should select the ball and the last pose the scorer. This checks data and selection criteria without drawing.

## Keep a history for a future replay

A future port could save a circular history of the 304 bytes packed for each draw. Store one snapshot per simulation tick. At 60 ticks per second, three seconds need 180 records or 54,720 bytes before metadata. Reuse the oldest slot on every write. Freeze the history at the goal.

Read the final second at half speed over two real seconds. At elapsed time 0.25 seconds the playhead has advanced 7.5 samples. Blend positions halfway between samples seven and eight. Keep player indexes discrete. Recompute the camera for the new angle. Record extra data for the score, impact origin and interface. The rows contain the current ball position but omit the earlier kick origin, scores and interface state.

Keep scoring in the live simulation. Give each goal a unique match and tick identifier. A replay reader should never award points when it crosses the same event again. Resume from the saved restart after playback. Test this by playing one history twice and comparing scores.

Continue with [the verification chapter](25-testing.md) or [the native port](20-port.md).

