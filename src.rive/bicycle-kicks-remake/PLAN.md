# Sunbreak Park

Original local Rive game based on the approved 4v4 brief. The [Realm reference](https://rive.app/realm/?post=bicycle-kicks-d6xg4v) was unavailable. All layout and colour choices below are original.

```
  SUN 0   01:30   0 TIDE                             DAY / NIGHT
   skyline     clouds    trees    lights    perimeter fence
                   o               •
  | goal |     o         ◉     •           •      | goal |
                   o               •
      tap turf to run                     PASS   SHOOT   BIKE
```

Use a 1280 × 720 sideline view, perspective pitch, projected articulated figures, cream lines, striped green turf, coral Sun vs cobalt Tide, lemon selection and midnight ink. Bold italic score, compact timer and action labels. Stage day and night captures after verification.

Tap or drag on turf to run. Pass switches control on reception. Shoot for the far corner or pop the ball up and scissor kick. Opponents press and shoot, teammates support, keepers defend. Track the ball, punch in on impact, slow the scorer's jump, reset for kickoff. Test both lighting modes, passes, goals, full time and restart with headless commands.

## Gameplay reference update

![Sideline and controls at 4.5 seconds](design/reference.jpg)

Still from the owner's offline gameplay clip credited in its filename to Guido Rosso. The clip at 4.5 s suggests a lower, closer sideline, teal against red, yellow selection, warm houses and foreground shade. At 19–22 s the sky changes to violet and the camera closes on the finish. Use arrow movement, S pass, W through, D shoot, A lob, Space burst and N lighting. Add B for a dedicated bicycle kick. Keep pointer play. These supersede the initial team colours and framing.

## Offline reference

Use a separate local CLI project in offline/ to load the owner-supplied 81d175dc… file via Context.decodeFile. Keep the main match independent. Load only embedded content and forward input. Online services are outside the offline target.

## Proposed visual rebuild • pending approval

The current vector view misses the reference. Keep the match simulation separate from the offline player. Replace the renderer in the root with a native Rive GPU canvas. First compare one live day frame and one night frame against these supplied stills before tuning the rest.

| Reference | Required visual result |
|---|---|
| ![Day](design/reference.jpg) | A low sideline camera looks across detailed grass. Preserve the cafe and receding street, foliage shadows, overhead wires, skyline, clouds and warm directional light. Draw a small paper score and slim control strip. |
| ![Run](design/shot-17.5.jpg) | Use depth-tested skinned meshes with distinct hair, facial features, shorts, jersey folds and shoes. Animate hip rotation, opposite arm swing and planted foot contact. Attach a ground shadow and selection ring. |
| ![Night](design/shot-19.jpg) | Blend to a violet sky and deep blue grass. Give windows and floodlights warm halos and keep player silhouettes distinct. |
| ![Impact](design/shot-22.5.jpg) | Cut behind the goal on impact. Pin the edge of the net. Send a damped wave through its interior and add speed strokes on contact. |
| ![Celebration](design/shot-24.5.jpg) | Slow the jump, refocus on the scorer and blur the distant park. |

1. Inspect the supplied geometry, material and texture data. Reuse compatible assets from this local file. Keep the game simulation editable and independent of the player.
2. Implement a perspective camera, ground, depth and light passes. Check occlusion from both goals. Render a match frame at 1280 × 720 in Rive.
3. Add skinned players, contact shadows and ball effects. Check near and far leg motion, pass release, bicycle strike and landing in a frame sequence.
4. Compare day, night and the finish with the stills above. Verify gameplay and capture the result on a Metal-enabled host. Never substitute the supplied video or the offline player for the remake.

## Street introduction • approved and implemented

The previous 3D rebuild was approved in chat. The new start screen is a separate addition.

![Six frames from the supplied clip](design/walk.jpg)

Open on a moving street scene. Use the supplied player, backpack, bicycle and town geometry with original staging. Frame the kids close enough to read their motion. Follow the group from behind and to the side. Use asynchronous footfalls, opposite arm swings, moving bags, turning wheels and a juggling ball. Use depth-tested street objects, moving shadows, distant scenery and a foreground layer to demonstrate parallax.

Show Sunbreak Park, Quick Match, Free Practice and a day/night toggle. Allow a click or Enter to start, and Esc to return. Keep practice free of tackles. Do not launch the original inside the remake. Check street frames at multiple phases and a kickoff transition. Document how the intro works and what differs from the recording.

## Local verification

The street addition was approved in chat. The native renderer produced these views from the same shaders and saved simulation inputs. They precede Rive text and controls. The Metal preview remains unverified in this session.

![Street at one second](design/street.png)
![Street at five seconds](design/stroll.png)
![Night at nine seconds](design/street-night.png)
![Dribble and cut](design/cut.png)
![Goal](design/net.png)
![Scorer](design/celebrate.png)

See the [engineering guide](src.Rive/bicycle-kicks-remake/markdown/README.md) for playback and measurements.

## Motion and audio revision

![Current walk and bicycle](design/street.png)
![Current running pose](design/cut.png)
![Current kick](design/strike.png)

Keep the supplied models. Fix foot sliding, abrupt stops, side-only facing and the sudden return to standing after a kick. Match steps to distance, rotate toward the actual travel direction, blend knees, ankles, torso and arms through contact and recovery. Check a moving sequence including turns and a strike.

Add sound using the supplied game's embedded FLAC effects. Connect street steps, selection, grass, touches, possession changes, kick, burst, bicycle, net and goal to game actions. Keep repeated sounds quiet, avoid triggering them every frame and test the events separately from device playback. No music.

For the existing clipping defect, center the complete 1280 by 720 play area at the largest uniform scale that fits both dimensions. Invert this transform for input. Test the remake and local host at multiple sizes.

The motion and audio revision was approved in chat. [Street playback](design/street.mp4) and [match playback](design/match.mp4) show the native graphics layer with an offline mix of the simulated sound events. The remake includes 16 FLAC effects and a WAV selection sound. See the [sound chapter](src.Rive/bicycle-kicks-remake/markdown/24a-sound.md) for capture steps.

## Standalone Rust and wgpu game · 2026-12-28

Approved by the owner in chat. This extends the original Sunbreak Park game and preserves both Rive projects and the measurement example. The playable binary will run without Rive, Luau, a video player, recorded poses or a network connection.

### Visual targets

These screenshots were captured from the editable game for this plan. They establish menu placement, screen margins, pitch scale and the active player marker. The native build must produce its own captures from live inputs.

![Walking street menu with both mode choices](design/native-reference/menu.png)
![Sideline camera during a rightward dribble](design/native-reference/dribble.png)
![Bicycle kick pose and lighting reference](design/strike.png)

### What the player can do

* Open a resizable native window on the animated street. Choose Quick Match or Free Practice. Change lighting with N. Return with Escape. Keep the full pitch view and controls visible in narrow, tall and wide windows.
* Play a 90-second 4v4 match with teammates, keepers, possession, interceptions, goals, kickoffs, full time and rematches. Practice gives the player room to move and try kicks without a countdown.
* Steer with arrows or drag on the pitch. S passes or holds defensive pressure. W plays through, A lobs, D charges and shoots on release, B performs a bicycle kick, Space bursts and C switches defenders. Provide equivalent gamepad controls and on-screen prompts.
* Keep dribbling responsive through turns. Use finite acceleration, delayed defensive reactions, limited tackle reach and recovery. Opponents pursue the ball through their own decisions. The first movement from kickoff must allow a controlled dribble.
* Drive foot motion from travel, face the direction of play, follow the ball with the sideline camera and show kick anticipation, impact effects, slow motion and celebration. Trigger the existing local sound effects from live events. Offer mute and handle missing audio devices.

### Build and verification

1. Add an independent Cargo package under native/ using winit and wgpu. Reuse the local models, textures, fonts, sounds and shaders. Keep meshes resident and upload the current scene parameters from Rust each frame. Fit a 1280 by 720 composition uniformly and apply the inverse mapping to pointer input.
2. Port the simulation into Rust with fixed steps, input transitions, separate match and presentation clocks, and a bounded catch-up loop. Clear held inputs on focus loss. Make the menu, pitch, HUD, effects and audio respond to the same state.
3. Test movement, retained possession, defensive timing, passes, shot releases, goals, bicycle recovery, restarts, audio events, lighting and viewport mapping. Compare representative results with the existing game tests. Exercise keyboard, pointer and controller mappings, recording which devices were available.
4. Run the real Metal window. Capture the street and gameplay at multiple sizes, verify visible motion and input-driven changes, and check frame timing during live play. Preserve the separate benchmark for GPU comparisons. Document launch commands, controls and verification results, then leave the playable game running for the owner.

### Native implementation and verification

The owner approved the standalone plan on December 28. The [native game and controls](native/README.md) are now available. The Mac build embeds its assets and requires no recorded frames. The measurement harness remains separate.

[Street](build/native-menu.png) · [Dribble](build/native-run.png) · [Bicycle](build/native-flip.png) · [Goal](build/native-goal.png) · [Night](build/native-night.png)

The packaged application ran on Apple M5 Metal. The scripted window check reported 230 frames in 3.91 seconds including screenshot readbacks and resizing. It exercised 2048 × 1152, 1540 × 1200, 1454 × 1698 and 2080 × 960 surfaces. This is a functional test with a fixed simulation interval. It does not measure GPU parity with Rive. All 21 native tests and 20 Rive tests passed. Clippy passed with warnings denied. The audio device opened and the 17 effects decoded. No physical gamepad was attached. Controller mappings were unit tested.
