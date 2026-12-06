---
title: Engines and Page Acquisition
---

# Engines and page acquisition: four ways to see one page

The detector has four engines. The text engine scans source files with regex patterns. The static HyperText Markup Language (HTML) engine parses a file and applies a Cascade Style Sheets (CSS) cascade without a browser. The browser engine renders a page through the Chrome DevTools Protocol (CDP) and scans a snapshot natively. The visual pass reads pixels for contrast over images and complex backgrounds. Each engine measures only what its input can prove, and they disagree by design. This page covers each engine, how a page becomes a snapshot, hit tests, pixel contrast, Content Security Policy (CSP), and the mobile and native limits.

## The four engines

| Engine | Input | What it can measure |
|--------|-------|---------------------|
| Text | CSS, JSX, TSX, JavaScript, TypeScript, Vue, Svelte, Astro, other source | Regex patterns, style blocks, CSS-in-JS, page analyzers. No element rules. |
| Static HTML | `.html` plus local CSS | Parsed tree, author cascade, pseudo-elements, hover color. No layout. |
| Browser snapshot | Uniform Resource Locator (URL) or `file://` | Real DOM, computed style, layout, hit tests, scroll reveal, pixels. |
| Visual | Browser and screenshot | Contrast over images and complex backgrounds. |

All four share the `Finding` shape, the registry, inline ignores, rule packs, JavaScript number semantics, and the color math. How a rule reaches an engine is not a registry mapping: each engine calls its own hard-wired rule set, and a rule's `scopes` field is only a filter domain.

There are four execution paths, and they differ in where the rules run and whether WASM is involved:

| Path | Where the rules run | Uses WASM |
|------|---------------------|-----------|
| Native URL scan | Rust process over `SnapshotDom`, hit tests and pixels answered over CDP | No |
| Static HTML parse | Rust process over the parsed `StaticDocument` | No |
| Text regex | Rust process over source text | No |
| Live overlay and extension offscreen | In the page over `JsDom` in WASM | Yes |
| `--cdp` attach | Rust process over `SnapshotDom`, attaching to an already-running page | No |

The native URL scan is the passive one: it injects only the plain-JavaScript snapshot producer, captures the page as JSON, and runs the rules natively. The live overlay and the extension offscreen keep the rules in WASM next to the page, because the bundle is already there. The extension offscreen document reads a `SnapshotDom` in WASM, and the live page probe reads the live DOM through `JsDom`, which imports the `__impeccableDom` object that `browser-bundle/10-probe.js` defines.

The `--cdp` attach row is the same browser engine and the same rule core, but it attaches to a page that is already running in a Chromium-based desktop app. It never launches a browser, never navigates, never resizes, and never closes the page; it scans the page as shown and leaves it as found:

```rust
/// [`super::scan_loaded`] over an attached page: its own viewport, consent and
/// overlay hiding off.
fn scan_attached(page: &mut Page<'_>, url: &str, options: &ScanOptions) -> Result<UrlScan, EngineError> {
```

Source: `crates/browser/src/attach.rs:431-433`

The attach path prepares the page, runs `scan_loaded`, and then restores the page's scroll and video state, failing the scan if it could not put the page back as it was (`crates/browser/src/attach.rs:384-440`).

A page analyzer is a whole-file pass, distinct from a line matcher. A line matcher fires on one line or declaration; a page analyzer fires on an aggregate property of the whole file, such as repeated text across elements or a flat type hierarchy. The text engine runs line matchers first, then page analyzers, then deduplicates.

## The text engine

The text engine is `detect_text`, the port of the old `detect-text.mjs`. Its header names the pipeline:

```rust
//! Port of `cli/engine/engines/regex/detect-text.mjs`: the regex engine for
//! non-HTML sources (CSS, JSX, TSX, Vue, Svelte, Astro, ...): comment
//! stripping, `<style>` block and CSS-in-JS extraction, the inset-stripe scan,
//! line matchers, page analyzers, dedupe, and inline ignores.
```

Source: `crates/detect/src/detect_text.rs:1-6`

The pipeline in order: strip comments, extract `<style>` blocks and CSS-in-JavaScript objects, run line matchers over the stylesheet text, run page analyzers over the whole file, deduplicate, and apply inline ignores. The engine reports an explicit undercount: source text has no element tree, so rules that need elements do not run.

The text engine handles the widest set of file types. It is the engine the design hook runs on every edit, because a hook on an edit site sees source, not a rendered page.

## The static HTML engine

The static HTML engine lives in `crates/html`. It reproduces the old htmlparser2 tree shape and applies a browser-like cascade without a browser. Its engine entry states the order:

```rust
//! Port of `cli/engine/engines/static-html/detect-html.mjs#detectHtml`: the
//! whole static engine run for one HTML file, in the exact JS finding order
//! (element rules in `STATIC_ELEMENT_RULES` order, design-system findings,
//! then the page-level checks for full pages), then inline ignores.
```

Source: `crates/html/src/engine.rs:1-6`

The full pipeline has eight stages:

1. Parse with `html5ever` plus `scraper` plus `ego_tree`. The parse deliberately reproduces the old htmlparser2 tree shape, including synthesized wrapper removal, template flattening, and script and style node types.
2. Collect CSS from `<style>` elements and local `<link rel=stylesheet>` elements. Remote sheets are skipped. `@import` is not followed.
3. Parse rules with a ported css-tree subset. All `@media` and `@supports` blocks apply unconditionally. `@layer` is descended but its order is not modeled.
4. Build the specified store: selector match, specificity as `[ids, classes, types]`, source order, `!important`, and inline styles.
5. Compute styles in pre-order: inheritance, custom properties, defaults, minimal user-agent italic rules, a hover color pass, and a placeholder color pass.
6. Run the static element rules in a fixed order.
7. On full pages only: typography, flat hierarchy, kicker, numbered labels, repeated text, layout, cream palette, skipped heading, HTML patterns, row stripes, and text analyzers.
8. Merge design-system findings, run one rule-pack pass, and apply inline ignores.

The adapter that the binary wires into the engine seam is `StaticHtmlEngine`, which implements the `HtmlEngine` trait from the `detect` crate:

```rust
#[derive(Debug, Default, Clone, Copy)]
pub struct StaticHtmlEngine {
    pub static_rule_pack: Option<&'static dyn crate::engine::StaticRulePack>,
}

impl HtmlEngine for StaticHtmlEngine {
    fn detect_html(
        &self,
        path: &str,
        options: &ScanOptions,
        stderr: &mut dyn std::io::Write,
    ) -> Result<Vec<Finding>, EngineError> {
```

Source: `crates/html/src/static_engine.rs:36-49`

The static engine's known limits are honest. No layout exists, so it cannot measure rectangles or line boxes. Media queries are not evaluated, so a rule behind a mobile breakpoint applies as if it were always active. There is no full user-agent stylesheet, no interaction state, no `@import`, and no layer precedence. When the engine cannot measure, it stands down or keeps the finding.

One apparent contradiction needs resolution: the pipeline has a hover color pass, yet the limits say no interaction state. The two are different things. The hover color pass resolves the author's `:hover` color declarations from the parsed stylesheet, so a rule can read what a link's hover color would be. It does not observe a real hover, because no pointer ever hovers the static tree. The engine computes the declared hover color, not the interaction.

## A cascade walkthrough

Walk one small file through the static engine to see the stages concretely. The file is:

```html
<style>
  .card { border: 2px solid red; }
  @media (max-width: 600px) { .card { border-color: blue; } }
</style>
<div class="card">Hello</div>
```

Stage one parses the tree. Stage two collects the CSS from the `<style>` element. Stage three parses the two rules; the `@media` block is descended and both rules apply, because the engine does not evaluate media queries. Stage four builds the specified store: the `.card` class selector matches the `div`, with specificity `[0, 1, 0]` (no ids, one class, no types).

Stage five computes the style in pre-order. The border color is `red` from the base rule, then `blue` from the media rule, which wins because it comes later in source order. A browser at a 1280-pixel viewport would compute `red`; the static engine computes `blue`. This is the disagreement the table in [00-overview.md](00-overview.md) names, and it is why the engine documents it instead of hiding it.

Stage six runs the static element rules. A rule that reads the border color now sees `blue` and may fire or not. Stage seven runs the page-level checks, because the file is a partial, not a full page, so typography and layout rules are skipped. Stage eight merges the design-system findings and applies inline ignores.

## The visual pass

The visual pass is the fourth engine, and it exists for one measurement the others cannot make: contrast over an image or a complex background. A text color on a solid background is a computed-style question the browser engine answers directly. A text color on a photograph is a pixel question: the browser cannot say what pixel sits behind each glyph from computed style alone.

The visual pass works in two halves. The core makes every decision: which pixels to read, what contrast they imply, whether the rule fires. The page supplies the pixels. The core calls `loadImage` to bring an image into the page-side cache, then `readPixel` for each position it needs:

```rust
/// `IO.readPixel(ref, plan, px, py)` in the page. `reference` is a snapshot id
/// (a page drawable) or a `loadImage` ref (`{ url }`).
```

Source: `crates/browser/src/snapshot_engine.rs:333-335`

The core reads one pixel at a time over CDP (Chrome DevTools Protocol). This is slow compared to a bulk read, but it keeps the decision logic in the Rust process, where it is byte-for-byte the same as the in-page bundle. The page is a dumb pixel source, and the core is the brain.

## Project discovery and configuration

The detect command does more than scan. It walks directories, builds an import graph, detects the framework, and probes the development server port. The `file_system` module owns that work, and the project config shapes every scan.

The config lives at `.impeccable/config.json` with per-user overrides at `.impeccable/config.local.json`. The detector settings are `ignoreRules`, `ignoreFiles`, `ignoreValues`, and `designSystem.enabled`. The command's own usage names them:

```text
Project config:
  Respects .impeccable/config.json and .impeccable/config.local.json detector
  settings: detector.ignoreRules, detector.ignoreFiles, detector.ignoreValues,
  and detector.designSystem.enabled.
```

Source: `crates/detect/src/cli.rs:81-85`

The `--no-config` flag turns all of it off: no project config, no detector ignores, no inline ignore comments, and no DESIGN.md. The `--no-inline-ignores` flag turns off only the in-file waivers, and `--no-design-system` turns off only the design-system context. The three flags are separate because a user may want to keep the project ignores but drop the design system, or keep everything but the in-file waivers.

## What the text engine cannot see

The text engine's limits are worth stating exactly, because they are the source of the most common user confusion. A source file has no element tree, so any rule that needs an element, layout, computed style, or a rendered page cannot run. The engine reports an explicit undercount and says so.

The same rule can fire differently on the same page depending on the engine. A source scan of a JSX file runs the regex rules. A URL scan of the rendered page runs the element, page, layout, and visual rules too. A user who scans source and sees a clean report, then scans the URL and sees findings, is not seeing a bug. They are seeing the difference between what a source file proves and what a rendered page proves.

This is also why the README tells the user to point the CLI at the development server: `npx impeccable detect http://localhost:5173`. The rules that need a rendered page only run there.

## The browser and CDP engine

The browser engine renders a real page. It lives in `crates/browser`. The first decision is which browser to launch, resolved by three override variables in order:

```rust
//! 1. `IMPECCABLE_BROWSER` (explicit override)
//! 2. `PUPPETEER_EXECUTABLE_PATH` (what puppeteer honors)
//! 3. `CHROME_PATH` (chrome-launcher convention)
```

Source: `crates/browser/src/discovery.rs:6-8`

The CDP client is hand-written over the `tungstenite` WebSocket library, not built on the `headless_chrome` crate. The header explains why:

```rust
//! Why hand-written over `tungstenite` rather than `headless_chrome`: the
//! JS engine's observable behaviour is puppeteer's (its launch flags,
//! `newPage` setup, `goto` lifecycle semantics, `evaluate` error text,
//! `screenshot` parameters). `headless_chrome` re-implements those with its
//! own defaults (different flags, its own navigation wait, a tab abstraction
//! that hides lifecycle events, and a `fetch` feature that downloads
//! browsers), so matching puppeteer would mean fighting the crate.
```

Source: `crates/browser/src/cdp.rs:3-11`

The protocol surface is small: a dozen methods and six events. The client is synchronous: one WebSocket, one thread, and events that arrive mid-command are handled by a page state machine.

## The snapshot route

The browser engine does not inject WebAssembly into the page. It injects only the plain-JavaScript snapshot producer, captures the page as JSON (JavaScript Object Notation), and runs the rules natively in the Rust process over `SnapshotDom`. The module header states the reason:

```rust
//! Instead of injecting the WebAssembly detector bundle and running the rules
//! inside the page (which needed `Page.setBypassCSP` so the page's CSP would
//! not refuse `WebAssembly.Module`), URL mode now injects only the plain-JS
//! snapshot producer (`browser-bundle/15-snapshot.js`), captures the page as
//! JSON, and runs the exact same rule core natively in this process over
//! [`SnapshotDom`] — the probe the Chrome extension already proved.
//! No WebAssembly is compiled next to the page, so a strict-CSP site is
//! scanned without bypassing CSP and its blocked inline scripts stay blocked.
```

Source: `crates/browser/src/snapshot_engine.rs:3-13`

The alternative was to inject WASM and call `Page.setBypassCSP`. That would let a strict-CSP site run the detector, but it would also make the scan an active manipulation of the page's security policy. The snapshot route is passive: the scan sees exactly what a visitor sees, including the scripts the page's own CSP blocked.

The capture has a size cap:

```rust
    // allows a capture up to 200 MiB: large commerce pages serialize to 70+ MiB
    let expr = "(function(){ const s = window.__impeccableSnapshot; const c = s.capture({ maxBytes: 200 * 1024 * 1024 }); if (c.error) return { error: c.error }; window.__impCap = c; window.__impIO = s.visualIO(c); return { json: c.json }; })()";
```

Source: `crates/browser/src/snapshot_engine.rs:69-71`

A capture up to 200 MiB (mebibytes) is allowed because large commerce pages serialize to more than 70 MiB. The capture function returns the JSON or an error, and the snapshot parser turns it into a `SnapshotDom`.

## Hit tests

Two facts a snapshot cannot answer up front are supplied over CDP: hit tests and pixel reads. A rule records a miss, the engine answers the points from the live page, and it re-runs to a fixpoint:

```rust
/// Resolve the facts the snapshot asked for (`Needs`): answer the missed hit
/// tests from the live page and re-run — the offscreen `core()` fixpoint
/// (60-offscreen.js). Deterministic runs converge in one or two rounds; the
pub fn resolve_needs<T>(
```

Source: `crates/browser/src/snapshot_engine.rs:244-247`

The text-occlusion grid converges in two rounds. The engine is deterministic: the same page at the same viewport produces the same hits.

The fixpoint loop works like this. A rule asks the DOM a question it can only answer from a live page, such as which element sits under a point. The snapshot cannot answer, so the rule records the point as a `Needs` hit test. The engine reads the `Needs` list, calls `elementFromPoint` over CDP for each point, and supplies the answers as `Facts`. It re-runs the rules with the facts in place. Deterministic runs converge in one or two rounds: the text-occlusion grid, which samples points across text boxes, stabilizes after the second pass because the first pass's answers are stable inputs.

## Pixel contrast

The visual pass runs its decisions in the core natively, but the pixel reads happen in the page. The engine calls back into the page's visual I/O object:

```rust
/// `IO.loadImage(src)` in the page (the visual IO's image cache persists on
/// the page side between passes).
```

Source: `crates/browser/src/snapshot_engine.rs:316-318`

```rust
/// `IO.readPixel(ref, plan, px, py)` in the page. `reference` is a snapshot id
/// (a page drawable) or a `loadImage` ref (`{ url }`).
```

Source: `crates/browser/src/snapshot_engine.rs:333-335`

`loadImage` loads an image into a page-side cache. `readPixel` reads one pixel at a given position from a drawable. The `plan` argument is the pixel-sampling plan the core computed: a `CssPlan` for a drawable that renders Cascading Style Sheets (CSS) backgrounds, or a `RasterPlan` for a raster image. The plan tells the page which pixels to read in which order, so the core makes every contrast decision and the page stays a dumb pixel source.

## Consent, overlays, and validity

Three guards keep the browser engine from reporting on the wrong page. Consent managers are hidden by CSS, never clicked:

```rust
//! ... It never clicks, sets a
```

Source: `crates/browser/src/consent.rs:9`

The full consent sentence is: it never clicks, sets a choice, or records a consent decision, and it undoes the scroll lock or blur the manager applied. The hiding is CSS-only, so the page's consent state is untouched.

The known managers are a named list. OneTrust is the most common, with site examples and selectors:

```rust
        name: "OneTrust",
```

Source: `crates/browser/src/consent.rs:100`

Overlays hide product tours, builder badges, and preloaders. The validity gate refuses to report on pages that are not real content, and its classification is explicit:

```rust
//! A bot challenge, a WAF block page, or an HTTP error page is a real page the
//! rules can run over, and a challenge page is small enough to come back
```

Source: `crates/browser/src/validity.rs:3-4`

The gate recognizes four non-content shapes: a bot challenge (a known bot manager's challenge sheet showing over the viewport), a Web Application Firewall block page, an HTTP error page, and a consent wall (a known consent manager whose page is nothing but the banner). Hiding the consent manager on a pure consent wall would leave next to nothing to scan, so the gate refuses instead. The `--no-consent-hiding` flag turns the gate off and scans the banner as content.

## The snapshot in one diagram

```mermaid
sequenceDiagram
    participant B as browser engine
    participant P as page (15-snapshot.js)
    participant R as Rust process

    B->>B: discover Chrome via overrides
    B->>P: inject natives + snapshot producer
    B->>P: capture({ maxBytes: 200 MiB })
    P-->>B: snapshot JSON + visual IO
    B->>R: parse into SnapshotDom
    R->>R: collect_browser_findings
    R-->>R: record Needs (hit tests, pixels)
    B->>P: elementFromPoint for each miss
    B->>P: readPixel / loadImage
    P-->>B: facts
    B->>R: resolve_needs, re-run to fixpoint
    R-->>B: findings
```

## Mobile and native limits

The browser engine has viewport control: `--viewport 390x844` runs a mobile-width pass. But the detector stays web-only. Native apps do not run through the detector, live mode, or the edit hook, because those three work on HTML and CSS in a browser. Native design commands work from Apple's Human Interface Guidelines or Material 3, and the native audit reads SwiftUI, Compose, React Native, or Flutter source directly. The detector's scope is the web surface.

## Where the engines disagree

The engines are honest about their differences. The disagreements are not bugs; they are the price of measuring different inputs.

| Difference | Static engine | Browser engine |
|------------|---------------|----------------|
| Media queries | All apply unconditionally | Evaluated against the viewport |
| Layout | None | Rectangles and line boxes |
| Selector engine | css-select-shaped | Chrome-shaped (the `selectors` crate tuned to Chrome) |
| Font loading | Cannot see it | `document.fonts` and rendered faces |
| Interaction state | No hover | Real hover and focus |
| CSP | Not relevant (local files) | Passive snapshot, no bypass |

One more split matters. URL scans do not load DESIGN.md, because a remote page is not the user's project. `file://` scans do. Project source scans do. The design-system rules only apply where a project design system exists and can be attributed.

The consent and overlay hiding have matching flags. `--no-consent-hiding` keeps the consent banners on the page, and `--no-overlay-hiding` keeps product tours and preloaders covering the page. Both default to hiding, because a consent manager or a product tour covering the content is not the page the user wants scanned. The validity gate then decides whether the page, after hiding, is real content or just a wall.

## Aha: passive is the whole point

**Aha:** the snapshot route exists because injecting WebAssembly would have forced `Page.setBypassCSP`. The old design injected the detector bundle into the page and called `setBypassCSP` so the page's CSP would allow `WebAssembly.Module`. That made strict-CSP sites scannable, but it also meant the scan was not seeing the page the way a visitor sees it: the page's own blocked inline scripts were now allowed to run.

The snapshot route inverts the trade. Only a plain-JavaScript probe enters the page. The rules run natively in the Rust process over the serialized page. No WASM is compiled next to the page, no CSP is bypassed, and the scan is passive again. The cost is honest and visible: large JSON captures (up to 200 MiB) and a hit-test fixpoint over CDP for the two facts a snapshot cannot answer. The alternative was a faster in-page scan that lied about what the user would experience. The project chose the slower, truer one.

## What to read next

- [03-rule-engine.md](03-rule-engine.md): the `Dom` trait and `SnapshotDom` these engines implement.
- [05-context-hook-and-install.md](05-context-hook-and-install.md): the design hook that runs the text engine on every edit.
- [06-live-mode.md](06-live-mode.md): the live server that reuses the snapshot probe in the browser.
- [07-comp-fidelity.md](07-comp-fidelity.md): the pixel measurements the comp gates build on.
