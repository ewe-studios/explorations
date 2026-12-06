---
title: Architecture
---

# Architecture: one workspace, three trees, and an engine seam

Impeccable is one Cargo workspace of 18 crates, one canonical skill source, and a build system that generates 21 provider distributions. The repository holds three kinds of trees: source, generated but tracked, and generated but ignored. The architecture is acyclic: the pure rule crates sit at the bottom, the engines and verbs sit above them, and one command-line binary wires everything together through two trait objects. This page maps the repository, the crates, the dependency direction, and one end-to-end data flow.

## The repository map

The source root holds far more than the crates. The tree splits by purpose.

| Area | Paths | Role |
|------|-------|------|
| Skill source | `skill/SKILL.src.md`, `skill/reference/*.md`, `skill/agents/*.md`, `skill/scripts/` | The canonical instructions |
| Build tooling | `scripts/build.js`, `scripts/lib/transformers/` | One source becomes 21 distributions |
| Rust workspace | `crates/`, `Cargo.toml`, `rust-toolchain.toml` | The deterministic engine |
| Page JavaScript | `browser-bundle/*.js` | The WASM bundle's measurement probe |
| Extension shell | `extension/` (minus `detector/`) | Chrome extension manifest and pages |
| npm shim | `cli/` | The locator package that execs the binary |
| Tests | `tests/` | The oracle, vectors, fixtures, and suites |
| Docs | `docs/` | Engine map, contracts, decisions |

The engine map in the project's own words names every crate and its job:

```text
crates/
  cli          the `impeccable` binary: verb router, exit codes
  common       Io handle (stdout/stderr/stdin/env/cwd), path + process helpers,
               the HTTP/1.1 server core (`http`) behind every local server
  context      context, doctor, staleness, signals, concept-seed, pin, ...
  hook         the design hook (hook, hook-before-edit, hook-admin)
  live         live mode: server, wrap, accept, manual edits, Svelte/Vue
  skills       install / update / check / link (the old npm CLI verbs)
  comp         comp-fidelity pure libs (raster, png, metrics, fonts)
  comp-verbs   build-phase, comp-diff, comp-spec, font-match
  detect       `impeccable detect`: file walk, config, ignores, output, regex engine
  html         the static HTML engine: parser, cascade, static DOM, rule adapters
  browser      the URL engine: Chrome discovery, CDP, snapshot, visual pass
  foundation   JS-semantics helpers, color, findings, the rule registry, inline
               ignores, the Dom trait, SnapshotDom, and the plain-data types
               every check takes in and hands back
  core         the rule logic: every `check_*` / `scan_*` and its heuristics,
               the browser rule adapters, the visual-contrast decisions
  wasm         wasm-bindgen exports over `core` (the in-page bundle and the
               extension's offscreen core)
  bundle       the page JS plus the bundler: in-page bundle, extension
               pieces, registry JSON, the wasm-pack call
  xtask        `cargo xtask bundle`: the workspace's caller of `bundle`
```

Source: `docs/ENGINE.md:24-46`

That quote is partial: it names 16 crates and omits `agents` (the harness hook and agent-management install engine) and `account` (sign-in, Pro licensing, telemetry). The dependency table below is complete for all 18.

The workspace manifest confirms the flat membership:

```toml
[workspace]
resolver = "2"
members = ["crates/*"]

[workspace.package]
version = "0.1.23"
edition = "2021"
license = "Apache-2.0"
publish = false
```

Source: `Cargo.toml:4-12`

The release profile is aggressive because the hook runs the binary on every edit:

```toml
[profile.release]
opt-level = 3
lto = "fat"
codegen-units = 1
strip = true
panic = "abort"
```

Source: `Cargo.toml:43-48`

`lto = "fat"` (fat link-time optimization), one code generation unit, stripped symbols, and abort on panic all shrink and speed the binary. The hook pays process start-up cost on every edit, so a small fast binary is a product requirement, not a preference.

## The three trees

The repository deliberately commits some generated output and ignores other generated output. The rule is installability: anything a harness or a source-checkout consumer must read is committed. Anything a build can reproduce is ignored.

### Source tree

These files are the truth. Changes begin here.

- `skill/SKILL.src.md`, `skill/reference/*.md` (41 files), `skill/agents/*.md` (4 files).
- `skill/scripts/` including the launcher `impeccable`, `impeccable.cmd`, `command-metadata.json`, `engine-checksums.txt`, and the `VERSION` pin.
- `scripts/` including `build.js` and the transformer library.
- `crates/`, `browser-bundle/`, `cli/`, `extension/` minus `detector/`, `ui/`, `vscode/`, `demos/`, `tests/`, `docs/`.
- `.github/` minus the three generated subpaths: the workflows, issue templates, and the marketplace manifest are authored. The generated subpaths are `.github/skills/`, `.github/agents/`, and `.github/hooks/`, which the build writes for GitHub Copilot.

### Generated and tracked

Twenty root harness folders ship at the repository root so that a direct clone, a submodule, or a marketplace installer can read them without running the build: `.agent/`, `.agents/`, `.claude/`, `.cursor/`, `.devin/`, `.dsh/`, `.gemini/`, `.grok/`, `.hermes/`, `.kiro/`, `.omp/`, `.opencode/`, `.pi/`, `.qoder/`, `.rovodev/`, `.trae/`, `.trae-cn/`, `.vibe/`, `.veto/`, and the three generated subpaths of `.github/` (`.github/skills/`, `.github/agents/`, `.github/hooks/`). `.codex/` holds only `hooks.json`; Codex skill output stays in `dist/` because Codex no longer reads `.codex/skills`.

Two more generated artifacts are tracked inside the Rust tree. The live server embeds them at compile time:

- `crates/live/assets/detect-antipatterns-browser.js` (about 3.1 megabytes, one line): the in-page bundle.
- `crates/live/assets/antipatterns.json`: the rule registry as data.

The test assets are tracked too: `tests/oracle/golden/**` (1,369 JSON files) and `tests/oracle/vectors/calls/**` (78 JSON Lines, JSONL, files holding 16,058 call records).

The `.gitattributes` file marks all of it as generated so GitHub collapses it in pull-request views:

```text
crates/live/assets/detect-antipatterns-browser.js -diff linguist-generated
tests/oracle/golden/** -diff linguist-generated
tests/oracle/vectors/**/*.jsonl -diff linguist-generated
crates/live/assets/antipatterns.json linguist-generated
.agent/** linguist-generated
.agents/** linguist-generated
```

Source: `.gitattributes:30-43`

### Generated and ignored

Three kinds of output never enter git: the engine binaries, the extension detector, and the build trees.

- `skill/scripts/bin/` and every provider `scripts/bin/` hold the downloaded engine binaries.
- `extension/detector/` holds the five built pieces: `snapshot.js`, `overlay.js`, `core.js`, `core_bg.wasm`, `antipatterns.json`.
- `dist/` and `build/` hold intermediate build output.

The boundary matters. Binaries are never committed because they are platform-specific, large, and checksum-verified on download. The generated Markdown is committed because an installer reads it directly from the git tree.

## The 18 crates and the dependency graph

Every crate is prefixed `impeccable-`. The dependency direction is one way: leaf crates know nothing about the crates above them.

| Crate | Internal dependencies | Role |
|-------|----------------------|------|
| `impeccable-common` | none | I/O handle, HTTP server core, path and process helpers |
| `impeccable-foundation` | none | JS semantics, color, findings, registry, `Dom` trait |
| `impeccable-comp` | none | Pure image measurement and font fingerprinting |
| `impeccable-core` | foundation | The rule logic, re-exporting foundation |
| `impeccable-detect` | common, core | The detect command and the text engine |
| `impeccable-html` | common, core, detect | The static HTML engine |
| `impeccable-browser` | common, core, detect | The URL and CDP engine |
| `impeccable-context` | common, comp, core | Context boot and utility verbs |
| `impeccable-comp-verbs` | common, comp, context | Comp gates that orchestrate a build |
| `impeccable-hook` | common, comp-verbs, context, core, detect | The design hook |
| `impeccable-live` | common, context, core, hook | Live variant mode |
| `impeccable-skills` | common, context, detect | Install, update, check, link |
| `impeccable-agents` | common | Harness hook and agent management |
| `impeccable-account` | common, context | Sign-in, Pro license, telemetry |
| `impeccable-bundle` | core | Page JavaScript plus the WASM bundler |
| `impeccable-wasm` | core, detect (optional), html (optional) | WASM exports over core |
| `impeccable` (the CLI) | all of the above | The binary: verb router and wiring |
| `xtask` | bundle | `cargo xtask bundle` |

The graph as a diagram. Arrows mean "depends on":

```mermaid
flowchart TD
    common["common"] 
    foundation["foundation"]
    comp["comp"]
    core["core"] --> foundation
    detect["detect"] --> common
    detect --> core
    html["html"] --> common
    html --> core
    html --> detect
    browser["browser"] --> common
    browser --> core
    browser --> detect
    context["context"] --> common
    context --> comp
    context --> core
    compverbs["comp-verbs"] --> common
    compverbs --> comp
    compverbs --> context
    hook["hook"] --> common
    hook --> compverbs
    hook --> context
    hook --> core
    hook --> detect
    live["live"] --> common
    live --> context
    live --> core
    live --> hook
    skills["skills"] --> common
    skills --> context
    skills --> detect
    agents["agents"] --> common
    account["account"] --> common
    account --> context
    bundle["bundle"] --> core
    wasm["wasm"] --> core
    wasm --> detect
    wasm --> html
    cli["cli"] --> account
    cli --> agents
    cli --> browser
    cli --> common
    cli --> comp
    cli --> compverbs
    cli --> context
    cli --> core
    cli --> detect
    cli --> hook
    cli --> html
    cli --> live
    cli --> skills
    xtask["xtask"] --> bundle
```

Three crates have no dependencies: `common`, `foundation`, and `comp`. They are the pure floor. Everything above them adds I/O, engines, or orchestration.

The CLI is the only crate that depends on nearly everything. Its manifest is the wiring table:

```toml
impeccable-account = { workspace = true }
impeccable-common = { path = "../common" }
impeccable-context = { path = "../context" }
impeccable-browser = { path = "../browser" }
impeccable-detect = { path = "../detect" }
impeccable-html = { path = "../html" }
impeccable-hook = { path = "../hook" }
impeccable-live = { path = "../live" }
impeccable-skills = { path = "../skills" }
impeccable-core = { workspace = true }
impeccable-comp = { workspace = true }
impeccable-comp-verbs = { workspace = true }
impeccable-agents = { workspace = true }
```

Source: `crates/cli/Cargo.toml:16-28`

The `wasm` crate keeps `detect` and `html` optional. The `detect` feature exists for hosts that cannot exec a binary, such as Cloudflare Workers:

```toml
pure-exports = ["impeccable-core/vectors"]
detect = ["dep:impeccable-detect", "dep:impeccable-html"]
impeccable-core = { workspace = true }
impeccable-detect = { workspace = true, optional = true }
impeccable-html = { workspace = true, optional = true }
```

Source: `crates/wasm/Cargo.toml:10-14`

## Why the split exists

The crate boundaries follow one question: what is a check written against?

The `foundation` crate holds the vocabulary every rule is written against: the `Finding` struct, the `Antipattern` registry rows, the color math, and the `Dom` trait. It has no file system, process, or network access, so it compiles to WASM. The `core` crate holds the actual rule logic and re-exports foundation so a consumer names one crate: `impeccable_core::js`, `impeccable_core::color`, `impeccable_core::checks::rules::check_colors`.

The engines sit above. The `detect` crate owns the text engine and the command. The `html` and `browser` crates own the static and rendered engines. They depend on `detect` only for the shared types and configuration, not for behavior.

The verb crates (`context`, `hook`, `live`, `skills`, `account`, `comp-verbs`, `agents`) own runtime commands. The `comp` crate is pure measurement and knows nothing about commands; `comp-verbs` turns that measurement into gates.

The `bundle`, `wasm`, and `xtask` crates close the loop: `core` becomes a WASM module, `bundle` assembles the page JavaScript and the module, and `xtask` is the command-line caller.

## The engine seam

The seam between `detect` and the engines is dependency inversion. The `detect` crate defines two traits. The concrete engines live in `html` and `browser`, which depend on `detect`. The binary wires the concrete types into a struct of trait objects.

```rust
pub trait HtmlEngine {
    /// Scan one `.html` / `.htm` file. Any stderr the engine writes (the JS
    /// DEGRADED notice) goes through `stderr`.
    fn detect_html(
        &self,
        path: &str,
        options: &ScanOptions,
        stderr: &mut dyn std::io::Write,
    ) -> Result<Vec<Finding>, EngineError>;
}

pub trait UrlEngine {
    /// A single-URL scan (`detectUrl`: `waitUntil: 'networkidle0'`, `settleMs: 0`).
    fn detect_url(&self, url: &str, options: &ScanOptions) -> Result<Vec<Finding>, EngineError>;
```

Source: `crates/detect/src/engines.rs:76-97`

The wiring point is the `Engines` struct:

```rust
/// The engines available to one `detect` run.
pub struct Engines<'a> {
    pub html: &'a dyn HtmlEngine,
    pub url: Option<&'a dyn UrlEngine>,
}
```

Source: `crates/detect/src/engines.rs:137-141`

The binary composes the concrete engines in its router:

```rust
pub fn run(args: &[String], io: &mut Io, pack: InstalledPack) -> i32 {
    pack.install();
    let html = impeccable_html::StaticHtmlEngine {
        static_rule_pack: pack.static_rule_pack,
    };
    let engines = impeccable_detect::Engines {
        html: &html,
        url: Some(url_engine()),
    };
```

Source: `crates/cli/src/router.rs:11-19`

This seam is what lets the same binary serve every harness, and what lets a downstream crate build its own binary with its own rule pack. The `detect` crate never names a type from `html` or `browser`. Those crates name `detect`.

`url_engine()` is the `cli` crate's constructor for the URL engine. It returns a lazily initialized static `BrowserEngine`, built once per process from the environment:

```rust
fn url_engine() -> &'static impeccable_browser::BrowserEngine {
    static ENGINE: std::sync::OnceLock<impeccable_browser::BrowserEngine> =
        std::sync::OnceLock::new();
    ENGINE.get_or_init(impeccable_browser::BrowserEngine::from_process_env)
}
```

Source: `crates/cli/src/router.rs:333-336`

One verb has a surprising home. `context` is implemented in the hook crate, not the context crate, because the boot output doubles as hook maintenance. `hook::run_context` wraps `context_cli::run_with_hook_repair` and passes a callback that repairs the hook wiring while context boots:

```rust
/// Context entry point with consent-gated hook maintenance.
pub fn run_context(args: &[String], io: &mut Io) -> i32 {
    static NONE: impeccable_detect::MissingHtmlEngine = impeccable_detect::MissingHtmlEngine;
    let rt = runtime(io, &NONE);
    impeccable_context::context_cli::run_with_hook_repair(args, io, &mut |root| admin::repair_for_context(&rt, root))
}
```

Source: `crates/hook/src/lib.rs:85-90`

So the one boot-time command also keeps the hook launcher pointing at a binary that can exec, which is why it sits at the hook crate's entry point rather than the context crate's.

The seam has two fallback types for a build that does not link the engines. They report the same message the old JavaScript reported when a module failed to import:

```rust
pub struct MissingHtmlEngine;

impl HtmlEngine for MissingHtmlEngine {
    fn detect_html(
        &self,
        _path: &str,
        _options: &ScanOptions,
        _stderr: &mut dyn std::io::Write,
    ) -> Result<Vec<Finding>, EngineError> {
        Err(EngineError::new(
            "impeccable detect: static HTML engine is not linked into this build",
        ))
    }
}
```

Source: `crates/detect/src/engines.rs:148-160`

## Naming traps

Four names mean something different from what a new reader expects, and the differences are load-bearing.

The `agents` crate is not the skill's subagents. The skill's four subagent roles live in `skill/agents/*.md` and are copied by the build. The `agents` crate is a user-scoped install engine for Claude Code and Codex that manages hooks, managed instruction blocks, and Model Context Protocol (MCP) server registrations.

The `skills` crate does not hold the skill text. It owns the install verbs: `install`, `update`, `check`, and `link`. The skill text lives in `skill/` and is generated by `scripts/build.js`.

The `comp` crate is pure measurement and knows nothing about commands. The `comp-verbs` crate turns that measurement into command orchestrators: `comp-spec`, `comp-diff`, `font-match`, and `build-phase`. The split is the same as `foundation` and `core`: a pure library below, an orchestrator above.

A few residual comments in the tree mention the "closed `core` crate." They refer to an earlier open/closed repository split, not the current license. The code is Apache 2.0 throughout.

## The seam, in the dependency direction

The dependency direction is the architecture's most important property, and it is acyclic. A leaf crate never names a crate above it. `foundation` has no dependencies. `core` depends only on `foundation`. `detect`, `html`, and `browser` depend on `core` and `common`. The verb crates depend on those. The `cli` crate depends on nearly everything and is the only crate that wires concrete types into the seams.

The one place this direction needed a workaround is the static rule pack. The `detect` crate defines the `HtmlEngine` seam, and `html` depends on `detect`. But a rule pack's static hook needs the `StaticDocument` model, which belongs to `html`. The `detect` crate cannot name a type from a crate that depends on it. The answer is erasure through a generic:

```rust
/// The hooks supplied by one build of the engine. The static hook is generic
/// because its document model belongs to the host's HTML engine, not foundation.
#[derive(Debug)]
pub struct RulePackSet<S: ?Sized + 'static> {
    pub rule_pack: Option<&'static dyn RulePack>,
    pub static_rule_pack: Option<&'static S>,
}
```

Source: `crates/foundation/src/rule_pack.rs:77-83`

`foundation` carries `Option<&'static S>` without ever naming `S`, so it stays independent of the HTML crate's document model. The two fields are two different hooks. `rule_pack` is the text and browser hooks: `check_text`, `check_element_dom`, and `check_page_dom`. `static_rule_pack` is the static HTML hook, `check_document`, which runs over `StaticDocument`. The `cli` crate instantiates the generic with the concrete trait:

```rust
pub type InstalledPack =
    impeccable_core::rule_pack::RulePackSet<dyn impeccable_html::StaticRulePack>;
```

Source: `crates/cli/src/router.rs:6-7`

The seam stays acyclic because the generic is erased in `foundation` and instantiated only in the `cli` crate, which depends on everything.

The two seams are orthogonal and worth separating. `Engines` in `crates/detect/src/engines.rs` is the runtime composition seam: the `detect` command holds `&dyn HtmlEngine` and `Option<&dyn UrlEngine>` trait objects and calls them, never knowing which concrete engine the binary wired in. `RulePackSet<dyn StaticRulePack>` in `crates/foundation/src/rule_pack.rs` is the extension seam: it carries a downstream pack's hooks without naming the HTML document type, so a pack can add rules to whatever engine is running. The first selects an engine; the second lets an engine accept extra rules. The `InstalledPack` alias in the `cli` crate ties them together at the one place that knows both concrete types.

## The binary and its environment

The binary's contract with its environment is small and explicit. It takes standard input, standard output, standard error, the environment map, the current directory, and a terminal flag through one `Io` handle. Verbs are `fn run(args, io) -> i32`; only the binary exits the process. A verb returns an exit code, and `main` flushes the streams and exits.

This shape is what makes the router a library. A downstream binary calls the same `run` with its own `Io` and its own pack, flushes, and exits. The verb code never knows whether it runs in the shipped binary or a downstream one, which is the property the rule-pack extension point needs.

The standard input has a lazy cap of 64 MiB, declared as a constant:

```rust
pub const STDIN_MAX_BYTES: u64 = 64 * 1024 * 1024;
```

Source: `crates/common/src/lib.rs:47`

The environment map is a snapshot, not live reads, so a verb sees one consistent environment for its whole run. The terminal flag lets verbs decide between human and machine output, which is how `detect` picks between color and JSON.

## One end-to-end data flow

Trace one command: `impeccable detect src/`. The path crosses five crates.

1. The launcher `skill/scripts/impeccable` finds or downloads the binary and execs it. The first argument is `detect`.
2. The router in `crates/cli/src/router.rs` matches the verb `"detect"` and calls `detect(rest, io, &engines, pack.rule_pack)`.
3. `detect` in `crates/detect/src/cli.rs` parses flags, walks the targets, and calls the right engine per file. A `.html` file goes through `engines.html.detect_html`. A `.tsx` file goes through the text engine. A URL goes through `engines.url.detect_url`.
4. Each engine returns `Vec<Finding>`. The findings pass through deduplication, advisory partition, inline ignores, and config ignores.
5. The exit code is computed and returned up to `main`, which flushes streams and exits.

The sequence diagram:

```mermaid
sequenceDiagram
    participant L as launcher (sh)
    participant R as router (cli)
    participant D as detect
    participant E as engine (html/browser)
    participant F as foundation Finding

    L->>R: exec binary "detect" "src/"
    R->>R: pack.install(), build Engines
    R->>D: detect(rest, io, &engines, pack)
    D->>D: parse flags, walk targets
    D->>E: detect_html(path) or detect_url(url)
    E->>F: build Findings
    E-->>D: Vec<Finding>
    D->>D: dedupe, partition advisory, ignores
    D-->>R: exit code i32
    R-->>L: exit code
```

The verb router is a single `match`. Its full surface is the command-to-crate map that [10-end-to-end-workflows.md](10-end-to-end-workflows.md) expands. The router head shows the shape:

```rust
        "detect" => detect(rest, io, &engines, pack.rule_pack),
        "ignores" | "ignore" => impeccable_detect::run_ignores(rest, io),
        "context" => impeccable_hook::run_context(rest, io),
        "pin" => impeccable_context::run_pin(rest, io),
        "detect-csp" => impeccable_context::run_detect_csp(rest, io),
        "signals" | "context-signals" => impeccable_context::run_signals(rest, io),
        "doctor" => impeccable_context::run_doctor(rest, io),
        "telemetry" => impeccable_context::run_telemetry(rest, io),
```

Source: `crates/cli/src/router.rs:65-113`

The `engine-probe` verb is the launcher handshake. It is deliberately not part of the user-facing help:

```rust
        "engine-probe" => {
            io.out(&format!("impeccable-engine {VERSION}\n"));
```

Source: `crates/cli/src/router.rs:61-63`

## Aha: the router is a library, not a binary

**Aha:** the `impeccable` package exports its router as a library function, not just as a `main`. A downstream workspace can depend on `impeccable` and `impeccable-common` at the same git tag and build its own binary named `impeccable` with its own rule pack.

```rust
use impeccable::{run, InstalledPack};
use impeccable_common::Io;
use std::io::Write;

fn main() {
    let args = std::env::args().skip(1).collect::<Vec<_>>();
    let mut io = Io::stdio();
    let pack = InstalledPack {
        rule_pack: Some(&my_rules::PACK),
        static_rule_pack: Some(&my_rules::PACK),
    };
    let code = run(&args, &mut io, pack);
    let _ = io.stdout.flush();
    let _ = io.stderr.flush();
    std::process::exit(code);
}
```

Source: `docs/ENGINE.md:217-234`

Why build it this way instead of a plain binary? Because a rule pack is a property of the process, not of a run. The built-in rules are compiled in and always run. A pack appends its own registry rows. The library router registers the pack's rows before dispatch and supplies the hooks to every engine. No feature flags, no source edits, no runtime loading. Pristine, a pull-request review bot, is the first consumer. This is the same extension point a plugin system would need, delivered as a library boundary instead of a plugin runtime.

## What to read next

- [02-skill-and-provider-distribution.md](02-skill-and-provider-distribution.md): how the skill source becomes 21 provider distributions.
- [03-rule-engine.md](03-rule-engine.md): the registry, the `Dom` trait, and how a rule runs inside the engines.
- [09-build-test-release.md](09-build-test-release.md): how `xtask` and `bundle` assemble the WASM artifacts this page named.
- [00-overview.md](00-overview.md): the product and the numbers.
