use crate::game::Game;
use glam::{Vec2 as V, vec2 as v};
use std::collections::HashMap;
use std::f32::consts::TAU;

const INK: u32 = 0x101b32ff;
const CREAM: u32 = 0xfffae4ff;
const MINT: u32 = 0x19f7cfff;
const GOLD: u32 = 0xffdd36ff;
const RED: u32 = 0xff554aff;
const TEAL: u32 = 0x009f98ff;
const SIZE: usize = 1024;
const PX: f32 = 84.;

#[derive(Clone, Copy, bytemuck::Pod, bytemuck::Zeroable)]
#[repr(C)]
pub struct Vertex {
    xy: [f32; 2],
    uv: [f32; 2],
    color: [u8; 4],
}
#[derive(Clone, Copy)]
struct Glyph {
    uv: V,
    wh: V,
    offset: V,
    advance: f32,
}
pub struct Hud {
    glyphs: HashMap<char, Glyph>,
    pub vertices: Vec<Vertex>,
}
impl Hud {
    pub fn new() -> (Self, Vec<u8>) {
        let font = fontdue::Font::from_bytes(
            include_bytes!("../../assets/Bangers.ttf") as &[u8],
            Default::default(),
        )
        .unwrap();
        let mut atlas = vec![0; SIZE * SIZE];
        for y in 0..6 {
            atlas[y * SIZE..y * SIZE + 6].fill(255);
        }
        let mut glyphs = HashMap::new();
        let (mut x, mut y, mut row) = (10, 2, 0);
        for ch in ' '..='~' {
            let (m, data) = font.rasterize(ch, PX);
            if x + m.width + 2 > SIZE {
                x = 2;
                y += row + 5;
                row = 0;
            }
            for j in 0..m.height {
                let at = (j + y) * SIZE + x;
                atlas[at..at + m.width].copy_from_slice(&data[j * m.width..(j + 1) * m.width]);
            }
            glyphs.insert(
                ch,
                Glyph {
                    uv: v(x as f32, y as f32),
                    wh: v(m.width as f32, m.height as f32),
                    offset: v(m.xmin as f32, -m.ymin as f32 - m.height as f32),
                    advance: m.advance_width,
                },
            );
            x += m.width + 5;
            row = row.max(m.height);
        }
        (
            Self {
                glyphs,
                vertices: Vec::with_capacity(4096),
            },
            atlas,
        )
    }
    fn quad(&mut self, points: [V; 4], uv: V, span: V, c: u32) {
        let coords = [uv, uv + v(span.x, 0.), uv + span, uv + v(0., span.y)];
        for i in [0, 1, 2, 0, 2, 3] {
            self.vertices.push(Vertex {
                xy: points[i].to_array(),
                uv: (coords[i] / SIZE as f32).to_array(),
                color: c.to_be_bytes(),
            });
        }
    }
    fn solid(&mut self, points: [V; 4], color: u32) {
        self.quad(points, V::splat(3.), V::ZERO, color);
    }
    fn line(&mut self, a: V, b: V, w: f32, c: u32) {
        let d = (b - a).normalize_or_zero().perp() * w * 0.5;
        self.solid([a - d, b - d, b + d, a + d], c);
    }
    fn panel(&mut self, x: f32, y: f32, w: f32, h: f32, c: u32) {
        let s = h * 0.15;
        self.solid(
            [v(x + s, y), v(x + w, y), v(x + w - s, y + h), v(x, y + h)],
            c,
        );
    }
    fn card(&mut self, x: f32, y: f32, w: f32, h: f32, c: u32) {
        self.panel(x + 2., y + 5., w, h, 0x07172bb0);
        self.panel(x, y, w, h, c);
    }
    fn text(&mut self, x: f32, y: f32, text: &str, size: f32, max: f32, color: u32) {
        let width: f32 = text.chars().map(|k| self.glyphs[&k].advance + 2.).sum();
        let scale = (size / PX).min(max / width.max(1.));
        let mut pen = v(x - width * scale * 0.5, y + scale * PX * 0.36);
        for k in text.chars() {
            let g = self.glyphs[&k];
            let a = pen + g.offset * scale;
            let size = g.wh * scale;
            self.quad(
                [a, a + v(size.x, 0.), a + size, a + v(0., size.y)],
                g.uv,
                g.wh,
                color,
            );
            pen.x += (g.advance + 2.) * scale;
        }
    }
    fn prompt(&mut self, x: f32, y: f32, w: f32, title: &str, chosen: bool) {
        self.card(x, y, w, 42., if chosen { GOLD } else { INK });
        self.text(
            x + w * 0.5,
            y + 21.,
            title,
            23.,
            w - 22.,
            if chosen { INK } else { CREAM },
        );
    }
    fn effects(&mut self, g: &Game) {
        let p = g.players[g.active];
        if g.burst > 0. {
            for j in 1..=5 {
                let j = j as f32;
                self.line(
                    g.project(p.pos, j * 0.15),
                    g.project(p.pos - p.dir * (g.burst * 5. + j * 0.15), j * 0.12),
                    3.,
                    0x68fff0c0,
                );
            }
        }
        if g.warn > 0. {
            let defender = g.players[g.mark].pos;
            let a = g.project(defender, 2.9);
            self.text(a.x, a.y, "!", 58., 35., RED);
            self.line(
                g.project(defender, 0.),
                g.project(g.read, 0.),
                4.,
                0xff5b57bb,
            );
        }
        if g.goal <= 0. {
            let mut a = g.project(p.pos, 2.55);
            a.y += 3. * (g.clock * 6.).sin();
            for (w, c) in [(16., INK), (11., GOLD)] {
                let b = a - v(0., w * 0.4);
                self.solid(
                    [
                        b - v(w, 0.),
                        b + v(w, 0.),
                        b + v(0., w * 1.2),
                        b + v(0., w * 1.2),
                    ],
                    c,
                );
            }
            if g.charging {
                self.panel(a.x - 54., a.y - 29., 108., 16., INK);
                self.panel(
                    a.x - 51.,
                    a.y - 26.,
                    102. * g.charge,
                    10.,
                    if g.charge > 0.7 { MINT } else { GOLD },
                );
            }
        }
        let ball = g.project(g.ball, g.height);
        if let Some(f) = g.flight {
            let tail = g.project(g.ball + (f.start - g.ball) * 0.22, g.height + 0.12);
            self.line(
                tail,
                ball,
                if g.power { 23. } else { 13. },
                if g.power { 0x3cffdad0 } else { 0xffe984a0 },
            );
            self.line(tail, ball, 4., CREAM);
        }
        if g.flash > 0. || g.goal > 0. {
            let goal = g.goal > 0.;
            let t = if goal {
                1. - g.goal / 2.5
            } else {
                1. - g.flash / if g.power { 0.58 } else { 0.27 }
            };
            let origin = if goal {
                ball
            } else {
                g.project(g.impact, if g.power { 2. } else { 0.4 })
            };
            for i in 0..36 {
                let dir = V::from_angle(i as f32 * 2.399) * v(1.3, 1.);
                let r = if goal {
                    760.
                } else if g.power {
                    285.
                } else {
                    100.
                } * (4 + i % 5) as f32
                    / 8.;
                self.line(
                    origin + dir * r * t,
                    origin + dir * r * (0.33 + t * 0.67),
                    8. * (1. - t),
                    [CREAM, MINT, GOLD][i % 3],
                );
            }
            if g.power || goal {
                for i in 0..48 {
                    let dir = V::from_angle(i as f32 * TAU / 48.);
                    let center = v(640., 360.);
                    let a = center + dir * v(750., 460.);
                    self.line(
                        a,
                        center + dir * v(575., 285.).lerp(v(750., 460.), t),
                        3.,
                        0xfffbbb96,
                    );
                }
            }
        }
    }
    pub fn build(&mut self, g: &Game, pad: bool) {
        self.vertices.clear();
        if g.menu {
            self.solid([v(0., 23.), v(382., 8.), v(347., 119.), v(0., 137.)], INK);
            self.line(v(0., 140.), v(344., 122.), 6., MINT);
            self.text(173., 69., "SUNBREAK", 81., 318., CREAM);
            self.text(273., 119., "PARK", 57., 125., INK);
            self.text(269., 114., "PARK", 57., 125., GOLD);
            for i in 0..2 {
                let chosen = g.practice == (i == 1);
                let x = 330. + i as f32 * 316.;
                let y = if chosen {
                    601. - (g.clock * 4.).sin() * 2.
                } else {
                    610.
                };
                if chosen {
                    self.panel(x - 3., y + 8., 304., 66., TEAL);
                }
                self.card(x, y, 304., 66., if chosen { GOLD } else { INK });
                self.text(
                    x + 152.,
                    y + 33.,
                    ["QUICK MATCH", "FREE PRACTICE"][i],
                    41.,
                    258.,
                    if chosen { INK } else { CREAM },
                );
            }
            self.panel(441., 683., 398., 31., 0x071526dd);
            self.text(
                640.,
                699.,
                if pad {
                    "D-PAD   SELECT      A   PLAY"
                } else {
                    "LEFT / RIGHT   SELECT       ENTER   PLAY"
                },
                20.,
                356.,
                CREAM,
            );
        } else {
            self.effects(g);
            for (i, c) in [TEAL, RED].into_iter().enumerate() {
                let x = 24. + i as f32 * 76.;
                self.card(x, 26., 82., 58., c);
                self.text(x + 41., 55., &g.score[i].to_string(), 46., 58., CREAM);
            }
            let t = g.time.ceil() as u32;
            self.card(189., 32., 104., 45., CREAM);
            self.text(
                241.,
                55.,
                &if g.practice {
                    "FREE".into()
                } else {
                    format!("{:02}:{:02}", t / 60, t % 60)
                },
                30.,
                82.,
                INK,
            );
            self.prompt(
                22.,
                657.,
                142.,
                if pad { "BACK  MENU" } else { "ESC  MENU" },
                false,
            );
            let actions = match (pad, g.defending()) {
                (true, true) => ["HOLD A  PRESS", "LB  SWITCH", "RB  BURST"],
                (true, false) => ["A  PASS", "HOLD X  SHOOT", "B  BIKE"],
                (false, true) => ["HOLD S  PRESS", "C  SWITCH", "SPACE  BURST"],
                (false, false) => ["S  PASS", "HOLD D  SHOOT", "B  BIKE"],
            };
            for (i, t) in actions.iter().enumerate() {
                self.prompt(814. + i as f32 * 148., 657., 140., t, i == 2);
            }
            self.card(179., 657., 620., 42., CREAM);
            let tip = match (pad, g.defending()) {
                (true, false) => "STICK  MOVE      Y  THROUGH      LB  LOB      RB  BURST",
                (true, true) => "STICK  MOVE      A  CLOSE DOWN      START  PAUSE",
                (false, true) => "ARROWS  MOVE        WATCH THE BALL        P  PAUSE",
                (false, false) => {
                    "ARROWS  MOVE     W  THROUGH     A  LOB     SPACE  BURST     P  PAUSE"
                }
            };
            self.text(489., 678., tip, 22., 582., INK);
            self.line(v(741., 645.), v(794., 645.), 5., INK);
            self.line(
                v(741., 645.),
                v(741. + 53. * (1. - g.cool / 1.65), 645.),
                5.,
                MINT,
            );
            if g.goal > 0. || g.over() {
                let title = if g.goal > 0. {
                    "GOAL!"
                } else if g.score[0] == g.score[1] {
                    "DRAW"
                } else if g.score[0] > g.score[1] {
                    "YOU WIN"
                } else {
                    "TIDE WINS"
                };
                let y = if g.goal > 0. { 535. } else { 119. };
                let size = if g.goal > 0. { 91. } else { 113. };
                self.text(644., y + 8., title, size, 500., INK);
                self.text(638., y, title, size, 500., GOLD);
                if g.over() {
                    self.prompt(
                        470.,
                        197.,
                        340.,
                        if pad {
                            "A   PLAY AGAIN"
                        } else {
                            "ENTER OR TAP TO REPLAY"
                        },
                        false,
                    );
                }
            } else if !g.playing {
                self.prompt(
                    463.,
                    591.,
                    354.,
                    if pad {
                        "MOVE THE STICK TO START"
                    } else {
                        "TAP THE PITCH OR USE ARROWS"
                    },
                    false,
                );
            }
        }
        self.prompt(
            949.,
            25.,
            142.,
            if g.muted { "M   MUTED" } else { "M   SOUND" },
            false,
        );
        self.prompt(
            1101.,
            25.,
            155.,
            if g.night { "N   NIGHT" } else { "N   DAYLIGHT" },
            false,
        );
        if g.paused {
            self.panel(-140., 0., 1560., 720., 0x071327a0);
            self.text(640., 319., "PAUSED", 94., 500., GOLD);
            self.prompt(
                433.,
                400.,
                414.,
                if pad {
                    "START   RESUME"
                } else {
                    "ENTER OR TAP TO RESUME"
                },
                false,
            );
        }
    }
}
