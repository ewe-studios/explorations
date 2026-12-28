// Documentation probe. Compile against the actual game modules without a window.
#![allow(dead_code)]
#[path = "../native/src/game.rs"]
mod game;
#[path = "../native/src/hud.rs"]
mod hud;
use game::{Action::*, Game};
use hud::{Hud,Vertex};
use std::{hint::black_box, time::Instant};

fn main() {
    let (mut ui, atlas) = Hud::new();
    assert_eq!(atlas.len(), 1024 * 1024);
    assert_eq!(size_of::<Vertex>(), 20);
    let mut samples = vec![];
    println!("frame,ball_x,ball_z,height,goal,vertices,upload_bytes");
    for trial in 0..105 {
        let mut g = Game::default();
        let timer = Instant::now();
        for frame in 0..230 {
            match frame {
                25 => {g.action(Start,true); g.action(Right,true);}
                57 => {g.action(Right,false); g.action(Bike,true);}
                142 => g.action(Night,true),
                _ => {}
            }
            g.step();
            g.step();
            black_box(&g.sounds);
            g.sounds.clear();
            let pose = black_box(g.frame());
            ui.build(&g,false);
            let vertices = black_box(ui.vertices.as_slice());
            assert_eq!(size_of_val(&pose),304);
            assert!(vertices.len()<=4096);
            if trial==0 {
                println!("{frame},{:.5},{:.5},{:.5},{:.5},{},{}",g.ball.x,g.ball.y,g.height,g.goal,vertices.len(),size_of_val(&pose)+size_of_val(vertices));
            }
        }
        let elapsed=timer.elapsed().as_nanos();
        assert_eq!(g.score,[1,0]);
        if trial>=5 {samples.push(elapsed);}
    }
    samples.sort_unstable();
    eprintln!("100 batches of 230 redraws. Batch mean microseconds per redraw at rank 50 = {:.3}, rank 95 = {:.3}",samples[49] as f64/230000.,samples[94] as f64/230000.);
}
