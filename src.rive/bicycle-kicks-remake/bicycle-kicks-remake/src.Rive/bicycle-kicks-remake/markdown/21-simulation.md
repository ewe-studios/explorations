# Simulate a pass from kickoff to reception

The editable remake keeps one table of match facts. A pass changes those facts even if the screen never draws a frame. Select Quick Match with Enter. Start with the ball at midfield. Press S. After 0.4 seconds, player 2 controls the ball. This chapter derives that result from the code.

The original Bicycle Kicks recording shows passes and a receiver cue. Its compiled file does not establish the rules below. These numbers belong to Sunbreak Park in the project root. The [original scenes](04-scenes.md) and [native port](20-port.md) provide context.

## First try it with four counters

Put four numbered counters on a table. A coin between them is the ball. Give counter 4 the coin, then slide it toward counter 2. Who holds it halfway there? Nobody. That is why this program needs a value for the flying ball as well as the four player numbers.

Read `g.owner` aloud as “the holder in this game.” The dot looks up one item inside the table named `g`. The line `g.owner=i` changes that item. Two equals signs in `g.owner==0` ask a question instead. In Luau, zero still counts as true in a simple condition. Use an explicit comparison to tell flight from possession.

Now move the coin again. Keep a finger on counter 4 until the coin arrives. That finger represents `active`, the player under your control. The coin represents `owner`. On a completed friendly pass both should end at counter 2.

## Separate a frame from a step

A frame is one displayed image. A simulation step is one update to the match. Slow drawing can increase the elapsed time between updates. The remake splits that time into smaller intervals.

In the sibling runtime, `ScriptedDrawable::advanceComponent` can skip inactive or collapsed objects. If the caller omits `AdvanceNested`, the runtime can pass zero seconds. A true result from the script keeps future advances active. Paint dirt tells the renderer that it must update the image.

`../rive-runtime/src/scripted/scripted_drawable.cpp:431–446`

```cpp
m_isAdvanceActive = false;
if (!enums::is_flag_set(flags, AdvanceFlags::AdvanceNested))
{
  elapsedSeconds = 0;
}
bool redraw = m_redrawAfterAdvance;
m_redrawAfterAdvance = false;
auto advanced = scriptAdvance(elapsedSeconds);
if (advanced)
{
  m_isAdvanceActive = true;
}
if (advanced || redraw)
{
  addScriptedDirt(ComponentDirt::Paint);
}
```

The node in the remake always returns true. This keeps the camera and lighting active before kickoff. A paused countdown therefore says little about how much drawing work occurs.

`Park.luau:62–65`

```luau
local function advance(g:any,dt:number):boolean
    M.advance(g,dt)
    return true
end
```

The match uses seconds. A 40 millisecond interval becomes two intervals of approximately 16.67 milliseconds and one of approximately 6.67 milliseconds.

`Match.luau:413–419`

```luau
function M.advance(g:any,dt:number)
    while dt>0 do
        local h=math.min(dt,1/60)
        step(g,h)
        if not g.intro then animate(g,h) end
        dt-=h
    end
```

The local variable `h` here is a time interval. The field `g.h` is the height of the ball. These quantities have different units. Each call consumes the remaining fraction. There is no stored time debt between calls.

```mermaid
flowchart TD
    A[Runtime sends elapsed seconds] --> B[Park calls M.advance]
    B --> C{Any time left?}
    C -->|Yes| D[Use at most one sixtieth of a second]
    D --> E[Run step]
    E --> J{Street scene active?}
    J -->|No| K[Animate each player]
    K --> L[Subtract consumed time]
    J -->|Yes| L
    L --> C
    C -->|No| F[Park returns true]
    F --> G[Runtime marks paint dirty]
```

**Key insight.** A maximum step bounds how far the ball moves between checks. It does not guarantee identical samples at different display rates. Two updates of 0.01 seconds sample different times from a single update of 0.02 seconds.

## Read a match as a set of facts

The node factory creates a fresh table for each instance. The functions attach to the same table as the scores and players. An input event and the next draw therefore see the same object.

`Park.luau:66–72`

```luau
return function(): Node<any>
    local g=M.new()
    g.init,g.advance,g.draw=init,advance,draw
    g.keyboardEvent=key
    g.pointerDown,g.pointerMove,g.pointerUp,g.pointerExit=down,move,up,up
    return g
end
```

The module has six public functions. The live node calls M.menu after loading resources. The tests can skip that call. Selecting a mode rebuilds the formation. The first action starts play.

`Park.luau:58–61`

```luau
    Field.init(g,c)
    M.menu(g)
    return true
end
```

`Match.luau:71–80`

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

M.menu(g) clears held keys, marks the intro active and selects the timed game. The selection helper resets scores and camera. Neither resets the current light. The ordinary kickoff reset also preserves scores and held keys.

 `M.new()` returns the table. `M.reset(g,side)` places the players. `M.press(g,x,y)` accepts artboard coordinates. `M.key(g,k,down)` accepts a numeric key and a Boolean. `M.advance(g,dt)` consumes elapsed seconds. These operations and `M.menu(g)` modify the table without a return value. Pass a table from `M.new()`. The `any` type lets an invalid table reach runtime operations.

`Match.luau:28–34`

```luau
function M.new():any
    local g:any={time=90,clock=0,red=0,blue=0,playing=false,dark=0,night=false,
        cam=0,depth=0,zoom=1,drag=false,burstX=0,burstZ=0,air=0,foot=0,
        sound=function(_name:string,_gain:number) end}
    M.reset(g,1)
    return g
end
```

The field uses arbitrary world units. Positive x runs toward the right goal. Positive z moves toward the camera. Height increases upward. The ball sits about 0.22 units above the ground at rest. The shader uses a sphere radius of 0.217 units in `Stadium.wgsl:129–132`.

`Match.luau:7–16`

```luau
function M.reset(g:any, side:number)
    g.players={}
    for i=1,8 do
        local d=if i<=4 then 1 else -1
        local role=(i-1)%4
        local x=({-14.6,-4.8,-4.8,if d==side then -0.6 else -5.3})[role+1]*d
        local z=({0,-5,5,0})[role+1]*d
        g.players[i]={x=x,z=z,d=d,role=role,run=0,face=if d==1 then .22 else math.pi-.22,
            ux=d,uz=0,moving=false,id=i,prevX=x,prevZ=z,stride=0,recovery=0,shot=0}
    end
```

Luau starts these array indexes at 1. The remainder after division by four produces role numbers from 0 to 3. Multiplication by the team direction mirrors both coordinates.

| Player | Initial x | Initial z | Role |
|---|---:|---:|---|
| 1 | −14.6 | 0 | Teal keeper |
| 2 | −4.8 | −5 | Teal far runner |
| 3 | −4.8 | 5 | Teal near runner |
| 4 | −0.6 | 0 | Teal starter |
| 5 | 14.6 | 0 | Red keeper |
| 6 | 4.8 | 5 | Red near runner |
| 7 | 4.8 | −5 | Red far runner |
| 8 | 5.3 | 0 | Red central player |

Every record has numeric `x`, `z`, team direction `d`, `role`, running phase `run`, facing direction `face` and index `id`. The pair `ux`, `uz` records travel direction. The Boolean `moving` records a movement request. Actual travel uses the difference from prevX and prevZ. Stride blends the running pose. Shot and recovery count down in seconds. A kick supplies aim in radians. Facing can change during movement. Team direction stays fixed. The direction sets the goal for each shot.

`Match.luau:17–25`

```luau
g.owner=if side==1 then 4 else 8
g.active=4
g.x,g.z,g.h=0,0,0.22
g.targetX,g.targetZ=g.players[4].x,0
g.lock,g.goal,g.wind,g.flight,g.flash=if side==1 then 1.28 else .53,0,0,0,0
g.last,g.receiver,g.power=g.owner,0,false
g.mark,g.warn,g.recover,g.react,g.pressTime=8,0,0,0,0
g.readX,g.readZ,g.charging,g.charge=0,0,false,0
g.keys,g.burst,g.cool,g.lob,g.lead=g.keys or {},0,0,false,false
```

| Fields | Type and lifetime | Purpose |
|---|---|---|
| `owner`, `active`, `last`, `receiver` | Numeric indexes | Current holder, controlled player, last kicker and chosen recipient |
| `x`, `z`, `h` | Numbers, every step | Current ball position |
| `targetX`, `targetZ` | Numbers | Destination for control without held arrows |
| `keys`, `drag` | Numeric keys to Booleans, plus a Boolean | Keyboard state and pointer drag |
| `time`, `clock`, `playing` | Two numbers and a Boolean | Remaining time, animation time and match start flag |
| `red`, `blue` | Numbers | Teal and red scores in that order, despite the field names |
| `lock`, `goal`, `wind`, `flight`, `flash`, `burst`, `cool` | Numbers in seconds | Protection, goal sequence, kick preparation, travel, impact, sprint and recovery |
| `mark`, `readX`, `readZ` | Numbers | Assigned defender and last known ball position |
| `warn`, `recover`, `react`, `pressTime` | Seconds | Tackle delay, recovery, observation delay and automatic pursuit |
| `charging`, `charge` | Boolean and number | Shot preparation and power fraction |
| `intro`, `practice`, `looped` | Optional flags | Opening scene, untimed mode and completion of a street cycle |
| `air`, `foot`, `sound` | Seconds, counter and callback | Ambient cue delay, step variation and playback request |
| `night`, `dark` | Boolean and number | Chosen light and current blend |
| `cam`, `depth`, `zoom` | Numbers | Camera center along x and z, then magnification |
| `power`, `lob`, `lead` | Booleans | Special shot, high pass and pass into space |
| `burstX`, `burstZ` | Numbers | Launch point of the effect, independent of sprint speed |

The names of the scores can mislead a port. Read `View.luau:126–134` with the team colors in `Stadium.wgsl`. Teal uses the left score. The local side attacks toward positive x.

## Launch the pass once

Kickoff places player 4 near the ball. S selects the pass action. The two supporting runners start at equal distances. Strict comparison keeps player 2 as the first best candidate. See [team decisions](23-ai.md) for the selection formula.

`Match.luau:52–58`

```luau
local function kick(g:any,to:number,power:boolean)
    local p=g.players[g.owner]
    local x,z=16.1*p.d,if p.z>=0 then -2.05 else 2.05
    if to>0 then
        x,z=g.players[to].x,g.players[to].z
        if g.lead then x=clamp(x+3*p.d,-14,14) end
    end
```

The destination becomes a displacement. At kickoff, `sx=0`, `sz=0`, `sh=0.22`, `dx=−4.8` and `dz=−5`. The distance is the square root of 48.04, about 6.931 units.

`Match.luau:3–5`

```luau
local function length(x:number,z:number):number
    return sqrt(x*x+z*z)
end
```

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

The normal pass takes approximately 6.931 divided by 26, or 0.267 seconds. Normal shots use 21 plus 14 times the charge fraction in units per second. A bicycle shot uses 38. All have a minimum of 0.12 seconds. The lob and through pass require at least 0.52 seconds. These limits prevent a zero duration when two positions coincide.

The multiple assignment reads the old owner before writing zero. Thus `last=4`, `owner=0` and `receiver=2`. A zero owner means no holder. It persists after a goal. Use positive flight time to identify a traveling ball. A zero receiver indicates a shot during flight. The fields `sx`, `sz`, `sh`, `dx`, `dz` and `duration` first receive numbers here. Read them only when the flight exists.

## Derive the arc from elapsed time

The current flight time counts down. Subtracting the remaining fraction from one gives progress from 0 to 1.

`Match.luau:360–363`

```luau
g.flight=math.max(0,g.flight-dt)
local t=1-g.flight/g.duration
g.x,g.z=g.sx+t*g.dx,g.sz+t*g.dz
g.h=g.sh*(1-t)+.22*t+4*t*(1-t)*(if g.lob then 3 elseif g.receiver>0 then .45 elseif g.power then .65 else 1.25)
```

At half progress, the ground point is (−2.4, −2.5). The multiplier `4*t*(1-t)` equals one there. It equals zero at each endpoint. The ordinary pass rises 0.45 units above its straight baseline. Its midpoint height is 0.67. A lob from rest reaches 3.22. A normal shot adds 1.25 and a bicycle shot adds 0.65. An elevated launch moves the maximum away from the midpoint.

To check that curve with a pencil, split the trip into quarters. The five progress values are 0, 0.25, 0.5, 0.75 and 1. At one quarter, the curved part uses 4 × 0.25 × 0.75 = 0.75. At three quarters the factors swap places. The heights for a ground pass are 0.22, 0.5575, 0.67, 0.5575 and 0.22. These are samples of the formula. A screen may never show the exact halfway point.

The code computes the position from the stored start on every step. It needs no accumulated vertical velocity. A change in travel time changes the implied acceleration. Acceleration describes how quickly velocity changes. For arc height A and duration T, the second derivative of the curved term is −8A divided by T squared. This lets a short pass and a long pass reach the same midpoint clearance.

```mermaid
flowchart TD
    A[Kick stores displacement and duration] --> B[Set owner to zero]
    B --> C[Advance players and evaluate ball position]
    C --> D{Eligible opponent in range outside practice?}
    D -->|Yes| E[Give opponent possession]
    D -->|No| F{Flight finished?}
    F -->|No| C
    F -->|Yes| G{Receiver selected?}
    G -->|Yes| H[Give recipient possession]
    G -->|No| I[Count goal and start celebration]
```

## Resolve the endpoint before drawing

During timed play the opponent check runs before completion, including on the last step. Practice skips it. The diagram assumes an active match with time left. If the countdown reaches zero, that step can finish but the next step stops before advancing the flight. See `Match.luau:335–336,357–380`. An uninterrupted pass grants possession to its designated receiver without another distance test.

`Match.luau:372–380`

```luau
if g.flight==0 then
    if g.receiver>0 then take(g,g.receiver)
    else
        if g.x>0 then g.red+=1 else g.blue+=1 end
        g.goal=2.5
        g.sound('net',.65)
        g.sound('goal',.72)
    end
end
```

`Match.luau:36–50`

```luau
local function take(g:any,i:number)
    if g.receiver==i and g.owner==0 then g.sound('trap',.6)
    elseif g.players[i].role==0 then g.sound('save',.72)
    else g.sound('steal',.65) end
    g.owner=i
    g.lock=if i<=4 then 1.08 else .36
    g.warn,g.recover,g.react,g.charge,g.charging=0,0,0,0,false
    g.flight=0
    g.power=false
    g.lead,g.lob=false,false
    if i<=4 then
        g.active=i
        g.targetX,g.targetZ=g.players[i].x,g.players[i].z
    end
end
```

With 60 equal updates per second, this pass completes on update 16. The next possession update places the ball near player 2's foot. At 0.4 seconds the test checks both control and possession. One can change without the other during an opponent attack.

A fixed-rate port can store unconsumed fractions across frames. Consume exactly one tick at a time. Record events with the tick number. Limit catch-up work after suspension and define what happens to the unused time. The present loop in `M.advance` consumes all positive input. It has no ceiling on the total number of steps per call.

## Lab — find the missing tick

A port displays 0.267 seconds and receives the pass on tick 17. The remake receives it on tick 16. Predict which value survives a round trip through a three-decimal text field. Run this independent calculation with Python 3. It models the kickoff in Match.luau and the lighting update below.

`Match.luau:303–305`

```luau
local function step(g:any,dt:number)
    g.clock+=dt
    g.dark+=((if g.night then 1 else 0)-g.dark)*dt*5
```

```sh
python3 - <<'PY'
from math import hypot, ceil
T = hypot(4.8, 5) / 26
for duration in (round(T, 3), T):
    print(f"{duration:.9f}", ceil(duration * 60))
assert 15/60 < T <= 16/60 < round(T, 3)
for steps in ([.01, .01], [1/60, .02-1/60]):
    dark = 0
    for dt in steps:
        dark += (1-dark)*dt*5
    print(round(dark, 7))
PY
```

The ceiling function counts whole ticks needed to cover a duration. The exact duration rounds to 0.266580361 seconds here. Tick 16 ends at 0.266666667 seconds. Saving 0.267 moves the endpoint across that boundary. Keep the displacement and full precision duration in the simulation. Round only the displayed value.

Both lighting runs start from day and advance 20 milliseconds toward night. Their results are 0.0975 and 0.0986111. Each step applies its fraction to the remaining error, so the products differ. A port that needs identical light at equal elapsed times can multiply remaining error by exp(−5dt). Exponents add, making the product independent of partitioning. That alternative changes the remake's exact samples.

The existing 0.4 second reception test would pass with either arrival tick. For exact timing, assert no holder at tick 15 and player 2 at tick 16. Keep the visual recording separate. A video frame interval can exceed the entire one-tick discrepancy.

## Follow the input

Continue with [controls and projection](22-controls.md). Use [the tests](25-testing.md) to check these numbers independently of graphics.


