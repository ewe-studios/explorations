# What survives a goal, a restart and a trip to the menu?

Leave a finger on the right arrow while somebody puts every player back at kickoff. Will the new player move? In this remake, yes, if play is still active. The game replaced the player but kept the keyboard.

Imagine setting up a table football game. You can replace the figures without wiping the scoreboard. You can wipe the scoreboard without switching off the floodlights. A computer needs precise instructions for each of those choices. **State** is everything it remembers between actions. A **writer** is a piece of code that changes one remembered value. Its lifetime tells us how long that value remains meaningful.

This reference covers the editable Sunbreak Park project. All unqualified line numbers refer to the 421-line `Match.luau` in the project root. [The pass exercise](21-simulation.md) explains the basic motion. [The controls chapter](22-controls.md) shows how actions get here. The supplied game's compiled program does not establish these rules.

## Count what exists before playing

The name `g` means one game table. A table associates names with values. Read `g.players[4].x` from left to right. Open the game's list of players, find number four, then read that player's horizontal position. The list begins at one. A zero owner means nobody holds the ball. There is no player zero.

At lines 28–34 the constructor creates the persistent fields and asks for a local kickoff. The empty sound function lets the same code run in tests without an audio device.

```luau
function M.new():any
    local g:any={time=90,clock=0,red=0,blue=0,playing=false,dark=0,night=false,
        cam=0,depth=0,zoom=1,drag=false,burstX=0,burstZ=0,air=0,foot=0,
        sound=function(_name:string,_gain:number) end}
    M.reset(g,1)
    return g
end
```

A missing field reads as `nil`. Zero is a number, false is a Boolean and nil means there is no value there. A condition treats both false and nil as false in Luau. It treats the number zero as true. That is why a possession test must check a number explicitly.

I counted the keys using `pairs` on the actual game table. The sequence matters. Starting the menu introduces three flags. The first kick supplies six flight values and one aim on the kicker. These counts exclude the renderer and callbacks Park adds to a live node.

| Moment in the same exercise | Game fields | Fields on player 4 |
|---|---:|---:|
| After `M.new()` | 46 | 15 |
| After `M.menu(g)` | 49 | 15 |
| Confirm with Enter and press S | 55 | 16 |
| Call `M.reset(g,1)` | 55 | 15 |

Why did just one count shrink? Lines 7–16 replace the player list with a fresh table. The game table itself stays alive.

```luau
g.players={}
for i=1,8 do
    local d=if i<=4 then 1 else -1
    local role=(i-1)%4
```

If a debugger kept a reference to the old fourth player, it still sees the old object. Read `g.players[4]` again after each reset. A saved index survives the replacement. A saved table reference still points to yesterday's formation.

```mermaid
flowchart TD
    A[New game table] --> B[Reset with side one]
    B --> C[Kickoff waiting for input]
    C --> D[Active play]
    D --> E[Goal celebration]
    E --> F[Replace players and recenter camera]
    F --> G{Match time left?}
    G -->|Yes| D
    G -->|No| H[Full time]
    D -->|Countdown expires without goal| H
    H -->|Ordinary press| I[Reset scores and players]
    I --> C
    C -->|Escape| J[Street menu]
    D -->|Escape| J
    E -->|Escape| J
    H -->|Escape| J
    J -->|Confirm mode| K[Reset scores, clock and camera]
    K --> C
```

The diagram follows ordinary inputs. The live node calls `M.menu` immediately after initialization at `Park.luau:58–60`. A test using `M.new` alone can start on the pitch. A final goal can delay the full-time screen until the celebration finishes.

## Know which reset you asked for

The formation reset writes the following fields at lines 17–25. A comma separates assignments performed together. The expression `g.keys or {}` reuses the old key table when one exists.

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

Pass side 1 for the local team or −1 for the opposing team. Other numbers are unchecked. A zero chooses player 8 by the owner test but neither team matches zero in the formation calculation. Both central players then start far from midfield.

Returning to the street at lines 71–73 clears the key map. It leaves the score and existing players in memory until the next selection.

```luau
function M.menu(g:any)
    g.intro,g.practice,g.playing,g.clock,g.keys,g.drag,g.looped=true,false,false,0,{},false,false
end
```

Choosing a mode calls the private helper at lines 75–80. It sets both scoreboard values to zero and explicitly restores the camera.

```luau
g.intro,g.practice,g.playing=false,practice,false
g.time,g.red,g.blue,g.clock,g.cam,g.depth,g.zoom=90,0,0,0,0,0,1
M.reset(g,1)
```

A replay press at full time goes through lines 89–93 instead. Compare the names assigned here with the previous excerpt.

```luau
if g.time<=0 and g.goal<=0 then
    g.time,g.red,g.blue,g.playing=90,0,0,false
    M.reset(g,1)
    return
end
```

That route preserves the animation clock and current camera. The camera can drift back toward midfield on later steps even while the match waits for input. Neither route deliberately changes the lighting preference. The post-goal route at lines 327–334 preserves scores and the playing flag, but resets the camera immediately.

> **Key insight.** A value can exist after its meaning has expired. Read the flag that authorizes its use. A leftover duration describes the previous kick until a new kick supplies another duration.

## Find all 55 match fields

Use these tables as a debugging index. Every group names its initial writer and the paths that change it later. A timer uses seconds unless the row specifies a fraction. A negative countdown can mean a restriction has already expired. A player index is an integer stored as a Luau number.

### Session and presentation

| Fields | Type and initial value | Writers and lifetime |
|---|---|---|
| `players` | List of eight player tables | Reset at 7–16 replaces the list. Individual records change throughout play. |
| `time` | Number 90 | New, mode start and full-time press. Step at 335–336 subtracts time only during timed play, down to zero. |
| `clock` | Number 0 | Menu and start set zero. Step at 304 and 318 adds elapsed time and wraps at 12 on the street. |
| `playing` | Boolean false | Menu, mode start and full-time replay set false. Press at 95 and key paths at 269, 279 and 292 can start it. It can remain true at zero time. |
| `intro` | Optional Boolean | Absent at construction. Menu sets true. Start sets false. Step uses it to choose the street. |
| `practice` | Optional Boolean | Menu initializes false. Arrows at 260 and hover at `Park.luau:23–25` choose a mode. Start commits it. It survives a goal. |
| `looped` | Optional Boolean | Menu sets false. Street step at 317 latches true after the first cycle. Used for the opening curtain in `View.luau:58–60`. |
| `red`, `blue` | Numbers 0 | Start and replay clear both. Step at 375 increments red on a right-side goal and blue on a left-side goal. The teal card displays red. |
| `night` | Boolean false | Lighting press at 83 toggles it. N calls the same route. It survives all resets on this table. |
| `dark` | Number 0 | Step at 305 moves this fraction toward the lighting choice, including in the menu. |
| `cam`, `depth`, `zoom` | Numbers 0, 0, 1 | Start and post-goal reset recenter. Step at 321–326 follows the subject along x and z and changes magnification. |
| `air` | Number 0 | Step at 306–307 counts down to the ambience request and reloads 5.6. Continues across modes. |
| `foot` | Integer 0 | Street and field contacts at 313 and 406 rotate the same counter through 1, 2 and 3. |
| `sound` | Function taking a string and number | New supplies silence. `Park.luau:50–57` assigns playback. Tests may substitute a recorder. Formation changes preserve it. |

### Input and possession

| Fields | Type and initial value | Writers and lifetime |
|---|---|---|
| `keys` | Numeric key codes to Booleans | Reset reuses the table. Menu replaces it. Key at 266–281 records S and arrows. Released keys may remain present with value false. |
| `drag` | Boolean false | Menu clears. `Park.luau:13–34` sets on eligible down and clears on up or exit. A formation reset leaves it untouched. |
| `active` | Index 4 | Reset picks 4. Local take at 46–49 picks the new owner. C at 288–290 chooses a defender. |
| `owner` | Index 4 or 8 | Reset selects kickoff. Kick at 66 sets zero. Take at 40 records a new holder. Zero persists through a scored goal. |
| `last` | Index of kickoff owner | Reset initializes it. Kick remembers the old owner. Take leaves the kicker recorded for presentation. |
| `receiver` | Index 0 | Reset clears. Kick assigns the target or zero for a shot. Take does not erase this number. |
| `targetX`, `targetZ` | Numbers at player 4 | Reset, local take, pitch press at 124–125, arrow events and C write the destination. Drive can temporarily override it. |
| `lock` | Number 1.28 or 0.53 | Reset protects the kickoff. Take grants 1.08 locally or 0.36 to opponents. Step at 337 decrements it below zero. |
| `burst`, `cool` | Numbers 0 | Space at 285–287 grants 0.43 of speed and sets the reuse timer to 1.65. Step at 338–339 clamps burst only. Reset clears both. |
| `charging`, `charge` | Boolean false and number 0 | D at 291–292 starts charging. Step at 353–355 increases the fraction to one. Reset, take and kick clear both. |
| `wind` | Number 0 | Bicycle press at 110 sets 0.7. Step at 341–349 counts down before release. Reset cancels it. |

### Ball, effects and defense

| Fields | Type and initial value | Writers and lifetime |
|---|---|---|
| `x`, `z`, `h` | Numbers 0, 0, 0.22 | Reset puts the ball at center. Control at 242–245 follows a holder. Step at 345–347 lifts it, then 362–363 computes flight. |
| `sx`, `sz`, `sh` | Optional numbers | Kick at 59 snapshots the ball at launch. These survive reset once written. |
| `dx`, `dz` | Optional numbers | Kick at 60 stores signed displacement to the endpoint. The endpoint is start plus displacement. |
| `duration` | Optional number | Kick at 64–65 fixes total travel time. It persists after reception. |
| `flight` | Number 0 | Kick loads duration. Step at 360 reduces it toward zero. Take and reset cancel travel. |
| `lead`, `lob` | Booleans false | W, A and S set the pair at 294–298 when eligible. Reset and take clear both. Kick reads them and retains them during flight. |
| `power` | Boolean false | Kick sets this from its third argument. Take and reset clear it. A charged normal shot can still have false here. |
| `flash` | Number 0 | Kick at 68 grants 0.58 for a bicycle or 0.27 otherwise. Step at 340 reduces it. Reset clears it. |
| `burstX`, `burstZ` | Numbers 0 | Kick stores the effect origin. These persist across formation resets. The sprint button never writes them. |
| `goal` | Number 0 | Step at 376 sets 2.5. The celebration path at 327–334 decrements it and calls reset on expiry. |
| `mark` | Index 8 | Reset initializes it. Defend at 173 chooses a marker from players 6–8. |
| `readX`, `readZ` | Numbers 0 | Reset initializes. Defend at 174 and 190 saves an observation or the committed tackle target. |
| `react` | Number 0 | Defend at 170–174 decrements and reloads 0.29 on observation. Take and reset clear it. |
| `warn` | Number 0 | Defend at 177–190 starts 0.34 and decrements toward zero. Take, kick and reset cancel the warning. |
| `recover` | Number 0 | Defend at 181 assigns 0.94 at tackle expiry. Successful take clears it immediately. Reset clears it. Step at 351 decrements it. |
| `pressTime` | Number 0 | A failed immediate challenge at 118 grants 1.35 of pursuit. Step at 352 decrements it. Reset clears it. Take preserves the remainder. |

The distinction between `recover` and `recovery` matters. The first affects which defender may tackle. The second is a pose timer on one player.

## Inspect all 16 player fields

The player constructor at lines 14–15 supplies fifteen fields. A kick or windup adds the sixteenth. A formation reset discards all these records and creates new ones.

```luau
g.players[i]={x=x,z=z,d=d,role=role,run=0,face=if d==1 then .22 else math.pi-.22,
    ux=d,uz=0,moving=false,id=i,prevX=x,prevZ=z,stride=0,recovery=0,shot=0}
```

| Fields | Type and initial writer | Later writers and interpretation |
|---|---|---|
| `id`, `d`, `role` | Integer numbers from reset | Stable for this record. Index 1–8, direction +1 or −1, role 0–3. Role zero is a keeper. Most loops use the list index directly. |
| `x`, `z` | Numbers from formation | Move at 139–140 clamps positions to the pitch. |
| `ux`, `uz` | Numbers initially direction and zero | Move at 138 updates requested unit direction. Stopping preserves the previous direction. |
| `moving` | Boolean false | Move at 135 records whether distance and speed warrant a step. A blocked step can still set true. |
| `prevX`, `prevZ` | Numbers initially equal to the position | Animate at 385–386 uses the old position to measure actual travel before saving the current one. |
| `face` | Number in radians | Reset faces the teams in opposite directions. Animate at 390–397 turns toward movement, aim or the scorer. |
| `run` | Number 0 | Animate at 403–404 accumulates phase from travel. It stays put at a fence. |
| `stride` | Number 0 | Animate at 400–402 eases the running weight toward the measured speed fraction. Values below 0.001 snap to zero. |
| `aim` | Optional number in radians | Bicycle preparation at 113 and kick at 61 write it. It can outlive the action. |
| `shot`, `recovery` | Numbers 0 | Kick at 62 sets shot to 0.34 for ordinary contact or recovery to 0.56 for a bicycle. Animate at 398–399 reduces both. |

## Follow the calls in order

A signature lists the function name, inputs and any declared result. In `dt:number`, dt is elapsed seconds. The annotation `any` accepts values without guaranteeing the fields above. A missing list can pass that type check and fail when code tries to index it.

The public entry points are `function M.new():any`, `function M.reset(g:any, side:number)`, `function M.menu(g:any)`, `function M.press(g:any,x:number,y:number)`, `function M.key(g:any,k:number,down:boolean)` and `function M.advance(g:any,dt:number)`. The constructor returns a table. The other five change the supplied table.

| Private declaration, verbatim | Line | Job |
|---|---:|---|
| `local function length(x:number,z:number):number` | 3 | Distance from two signed components |
| `local function take(g:any,i:number)` | 36 | Transfer possession and choose a cue |
| `local function kick(g:any,to:number,power:boolean)` | 52 | Snapshot a launch and relinquish ownership |
| `local function start(g:any,practice:boolean)` | 75 | Confirm a mode and rebuild |
| `local function axis(g:any)` | 128 | Return horizontal and depth input numbers |
| `local function move(p:any,x:number,z:number,speed:number,dt:number)` | 133 | Take one bounded step |
| `local function nearestToBall(g:any,first:number):number` | 144 | Search three consecutive outfield players |
| `local function drive(g:any,p:any,dt:number)` | 154 | Choose the active player's target and speed |
| `local function defend(g:any,dt:number)` | 169 | Refresh an observation or complete a warning |
| `local function control(g:any,dt:number)` | 198 | Move players, update touches and resolve challenges |
| `local function step(g:any,dt:number)` | 303 | Advance clocks and choose the active branch |
| `local function crossed(rate:number,offset:number):boolean` | 309 | Inside the street branch, compare cycle counts using the enclosing clock and dt |
| `local function animate(g:any,dt:number)` | 383 | Turn, update stride and generate footsteps |

At lines 413–419 the outer loop runs animation even when step returns early, except on the street.

```luau
while dt>0 do
    local h=math.min(dt,1/60)
    step(g,h)
    if not g.intro then animate(g,h) end
    dt-=h
end
```

This gives several timers different meanings. A countdown of zero stops normal gameplay. The camera and darkness have already advanced. A celebration takes precedence over the countdown. The outer loop can still ease a runner toward rest.

```mermaid
flowchart TD
    A[Step clock, lighting and ambience] --> B{Street?}
    B -->|Yes| C[Check crossings and wrap clock]
    B -->|No| D[Track camera]
    D --> E{Goal active?}
    E -->|Yes| F[Count down and possibly restart]
    E -->|No| G{Playing with time left?}
    G -->|No| H[Return to animate]
    G -->|Yes| I[Tick play timers]
    I --> J{Bicycle preparation?}
    J -->|Yes| K[Lift ball and possibly launch]
    J -->|No| L[Update charge and possibly launch]
    L --> M[Remember possession then run control]
    M --> N{Had holder before control?}
    N -->|No| O[Advance and resolve flight]
    N -->|Yes| H
    F --> H
    K --> H
    O --> H
```

Look at lines 353–360. Automatic release happens before the snapshot called held. A kick inside control happens after the snapshot. The first ball can travel during this step. The second waits until the next step.

```luau
if g.charging then
    g.charge=math.min(1,g.charge+dt)
    if g.charge>=1 then kick(g,0,false) end
end
local held=g.owner>0
control(g,dt)
if held then return end
g.flight=math.max(0,g.flight-dt)
```

## Find the first matching input rule

Read the keyboard handler from top to bottom at lines 256–301. The numbers are the key values used by this script. `Park.luau:35–38` filters automatic repeats. A browser host should translate its own input format before assuming the numbers match.

| Input | Street | Field |
|---|---|---|
| Escape 256 | Reset the menu to Quick Match | Enter menu even during windup or celebration |
| Left 263, right 262 | Select Quick Match or Free Practice on press | Record horizontal direction and refresh the stored destination on either edge |
| Down 264, up 265 | Ignore | Same treatment along depth |
| Enter 257 | Confirm the selected mode | Send the center press at (640, 415), including replay at full time |
| Space 32 | Confirm the selected mode | Start burst if the cooldown expired |
| N 78 | Toggle night | Toggle night even at full time |
| S 83 | Ignore | Store the held flag. With enemy possession pursue. Otherwise a press goes to the pass region |
| W 87 or A 65 | Ignore | Request lead or lob if eligible, then press the pass region |
| D 68 | Ignore | Start charging with local possession outside windup. Release while charging sends a shot press |
| B 66 | Ignore | Press the bicycle region |
| C 67 | Ignore | Select the nearest local outfield defender while the enemy holds the ball |

A button region is an area tested by coordinates. It can mean different things at different times. For example, B during enemy possession sends the same challenge as a bicycle button tap. The touch buttons all share the enemy branch. S takes an earlier return when defending.

In `M.press` at lines 82–126, order determines which overlapping rule wins.

1. A point right of 1100 and above row 90 toggles lighting and returns.
2. The street consumes every remaining press. Only rows 600 through 684 and x strictly between 330 and 950 confirm a mode. The point x = 640 belongs to practice. Confirming a mode leaves the new kickoff waiting.
3. On the field, x less than 180 and y greater than 640 returns to the menu. This region lies near the lower left because screen rows grow downward.
4. With an expired countdown and no celebration, any remaining press resets the match. No shot or pass follows that reset.
5. A live goal or windup blocks the remaining actions. Otherwise set playing true.
6. From row 608 onward, x from 813 up to 959 selects pass, from 959 up to 1105 selects shoot, and from 1105 onward selects bicycle. The right endpoint of each bounded interval belongs to the next button. An owner of zero consumes that button press without a kick.
7. Remaining presses update the destination using the inverse camera calculation. The destination may wait while arrows or pursuit take priority.

## Try inputs that overlap

These observations come from eight isolated CLI tests against the real module. The reproducible probe lives under `design/review-match` in the working project. The project directory includes the probe files. The table gives the operations needed to repeat each test with a fresh `M.new()` and the [test factory](25-testing.md). Artificially setting `time` to 0.01 isolates the last step without waiting through a full match.

```sh
rive design/review-match --test
```

| Experiment | Prediction to make first | Observed result |
|---|---|---|
| Count keys after menu, Enter, S and reset | Will the flight fields disappear? | Game stays at 55. New player 4 loses aim. |
| Hold D for 0.9 seconds and press S | Does the perfect cue mean bicycle power? | Perfect cue, receiver 2, power false, pass duration about 0.205019 seconds. |
| Send a right arrow release alone | Does it start the clock? | Playing becomes true. Time falls on the next advance. |
| Hold right, call reset with side 1 and advance 0.1 | Does the new player move? | New x is about −0.01. The saved old player remains at −0.6. |
| Set 0.01 remaining, hold D, advance 1/60, release D | Does the final score remain visible? | Time becomes 90, owner 4, playing false. |
| Press Space at waiting kickoff and advance two seconds | Has sprint expired? | Burst remains 0.43 and cool remains 1.65. Animation time reaches two. |
| Hold D for 0.2 seconds, press B and release D | Is the meter cleared immediately? | Charging remains true during windup. After 0.75 seconds power is true and charging false. |
| Set 0.01 remaining, press S and advance 1/60 then 0.4 | Does the receiver get the ball? | Flight remains about 0.249914 and owner zero. Enter clears flight while preserving the old duration and held S. |

### Why releasing D can dismiss the scoreboard

At lines 273–276 the release becomes a synthetic button press. Synthetic means code creates the press even though the user never touched the screen.

```luau
if k==68 and not down and g.charging then
    M.press(g,1030,660)
    return
end
```

The press function checks the lighting region, menu and escape area first. Next comes the full-time branch shown above. Only then does it check the goal or windup guard. The synthetic press takes the replay route if time expired outside a celebration. The user may see the result disappear without asking to replay.

For a port that requires explicit replay confirmation, separate a shoot request from a replay request. Test releasing D after zero and expect the score to remain. Keep Enter and a deliberate replay tap as separate positive cases. The current project still has the observed behavior.

### Why an arrow release can start play

Lines 277–282 update the key and enable play on either edge.

```luau
if k>=262 and k<=265 then
    g.keys[k]=down
    g.playing=true
    local p=g.players[g.active]
    g.targetX,g.targetZ=p.x,p.z
```

On the menu, left and right select modes. Confirming while still holding an arrow can put the later release on the pitch. A port can always record releases while starting play only on a press. If the player appears stuck moving, release the arrow. Escape clears the entire map but returning through the menu starts a fresh match.

### Why a pass can sound like a special shot

At lines 63–66 the sound uses the charge threshold, while speed checks the recipient first.

```luau
g.sound(if power or g.charge>.85 then 'perfect' else 'kick',if to>0 then .56 else .83)
g.duration=math.max(.12,length(g.dx,g.dz)/(if to>0 then 26 elseif power then 38 else 21+g.charge*14))
if g.lob or g.lead then g.duration=math.max(.52,g.duration) end
g.flight,g.receiver,g.last,g.owner,g.power=g.duration,to,g.owner,0,power
```

Read `>.85` as strictly greater than 85 percent. At exactly 0.85 a normal pass uses the ordinary contact sound. A higher charge can request perfect while the recipient still selects speed 26. To diagnose a surprising sound, log charge before kick clears it. Inspect receiver and power separately.

### Why a sprint can wait for kickoff

Space assigns both timers at lines 285–287 but does not set playing. The step at lines 335–340 returns before reducing them while play waits.

```luau
if not g.playing or g.time<=0 then return end
if not g.practice then g.time=math.max(0,g.time-dt) end
g.lock-=dt
g.cool-=dt
g.burst=math.max(0,g.burst-dt)
g.flash=math.max(0,g.flash-dt)
```

An ordinary pitch press or an arrow starts consumption. If a port promises a cooldown measured in real seconds, move that calculation to a clock that runs during the wait. A different policy is to ignore sprint until kickoff. Test both the sound and the speed under whichever policy you choose.

## Separate the game from the live host

The live table grows beyond the 55 simulation fields. At `Park.luau:66–72` the factory attaches eight function references. Two pointer events share the same release function.

```luau
g.init,g.advance,g.draw=init,advance,draw
g.keyboardEvent=key
g.pointerDown,g.pointerMove,g.pointerUp,g.pointerExit=down,move,up,up
```

Initialization adds `board`, the artboard reference, `screen`, the clipping path, and font lookups `font` and `title`. It replaces the sound callback with a function that retains the source bank. See `Park.luau:39–59`. Missing fonts can leave labels absent. A missing bank entry can fail its assertion before the street starts.

`Field.luau:40–48` adds `field`. Its target, depth texture, depth view, two pipelines, day and night images and four mesh records belong to drawing. Each mesh has vertex and index buffers and an index count. Walk shares the Kids vertex buffer. The field's `params` is a GPU uniform buffer. Its `data` is a separate 304-byte CPU buffer. The drawing code at lines 78–106 caches a bind group and the current pipeline after images have width.

A saved picture from [the replay exercise](24-replay.md) contains only the packed drawing values. It cannot restore the held keys, pursuit timer or pending windup decisions by itself. For a resumable match, save the simulation data and players, then reconnect sound and rendering on the destination. Compare one subsequent action on both games. Matching pictures before that action can hide a different next result.
