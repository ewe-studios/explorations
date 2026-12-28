# Give each action a sound

Watch [the six second replay](../media/match.mp4). Listen for the change from quiet foot contacts to a short kick and then a longer goal reaction. Three clocks contribute. The simulation determines when the kick happens. The renderer chooses a picture to show. The audio engine mixes samples for a device. A slow picture should never trigger the same goal twice.

## Count sounds with your hands

Clap once. Hold your hands together while a friend counts ten pictures of you. There are ten pictures and one clap. That is the difference between a state and an event. The hands touching describe a state. The instant they meet is an event.

Try it with a goal. `g.goal > 0` stays true while the celebration runs. The instant a shot finishes without an interception happens once. Playing the crowd sound from the second condition prevents dozens of overlapping cheers.

## Follow the bytes

The local inventory identifies 47 named audio assets in the supplied export. Run `python3 design/inventory.py 81*.riv | grep -c AudioAsset` from the project root. Asset names do not establish the original trigger rules. The clips here use the remake's choices. The editable scene uses 17 of them. It selects three pavement steps, three grass steps, outdoor ambience, a menu sound and nine ball or action cues. The remaining variations and character voices stay in the supplied file. The command below reports what the editable project contains.

```sh
rive inspect . --summary
```

Look for AudioAsset in the root counts. A declaration can appear in that inventory yet disappear during export. The command line tool warns when it cannot find a static reference. Sound names selected at runtime need the explicit export flag. These are the first three audio entries in scene.rml.

`scene.rml:13–15`

```xml
<AudioAsset file="assets/street.flac" name="street" exportFlags="1" id="0:60"/>
<AudioAsset file="assets/street2.flac" name="street2" exportFlags="1" id="0:61"/>
<AudioAsset file="assets/street3.flac" name="street3" exportFlags="1" id="0:62"/>
```

The extraction script identifies the contents immediately after each selected named record. The game stores the selection cue as a wave file. The other selected files use Free Lossless Audio Codec compression. Decode the bytes before applying gain or mixing. Adding compressed byte streams would damage the encoded data.

`design/extract.py:19–21`

```python
for name in 'street street2 street3 grass grass2 grass3 parkAir trap kick perfect steal save goal dash bounce net'.split():
    paths[name] = 'assets/'+name+'.flac'
paths['select']='assets/select.wav'
```

## Separate the sound from each playback

A source holds reusable audio data. A voice represents a single playback. A second kick can create another voice without replacing the first source. The initialization function in Park.luau builds a lookup table once. The match receives a function that accepts a sound name and a gain. Gain scales the amplitude of the sound. Think of a sample as a signed number telling a speaker how far to move at one instant. A sample of 1000 played at gain 0.6 contributes 600. A simultaneous sample of −200 at gain 0.5 contributes −100. The combined value is 500. Twice the amplitude need not sound twice as loud.

`Park.luau:50–57`

```luau
    local bank:{[string]:AudioSource}={}
    for _,name in ipairs({'street','street2','street3','grass','grass2','grass3','parkAir','trap','kick','perfect','steal','save','goal','dash','bounce','net','select'}) do
        bank[name]=assert(c:audio(name))
    end
    g.sound=function(name:string,gain:number)
        local voice=Audio.play(bank[name])
        if voice then voice.volume=gain end
    end
```

The sibling runtime binds Audio.play to audio_play. It asks for the runtime engine and checks the source type. A build without audio support returns nil. The normal route uses seconds. The separate playAtFrame and playInFrame bindings accept audio frame counts.

`../rive-runtime/src/lua/lua_audio.cpp:305–324`

```cpp
static int audio_play(lua_State* L)
{
#ifdef WITH_RIVE_AUDIO
  auto engine = AudioEngine::RuntimeEngine(true);
  if (engine == nullptr)
  {
    lua_pushnil(L);
    return 1;
  }
  auto* scriptedAudioSource = lua_torive<ScriptedAudioSource>(L, 1);
  if (scriptedAudioSource == nullptr)
  {
    lua_pushnil(L);
    return 1;
  }
  return scriptedAudioSource->play(L, engine.get());
#else
  lua_pushnil(L);
  return 1;
#endif
```

`../rive-runtime/src/lua/lua_audio.cpp:458–464`

```cpp
{"timeFrame", audio_time_frame},
{"sampleRate", audio_sample_rate},
{"play", audio_play},
{"playAtTime", audio_play_at_time},
{"playInTime", audio_play_in_time},
{"playAtFrame", audio_play_at_frame},
{"playInFrame", audio_play_in_frame},
```
 The check for a missing source returns no Lua value. A build with tool support can also suppress playback when the preview is paused. The matching overload of ScriptedAudioSource::play receives zero seconds and a relative flag.

`../rive-runtime/src/lua/lua_audio.cpp:36–53`

```cpp
int ScriptedAudioSource::play(
    lua_State* L,
    AudioEngine* engine,
    double time,
    bool isRelative)
{
  if (source() == nullptr)
  {
    return 0;
  }
#ifdef WITH_RIVE_TOOLS
  ScriptingContext* context = static_cast<ScriptingContext*>(
      lua_getthreaddata(L));
  if (context && !context->isPlaying())
  {
    return 0;
  }
#endif
```

A relative start uses the current engine position as its origin. Here a frame means one sample instant across all audio channels. At 48,000 frames per second, 480 frames last ten milliseconds. This unit differs from a displayed picture.

`../rive-runtime/src/lua/lua_audio.cpp:54–71`

```cpp
  float startTime = time;
  if (isRelative)
  {
    startTime += engine->timeInSeconds();
  }
  rcp<AudioSound> audioSound = engine->playSeconds(
      source(),
      startTime,
      0,
      0,
      rive_lua_callerArtboard(L),
      lua_mainthread(L));
  return initializeSound(L, audioSound);
}

int ScriptedAudioSource::play(lua_State* L, AudioEngine* engine)
{
  return play(L, engine, 0, true);
```

`../rive-runtime/src/lua/lua_audio.cpp:23–34`

```cpp
// A script's sound plays at the volume the script gives it. The owning
// artboard's volume does not scale it.
int ScriptedAudioSource::initializeSound(lua_State* L, rcp<AudioSound> sound)
{
  if (sound != nullptr)
  {
    auto* scriptedAudioSound = lua_newrive<ScriptedAudioSound>(L);
    scriptedAudioSound->sound = std::move(sound);
    return 1;
  }
  return 0;
}
```

The returned object carries the playback controls. The script checks the return value because playback can be unavailable. The headless test runner can exercise the simulation through the same function with a recording callback.

```mermaid
sequenceDiagram
 participant Match
 participant Park
 participant Runtime
 participant Engine
 Match->>Park: Request kick with gain
 Park->>Runtime: Play cached source
 alt Audio enabled and engine and source available and playing
    Runtime->>Engine: Schedule relative to current seconds
    Engine-->>Runtime: Sound or empty result
    Runtime-->>Park: Playback handle if created
    opt Handle exists
        Park->>Runtime: Set instance gain
    end
 else Playback unavailable
    Runtime-->>Park: No handle
 end
```

## Choose an event boundary

An action can remain visible for dozens of frames. The scoring decision happens once at the end of a flight. This gives a precise location for the net sound. Put the crowd reaction beside it. A later draw only reads the score.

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

The kick routine decides which contact to play before clearing the charge. Moving the sound selection after that reset would lose the distinction between a lightly struck ball and a fully charged shot. Ordinary passes use a lower level.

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

The receiving routine distinguishes a planned reception from a turnover. A keeper intercepting a shot gets the save sound. A successful field challenge gets the steal sound. The check reads the previous owner before replacing it.

`Match.luau:36–42`

```luau
local function take(g:any,i:number)
    if g.receiver==i and g.owner==0 then g.sound('trap',.6)
    elseif g.players[i].role==0 then g.sound('save',.72)
    else g.sound('steal',.65) end
    g.owner=i
    g.lock=if i<=4 then 1.08 else .36
    g.warn,g.recover,g.react,g.charge,g.charging=0,0,0,0,false
```

**Key insight.** A direction button can remain down after a character reaches the fence. The runner should stop stepping there. Compare positions after collision and boundary handling. The distance actually covered controls both the visible gait and the audible steps.

`Match.luau:383–388`

```luau
local function animate(g:any,dt:number)
    for i,p in ipairs(g.players) do
        local dx,dz=p.x-p.prevX,p.z-p.prevZ
        p.prevX,p.prevZ=p.x,p.z
        local travel=length(dx,dz)
        local running=travel>.00001
```

The heading follows the shortest angular path. From 179 degrees to minus 179 degrees the direct subtraction gives minus 358 degrees. The sine and cosine describe the same direction as plus two degrees. The two argument arctangent returns that shorter angle. The clamp then limits rotation during one step.

`Match.luau:395–402`

```luau
local delta=target-p.face
local turn=if g.goal>0 then 3.3 else 14
p.face+=clamp(math.atan2(math.sin(delta),math.cos(delta)),-dt*turn,dt*turn)
p.shot=math.max(0,p.shot-dt)
p.recovery=math.max(0,p.recovery-dt)
local speed=if kicking then 0 else math.min(1,travel/(dt*5))
p.stride+=(speed-p.stride)*math.min(1,dt*16)
if p.stride<.001 then p.stride=0 end
```

The stride weight eases toward rest without discarding the running phase. The phase crosses a multiple of pi once per foot contact. Compare the integer parts before and after each change. A comparison with an exact angle would often miss the event between samples. Only the controlled player produces grass steps. That limits the number of overlapping sounds.

`Match.luau:403–409`

```luau
local old=p.run
p.run+=travel*(if travel>dt*8 then 1.7 else 2.22)
if i==g.active and not kicking and math.floor(p.run/math.pi)>math.floor(old/math.pi) then
    g.foot=g.foot%3+1
    g.sound(({'grass','grass2','grass3'})[g.foot],.21)
    if g.owner==i and g.foot~=2 then g.sound('bounce',.24) end
end
```

In [the street sequence](../media/street.mp4) the center of the group stays near the camera. Movement of the road supplies the distance. One cycle takes one second. Two steps occur per cycle. The target for each planted foot moves 0.8 units relative to the group in half a second. The road travels the same distance. The other leg swings forward while the planted knee adjusts.

`Avenue.wgsl:38–44`

```wgsl
let cycle=fract(phase/6.2831853+select(0.,.5,signSide>0.));
let swing=max(0.,cycle*2.-1.);
let lift=sin(swing*3.14159);
let dx=1.6*select(.25-cycle,.5*smoothstep(0.,1.,swing)-.25,cycle>.5);
let dy=1.08-drop-.22*lift;
let angle=acos(clamp(length(vec2(dx,dy))/1.08,.01,1.));
let thigh=atan2(dx,dy)+angle;
```

The foot target goes from 1.6 × 0.25 to 1.6 × −0.25. That is a change from +0.4 to −0.4. See `Avenue.wgsl:38–44,93–99` and `Field.luau:58–61`. The walking phase also includes 2.1 radians times the child’s index. Their feet do not land together.

The audio uses a representative pair of steps across the group. The three recordings alternate to soften repetition. Within each twelve-second street cycle the catch uses the same fractional cycle as the tossed ball. When that cycle wraps, the ball returns to its low point.

`Match.luau:308–319`

```luau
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
```

## Lab — recover skipped footsteps

At two contacts per second, predict four contacts in two seconds. The first catch occurs when 0.56t + 0.16 reaches one, at t = 1.5 seconds. This Python 3 experiment samples at 59 updates per second. It deliberately uses a rate that misses half-second boundaries.

```sh
python3 - <<'PY'
from math import floor
times = [k/59 for k in range(119)]
for rate, offset in [(2, 0), (.56, .16)]:
    phases = [rate*t+offset for t in times]
    equality = sum(p == floor(p) for p in phases[1:])
    edges = sum(floor(q) > floor(p) for p,q in zip(phases,phases[1:]))
    print(rate, equality, edges)
print(48000//24 * (62-56))
PY
```

The exact equality check finds two contacts and zero catches. Counting integer crossings recovers four contacts and one catch. One Boolean can represent only one crossing per update. The remake limits each step to 1/60 second. Even the faster contact phase advances by at most 2/60 cycles per step. A port that processes longer intervals should emit the difference of the two integer parts.

`Checks.luau:223–247`

```luau
test.case('single audio cues and repeated street contacts',function(expect)
    local g=M.new()
    local heard:{[string]:number}={}
    g.sound=function(name:string,gain:number)
        assert(gain>0 and gain<=1)
        heard[name]=(heard[name] or 0)+1
    end
    M.menu(g)
    M.advance(g,2.01)
    expect(heard.street).is(2)
    expect(heard.street2).is(1)
    expect(heard.street3).is(1)
    expect(heard.parkAir).is(1)
    expect(heard.trap).is(1)
    M.key(g,257,true)
    expect(heard.select).is(1)
    M.key(g,66,true)
    M.advance(g,.68)
    assert(not heard.perfect)
    M.advance(g,.05)
    expect(heard.perfect).is(1)
    M.advance(g,2)
    expect(heard.net).is(1)
    expect(heard.goal).is(1)
    expect(heard.perfect).is(1)
```

Run `rive . --test` to confirm actual callback counts. Hearing nothing with passing counts points further down the chain. Check bank initialization first. A missing asset triggers the assertion in Park. A missing playback handle instead skips gain assignment. A test callback bypasses both. The floor calculation takes the whole number of cycles completed. A change from 0.99 to 1.02 crosses one boundary even though neither number equals one. The final Python output gives the 12,000 audio frames between the two recorded events below.

## Reproduce the clips

Run the script below from the project root with Rive, Cargo, Python and FFmpeg available. It temporarily copies design/Capture.luau into the project root. It stops if that name already exists. The script renders both scenes when no scene argument is given. It replaces the local diagnostic films. Reserve space for just over one gigabyte of raw street frames plus the Rust build.

```sh
sh design/clip.sh
```

`design/Capture.luau:14–33`

```luau
for frame=0,(if scene=='street' then 287 else 143) do
    index=frame
    if scene=='match' then
        if frame==0 then M.key(g,257,true)
        elseif frame==7 then M.key(g,262,true)
        elseif frame==22 then M.key(g,264,true); M.key(g,32,true)
        elseif frame==30 then M.key(g,264,false)
        elseif frame==35 then M.key(g,262,false)
        elseif frame==40 then M.key(g,66,true) end
    elseif frame==144 then M.key(g,78,true) end
    Field.pack(g,data)
    for row=0,3 do
        local hex=''
        for i=row*76,row*76+75 do
            hex..=string.format('%02x',buffer.readu8(data,i))
        end
        print('POSE '..scene..' '..hex)
    end
    M.advance(g,1/24)
end
```

The test supplies input at 24 displayed frames per second. Match.advance splits each interval into steps of at most one sixtieth of a second. The capture stores a 304 byte block at each display boundary. It records sound names with the containing frame index. In the match capture, the perfect strike appears at index 56. The net and goal appear at index 62. Six frames give a quarter second between the sounds.

```mermaid
flowchart TD
 A[Recorded controls] --> B[Match simulation]
 B --> C[Uniform blocks]
 B --> D[Sound log]
 C --> E[Native graphics renderer]
 D --> F[Decode sources and mix]
 E --> G[Video track]
 F --> H[Audio track]
 G --> I[MP4]
 H --> I
```

At 48,000 samples per second and 24 pictures per second each picture spans 2,000 samples. The mixer starts each sound at that multiple and adds the scaled samples. It truncates a cue at the film boundary. The final lines that encode the movie run only if the corresponding silent video exists. It checks the largest absolute amplitude before converting to signed 16 bit data. The capture packs the picture before advancing. A cue during that advance receives the earlier frame index. The next image therefore shows the resulting change. The event time can differ from the simulation by up to one picture interval.

`design/mix.py:14–24`

```python
    start = int(frame)*2000
    for i,sample in enumerate(samples[name][:len(mix)-start],start):
        mix[i] += sample*float(gain)
peak = max(map(abs,mix))
assert 0 < peak < 32768,peak
with wave.open(str(build/(scene+'.wav')),'wb') as out:
    out.setparams((1,2,48000,0,'NONE',''))
    out.writeframes(array.array('h',map(round,mix)).tobytes())
print(scene,'peak',round(peak/32768,3))
if (build/(scene+'.mp4')).exists():
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',build/(scene+'.mp4'),'-i',build/(scene+'.wav'),'-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',root/'design'/(scene+'.mp4')],check=True)
```

These movies test the event sequence, source files and offline mix. They omit the live Rive overlay and the audio device. A listening test in the running preview must still check output level and delay. See [the tests](25-testing.md) for the control cases and [the rendering experiment](26-measure.md) for the cost of recording a frame.

