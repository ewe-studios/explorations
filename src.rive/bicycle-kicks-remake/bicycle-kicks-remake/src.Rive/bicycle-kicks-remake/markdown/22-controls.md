# Turn a key or a tap into a field position

A key selects an action. A tap can also select a destination. The remake needs a focused node for the first operation and a way to undo perspective for the second. This chapter follows both paths through the local runtime and the editable game.

At 4.5 seconds, the supplied video shows arrows, S, W, D, A and Space. See `design/reference.jpg`. These labels establish a visible control scheme. The remake's event routing and its B shortcut come from the local files. The [runtime input chapter](08-input.md) gives the wider context.

## Point at the same blade of grass three ways

Imagine a photo inside a frame. The whole window includes the wooden border. The photo begins inside it. The field in the photo has its own distances. A finger can have three equally correct addresses.

| Address | Where counting starts | What changes it |
|---|---|---|
| Drawable position | Top left of the local drawing area | The host and the Rive transform |
| Picture position | Top left of the fitted 1280 by 720 scene | The extra scale and margins in Park |
| Ground position | Center of the pitch | Camera location, zoom and perspective |

The first two addresses use horizontal x and downward y. The field uses x along the pitch and z toward the camera. A larger z makes a player look closer. Hold a ruler near your face and move it away. The marks look closer together. That change of apparent size is perspective.

## Make the game eligible for keys

An artboard is Rive's local drawing surface. The root scene gives the surface 1280 by 720 units. A drawable is an object that draws inside this surface. The focus declaration belongs to the game drawable.

`scene.rml:34–38`

```xml
<Artboard defaultStateMachineId="0:7" styleId="0:5" width="1280" height="720" name="Sunbreak Park" id="0:2">
    <LayoutComponentStyle name="Artboard Style" id="0:5"/>
    <ScriptedDrawable name="Match" scriptAssetId="0:22" id="0:23">
        <FocusData/>
    </ScriptedDrawable>
```

A state machine chooses an active state. Here its first transition enters an animation state with a focus action. The target is the drawable's identifier, `0:23`. A different target can leave a running scene unable to hear keys.

`scene.rml:43–48`

```xml
<EntryState>
    <StateTransition stateToId="0:12"/>
</EntryState>
<AnimationState x="200" animationId="0:6" id="0:12">
    <FocusActionTarget targetId="0:23"/>
</AnimationState>
```

In the sibling runtime, a keyboard listener group can serve a scripted drawable without a separate listener action. It checks whether that drawable requests keyboard input.

`../rive-runtime/src/animation/keyboard_listener_group.cpp:149–161`

```cpp
if (m_focusData && m_focusData->parent() && !listener())
{
  auto parent = m_focusData->parent();
  if (parent->is<ScriptedDrawable>())
  {
    auto scriptedObject = ScriptedObject::from(parent);
    if (scriptedObject->wantsKeyboardInput())
    {

      return parent->as<ScriptedDrawable>()
          ->keyInput(key, modifiers, isPressed, isRepeat);
    }
  }
```

The drawable passes the key code, modifiers and two flags into its scripting engine. `wakeAdvance()` lets a sleeping object update. The Boolean result tells the caller whether to stop propagation. Propagation means offering the same key to another object further up the focus tree.

`../rive-runtime/src/scripted/scripted_drawable.cpp:301–313`

```cpp
if (m_vm == nullptr || !m_vm->valid())
{
  return false;
}
bool shouldStopPropagation = m_vm->callKeyboardEvent(
    this,
    self(),
    key,
    modifiers,
    isPressed,
    isRepeat);
wakeAdvance();
return shouldStopPropagation;
```

The Luau backend retrieves the function named `keyboardEvent`. If the function is missing, the backend returns false. A failed script call reports `keyboardEvent failed` to the error stream. See `../rive-runtime/src/lua/lua_script_backend.cpp:632–689`. A successful handler can claim the key with either its return value or an opaque hit.

`../rive-runtime/src/lua/lua_script_backend.cpp:674–685`

```cpp
  if (lua_isboolean(L, -1))
  {
    shouldStopPropagation = lua_toboolean(L, -1);
  }
  // Stack: [self, keyEvent, result]
  rive_lua_pop(L, 1);
}
// Returning true or calling hit() on the event both stop it.
if (keyEvent->m_hitResult == HitResult::hitOpaque)
{
  shouldStopPropagation = true;
}
```

```mermaid
sequenceDiagram
    participant H as Host
    participant G as Keyboard listener group
    participant D as Focused drawable
    participant L as Luau backend
    participant P as Park
    participant M as Match
    H->>G: Deliver focused key
    G->>D: keyInput
    D->>L: callKeyboardEvent
    L->>P: keyboardEvent
    opt Phase is down or up
        P->>M: M.key with numeric key and Boolean
    end
    P-->>L: true
    L-->>D: Return true
    D->>D: wakeAdvance
    D-->>G: Return true to claim the key
```

## Separate a held key from repeated actions

The runtime reports a press, an automatic repeat or a release. Hold the right arrow. The operating system can send several repeat events before release. Movement must remain consistent across different keyboard settings.

`../rive-runtime/src/lua/lua_listener_invocation.cpp:462–478`

```cpp
case (int)LuaAtoms::phase:
{
  if (k->m_isPressed)
  {
    if (k->m_isRepeat)
    {
      lua_pushstring(L, "repeat");
    }
    else
    {
      lua_pushstring(L, "down");
    }
  }
  else
  {
    lua_pushstring(L, "up");
  }
```

The game ignores repeat messages and stores the initial press. The release clears that state. The handler still claims every key, including unknown keys. A host with its own shortcuts should consider returning false for unhandled keys.

`Park.luau:35–38`

```luau
local function key(g:any,e:KeyboardEvent):boolean
    if e.phase~='repeat' then M.key(g,e.key,e.phase=='down') end
    return true
end
```

The node registers the keyboard and pointer functions by name. These assignments connect the callback code to the running scene.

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

## Keep a drag on the pitch

A pointer can be a finger or mouse. Its position must refer to the drawable. The local runtime converts the incoming coordinates with `worldToLocal`. A transform that cannot be inverted stops this path before the callback.

`../rive-runtime/src/scripted/scripted_drawable.cpp:214–220`

```cpp
Vec2D localPos;
auto hasLocalPos = drawable->worldToLocal(position, &localPos);
if (!hasLocalPos)
{
  return hitResult;
}
auto mName = methodName(canHit, hitType);
```

The backend supplies `localPos` to the pointer callback. Its helper keeps the event alive while it reads the hit result. See `../rive-runtime/src/lua/lua_script_backend.cpp:557–608`. The script uses `e:hit()` to claim an event. The position itself is already in local units.

`Park.luau:13–19`

```luau
local function down(g:any,e:PointerEvent)
    local p=Field.localPoint(g.board.width,g.board.height,e.position)
    if not p then return end
    g.drag=not g.intro and p.y<608 and p.y>90
    M.press(g,p.x,p.y)
    e:hit()
end
```

A press in the margins returns early. Every press inside the picture reaches the match. Only a pitch press outside the opening menu and strictly between rows 90 and 608 starts a drag. During a drag the game clips vertical coordinates to rows 91 through 607. Moving across the buttons can therefore continue steering without launching a shot.

`Park.luau:20–34`

```luau
local function move(g:any,e:PointerEvent)
    local p=Field.localPoint(g.board.width,g.board.height,e.position)
    if not p then return end
    if g.intro and p.y>=600 and p.y<=684 and math.abs(p.x-640)<310 then
        g.practice=p.x>=640
    end
    if g.drag then
        M.press(g,p.x,math.clamp(p.y,91,607))
        e:hit()
    end
end
local function up(g:any,e:PointerEvent)
    g.drag=false
    e:hit()
end
```

Both pointer release and pointer exit use `up`. They stop the drag. The stored destination survives. The node stores a single Boolean and no pointer identifier. With two touches, one release can end the other's drag. A touch port can record the steering pointer's identifier and accept other touches only for buttons.

```mermaid
flowchart TD
    A[Localized pointer event] --> B{Phase}
    B -->|Down or move| C{Inside fitted image?}
    C -->|No| D[Return without hit]
    C -->|Yes| E{Press?}
    E -->|Yes| F[Set drag from scene and row]
    F --> G[Call M.press]
    G --> H[Claim event]
    E -->|No| I[Update selection if over menu choice]
    I --> J{Dragging?}
    J -->|Yes| K[Limit row to 91 through 607]
    K --> G
    J -->|No| D
    B -->|Up or exit| L[Clear drag]
    L --> H
```

## Recover world coordinates from a tap

The remake projects three world coordinates onto two artboard coordinates. The field runs along x and z. Height is h. A single image point can represent a ball in the air or grass behind it. Steering assumes the user pointed at grass. That fixes height at zero.

`View.luau:50–56`

```luau
local function scale(z:number):number
    return g.zoom/(1-(z-g.depth)/38)
end
local function world(x:number,z:number,h:number?):Vector
    local s=scale(z)
    return V(640+(x-g.cam)*60*s,415+((z-g.depth)*19-(h or 0)*60)*s)
end
```

Let r be depth relative to the camera. Let v be the vertical distance from row 415 divided by zoom. At ground height, the projection gives v = 19r divided by (1 − r/38). Multiply both sides by the denominator. Grouping the terms gives v = r times (19 + v/38). Divide by the last factor to recover r.

`Match.luau:122–125`

```luau
local v=(y-415)/g.zoom
local z=v/math.max(1,19+v/38)
g.targetZ=clamp(z+g.depth,-8.7,8.7)
g.targetX=clamp(g.cam+(x-640)*(1-z/38)/(60*g.zoom),-15.4,15.4)
```

At the default camera, a tap at (760, 415) gives v = 0 and r = 0. The horizontal offset is 120 pixels. Dividing by 60 gives x = 2. The destination is therefore (2, 0).

Now tap at (760, 510). Here v = 95. Depth is approximately 4.419. The factor 1 − r/38 falls to about 0.884. The same horizontal distance now selects x near 1.767. Nearby players appear larger. A single pixel therefore represents less distance near the camera.

**Key insight.** The picker and the chalk lines solve the same inverse problem. If one changes without the other, the pointer can select a different spot from the visible center line. Compare the ground calculation in `Stadium.wgsl` against `M.press` after every camera change.

`Stadium.wgsl:176–179`

```wgsl
if(tag==100u){
    let row=(pixel.y-415.)/cam.z;
    let z=row/max(1.,19.+row/38.);
    let ground=vec2(cam.x+(pixel.x-640.)*(1.-z/38.)/(60.*cam.z),cam.y+z);
```

Both calculations clamp the denominator to at least one. This prevents a division by zero far above the ordinary drag area. The picker then limits player travel inside the boundaries.

The default preview resizes the outer artboard. Rive supplies a point in that artboard. Park.luau draws the scene with an additional transform. Field.localPoint reverses that transform once. With uniform fitting in a 1600 by 1000 window, scale equals the smaller of 1600/1280 and 1000/720. The result is 1.25. The image height is 900, with 50 pixels above and below. Subtract the top margin, then divide both coordinates by 1.25. This example assumes centered fitting. With the preview flag --fit=contain the artboard stays at its authored size. Our inner scale then equals one.

## Lab — recover a menu tap after a resize

A window can contain a centered image with empty bands above and below. Drawing first scales positions, then adds the margin. Picking reverses the operations in reverse order. A zero scale cannot be inverted.

`Field.luau:2–13`

```luau
function F.fit(w:number,h:number):(number,number,number)
    local s=math.min(w/1280,h/720)
    return s,(w-1280*s)*.5,(h-720*s)*.5
end

function F.localPoint(w:number,h:number,p:Vector):Vector?
    local s,x,y=F.fit(w,h)
    if s<=0 then return nil end
    local q=Vector.xy((p.x-x)/s,(p.y-y)/s)
    if q.x<0 or q.y<0 or q.x>1280 or q.y>720 then return nil end
    return q
end
```

The menu uses the point after this conversion. Escape returns to that menu. Left selects Quick Match and Right selects Free Practice. Enter or Space confirms. Hover can also change the choice. The boundary belongs to practice because the test uses greater than or equal.

`Match.luau:82–88`

```luau
function M.press(g:any,x:number,y:number)
    if x>1100 and y<90 then g.night=not g.night; g.sound('select',.45); return end
    if g.intro then
        if y>=600 and y<=684 and abs(x-640)<310 then start(g,x>=640) end
        return
    end
    if x<180 and y>640 then M.menu(g); return end
```

Predict the result for window point (400, 475) in an 800 by 600 board. This Python 3 example compares raw and corrected positions.

```sh
python3 - <<'PY'
w, h = 800, 600
s = min(w/1280, h/720)
dx, dy = (w-1280*s)/2, (h-720*s)/2
def mode(x,y):
    return ("practice" if x >= 640 else "match") if (
        abs(x-640) < 310 and 600 <= y <= 684) else "miss"
for x, y in [(380,475), (400,475), (400,20)]:
    print(mode(x,y), mode((x-dx)/s,(y-dy)/s))
PY
```

Both choices miss with raw coordinates. After correction the first two points give match and practice. The third misses either way. The centered point has x = 640 and y = (475 − 75) / 0.625 = 640. Applying the transform again would move the point outside the image. A vertical margin of 75 also explains why the last press must fail.

`Checks.luau:194–208`

```luau
test.case('fit both corners and map menu taps after resizing',function(expect)
    for _,size in ipairs({{640,360},{800,600},{1280,720},{360,800},{1440,480}}) do
        local w,h=size[1],size[2]
        local s,x,y=Field.fit(w,h)
        assert(x>=0 and y>=0 and x+s*1280<=w+.001 and y+s*720<=h+.001)
        local p=assert(Field.localPoint(w,h,Vector.xy(x+790*s,y+640*s)))
        local g=M.new()
        M.menu(g)
        M.press(g,p.x,p.y)
        expect(g.practice).is(true)
        expect(g.intro).is(false)
    end
    assert(not Field.localPoint(800,600,Vector.xy(400,20)))
    assert(not Field.localPoint(0,0,Vector.xy(0,0)))
end)
```

Run `rive . --test` from the project root. The resize case tests five sizes through Field.localPoint and M.press. If the arithmetic passes but a live tap fails, compare the incoming artboard size with the transform used for drawing. The test cannot establish whether a host delivered the pointer to Park.

`Checks.luau:209–222`

```luau
test.case('projected pitch picks the same destination after camera and viewport changes',function(expect)
    local g=M.new()
    for _,cam in ipairs({{0,0,1},{-4,1,1.3},{9,-2,1.75}}) do
        g.cam,g.depth,g.zoom=cam[1],cam[2],cam[3]
        for _,d in ipairs({-3,0,3}) do
            local s=g.zoom/(1-d/38)
            local x,y=640+2*60*s,415+d*19*s
            local touch=assert(Field.localPoint(800,600,Vector.xy(.625*x,75+.625*y)))
            M.press(g,touch.x,touch.y)
            expect(math.abs(g.targetX-g.cam-2)).lessThan(.001)
            expect(math.abs(g.targetZ-g.depth-d)).lessThan(.001)
        end
    end
end)
```

The second resize test starts with a point two world units right of the camera. Three camera poses and three relative depths give nine cases. At camera (−4, 1) and relative depth 3, the recovered destination must be (−2, 4). The test accepts less than 0.001 error on each axis. It constructs the expected screen point independently. A matching change in the shader alone would escape this test. Compare the ground formula in the shader with the forward projection in View.

## Choose the action for the current possession

The same input has several meanings. Look at the ball owner before tracing the event. Values 1 through 4 mean the user team holds possession. Zero means the ball is between owners or the game has just scored.

`Match.luau:256–282`

```luau
function M.key(g:any,k:number,down:boolean)
    if down and k==256 then M.menu(g); return end
    if g.intro then
        if down then
            if k==263 or k==262 then g.practice=k==262; g.sound('select',.42)
            elseif k==78 then M.press(g,1200,42)
            elseif k==257 or k==32 then start(g,g.practice) end
        end
        return
    end
    if k==83 then
        g.keys[k]=down
        if g.owner>4 then
            if down then g.playing=true end
            return
        end
    end
    if k==68 and not down and g.charging then
        M.press(g,1030,660)
        return
    end
    if k>=262 and k<=265 then
        g.keys[k]=down
        g.playing=true
        local p=g.players[g.active]
        g.targetX,g.targetZ=p.x,p.z
    elseif down then
```

Each arrow event saves the active player's current location. During motion the held arrows supply a moving target. Releasing the last arrow leaves that saved destination at the player's feet. This prevents a return to an earlier pointer destination.

`Match.luau:283–299`

```luau
if k==78 then M.press(g,1200,42)
elseif k==257 then M.press(g,640,415)
elseif k==32 and g.cool<=0 then
    g.sound('dash',.8)
    g.burst,g.cool=.43,1.65
elseif k==67 and g.owner>4 then
    g.active=nearestToBall(g,2)
    g.targetX,g.targetZ=g.players[g.active].x,g.players[g.active].z
elseif k==68 and g.owner>0 and g.owner<=4 and g.wind<=0 then
    g.playing,g.charging,g.charge=true,true,0
elseif k==66 then M.press(g,1180,660)
elseif k==83 or k==87 or k==65 then
    if g.owner>0 and g.owner<=4 and g.wind<=0 then
        g.lead,g.lob=k==87,k==65
    end
    M.press(g,880,660)
end
```

| Key | Effect in the remake |
|---|---|
| S | Pass in possession. Hold to pursue an opponent with the ball. |
| W or A | W sends the recipient three units ahead along x, limited to ±14. A gives the pass a higher arc. Both use the pass button handler. |
| D | Charge in possession. Release to shoot. One second of charge fires automatically during play. |
| B | Start a bicycle kick in possession. |
| Space | Request a burst lasting 0.43 seconds. Wait 1.65 seconds from activation to reuse it. |
| C | Select the nearest outfield teammate while defending. |
| N | Change lighting, including before kickoff. |
| Enter | Send a tap at (640, 415). After full time this resets the match. |

The three button regions begin at row 608. Their left edges are 813, 959 and 1105. The painted cards start lower. A press at (1030, 620) already counts as a shot. Touch shoots immediately. Holding there cannot fill the keyboard charge meter. During enemy possession, all three buttons use the same tackle or pursuit branch.

`Match.luau:115–121`

```luau
    elseif g.owner>4 then
        local p=g.players[g.active]
        if length(p.x-g.x,p.z-g.z)<2.3 and g.lock<=0 then take(g,g.active)
        else g.pressTime=1.35 end
    end
    return
end
```

A down event on S while defending takes an early return at `Match.luau:266–271`. It sets a held flag. It skips the immediate 2.3-unit button test. During updates the held key lets the player chase the ball and take it from strictly less than 1.72 units once protection expires. At distance 2 with no protection, a button press can win immediately while S needs more movement. See `Match.luau:154–165,246–251`.

Test a border by moving just one coordinate. On the pitch, x = 1030 and y = 607 selects a destination. Changing y to 608 begins a shot with local possession. A drag that started above that row remains capped at 607. This distinction prevents steering onto a card from firing it.

One edge case matters for a port. On the pitch Space alone sets timers without starting the match. They wait for play to begin. Another involves focus loss during a hold. A host that drops the release should explicitly clear held keys on focus loss. Otherwise the next advance can continue the old direction. Include this case in host tests alongside repeated presses and simultaneous arrows.

## Trace the result

Follow [team movement and pressure](23-ai.md) for possession decisions. Revisit [ball flight](21-simulation.md) for shots or [testing](25-testing.md) for command sequences.

