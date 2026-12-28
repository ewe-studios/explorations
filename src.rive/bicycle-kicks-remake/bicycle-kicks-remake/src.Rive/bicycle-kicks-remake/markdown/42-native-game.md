# How a dribble turns into a bicycle kick

The CPU decides who has the ball. It advances a small clock, moves players and settles possession before the GPU draws the result. Follow a single run starting with Enter and Right.

![The striker carrying the ball in the live game](../media/native-run.png)

## Turn buttons into intentions

`native/src/main.rs` lines 20–41

```rust
fn key(k: K) -> Option<Action> {
    use Action::*;
    Some(match k {
        K::ArrowLeft => Left,
        K::ArrowRight => Right,
        K::ArrowUp => Up,
        K::ArrowDown => Down,
        K::Enter | K::NumpadEnter => Start,
        K::Escape => Menu,
        K::KeyN => Night,
        K::KeyM => Mute,
        K::KeyP => Pause,
        K::KeyS => Pass,
        K::KeyD => Shoot,
        K::KeyW => Through,
        K::KeyA => Lob,
        K::KeyB => Bike,
        K::Space => Burst,
        K::KeyC => Switch,
        _ => return None,
    })
}
```

Holding a direction changes a persistent input. Pressing B starts an action when we own the ball. Sending a fresh press every redraw would keep restarting the windup. The keyboard path filters repeated key events. A controller can send the same intentions through another mapping.

`native/src/main.rs` lines 321–345

```rust
WindowEvent::Focused(f) => {
    self.focused = f;
    if !f && !self.smoke {
        self.game.clear_input();
        self.stick = Vec2::ZERO;
        self.pointer = Pointer::default();
        if !self.game.menu && !self.game.over() {
            self.game.paused = true;
        }
        if let Some(a) = &mut self.audio {
            a.update(true, &[]);
        }
    }
}
WindowEvent::KeyboardInput { event, .. } if !event.repeat => {
    if let PhysicalKey::Code(code) = event.physical_key {
        if code == K::F9 && event.state.is_pressed() {
            self.screen = true;
        }
        if let Some(a) = key(code) {
            self.pad = false;
            self.game.action(a, event.state.is_pressed());
        }
    }
}
```

Focus loss is a useful failure test. Press and hold Shoot, switch applications and release the key there. The game may never see that release. Clearing input and pausing protects the next possession. Resume deliberately.

```mermaid
flowchart TD
  A[Device events] --> B[Action and held state]
  B --> C[Redraw adds elapsed seconds]
  C --> D{Whole step available?}
  D -->|yes| E[Move and resolve possession]
  E --> F[Subtract one step]
  F --> D
  D -->|no| G[Consume cues and draw]
```

## Why one frame may contain two turns

`Match.luau` lines 413–421

```luau
function M.advance(g:any,dt:number)
    while dt>0 do
        local h=math.min(dt,1/60)
        step(g,h)
        if not g.intro then animate(g,h) end
        dt-=h
    end
end
return M
```

`native/src/game.rs` lines 4–6

```rust
pub const DT: f32 = 1. / 120.;
const GROUND: f32 = 0.22;
const LIMIT: V = V::new(15.4, 8.7);
```

Compare the Luau subdivision with the accumulator in [the native redraw](41-native-port.md). DT means the duration of one tick. At 120 ticks per second each tick lasts about 8.333 milliseconds. A redraw after 20 milliseconds runs two ticks and carries about 3.333 milliseconds forward. The next 5 milliseconds can finish a third tick.

A quarter-second stall contributes at most 100 milliseconds. We give up 150 milliseconds to limit catch-up work. The display can repeat a pose when no tick completes. Several ticks can also see one recent button state. A fixed clock alone cannot reconstruct when each press happened during a stall.

## Why the defender can miss

`native/src/game.rs` lines 39–48

```rust
fn steer(&mut self, dest: V, speed: f32) {
        let delta = dest - self.pos;
        let desired = delta.normalize_or_zero() * speed.min(delta.length() * 15.);
        self.vel += (desired - self.vel).clamp_length_max(DT * 52.);
        self.pos = (self.pos + self.vel * DT).clamp(-LIMIT, LIMIT);
        if self.vel.length() > 0.15 {
            self.dir = self.vel.normalize();
        }
    }
}
```

Subtract position from destination to obtain a direction and distance. Normalization keeps the direction and makes its length one. The zero variant returns zero when the player has arrived. Multiplying distance by fifteen reduces the allowed speed near the destination.

Start at rest with a distant target and a speed cap of six. The largest velocity change is 52 divided by 120, about 0.433 field units per second. The first displacement is only 0.433 divided by 120, about 0.00361 units. A player turning around must first lose forward speed.

`native/src/game.rs` lines 471–498

```rust
fn defend(&mut self) {
    decay(&mut self.react);
    if self.react == 0. && self.warn == 0. && self.recover == 0. {
        self.react = 0.29;
        self.mark = self.nearest(5);
        self.read = self.ball;
    }
    let defender = &mut self.players[self.mark];
    if self.warn > 0. {
        decay(&mut self.warn);
        // Commit to the last observed ball position. Acceleration consumes part of the lunge.
        defender.steer(self.read, if self.warn > 0.155 { 0.4 } else { 6. });
        if self.warn == 0. {
            self.recover = 0.94;
            if self.burst == 0. && self.lock == 0. && defender.pos.distance(self.ball) < 1.22 {
                self.take(self.mark);
            }
        }
    } else if self.recover > 0. || self.lock > 0.55 {
        defender.vel = V::ZERO;
    } else if defender.pos.distance(self.ball) < 1.9 {
        self.warn = 0.34;
        self.read = self.ball;
        defender.vel = V::ZERO;
    } else {
        defender.steer(self.read, 3.65);
    }
}
```

```mermaid
stateDiagram-v2
  [*] --> Pursue
  Pursue --> Warning: Close and eligible
  Warning --> Commit: At most 155 ms left
  Commit --> Possession: In reach and unprotected
  Commit --> Recover: Miss or burst
  Recover --> Pursue: Recovery expires
```

Find the two assignments to `read`. During pursuit the defender refreshes a remembered ball position roughly every 290 milliseconds when eligible. Entering the warning records the position again. The remaining 340 milliseconds use this frozen target. A sideways move now creates space.

The warning starts below 1.9 units. Success requires less than 1.22 at the final check. At exactly 1.22 the attacker keeps possession. A burst or remaining protection also prevents a steal. After a miss the defender spends 0.94 seconds recovering.

Our [earlier 100 millisecond lunge](../media/trace-tackle.log) stopped about 1.437 units away in a stationary test. At six units per second an instant start could cover 0.6 units. Acceleration from rest gives only about 0.282 over twelve ticks. Sum the twelve speeds from 0.433 through 5.2 and divide by 120. The final 155 millisecond commitment gives the defender time to reach a stationary ball while preserving a visible warning.

## Choose a teammate or turn upside down

`native/src/game.rs` lines 435–454

```rust
Bike if self.ours() => {
    self.wind = 0.7;
    self.charging = false;
    self.charge = 0.;
    self.sound("bounce", 0.58);
    let i = self.active;
    self.players[i].aim = (self.goal_point(i) - self.players[i].pos).to_angle();
}
Pass | Through | Lob if self.ours() => {
    let aim = self.axis();
    let score = |i: usize| {
        let p = self.players[i].pos;
        let d = p - self.ball;
        p.x - 0.15 * d.length() + aim.dot(d.normalize_or_zero()) * 8.
    };
    let to = (1..4)
        .filter(|&i| i != self.active)
        .max_by(|&a, &b| score(a).total_cmp(&score(b)));
    self.kick(to, a);
}
```

The dot product multiplies corresponding coordinates and adds them. For unit directions it gives one straight ahead, zero sideways and minus one directly behind. With the ball at the origin and aim right, a teammate at (4, 0) earns 4 minus 0.6 plus 8, or 11.4. One at (0, 4) earns minus 0.6. Without directional input the aim bonus vanishes. The receiver search skips the keeper and the active player.

B sets a 0.7 second timer. During the first half of the animation the shader can already turn the body while the game still owns the ball. Inspect the actual transition into flight.

`native/src/game.rs` lines 643–677

```rust
fn simulate(&mut self) {
    if self.goal > 0. {
        decay(&mut self.goal);
        if self.goal == 0. {
            self.kickoff(self.practice || self.last >= 4);
        }
        return;
    }
    if !self.playing || self.over() {
        return;
    }
    if !self.practice {
        decay(&mut self.time);
    }
    for t in [
        &mut self.lock,
        &mut self.cool,
        &mut self.burst,
        &mut self.flash,
        &mut self.recover,
        &mut self.press,
    ] {
        decay(t);
    }
    if self.wind > 0. {
        decay(&mut self.wind);
        let p = self.players[self.active];
        self.ball = self
            .ball
            .lerp(p.pos + V::from_angle(p.aim) * 0.59, DT * 10.);
        self.height = 0.3 + 2.1 * ((0.7 - self.wind) * 2.7).sin();
        if self.wind == 0. {
            self.kick(None, Action::Bike);
        }
    } else {
```

![The kick midway through the animation](../media/native-flip.png)

`native/src/game.rs` lines 607–642

```rust
fn fly(&mut self) {
    let Some(f) = self.flight.as_mut() else {
        return;
    };
    f.elapsed += DT;
    let t = (f.elapsed / f.duration).min(1.);
    self.ball = f.start.lerp(f.end, t);
    self.height = f.height * (1. - t) + GROUND * t + 4. * t * (1. - t) * f.arc;
    if !self.practice {
        for (i, p) in self.players.iter().enumerate() {
            let (high, radius) = if i.is_multiple_of(4) {
                (2., 1.28)
            } else {
                (1.2, 0.67)
            };
            if side(i) != side(self.last)
                && self.height < high
                && p.pos.distance(self.ball) < radius
            {
                self.take(i);
                return;
            }
        }
    }
    if t >= 1. {
        if let Some(j) = f.target {
            self.take(j);
        } else {
            self.flight = None;
            self.score[usize::from(self.ball.x < 0.)] += 1;
            self.goal = 2.5;
            self.sound("net", 0.65);
            self.sound("goal", 0.72);
        }
    }
}
```

Read `t` as the fraction of the trip completed. Lerp means move that fraction along the line between two points. The extra height multiplier is four times t times the remaining fraction. It gives zero at either end and one halfway. At a quarter it gives 0.75. A high release also contributes its own declining height.

Check interception before declaring a goal. At height 1.5 a field player cannot reach the ball. A keeper within 1.28 units can. Two eligible opponents resolve in array order. Practice skips the check. An uninterrupted shot scores at its chosen endpoint. This simplified rule has no continuous collision test against a post.

`native/src/game.rs` lines 691–702

```rust
pub fn step(&mut self) {
    if self.paused {
        return;
    }
    self.dark += (self.night as u8 as f32 - self.dark) * DT * 5.;
    self.clock += if self.goal > 1.86 { DT * 0.32 } else { DT };
    decay(&mut self.air);
    if self.air == 0. {
        self.sound("parkAir", 0.55);
        self.air = 5.6;
    }
    if self.menu {
```

**Key insight.** A celebration can slow the animation clock to 32 percent while timers still count simulation ticks. Slowing the entire event loop would also delay input handling and audio delivery. Trace the resulting [pose rows](43-native-gpu.md) or [reproduce the run](46-native-lab.md).
