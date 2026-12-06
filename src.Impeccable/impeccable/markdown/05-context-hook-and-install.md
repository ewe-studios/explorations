---
title: Context, Hook, and Install
---

# Context, the design hook, and install: boot cheaply, check on every edit

Three runtime systems wrap the detector. `impeccable context` prints the boot directives plus the project documents inside a fixed output budget. The design hook runs the detector on every user interface (UI) file edit and again at turn end, and always exits 0. The installer copies the skill, verifies signed bundles, and downloads the engine binary. This page covers context, the two staleness tiers, doctor, the hook, install and update, signed bundles, the engine download, and the utility verbs: pin, signals, concept-seed, the decision page, critique storage, and component review.

## Terms used in this page

Four terms need definition up front. A launcher is the shell wrapper next to the skill that finds or downloads the engine binary and execs it; the launcher, not the skill text, is what every harness actually runs. A provider is an AI coding harness, such as Claude Code or Codex, and the 21 provider distributions are the per-harness copies of the skill. A boot directive is one imperative line the context command prints that tells the agent what to do, such as `CONTEXT_STALE` or a command hint; the directives come first so they survive harness output truncation. A surface is the page, route, screen, or artifact boundary a command acts on, and a surface brief is the per-surface strategy file under `.impeccable/surfaces/` that holds the direction contract for that one route or artifact and is reloaded across sessions:

```rust
pub fn get_surface_brief_dir(project_root: &str) -> String {
    jsp::join(&[project_root, ".impeccable", "surfaces"])
}
```

Source: `crates/context/src/surface_briefs.rs:11-12`

The skill's own new-work reference names the boundary: "A surface brief keeps strategy that belongs to one route or artifact" (`skill/reference/new-work.md:3`).

## Context boot

`impeccable context` is the first command every session runs. It reads `PRODUCT.md` and `DESIGN.md`, resolves the project root, the repository root, the monorepo root, and the surface brief, and prints directives plus the documents. The output must survive the harness's tool-output truncation, so it has a hard budget:

```rust
const OUTPUT_BUDGET_CHARS: usize = 24_000;
```

Source: `crates/context/src/context_cli.rs:19`

When the output is over budget, the largest documents are demoted one at a time to a compact pointer instead of being truncated. The pointer keeps the reader able to act:

```rust
let pointer = format!("DOCUMENT_NOT_INLINED: {} ({} characters) is omitted here because inlining it would push this output's directives past agent tool-output limits. Read {} in full with your file-read tool before any design decision. Do not rerun `impeccable context` to see it.", path, body.chars().count(), path);
```

Source: `crates/context/src/context_cli.rs:956`

The directives survive because they are small and come first. The large documents are demoted, not cut. A test pins the behavior: an over-budget run swaps in the pointer and keeps the directives.

## Staleness: two tiers

Staleness has two tiers, and the split is a performance contract.

Tier 1 runs at boot. It touches only in-memory Markdown, bounded statistics, and small JSON (JavaScript Object Notation) files. No directory walks, no git, no cross-workspace sweep:

```rust
//! JS: lib/staleness.mjs (Tier 1)
```

Source: `crates/context/src/staleness.rs:1`

Tier 2 runs only in `impeccable doctor`. It does the expensive work: git history drift, a workspace sweep, coverage, detector-ignore validation, and hook launcher resolution:

```rust
//! JS: lib/staleness-deep.mjs (Tier 2, doctor only)
```

Source: `crates/context/src/staleness_deep.rs:1`

A finding is one structured record. Severity means what to do, not how bad it is:

```rust
pub struct Finding {
    pub id: String,
    pub artifact: String,
    pub path: Option<String>,
    pub severity: &'static str,
    pub summary: String,
    pub fix: String,
}
```

Source: `crates/context/src/staleness.rs:13-21`

The severity values are `auto` (apply silently on the next write), `mention` (state once), and `route` (name the owning command). Tier 1 emits one `CONTEXT_STALE` directive; `mention` and `route` findings are throttled for seven days per project so the boot output does not nag.

`doctor` runs Tier 2 and repairs the drift. A `CONTEXT_STALE` directive at boot is the cheap subset of the same report. The skill's own instructions forbid repairing drift as a side effect of a design task: a stale finding is reported, not acted on, unless the user asks.

## The design hook

The design hook runs the detector on every edit. Its module header names the two passes:

```rust
//! impeccable-hook: the design hook verbs (`hook`, `hook-before-edit`,
//! `hooks` / `hook-admin`), ported from `skill/scripts/hook.mjs`,
//! `hook-before-edit.mjs`, `hook-admin.mjs`, and `hook-lib.mjs`.
```

Source: `crates/hook/src/lib.rs:1-6`

The per-edit pass parses the harness event, normalizes harness-specific keys, resolves the edited files, expands to co-located stylesheets, claims the event once across duplicate hooks, scans, filters, splits immediate and deferred findings, deduplicates against `.impeccable/hook.cache.json`, and prints one JSON document.

The immediate tier is the list of rule ids worth fixing at the edit site. It lives in the registry and is shared with the WASM build:

```rust
pub const IMMEDIATE_TIER_RULES: &[&str] = &[
    // Broken output.
    "broken-image",
    "text-overflow",
    "body-text-viewport-edge",
    // Objective contrast / legibility failures.
    "low-contrast",
    "gray-on-color",
    "tiny-text",
    // Single-property mechanical slop, trivial to fix at the edit site.
    "gradient-text",
    "dark-glow",
    // Design-system drift compounds if not corrected at edit time.
    "design-system-font",
    "design-system-color",
    "design-system-radius",
    "design-system-font-size",
];
```

Source: `crates/foundation/src/registry.rs:665-681`

The Stop pass is the deep pass. It finds the nearest cache root plus every root the session recorded, discovers shell-written files since session start, and attributes findings against a verified pre-edit baseline. A finding is `new`, pre-existing, or `[attribution unknown]`.

The hook always exits 0:

```rust
/// `impeccable hook` (PostToolUse per-edit pass + Stop deep pass). Exit 0.
pub fn run_hook(_args: &[String], io: &mut Io, html: &dyn HtmlEngine) -> i32 {
    run_hook_with_pack(_args, io, html, None)
}
```

Source: `crates/hook/src/lib.rs:41-44`

Fail-open is deliberate. A design check must never block a write. The hook reports findings; the agent decides. The timeout is enforced by the harness, not the hook: 5 seconds per edit and 30 seconds at Stop:

```javascript
const TIMEOUT_SECONDS = 5;
```

Source: `scripts/lib/transformers/hooks.js:27`

```javascript
const STOP_TIMEOUT_SECONDS = 30;
```

Source: `scripts/lib/transformers/hooks.js:35`

The hook claims an event once across duplicate hooks. The claim is checked in its own bucket relative to the timeout, so a duplicate hook that fires inside the window does not double-report.

## The per-edit pass, step by step

The per-edit pass is a fixed pipeline, and each step exists to solve one problem.

The hook parses the harness event. Each harness sends a different shape: Claude Code sends a PostToolUse event, Codex sends an Edit or Write or apply_patch event, Cursor sends postToolUse, GitHub sends edit or create or apply_patch. The hook normalizes the harness-specific keys into one internal shape before anything else.

Then it resolves the edited files. A single edit event can name one file, and the hook expands that to the co-located stylesheets, because a change to a component is often a change to its CSS file next door.

Then it claims the event. Some harnesses fire duplicate hooks for one edit, and the claim is checked against the timeout bucket so the duplicate is dropped, not double-reported.

Then it scans. The text engine runs over the edited file, and the static HTML engine runs when the extension is an HTML or configured template extension. The `HtmlEngine` seam is wired in, so `.html` targets get the same DOM rules the JavaScript applied.

Then it filters to the immediate tier, splits immediate from deferred findings, and deduplicates against `.impeccable/hook.cache.json`. The cache is keyed per session and per file, so a finding already reported once is not reported again on the next edit to the same file.

Deferred findings are not printed per edit. When a deferred finding fires, the hook touches the file in the cache so the Stop pass knows to scan it, and the Stop pass is what reports the finding:

```rust
        if !deferred.is_empty() {
            touch_file(&mut cache, &session_id, file_path);
            cache_dirty = true;
            deferred_total += deferred.len();
        }
```

Source: `crates/hook/src/hook.rs:359-364`

The immediate findings are printed now; the deferred ones wait for the deep pass, where they get attribution against the pre-edit baseline.

Finally it prints one JSON (JavaScript Object Notation) document. The harness renders it as a message to the agent. The whole pass runs inside the 5-second timeout, which is why the immediate tier is small and why the launcher's probe and cache stamping are optimized.

## The Stop pass, step by step

The Stop pass has a different problem. A Stop event names no file, so the hook must discover what changed during the session. It reads the nearest cache root plus every root the session recorded, because the session may have started above the projects it edited. A cache root is a project root where the per-edit pass wrote its `.impeccable/hook.cache.json`, and the Stop pass keeps an index of which session wrote which root, so it can find every project the session touched even when the Stop event's working directory is a parent.

Then it attributes findings against a verified pre-edit baseline. The baseline is a capture of what each file looked like before the session's edits, so a finding that already existed before the edit is pre-existing, a finding introduced by the edit is new, and a finding on a file with no captured baseline is `[attribution unknown]`. The conservative attribution exists because a finding on a file the agent never touched should not be blamed on the agent, and a finding on a file it did touch but that already had the problem should not be reported as new.

## The staleness catalogue

The Tier 1 staleness check reads only in-memory Markdown, bounded statistics, and small JSON files, and it produces one directive. The findings have severity, and the severity names the action:

- `auto`: the next write to that file performs the migration anyway, so apply it then and do not raise it.
- `mention`: state it once through the fixed sentence.
- `route`: name the owning command, which is usually doctor.

The renotify interval is seven days per project:

```rust
const RENOTIFY_INTERVAL_MS: f64 = 7.0 * 24.0 * 60.0 * 60.0 * 1000.0;
```

Source: `crates/context/src/staleness_notice.rs:8`

The notice reads and writes a cache at `~/.impeccable/staleness-check.json`, keyed by project, so a finding the user already saw is not repeated for a week. This is the pacing rule that keeps the boot output from nagging.

## Install, update, check, link

The `skills` crate owns `impeccable install`, `update`, `check`, and `link`. It detects 19 harnesses and their project or user skill directories, downloads the signed `universal.zip`, extracts it with ZIP-bomb limits, copies skills and agents, and repairs hook manifests to the launcher form.

Freshness is a content comparison, not a version or modification-time comparison. The file list plus a SHA-256 (Secure Hash Algorithm, 256-bit) hash after provider path normalization decides whether an update is needed.

Why content and not version? A version number can say "current" while the files are wrong, if an install was interrupted or a harness changed a file. A content hash cannot. The comparison normalizes provider paths first, so a skill installed at a different provider path than the one being checked does not false-positive as changed.

`link` symlinks provider skill directories to a checkout or a submodule, for teams that pin a version. The submodule flow in the README is the team story: add the submodule, run `impeccable link --source=vendor/impeccable --providers=claude,cursor`, commit the links, and teammates run `git submodule update --init --recursive`. Linking installs skills, not hooks, and existing skill folders stay put unless `--force` is passed.

## Signed bundles

Remote skill ZIPs require a signature before extraction. The trust roots are public keys compiled into the binary, never anything in a download:

```rust
//! Authenticity gate for remote skill bundles. The only trust roots are the
//! public keys compiled into this binary, never anything in a download.
use ring::signature::{UnparsedPublicKey, ED25519};
```

Source: `crates/skills/src/bundle_signature.rs:1-5`

The keyring is embedded from the build's own key file:

```rust
pub(crate) fn trusted_keys() -> Result<TrustedKeys, String> {
    serde_json::from_str(include_str!("../../../scripts/bundle-signing-keys.json"))
        .map_err(|_| "Invalid compiled bundle signing keyring".into())
}
```

Source: `crates/skills/src/bundle_signature.rs:26-29`

The signature is an envelope. It names the schema, the key id, the version, the artifact, its size, and its SHA-256, plus the Ed25519 signature itself:

```rust
struct Envelope {
    schema: u32,
    key_id: String,
    version: String,
    artifact: String,
    size: u64,
    sha256: String,
    signature: String,
}
```

Source: `crates/skills/src/bundle_signature.rs:42-49`

Verification is fatal even over an existing install. A bundle that fails the check is not extracted, and the install stops. The version must match the release, the artifact must be `universal.zip`, and the download must redirect to a versioned GitHub release.

## The engine binary download

The launcher downloads the engine binary only as a last resort, and only when a checksum exists. The order is: the sibling binary, the home binary, the version-pinned cache, the PATH, then a download. Every non-explicit candidate passes the `engine-probe` handshake first, because the retired 3.x npm command-line interface (CLI) also installed a binary named `impeccable`.

The download is fail-closed. The launcher refuses to download when the manifest has no checksum for the version and asset, and it verifies the SHA-256 before exec. The manifest is `skill/scripts/engine-checksums.txt` next to the launcher, never anything published beside the binary.

## Pin

`impeccable pin <pin|unpin> <command>` writes a per-harness shortcut skill, or an OpenCode command, for one command. A user who runs `/impeccable pin audit` gets `/audit` as its own shortcut. The pin is a generated tiny skill that delegates to the main skill.

## Signals

`impeccable signals` (aliased from `context-signals`) is the machine-readable context probe. It answers where the design context lives, whether it is stale, and what a tool should read. The router maps both names to the same function:

```rust
        "signals" | "context-signals" => impeccable_context::run_signals(rest, io),
```

Source: `crates/cli/src/router.rs:110`

## Concept-seed

`impeccable concept-seed` produces a deterministic, seeded roll of design worlds and compositions. The jargon is concrete. A design world is one visual direction, a named aesthetic such as "street-sold ballad sheets" with a palette and materials. A composition is the layout that pairs a world with a surface shape. A roll is one deal of worlds and compositions from the concept catalog. A surface round is one decision round for a specific surface, which the decision page reads from the roll record. The build-path toggle is the decision page's switch between a comp-led build and a code-led build for that session.

The seed references are salted SHA-256 values, never the raw key. The unit function shows the shape:

```rust
fn unit(scope: &str, salt: &str, key: &str) -> f64 {
    let d = Sha256::digest(format!("{}:{}:{}", scope, salt, key).as_bytes());
    u32::from_be_bytes([d[0], d[1], d[2], d[3]]) as f64 / 4294967295.0
}
```

Source: `crates/context/src/concept_seed.rs:404-407`

The seed reference is a salted hash (`seed:<16 hex>`), so a committed reference cannot be reversed without the local salt. Telemetry is opt-out and separable from the roll.

## The decision page

`serve-question` runs a local decision-page server. The concept-seed output prints a presentation block that tells the agent to run it:

```rust
    let sq = crate::provider::detect(env, cwd).verb_cmd("serve-question");
```

Source: `crates/context/src/concept_seed.rs:73`

The page shows cards and component previews, a build-path toggle, a re-roll button, and follow-up rounds. It reads the roll record to know a surface round.

## Critique storage

`critique-storage` and `audit-storage` own the snapshot lifecycle for critiques and audits. The router exposes both:

```rust
        "critique-storage" => {
```

Source: `crates/cli/src/router.rs:95`

They store, list, and restore critique and audit snapshots so a review can be resumed or compared.

## Component review

Component review is an opt-in plan and asset review. It binds review packets to reviewed pixels and source hashes, so a plan cannot be approved against one set of pixels and built against another. A plate is a raster the page must source as an image asset, such as a hero photograph or an illustration; the plan review shows each plate as its own decision item. The binding is the integrity mechanism: the packet stores the hash of the reviewed pixels and the hash of the source at review time, and a build that later presents different pixels or source fails the match. The module set is `plan.rs` (the gate), `capture.rs`, `verify.rs`, `store.rs`, `history.rs`, `lifecycle.rs`, `manifest.rs`, and `server.rs`. The plan-review gate refuses to proceed when a spec has raster regions or flagged code regions until a human accepts the plan and plates.

The hook's edit and Stop passes, introduced here, are also described in [00-overview.md](00-overview.md) and the harness wiring that produces them is in [02-skill-and-provider-distribution.md](02-skill-and-provider-distribution.md).

## Doctor repairs, one finding at a time

Doctor is not a silent reset. It reports each drift finding and repairs it. The two tiers split the work: Tier 1 names the cheap problems at boot, and Tier 2 finds the expensive ones on demand.

The expensive checks are the ones that need git or a workspace sweep. Git history drift means the tracked context files no longer match what the repository history says changed. The workspace sweep finds Impeccable artifacts across nested workspaces and checks coverage. Detector-ignore validation finds ignore entries that name rules that no longer exist. Hook launcher resolution confirms the hook points at a launcher that can actually exec the engine.

The skill's own instruction forbids repairing drift as a side effect of a design task. A stale finding is reported, not acted on, unless the user asks. The one exception is a finding marked `auto`, which the next write performs anyway. This is the same discipline as the hook: report, do not block, and let the agent or the user decide.

## Signed bundles, the full check

The bundle verification is more than a signature. The envelope must match the version being installed, name the `universal.zip` artifact, and carry a non-zero size and a SHA-256 that matches the bytes. The download must redirect to a versioned GitHub release. The schema must be 1. The key id must resolve to a compiled-in public key.

```rust
    if envelope.schema != 1
        || envelope.version != version
        || !VERSION.is_match(version)
        || envelope.artifact != "universal.zip"
        || envelope.size == 0
```

Source: `crates/skills/src/bundle_signature.rs:71-75`

Each check closes one attack. The version match prevents replaying an old signed bundle. The artifact name prevents signing the wrong file. The size and hash prevent a truncation or substitution. The key-id resolution prevents a signature from a key the binary does not trust. Verification failure is fatal even over an existing install, because an existing install of a tampered bundle is the very thing the check must prevent.

## Concept-seed and the decision page

`concept-seed` and `serve-question` work as a pair. The seed verb produces a deterministic roll of design worlds and compositions, and prints a presentation block. The decision page shows the roll as cards with component previews, lets the user re-roll, and records the choice.

The seed reference is a salted hash, so a committed reference cannot be reversed without the local salt. The roll itself can come from the catalog API or a local degraded roll. The catalog API is either the remote roll endpoint, `GET {account}/roll`, or a local catalog directory set with `IMPECCABLE_CATALOG_DIR`, from which the seed reads the concept and composition ingredient files. Telemetry on the roll is opt-out and records only which directions were shown and which one was picked.

The decision page is a local server built on the shared HTTP core, like every other local server in the engine. It takes requests one at a time from the `SerialServer`, which handles each request on one thread at a time, so the handler can share state without locks while no connection waits on another to be read.

## The runtime in one diagram

```mermaid
flowchart TD
    BOOT["impeccable context"] --> BUDGET{"within 24,000 chars?"}
    BUDGET -->|"yes"| PRINT["print directives + documents"]
    BUDGET -->|"no"| DEMOTE["demote largest documents to pointers"]
    DEMOTE --> PRINT
    BOOT --> TIER1["Tier 1 staleness (boot budget)"]
    DOCTOR["impeccable doctor"] --> TIER2["Tier 2 staleness (git, sweep, coverage)"]
    EDIT["harness edit event"] --> HOOK["hook per-edit pass"]
    HOOK --> IMMEDIATE["immediate tier only"]
    STOP["harness Stop event"] --> DEEP["Stop deep pass"]
    DEEP --> ALL["all rules, attribution"]
    INSTALL["impeccable install"] --> SIG["verify Ed25519 bundle"]
    SIG --> UNZIP["extract with ZIP-bomb limits"]
    UNZIP --> BIN["download engine, verify SHA-256"]
```

## Aha: fail-open, never fail-closed

**Aha:** the design hook always exits 0, even when it finds broken output. The obvious design for a quality gate is to fail the build or block the write when a rule fires. The project rejects that. A hook that exits non-zero becomes part of the permission system: the harness asks the user whether to allow the write, the user learns to click "always allow", and the check becomes noise. Worse, a hook that blocks writes can trap an agent in a loop where it cannot fix the finding because the write is blocked.

The hook instead reports findings and lets the agent decide. The only failure mode is the hook not running at all, which is why the harness timeouts (5 seconds per edit, 30 seconds at Stop) and the launcher's speed matter more than the rules' completeness. The one place the engine does hard-fail is supply-chain security: a bundle whose signature does not verify is fatal, because a tampered install is worse than no install.

## What to read next

- [03-rule-engine.md](03-rule-engine.md): the immediate tier and the rules the hook runs.
- [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md): the text engine the per-edit pass calls.
- [06-live-mode.md](06-live-mode.md): the live server and its own state discipline.
- [08-account-pro-and-operations.md](08-account-pro-and-operations.md): the telemetry and health uploads the context verbs feed.
