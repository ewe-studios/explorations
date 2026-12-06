---
title: The Rule Engine
---

# The rule engine: 62 rules, one measurement trait, and honest unknowns

The rule engine is the deterministic core. 62 rules live in a registry. Each rule is a pure function over plain inputs. Rules that need a rendered page run against one trait, `Dom`, which exposes the Document Object Model (DOM) surface the old JavaScript called. The engine never invents a fact it cannot measure: unknown answers are `None`, and a rule stands down instead of guessing. This page covers the registry, the finding shapes, the pure checks, the `Dom` trait, the snapshot selector engine, the motion rule end to end, inline ignores, rule packs, and the frozen call vectors.

## The registry

The registry is one static slice. Each row is an `Antipattern` with a fixed field order:

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Antipattern {
    pub id: &'static str,
    pub category: &'static str,
    /// JS `scopes` (e.g. `['type']`).
    pub scopes: Option<&'static [&'static str]>,
    /// JS `severity` (`'error'`, `'advisory'`); `finding()` defaults it to
    /// `'warning'` when absent.
    pub severity: Option<&'static str>,
    pub name: &'static str,
    pub description: &'static str,
    /// JS `skillSection`.
    pub skill_section: Option<&'static str>,
    /// JS `skillGuideline`.
    pub skill_guideline: Option<&'static str>,
}
```

Source: `crates/foundation/src/registry.rs:14-28`

Every optional field is `None` where the JavaScript object had no such key. The registry holds 62 rows: 31 with category `quality`, 31 with category `slop`. 16 carry `advisory` severity and 2 carry `error`. The rest default to `warning`. A test pins the count:

```rust
assert_eq!(ANTIPATTERNS.len(), 62);
```

Source: `crates/foundation/src/registry.rs:852`

The first rows show the data shape:

```rust
pub static ANTIPATTERNS: &[Antipattern] = &[
    Antipattern {
        id: "side-tab",
        category: "slop",
        scopes: None,
        severity: None,
        name: "Side-tab accent border",
        description: "Thick colored border on one side of a card — the most recognizable tell of AI-generated UIs. Use a subtler accent or remove it entirely.",
        skill_section: Some("Visual Details"),
        skill_guideline: Some("colored accent stripe"),
    },
```

Source: `crates/foundation/src/registry.rs:32-44`

How a rule reaches an engine is not a mapping in the registry. Each engine calls its own hard-wired rule set: the text engine runs its list of matchers and page analyzers, the static HTML engine runs its `STATIC_ELEMENT_RULES` order, and the browser driver runs its element and page passes. A rule's `scopes` field is a filter domain: a rule with `scopes: Some(&["type"])` is filtered by the `--scope type` flag, nothing more. The `RULE_ENGINE_SUPPORT` table documents capability, not wiring:

```rust
/// JS `RULE_ENGINE_SUPPORT`.
pub const RULE_ENGINE_SUPPORT: &[(&str, &[&str])] = &[
    ("regex", &["source", "page-analyzer"]),
    ("static-html", &["element", "page"]),
    ("browser", &["element", "page", "layout"]),
    ("visual", &["visual-contrast"]),
];
```

Source: `crates/foundation/src/registry.rs:684-690`

The two categories are one sentence each. A `quality` rule flags a design problem: cramped padding, a skipped heading, low contrast. A `slop` rule flags a tell of AI-generated output: the side-tab accent border, the overused font, the purple-to-blue gradient.

## Finding and RuleHit

Two record types carry results. A `Finding` is the output record every engine prints. A `RuleHit` is the intermediate a pure check returns.

The `Finding` carries the user-facing fields plus an open set of extras:

```rust
pub struct Finding {
    pub antipattern: String,
    pub name: String,
    pub description: String,
    pub severity: String,
    /// JS `ap.category || null`.
    pub category: Option<String>,
    pub file: String,
    #[serde(with = "crate::js::json_number")]
    pub line: f64,
    pub snippet: String,
    /// JS `advisory: true`, derived from the effective severity (#709).
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub advisory: Option<bool>,
    /// Extra keys spread onto the finding by callers, in insertion order.
    #[serde(flatten)]
    pub extras: Map<String, Value>,
}
```

Source: `crates/foundation/src/findings.rs:13-28`

The `line` field is a `f64`, not an integer, because JavaScript numbers have no integer type and the output must match byte for byte. The `extras` map preserves insertion order because JavaScript Object Notation (JSON) key order is part of the output contract.

Two structs in this repository are named `Finding`, and they are not the same type. This page's `Finding` is the detector finding, from `crates/foundation/src/findings.rs`, with fields `antipattern`, `name`, `description`, `severity`, `category`, `file`, `line`, `snippet`, `advisory`, and extras. The staleness finding in [05-context-hook-and-install.md](05-context-hook-and-install.md) is a different struct in `crates/context/src/staleness.rs`, with fields `id`, `artifact`, `path`, `severity`, `summary`, and `fix`. The two also use different severity vocabularies: the detector finding's severity is `warning`, `advisory`, or `error`, while the staleness finding's severity is `auto`, `mention`, or `route`. They share a name and nothing else.

The `RuleHit` is what a pure check produces. It names a rule and a snippet, and may override the registry severity:

```rust
pub struct RuleHit {
    pub id: String,
    pub snippet: String,
    /// A per-finding severity that overrides the rule's registry severity,
    /// such as `advisory` on a contrast ratio just under its bar. `None`
    /// keeps the registry's. The engines carry it onto the finding they
    /// print, and the finding's `advisory` flag is derived from it. The
    /// recorded call vectors predate the field and compare `{ id, snippet }`
    /// only.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub severity: Option<String>,
}
```

Source: `crates/foundation/src/rules/types.rs:36-49`

A check returns `Vec<RuleHit>`. The engine turns each hit into a `Finding` by looking up the id in the registry and attaching the file, line, and snippet. The registry lookup is why a rule pack must register its rows before any scan: without registration, a pack's hit has no name, description, category, or severity to print.

## Pure checks

The pure checks live in `crates/core/src/checks/rules.rs`. Each is a function over a plain options struct. They have no I/O, no DOM, and no browser. They are the functions the frozen call vectors replay.

The motion rule is the cleanest worked example. Its input is `MotionOpts`:

```rust
pub struct MotionOpts {
    pub tag: String,
    pub animation_name: Option<String>,
    pub timing_functions: Option<String>,
    pub class_list: Option<String>,
}
```

Source: `crates/foundation/src/rules/types.rs:452-457`

The check is a short series of independent tests. Each test pushes a `RuleHit` when it fires:

```rust
pub fn check_motion(opts: &MotionOpts) -> Vec<RuleHit> {
    if set_has(SAFE_TAGS, &opts.tag) {
        return Vec::new();
    }
    let mut findings = Vec::new();
    if let Some(name) = opts.animation_name.as_deref() {
        if !name.is_empty() && name != "none" && BOUNCE_NAME.is_match(name) {
            findings.push(RuleHit::new("bounce-easing", format!("animation: {name}")));
        }
    }
    if let Some(cls) = opts.class_list.as_deref() {
        if !cls.is_empty() && TW_ANIMATE_BOUNCE.is_match(cls) {
            findings.push(RuleHit::new(
                "bounce-easing",
                "animate-bounce (Tailwind)".to_string(),
            ));
        }
    }
    if let Some(tf) = opts.timing_functions.as_deref() {
        if !tf.is_empty() {
            for m in BEZIER_RE.captures_iter(tf) {
                let y1 = parse_float(&m[2]);
                let y2 = parse_float(&m[4]);
                if y1 < -0.1 || y1 > 1.1 || y2 < -0.1 || y2 > 1.1 {
                    findings.push(RuleHit::new(
                        "bounce-easing",
                        format!("cubic-bezier({}, {}, {}, {})", &m[1], &m[2], &m[3], &m[4]),
                    ));
                    break;
                }
            }
        }
    }
    findings
}
```

Source: `crates/core/src/checks/rules.rs:2067-2095`

Three independent detectors produce the same rule id, `bounce-easing`. The first catches an animation name that matches a bounce pattern. The second catches the Tailwind class `animate-bounce`. The third parses cubic-bezier easing functions and flags a control point whose vertical coordinate leaves the normal range of negative 0.1 to 1.1. A control point outside that range means the animation overshoots, the signature of a bounce.

The `SAFE_TAGS` guard exits early for tags where motion is expected. The check never reasons about the whole page. It only reads the four fields it is given. This is the property that makes it replayable: the same four fields always produce the same hits.

## The Dom trait

Rules that need a rendered page run against the `Dom` trait in `crates/foundation/src/browser/dom.rs`. The trait is the measurement surface the old JavaScript adapters called. Each method maps one DOM API call:

```rust
/// An element handle. `0` is never a valid element (the JS registry keeps
/// index 0 empty), so `Option<ElId>` marshals as a plain u32.
pub type ElId = u32;

/// The DOM measurement surface. Element handles are opaque `u32`s.
pub trait Dom {
    // ── document / window ─────────────────────────────────────────────
    fn document_element(&self) -> Option<ElId>;
    fn body(&self) -> Option<ElId>;
    /// `document.querySelectorAll(sel)` (root `None`) or `el.querySelectorAll(sel)`.
    fn query_all(&self, root: Option<ElId>, selector: &str) -> Result<Vec<ElId>, SelectorError>;
    /// `document.querySelector(sel)` / `el.querySelector(sel)`.
    fn query_one(&self, root: Option<ElId>, selector: &str) -> Result<Option<ElId>, SelectorError>;
    fn inner_width(&self) -> f64;
    fn inner_height(&self) -> f64;
```

Source: `crates/foundation/src/browser/dom.rs:17-93`

An `ElId` is a `u32` handle, not a pointer. In the browser the handle is an index into a JavaScript-side registry. In a snapshot it is the node's index in the serialized tree. `0` means null.

The trait is large: document and window access, tree navigation, attributes, text, computed style, geometry, image load state, and the flat tree for shadow DOM. The critical design is the honest default. Every fact the probe may not have measured returns `None` by default, and a caller must stand down:

```rust
    /// The rows the element's rendered text occupies: one rect per line box,
    /// top to bottom. `None` when this DOM cannot say where the lines are.
    fn text_line_rects(&self, _el: ElId) -> Option<Vec<Rect>> {
        None
    }
```

Source: `crates/foundation/src/browser/dom.rs:240-261`

A rule that reads line boxes gets `None` from a snapshot recorded before line boxes were captured, and it stops rather than dividing a text union by a line height and calling the pieces lines. The comment spells out why: the union of a long first line and a short tail says nothing about either.

The selector methods return `Result` because the JavaScript wrapped `querySelector` in try/catch for invalid selectors. The shared helper `closest_or_none` keeps that fallback at call sites:

```rust
/// `el.closest(sel)` where the JS wrapped the call in `try/catch` and treated
/// a throw as "no match".
pub fn closest_or_none(dom: &dyn Dom, el: ElId, selector: &str) -> Option<ElId> {
    dom.closest(el, selector).unwrap_or(None)
}
```

Source: `crates/foundation/src/browser/dom.rs:586-588`

## SnapshotDom and the selector engine

A snapshot is a serialized page. Two facts cannot be serialized ahead of time: hit tests and pixels. The snapshot carries a `Needs` list and the caller supplies `Facts` in answer:

```rust
/// Facts a run asked for and the page must supply.
#[derive(Debug, Clone, Default, Deserialize, Serialize, PartialEq)]
pub struct Needs {
    /// `[x, y]` points to hit-test.
    #[serde(default, rename = "hitTests")]
    pub hit_tests: Vec<[f64; 2]>,
}

/// Facts supplied in answer to [`Needs`] (also accepted inline in the
/// snapshot as `hits`).
#[derive(Debug, Clone, Default, Deserialize, Serialize)]
pub struct Facts {
    #[serde(default)]
    pub hits: Vec<HitTest>,
```

Source: `crates/foundation/src/browser/snapshot.rs:400-419`

`SnapshotDom` implements the `Dom` trait over the parsed snapshot. It caches selector compilation and hit-test answers:

```rust
pub struct SnapshotDom {
    pub snap: Snapshot,
    hits: RefCell<HashMap<(u64, u64), (Option<ElId>, Vec<ElId>)>>,
    misses: RefCell<Vec<[f64; 2]>>,
    missed_keys: RefCell<HashSet<(u64, u64)>>,
    selectors: RefCell<HashMap<String, Option<Selector>>>,
    closest_cache: RefCell<HashMap<(ElId, String), Result<Option<ElId>, SelectorError>>>,
    text_cache: RefCell<HashMap<ElId, String>>,
    unknown_props: RefCell<Vec<String>>,
    shown_on_scroll: RefCell<HashMap<ElId, bool>>,
    scroll_probes: RefCell<Vec<ElId>>,
}
```

Source: `crates/foundation/src/browser/snapshot.rs:673-687`

The selector engine is a separate module. It uses the `selectors` crate (Servo and Firefox's engine) and tunes it to Chrome's behavior, because the rules pass their selectors verbatim and must see the same answers whether the probe is the live DOM or a snapshot:

```rust
//! A CSS selector engine over a page snapshot, tuned to what Chrome's
//! `querySelector` / `matches` / `closest` accept and match, so the rules
//! (which pass their selectors verbatim, see `dom.rs`) see the same answers
//! whether the probe is the live DOM or a [`super::snapshot::Snapshot`].
```

Source: `crates/foundation/src/browser/selector.rs:1-5`

The tuning list is concrete. Unknown pseudo-classes are parse errors, as Chrome throws. `::-webkit-*` pseudo-elements parse. User-action pseudo-classes such as `:hover` and `:checked` match through the state list the snapshot recorded. `:visited` never matches, because Chrome hides it from scripts too. Type and attribute-name matching is ASCII-case-insensitive for HTML and case-sensitive for SVG. This is one of two selector engines in the repository: the static HTML engine uses a css-select-shaped engine, and this one observes the browser.

The browser adapters in `crates/core/src/browser/` implement each rule against the trait. The motion rule's adapter shows the second half of the worked example. It reads computed style from the DOM and calls the same pure check:

```rust
    let timing: Vec<String> = [
        dom.style(el, "animationTimingFunction"),
        dom.style(el, "transitionTimingFunction"),
    ]
    .into_iter()
    .filter(|s| !s.is_empty())
    .collect();
    let animation_name = dom.style(el, "animationName");
    let mut hits = check_motion(&MotionOpts {
        tag,
        animation_name: Some(animation_name.clone()),
        timing_functions: Some(timing.join(" ")),
        class_list: Some(class_attr(dom, el)),
    });
```

Source: `crates/core/src/browser/element_checks.rs:3573-3587`

The adapter then refines the pure result with a fact only a live page has: the keyframes. A bounce by name is not a bounce if every named keyframe only pulses:

```rust
    if hits.iter().any(|h| h.id == "bounce-easing" && h.snippet.starts_with("animation: "))
        && animation_names_only_pulse(dom, &animation_name)
    {
        hits.retain(|h| !(h.id == "bounce-easing" && h.snippet.starts_with("animation: ")));
    }
    hits
```

Source: `crates/core/src/browser/element_checks.rs:3591-3595`

The pure check and the browser adapter share the same core. The adapter adds a suppression that the pure check cannot know about. This two-layer shape repeats across the browser rules: a pure, replayable core, and a thin adapter that reads the DOM.

## Inline ignores

A finding can be waived where it lives. Three directive forms exist: `impeccable-disable` (whole file), `impeccable-disable-line` (the current line), and `impeccable-disable-next-line` (the next line). The parser splits content into lines and assigns each directive to a scope:

```rust
pub fn parse_inline_ignores(content: Option<&str>) -> InlineIgnores {
    let mut result = InlineIgnores::default();
    let text = content.unwrap_or("");
    if !HAS_DIRECTIVE_RE.is_match(text) {
        return result;
    }
    for (i, line) in text.split('\n').enumerate() {
        for m in DIRECTIVE_RE.captures_iter(line) {
            let variant = js::to_lower_case(m.get(1).unwrap().as_str());
            let rules = parse_rule_list(m.get(2).map(|g| g.as_str()).unwrap_or(""));
            if variant == "disable" {
                add_rules(&mut result.file, &rules);
            } else if variant == "disable-line" {
                add_rules(get_set(&mut result.line, i + 1), &rules);
            } else {
                // disable-next-line on line i+1 targets line i+2.
                add_rules(get_set(&mut result.next_line, i + 2), &rules);
            }
        }
    }
    result
}
```

Source: `crates/foundation/src/inline_ignores.rs:95-117`

The cheap bail-out regex skips files with no directive at all, so the parse costs almost nothing on the common path. A rule id of `*` waives every rule.

A concrete directive in a source file looks like this, and it travels with the file:

```html
<!-- impeccable-disable overused-font: exported brand doc -->
.brand { font-family: Inter }
/* impeccable-disable-line design-system-font */
// impeccable-disable-next-line bounce-easing: intentional bounce
```

Source: `crates/detect/src/cli.rs:93-95` (the usage text's inline-ignore examples)

The first line waives `overused-font` for the whole file. The second waives `design-system-font` on its own line. The third waives `bounce-easing` on the next line. Each carries a reason after the rule id. Omitting the id, or using `*`, waives every rule in that scope.

## Rule packs

The built-in rules are compiled in and always run. A rule pack is how a downstream crate adds rules without forking the engine. The trait is object-safe and every hook defaults to empty:

```rust
pub trait RulePack: Send + Sync + std::fmt::Debug {
    /// The pack's registry rows. [`install`] hands these to
    /// [`crate::registry::extend`].
    fn registry(&self) -> &'static [Antipattern];

    /// Text/source engine, once per file, after the built-in matchers and
    /// page analyzers and before inline ignores. `ext` is the lowercased
    /// extension with its dot (`".tsx"`), empty for a file without one.
    fn check_text(&self, content: &str, file_path: &str, ext: &str) -> Vec<Finding> {
        let _ = (content, file_path, ext);
        Vec::new()
    }

    /// Browser rules over the DOM probe, once per element in the driver's
    /// element loop (same skipped elements as the built-ins), after the
    /// built-in element rules.
    fn check_element_dom(&self, dom: &dyn Dom, el: ElId) -> Vec<BrowserFinding> {
        let _ = (dom, el);
        Vec::new()
    }

    /// Browser page-level rules, after the built-in page passes.
    fn check_page_dom(&self, dom: &dyn Dom) -> Vec<ElFinding> {
        let _ = dom;
        Vec::new()
    }
}
```

Source: `crates/foundation/src/rule_pack.rs:36-71`

Registration is append-only and idempotent per pack, and panics on an id collision. A pack can never shadow a built-in rule. With no pack installed, nothing changes, which the oracle enforces byte for byte.

The two browser hook types are the intermediate records the browser rules produce before they become findings. A `BrowserFinding` is an element-scoped hit: a rule id, an element handle, and a snippet, grouped under the element the adapter read. An `ElFinding` is the page-level variant, with an optional element (`el: None` means `document.body`). Both travel through the disabled-rule filter and are converted to `Finding` records by the driver, which resolves the id in the registry and attaches the file, line, and snippet. The hook names matter: `check_element_dom` runs once per element in the driver's element loop, and `check_page_dom` runs after the page passes.

Who calls `rule_pack::install`? It is a free function, not a trait method, and the host calls it once at startup before any scan. The `cli` crate calls `pack.install()` on its `InstalledPack` before routing, which registers the pack's rows in the registry so every later finding can resolve the pack's ids to a name, description, category, and severity.

Page analyzers are whole-file passes, distinct from line matchers. A line matcher looks at one line or one declaration and fires on a pattern, such as a bounce easing function on one rule. A page analyzer looks at the whole file and fires on an aggregate property, such as repeated text across many elements or a flat type hierarchy. The text engine runs both, in that order, and deduplicates after.

## Frozen call vectors

The pure checks are pinned by 16,058 frozen call records. The records live in JSON Lines (JSONL) files under `tests/oracle/vectors/calls/`. They were recorded from the instrumented JavaScript before it left the tree, so they cannot be regenerated.

A dispatcher replays each recorded call through the Rust functions:

```rust
pub fn call(module: &str, fn_name: &str, args: &[Value]) -> Option<Value> {
    if let Some(v) = impeccable_foundation::vectors::call(module, fn_name, args) {
        return Some(v);
    }
    if let Some(v) = crate::checks::vectors_a::call(module, fn_name, args) {
```

Source: `crates/core/src/vectors.rs:27-31`

The replay arm for the motion rule reconstructs the options from the recorded JavaScript arguments and compares the hits:

```rust
        "checkMotion" => {
            let opts = rules::MotionOpts {
                tag: str_or_empty(f(0, "tag")),
                animation_name: opt_str(f(0, "animationName")),
                timing_functions: opt_str(f(0, "timingFunctions")),
                class_list: opt_str(f(0, "classList")),
            };
            hits_to_js(&rules::check_motion(&opts))
        }
```

Source: `crates/core/src/checks/vectors_a.rs:326-333`

The vector test replays the whole corpus and fails on any mismatch. This is a stronger gate than unit tests: a unit test encodes what the author thinks the function should do, while a frozen vector encodes what the shipped JavaScript actually did, including its bugs. The `RuleHit` comment notes the vectors predate the severity field and compare only `{ id, snippet }`, a reminder that the contract is the historical output, not the current struct.

## FakeDom and the test doubles

The unit tests need a DOM without a browser. `FakeDom` in `crates/foundation/src/browser/fake_dom.rs` is a table-driven test double. A test declares elements, their attributes, computed styles, and geometry, and runs a rule against the table. The `LightTreeOnly` probe in the `Dom` module's own tests is the minimal version: every method returns an empty default, and the tests check that a probe with no image state answers unknown rather than failed.

The test doubles exist because the pure checks are only half the story. A browser rule runs the pure check plus a thin adapter that reads the DOM. The adapter's logic, the part that decides which computed style to read and which suppression to apply, is exactly what the frozen vectors do not cover, because the vectors only replay the pure functions. The FakeDom tests are what cover the adapters. This is the test-strategy split: vectors pin the pure core, and table-driven fakes pin the adapters.

## Registry extension and append-only rules

Rule-pack registration is append-only. The `extend` function adds a pack's rows to a separate list that every lookup consults after the built-ins, and it panics on an id collision:

```rust
/// Register a rule pack's rows. Every registry lookup then resolves them
/// after the built-ins. Calling it again with the same slice is a no-op, so a
/// pack that installs itself from more than one entry point is safe.
///
/// Callers register at startup, before any scan. There is no way to
/// unregister: a rule pack is a property of the process, not of a run.
```

Source: `crates/foundation/src/registry.rs:714-719`

The append-only rule is what makes the oracle byte-identical with no pack installed. The built-in list is never mutated, and a pack's rows live in a separate slice. A lookup reads the built-ins first, then the registered slices, so a pack can add rows but never reorder or shadow the built-ins.

The lock is poisoned-tolerant by design. If a panic elsewhere poisons the registry lock, the reader still returns the registered rows, because ignoring the poison keeps a rejected `extend` from making every later lookup miss the rows that did register.

## The engine in one diagram

```mermaid
flowchart TD
    REG["registry: 62 Antipattern rows"] --> LOOKUP["finding() resolves id to name, description, severity"]
    PURE["pure checks: check_motion(opts)"] --> HITS["Vec of RuleHit"]
    ADAPTER["browser adapters read Dom"] --> PURE
    PURE --> HITS
    HITS --> FINDING["engine builds Finding"]
    FINDING --> LOOKUP
    LOOKUP --> IGNORES["inline ignores filter"]
    IGNORES --> OUT["printed findings"]
    VECTORS["16,058 frozen calls"] -.replays.-> PURE
    SNAP["SnapshotDom"] -.implements.-> DOM["Dom trait"]
    JS["JsDom in WASM"] -.implements.-> DOM
    ADAPTER -.reads.-> DOM
```

## Aha: the unknown is a first-class answer

**Aha:** the `Dom` trait's default for nearly every optional fact is `None`, and the callers are required to treat `None` as "stand down", not as a false. This is the opposite of the usual adapter design. A typical browser abstraction would invent a value: a missing line-box measurement would be approximated from the text union and the line height, a missing animation state would be assumed idle, a missing image load state would be assumed loaded. The project rejects every one of those. The comment on `text_line_rects` is explicit: a caller never divides a union by a line height and calls the pieces lines, because the union of a long first line and a short tail says nothing about either.

Why does this matter? Because the whole system is built on one rule core running in four places with different information: the native text and static HTML engines, the native browser URL scan over `SnapshotDom`, the live overlay and extension offscreen over `JsDom` in WebAssembly (WASM), and the test doubles over `FakeDom`. A snapshot recorded last week lacks facts the live page has today. The honest `None` is what keeps the snapshot engine, the live WASM probe, and the tests from silently diverging. A rule that guesses would report a finding on the snapshot and miss it live, or the reverse, and the oracle would catch neither. The `None` makes the information gap visible in the type system, so every engine states its limits instead of faking them.

One reconciliation is worth stating: the native URL scan does not run WASM at all, while the live overlay and the extension offscreen do. The native URL scan injects only the plain-JavaScript snapshot producer, captures the page as JSON, and runs the rules natively over `SnapshotDom`. WASM still runs in the live overlay and the extension offscreen document, where the bundle is already inside the page. So the four places are the text and static engines, the native URL scan over `SnapshotDom`, the live and extension path over `JsDom` in WASM, and the tests over `FakeDom`.

The WASM `JsDom` is thin: every method is one imported function over the probe object the page defines. `browser-bundle/10-probe.js` defines `const __impeccableDom = {...}`, and the WASM bindings import it by name:

```rust
#[wasm_bindgen(js_namespace = __impeccableDom)]
extern "C" {
    fn document_element() -> u32;
    fn body() -> u32;
```

Source: `crates/wasm/src/js_dom.rs:17-20`

The header states the split:

```rust
//! [`Dom`] implemented over the JS probe object the in-page bundle defines
//! (`browser-bundle/10-probe.js`, `const __impeccableDom = {...}`).
```

Source: `crates/wasm/src/js_dom.rs:1-3`

So the live overlay runs the WASM core over `JsDom` against the live page, the extension offscreen document runs the same WASM core over a captured `SnapshotDom`, and the native URL scan runs the same core natively over `SnapshotDom` with no WASM at all. Three probes, one core, and the core never knows which.

## What to read next

- [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md): the four engines that implement this trait and produce the snapshots.
- [05-context-hook-and-install.md](05-context-hook-and-install.md): the design hook that runs the immediate tier of these rules on every edit.
- [09-build-test-release.md](09-build-test-release.md): the oracle and vector replay gates that pin this engine.
- [01-architecture.md](01-architecture.md): where the rule crates sit in the dependency graph.
