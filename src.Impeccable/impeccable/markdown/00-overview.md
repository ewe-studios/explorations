---
title: Impeccable Overview
---

# Impeccable Overview

Impeccable gives an AI coding agent a shared design vocabulary, a deterministic anti-pattern detector, and a set of runtime tools. One Markdown source and one Rust rule core become three products: the agent skill, one static binary per platform, and one WebAssembly (WASM) module for the browser. This page covers the product, the problem it solves, the three delivery surfaces, the detector loop, and the numbers.

## The product

Impeccable is a design skill for AI coding agents. The skill is Markdown. The deterministic work is one Rust binary. The same rules compile to WASM for the Chrome extension, the live overlay, and the website.

The product has three parts.

1. A shared design vocabulary. The skill defines 24 command rows. 23 are design commands such as `bolder`, `quieter`, `critique`, and `audit`. The 24th, `craft`, is a deprecated alias.
2. A deterministic anti-pattern detector. 62 built-in rules flag the tells of AI-generated interfaces: the side-tab accent border, the overused font, the purple-to-blue gradient. No large language model runs in this path. No application programming interface (API) key is needed.
3. Runtime tools. The tools write project context files, run a browser scan, keep a live page open for variant iteration, and measure a built page against an approved composition image.

The product's own statement of purpose names two success measures:

```text
Impeccable gives builders a shared design vocabulary with their AI, delivered as a
plug-and-play skill that works in every major AI coding harness. Success is measured
in two ways: (1) the user can steer AI output with design precision instead of vague
prose, and (2) the AI produces interfaces that pass professional design review, not
"looks like an AI made it" output.
```

Source: `PRODUCT.md:15`

The user is a designer, product manager, or engineer who already uses an AI coding tool and already knows the output has quality problems. The product does not teach the problem. It solves it.

## The problem: AI slop

Ask an agent for a page with no guidance and the same tells appear across models and projects. The repository's own README names them: Inter for everything, purple-to-blue gradients, cards nested in cards, gray text on colored backgrounds, and a rounded-square icon tile above every heading. These are not random. They are the modal output of models trained on a distribution that rewards the tasteful default.

The detector turns those tells into 62 named rules. Each rule has an identifier (ID), a category, a name, and a description. The first three rows of the registry show the shape:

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
    Antipattern {
        id: "border-accent-on-rounded",
        category: "slop",
        scopes: None,
        severity: None,
        name: "Border accent on rounded element",
        description: "Thick accent border on a rounded card — the border clashes with the rounded corners. Remove the border or the border-radius.",
        skill_section: Some("Visual Details"),
        skill_guideline: Some("colored accent stripe"),
    },
    Antipattern {
        id: "overused-font",
        category: "slop",
        scopes: Some(&["type"]),
        severity: None,
        name: "Overused font",
        description: "Inter, Roboto, Fraunces, Geist, Plus Jakarta Sans, and Space Grotesk are used on so many sites they no longer feel distinctive. Each new wave of AI-generated UIs converges on the same handful of faces. Choose a face that gives your interface personality.",
        skill_section: Some("Typography"),
```

Source: `crates/foundation/src/registry.rs:32-58`

The rules split into two categories. 31 rules carry the category `quality`. 31 carry the category `slop`. Severity defaults to `warning`. 16 rules carry `advisory` severity, which means they are listed but never counted as failures. 2 rules carry `error` severity.

The registry also carries a support table. The table is capability documentation, not a per-rule mapping: it says what each engine family can support, not which rules each engine runs:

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

The four rows are the four engine families and the scopes they support: regex supports source and page-analyzer scope, static HTML supports element and page, the browser supports element, page, and layout, and the visual pass supports visual contrast. How a rule actually reaches an engine is different: each engine calls its own hard-wired rule set, and a rule's `scopes` field is a filter domain (a rule with `scopes: ["type"]` is filtered by the `--scope type` flag). The support table documents capability, nothing more; [03-rule-engine.md](03-rule-engine.md) shows the real wiring.

## The three delivery surfaces

One rule core becomes three products. The split is about where the rules run, not about three implementations.

| Surface | How it runs | Source |
|---------|-------------|--------|
| Agent skill | Markdown instructions. The agent runs `<skill>/scripts/impeccable <verb>`. | `skill/` generated into 20 root harness folders |
| Engine binary | One static Rust binary per platform. No Node at run time. | `crates/` |
| Browser | The same Rust rules compiled to WASM for the extension, the live overlay, and the site. | `crates/core` to `crates/wasm` to `crates/bundle` |

The skill and the binary meet at the launcher. The launcher is a POSIX (Portable Operating System Interface) shell script named `impeccable`. It finds a binary in this order: the `IMPECCABLE_BIN` environment variable, the sibling `scripts/bin/<os>-<arch>/` directory, `~/.impeccable/bin/`, the version-pinned cache, the `impeccable` name on the PATH, then a checksum-verified download. The version-pinned cache lives at `~/.impeccable/bin/<version>/` under `$IMPECCABLE_HOME` (which defaults to `~/.impeccable`), so a skill pinned to engine 0.1.23 keeps its binary separate from every other version.

The launcher must tell this engine from the retired 3.x npm (Node Package Manager) command-line interface (CLI). The old CLI also installed a binary named `impeccable`. The launcher probes the candidate:

```sh
probe_ok() {
  probe_out=$(IMPECCABLE_LAUNCHER_PROBE=1 "$1" engine-probe 2>/dev/null) || return 1
  case "$probe_out" in
    impeccable-engine*) probe_version=${probe_out#impeccable-engine }; return 0 ;;
  esac
  return 1
}
```

Source: `skill/scripts/impeccable:27-33`

A candidate is the real engine only if it prints `impeccable-engine <version>` and exits 0. This handshake is quiet and fast, under 100 milliseconds, because the design hook runs the launcher on every file edit.

The browser surface is the same rules compiled to WASM. The page JavaScript in `browser-bundle/` only implements the measurement probe, marshals JavaScript Object Notation (JSON), and draws the overlay. No rule logic lives in the page JavaScript. Every decision is a WASM call. This keeps the extension, the live overlay, the site, and the CLI from drifting apart.

Two files in `browser-bundle/` are the measurement probe, and each serves a different surface. `10-probe.js` implements the live Document Object Model (DOM) reads that the WASM `JsDom` calls back into: computed style, rectangles, text, and hit tests on the open page. It defines the `__impeccableDom` object that `crates/wasm/src/js_dom.rs` imports through `#[wasm_bindgen(js_namespace = __impeccableDom)]`, and it is used by the live overlay and the extension offscreen document, where the page is running with the bundle injected. `15-snapshot.js` serializes the page into the snapshot JSON, and it is the one the native URL scan injects. The URL scan never injects WASM; it captures the snapshot and runs the rules natively over `SnapshotDom`, while the live overlay keeps the rules in WASM next to the page over `JsDom`, and the extension offscreen runs WASM over a captured `SnapshotDom`. [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md) separates the two paths.

## The detector loop

The core runtime verb is `impeccable detect`. It scans files or URLs (Uniform Resource Locators) for the 62 rules. The command's own usage text is the best map of the loop:

```text
Usage: impeccable detect [options] [file-or-dir-or-url...]

Scan files or URLs for UI anti-patterns and design quality issues.

Options:
  --json              Output results as JSON
  --quiet             In text mode, only print the final findings count
  --github            Write GitHub Actions annotations for each
                      finding. Not with --json or --list-rules
  --list-rules        Print the detector rule catalog and exit. --json
                      for JSON, --quiet for ids only. Takes no targets
  --scope <name>      Only report rules in the given design domain
                      (type, layout). Comma-separated.
  --viewport <WxH>    Browser viewport for URL scans (default 1280x800),
                      e.g. --viewport 390x844 for a mobile-width pass
  --no-config         Do not apply project config, detector ignores, inline
                      ignore comments, or DESIGN.md
  --no-inline-ignores Do not honor in-file impeccable-disable* ignore comments
  --no-design-system  Do not load local DESIGN.md / .impeccable/design.json context
  --no-advisory       Suppress advisory findings entirely (e.g. em-dash overuse)
```

Source: `crates/detect/src/cli.rs:34-66`

Four detection modes exist. HTML (HyperText Markup Language) files get static HTML and Cascading Style Sheets (CSS) analysis. Non-HTML files get regex pattern matching over CSS, JavaScript XML (JSX), TypeScript XML (TSX), Vue, Svelte, Astro, and other source. URLs get a full browser render through the Chrome DevTools Protocol (CDP). Running apps get `--cdp` attach mode, which scans a page of a Chromium-based desktop app without navigating, resizing, or closing it.

The loop has one entry point and three exit codes:

```rust
let exit_code = if ctx.had_operational_failure {
    1
} else if primary_len > 0 {
    2
} else {
    0
};
```

Source: `crates/detect/src/cli.rs:937-943`

Exit 0 means the scan completed with no primary findings. Exit 1 means at least one requested target could not be scanned. Exit 2 means the scan completed with primary findings. Exit 1 takes precedence over exit 2, because findings from the remaining targets do not turn a partial scan into a complete one.

A finding is one structured record. Every engine produces the same shape:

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

The `line` field is a `f64`, not an integer. The comment `JS \`ap.category || null\`` and the `crate::js::json_number` serializer are the first hints of the design's governing rule: the Rust output must match the old JavaScript output byte for byte, including number formatting and key order.

The loop in one diagram:

```mermaid
flowchart TD
    A["impeccable detect <targets>"] --> B{"target shape"}
    B -->|"directory or source file"| C["text engine or static HTML engine"]
    B -->|"http(s):// or file:// URL"| D["browser snapshot engine"]
    B -->|"--cdp port"| E["CDP attach"]
    C --> F["collect findings"]
    D --> F
    E --> F
    F --> G["dedupe, partition advisory"]
    G --> H["inline ignores, config ignores"]
    H --> I{"operational failure?"}
    I -->|"yes"| J["exit 1"]
    I -->|"no"| K{"primary findings?"}
    K -->|"yes"| L["exit 2"]
    K -->|"no"| M["exit 0"]
```

The detector also runs outside the explicit command. The design hook runs it on every user interface (UI) file edit inside the supported harnesses. That path is the product's main defense: without the hook, the detector only runs when someone remembers to run it.

## What the detector does not do

The detector is deterministic, not judgment. It flags named patterns; it does not decide whether a design is good. The README is explicit: `critique` scores the design against usability heuristics and ranks what to fix first, and `audit` checks accessibility, performance, theming, and responsive behavior. Both use the detector, but the scoring and ranking are the model's judgment, not the binary's.

The detector also does not need a large language model or an API key. The 62 rules are hand-written thresholds and patterns. This is the product's honesty: it can say "this pattern fired" with certainty, and it leaves "this is bad" to the model, which can be wrong in a different way.

Two more limits matter. Source files such as JSX and TSX get the pattern rules only; rules that need a rendered page, such as low contrast and tiny text, run only on a URL scan. And the detector is web-only: native apps do not run through it, because it works on HTML and CSS in a browser.

## The numbers

The canonical numbers for this revision. They are verified in the source, not copied from memory.

| Fact | Value | Where |
|------|-------|-------|
| Rust crates | 18 | `Cargo.toml:6` (`members = ["crates/*"]`) |
| Rust source lines | 243,478 | `wc -l` over the workspace |
| Rust test lines | 38,070 | `wc -l` over test code |
| Registered rules | 62 | `crates/foundation/src/registry.rs:852` |
| Command rows | 24 | `skill/scripts/command-metadata.json` |
| Reference files | 41 | `skill/reference/*.md` |
| Skill subagent roles | 4 | `skill/agents/*.md` |
| Provider configurations | 21 | `scripts/lib/transformers/providers.js` |
| Oracle goldens | 1,369 | `tests/oracle/golden/**` |
| Frozen call vectors | 16,058 | `tests/oracle/vectors/calls/**` |
| Engine version | 0.1.23 | `Cargo.toml:9` |
| Skill and CLI version | 4.9.0 | `package.json:3` |
| Extension version | 1.4.0 | `extension/manifest.json:5` |

The rule count is enforced by a test, not left to convention:

```rust
assert_eq!(ANTIPATTERNS.len(), 62);
```

Source: `crates/foundation/src/registry.rs:852`

The engine version, the skill version, and the extension version move on separate schedules. The engine is at 0.1.23. The skill and CLI are at 4.9.0. The extension is at 1.4.0. The launcher pins the skill to an engine version through the `VERSION` file next to it, so a skill upgrade downloads the matching engine.

The version split is visible in the workspace manifest:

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

## The numbers, read honestly

The numbers are not marketing. The 62 rules are a hand-maintained registry, pinned by a test that asserts the exact count. The 1,369 goldens are one JSON file per verb case, and the bar is byte equality, not approximate. The 16,058 vectors are call records that cannot be regenerated.

A golden is one JSON file named for its case, and it holds the captured channels of one run: standard output, standard error, the exit code, the signal, and the named files the case wrote. Replay runs the case against the binary and diffs every channel byte for byte:

```json
{
  "stdout": "",
  "stderr": "usage: audit-storage <slug|write> ...\n",
  "exit": 1,
  "signal": null,
  "files": {}
}
```

Source: `tests/oracle/golden/audit-storage-usage.json:1-7`

Some cases hold a `steps` array for multi-step runs, one captured object per step. The goldens and the vectors are two separate gates because they pin two different scales: a golden pins a whole verb's observable output, while a vector pins one function's return value. A verb can pass its golden while a function inside it diverges, if the divergence is masked elsewhere; the vectors catch that. [09-build-test-release.md](09-build-test-release.md) has the full replay account.

One vector looks like this, one JSON line per recorded call:

```json
{"args":[{"tag":"html","transitionProperty":"","animationName":"","timingFunctions":"","classList":""}],"result":[]}
```

Source: `tests/oracle/vectors/calls/rules.checks/checkMotion.jsonl:1`

The line records the arguments the old JavaScript passed to `checkMotion` and the exact result it returned. The vectors cannot be regenerated because the instrumented JavaScript modules were deleted when the Rust port replaced them, so the snapshot is evidence, not a test suite. [09-build-test-release.md](09-build-test-release.md) covers the replay gate.

The version numbers move on separate schedules and mean different things. The engine is at 0.1.23, still below 1.0, because the port is young. The skill and CLI are at 4.9.0, because the skill predates the engine and has released many times. The extension is at 1.4.0. A user reading the three numbers might assume the engine is the oldest part; it is the newest.

The size number, 243,478 lines of Rust, is the product's real cost. The table splits into 243,478 source lines plus 38,070 test lines, which sums to 281,548. The whole workspace is 282,243 Rust lines, so the remaining 695 lines are the nine crate example programs, which fit neither bucket. Against roughly 74,000 lines of JavaScript source, the Rust port is about 3.8 times the JavaScript it replaced. The difference is mostly comments and parity helpers. It is the single best measure of what byte parity costs.

The three delivery surfaces meet at one launcher. The skill text is Markdown; the binary is Rust; the browser is WASM. But the skill does not run the binary directly in every harness. It runs a shell launcher that finds or downloads the binary and execs it. The launcher is the seam where the skill's portability meets the binary's determinism.

The launcher's search order matters for the product's install story. A user with no network and no preinstalled binary can still run the skill if the binary ships next to it, because the launcher checks the sibling directory first. A sandboxed harness that cannot download can preinstall the binary on the PATH or point `IMPECCABLE_BIN` at it. The download path is the last resort, and it refuses to run without a checksum.

The WASM surface never touches the launcher. The extension, the live overlay, and the website compile the rules into the page and call them in place. They are the same rules, but they travel as a base64-encoded module inside a JavaScript bundle, not as a binary.

## How to verify a claim in this exploration

Every claim in this exploration traces to the source at revision `c4cd1924c`. A reader who doubts a number can verify it the way the pages were written.

The rule count is a test: `crates/foundation/src/registry.rs:852` asserts the registry length is 62. The exit codes are the literal branch in `crates/detect/src/cli.rs`. The versions are the manifest fields in `Cargo.toml`, `package.json`, and `extension/manifest.json`. The goldens are files on disk: `tests/oracle/golden/` holds 1,369 JSON files, and `tests/oracle/vectors/calls/` holds 78 JSON Lines files with 16,058 call records.

Where a claim could not be verified, the page says so. This exploration was written from one read of the tree, and it does not run the product. A behavior that only a running build can show is named as an open question with the test that would answer it.

## The command vocabulary

The 24 command rows are the user-facing surface. The metadata file that the build expands into every harness copy names each command and its argument hint:

```json
{
  "craft": {
    "description": "Deprecated compatibility alias for an ordinary Impeccable new-work request. It adds no behavior; natural build and redesign requests use the same flow.",
    "argumentHint": "[feature description]"
  },
  "init": {
    "description": "Sets up a project for impeccable. Runs a multi-round discovery interview when context is missing and writes PRODUCT.md (strategic: users, brand, principles); pre-configures live mode; then recommends the best commands to run next. Every other command reads these files before doing work. Use once per project.",
    "argumentHint": ""
  }
}
```

Source: `skill/scripts/command-metadata.json:2-12`

The commands group into five families. Steer commands (`bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`, `animate`, `delight`, `overdrive`) move a design in a direction. Review commands (`critique`, `audit`) score it. Finish commands (`polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`) close it out. Iterate commands (`live`, `generate`) change it in the browser. Plan commands (`shape`, `init`, `document`, `extract`) set it up.

Each command is a Markdown reference file plus, for the deterministic ones, a Rust verb. The split is the product's core idea: the model does the judgment, the binary does the measurement, and the two meet at the same file paths. The command metadata the build expands into every harness copy names each command and its argument hint, and the routing file decides what happens when the agent is invoked with no argument.

## The design hook

The detector does not wait for a command. The design hook runs it automatically in the harnesses that support one. It has two passes. The edit pass runs after every user interface file edit, scans only the immediate-tier rules, and returns findings before the agent calls the work done. The Stop pass runs at turn end, runs the full rule set, and attributes findings as new, pre-existing, or of unknown attribution against a pre-edit baseline. Both passes always exit 0, because a design check must never block a write. The full mechanism, including the 5-second and 30-second timeouts and the harness wiring, is in [05-context-hook-and-install.md](05-context-hook-and-install.md).

## Aha: byte parity is the architecture

**Aha:** the most surprising file in a Rust design linter is a port of a C math library. `crates/foundation/src/fdlibm_trig.rs` carries the Freely Distributable Math Library sine and cosine functions that the V8 JavaScript engine uses. Color conversion needs the same last-bit values, so the Rust port must match them.

Why does this matter? The engine replaced a JavaScript detector. The porting guide in `docs/PORTING-GUIDE.md` says to port the behavior, including bugs, and to mark odd ports with `// JS-PARITY:`. Every output character is a contract, so the Rust code reimplements JavaScript number formatting, UTF-16 string indexing, `Math.round`, truthiness, and even Node path semantics. The 1,369 oracle goldens pin verb output byte for byte. The 16,058 frozen call vectors pin function-level calls.

The alternative was to rewrite the detector cleanly in Rust and accept changed output. The project rejected that. A clean rewrite would have broken every snapshot, every threshold, every message the users already relied on, and would have let the native binary and the WASM module drift. Parity bought trust at the price of 243,478 lines of Rust for a product whose instructions are Markdown.

## What to read next

- [01-architecture.md](01-architecture.md): the repository map, the 18 crates, and the dependency graph.
- [02-skill-and-provider-distribution.md](02-skill-and-provider-distribution.md): how one Markdown source becomes 21 provider distributions.
- [03-rule-engine.md](03-rule-engine.md): the rule registry, the `Dom` trait, and how a rule actually runs.
- [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md): the four detection engines and where they disagree.
- [README.md](README.md): the index.
