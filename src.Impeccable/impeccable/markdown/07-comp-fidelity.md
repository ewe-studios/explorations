---
title: Comp Fidelity
---

# Comp fidelity: an immutable reference and measured gates

The comp-led build path treats an approved composition image as the reference and measures every build against it. A comp is approved once, its pixels are hashed, and every later gate refuses if the pixels changed. The `comp-spec` verb turns the comp into a measured spec. The `comp-diff` verb scores the capture against the spec and gives each region a verdict. The `build-phase` state machine gates each phase at a fixed threshold. This page covers the approved comp, the spec, the image metrics, the diff verdicts, font matching, the build-phase gates, plan review, and evidence integrity.

## The approved comp

A comp is the approved composition image. The user approves it once. From then on, every gate measures against the approved pixels, not the editable path. The module header states the problem it solves:

```rust
//! The approved comp as a fixed reference.
//!
//! Every comp-led gate measures against the comp the user approved. The comp
//! sits at an editable path under `.impeccable/mocks/`, so an agent can edit it
//! (composite its own plates into it, regenerate it) until the reference matches
//! the work, and then re-run `comp-spec` to move the spec's `compSha256` along
//! with it. This module keeps the approved pixels out of reach of that loop:
```

Source: `crates/comp-verbs/src/approved_comp.rs:1-8`

The identity is a pixel hash, not a file hash. A metadata-only rewrite, such as embedding a prompt, keeps the identity:

```rust
/// The comp identity `comp-spec` records as `compSha256`: dimensions plus
/// decoded RGBA, so a metadata-only rewrite (embed-prompt) keeps the identity.
pub fn pixel_sha256(img: &Image) -> String {
    let mut hasher = Sha256::new();
    hasher.update(img.width.to_le_bytes());
    hasher.update(img.height.to_le_bytes());
    hasher.update(&img.data);
    format!("{:x}", hasher.finalize())
}
```

Source: `crates/comp-verbs/src/approved_comp.rs:39-47`

The hash covers the dimensions and the decoded RGBA bytes. When a gate runs, it calls `issue` first and refuses, without measuring, when the comp's pixels no longer match. This closes the "edit the comp until the build matches" loophole: an agent that silently swaps in a new comp gets a refusal, not a passing score.

The lifecycle has three operations. `keep` writes the byte copy and the record when the comp is approved. `forget` removes the record. `restore-comp` puts the kept copy back. The record path is fixed:

```rust
pub const RECORD_PATH: &str = ".impeccable/build/approved-comp.json";
```

Source: `crates/comp-verbs/src/approved_comp.rs:34`

When the comp changed, the refusal names the recovery path:

```rust
        Some(copy) => format!("Restore it with {s} build-phase restore-comp (the engine kept the approved copy at {copy}), then regenerate the plates or change the page code until they match the unchanged comp."),
```

Source: `crates/comp-verbs/src/approved_comp.rs:124`

The message offers two exits: restore the comp the user approved, or change the build to match it. It never offers to silently accept the new comp.

## Comp-spec: regions, boxes, and plates

`comp-spec` turns the approved comp into a measured spec at `.impeccable/build/spec.json`. The spec is a list of regions. A region is a named, kinded box over the comp. A box is a normalized rectangle: `x`, `y`, `w`, and `h`, each a fraction of the comp's width or height, so a box survives any change in image size.

The spec is built on a 10 by 10 grid. The columns are the letters A through J, and a grid span like `E0:J4` names a box by its corners. The grid-to-box converter turns the span into normalized coordinates:

```rust
const COLS: &[u8] = b"ABCDEFGHIJ";
```

Source: `crates/comp-verbs/src/comp_spec.rs:24`

```rust
/// JS: gridToBox(span). Err(message) mirrors the thrown Error.
pub fn grid_to_box(span: &str) -> Result<(f64, f64, f64, f64), String> {
```

Source: `crates/comp-verbs/src/comp_spec.rs:63-64`

The converter maps the letter to a column, the digits to rows, and divides by 10. `E0:J4` becomes the box from column E row 0 to column J row 4, normalized.

Each region carries a kind. The painted kinds are plate, image, and texture:

```rust
pub(crate) fn is_raster_kind(k: &str) -> bool {
    matches!(k, "plate" | "image" | "texture")
}
```

Source: `crates/comp-verbs/src/comp_spec.rs:28-30`

The full kind set adds text, control, chrome, and band:

```rust
pub(crate) fn is_kind(k: &str) -> bool {
    matches!(k, "plate" | "image" | "texture" | "text" | "control" | "chrome" | "band")
}
```

Source: `crates/comp-verbs/src/comp_spec.rs:31-33`

Each kind means one thing. A `plate` is a raster the page must source as an image asset, such as a hero photograph or an illustration. A plate is a separate raster because it is reviewed and built as its own asset: the plan review shows its plate image, and the build must produce that plate, not paint it in code. An `image` is a raster that already exists as an image, distinct from a plate only in how it is reviewed. A `texture` is a raster used as background texture, scored mostly on color and detail, with no structure weight. A `text` region is lettering, scored mostly on structure. A `control` is an interactive element such as a button, scored on structure and color. A `chrome` is a non-content frame: a browser strip, a rule, a background container. A `band` is a horizontal color band.

The spec writes the grid image, measures region boxes, palettes, detail, and flags painted material. It is pure: no browser.

A plate is produced, not just gated. The spec holds the plate's box, palette, note, and its target path, and two verbs produce it. `comp-spec --plate-prompt <id>` prints the regeneration prompt for the region:

```rust
/// JS: platePrompt(spec, region).
pub fn plate_prompt(spec: &Value, region: &Value) -> String {
    plate_prompt_background(spec, region, false)
}
```

Source: `crates/comp-verbs/src/comp_spec.rs:937-939`

The crop comes from `prepare_plate_reference`, which cuts the region out of the comp:

```rust
pub fn prepare_plate_reference(comp: &Image, spec: &Value, region: &Value) -> PlateReference {
```

Source: `crates/comp-verbs/src/comp_spec.rs:883`

`generate-image --plate <id>` then crops the comp region, sends the crop and the prompt as an image-edit reference, writes the plate at the spec's `plate` path, and scores it against the crop. The asset-producer subagent does the same job under the parent's direction, and its instructions state the rule: a plate is the region regenerated at asset resolution from the comp crop as reference, at 1.5 times the region's pixel size or more, with UI text and page chrome removed. A comp crop is a reference, never a shipped pixel, because a shipped comp crop is how a beautiful comp becomes a blurry site.

A capture is a rendered screenshot of the built page taken at the comp's width, which is what `comp-diff` aligns against the spec. The capture is the build's evidence; the comp is the reference; the spec is the measured contract between them.

## The image metrics

The `comp` crate is the pure measurement library. It decodes images to 8-bit RGBA, converts to grayscale in 32-bit float, and applies a box blur. The Structural Similarity Index Measure (SSIM) is computed over a window grid, with a shift search for registration:

```rust
/// JS: ssim(a, b, win=8). Global SSIM over a window grid.
pub fn ssim(a: &Gray, b: &Gray, win: usize) -> f64 {
    assert!(a.width == b.width && a.height == b.height, "ssim: size mismatch");
```

Source: `crates/comp/src/metrics.rs:83-85`

The metric set also includes CIELAB color difference, a 4,096-bin color histogram, dominant palette extraction, a detail energy grid, and horizontal band detection. Every value is computed in f32 (32-bit float), which is a parity choice: the JavaScript engine used JavaScript numbers, and the port must match.

The histogram is 4,096 bins, four bits per channel, sampled at a step:

```rust
/// JS: colorHistogram(img, sampleStep=2). 4096-bin (4 bits/channel), f32.
pub fn color_histogram(img: &Image, sample_step: usize) -> Vec<f32> {
    let mut bins = vec![0f32; 4096];
```

Source: `crates/comp/src/metrics.rs:202-204`

The CIELAB difference is the perceptual color distance, computed in the CIE L*a*b* color space:

```rust
pub fn delta_e(l1: [f64; 3], l2: [f64; 3]) -> f64 {
```

Source: `crates/comp/src/metrics.rs:198`

The detail energy grid splits the image into cells and measures the energy in each, and the band detector finds horizontal band edges:

```rust
pub fn detail_grid(img: &Image, cols: usize, rows: usize, work_width: usize) -> DetailGrid {
```

Source: `crates/comp/src/metrics.rs:355`

```rust
/// A horizontal band edge (normalized y, strength).
pub fn horizontal_bands(img: &Image, work_width: usize, min_gap: f64) -> Vec<Band> {
```

Source: `crates/comp/src/metrics.rs:448`

## The raster toolkit

The `comp` crate owns a small RGBA raster toolkit. It creates, crops, resizes, composites, and draws a 5 by 7 bitmap-font label. An image is width, height, and RGBA8 data:

```rust
/// RGBA8 raster. `data.len() == width * height * 4`.
#[derive(Clone, Debug)]
pub struct Image {
    pub width: usize,
    pub height: usize,
    pub data: Vec<u8>,
}
```

Source: `crates/comp/src/raster.rs:11-16`

Resizing is area-averaging when shrinking and bilinear when growing. The downscale averages blocks of pixels, which preserves brightness. The upscale interpolates, which stays smooth. This matters because every gate resizes the capture to the spec's working scale before scoring.

## Font matching

`font-match` measures the comp's lettering and ranks candidate faces. The fingerprint extracts size-invariant shape features. The feature list is ordered and fixed:

```rust
/// Feature names in fingerprint order (JS: FEATURES).
pub static FEATURES: Lazy<Vec<String>> = Lazy::new(|| {
    let mut v: Vec<String> = vec![
        "advance", "advTall", "advX", "advCV", "gap", "xRatio", "descRatio", "stemW", "contrast",
        "serif", "roundFrac", "densTall", "densX", "runDensity",
    ]
```

Source: `crates/comp/src/font_fingerprint.rs:22-28`

The base features are the advance widths (normal, tall, x-height, coefficient of variation), the gap, the x-height ratio, the descender ratio, the stem width, the contrast, the serif ratio, the round fraction, the ink density (tall and x-height), and the run density. On top of those, the fingerprint appends a vertical profile (`vprof0` through the bin count), horizontal and vertical run-length quantiles (`hrun25`, `hrun50`, `hrun75`, `hrun90`, and the vertical equivalents), and color and width quantiles.

Each feature has a fitted normalization pair. The tuple is `(std, weight)`: the first element is the standard deviation used to normalize the feature, and the second is the weight in the ranking. The doc comment names both:

```rust
/// The fitted per-feature normalization (JS: STATS). `(std, weight)`.
pub fn stats(key: &str) -> Option<(f64, f64)> {
    Some(match key {
        "advance" => (0.07648, 0.0),
        "advX" => (0.05144, 1.5),
        "contrast" => (0.05969, 3.0),
        "serif" => (0.31477, 0.5),
```

Source: `crates/comp/src/font_fingerprint.rs:74-79`

A weight of 0.0 means the feature is measured but ignored in the distance, such as the plain `advance` width, which varies too much with what text the specimen held. A high weight means the feature strongly separates faces: `contrast` carries 3.0 and `serif` 0.5, and the serif ratio has the largest standard deviation (0.31477).

The ranking distance is a weighted L1 distance with z-clipping. For each feature, the absolute difference is divided by the standard deviation and clipped to a maximum z-score, then multiplied by the weight. The weighted terms are summed and divided by the total weight:

```rust
/// JS: distance(a, b) with defaults p=1, zClip=3, gross=true.
pub fn distance(a: &dyn Fn(&str) -> Option<f64>, b: &dyn Fn(&str) -> Option<f64>) -> f64 {
    let (mut d, mut wsum) = (0f64, 0f64);
    let g = gross_gap(a, b);
```

Source: `crates/comp/src/font_fingerprint.rs:1163-1167`

The z-clip is 3: no single feature can dominate the distance by more than three standard deviations, which keeps one outlier from drowning the other features. A gross-gap term is added first for the width and weight ratios, which catches a face that is dramatically wider or heavier even when the fine features happen to match.

The index packs each candidate face in base 36 at three size buckets:

```rust
/// JS: INDEX_SIZES = [48, 14, '48c'].
```

Source: `crates/comp/src/font_index.rs:22`

The buckets are 48 pixels, 14 pixels, and all-caps 48 (`48c`). A browser `FontRenderer` trait is injected by the command-line interface, because rendering a specimen needs a real font engine. `font-match` ranks candidates by the distance, nearest first.

## Hero checks

The hero gate names a miss as a number. The pure checks run over the decoded rasters and the spec. There are seven checks, one per failure mode.

The first is `ink_box`, which finds the bounding box of the non-background ink:

```rust
pub fn ink_box(img: &Image) -> Option<InkBox> {
```

Source: `crates/comp/src/hero.rs:37`

The second is `ink_color`, which reads the dominant ink color:

```rust
pub fn ink_color(img: &Image) -> Option<InkColor> {
```

Source: `crates/comp/src/hero.rs:85`

The third is `text_region_check`, which compares the comp's lettering against the build's:

```rust
pub fn text_region_check(region: &Region, comp_crop: &Image, build_crop: &Image) -> Value {
```

Source: `crates/comp/src/hero.rs:151`

The fourth is `chrome_strip_check`, which verifies a chrome strip's rule or ink height. A strip is a region whose crop is at most 0.35 times as tall as it is wide:

```rust
pub fn chrome_strip_check(region: &Region, comp_crop: &Image, build_crop: &Image) -> Value {
    let mut findings: Vec<String> = Vec::new();
    let strip = comp_crop.height as f64 <= comp_crop.width as f64 * 0.35;
```

Source: `crates/comp/src/hero.rs:359-361`

The fifth is `invented_ink`, which splits both images into a 10 by 10 detail grid and flags cells where the build has ink the comp does not:

```rust
/// JS: inventedInk(comp, build, {cols=10, rows=10, floor=10, added=12, ratio=2.5}).
pub fn invented_ink(comp: &Image, build: &Image) -> Value {
    let (cols, rows) = (10usize, 10usize);
```

Source: `crates/comp/src/hero.rs:406-408`

The sixth is `plate_clip_check`, which catches a plate whose ink is flush to an edge in the build when the comp kept a margin:

```rust
pub fn plate_clip_check(_region: &Region, comp_crop: &Image, build_crop: &Image) -> Value {
    let margin = 6.0;
```

Source: `crates/comp/src/hero.rs:449-451`

The seventh is `svg_illustrations`, which parses the HTML for `<svg>` elements that are large or path-heavy enough to be illustrations rather than icons:

```rust
/// JS: svgIllustrations(html, {iconPx=64, pathBudget=480, maxPaths=8}).
pub fn svg_illustrations(html: &str) -> Vec<Value> {
```

Source: `crates/comp/src/hero.rs:494-495`

The seven checks together catch the ways a hero can diverge: wrong ink bounds, wrong ink color, wrong text, a strip of the wrong height, invented ink, a clipped plate, and an SVG illustration where a raster was expected.

## Displacement

The responsive gate must tell a pushed region from a missing one. `displacement` runs a bounded search for the region's pixels near its box:

```rust
//! Where did a region go? A bounded search for a comp region's pixels near its
//! box in a build capture, used by the responsive gate to tell a region that is
//! displaced (present, but shifted, often past the first viewport) from one that
//! is missing. Pure; no browser.
```

Source: `crates/comp-verbs/src/displacement.rs:1-5`

The search runs on blurred luma at a working scale of at most 96 samples per axis, scores every offset by normalized cross-correlation, and confirms the best offset with the full comp-diff score:

```rust
pub const MAX_DY: f64 = 0.12;
pub const MAX_DX: f64 = 0.04;
const WORK: f64 = 96.0;
const MIN_NCC: f64 = 0.6;
```

Source: `crates/comp-verbs/src/displacement.rs:15-20`

The search window is at most 12 percent of the comp's height vertically and 4 percent horizontally. A region found nowhere in the window stays missing. This matters because a section pushed below the fold is a layout bug, not a build failure, and the gates treat the two differently.

## Comp-diff verdicts

`comp-diff` aligns the capture to the spec, scores structure, color, detail, and bands, and gives each region a verdict. The verdict function is a decision tree over the scores:

```rust
/// JS: verdictFor(s, kind).
pub fn verdict_for(s: &Score, kind: Option<&str>) -> &'static str {
    let painted = matches!(kind, Some("plate") | Some("image") | Some("texture"));
    if s.detail_raw < 0.15 {
        return "missing";
    }
    if painted && s.detail < 0.5 {
        return "missing";
    }
    if !painted && s.detail < 0.35 && s.structure < 0.6 {
        if s.detail_raw < 0.2 {
            return "missing";
        }
        if s.structure >= 0.5 && s.color >= 0.5 {
            return "drift";
        }
        return "contradicted";
    }
```

Source: `crates/comp-verbs/src/comp_diff.rs:87-103`

The four verdicts are `match`, `drift`, `missing`, and `contradicted`. A `drift` is a region that renders but has moved away from the spec. A `missing` is a region that does not render. A `contradicted` is a region that renders something that contradicts the spec. The verb writes side-by-side and heatmap images plus JSON, and exits 3 when the score is below threshold.

The score that feeds the verdict is a fixed field set:

```rust
pub struct Score {
    pub overall: f64,
    pub structure: f64,
    pub color: f64,
    pub color_intersection: f64,
    pub palette_match: f64,
    pub detail: f64,
    pub detail_raw: f64,
    pub detail_added: f64,
    pub bands: f64,
}
```

Source: `crates/comp-verbs/src/comp_diff.rs:22-32`

`structure` measures layout correspondence. `color` and `color_intersection` measure palette fidelity, and `palette_match` measures how much of the comp's palette the build uses. `detail` and `detail_raw` measure texture and complexity; `detail_added` catches the build adding detail the comp did not have. `bands` measures horizontal band alignment. The verdict weights the fields differently by region kind: a painted plate is judged more on detail than a text region is.

The weights are a function of the region kind, and the full table shows the per-kind emphasis:

```rust
fn weights(kind: Option<&str>) -> (f64, f64, f64, f64) {
    // (structure, color, detail, bands)
    match kind {
        Some("plate") | Some("image") => (0.25, 0.2, 0.5, 0.05),
        Some("texture") => (0.15, 0.35, 0.5, 0.0),
        Some("text") => (0.5, 0.25, 0.15, 0.1),
        Some("control") => (0.45, 0.35, 0.2, 0.0),
        _ => (0.35, 0.25, 0.25, 0.15),
    }
}
```

Source: `crates/comp-verbs/src/comp_diff.rs:53-63`

A plate or image is weighted half on detail; a texture has no structure weight at all; a text region is weighted half on structure.

The measurement itself is symmetric: `score_pair` computes the same structure, color, detail, and band metrics on both images and forms a weighted sum. The asymmetry is in the verdict, and it protects one side only: the comp is the fixed reference, and the build is the variable. `detail_added` is the fraction of detail in the build that has no counterpart in the comp, and the verdict refuses a painted region that added too much:

```rust
    if painted && (s.structure < 0.45 || s.detail_added > 0.4) {
        return "contradicted";
    }
```

Source: `crates/comp-verbs/src/comp_diff.rs:111`

The direction matters. A build that invented a section, an image, or an ornament scores high on detail, but the added detail is exactly what the gate must reject, because the build was supposed to match the comp, not out-draw it. The comp never has to match the build, so there is no "removed detail" field. This is the one-directional reading of a symmetric measurement, and it is the whole point of the `detail_added` field.

The evidence files are the side-by-side image and the heatmap. A human reading a failed gate opens the heatmap and sees which regions drifted, which are missing, and which contradicted the spec. The JSON carries the numbers; the heatmap carries the picture. Both are needed, because a number without a picture hides what drifted, and a picture without a number cannot gate.

## Build-phase gates

`build-phase` is the phase state machine. The phases are fixed:

```rust
pub const PHASES: [&str; 8] =
    ["comps", "spec", "plates", "hero", "sections", "motion", "responsive", "review"];
```

Source: `crates/comp-verbs/src/build_phase.rs:28-29`

The thresholds are constants:

```rust
const HERO_MIN: f64 = 0.72;
const RESPONSIVE_MIN: f64 = 0.65;
const PLATE_MIN: f64 = 0.4;
const PLATE_STRUCTURE_MIN: f64 = 0.4;
```

Source: `crates/comp-verbs/src/build_phase.rs:31-34`

The hero phase requires a score of at least 0.72. Responsive requires at least 0.65. Plates require at least 0.4. The state machine walks `comps` to `spec` to `plates` to `hero` to `sections` to `motion` to `responsive` to `review`.

`--force` is not a free pass. It needs a reason that quotes the user. The quote is evidence that a human authorized the deviation, and it downgrades the comp's authority for that phase.

## Plan and asset review

The plan-review gate lives in `context::component_review::plan::gate`. The review packet is derived from the measured spec, never authored: raster regions are reviewed as their plates, code regions that need a human decision are reviewed as comp crops, and the rest are listed.

A region is flagged when its `flags` array is non-empty or when it is drawn in code rather than sourced as an asset:

```rust
fn flagged(region: &Value) -> bool {
    region["flags"].as_array().is_some_and(|f| !f.is_empty()) || region["codeDrawn"] == true
}
```

Source: `crates/context/src/component_review/plan.rs:14-16`

The flags come from the spec's own measurement: painted material, edge contact, or a baked frame around a view. A code-drawn raster region is one the build drew with code instead of an image asset, which the plan must decide on.

A code region needs a decision item when it is flagged, drawn in code, or is a chrome region that is not a plain container:

```rust
/// A code region needs a decision when it is flagged, drawn in code, or
/// non-container chrome that holds more than a bare ground or straight rules
/// (comp-spec's `surface` reading; a spec without it keeps every such chrome).
fn plan_item(region: &Value) -> bool {
    let kind = region["kind"].as_str().unwrap_or("");
    let plain = region["surface"]["flat"] == true || region["surface"]["rules"] == true;
    matches!(kind, "text" | "control" | "chrome")
        && (flagged(region) || (kind == "chrome" && region["container"] != true && !plain))
}
```

Source: `crates/context/src/component_review/plan.rs:17-25`

A decision item is one entry the human must accept or reject. A raster region's decision item carries its plate image as a preview. A code region's decision item carries its comp crop. Flagged assets sort first, so the human sees the riskiest decisions before the routine ones:

```rust
            if flagged(r) { first.push(item) } else { rest.push(item) }
```

Source: `crates/context/src/component_review/plan.rs:147`

The review packets are bound to reviewed pixels and source hashes, so a plan approved against one set of assets cannot be built against another. A missing or unreadable spec owes a review too: every gate keeps failing closed until the plan is accepted.

Asset capture is evidence, never an approval or a fidelity score. The module header states it:

```rust
//! Diagnostic capture contract. Browser implementation is injected by the CLI.
//! A captured contribution is evidence, never an approval or fidelity score.
```

Source: `crates/comp-verbs/src/asset_capture.rs:1-4`

A capture proves what rendered. It does not say it is good. The gates and the human review say that.

## The build-phase state machine, step by step

The `build-phase` state machine walks eight phases in a fixed order: `comps`, `spec`, `plates`, `hero`, `sections`, `motion`, `responsive`, `review`. Each phase has a gate. A phase cannot advance until its gate passes.

The `comps` phase is where the user approves a composition. The `spec` phase runs `comp-spec` and records the measured spec with its `compSha256`. The `plates` phase builds the plate images the comp calls for. The `hero` phase gates the hero at 0.72. The `sections` phase gates the sections. The `motion` phase checks motion fidelity. The `responsive` phase gates the responsive capture at 0.65. The `review` phase is the human read.

The state lives at `.impeccable/build/state.json`, and each gate writes its evidence next to it: side-by-side images, heatmaps, and JSON scores. The evidence is what makes a gate audit later: a passing phase leaves the proof of why it passed.

`--force` is the override, and it needs a reason that quotes the user. The quote is stored with the phase, so a later review can see who authorized the deviation and what they said. The override downgrades the comp's authority for that phase, which is the honest way to say "the human overrode the reference."

## Evidence integrity

Two detectors close specific cheating paths. `source_pixels` detects a comp crop reused as a plate. The test is normalized cross-correlation of at least 0.995 with a residual of at most 7/255 per channel:

```rust
/// The residual allowance is 7/255 per channel after registration; this is a
/// conservative copy signal, not a provenance proof for arbitrary transforms.
```

Source: `crates/comp/src/source_pixels.rs:8-9`

```rust
            if correlation >= 0.995 && (error / n).sqrt() <= 7.0 {
```

Source: `crates/comp/src/source_pixels.rs:66`

The `displacement` check distinguishes a section pushed below the fold from a missing section. A pushed section is a layout problem; a missing section is a build failure. The gates treat them differently.

The evidence files are themselves part of the trust model. A capture is evidence, never an approval. A score is a measurement, never a verdict on its own. The human approves; the engine measures; the files record both.

## The whole gate in one sentence

The comp-led build is: the user approves an image, the engine hashes its pixels, the spec records the measured composition, the build is scored region by region, and the phases gate at fixed thresholds, with a quoted human reason as the only override. Everything else in this page is the machinery that makes that one sentence enforceable.

The enforceability is the point. Without the pixel hash, the comp can be edited until it matches. Without the region verdicts, a drifted build can pass on an overall score. Without the quoted reason, `--force` is a free pass. Each piece closes one way the gate could be lied to, and together they make the gate mean what it says.

## The comp-led build in one diagram

```mermaid
flowchart TD
    COMP["user approves comp image"] --> HASH["pixel_sha256 recorded"]
    HASH --> SPEC["comp-spec writes spec.json"]
    SPEC --> GATE{"comp-diff: verdict per region"}
    GATE -->|"match"| NEXT["phase passes"]
    GATE -->|"drift / missing / contradicted"| FAIL["phase fails"]
    NEXT --> PHASE{"build-phase: next gate"}
    PHASE -->|"hero >= 0.72"| HERO
    PHASE -->|"responsive >= 0.65"| RESP
    PHASE -->|"plates >= 0.4"| PLATE
    FAIL --> FIX["agent fixes build"]
    FIX --> GATE
    FORCE{"--force"} --> QUOTE["requires a quoted user reason"]
    QUOTE --> NEXT
```

## Aha: the hash is of pixels, not bytes

**Aha:** the approved-comp identity is a SHA-256 of the decoded pixels plus dimensions, not a hash of the file. The obvious choice is to hash the file. The project rejects it because the comp's identity is what the user saw, not what is on disk. A PNG (Portable Network Graphics) can carry a prompt in a `tEXt` chunk or a JPEG can carry a comment, and an agent can rewrite that metadata without changing a single pixel. A file hash would flag that rewrite as tampering and break the build. A pixel hash lets a metadata-only rewrite pass, which is exactly the behavior `embed-prompt` relies on.

The deeper reason is the threat model. The gate exists to stop an agent from editing the comp until the build matches. Editing pixels changes the hash and the gate refuses. Editing metadata does not change what was approved, so it stays the same reference. The hash measures the one thing the user approved: the image.

## What to read next

- [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md): the visual pass and pixel reads the capture provides.
- [06-live-mode.md](06-live-mode.md): the accepted source the build then measures.
- [09-build-test-release.md](09-build-test-release.md): the tests that pin the comp crate's parity.
- [10-end-to-end-workflows.md](10-end-to-end-workflows.md): the comp-led build journey.
