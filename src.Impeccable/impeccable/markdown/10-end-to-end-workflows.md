---
title: End-to-End Workflows
---

# End-to-end workflows: from install to comp-led build

This page walks the user journeys in order and maps every command to the binary that serves it. The journeys are: install, `init`, `audit`, `critique`, `polish`, `live`, `generate`, the comp-led build, and `doctor`. Two degraded paths matter: when the binary is absent, and when the hook is absent. The command-to-binary map is the router in `crates/cli/src/router.rs`, one `match` over every verb.

## The command-to-binary map

Every verb routes through one function. The router is the single source of truth:

```rust
        "engine-probe" => {
            io.out(&format!("impeccable-engine {VERSION}\n"));
            0
        }
        "detect" => detect(rest, io, &engines, pack.rule_pack),
        "ignores" | "ignore" => impeccable_detect::run_ignores(rest, io),
        "context" => impeccable_hook::run_context(rest, io),
        "pin" => impeccable_context::run_pin(rest, io),
        "detect-csp" => impeccable_context::run_detect_csp(rest, io),
        "palette" => impeccable_context::run_palette(rest, io),
        "signals" | "context-signals" => impeccable_context::run_signals(rest, io),
        "doctor" => impeccable_context::run_doctor(rest, io),
        "concept-seed" => impeccable_context::run_concept_seed(rest, io),
        "telemetry" => impeccable_context::run_telemetry(rest, io),
```

Source: `crates/cli/src/router.rs:61-75`

The full map, grouped by crate:

| Verb | Crate | Notes |
|------|-------|-------|
| `engine-probe` | cli | Launcher handshake, not in `--help` |
| `detect` | detect | Text, static HTML, URL, and CDP engines |
| `ignores`, `ignore` | detect | Project ignore management |
| `context` | hook | Boot output and staleness Tier 1 |
| `hook`, `hook-before-edit`, `hooks`, `hook-admin` | hook | Design hook and its admin |
| `live`, `live-target`, `live-status`, `live-resume`, `live-complete`, `live-inject` | live | Routed by the `live` prefix catch-all |
| `install`, `update`, `check`, `link`, `help`, `skills` | skills | Install and update verbs |
| `agents` | agents | Harness hook and agent management |
| `login`, `logout`, `whoami`, `setup`, `setup-report`, `critiques`, `health`, `pro-refresh` | account | Sign-in, telemetry, health |
| `pin`, `signals`, `context-signals`, `doctor`, `concept-seed`, `telemetry`, `generate-image`, `serve-question`, `component-review`, `palette`, `detect-csp`, `surface-brief`, `critique-storage`, `audit-storage`, `embed-prompt` | context | Utility verbs |
| `comp-spec`, `comp-diff`, `font-match`, `build-phase` | comp-verbs | Comp gates |
| `capture-server` | cli | Browser capture glue |

Two routing shapes are non-obvious. The `live` prefix routes every live verb:

```rust
        v if v.starts_with("live") => impeccable_live::run(v, rest, io),
```

Source: `crates/cli/src/router.rs:174`

And a path-shaped, flag, URL, or existing first argument is a detect target, the `npx impeccable src/` shorthand:

```rust
        v if impeccable_detect::looks_like_detect_target(v, &io.cwd.to_string_lossy()) => {
            detect(args, io, &engines, pack.rule_pack)
        }
```

Source: `crates/cli/src/router.rs:177-179`

`init` is a skill-level command, not a binary verb. The binary answers with a message and exit 1:

```rust
        "init" => {
            io.err(impeccable_detect::INIT_MESSAGE);
            1
        }
```

Source: `crates/cli/src/router.rs:180-183`

The model runs the init interview and writes `PRODUCT.md` itself. The binary only points it there.

## Journey: install

`npx impeccable install` runs the `skills` crate. It detects the user's harnesses, asks project or global scope, and offers the design hook. The install verifies the signed `universal.zip` against the compiled-in Ed25519 keys, extracts it with ZIP-bomb limits, copies the skill, and repairs the hook manifest. Then it downloads and verifies the engine binary against the skill's own checksum manifest.

The scope decision matters for how the skill resolves later. A project install places the skill under the project's harness folder, where a teammate who clones the repository gets it by running the install again. A global install places it under the user's home, where every project sees it. The installer detects both the harness and its directory layout, because each harness uses a different path.

The hook is the install's main offer, and the README says to accept it. The hook is what turns the detector from a tool the agent runs on request into a check that runs on every edit. Without it, the detector only runs when someone remembers to run it.

Three harnesses need one more step after install. Codex asks the user to approve the project hook in `/hooks`. Grok Build needs `/hooks-trust` or `--trust`. Hermes Agent needs `hermes plugins enable impeccable-design-hook`.

## Journey: init

`/impeccable init` runs once per project. The reference file states its scope:

```markdown
# Init flow

`init` captures durable product truth in PRODUCT.md. It does not invent a visual world and does not write DESIGN.md; [new-work.md](new-work.md) creates or expands one, and [document.md](document.md) records an incumbent one. Existing runnable web projects may also receive `.impeccable/live/config.json`.
```

Source: `skill/reference/init.md:1-5`

The interview is bounded. The model scans enough of the project to avoid making the user repeat known facts, forms a platform hypothesis (`web`, `ios`, `android`, or `adaptive`), and asks at most three focused questions about material gaps. It requires one real answer or approval round before writing a new `PRODUCT.md`. It never silently overwrites an existing file and never offers `DESIGN.md` during init.

The platform hypothesis has a subtle rule. Mobile web remains `web`. A native wrapper around a website does not make its design language native. Only a product that genuinely adapts its design language per operating system is `adaptive`.

## Journey: audit

`/impeccable audit` runs a technical quality report across accessibility, performance, theming, and responsive behavior. The agent reads `reference/audit.md` (or `audit.native.md` for native platforms), runs `impeccable detect` over the target, and produces a scored report with findings ranked P0 (blocking) to P3 (polish). The audit never changes the design; it reports what is wrong.

The audit's P0-to-P3 ranking is a judgment layer over the deterministic detector. The detector says which rules fired. The audit says which fired findings block shipping and which are polish. The model owns that ranking, which is why the audit is a skill command, not a binary verb.

## Journey: critique

`/impeccable critique` is a scored user-experience review. It runs the heuristic scoring and the deterministic detector, then ranks what to fix first. Critiques can be stored with `critique-storage` and resumed later.

The score is produced from the ten Nielsen usability heuristics. Each is scored 0 to 4, and the total is normalized to the applicable maximum: 40 when all ten apply, fewer when a heuristic is marked not applicable. The reference file states the rule:

```text
The applicable maximum is 4 times the number of heuristics you actually scored: **/40** when all ten apply, **/32** when two are `n/a`. Never print `/40` over a partial set.
```

Source: `skill/reference/critique.md:152`

The persisted snapshot records the total score, the applicable maximum, which heuristics were not applicable, and the count of P0 and P1 findings:

```text
IMPECCABLE_CRITIQUE_META='{"target":"<user phrasing>","total_score":<n>,"max_score":<n>,"na_heuristics":"<comma-separated numbers, or empty>","p0_count":<n>,"p1_count":<n>}'
```

Source: `skill/reference/critique.md:244`

The model produces the score, and the model ranks against it. The detector supplies the deterministic anti-pattern findings; the heuristics supply the judgment score; the model reads both and names the priority issues in order. The stored metadata lets a later run read the trend and say whether the score improved.

The critique differs from the audit in what it measures. The audit measures technical quality: contrast, performance, responsive behavior. The critique measures user experience: visual hierarchy, information architecture, emotional resonance, cognitive load. Both use the same detector, but they read its findings through different lenses.

## Journey: polish

`/impeccable polish` is the final pass before shipping. The agent reads `reference/polish.md`, targets the named surface, and applies the finish commands. A surface is the page, route, screen, or artifact boundary a command acts on, and its per-surface strategy lives in a surface brief under `.impeccable/surfaces/`; the full definition is in [05-context-hook-and-install.md](05-context-hook-and-install.md). The design hook has been running on every edit throughout, so the immediate-tier findings are already visible before polish starts.

Polish is a steer command, not a review command. It changes the design toward completion rather than reporting what is wrong. The finish family (`polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`) each owns one axis of completion: polish owns visual finish, harden owns errors and edge cases, clarify owns copy, adapt owns device coverage, optimize owns loading performance, onboard owns first-run flows.

## Journey: live

`/impeccable live` boots the live server against the running development server. The agent injects the overlay, the user picks an element in the browser, and the agent generates variants. The browser cycles them, the user accepts one, and the server rewrites the source. Accept leaves either a baked result or a carbonize block for the agent to finish.

A carbonize block is the chosen variant, written into source but not yet permanent. It is the chosen variant's markup inside its `data-impeccable-variant` wrapper, plus every variant's CSS in one `<style data-impeccable-css>` block, marked with comments so a scanner and the agent both know it is temporary:

```text
impeccable-carbonize-start
... chosen variant markup and CSS ...
impeccable-carbonize-end
```

Source: `crates/live/src/accept_verify.rs:31-36` (the marker text the postcondition scanner reads)

Accept leaves a carbonize block instead of baking when the rewrite cannot be decided mechanically: the variant has knobs, plumbing sits inside the variant, no owning stylesheet exists, or no stable selector exists. A knob is a parameter the variant exposes for the browser to adjust without regeneration, authored as `var(--p-<id>, default)` for a range or toggle, or `[data-p-<id>="…"]` for steps; the full definition is in [06-live-mode.md](06-live-mode.md). The mechanical bake handles only the knob-free generate lane, where the variant's rules can be rewritten from `:scope` to the element's own selector and appended to the owning stylesheet. The carbonize block is the honest fallback: the server writes what it can prove, and the agent finishes the rewrite by hand. The postcondition scanner then verifies the block was rewritten into permanent form; a leftover carbonize block is a finding, not silence. The full mechanism is in [06-live-mode.md](06-live-mode.md).

Live mode has a preflight. The server checks that the development server is reachable, that the framework is one it has an adapter for, and that the source is a local checkout. Live mode edits a local checkout only; the README warns against injecting it into a deployed site or weakening a production Content Security Policy to make it work.

## Journey: generate

`/impeccable generate` is live mode without manual picking. The agent boots live mode, finds the named element on the open page, scrolls to it, and delivers a count of variants in the requested direction. The user cycles and accepts, exactly as in live mode.

The difference is who picks the element. In live mode the user picks it in the browser. In generate mode the agent finds it by name, which means the agent must resolve the name to a specific element, scroll the browser to it, and confirm before generating. The generate shortcut is the agentic path, and live mode is the interactive path.

## Journey: the comp-led build

The comp-led build starts when `buildPath` is `comp`. The model generates a full-fidelity composition image first, the user approves it, and the engine hashes the pixels. `comp-spec` measures the comp into a spec. The agent builds plates and code to match. `comp-diff` scores each region and gives a verdict. `build-phase` walks the phases, gating hero at 0.72, responsive at 0.65, and plates at 0.4. Any gate failure sends the agent back to fix the build. `--force` needs a quoted user reason.

`buildPath` lives in the project config at `.impeccable/config.json`, one of the known config keys, and its two values are `comp` and `code`. Init asks once and saves the answer; the decision page can override it for one session. The decision page is the `serve-question` server that `concept-seed` starts: it shows the roll of design worlds as cards, and its build-path toggle lets the user switch between a comp-led build and a code-led build for the session without editing the config. A design world is one catalog concept with a form, lineage, tags, avoidance rules, system grammar, spark, and web leverage, and a roll is one dealt hand of worlds and compositions; the fuller account is in [05-context-hook-and-install.md](05-context-hook-and-install.md). App screens and documents are always built in code, because they have no hero composition to match. The comp-led path is for landing pages and showcase surfaces, where a full-fidelity image earns its cost.

## Journey: doctor

`/impeccable doctor` runs the Tier 2 staleness pass and repairs drift. The boot `CONTEXT_STALE` directive is the cheap subset; doctor owns the details and the fixes.

Coverage means design coverage: whether DESIGN.md has the sections a design document must have. A seeded document must have `colors` and `typography`; an established one must also have `components`. The check reports a missing section as a finding:

```rust
    let required: Vec<&str> = if is_seed { vec!["colors", "typography"] } else { vec!["colors", "typography", "components"] };
    let missing: Vec<&str> = required
        .into_iter()
        .filter(|s| !model.has_section(s) && !has_coverage_value(model.frontmatter.as_ref().and_then(|f| f.get(*s))))
        .collect();
```

Source: `crates/context/src/staleness_deep.rs:95-99`

The two tiers are two different check sets. Tier 1 runs at boot and touches only in-memory Markdown, bounded statistics, and small JSON files. Its checks are: `check_product` (is PRODUCT.md current and coherent), `check_native_platform_evidence` (does the platform declaration match the code), `check_design_sidecar` (does the sidecar match DESIGN.md), `check_config` (are the config keys known and valid), `check_build_path_unset` (is `buildPath` set), `check_surface_briefs` (are the surface briefs present), and `check_project_roots` (do the project root patterns resolve). No directory walk, no git, no cross-workspace sweep.

Tier 2 runs only in doctor. Its checks are: design drift from git history, design coverage, detector-ignore validation (do the ignore entries name real rules), hook launcher resolution (does the hook point at a launcher that can exec the engine), and the workspace sweep. The two tiers exist because the boot must stay fast and doctor runs on demand. The skill's instruction is explicit: a `CONTEXT_STALE` finding is reported, not acted on, unless the user asks. Doctor is where the acting happens.

## The native path

The design commands branch by platform. When `## Platform` in `PRODUCT.md` is `ios`, `android`, or `adaptive`, the commands work from Apple's Human Interface Guidelines or Material 3 instead of web conventions. `audit` and `adapt` switch to native versions, and the native audit reads SwiftUI, Compose, React Native, or Flutter source directly.

The detector, live mode with its `generate` shortcut, and the edit hook stay web-only. They work on HyperText Markup Language (HTML) and Cascading Style Sheets (CSS) in a browser, and a native source file has neither. This is the same boundary the engines draw: a measurement engine measures only what its input can prove.

## The command and the skill split

Every journey has two halves. The skill text is the judgment half: it tells the agent what good looks like, what to check, and what to ask. The binary is the measurement half: it produces the deterministic facts the judgment needs.

The split shows in the command table. Steer commands (`bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`, `animate`, `delight`, `overdrive`) are almost entirely skill text: they load a playbook and apply design judgment, calling the detector only to confirm. Review commands (`critique`, `audit`) lean on the binary for the deterministic findings and on the model for the judgment. Comp commands (`comp-spec`, `comp-diff`, `build-phase`) are almost entirely binary: the model feeds them images and reads their verdicts.

A reader who understands which half does what can predict the behavior of any command before running it.

The command families map to that split. Steer commands are the judgment half. Review commands mix both. Comp commands are the measurement half. Plan commands set up the context the other families read. Iterate commands use the live server, which is measurement plus a source rewrite. Finish commands are judgment applied to a specific axis.

The family table in the skill source names each command and its reference file, and the category column is the family. The routing rule handles the no-argument case: the agent reads `routing.md` and presents the context-aware menu, never auto-running a command. An explicit command loads its reference; a workflow question reads the routing file's workflow section; anything else is general design work.

## The detect exit codes in a journey

The exit codes matter when the detector runs in a script or CI. Exit 0 means the scan completed with no primary findings. Exit 1 means at least one requested target could not be scanned. Exit 2 means the scan completed with primary findings. Exit 1 takes precedence over exit 2 in a multi-target scan, because findings from the remaining targets do not turn a partial scan into a complete one.

A user running `impeccable detect src/` and getting exit 2 knows the scan found something. A user getting exit 1 knows the scan could not complete on at least one target. The two codes are different diagnoses, and a script should branch on them differently: exit 2 is a finding to fix, exit 1 is a scan to repair.

Advisory findings never change the exit code. A scan with only advisory findings exits 0, because advisories are listed but not counted as failures. The `--no-advisory` flag suppresses them entirely.

## The hook in a journey

The design hook runs in the background of every journey, and its effect is cumulative. On every edit, the immediate tier fires for four rule families. Broken output is `broken-image`, `text-overflow`, and `body-text-viewport-edge`: a missing image, text clipped out of its box, or body text pinned to the viewport edge. Objective contrast and legibility failures are `low-contrast`, `gray-on-color`, and `tiny-text`. Single-property mechanical slop is `gradient-text` and `dark-glow`: one declaration away from fixed. Design-system drift is `design-system-font`, `design-system-color`, `design-system-radius`, and `design-system-font-size`: the project's own tokens being ignored. At Stop, the deep pass reports new findings with attribution.

Mechanical slop means a tell that is one property, trivially fixed at the edit site, and cheap enough that the hook can report it on every edit. The immediate tier is deliberately small because it runs inside a 5-second hook timeout, and the list is pinned in the registry. Everything else is deferred to the Stop pass.

A user who never runs `critique` or `audit` still gets the immediate-tier findings on every edit. This is the product's main defense: the detector runs whether or not someone remembers to run it. The journeys in this page all assume the hook is installed. The degraded path section below covers what happens when it is not. The hook's two passes are covered in [05-context-hook-and-install.md](05-context-hook-and-install.md).

## The degraded paths in detail

Two degraded paths exist, and the skill states both.

When the launcher is unavailable, the skill instructs the agent to say so and read the context directly:

```markdown
**Launcher unavailable:** On refusal or failure, send a separate message **before the next tool call**: “Context loading did not run; I’ll read the existing project context directly.” Then read existing PRODUCT.md and DESIGN.md without inventing missing context, follow applicable steps 2–3, including reading [reference/craft-floor.md](reference/craft-floor.md) immediately before any UI edit, and continue through permitted tools.
```

Source: `skill/SKILL.src.md:26`

When the hook is absent, the detector only runs when someone remembers to run it. The manual-copy install path skips the hook and the subagents. The README says a manual copy needs `npx impeccable install` to get the hook. Without the hook, the agent still runs `impeccable detect` inside `critique` and `audit`, but the per-edit check that catches most slop is gone.

The launcher itself degrades gracefully. Its search order is the sibling binary, the home binary, the version-pinned cache, the PATH, then a checksum-verified download. A sandbox without network egress can preinstall the binary on the PATH or set `IMPECCABLE_BIN`. The final failure message names the exact release URL and the cache path.

The design hook has its own degraded path, and the skill text handles it. If the hook is not installed, or a harness does not support one, the detector still runs inside `critique` and `audit`. The skill text tells the agent to say when context loading did not run and to read the files directly. The product degrades to explicit commands, which is why the README insists the user accept the hook: the explicit path only runs when someone remembers.

The last degraded path is the retired 3.x npm CLI. A binary named `impeccable` from the old CLI still sits on some users' PATH. The launcher's `engine-probe` handshake tells the two apart before exec, so the old CLI, which answers every unknown verb with "Unknown command", is never run. This is a small fix for a real migration, and it shows the discipline: every candidate is probed before it is trusted.

## The journeys in one diagram

```mermaid
flowchart TD
    INSTALL["install: signed bundle + engine"] --> INIT["init: write PRODUCT.md"]
    INIT --> WORK{"what does the user want?"}
    WORK -->|"review"| AUDIT["audit: P0-P3 report"]
    WORK -->|"refine"| POLISH["polish: final pass"]
    WORK -->|"iterate"| LIVE["live / generate: browser variants"]
    WORK -->|"build"| COMP["comp-led build"]
    WORK -->|"fix setup"| DOCTOR["doctor: Tier 2 staleness"]
    LIVE --> ACCEPT["accept rewrites source"]
    COMP --> SPEC["comp-spec"]
    SPEC --> DIFF["comp-diff verdicts"]
    DIFF --> PHASE["build-phase gates"]
    PHASE -->|"fail"| FIX["fix build"]
    FIX --> DIFF
    PHASE -->|"pass"| DONE["review"]
```

## Aha: the skill and the binary split the work by who holds the judgment

**Aha:** `init` is not a binary verb. The binary answers `init` with a message and exit 1, and the model does the work. This is the clearest statement of the product's division of labor. The binary does measurement: it can scan, hash, diff, and gate, all deterministically. It cannot interview a user about product truth, because that requires judgment the binary does not have and a conversation the binary does not run.

The opposite split would put every command in the binary, with the model only choosing which to run. That fails for `init` and every steer command: `bolder`, `quieter`, and `polish` are design judgment, not measurement. The binary is the floor, not the ceiling. The skill text is where the judgment lives, and the binary is what the skill text calls when it needs a fact it cannot invent. The command-to-binary map shows the split exactly: deterministic verbs route to crates, and the one verb that needs judgment routes to a message.

## What to read next

- [05-context-hook-and-install.md](05-context-hook-and-install.md): the hook and install paths these journeys start from.
- [06-live-mode.md](06-live-mode.md): the live journey in protocol detail.
- [07-comp-fidelity.md](07-comp-fidelity.md): the comp-led build journey in gate detail.
- [11-production-grade-lessons.md](11-production-grade-lessons.md): what these journeys cost and what to copy.
