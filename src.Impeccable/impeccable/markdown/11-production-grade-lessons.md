---
title: Production-Grade Lessons
---

# Production-grade lessons: what Impeccable costs, and what to copy

Impeccable is a Markdown skill whose real product is a 243,478-line Rust engine that exists for one reason: the same rule must run identically in a hook, a browser, an extension, and a website. This page draws the architecture lessons, names the real costs, and lists what to copy and what to avoid. It ends with a blueprint for building a similar system from first principles.

## The architecture lessons

### 1. One rule core, many probes

The single most important decision is the split between a pure core and honest probes. The core checks read plain inputs or a `Dom` trait. The `Dom` trait has three named implementors: `JsDom`, which calls back into the live page's JavaScript probe; `SnapshotDom`, which reads the serialized page capture; and `FakeDom`, the table-driven test double. A fourth consumer, the static HTML engine, does not implement `Dom` at all; it runs the rules over its own parsed `StaticDocument`, which is why its hook travels on a separate trait. Every one of them reports an unknown as a first-class `None`:

```rust
    /// The rows the element's rendered text occupies: one rect per line box,
    /// top to bottom. `None` when this DOM cannot say where the lines are.
    fn text_line_rects(&self, _el: ElId) -> Option<Vec<Rect>> {
        None
    }
```

Source: `crates/foundation/src/browser/dom.rs:240-261`

A probe that cannot measure a fact says so, and the rule stands down. This is what keeps the snapshot engine, the live WebAssembly (WASM) probe, and the tests from silently diverging. When you build a similar system, make the unknown part of the type, not an assumption.

### 2. Byte parity is a contract you can price

The engine replaced a JavaScript detector, and the porting guide says to port the behavior including bugs. That is why the registry count is a test and the finding's line number is a `f64`:

```rust
assert_eq!(ANTIPATTERNS.len(), 62);
```

Source: `crates/foundation/src/registry.rs:852`

```rust
    #[serde(with = "crate::js::json_number")]
    pub line: f64,
```

Source: `crates/foundation/src/findings.rs:20-21`

Parity bought trust: the native binary and the WASM module cannot drift, and users keep their exact output. It cost 243,478 lines of Rust for a product whose instructions are Markdown, including a port of a C math library for sine and cosine. Before you commit to parity, price it. If your reference implementation is gone, the frozen vectors are evidence, not tests, and the recorder becomes the thing under test.

### 3. The source is the truth, not the view

Live mode's accept is a source rewrite, not a Document Object Model (DOM) patch. The compiler profile and the launcher handshake both exist because the hook runs on every edit and process start-up is real cost:

```toml
[profile.release]
opt-level = 3
lto = "fat"
codegen-units = 1
strip = true
panic = "abort"
```

Source: `Cargo.toml:43-48`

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

The browser is a view over the source. When a user accepts a variant, the server rewrites the file. When a comp is approved, the pixels are hashed and every gate refuses if they change:

```rust
pub fn pixel_sha256(img: &Image) -> String {
    let mut hasher = Sha256::new();
    hasher.update(img.width.to_le_bytes());
    hasher.update(img.height.to_le_bytes());
    hasher.update(&img.data);
    format!("{:x}", hasher.finalize())
}
```

Source: `crates/comp-verbs/src/approved_comp.rs:39-47`

### 4. Generated output is committed for installability, and binaries never are

The build produces 21 provider distributions, one per provider configuration. 20 of them are tracked as root harness mirrors at the repository root, because installers read them straight from the git tree. The 21st, Codex, is a distribution but not a root mirror: its output stays under `dist/` only, because Codex no longer reads `.codex/skills`, and `.codex/` at the root holds only its `hooks.json`. So the counts are consistent: 21 distributions, 20 tracked root mirrors. The trade is about 51 megabytes of generated provider output. The binaries are never committed; they are checksum-verified on download. The `.gitattributes` marks the generated trees `linguist-generated`, and a workflow commits drift back to `main`.

### 5. Supply-chain security fails closed, product checks fail open

The two failure directions are opposite on purpose. A skill bundle whose Ed25519 signature does not verify is fatal. A design hook that finds broken output still exits 0:

```rust
/// `impeccable hook` (PostToolUse per-edit pass + Stop deep pass). Exit 0.
pub fn run_hook(_args: &[String], io: &mut Io, html: &dyn HtmlEngine) -> i32 {
    run_hook_with_pack(_args, io, html, None)
}
```

Source: `crates/hook/src/lib.rs:41-44`

A tampered install is worse than no install. A blocked write is worse than a reported finding. The Pro trust chain follows the same rule: a verification failure degrades to the open engine.

The rule underneath is simple: fail closed when a failure means the user is worse off proceeding, and fail open when a failure means the user is worse off stopping.

### 6. Gates need authority, not just thresholds

The build gates are constants, and `--force` needs a quoted user reason:

```rust
const HERO_MIN: f64 = 0.72;
const RESPONSIVE_MIN: f64 = 0.65;
const PLATE_MIN: f64 = 0.4;
```

Source: `crates/comp-verbs/src/build_phase.rs:31-33`

The threshold alone is a suggestion. The quoted reason is evidence that a human authorized the deviation. The approved-comp pixel hash closes the other loop, the "edit the comp until it matches" loop.

### 7. The extension point is a library boundary

A rule pack appends registry rows and implements three hooks. The router is a library function, not a binary. No plugin runtime, no feature flags, no dynamic loading:

```rust
pub trait RulePack: Send + Sync + std::fmt::Debug {
    fn registry(&self) -> &'static [Antipattern];
    fn check_text(&self, content: &str, file_path: &str, ext: &str) -> Vec<Finding> {
        let _ = (content, file_path, ext);
        Vec::new()
    }
```

Source: `crates/foundation/src/rule_pack.rs:36-47`

A pack is a property of the process, not of a run. Registration is append-only and panics on collision, so a pack can never shadow a built-in rule.

### 8. The smallest honest answer is often "stand down"

The detector refuses to report when it cannot measure. The static engine does not fake layout. The snapshot engine does not fake a fact it could not record. The validity gate refuses to report on a consent wall or a bot challenge. Every one of these refusals is the same decision: an absent finding is a smaller lie than a guessed finding.

The validity gate is the browser engine's classification step before it reports. It recognizes four non-content shapes: a bot challenge sheet, a Web Application Firewall block page, an HTTP error page, and a consent wall, and it refuses to report on any of them rather than returning a clean result. The classification is in `crates/browser/src/validity.rs`, and the full criteria are in [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md).

This shows up in the capture cap too. A snapshot may be up to 200 MiB, and the engine accepts that cost rather than truncate the page and report on a partial view:

```rust
    // allows a capture up to 200 MiB: large commerce pages serialize to 70+ MiB
```

Source: `crates/browser/src/snapshot_engine.rs:69`

A tool that reports on a page it only half saw is worse than a tool that costs more to see the whole page.

## The real costs

| Cost | Size | Cause |
|------|------|-------|
| Rust source | 243,478 lines | Parity with the JavaScript, comments, and parity helpers |
| Generated provider output | about 51 MB committed | Installability from the git tree |
| Live mode | about 35,000 lines | Locks, journals, framework adapters, Node ordering, one Svelte exception |
| Frozen call vectors | 16,058 records, about 5.7 MB | Recorded from the JavaScript before deletion, cannot be regenerated |
| Oracle goldens | 1,369 files | One JSON file per verb case, byte-equal bar |
| Snapshot captures | up to 200 MiB each | Large commerce pages serialize to 70+ MiB |

The single largest cost is parity. A clean Rust rewrite would be a third the size and would break every snapshot, threshold, and message the users relied on, and would let the native and WASM paths drift. The project chose trust over size.

"Node ordering" in the live-mode row is concrete. The previous live server ran under Node, which handled one event at a time in a single thread, so requests applied in arrival order for free. The Rust port is thread-per-connection, so that ordering vanished and had to be rebuilt: the turnstile ticket lane for mutations, the append-only session journal for crash recovery, and the per-file locks for accepts. The one Svelte exception is the one place the Rust server still spawns Node: the Svelte scaffold and accept pipeline need the user's own `svelte/compiler` to learn the generated scoped class names, so a small embedded JavaScript helper runs under the project's Node over JSON Lines. Vue needs no such path, because its style blocks are treated as HTML-like.

## What to copy

Copy these decisions.

- One canonical source that is never the installable artifact. Name it `SKILL.src.md`, and generate the installable `SKILL.md`.
- A pure core separated from honest probes, with unknown facts as `None`.
- A capture contract that fails the build when the page probe and the rule core disagree on the property lists.
- Checksum-verified engine download with a fail-closed refusal when the manifest has no checksum.
- Signed bundles whose trust roots are compiled into the binary.
- A router exposed as a library function, so a downstream crate builds its own binary with its own rules.
- Per-edit checks that fail open and a deep check at turn end.
- Generated provider output committed and marked `linguist-generated`, with a CI drift gate.
- Immutable-by-hash references (the approved comp) that close the edit-until-match loop.
- A bounded output budget with demotion to pointers instead of truncation, so the directives survive harness truncation.
- A staleness check split by cost, with the cheap tier at boot and the expensive tier on demand.
- An append-only journal and a turnstile for any stateful local server, so crash recovery and event ordering are not afterthoughts.

The demotion and the staleness split are the two most portable of these. Both solve the same problem: a system that must run on every session or every edit must degrade gracefully when the session or the edit cannot afford the full pass.

The output demotion is concrete. The context boot has a 24,000-character budget. When a document would push the output over budget, the largest document is replaced by a pointer instead of being truncated:

```rust
const OUTPUT_BUDGET_CHARS: usize = 24_000;
```

Source: `crates/context/src/context_cli.rs:19`

The pointer keeps the reader able to act:

```rust
let pointer = format!("DOCUMENT_NOT_INLINED: {} ({} characters) is omitted here because inlining it would push this output's directives past agent tool-output limits. Read {} in full with your file-read tool before any design decision. Do not rerun `impeccable context` to see it.", path, body.chars().count(), path);
```

Source: `crates/context/src/context_cli.rs:956`

The directives are small and come first, so they survive. The documents are demoted one at a time, largest first, until the output fits. A truncated document would lose its ending, which is often where the normative guidance sits; a pointer loses nothing, because the reader can read the file in full. Copy this pattern into any tool that lives in an agent's hot path.

The turnstile is the second portable pattern. A turnstile is a single first-in-first-out lane through which every state mutation passes. The live server is thread-per-connection, so two concurrent POSTs race on who reaches the state lock first, and a fast small request can overtake a slower one that logically arrived earlier, which turns a checkpoint into `404 unknown_session` because the `generate` that creates the session has not landed yet. The turnstile hands every connection a ticket ordered by arrival, and a handler calls `wait_turn` after reading its full request but before touching state:

```rust
/// This is the single FIFO those mutations pass through. The accept loop
/// hands every connection a ticket, so tickets are ordered by arrival.
```

Source: `crates/common/src/http.rs:546-548`

The wait is unbounded on purpose, so ordering never gives up. The safety valve is upstream: a connection reads its request under a total wall-clock deadline, so a peer that never finishes its request is force-dropped and releases its ticket within that bound. A hung upload can delay a later mutation by at most the deadline, and only from localhost. Read-only and long-lived routes release their ticket up front, so a mutation never waits on a stream.

## What to avoid

Avoid these.

- Do not inject your detector's runtime into a page and bypass its Content Security Policy (CSP). The snapshot route is passive, and the passive property is the point.
- Do not let a license failure break the free product. Gate only the paid features.
- Do not hash files when the user approves pixels. Hash the pixels.
- Do not make a design check block a write. Report and let the agent decide.
- Do not regenerate frozen vectors from the port. Once the reference is gone, the vectors are evidence, and the recorder is under test.
- Do not ship binaries in git. Ship checksums and a downloader.
- Do not proxy the user's development server in a live-iteration tool. Serve only the overlay from a loopback helper.
- Do not name your canonical source file the same as the installable artifact. The installer will copy the unresolved one.

## A blueprint for building a similar system

Build in this order. Each phase is independently testable.

```mermaid
flowchart TD
    P1["1. Define the rule vocabulary: Finding, registry, severities"] --> P2["2. Write pure checks over plain inputs"]
    P2 --> P3["3. Define the measurement trait with honest None defaults"]
    P3 --> P4["4. Build one probe: the text engine"]
    P4 --> P5["5. Record goldens and freeze call vectors from the reference"]
    P5 --> P6["6. Port the reference, byte for byte"]
    P6 --> P7["7. Build the second probe: the browser snapshot"]
    P7 --> P8["8. Add a capture contract between probe and core"]
    P8 --> P9["9. Add distribution: one source, generated provider copies"]
    P9 --> P10["10. Add the hook, install, and supply-chain verification"]
```

Phase one: define the output record and the registry. Everything downstream depends on the finding shape and the rule ids. Make the key order part of the contract.

Phase two: write the pure checks. A check takes an options struct and returns hits. It never touches the file system, the network, or a browser. This is what the vectors will replay.

Phase three: define the measurement trait. List only what a probe can honestly answer. Every optional fact defaults to `None`, and callers stand down.

Phase four: build the cheapest probe first. The text engine over source files exercises the checks and the ignores without a browser.

Phase five: record goldens and freeze vectors from the reference implementation while it still exists. This is the window. Once the reference is deleted, this cannot be done.

Phase six: port the reference, byte for byte, including its bugs. Mark odd ports. Write the JavaScript semantics helpers you need: number formatting, string indexing, math functions.

Phase seven: build the rendered probe. The snapshot route beats in-page injection: passive on strict CSP, replayable, and the rules run in your process.

Phase eight: add a capture contract. A build that fails when the probe and the core disagree on a property list is worth more than a hundred unit tests.

Phase nine: add distribution. One source, a transformer per provider, committed output, and a drift gate.

Phase ten: add the hook, the installer, and supply-chain verification. These are the last things, because they wrap a working core.

At every phase, the question is the same one Impeccable answers: is the source the truth, and can every surface prove it said so?

The order also encodes a risk lesson. Recording goldens before porting looks backwards only if you believe the port cannot introduce bugs. Every port introduces bugs. The recording-first order means the port's bugs are caught against the reference, not blessed into the golden. The cost is that the recording window is finite, and once the reference is deleted it cannot reopen. Budget the recording step first, because it is the one that cannot be postponed.

## The mental model in three rules

The whole system reduces to three rules, and a reader who holds all three can predict any part of it.

One, the source is the truth. The skill source generates the provider copies. The project source is what live mode edits and accepts. The approved comp is what the gates measure, and it is immutable by pixel hash. Every surface is a view over a source, and no view holds canonical state.

Two, the unknown is a first-class answer. Every probe says `None` when it cannot measure, and every rule stands down. The static engine does not fake layout. The snapshot engine does not guess a fact it did not record. The validity gate refuses to report on a page that is not real content.

Three, the output is a contract. Byte parity, the frozen vectors, the capture contract, the goldens, and the release gates all exist so that a given input produces a known output, forever. When a threshold changes, the goldens change, and the change is reviewed.

These three rules explain the size and the discipline. The size exists because parity is expensive. The discipline exists because truth and honesty are cheap to promise and expensive to enforce.

## What a production-grade version would change

Impeccable is already close to production-grade, but three changes would move it further. These are the places the current design pays the most for its constraints.

First, move the generated provider output out of git. The 51 megabytes of committed generated trees exist because installers read them from the git tree. A production system with its own distribution channel could serve the same bytes from a release asset and keep the repository clean. The trade is that a submodule or direct-clone user loses the zero-build install.

Second, shrink live mode. Live mode is about 35,000 lines because it models Node's single-thread ordering, per-file locks, journals, framework adapters, and one Svelte exception. A smaller live mode would choose fewer frameworks, drop the mechanical bake, or accept a single active session. Each cut trades coverage for simplicity.

Third, reconsider byte parity once the ecosystem stabilizes. The parity constraint is the reason for 243,478 lines of Rust. Once the frozen vectors have served their purpose and the users have migrated, a clean Rust rewrite with a fresh golden corpus would cut the size by two thirds. The price is a one-time breaking change to every output string.

The blueprint above is the first-principles version. The production-grade version is the blueprint plus the discipline to know which constraints to keep and which to trade.

## Aha: the order of the phases is the lesson

**Aha:** the blueprint puts recording goldens before porting, not after. The natural order is to port the code, then record the port's output as the golden. That order makes the golden a snapshot of the port, bugs included, and it silently blesses every porting mistake. Impeccable's order is the reverse: record from the reference while it exists, then port against the recording.

The consequence is visible in the repository. The frozen call vectors cannot be regenerated, because the instrumented JavaScript no longer exists. The oracle's recorder is now the binary, and every new golden is reviewed by hand. The window to record from the reference closed when the reference was deleted. If you are building a similar system, the recording step is the one you cannot postpone. Everything else can be rebuilt; the reference cannot.

## What to read next

- [01-architecture.md](01-architecture.md): the crate layering this page generalizes.
- [03-rule-engine.md](03-rule-engine.md): the `Dom` trait and the vectors in detail.
- [09-build-test-release.md](09-build-test-release.md): the build discipline in detail.
- [README.md](README.md): the index and the non-claims.
