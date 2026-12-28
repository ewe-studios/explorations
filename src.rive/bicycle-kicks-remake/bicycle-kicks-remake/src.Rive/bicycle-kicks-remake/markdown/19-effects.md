# Move the sideline camera and stage a goal

Watch the studs of a running player. They need to stay against the grass while the camera tracks the ball. Now look at the selection arrow. The overlay projects a point 2.6 units above the player's ground position. It can bob independently of the animated head. See `View.luau:101–104`. Finally watch the distant park. It moves more slowly than the grass. All three effects depend on one coordinate system.

[Lighting and depth](18-lighting.md) covers the surfaces you see. Here we derive the motion in the remake. [The native port](20-port.md) uses the same equations to keep input and graphics together. These are inspectable design decisions in the remake. They do not establish how the original author implemented the camera.

## Try moving your head

Hold one thumb close and the other at arm’s length. Close one eye and move your head sideways. The closer thumb appears to move farther across the room. That difference is parallax. In the game the player is the near thumb. The tree in the painting is the far thumb.

Now point at the player's shoe on screen. A screen address needs two numbers, across and down. A shoe in the park needs three, across, height and depth. Projection turns the three numbers into two. Many objects can share the same screen address. A tap can recover a unique spot only after you decide which surface the player intended.

## Follow a point through the camera

World coordinates describe a point on the field. Positive x goes right, positive y goes up and positive z comes toward the viewer. The camera has a horizontal position, depth and zoom. The last component in its data controls lighting. See `Field.luau:63–65`.

```luau
row(0,g.cam,g.depth,g.zoom,g.dark)
row(1,g.x,g.h,g.z,g.flash)
row(2,g.clock,g.active-1,g.goal,g.wind)
```

Notice the ball order. Its height belongs in the second slot. The second slot of the camera has a different meaning. Transposing these two fields makes a jump look like a run toward the sideline.

`Stadium.wgsl:23–28` projects a point into clip coordinates. Clip coordinates carry a fourth number called w. The graphics processor divides the other three numbers by w to get normalized coordinates.

```wgsl
fn project(p:vec3<f32>) -> vec4<f32> {
    let cam=frame.camera;
    let z=p.z-cam.y;
    let w=1.-z/38.;
    return vec4((p.x-cam.x)*60.*cam.z/640.,(p.y*60.-z*19.)*cam.z/360.-55.*w/360.,w-.08,w);
}
```

Read `*` as multiplication and `/` as division. A trailing dot in `38.` denotes the number 38 in floating-point form. The four numbers in `vec4` travel together. The last is a divisor. When it shrinks from one to one half, dividing by it doubles an offset.

Let d mean the point's depth relative to the camera. Divide through by `w = 1 − d/38`. For a 1280 by 720 image, multiply normalized x by 640 and add 640. Subtract normalized y times 360 from 360 because image rows count down. The vertical offset becomes 55 pixels after division. This puts the reference point at row 415.

The overlay implements the result directly in `View.luau:50–56`.

```luau
local function scale(z:number):number
    return g.zoom/(1-(z-g.depth)/38)
end
local function world(x:number,z:number,h:number?):Vector
    local s=scale(z)
    return V(640+(x-g.cam)*60*s,415+((z-g.depth)*19-(h or 0)*60)*s)
end
```

Set camera position and depth to zero. Set zoom to one. A shoe at x = 2 and z = 5 has scale 38/33. Its screen position is approximately (778.18, 524.39). A point one unit above it appears at row 455.30. The two points share a horizontal position. Raise zoom to two. Their separation doubles around the reference point.

**Key insight.** The overlay needs the same perspective division as the player. Scaling the whole overlay around screen center would use row 360 and drift during close-ups.

```mermaid
flowchart LR
    W[Player in world units] --> S[Shader clip coordinates]
    W --> L[Luau point projection]
    C[Camera snapshot] --> S
    C --> L
    S --> D[Divide by w]
    D --> P[Viewport in pixels]
    L --> P
    T[Pointer in window] --> U[Undo viewport scale and margins]
    U --> V{Playable press?}
    V -->|Yes| I[Invert on ground plane]
    V -->|No| O[Control or ignored press]
    C --> I
    I --> M[Movement target]
```

## Invert the field for a touch

A pixel could represent many heights. Pick the ground by setting height to zero. Write `v = (pixelY − 415)/zoom`. Then `v = 19d/(1 − d/38)`. Multiply out and collect the terms containing d. The answer is `d = v/(19 + v/38)`.

`Match.luau:122–125` protects the denominator and clamps targets to playable bounds.

```luau
local v=(y-415)/g.zoom
local z=v/math.max(1,19+v/38)
g.targetZ=clamp(z+g.depth,-8.7,8.7)
g.targetX=clamp(g.cam+(x-640)*(1-z/38)/(60*g.zoom),-15.4,15.4)
```

The grass shader uses the inverse too. See `Stadium.wgsl:177–179`.

```wgsl
let row=(pixel.y-415.)/cam.z;
let z=row/max(1.,19.+row/38.);
let ground=vec2(cam.x+(pixel.x-640.)*(1.-z/38.)/(60.*cam.z),cam.y+z);
```

Both calculations use one as the minimum denominator. Both formulas give the same unbounded ground point for the shoe example. Test this by projecting a grid of playable points and recovering their positions. Compare before clamping. Exclude any control regions where a press triggers an action.

## Give the distant park its own motion

Parallax means the apparent motion of objects changes with distance. Track one nearby post and one painted tree. Move the camera right by one unit at normal zoom. A post at relative depth five moves left about 69.09 pixels. A post at zero depth moves left 60 pixels.

The tree uses texture coordinates called u and v. A coordinate of zero selects an edge and one selects the opposite edge. See `Stadium.wgsl:180–184`.

```wgsl
        let horizon=415.-(11.+cam.y)*19.*cam.z/(1.+(11.+cam.y)/38.);
        // Keep the painted figures behind the touchline as the camera closes in.
        let distantZoom=1.+.34*(cam.z-1.);
        let u=.5+(pixel.x-640.)/(1224.*distantZoom)+cam.x*.006;
        let uv=vec2(1.-abs(1.-abs(u)),.885+(pixel.y-horizon)/(408.*distantZoom));
```

Hold u constant to track the same tree. Solve for the horizontal pixel change. The tree moves left by `1224 × .006 = 7.344` pixels. This slower motion suggests distance using one flat painting. A side view of the tree would require extra artwork or geometry.

The variable `horizon` projects the back edge at world z = −11. At neutral settings this is approximately row 253. That row samples vertical coordinate .885. The shader blends the two layers through a 19 pixel strip in `Stadium.wgsl:197`.

```wgsl
return vec4(mix(scene,turf(ground),smoothstep(horizon-7.,horizon+12.,pixel.y)),1.);
```

For a new painting, first place the base of the trees near that texture row. Pan to both nets. Look for repeated edge colors where coordinates exceed the picture. Extend the artwork or reduce the pan factor if the edges smear.

### Why a spectator can look taller than a striker

A painted person has a size inside the picture. A modeled person has a height in the world. A single slider cannot keep them consistent when the camera changes distance. For a hypothetical comparison, suppose the painting occupies 516 pixels vertically at normal zoom. Suppose a two-unit player occupies 108 pixels at center. Compare a painted figure that occupies one sixth of the painting. It would reach 86 pixels, almost as tall as the nearer player.

The current projection makes that example 68 pixels tall and the player 120 pixels tall. At double zoom, the player grows to 240 pixels. The distant layer grows by a factor of 1.34. The painted figure reaches about 91 pixels. A camera moving toward the players changes the apparent size of near objects faster. A pure optical lens zoom would enlarge both equally. This choice imitates a camera move. It does not recover depth inside the painting.

![Revised spacing between the foreground players and the people beyond the field](../media/day.png)

Check the ends of the picture too. At kickoff the horizontal texture coordinate spans approximately −0.023 to 1.023. A clamped sampler would stretch a thin edge into a stripe. The absolute values fold the excess back toward the center. The compromise is a reflected sliver of scenery. A recognizable figure at the seam can appear twice. Use a wider painting or actual background geometry if the seam reaches a face.

Predict a failure before changing code. Double only the horizontal camera coefficient from .006 to .012. A tree will slide 14.688 pixels per unit. The pitch markings and the selected player will still agree. If the ring slips beneath the player, check the ground inverse and the world projection first. A texture coordinate in the sky cannot move the ring.

## Change focus without a cut

Each update moves a fraction of the remaining distance. See `Match.luau:321–326`.

```luau
local replay=g.goal>1.86
local focus=if g.goal>0 and not replay then g.players[g.last] else g
local tracking=if g.goal>0 then 1 else .82
g.cam+=(focus.x*tracking-g.cam)*dt*(if g.goal>0 then 14 else 7)
g.depth+=(focus.z*(if g.goal>0 then 1 else .55)-g.depth)*dt*7
g.zoom+=((if replay then 2.2 elseif g.goal>0 then 1.75 elseif g.wind>0 then 1.3 else 1)-g.zoom)*dt*6
```

At sixty updates per second ordinary horizontal motion closes 7/60 of the gap each step. For a stationary target, about 29 percent of the gap remains after ten steps. A goal doubles the horizontal response rate. `Match.luau:413–419` limits each step to 1/60 second. A single unsplit half-second step would overshoot badly. The game splits that interval. During a shot the camera uses the previous ball position because the flight update at lines 360–363 runs later.

```mermaid
stateDiagram-v2
    [*] --> Track
    Track --> Windup: Begin special kick
    Windup --> Track: Release ball
    Track --> Net: Shot scores
    Net --> Scorer: Step starts at or below 1.86
    Scorer --> Track: Reset at zero
```

`Match.luau:372–379` starts the countdown at 2.5 seconds. At the start of a step, a countdown above 1.86 targets the ball with zoom 2.2. This lasts about 0.64 seconds. A step can cross the boundary before the next camera check. The remainder tracks the scorer with zoom 1.75. The name `replay` denotes a camera phase. The code retains the scoring state and returns early from normal play in `Match.luau:327–334`.

```luau
if g.goal>0 then
    g.goal-=dt
    if g.goal<=0 then
        M.reset(g,if g.practice then 1 else -g.players[g.last].d)
        g.cam,g.depth,g.zoom=0,0,1
    end
    return
end
```

The early return ends the rules update. Animation continues. `Match.luau:413–419` calls `animate` after the rules step, even during a goal. Lines 391–399 turn players toward the scorer unless they are kicking. The scorer turns toward 1.19 radians when free. Shot and recovery timers continue to decrease. `Field.luau:71` gives the scorer a sine curve over the celebration interval.

```luau
local cheer=if i==g.last and g.goal>0 then math.sin((2.5-g.goal)*math.pi/2.5) else 0
```

The curve reaches one halfway through the interval. Squaring it in the vertical movement at `Stadium.wgsl:45` narrows the jump around its peak. The motion starts gently because both the height and its initial rate of change are zero for that term. A frozen ball and a jumping child are compatible observations.

### Test the clocks separately

Try the following exercise with a recorded goal. Step through frames in order and print the match clock, goal countdown and cheer value. The match clock here means the remaining play time, `g.time`. The continuous clock `g.clock` advances even while scoring suspends the rules. The packed bytes contain the latter. A port that uses the remaining play time for all effects would freeze them just when the camera closes in.

For true slow motion, record recent world snapshots in a circular array. Read them with a slower clock, interpolating positions between neighboring samples. Keep camera easing on real elapsed time. Suppress event delivery during playback to prevent a second score.

For example, record the last three seconds at 60 samples per second. Holding only the 304-byte shader rows uses 54,720 bytes. At quarter speed a real second advances 15 sample intervals. Keep a fractional sample index. Blend continuous positions with the fractional part. Hold discrete fields such as the selected player at the earlier value until the next boundary. For heading angles, wrap the difference with `atan2(sin(delta), cos(delta))` as `Match.luau:397` does. Otherwise a change from 179 to −179 degrees can send a player through a full turn.

A buffer of shader rows suffices to play the moving geometry. It omits score, possession rules, pointer capture and the overlay's complete burst state. Store those separately if the replay must reproduce the interface. At a kickoff reset, switch directly to the next state. Interpolating across that discontinuity makes every player race back through the center of the field.

## Check where the ball should appear

The six match snapshots in `design/frames` let you test camera behavior without running a display. The Rive test drives the final sequence in `Replay.luau:29–37`.

```luau
M.key(g,78,true)
M.key(g,66,true)
M.advance(g,.68)
pose('strike')
M.advance(g,.63)
expect(g.red).is(1)
pose('net')
M.advance(g,1)
pose('celebrate')
```

Run this calculation from the project root. It reads eight numbers from each snapshot. Each number takes four bytes. The first four describe the camera. The next four describe the ball and flash.

```python
from pathlib import Path
from struct import unpack_from

for name in ("day", "drive", "cut", "strike", "net", "celebrate"):
    data = Path(f"design/frames/{name}.bin").read_bytes()
    cam, depth, zoom, dark, x, y, z, flash = unpack_from("<8f", data)
    d = z - depth
    scale = zoom / (1 - d / 38)
    print(name, round(640 + (x-cam)*60*scale, 2),
          round(415 + (d*19-y*60)*scale, 2))
```

| Snapshot | Ball center x | Ball center y |
| --- | ---: | ---: |
| day | 640.00 | 401.80 |
| drive | 710.95 | 401.65 |
| cut | 767.94 | 438.52 |
| strike | 732.60 | 257.30 |
| net | 645.34 | 380.56 |
| celebrate | 1600.99 | 252.47 |

The first row is a useful check on the height convention. The ball rests .22 world units above the ground. At normal zoom this raises its center by 13.2 pixels. Subtract that amount from row 415 to obtain row 401.80.

The net and celebration snapshots have the same ball position. Its x coordinate remains 16.1 in the world. Watch what changes in the first row of each snapshot. The horizontal camera position moves from about 16.06 to 5.83 as attention shifts to the scorer. The ball center leaves the image through the right edge. That is an expected result of the new framing.

These values predict projected centers, independent of shading and occlusion. Compare them against a debug cross drawn at the projected center before comparing the visible edges of a spinning ball. If every point misses by 55 pixels vertically, check the reference row. If the error grows with distance, check the perspective division and depth offset.

## Make a frozen result feel alive

The net moves even with gameplay stopped. `Stadium.wgsl:133–137` selects the net on the scoring side. Each vertex measures distance from the ball in the plane of the goal.

```wgsl
}else if(tag==103u && frame.play.z>0. && p.x*frame.ball.x>0.){
    let d=distance(p.yz,frame.ball.yz);
    let t=2.5-frame.play.z;
    let border=smoothstep(0.,.52,min(3.-abs(p.z),min(p.y,2.5-p.y)));
    p.x+=sign(p.x)*border*exp(-d*d*.67-t*2.4)*(.91+.38*sin(20.*t-d*5.));
```

The border factor pins the frame. Increasing distance delays the wave. The exponential term reduces the envelope to roughly nine percent after one second at the impact point. The multiplier stays positive, so the net ripples outward. Sparse triangles can miss the bulge. Add vertices near the opening before increasing displacement.

The painted background softens during goals. See `Stadium.wgsl:190–195`.

```wgsl
for(var i=0;i<8;i++){
    let angle=f32(i)*.785398;
    let tap=uv+vec2(cos(angle),sin(angle))*.006;
    glow+=mix(textureSampleLevel(daylight,linearSampler,tap,0.).rgb,textureSampleLevel(floodlit,linearSampler,tap,0.).rgb,dark);
}
scene=mix(scene,glow*.125,.87);
```

Count two central texture samples and sixteen displaced samples in the source. Eight taps form a circle in texture coordinates. Unequal texture scales make the result elliptical on screen. Compare a prefiltered park image against this effect if goals take longer to draw.

### Separate blur cost from the camera move

A goal changes several variables at once. Comparing a kickoff with a goal confounds the extra texture reads with different projected sizes and visible triangles. Use the same goal snapshot twice in an experimental port. In one pipeline replace only the background blur calculation with its unblurred sample. Keep the goal timer intact so that the net, player pose and camera agree. Warm both pipelines before timing. Check that differences stay in the painted region. A changed shoe position signals a mismatched snapshot.

A useful estimate is `1280 × 720 × 16 = 14,745,600` additional texture sample calls for one invocation per background pixel. That is a source-level estimate. Caches, filtering, helper invocations and compiler optimizations affect the actual cost. If the measured improvement is small, check the cost of the character and shadow instances before reducing image quality.

Finally, `View.luau:115–119` adds radiating lines over the scene.

```luau
for j=1,28 do
    local a=j*2.399
    local radius=(if g.goal>0 then 650 elseif g.power then 238 else 93)*(j%5+4)/8
    local dir=V(cos(a)*1.35,sin(a))
    line(pos+dir*(radius*t),pos+dir*(radius*(.32+t*.68)),(1-t)*8+.2,({gold,cream,0xff29ffce})[j%3+1])
```

Subtract the two endpoint factors. Each line shrinks as `.32 × (1 − t)` while traveling outward. Its width falls from 8.2 to .2 pixels. Stable angles keep the burst coherent across frames. The standalone shader exercise omits these lines. [Build the window and overlay](20-port.md) to reproduce both layers together.
