use super::*;
use Action::*;
fn play() -> Game {
    let mut g = Game::default();
    g.action(Start, true);
    g
}
fn tick(g: &mut Game, t: f32) {
    for _ in 0..(t / DT).round() as usize {
        g.step();
    }
}
#[test]
fn street_moves_and_enters_match() {
    let mut g = Game::default();
    let frame = g.frame();
    assert_eq!(size_of_val(&frame), 304);
    tick(&mut g, 1.);
    assert!(g.frame()[0][0] < frame[0][0]);
    g.action(Night, true);
    tick(&mut g, 2.);
    assert!(g.dark > 0.99);
    g.action(Start, true);
    assert!(!g.menu && g.night && g.ours());
    assert_eq!(g.time, 90.);
    assert_eq!(g.frame()[2][1], 3.);
}
#[test]
fn practice_untimed_and_safe() {
    let mut g = Game::default();
    g.action(Right, true);
    g.action(Start, true);
    g.action(Right, true);
    tick(&mut g, 8.);
    assert_eq!(g.owner, Some(3));
    assert_eq!(g.time, 90.);
    assert_eq!(g.players[3].pos.x, 15.4);
    g.action(Right, false);
    g.action(Bike, true);
    tick(&mut g, 5.);
    assert_eq!(g.score, [1, 0]);
    assert_eq!(g.owner, Some(3));
}
#[test]
fn defender_does_not_mirror() {
    let mut g = play();
    g.action(Right, true);
    tick(&mut g, 0.65);
    assert!(g.players[7].pos.x > 4. && g.players[3].pos.x > 1.4 && g.ours());
    g.action(Right, false);
    g.action(Down, true);
    tick(&mut g, 0.5);
    assert!(g.ours() && g.ball.y > 2. && g.players[7].pos.y < g.ball.y - 1.);
}
#[test]
fn pressure_is_a_real_input() {
    for pressing in [true, false] {
        let mut g = play();
        g.kickoff(false);
        g.playing = true;
        g.action(Pass, pressing);
        tick(&mut g, 1.25);
        assert_eq!(g.owner, Some(if pressing { 3 } else { 7 }));
    }
}
#[test]
fn telegraphed_tackle_and_burst() {
    let mut g = play();
    g.action(Right, true);
    for _ in 0..300 {
        g.step();
        if g.warn > 0. {
            break;
        }
    }
    assert!(g.warn > 0.);
    g.action(Down, true);
    g.action(Burst, true);
    tick(&mut g, 0.6);
    assert!(g.ours() && g.ball.y > 2. && g.cool > 0.);
}
#[test]
fn standing_still_can_lose_possession() {
    let mut g = play();
    g.action(Start, true);
    tick(&mut g, 1.1);
    assert!(g.ours());
    let mut warned = false;
    for _ in 0..264 {
        g.step();
        warned |= g.warn > 0.;
        if g.defending() {
            assert!(warned);
        }
    }
    assert!(g.defending());
}
#[test]
fn pass_transfers_control() {
    for a in [Pass, Through, Lob] {
        let mut g = play();
        g.action(a, true);
        let to = g.flight.unwrap().target.unwrap();
        let old = g.players[to].pos;
        tick(&mut g, 0.25);
        if a == Lob {
            assert!(g.height > 2.5);
        }
        tick(&mut g, 0.36);
        assert_eq!(g.active, to);
        assert_eq!(g.owner, Some(to));
        if a == Through {
            assert!(g.players[to].pos.x > old.x + 2.);
        }
        assert!(g.sounds.iter().any(|x| x.0 == "trap"));
    }
}
#[test]
fn holding_and_releasing_shoot() {
    let mut g = play();
    g.action(Shoot, true);
    tick(&mut g, 0.45);
    assert!(g.charge > 0.4 && g.ours());
    g.action(Shoot, false);
    assert!(g.flight.is_some() && g.owner.is_none() && !g.charging);
}
#[test]
fn bike_lift_contact_recovery_goal_and_restart() {
    let mut g = play();
    g.action(Right, true);
    tick(&mut g, 0.54);
    g.action(Right, false);
    g.action(Bike, true);
    tick(&mut g, 0.49);
    assert!(g.height > 2. && g.frame()[14][0] > 0.5);
    tick(&mut g, 0.25);
    assert!(g.power && g.flight.is_some() && g.frame()[14][0] > 1.);
    tick(&mut g, 0.6);
    assert_eq!(g.score, [1, 0]);
    assert!(g.goal > 0.);
    tick(&mut g, 2.6);
    assert!(g.defending());
    assert_eq!(g.owner, Some(7));
    for cue in ["perfect", "net", "goal"] {
        assert_eq!(g.sounds.iter().filter(|x| x.0 == cue).count(), 1);
    }
}
#[test]
fn resize_and_hit_test() {
    for (w, h) in [(1024, 576), (600, 900), (1900, 450), (760, 500)] {
        let (offset, scale) = render::fit(w, h);
        let q = vec2(790., 631.);
        let p = render::local(w, h, offset + scale * q).unwrap();
        assert!((p - q).length() < 0.001);
        let mut g = Game::default();
        Pointer::default().press(&mut g, p);
        assert!(!g.menu && g.practice);
        if offset.length() > 1. {
            assert!(render::local(w, h, Vec2::ZERO).is_none());
        }
    }
    assert!(render::local(0, 0, Vec2::ZERO).is_none());
}
#[test]
fn world_to_pointer_roundtrip() {
    let mut g = play();
    g.cam = vec2(-2., 3.);
    g.zoom = 1.51;
    let spot = vec2(1.5, 6.7);
    g.target(g.project(spot, 0.));
    assert!(g.dest.unwrap().distance(spot) < 0.001);
}
#[test]
fn pause_releases_charge_and_restores_clock() {
    let mut g = play();
    g.action(Shoot, true);
    tick(&mut g, 0.3);
    g.action(Pause, true);
    let time = g.time;
    tick(&mut g, 1.);
    assert_eq!(time, g.time);
    assert!(!g.charging);
    g.action(Start, true);
    tick(&mut g, 1.);
    assert!(g.time < time);
}
#[test]
fn full_time_and_replay() {
    let mut g = play();
    g.action(Start, true);
    g.time = 0.1;
    tick(&mut g, 1.);
    assert!(g.over());
    g.action(Start, true);
    assert!(g.ours() && !g.playing);
    assert_eq!(g.time, 90.);
}
#[test]
fn key_and_controller_actions() {
    let mut g = Game::default();
    assert_eq!(button(Button::South, &g), Some(Start));
    g.action(Start, true);
    for (b, k) in [
        (Button::South, K::KeyS),
        (Button::North, K::KeyW),
        (Button::West, K::KeyD),
        (Button::East, K::KeyB),
        (Button::RightTrigger, K::Space),
        (Button::LeftTrigger, K::KeyA),
    ] {
        assert_eq!(button(b, &g), key(k));
    }
    g.kickoff(false);
    assert_eq!(button(Button::LeftTrigger, &g), Some(Switch));
    assert_eq!(deadzone(vec2(0.1, 0.)), Vec2::ZERO);
    assert!(deadzone(Vec2::ONE).length() <= 1.001);
}
#[test]
fn hud_vertex_budget() {
    let (mut hud, _) = hud::Hud::new();
    let mut g = Game::default();
    for a in [Start, Bike, Pause, Menu] {
        g.action(a, true);
        tick(&mut g, 1.3);
        for pad in [false, true] {
            hud.build(&g, pad);
            assert!(hud.vertices.len() < 4096);
        }
    }
}
#[test]
fn long_match_is_finite() {
    let mut g = play();
    g.action(Right, true);
    for i in 0..18000 {
        if i % 360 == 0 {
            g.action(Pass, true);
        }
        if i % 360 == 20 {
            g.action(Pass, false);
        }
        if i % 850 == 0 {
            g.action(Bike, true);
        }
        g.step();
        assert!(g.frame().iter().flatten().all(|x| x.is_finite()));
        if g.over() {
            break;
        }
        assert_eq!(g.owner.is_some(), g.flight.is_none() && g.goal == 0.);
    }
    assert!(g.over());
}
#[test]
fn pointer_shot_and_menu() {
    let mut g = play();
    let mut pointer = Pointer::default();
    pointer.press(&mut g, vec2(1030., 670.));
    tick(&mut g, 0.3);
    assert!(g.charging);
    pointer.release(&mut g);
    assert!(g.flight.is_some());
    pointer.press(&mut g, vec2(83., 680.));
    assert!(g.menu);
    pointer.release(&mut g);
    pointer.press(&mut g, vec2(1170., 39.));
    assert!(g.night);
}
#[test]
fn muted_events_and_stopped_feet() {
    let mut g = play();
    g.practice = true;
    g.action(Right, true);
    tick(&mut g, 5.);
    g.sounds.clear();
    tick(&mut g, 0.55);
    assert!(!g.sounds.iter().any(|s| s.0.starts_with("grass")));
    assert!(g.frame()[14][2] < 0.01);
    g.action(Mute, true);
    g.action(Burst, true);
    tick(&mut g, 1.);
    assert!(g.sounds.is_empty());
}
#[test]
fn opponent_advances_and_shoots() {
    let mut g = play();
    g.kickoff(false);
    g.action(Up, true);
    for _ in 0..1000 {
        g.step();
        if g.flight.is_some() {
            break;
        }
    }
    assert!(g.flight.is_some() && g.last >= 4);
}
#[test]
fn defender_can_intercept_a_low_pass() {
    let mut g = play();
    g.action(Pass, true);
    let receiver = g.flight.unwrap().target.unwrap();
    g.players[6].pos = g.ball.lerp(g.players[receiver].pos, 0.5);
    tick(&mut g, 0.3);
    assert_eq!(g.owner, Some(6));
    assert_eq!(g.score, [0, 0]);
}
