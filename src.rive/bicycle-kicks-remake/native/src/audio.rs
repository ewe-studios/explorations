use rodio::{Decoder, OutputStream, OutputStreamHandle, Sink, Source};
use std::{collections::HashMap, io::Cursor};
type Clip = rodio::source::Buffered<Decoder<Cursor<&'static [u8]>>>;

fn clips() -> HashMap<&'static str, Clip> {
    macro_rules! bank {
        ($($name:literal),+)=>{[$(($name,include_bytes!(concat!("../../assets/",$name,".flac")) as &[u8]),)+
            ("select",include_bytes!("../../assets/select.wav") as &[u8])]};
    }
    bank!(
        "street", "street2", "street3", "grass", "grass2", "grass3", "parkAir", "trap", "kick",
        "perfect", "steal", "save", "goal", "dash", "bounce", "net"
    )
    .into_iter()
    .map(|(name, bytes)| {
        let source = Decoder::new(Cursor::new(bytes)).unwrap().buffered();
        assert!(source.clone().count() > 0);
        (name, source)
    })
    .collect()
}
pub struct Audio {
    _stream: OutputStream,
    out: OutputStreamHandle,
    voices: Vec<Sink>,
    clips: HashMap<&'static str, Clip>,
}
impl Audio {
    pub fn new() -> Option<Self> {
        let (stream, out) = OutputStream::try_default()
            .map_err(|e| eprintln!("No output device: {e}"))
            .ok()?;
        let clips = clips();
        eprintln!("Audio output ready, {} effects", clips.len());
        Some(Self {
            _stream: stream,
            out,
            voices: vec![],
            clips,
        })
    }
    pub fn update(&mut self, muted: bool, events: &[(&str, f32)]) {
        if muted {
            self.voices.clear();
            return;
        }
        self.voices.retain(|s| !s.empty());
        for &(name, gain) in events {
            if let Ok(voice) = Sink::try_new(&self.out) {
                voice.set_volume(gain);
                voice.append(self.clips[name].clone());
                self.voices.push(voice);
            }
        }
    }
}
#[test]
fn audio_bank_decodes() {
    assert_eq!(clips().len(), 17);
}
