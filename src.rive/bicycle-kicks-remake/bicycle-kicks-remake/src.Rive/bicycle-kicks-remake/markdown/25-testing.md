# Verify gameplay before you trust the picture

The remake can test possession, motion and mesh data without a graphics device. These tests answer specific questions. They leave keyboard focus, image quality and real frame time for separate checks. This distinction matters when the host can build Rive files but cannot draw a window.

Run the commands below from the project root. Check [the simulation](21-simulation.md) for match variables and [the shader study](03-shaders.md) for the original export.

## Ask one question at a time

Imagine the ball passes to the correct teammate but the arrows still move the old player. A screenshot of the catch looks right. A test of the ball holder passes. The second question catches the mistake. Which player do the arrows control?

Read `expect(g.active).is(2)` as “I expect the number of the player I control to equal two.” An assertion is a question with a required answer. A test case sets up a situation, performs an action and makes one or more assertions. A passing case establishes the answers only at the moments it checks.

## Identify the project under test

The root and `offline/` have separate scenes. The root configuration excludes the second project. It also excludes the diagnostic art and documentation. Generated files belong under `build/`.

`rive.yaml:1–8`

```yaml
name: bicycle-kicks-remake
exclude:
  - design
  - src.Rive
  - offline
logs:
  file: build/rive.log
  problems: build/problems.log
```

Use the installed Rive command line to compile, inspect and test in separate steps. The commands below match `rive --help` in version 1.16.0.

```sh
rive --version
rive . --verify
rive inspect . --summary
rive . --test
rive offline --verify
rive inspect offline --summary
rive offline --test
```

A clean verification checks compilation and loading. Inspection reports the resolved object tree. Expect the root to contain a Sunbreak Park artboard with a scripted drawable, focus data and a focus action. The offline artboard is named Offline. In the test command, exit code 1 indicates a build error. A failed case gives exit code 6. Keep the first diagnostic from each failed run.

The offline tests check the viewport transform and the embedded file. In an 800 by 600 window the game covers 800 by 450 units. Each vertical margin takes 75 units. In a 960 by 360 window the margins move to the sides and each takes 160 units. The second test checks the existence and length of a binary object. A binary object stores bytes without interpreting them as text.

`offline/Check.as:1–25`

```typescript
import { Tests } from "rive/test";
import { Player } from "./Player";
import { Vector } from "rive/vector";
export class Check extends Tests {
    override run(): void {
        test("fit and map through horizontal and vertical margins", (expect) => {
            let player = new Player();
            player.fit(800,600);
            expect.that(player.top).is(75);
            let p = player.localPoint(Vector.xy(400,300));
            expect.that(p.x).is(640);
            expect.that(p.y).is(360);
            player.fit(960,360);
            expect.that(player.left).is(160);
            let corner = player.localPoint(Vector.xy(800,360));
            expect.that(corner.x).is(1280);
            expect.that(corner.y).is(720);
        });
        test("local game embedded", (expect) => {
            let data = this.blob("game");
            expect.that(data != null).is(true);
            if (data != null) expect.that(data.byteLength).is(10031746);
        });
    }
}
```

A different file can have the same size. Compare the original file's digest against its filename if the identity matters. The following comparison uses the Secure Hash Algorithm with a 256-bit result. A matching name confirms consistency with the local name. It does not establish authorship.

```sh
shasum -a 256 81*.riv
ls -l offline/game.bin
```

The intended filename begins with `81d175dc`. The link must still point to the full game. An embedded file test cannot establish that the inner scene accepts input. For the loading path, see [the runtime host](02-runtime.md).

```mermaid
flowchart TD
    A[Choose remake or offline project] --> B[Verify compilation]
    B --> C[Inspect artboards and assets]
    C --> D{Which test suite?}
    D -->|Remake| E[Run match and geometry checks]
    D -->|Offline| F[Check pointer fitting and embedded byte count]
    E --> G[Use a graphics device for live checks]
    F --> G
    G --> H[Verify input and inspect frames]
```

## Read a test as a reproducible experiment

The test factory imports the same modules that the running scene uses. The test runner supplies a `Tester` object. Each case receives an expectation function. A new match isolates the case from previous scores, keys and positions.

`Checks.luau:1–5`

```luau
local Field=require('Field')
local M=require('Match')
local View=require('View')
return function(): Tests
    return function(test: Tester)
```

Start with a pass at (880, 650). The action must change both possession and control. An assertion about ownership alone could miss the case where arrows still steer the passer.

`Checks.luau:177–183`

```luau
test.case('pass changes control',function(expect)
    local g=M.new()
    M.press(g,880,650)
    M.advance(g,.4)
    expect(g.owner).is(2)
    expect(g.active).is(2)
end)
```

Use the dribbling cases to reproduce control complaints. The case named `no instant tackle and no opponent mirroring` holds right for 0.65 seconds. Opponent 8 must stay beyond x = 4 while player 4 passes x = 1.4. Release right and go down. Half a second later the ball must lead the opponent by more than one depth unit. This rules out exact mirroring during that interval.

The held press case starts on the other side's kickoff. Holding S for 1.25 seconds must give player 4 the ball. Releasing S and moving down for 0.45 seconds must retain possession. Compare a failure here with the separate burst and stop test. That case checks position equality after release.

`Checks.luau:83–97`

```luau
test.case('burst evades a committed tackle',function(expect)
    local g=M.new()
    M.key(g,262,true)
    for _=1,150 do
        M.advance(g,1/60)
        if g.warn>0 then break end
    end
    expect(g.warn).greaterThan(0)
    M.key(g,264,true)
    M.key(g,32,true)
    M.advance(g,.6)
    expect(g.owner).is(4)
    expect(g.z).greaterThan(2)
    expect(g.recover).greaterThan(0)
end)
```

The evade case waits up to 150 steps for the first warning. The maximum wait is 2.5 seconds. It adds down while right remains held. Space activates the burst. The case proves a warning appeared, the ball moved sideways and recovery started. The stationary test checks the opposite outcome. Player 4 still holds possession at 1.1 seconds. An opponent owns it by 3.3 seconds.

`Checks.luau:106–115`

```luau
test.case('hold D then release a shot',function(expect)
    local g=M.new()
    M.key(g,68,true)
    M.advance(g,.45)
    expect(g.charge).greaterThan(.4)
    expect(g.owner).is(4)
    M.key(g,68,false)
    expect(g.owner).is(0)
    expect(g.dx).greaterThan(12)
end)
```

The shot test checks a partial charge and a forward launch. The suite lacks a dedicated automatic release check. Hold D without releasing it, advance just over one second and check that charging stopped and a shot is in flight. The loft test checks height above three at 0.26 seconds and player 2 receiving at 0.56 seconds. The through pass checks whether the runner comes within 0.15 units of the target along x. Add a depth assertion if adapting these tests to crossing passes.

`Checks.luau:184–193`

```luau
test.case('bicycle, goal and opposing kickoff',function(expect)
    local g=M.new()
    M.press(g,1180,650)
    M.advance(g,.5)
    expect(g.h).greaterThan(2)
    M.advance(g,.8)
    expect(g.red).is(1)
    M.advance(g,2.5)
    expect(g.owner).is(8)
end)
```

These advances sample 0.5, 1.3 and 3.8 seconds from the same kick. Check height, score and the opposing restart in that order. The final lighting test also verifies the clock. A second of darkness passes before kickoff without consuming match time. Advancing 120 seconds after kickoff exhausts the clock. A pitch tap returns it to 90.

## Separate the menu and field tests

The live game starts at the street. M.new alone puts the test at kickoff. The street test calls M.menu explicitly. At 13 seconds the street clock wraps to one. The packed horizontal camera value therefore equals 10 − 1.6 × 1 = 8.4. Night stays selected when leaving and returning. The practice case verifies untimed play and restart with player 4.

`Checks.luau:17–38`

```luau
test.case('street tracks in space and starts on a clean kickoff',function(expect)
    local g=M.new()
    M.menu(g)
    M.key(g,78,true)
    M.advance(g,13)
    local data=buffer.create(304)
    Field.pack(g,data)
    expect(math.abs(buffer.readf32(data,0)-8.4)).lessThan(.001)
    expect(buffer.readf32(data,12)).greaterThan(.99)
    expect(g.time).is(90)
    M.key(g,257,true)
    expect(g.intro).is(false)
    expect(g.practice).is(false)
    M.key(g,262,true)
    M.advance(g,.5)
    M.key(g,256,true)
    expect(g.intro).is(true)
    M.press(g,490,642)
    expect(g.owner).is(4)
    expect(g.time).is(90)
    expect(g.night).is(true)
end)
```

The last four specialized checks before the full-time case cover [resized taps and projected pitch positions](22-controls.md), [audio events](24a-sound.md) and stride decay. Holding right after hitting the fence should never generate new steps. The test saves both the sound count and phase. A silent callback could hide a gait defect if the test checked only the count.

`Checks.luau:277–288`

```luau
    M.key(g,264,false)
    M.advance(g,1/60)
    expect(p.stride).greaterThan(.5)
    M.advance(g,.5)
    expect(p.stride).is(0)
    M.key(g,262,true)
    M.advance(g,4)
    local count,phase=steps,p.run
    M.advance(g,1)
    expect(steps).is(count)
    expect(p.run).is(phase)
end)
```

## Prove that each triangle addresses a vertex

Draw four dots on a page and number them 0, 1, 2 and 3. Join 0, 1 and 2 to form one triangle. Join 2, 1 and 3 to make another. You used six numbers to refer to four dots. A request for dot 4 is already outside the list. Starting the count at zero explains the strict upper limit.

A vertex describes one point and its attributes. Three indexes refer to the corners of a triangle. A corrupt index can select an unrelated record or cause a device validation error.

`Checks.luau:116–126`

```luau
test.case('mesh buffers and index bounds',function(expect)
    for _,pair in ipairs({{'Kids','Faces'},{'Ground','Objects'},{'Kids','Walk'},{'Street','Blocks'}}) do
        local vb=assert(test.blob(pair[1]))
        local ib=assert(test.blob(pair[2]))
        expect(vb.size%48).is(0)
        expect(ib.size%6).is(0)
        local b=ib.data
        local high=0
        for offset=0,ib.size-2,2 do high=math.max(high,buffer.readu16(b,offset)) end
        expect(high).lessThan(vb.size/48)
    end
```

The four file pairs use the same layout. The vertex stride is 48 bytes. Each index is an unsigned 16-bit value, so each full triangle needs six bytes. The loop visits offsets 0, 2, 4 and so on. The highest number must be less than the number of vertices. Index zero selects the first vertex.

`Field.luau:31–35`

```luau
vertexLayout={{stride=48,attributes={
    {format='float32x4',slot=0,offset=0},
    {format='float32x4',slot=1,offset=16},
    {format='float32x4',slot=2,offset=32},
}}},
```

| Pair | Vertex bytes | Vertex count | Index bytes | Triangle count |
|---|---:|---:|---:|---:|
| Kids and Faces | 1,290,768 | 26,891 | 246,120 | 41,020 |
| Kids and Walk | 1,290,768 | 26,891 | 283,464 | 47,244 |
| Street and Blocks | 2,464,032 | 51,334 | 259,206 | 43,201 |
| Ground and Objects | 2,010,048 | 41,876 | 95,628 | 15,938 |

Divide the byte sizes from `assets/` by the record sizes to verify the table. The Kids count includes records that the filtered index buffer never uses. The source game and the rebuilt mesh therefore need separate triangle counts. A valid index can still point to a malformed position. Inspect the rendered geometry as a second check.

## Lab — inject an invalid index without editing a mesh

If a mesh has 26,891 records, the final valid index is 26,890. Predict which check rejects an extra reference to 26,891. Run this read-only Python 3 experiment from the project root. It models the corrupt maximum in memory.

```sh
python3 - <<'PY'
from pathlib import Path
from struct import iter_unpack
for v, i in [("Kids","Faces"), ("Kids","Walk"),
             ("Ground","Objects"), ("Street","Blocks")]:
    n, rem = divmod(Path("assets", v+".bin").stat().st_size, 48)
    data = Path("assets", i+".bin").read_bytes()
    assert not rem and len(data)%6 == 0
    high = max(index for index, in iter_unpack("<H", data))
    print(i, n, len(data)//6, high, high<n, max(high, n)<n)
    assert high<n
PY
```

Expect high values of 23,552, 26,890, 41,875 and 51,333 in that order. Every row ends in True then False. The second comparison adds a reference exactly equal to the count. Changing the strict comparison to allow equality would accept a read beginning just beyond the buffer. Restore the strict comparison. If the original data fails, confirm the pairing before rebuilding anything. Faces and Walk share the same vertex buffer but select different triangles.

This experiment checks the remake's filtered data. The original export has its own mesh ranges. A correct count here cannot establish that the export uses the same selection.

## Know what the geometry test omits

The test supplies a stand-in for the renderer. This object counts path calls and visits every coordinate. A point with magnitude 10,000 or more on either axis fails the assertion. A value that is not a number also fails the strict comparisons.

`Checks.luau:153–163`

```luau
local g=M.new()
local count=0
local sink:any={save=function() end,restore=function() end,transform=function() end,drawPath=function(_:any,p:Path,_paint:Paint)
    count+=1
    for j=1,#p do
        local cmd=p[j]
        for i=1,#cmd do
            assert(math.abs(cmd[i].x)<10000 and math.abs(cmd[i].y)<10000)
        end
    end
end}
```

The test does not initialize the normal drawing context. With no field resources, the three-dimensional pass returns immediately. With no font, the label function also returns immediately.

`Field.luau:78–83`

```luau
function F.draw(g:any,r:Renderer)
    local f=g.field
    if not f then return end
    local pipeline=if g.intro then f.avenue else f.pipeline
    if f.current~=pipeline then
        if f.day.width==0 or f.night.width==0 then return end
```

`View.luau:35–39`

```luau
local function label(x:number,y:number,s:string,n:number,c:number,maxWidth:number?)
    if not g.font then return end
    local t=Text.new()
    t.sizing='autoWidth'
    t.origin='baseline'
```

The remaining path operations include the player marker, score cards and impact lines. The test samples four successive intervals after the first draw. It packs the match data without submitting a graphics command.

`Checks.luau:164–176`

```luau
    View.draw(g,sink)
    M.key(g,78,true)
    M.key(g,66,true)
    for _,dt in ipairs({.45,.35,.55,1}) do
        M.advance(g,dt)
        local data=buffer.create(304)
        Field.pack(g,data)
        expect(buffer.readf32(data,36)).is(g.active-1)
        expect(math.abs(buffer.readf32(data,20)-g.h)).lessThan(.001)
        View.draw(g,sink)
    end
    expect(count).greaterThan(110)
end)
```

The intervals sum to 2.35 seconds. The path count includes the initial draw at time zero. The four buffer comparisons begin after the first 0.45 seconds. A fresh buffer holds 19 rows of four 32-bit floating-point numbers. Each row uses 16 bytes. Row 1 begins at byte 16. The second value there is the ball height at byte 20. Row 2 begins at byte 32. The second value there is the zero-based active index at byte 36.

`Field.luau:51–65`

```luau
function F.pack(g:any,data:buffer)
    local function row(i:number,x:number,y:number,z:number,w:number)
        buffer.writef32(data,i*16,x)
        buffer.writef32(data,i*16+4,y)
        buffer.writef32(data,i*16+8,z)
        buffer.writef32(data,i*16+12,w)
    end
    if g.intro then
        row(0,10-1.6*g.clock,0,0,g.dark)
        row(2,g.clock,0,0,0)
        return
    end
    row(0,g.cam,g.depth,g.zoom,g.dark)
    row(1,g.x,g.h,g.z,g.flash)
    row(2,g.clock,g.active-1,g.goal,g.wind)
```

An integer player index in this range survives conversion to a 32-bit float exactly. Height can lose precision. The test permits an absolute difference below 0.001. Coordinate checks can catch unstable projection without confirming that the player texture is present.

```mermaid
flowchart LR
    A[Create match without drawing context] --> J[Draw initial pose and check paths]
    J --> K[Select night and start bicycle kick]
    K --> B[Advance by next interval]
    B --> C[Pack 304 bytes]
    C --> D[Compare height and active index]
    D --> E[Call View.draw with test renderer]
    E --> F[Skip absent field and fonts]
    F --> G[Count paths and check coordinates]
    G --> H{More intervals?}
    H -->|Yes| B
    H -->|No| I[Check more than 110 calls across five draws]
```

**Key insight.** The most useful test result can be an exact boundary. These checks verify the numbers sent toward the graphics device. They cannot verify how a driver interprets those numbers.

## Capture the branches that require graphics

On a graphics-capable host, use the command stream described by `rive --help`. The following example uses one process for a sequence. Each advance adds time to the same match. A plain integer counts frames at 60 frames per second. The suffix `s` means seconds.

```sh
mkdir -p build
rive . --commands <<'END'
advance 1
screenshot build/start.png
key enter
key n
advance 1s
screenshot build/night.png
key b
advance 30
screenshot build/wind.png
advance 48
screenshot build/impact.png
advance 72
screenshot build/scorer.png
quit
END
```

Treat this as a capture plan. A supported build reports each accepted command with `ok`. Inspect each error before trusting later samples. A command that did not enter the game can leave every image at kickoff. Check the timer, selection marker, ball height, goal count and scorer hand position.

Run `rive . --bench=300 --gpu-times` on that same host for timing. Separate time spent advancing the simulation from drawing time. A draw that takes 18 milliseconds already exceeds the 16.67 millisecond budget for 60 frames each second. Measure during gameplay as well as kickoff. A stationary test cannot represent a goal sequence.

On the development host, the graphics process reported no visible Metal device. A later run with unrestricted access rendered both scenes on the Apple M5. Compare [the two captures](26-measure.md). A separately rendered shader image verifies a different boundary. It omits the live Rive clock, keyboard, text objects and overlay paths.

## Choose the next check

See [the measurements](26-measure.md) for timing evidence. Use [the overview](00-overview.md) to move between projects. Follow [the control path](22-controls.md) for a missing press. Follow [the goal sequence](24-replay.md) for a camera or timing failure.

