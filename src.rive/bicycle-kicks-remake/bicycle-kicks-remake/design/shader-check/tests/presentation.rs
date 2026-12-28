use wgpu::naga::{
    front::wgsl,
    valid::{Capabilities, ValidationFlags, Validator},
};

#[test]
fn validate_presentation_example() {
    let chapter = include_str!("../../../src.Rive/bicycle-kicks-remake/markdown/20-port.md");
    let source = chapter
        .split("```wgsl\n")
        .find(|block| block.starts_with("struct ScreenPoint"))
        .expect("chapter 20 presentation example")
        .split("```")
        .next()
        .unwrap();
    let module = wgsl::parse_str(source).unwrap_or_else(|e| panic!("{}", e.emit_to_string(source)));
    Validator::new(ValidationFlags::all(), Capabilities::empty())
        .validate(&module)
        .unwrap();
    assert_eq!(module.entry_points.len(), 2);
}
