# Sunbreak Park

A standalone local 4v4 arcade soccer game in Rust. Open **Sunbreak Park.app** in the project's build folder or start it from the project root.

```sh
./native/run.sh
```

The app starts on the street. Pick Quick Match for a 90-second game or Free Practice to dribble and shoot without pressure or a countdown. Move to start the clock. Your team wears teal and attacks right. A yellow arrow and ring mark the player you control. A red warning shows where the nearest defender intends to tackle. Cut across their path or burst away before contact.

| Action | Keyboard | Gamepad |
|---|---|---|
| Select mode and play | Left or Right, Enter | D-pad, A |
| Move | Arrow keys | Left stick or D-pad |
| Pass toward a teammate | S | A |
| Through pass | W | Y |
| Lob | A | LB |
| Shoot | Hold and release D | Hold and release X |
| Bicycle kick | B | B |
| Burst | Space | RB |
| Close down the ball carrier | Hold S | Hold A |
| Switch defender | C | LB |
| Pause or resume | P | Start |
| Return to street | Escape | Back |
| Day or night | N | Click right stick |
| Mute or unmute | M | Click left stick |
| Play again at full time | Enter | A |

Click or drag on the grass to steer. You can also click the menu, match controls and lighting or sound buttons. Use F9 to save a 1280 by 720 screenshot to Pictures. Losing focus pauses a match.

## Build and test

Run these commands from the project root. The scripts use the machine's Cargo registry and target defaults. They unset the two nightly-only codegen profile overrides for stable Cargo.

```sh
./native/package.sh
open "build/Sunbreak Park.app"
./native/run.sh --smoke
env -u CARGO_PROFILE_DEV_CODEGEN_BACKEND -u CARGO_PROFILE_UAT_CODEGEN_BACKEND cargo test --manifest-path native/Cargo.toml --locked --release
```

The macOS package is ad hoc signed for local play. It contains the art, meshes, sounds, fonts and shader sources in the executable. Rebuilding needs the source assets in the parent directory. The first build requires a Rust toolchain and Cargo dependency downloads. Playing the built game requires neither a network connection nor a Rive installation.

The simulation in [game.rs](src/game.rs) advances at 120 steps per second with at most 100 ms of catch-up. [main.rs](src/main.rs) translates keyboard, pointer and controller input into actions. [render.rs](src/render.rs) updates 304 bytes of live pose data for the shared scene shaders, draws a font atlas and effects, then fits the composed frame to the window. The same transform handles pointer input. [audio.rs](src/audio.rs) buffers 17 local effects and starts voices on simulation events.

The optional smoke test opens a real window, drives the normal game actions at fixed simulation intervals, requests two resizes and exits after checking possession and a goal. It saves five logical scene captures under build. These captures precede the window's fit transform. The automated test does not exercise a physical controller or verify what a listener hears.
