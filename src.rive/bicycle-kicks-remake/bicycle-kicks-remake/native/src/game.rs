use glam::{Vec2 as V, vec2 as v};
use std::f32::consts::{PI, TAU};

pub const DT: f32 = 1. / 120.;
const GROUND: f32 = 0.22;
const LIMIT: V = V::new(15.4, 8.7);
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Action {
    Left,
    Right,
    Up,
    Down,
    Start,
    Menu,
    Pass,
    Through,
    Lob,
    Shoot,
    Bike,
    Burst,
    Switch,
    Night,
    Mute,
    Pause,
}
#[derive(Clone, Copy, Default)]
pub struct Player {
    pub pos: V,
    pub dir: V,
    vel: V,
    face: f32,
    stride: f32,
    run: f32,
    shot: f32,
    recover: f32,
    aim: f32,
}
impl Player {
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
#[derive(Clone, Copy)]
pub struct Flight {
    pub start: V,
    end: V,
    height: f32,
    pub target: Option<usize>,
    elapsed: f32,
    duration: f32,
    arc: f32,
}
pub struct Game {
    pub menu: bool,
    pub practice: bool,
    pub playing: bool,
    pub paused: bool,
    pub muted: bool,
    pub night: bool,
    pub clock: f32,
    pub time: f32,
    pub score: [u32; 2],
    pub dark: f32,
    pub players: [Player; 8],
    pub owner: Option<usize>,
    pub active: usize,
    pub last: usize,
    pub ball: V,
    pub height: f32,
    pub flight: Option<Flight>,
    pub power: bool,
    pub goal: f32,
    pub wind: f32,
    pub flash: f32,
    pub impact: V,
    pub burst: f32,
    pub cool: f32,
    pub charging: bool,
    pub charge: f32,
    pub warn: f32,
    pub mark: usize,
    pub read: V,
    pub cam: V,
    pub zoom: f32,
    pub sounds: Vec<(&'static str, f32)>,
    lock: f32,
    react: f32,
    recover: f32,
    press: f32,
    air: f32,
    foot: usize,
    held: bool,
    keys: [bool; 4],
    pub stick: V,
    pub dest: Option<V>,
}
fn side(i: usize) -> f32 {
    if i < 4 { 1. } else { -1. }
}
fn decay(t: &mut f32) {
    *t = (*t - DT).max(0.);
}
impl Default for Game {
    fn default() -> Self {
        let mut g = Self {
            menu: true,
            practice: false,
            playing: false,
            paused: false,
            muted: false,
            night: false,
            clock: 0.,
            time: 90.,
            score: [0; 2],
            dark: 0.,
            players: [Player::default(); 8],
            owner: None,
            active: 3,
            last: 3,
            ball: V::ZERO,
            height: GROUND,
            flight: None,
            power: false,
            goal: 0.,
            wind: 0.,
            flash: 0.,
            impact: V::ZERO,
            burst: 0.,
            cool: 0.,
            charging: false,
            charge: 0.,
            warn: 0.,
            mark: 7,
            read: V::ZERO,
            cam: V::ZERO,
            zoom: 1.,
            sounds: Vec::new(),
            lock: 0.,
            react: 0.,
            recover: 0.,
            press: 0.,
            air: 0.,
            foot: 0,
            held: false,
            keys: [false; 4],
            stick: V::ZERO,
            dest: None,
        };
        g.kickoff(true);
        g
    }
}
impl Game {
    pub fn ours(&self) -> bool {
        matches!(self.owner, Some(0..=3))
    }
    pub fn defending(&self) -> bool {
        matches!(self.owner, Some(4..=7))
    }
    pub fn over(&self) -> bool {
        self.time <= 0. && self.goal <= 0. && self.flight.is_none() && self.wind <= 0.
    }
    fn sound(&mut self, s: &'static str, volume: f32) {
        if !self.muted {
            self.sounds.push((s, volume));
        }
    }
    pub(crate) fn kickoff(&mut self, ours: bool) {
        self.players = std::array::from_fn(|i| {
            let d = side(i);
            let pos = [
                v(-14.6, 0.),
                v(-4.8, -5.),
                v(-4.8, 5.),
                v(if (i < 4) == ours { -0.6 } else { -5.3 }, 0.),
            ][i % 4]
                * d;
            Player {
                pos,
                dir: v(d, 0.),
                face: if i < 4 { 0.22 } else { PI - 0.22 },
                ..Player::default()
            }
        });
        self.active = 3;
        self.last = if ours { 3 } else { 7 };
        self.owner = Some(self.last);
        self.ball = V::ZERO;
        self.height = GROUND;
        self.flight = None;
        self.power = false;
        self.cam = V::ZERO;
        self.zoom = 1.;
        self.dest = None;
        self.wind = 0.;
        self.flash = 0.;
        self.cool = 0.;
        self.burst = 0.;
        self.warn = 0.;
        self.mark = 7;
        self.react = 0.;
        self.press = 0.;
        self.lock = if ours { 1.28 } else { 0.53 };
        self.recover = 0.;
        self.charge = 0.;
        self.charging = false;
    }
    pub fn clear_input(&mut self) {
        self.keys = [false; 4];
        self.dest = None;
        self.stick = V::ZERO;
        self.held = false;
        self.press = 0.;
        self.charge = 0.;
        self.charging = false;
    }
    fn start(&mut self) {
        self.clear_input();
        self.menu = false;
        self.paused = false;
        self.time = 90.;
        self.score = [0; 2];
        self.clock = 0.;
        self.playing = false;
        self.goal = 0.;
        self.kickoff(true);
        self.sound("select", 0.65);
    }
    fn take(&mut self, i: usize) {
        let cue = if self.flight.is_some_and(|f| f.target == Some(i)) {
            "trap"
        } else if i.is_multiple_of(4) {
            "save"
        } else {
            "steal"
        };
        self.sound(cue, 0.65);
        self.owner = Some(i);
        self.flight = None;
        self.power = false;
        self.lock = if i < 4 { 1.08 } else { 0.36 };
        self.warn = 0.;
        self.recover = 0.;
        self.react = 0.;
        self.charge = 0.;
        self.charging = false;
        if i < 4 {
            self.active = i;
            self.dest = None;
        }
    }
    fn goal_point(&self, i: usize) -> V {
        v(
            16.1 * side(i),
            if self.players[i].pos.y >= 0. {
                -2.05
            } else {
                2.05
            },
        )
    }
    fn kick(&mut self, to: Option<usize>, kind: Action) {
        let Some(i) = self.owner.take() else { return };
        let power = kind == Action::Bike;
        let lob = kind == Action::Lob;
        let lead = kind == Action::Through;
        let mut end = to
            .map(|j| self.players[j].pos)
            .unwrap_or_else(|| self.goal_point(i));
        if to.is_none() && i < 4 && self.axis().y.abs() > 0.35 {
            end.y = self.axis().y.signum() * 2.12;
        }
        if lead {
            end.x = (end.x + 3. * side(i)).clamp(-14., 14.);
        }
        let delta = end - self.ball;
        let speed = if to.is_some() {
            26.
        } else if power {
            38.
        } else {
            21. + 14. * self.charge
        };
        let duration = (delta.length() / speed).max(if lob || lead { 0.52 } else { 0.12 });
        self.flight = Some(Flight {
            start: self.ball,
            end,
            target: to,
            elapsed: 0.,
            duration,
            height: self.height,
            arc: if lob {
                3.
            } else if to.is_some() {
                0.45
            } else if power {
                0.65
            } else {
                1.25
            },
        });
        self.last = i;
        self.power = power;
        self.players[i].aim = delta.to_angle();
        if power {
            self.players[i].recover = 0.56;
        } else {
            self.players[i].shot = 0.34;
        }
        self.sound(
            if power || self.charge > 0.85 {
                "perfect"
            } else {
                "kick"
            },
            if to.is_some() { 0.56 } else { 0.83 },
        );
        self.charging = false;
        self.charge = 0.;
        self.warn = 0.;
        self.flash = if power { 0.58 } else { 0.27 };
        self.impact = self.ball;
    }
    fn nearest(&self, first: usize) -> usize {
        (first..first + 3)
            .min_by(|&a, &b| {
                self.players[a]
                    .pos
                    .distance_squared(self.ball)
                    .total_cmp(&self.players[b].pos.distance_squared(self.ball))
            })
            .unwrap()
    }
    pub fn axis(&self) -> V {
        let [l, r, u, d] = self.keys.map(|k| if k { 1. } else { 0. });
        (self.stick + v(r - l, d - u)).clamp_length_max(1.)
    }
    pub fn action(&mut self, a: Action, down: bool) {
        use Action::*;
        if down {
            match a {
                Mute => {
                    self.muted = !self.muted;
                    self.sounds.clear();
                    return;
                }
                Night => {
                    self.night = !self.night;
                    self.sound("select", 0.42);
                    return;
                }
                Menu => {
                    self.clear_input();
                    self.menu = true;
                    self.practice = false;
                    self.paused = false;
                    self.clock = 0.;
                    return;
                }
                Pause if !self.menu => {
                    self.clear_input();
                    self.paused = !self.paused;
                    return;
                }
                _ => {}
            }
        }
        if self.menu {
            if down {
                match a {
                    Left | Right => {
                        self.practice = a == Right;
                        self.sound("select", 0.42);
                    }
                    Start | Burst => self.start(),
                    _ => {}
                }
            }
            return;
        }
        if self.paused {
            if down && a == Start {
                self.paused = false;
            }
            return;
        }
        if let Some(i) = [Left, Right, Up, Down].iter().position(|k| *k == a) {
            self.keys[i] = down;
            self.dest = None;
            if down {
                self.playing = true;
            }
            return;
        }
        if a == Pass {
            self.held = down;
        }
        if self.over() {
            if down && a == Start {
                self.start();
            }
            return;
        }
        if self.goal > 0. || self.wind > 0. || self.time <= 0. {
            return;
        }
        if !down {
            if a == Shoot && self.charging && self.ours() {
                self.kick(None, Shoot);
            }
            return;
        }
        self.playing = true;
        match a {
            Burst if self.cool <= 0. => {
                self.burst = 0.43;
                self.cool = 1.65;
                self.sound("dash", 0.7);
            }
            Switch if self.defending() => {
                self.active = self.nearest(1);
                self.dest = None;
            }
            Pass if self.defending() => self.press = 0.2,
            Shoot if self.ours() => {
                self.charging = true;
                self.charge = 0.;
            }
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
            _ => {}
        }
    }
    pub fn project(&self, pos: V, h: f32) -> V {
        let d = pos - self.cam;
        v(640., 415.) + v(d.x * 60., d.y * 19. - h * 60.) * (self.zoom / (1. - d.y / 38.))
    }
    pub fn target(&mut self, p: V) {
        let y = (p.y - 415.) / self.zoom;
        let z = y / (19. + y / 38.).max(1.);
        self.dest = Some(
            (self.cam + v((p.x - 640.) * (1. - z / 38.) / (60. * self.zoom), z))
                .clamp(-LIMIT, LIMIT),
        );
        self.playing = true;
    }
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
    fn control(&mut self) {
        let ours = self.ours();
        if self.owner.is_some() {
            let axis = self.axis();
            let chase = self.defending() && (self.held || self.press > 0.);
            let p = &mut self.players[self.active];
            let dest = if chase {
                self.ball
            } else if axis.length_squared() > 0. {
                p.pos + axis
            } else {
                self.dest.unwrap_or(p.pos)
            };
            let speed = if self.burst > 0. {
                10.6
            } else if ours {
                5.9
            } else {
                6.7
            };
            let speed = if !chase && axis.length_squared() > 0. {
                speed * axis.length()
            } else {
                speed
            };
            p.steer(dest, speed * if self.charging { 0.68 } else { 1. });
        }
        if ours && !self.practice {
            self.defend();
            if self.defending() {
                return;
            }
        }
        for (i, p) in self.players.iter_mut().enumerate() {
            let role = i % 4;
            let d = side(i);
            if self.practice && i >= 4 {
                p.steer(v(11. - (i - 4) as f32 * 3., -8.7), 5.);
            } else if let Some(f) = self.flight.filter(|f| f.target == Some(i)) {
                p.steer(f.end, 8.);
            } else if i == self.active || (ours && i == self.mark) {
                continue;
            } else if role == 0 {
                p.steer(
                    v(-14.65 * d, (self.ball.y * 0.5).clamp(-2., 2.)),
                    if self.power { 0.6 } else { 3.4 },
                );
            } else if self.owner == Some(i) {
                p.steer(
                    if p.pos.x > -5. {
                        v(
                            -6.,
                            if self.score[1].is_multiple_of(2) {
                                3.2
                            } else {
                                -3.2
                            },
                        )
                    } else {
                        v(-14., 0.)
                    },
                    3.85,
                );
            } else {
                let forward = if (i < 4) == ours { 4.8 } else { -4.6 };
                let mut z = [0., -5.7, 5.7, 0.][role] + self.ball.y * 0.16;
                if ours && i < 4 && (z - self.ball.y).abs() < 1.8 {
                    z = if self.ball.y > 0. { -3.8 } else { 3.8 };
                }
                p.steer(
                    v((self.ball.x * 0.63 + forward * d).clamp(-12., 12.), z),
                    if i < 4 { 4.4 } else { 2.75 },
                );
            }
        }
        let Some(i) = self.owner else { return };
        let p = self.players[i];
        let mut dir = p.dir;
        let mut reach = 0.46 + 0.21 * (1. - (p.run * 1.55).cos());
        if p.vel.length() < 0.15 {
            reach = 0.39;
            let away = p.pos - self.players[self.mark].pos;
            if ours && !self.practice && away.length() < 2.4 {
                dir = away.normalize_or_zero();
            }
        }
        let edge = v(15.94, 8.94);
        self.ball = self
            .ball
            .lerp((p.pos + reach * dir).clamp(-edge, edge), DT * 19.);
        self.height = GROUND + 0.052 * (p.run * 1.55).sin().abs() * p.stride;
        if !ours && self.lock == 0. {
            let close = self.players[self.active].pos.distance(self.ball);
            if close
                < if self.held || self.press > 0. {
                    1.72
                } else {
                    1.04
                }
            {
                self.take(self.active);
            } else if i == 4 {
                self.kick(Some(7), Action::Pass);
            } else if p.pos.x < -7. {
                self.kick(None, Action::Shoot);
            }
        }
    }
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
            if self.charging {
                self.charge = (self.charge + DT).min(1.);
                if self.charge >= 1. {
                    self.kick(None, Action::Shoot);
                }
            }
            let airborne = self.flight.is_some();
            self.control();
            if airborne {
                self.fly();
            }
        }
    }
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
            if (self.clock * 0.56 + 0.16).floor() > ((self.clock - DT) * 0.56 + 0.16).floor() {
                self.sound("trap", 0.32);
            }
            if (self.clock * 2.).floor() > ((self.clock - DT) * 2.).floor() {
                self.foot = (self.foot + 1) % 3;
                self.sound(["street", "street2", "street3"][self.foot], 0.16);
            }
            self.clock %= 12.;
            return;
        }
        if self.axis().length_squared() > 0. {
            self.playing = true;
        }
        let prev = self.players;
        let celebrating = self.goal > 0.;
        self.simulate();
        if celebrating && self.goal == 0. {
            return;
        }
        let close = self.goal > 0.;
        let replay = self.goal > 1.86;
        let focus = if close && !replay {
            self.players[self.last].pos
        } else {
            self.ball
        };
        self.cam = self.cam.lerp(
            if close && !replay {
                focus - v(0., 1.9)
            } else if close {
                focus
            } else {
                focus * v(0.82, 0.55)
            },
            DT * if close { 12. } else { 7. },
        );
        let zoom = if replay {
            2.2
        } else if close {
            1.75
        } else if self.wind > 0. {
            1.3
        } else {
            1.
        };
        self.zoom += (zoom - self.zoom) * DT * 6.;
        let scorer = self.players[self.last].pos;
        for (i, old) in prev.iter().enumerate() {
            let p = &mut self.players[i];
            let delta = p.pos - old.pos;
            let distance = delta.length();
            let kick = (self.owner == Some(i) && self.wind > 0.) || p.recover > 0. || p.shot > 0.;
            let target = if kick {
                p.aim
            } else if close {
                if i == self.last {
                    1.19
                } else {
                    (scorer - p.pos).to_angle()
                }
            } else if distance > 0.00001 {
                delta.to_angle()
            } else {
                p.face
            };
            let turn = DT * if close { 3.3 } else { 14. };
            p.face += ((target - p.face + PI).rem_euclid(TAU) - PI).clamp(-turn, turn);
            decay(&mut p.shot);
            decay(&mut p.recover);
            let speed = if kick {
                0.
            } else {
                (distance / (DT * 5.)).min(1.)
            };
            p.stride += (speed - p.stride) * DT * 16.;
            p.run += distance * if distance > DT * 8. { 1.7 } else { 2.22 };
            if i == self.active && !kick && (p.run / PI).floor() > (old.run / PI).floor() {
                self.foot = (self.foot + 1) % 3;
                self.sound(["grass", "grass2", "grass3"][self.foot], 0.22);
                if self.ours() && self.foot != 1 {
                    self.sound("bounce", 0.23);
                }
            }
        }
    }
    // WGSL uses three scene vec4s, then eight transforms and eight motion records.
    pub fn frame(&self) -> [[f32; 4]; 19] {
        let mut rows = [[0.; 4]; 19];
        if self.menu {
            rows[0] = [10. - 1.6 * self.clock, 0., 0., self.dark];
            rows[2][0] = self.clock;
            return rows;
        }
        rows[0] = [self.cam.x, self.cam.y, self.zoom, self.dark];
        rows[1] = [self.ball.x, self.height, self.ball.y, self.flash];
        rows[2] = [self.clock, self.active as f32, self.goal, self.wind];
        for (i, p) in self.players.iter().enumerate() {
            let flip = if self.wind > 0. && self.owner == Some(i) {
                1. - self.wind / 0.7
            } else if p.recover > 0. {
                2. - p.recover / 0.56
            } else {
                0.
            };
            let cheer = if i == self.last && self.goal > 0. {
                ((2.5 - self.goal) * PI / 2.5).sin()
            } else {
                0.
            };
            rows[i + 3] = [p.pos.x, p.pos.y, p.face, p.run];
            rows[i + 11] = [
                flip,
                cheer,
                p.stride,
                ((1. - p.shot / 0.34) * PI).sin().max(0.),
            ];
        }
        rows
    }
}
