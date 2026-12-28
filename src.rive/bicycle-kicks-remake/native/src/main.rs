mod audio;
mod game;
mod hud;
mod render;
#[cfg(test)]
mod tests;
use game::{Action, DT, Game};
use gilrs::{Axis, Button, EventType, Gilrs};
use glam::{Vec2, vec2};
use std::{sync::Arc, time::Instant};
use winit::{
    application::ApplicationHandler,
    dpi::LogicalSize,
    event::{MouseButton, TouchPhase, WindowEvent},
    event_loop::{ActiveEventLoop, EventLoop},
    keyboard::{KeyCode as K, PhysicalKey},
    window::{Window, WindowId},
};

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
fn button(b: Button, g: &Game) -> Option<Action> {
    use Action::*;
    Some(match b {
        Button::DPadLeft => Left,
        Button::DPadRight => Right,
        Button::DPadUp => Up,
        Button::DPadDown => Down,
        Button::Start => {
            if g.menu || g.over() {
                Start
            } else {
                Pause
            }
        }
        Button::South => {
            if g.menu || g.paused || g.over() {
                Start
            } else {
                Pass
            }
        }
        Button::West => Shoot,
        Button::East => Bike,
        Button::North => Through,
        Button::LeftTrigger => {
            if g.defending() {
                Switch
            } else {
                Lob
            }
        }
        Button::RightTrigger => Burst,
        Button::Select => Menu,
        Button::RightThumb => Night,
        Button::LeftThumb => Mute,
        _ => return None,
    })
}
fn deadzone(stick: Vec2) -> Vec2 {
    stick.normalize_or_zero() * ((stick.length() - 0.18) / 0.82).clamp(0., 1.)
}
#[derive(Default)]
struct Pointer {
    drag: bool,
    action: Option<Action>,
}
impl Pointer {
    fn press(&mut self, g: &mut Game, p: Vec2) {
        use Action::*;
        let (x, y) = (p.x, p.y);
        let action = if y < 90. && x > 1096. {
            Night
        } else if y < 90. && x > 938. {
            Mute
        } else if g.menu {
            if !(587.0..=686.).contains(&y) || !(320.0..=960.).contains(&x) {
                return;
            }
            g.practice = x >= 640.;
            Start
        } else if x < 170. && y > 640. {
            Menu
        } else if g.over() || g.paused {
            Start
        } else if y > 637. && x > 810. {
            let col = (((x - 810.) / 148.) as usize).min(2);
            if g.defending() {
                [Pass, Switch, Burst][col]
            } else {
                [Pass, Shoot, Bike][col]
            }
        } else {
            if y > 90. && y < 637. && g.goal == 0. {
                g.target(p);
                self.drag = true;
            }
            return;
        };
        g.action(action, true);
        self.action = Some(action);
    }
    fn release(&mut self, g: &mut Game) {
        self.drag = false;
        if let Some(a) = self.action.take() {
            g.action(a, false);
        }
    }
    fn motion(&mut self, g: &mut Game, p: Vec2) {
        if g.menu && (587.0..=686.).contains(&p.y) && (320.0..=960.).contains(&p.x) {
            g.practice = p.x >= 640.;
        } else if self.drag && !g.menu && !g.paused {
            g.target(p);
        }
    }
}
struct App {
    window: Option<Arc<Window>>,
    gpu: Option<render::Renderer>,
    game: Game,
    audio: Option<audio::Audio>,
    pads: Option<Gilrs>,
    pad: bool,
    stick: Vec2,
    cursor: Vec2,
    pointer: Pointer,
    focused: bool,
    hidden: bool,
    last: Instant,
    elapsed: f32,
    smoke: bool,
    frames: u32,
    started: Instant,
    screen: bool,
}
impl App {
    fn point(&self) -> Option<Vec2> {
        let size = self.window.as_ref()?.inner_size();
        render::local(size.width, size.height, self.cursor)
    }
    fn controls(&mut self) {
        let Some(pads) = &mut self.pads else {
            return;
        };
        while let Some(event) = pads.next_event() {
            if !self.focused {
                continue;
            }
            match event.event {
                EventType::Disconnected => {
                    self.game.clear_input();
                    self.stick = Vec2::ZERO;
                    self.pad = false;
                }
                EventType::ButtonPressed(b, _) | EventType::ButtonReleased(b, _) => {
                    if let Some(a) = button(b, &self.game) {
                        self.pad = true;
                        self.game
                            .action(a, matches!(event.event, EventType::ButtonPressed(..)));
                    }
                }
                EventType::AxisChanged(axis, value, _) => {
                    match axis {
                        Axis::LeftStickX => self.stick.x = value,
                        Axis::LeftStickY => self.stick.y = -value,
                        _ => continue,
                    }
                    let value = deadzone(self.stick);
                    if value.length() > 0. {
                        self.pad = true;
                        self.game.dest = None;
                    }
                    if self.game.menu && value.x.abs() > 0.5 {
                        self.game.practice = value.x > 0.;
                    }
                    self.game.stick = value;
                }
                _ => {}
            }
        }
    }
    fn smoke_step(&mut self, event_loop: &ActiveEventLoop) -> Option<&'static str> {
        use Action::*;
        let w = self.window.as_ref().unwrap();
        let g = &mut self.game;
        match self.frames {
            0 => {
                let _ = w.request_inner_size(LogicalSize::new(770, 600));
            }
            20 => return Some("build/native-menu.png"),
            25 => {
                g.action(Start, true);
                g.action(Right, true);
            }
            55 => {
                assert!(g.ours() && g.ball.x > 2.);
                return Some("build/native-run.png");
            }
            57 => {
                g.action(Right, false);
                g.action(Bike, true);
            }
            86 => return Some("build/native-flip.png"),
            125 => {
                assert_eq!(g.score[0], 1);
                return Some("build/native-goal.png");
            }
            142 => {
                let _ = w.request_inner_size(LogicalSize::new(1040, 480));
                g.action(Night, true);
            }
            213 => return Some("build/native-night.png"),
            230 => {
                eprintln!(
                    "Smoke passed, {} frames in {:.2}s",
                    self.frames,
                    self.started.elapsed().as_secs_f32()
                );
                event_loop.exit();
            }
            _ => {}
        }
        None
    }
    fn redraw(&mut self, event_loop: &ActiveEventLoop) {
        self.controls();
        let now = Instant::now();
        let delta = now.duration_since(self.last).as_secs_f32().min(0.1);
        self.last = now;
        let mut snap = None;
        if self.smoke {
            snap = self.smoke_step(event_loop);
        }
        if self.screen {
            snap = Some("sunbreak.png");
            self.screen = false;
        }
        self.elapsed += if self.smoke { 1. / 60. } else { delta };
        while self.elapsed >= DT {
            self.game.step();
            self.elapsed -= DT;
        }
        if let Some(a) = &mut self.audio {
            a.update(
                self.game.muted || self.game.paused || !self.focused,
                &self.game.sounds,
            );
        }
        self.game.sounds.clear();
        let w = self.window.as_ref().unwrap();
        self.gpu
            .as_mut()
            .unwrap()
            .draw(&self.game, self.pad, w, snap);
        self.frames += 1;
        if !self.hidden {
            w.request_redraw();
        }
    }
}
impl ApplicationHandler for App {
    fn resumed(&mut self, event_loop: &ActiveEventLoop) {
        if self.window.is_some() {
            return;
        }
        let attrs = Window::default_attributes()
            .with_title("Sunbreak Park   /   4v4")
            .with_inner_size(LogicalSize::new(1024, 576))
            .with_min_inner_size(LogicalSize::new(480, 270));
        let w = Arc::new(event_loop.create_window(attrs).unwrap());
        self.gpu = Some(render::Renderer::new(w.clone()));
        self.audio = audio::Audio::new();
        self.pads = Gilrs::new()
            .map_err(|e| eprintln!("Controller backend: {e}"))
            .ok();
        if let Some(p) = &self.pads {
            eprintln!("Controllers: {}", p.gamepads().count());
        }
        self.last = Instant::now();
        self.started = self.last;
        self.window = Some(w.clone());
        w.request_redraw();
    }
    fn window_event(&mut self, el: &ActiveEventLoop, _id: WindowId, event: WindowEvent) {
        match event {
            WindowEvent::CloseRequested => el.exit(),
            WindowEvent::Resized(size) => {
                self.gpu.as_mut().unwrap().resize(size.width, size.height);
                if self.smoke {
                    eprintln!("Window {} x {}", size.width, size.height);
                }
                self.window.as_ref().unwrap().request_redraw();
            }
            WindowEvent::Occluded(value) => {
                self.hidden = value && !self.smoke;
                if !value {
                    self.last = Instant::now();
                    self.window.as_ref().unwrap().request_redraw();
                }
            }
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
            WindowEvent::CursorMoved { position, .. } => {
                self.cursor = vec2(position.x as f32, position.y as f32);
                if let Some(p) = self.point() {
                    self.pointer.motion(&mut self.game, p);
                }
            }
            WindowEvent::MouseInput {
                state,
                button: MouseButton::Left,
                ..
            } => {
                self.pad = false;
                if state.is_pressed() {
                    if let Some(p) = self.point() {
                        self.pointer.press(&mut self.game, p);
                    }
                } else {
                    self.pointer.release(&mut self.game);
                }
            }
            WindowEvent::Touch(t) => {
                self.cursor = vec2(t.location.x as f32, t.location.y as f32);
                match (t.phase, self.point()) {
                    (TouchPhase::Started, Some(p)) => self.pointer.press(&mut self.game, p),
                    (TouchPhase::Moved, Some(p)) => self.pointer.motion(&mut self.game, p),
                    (TouchPhase::Ended | TouchPhase::Cancelled, _) => {
                        self.pointer.release(&mut self.game)
                    }
                    _ => {}
                }
            }
            WindowEvent::RedrawRequested => self.redraw(el),
            _ => {}
        }
    }
}
fn main() {
    let smoke = std::env::args().any(|a| a == "--smoke");
    if smoke {
        std::fs::create_dir_all("build").unwrap();
    }
    let mut app = App {
        window: None,
        gpu: None,
        game: Game::default(),
        audio: None,
        pads: None,
        pad: false,
        stick: Vec2::ZERO,
        cursor: Vec2::ZERO,
        pointer: Pointer::default(),
        focused: true,
        hidden: false,
        last: Instant::now(),
        elapsed: 0.,
        smoke,
        frames: 0,
        started: Instant::now(),
        screen: false,
    };
    EventLoop::new().unwrap().run_app(&mut app).unwrap();
}
