---
title: Build, Test, and Release
---

# Build, test, and release: deterministic bytes from source to signed release

The build is deterministic and gated. `scripts/build.js` derives 21 provider distributions and validates counts, prose, versions, and line endings. `cargo xtask bundle` produces every browser artifact, including the WebAssembly (WASM) module. The oracle replays 1,369 behavior goldens byte for byte, and 16,058 frozen call records pin the function level. Continuous integration (CI) gates every pull request, and the engine release publishes five platform binaries with checksum sidecars. This page covers the pipeline, the bundle, the oracle, the vectors, the suites, CI, and the release order.

## The build pipeline and validators

`scripts/build.js` is the one entry point. It reads the source skill, runs the 21 provider transforms, assembles the universal ZIP, and validates the output.

A provider is an AI coding harness: Claude Code, Cursor, Codex, GitHub Copilot, and the rest. A provider configuration is one entry in `scripts/lib/transformers/providers.js` that names the harness, its skill directory, its agent format, and its hook manifest location. A provider transform is the per-config pass in `scripts/lib/transformers/factory.js` that compiles one provider's distribution: frontmatter in the provider's field vocabulary, provider-conditional blocks resolved, placeholders filled with the provider's command prefix and model name, rule markers stripped, references and scripts copied, agents written in the provider's agent format, and the hook manifest emitted. What distinguishes one distribution from another is exactly those provider-specific choices: the frontmatter fields, the command prefix (`/` or `$`), the ask instruction, the agent file format, and the hook manifest location. The full transform pipeline is documented in [02-skill-and-provider-distribution.md](02-skill-and-provider-distribution.md).

The validators are the gate that keeps generated output honest:

- Counts: the command count is derived from the command table in the source and checked against the site's generated counts file.
- Prose: every `{{ask_instruction}}` call site must be sentence-initial, enforced by a validator, because four reference files had spliced the placeholder mid-sentence.
- Versions: the plugin version manifests must match.
- Line endings: bare line feeds are detected and rejected where the target needs Windows line endings.

The CI runs `git diff --exit-code` on the generated trees, and the release script refuses to tag when the release build changes them. The build is deterministic: same sources, same bytes.

The validators are worth reading as a set, because together they close the gap between "the build ran" and "the build produced the truth." The count validator derives the command count from the command table in `SKILL.src.md` and compares it to the site's generated counts file, so a command added to the table but missing from the site's count fails the build. The prose validator enforces that every `{{ask_instruction}}` call site is sentence-initial, because the placeholder expands to a full capitalized sentence and splicing it mid-sentence produces broken English. The version validator compares every plugin manifest version. The line-ending validator rejects bare line feeds where the target harness needs Windows endings.

Each validator exists because a real mistake happened once. The prose validator's own comment names four reference files that had spliced the placeholder mid-sentence. A validator is a bug that got promoted into the build.

## The npm shim

The npm package `impeccable` is only a locator. Its `cli/bin/cli.js` resolves the platform package `@impeccable/cli-<os>-<arch>` or the cache, verifies the SHA-256 against `skill/scripts/engine-checksums.txt`, and execs the binary. `--version` is answered by the shim with the npm package version, not the engine version.

The shim and the shell launcher share one verification manifest and one cache, so the two install paths cannot disagree about what a valid binary is. The shim exists because Node users expect `npx impeccable` to work, and it is deliberately thin: no rule logic, no skill, just resolve, verify, exec.

## The WebAssembly bundle

The bundler is a library, not a script. `impeccable-bundle` embeds the page JavaScript at compile time and owns the assembly:

```rust
//! impeccable-bundle: the page JS and the bundler behind `cargo xtask bundle`.
//!
//! Every browser artifact the detector ships is this crate's output: the
//! in-page bundle (`dist/detect-antipatterns-browser.js`, also the tracked
//! `crates/live/assets/` copy the engine embeds and serves as `/detect.js`)
//! and the five `extension/detector/` pieces. The page JS is embedded with
//! `include_str!`, so a crate that depends on this one gets it without
//! copying `browser-bundle/*.js` anywhere.
```

Source: `crates/bundle/src/lib.rs:1-8`

The library writes no files and does not exit. The caller places the bytes and reports its own failures. This is what lets a downstream crate with its own rule pack reuse the bundler.

`cargo xtask bundle` is the workspace's caller. Its header lists the four steps:

```rust
//! `cargo xtask bundle` builds the in-page detector bundle. The bundling
//! itself lives in `impeccable-bundle` (`crates/bundle`), the library a
//! downstream rule pack reuses for its own wasm module; this task is the
//! workspace's caller of it:
//!   1. `wasm-pack build crates/wasm --target no-modules --release`
//!      (opt-level z via `CARGO_PROFILE_RELEASE_OPT_LEVEL`, wasm-opt from
//!      the crate metadata), into `target/wasm-bundle/`;
//!   2. concatenates the page JS (`browser-bundle/*.js`, embedded in
//!      `impeccable-bundle`) in a fixed order with the wasm-bindgen glue and
//!      the .wasm embedded as base64;
```

Source: `crates/xtask/src/main.rs:3-12`

The four outputs: the in-page bundle, the registry JSON (JavaScript Object Notation), the tracked copies in `crates/live/assets/`, and the five gitignored extension pieces. `--check` rebuilds and fails when a tracked asset is stale.

The registry JSON, `antipatterns.json`, is the rule catalog as data. Each row is `{ id, name, category, description }`, plus a `severity` field on a row that declares one, such as `advisory`. A consumer working from a source checkout or a repository archive reads it without a Rust toolchain, because the extension detector directory is gitignored. The website counts and renders the rules from it.

The five extension pieces are the built detector for the Chrome extension, written into the gitignored `extension/detector/` directory: `snapshot.js` (the content-script snapshot producer), `overlay.js` (the content-script overlay user interface), `core.js` plus `core_bg.wasm` (the offscreen-document core), and `antipatterns.json` (the registry the extension panel reads).

The capture contract keeps the page JavaScript and the rule core from drifting. The bundle fails the build when the snapshot's property lists disagree with the core:

```rust
pub fn check_capture_contract() -> Result<(), String> {
    let snapshot_js = page_js("15-snapshot.js").expect("15-snapshot.js embedded");
    fn js_list(src: &str, name: &str) -> Vec<String> {
```

Source: `crates/bundle/src/lib.rs:232-237`

The three lists checked are the style properties, the pseudo properties, and the state pseudo-classes. If the page records a property the core does not read, or the core reads one the page does not record, the build fails with the difference.

## The oracle goldens

The oracle holds 1,369 behavior goldens, one JSON file per verb case. They were recorded from the Node scripts before those left the tree, plus the reviewed deltas. The bar is byte equality. The oracle's own README states it:

```text
- `run.mjs` replays the corpus against `$IMPECCABLE_BIN` (or `--js` for a
  self-check on a pre-swap checkout) and diffs. Byte-equal is the bar;
  `DELTAS.md` lists reviewed exceptions.
```

Source: `tests/oracle/README.md`

The goldens capture standard output, standard error, the exit code, and named files, with machine-specific paths and timestamps normalized. A case is a verb plus arguments plus a staged workspace plus standard input. Adding a case means appending to a case file, recording with the binary, and reviewing the golden by hand, because the binary is now the recorder and a bug in it would be frozen too.

## The wasm detect feature

The `wasm` crate's `detect` feature exports the file-scanning engines for hosts that cannot exec the binary, JSON in and JSON out:

```rust
pub fn detect_text_json(content: &str, file_path: &str, options_json: &str) -> String {
```

Source: `crates/wasm/src/exports_detect.rs:117`

```rust
pub fn detect_html_source_json(html: &str, file_path: &str, options_json: &str) -> String {
```

Source: `crates/wasm/src/exports_detect.rs:139`

Both take `{ inlineIgnores?: boolean, designSystem?: { frontmatter?, sidecar? } }` and return the findings array `impeccable detect --json` prints, same keys and same order. Unparseable options fall back to the defaults. The `designSystem` input carries the raw DESIGN.md inputs rather than a normalized object, because the JavaScript API's normalized form used Set and Map values that JSON cannot hold.

The immediate-tier list is also exported, so a wasm consumer reads the same list the hook runs on instead of keeping a copy:

```rust
/// `impeccable_core::registry::IMMEDIATE_TIER_RULES`, which `impeccable-hook`
/// re-exports, so a wasm consumer reads the same one the hook runs on instead of
/// keeping a copy.
```

Source: `docs/ENGINE.md:261-265`

This is the pattern the whole build follows: one definition, many consumers, and a test that the copies do not drift.

## The frozen call vectors

Below the verb goldens sits a second gate: 16,058 frozen function-level call records in JSON Lines (JSONL) files. They were recorded from the instrumented JavaScript before it left the tree, so they cannot be regenerated. The replay dispatcher is `impeccable_core::vectors::call`, the union of the foundation dispatch arms and the core's.

A unit test encodes what the author thinks a function should do. A frozen vector encodes what the shipped JavaScript actually did, including its bugs. The vectors pin the behavior, not the intent.

The two gates measure different scopes. The oracle compares whole verbs: given these arguments, this workspace, and this standard input, the process prints exactly these bytes and exits with exactly this code. The vectors compare individual functions: given these arguments, this function returns exactly this value. A verb can pass its golden while a function inside it diverges, if the divergence is masked by another function. The vectors catch that, which is why both exist.

## The differential gate

The snapshot engine and the in-page bundle must agree. The differential test in `crates/browser/tests/differential.rs` is the gate: it runs both paths over the same page and compares findings. The snapshot engine header names it:

```rust
//! The findings are identical to the in-page bundle's; the differential
//! (`crates/browser/tests/differential.rs`) is the gate.
```

Source: `crates/browser/src/snapshot_engine.rs:23-24`

This is the one place the passive snapshot route is held against the older in-page route. If the two ever disagree, the differential fails, and the port must explain why before either path changes.

## Test suites

The test runner has default suites and opt-in suites:

```javascript
export const DEFAULT_SUITES = ['core', 'oracle', 'detector', 'live', 'framework', 'plugin-e2e'];
export const OPT_IN_SUITES = [
  'cli-remote-e2e',
  'live-e2e',
  'live-e2e-accept-cleanup',
  'new-work-e2e',
  'skill-behavior',
  'skill-activation',
  'skill-workflow',
  'live-svelte-adapter-deepseek',
];
```

Source: `scripts/test-suites.mjs:3-13`

The default suites gate every pull request. The opt-in suites are slower or billed: end-to-end browser work, skill behavior, and the Svelte adapter. The Rust side runs `cargo test --workspace` plus the vector replay. The `bun run test` side runs the JavaScript suites.

The suite selection is itself tested. `tests/test-suites.test.mjs` pins which suite runs for which changed path, so a change to the path map is caught by the map's own test. The CI test plan (`scripts/ci-test-plan.mjs`) computes the plan the CI `changes` job consumes, and `tests/ci-test-plan.test.mjs` pins it.

The test runner finds the binary through `IMPECCABLE_BIN`, then the sibling `skill/scripts/bin/<os>-<arch>/` directory, then `target/release/impeccable`. A plain `cargo build --release -p impeccable` is enough to run the oracle. The `bun run fetch:engine` script downloads the pinned release into the sibling directory when no local build exists.

## The oracle in practice

The oracle is a directory of cases, goldens, workspaces, and a runner. A case declares a verb, arguments, a staged workspace, and standard input. The runner executes the case against the binary and diffs every captured channel against the golden. Byte equality is the bar.

The workspaces are project fixtures copied to a temporary directory per run, so cases can write freely without dirtying the tree. The `DELTAS.md` file holds the reviewed exceptions: outputs that were intentionally changed after the port, with the review that accepted each one. The file is 607 kilobytes, which is a measure of how many intentional changes the port made after the initial byte-for-byte freeze.

Adding a case is the one operation that needs care. The recorder is the binary, so a new golden must be reviewed by hand before it is committed. The README states it directly: a bug in the recorder would be frozen too.

## CI

CI gates every push and pull request. The workflow plans which jobs run by which paths changed, so a Markdown-only change does not wait on the Rust matrix:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
```

Source: `.github/workflows/ci.yml:1-8`

The path gating is a `changes` job that computes a plan from the changed paths, and downstream jobs run only when their plan flag is set. The plan names each surface: `core`, `rust`, `detector`, `live`, `framework`, the end-to-end suites, the skill behavior suites, and the Svelte adapter suite. A change to `crates/core` runs the Rust and oracle jobs; a change to `skill/` runs the skill behavior jobs; a change to neither runs almost nothing.

The roll API is the account service endpoint that `concept-seed` calls to deal a hand of design worlds and compositions, at `GET {account}/roll`. The choice dataset is the service's record of which directions were shown and which one the user picked, which the catalog uses to learn what works. CI must never write to that dataset, so every request a CI job makes is tagged as test traffic:

```yaml
env:
  IMPECCABLE_TELEMETRY_CHANNEL: test
```

Source: `.github/workflows/ci.yml:32-34`

The tag is on the client channel, which the service uses to separate test rolls from real user rolls. If CI rolls were counted as user choices, the catalog would learn from thousands of automated, identical selections and the signal would drown. This is the same discipline the health upload shows: test traffic and user traffic must never mix.

A nightly full live end-to-end matrix runs at 07:00 UTC. The smoke groups already gate every pull request; the full sweep is too slow for that, so it runs once a day against `main`.

## The engine release

The engine release builds five targets and publishes them with SHA-256 (Secure Hash Algorithm, 256-bit) sidecars:

```yaml
        include:
          - { os: macos-15,       target: aarch64-apple-darwin,       short: darwin-arm64 }
          - { os: macos-15,       target: x86_64-apple-darwin,        short: darwin-x64 }
          - { os: namespace-profile-impeccable, target: x86_64-unknown-linux-musl,  short: linux-x64 }
          - { os: namespace-profile-impeccable, target: aarch64-unknown-linux-musl, short: linux-arm64, cross: true }
          - { os: windows-latest, target: x86_64-pc-windows-msvc,     short: windows-x64 }
```

Source: `.github/workflows/release-engine.yml:29-35`

The five targets are macOS arm64, macOS x64, Linux x64 musl, Linux arm64 musl, and Windows x64. The launcher, the npm (Node Package Manager) shim, and `impeccable install` download from the `engine-v<X>` release and verify each binary against `skill/scripts/engine-checksums.txt`, never the sidecar.

The release order is fixed. First the engine release: verify the version, the platform-package pins, and a clean tree, then tag. The release workflow builds and publishes the binaries. Then `node scripts/check-engine-release.mjs --record` rewrites the checksum manifest, which is committed with the `ENGINE_VERSION` bump. Then the npm platform packages, then the skill and CLI releases, which are gated on the engine release.

The order exists because every later artifact names the engine. The launcher pins a skill version to an engine version through the `VERSION` file. The npm platform packages pin the engine. If the skill released before the engine, a user could download a skill whose pinned engine does not exist yet. The gate script refuses to release the skill until the engine release is live and the checksum manifest records it.

The checksum manifest is the contract the downloaders verify against, and it is updated only by `check-engine-release --record`, which compares what the release published against what the manifest records. The manifest lives in the repository next to the launcher, not beside the binaries, so a tampered release asset cannot also tamper the manifest the launcher trusts. This is the same principle as the bundle signature: the trust root is in the repository, never in the download.

The extension ships its own vendored WASM core and never execs the engine binary, so its release is exempt from the engine gate.

## Signing

Two signing layers exist beyond the engine checksums. The skill bundle is signed with a pinned Ed25519 key, and the Windows engine binary is signed for authenticity. The docs directory holds the procedures: `docs/BUNDLE-SIGNING.md` for the skill bundle key setup and `docs/WINDOWS-SIGNING.md` for the Windows certificate.

The bundle signing has a required rollout order: the signature-first rollout. A release that ships before the signature infrastructure is live would leave the installer unable to verify, and the installer fails closed. The order is documented because getting it wrong ships a fatal install error to every user.

The release workflow pins third-party actions to commit SHA-256 values, so a moved tag cannot swap the code the workflow runs. The manual workflow run is a build-only rehearsal: signing and publication run only on a tag push, so a manual run never reaches the signing environment or its credentials.

## The sheriff workflow

One more workflow guards the repository's health: `sheriff.yml`, the PR (pull request) sheriff. It warns contributor-blocked PRs after 7 days open and closes them after 14:

```yaml
name: PR Sheriff

on:
  issues:
    types: [opened, reopened]
  schedule:
    # Daily UTC afternoon pass. The script uses an aggressive 7/14 day window:
    # warn contributor-blocked PRs after 7 days open, close after 14.
    - cron: "17 15 * * *"
```

Source: `.github/workflows/sheriff.yml:1-10`

It is the housekeeping layer over the deterministic gates: a stalled PR that nobody can advance is closed rather than left to rot. It runs daily and on issue events, and a manual dry run prints planned changes without mutating GitHub.

## The pipeline in one diagram

```mermaid
flowchart TD
    SRC["skill/ + crates/ + browser-bundle/"] --> BUILD["scripts/build.js"]
    BUILD --> P21["21 provider distributions"]
    BUILD --> VALIDATE["counts, prose, versions, line endings"]
    VALIDATE --> DIFF["git diff --exit-code"]
    SRC --> XTASK["cargo xtask bundle"]
    XTASK --> WASM["wasm-pack build crates/wasm"]
    WASM --> BUNDLE["in-page bundle + registry + extension pieces"]
    BUNDLE --> CONTRACT["check_capture_contract"]
    SRC --> TEST["cargo test --workspace + bun run test"]
    TEST --> ORACLE["1,369 goldens, byte-equal"]
    TEST --> VECTORS["16,058 frozen call records"]
    ORACLE --> GATE{"all green?"}
    VECTORS --> GATE
    DIFF --> GATE
    CONTRACT --> GATE
    GATE -->|"yes"| ENGINE["engine release: 5 targets + sidecars"]
    ENGINE --> NPMPKG["npm platform packages"]
    NPMPKG --> SKILL["skill + CLI release"]
```

## Aha: the recorder is the thing under test

**Aha:** the oracle's recorder is the binary itself, and that is stated as a risk to be managed, not hidden. The oracle README says: adding a case means recording with the binary and reviewing the golden by hand, "because the binary is now the recorder, so a bug in it would be frozen too."

The obvious alternative is to record from a trusted reference implementation. That reference no longer exists. The JavaScript engine that produced the original goldens left the tree when the Rust port landed. So the only thing that can record a new case is the Rust binary, and if the binary has a bug, the golden records the bug. The project's answer is the human review step: every new golden is read by hand before it is committed. The frozen vectors cannot be regenerated at all, which is why they are evidence, not tests. This is the honest position of a port that replaced its own reference: where the reference is gone, the gate is a human reading, not a machine check.

## What to read next

- [02-skill-and-provider-distribution.md](02-skill-and-provider-distribution.md): the provider transforms this pipeline runs.
- [03-rule-engine.md](03-rule-engine.md): the vectors and the registry they pin.
- [08-account-pro-and-operations.md](08-account-pro-and-operations.md): the Pro manifest the release job signs.
- [11-production-grade-lessons.md](11-production-grade-lessons.md): what this build discipline costs and what to copy.
