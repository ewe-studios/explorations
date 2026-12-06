---
title: Impeccable Exploration
---

# Impeccable: a design skill, a deterministic detector, and one rule core

This exploration reads the Impeccable repository at revision `c4cd1924c` (release 4.9.0). Impeccable gives an AI coding agent a shared design vocabulary, a deterministic anti-pattern detector, and a set of runtime tools. The product ships through three surfaces that all trace back to one rule core written in Rust.

Two terms recur and are defined here once. **Comp** (composition fidelity) is measuring a built page against an approved composition image, the topic of [07-comp-fidelity.md](07-comp-fidelity.md). **Live** (live mode) is iterating design variants in the browser against a running development server, the topic of [06-live-mode.md](06-live-mode.md). A **behavior golden** is a recorded byte-for-byte output of one verb, captured from the old JavaScript before it left the tree, and replayed as the contract the Rust port must match; the full corpus and its rules are in [09-build-test-release.md](09-build-test-release.md).

## Thesis

One canonical Markdown source and one Rust rule core become three products. The Markdown source (`skill/SKILL.src.md` plus 41 reference files) transforms into 21 harness formats. The Rust core compiles into one static binary per platform and into one WebAssembly (WASM) module. Every output character of the detector is a contract: 1,369 behavior goldens and 16,058 frozen function-call records pin the Rust port byte-for-byte to the JavaScript it replaced.

The key idea is **byte parity as architecture**. The product looks like a Markdown skill. Its real cost is a 243,478-line Rust workspace that exists so the same rule logic runs in a command-line hook, a browser snapshot scan, the Chrome extension, the live overlay, and the website, and never disagrees with itself.

```mermaid
flowchart LR
    SRC["skill/SKILL.src.md + 41 references"] --> BUILD["scripts/build.js"]
    BUILD --> P21["21 provider distributions"]
    RUST["crates/ Rust core"] --> BIN["one static binary per platform"]
    RUST --> WASM["WebAssembly module"]
    WASM --> EXT["Chrome extension"]
    WASM --> LIVE["live overlay"]
    WASM --> SITE["website"]
    P21 --> AGENT["the agent skill"]
    AGENT --> BIN
    BIN --> DETECT["detector, hook, live, comp gates"]
    DETECT --> ORACLE["1,369 goldens, 16,058 vectors"]
```

## The document table

| File | Topic |
|------|-------|
| [00-overview.md](00-overview.md) | The product, the problem, the three surfaces, the detector loop, the numbers |
| [01-architecture.md](01-architecture.md) | Repository map, the 18 crates, dependency graph, source and generated trees, data flow |
| [02-skill-and-provider-distribution.md](02-skill-and-provider-distribution.md) | One skill source, 21 providers, placeholders, rule markers, generated output |
| [03-rule-engine.md](03-rule-engine.md) | The rule registry, pure checks, the `Dom` trait, findings, rule packs, frozen vectors |
| [04-engines-and-page-acquisition.md](04-engines-and-page-acquisition.md) | Text, static HTML, browser snapshot, hit tests, pixels, CSP, engine limits |
| [05-context-hook-and-install.md](05-context-hook-and-install.md) | Context boot, staleness, doctor, the design hook, install, pin, signals, decision page |
| [06-live-mode.md](06-live-mode.md) | The live server, injection, variants, accept, bake, manual edits, crash recovery |
| [07-comp-fidelity.md](07-comp-fidelity.md) | Approved comp, metrics, diff verdicts, build-phase gates, evidence integrity |
| [08-account-pro-and-operations.md](08-account-pro-and-operations.md) | OAuth, credentials, Pro lease, telemetry, health upload, setup report |
| [09-build-test-release.md](09-build-test-release.md) | Build, WASM bundle, oracle goldens, call vectors, CI, releases |
| [10-end-to-end-workflows.md](10-end-to-end-workflows.md) | User journeys, command-to-binary map, degraded paths |
| [11-production-grade-lessons.md](11-production-grade-lessons.md) | Architecture lessons, costs, what to copy, what to avoid, a blueprint |

## Reading order

Read in file order. The first four pages build the mental model: what the product is, where the code lives, how one source becomes 21 distributions, and how a rule runs. Pages 05 through 08 cover the runtime verbs. Pages 09 through 11 cover release engineering, the user journeys, and the engineering lessons.

If you read only three pages, read [00-overview.md](00-overview.md), [01-architecture.md](01-architecture.md), and [03-rule-engine.md](03-rule-engine.md). They carry the three ideas everything else rests on: the three delivery surfaces, the crate layering, and the byte-parity contract.

## How to read the code snippets

Every snippet is byte-exact from the source at revision `c4cd1924c`. The line above each snippet cites the file and line. The source root is `/Volumes/OutsideSSD/GitSources/src.aidesign/impeccable`, shortened in citations to paths like `crates/foundation/src/registry.rs:852`. Line numbers come from `grep -n`, not from memory.

## Numbers used throughout

| Fact | Value |
|------|-------|
| Rust crates | 18 |
| Rust source lines | 243,478 |
| Rust test lines | 38,070 |
| Registered rules | 62 (31 quality, 31 slop; 16 advisory, 2 error) |
| Command rows | 24 (23 design commands plus the deprecated `craft` alias) |
| Reference files | 41 |
| Skill subagent roles | 4 |
| Provider configurations | 21 |
| Root harness copies | 20 |
| Oracle goldens | 1,369 |
| Frozen call vectors | 16,058 |
| Engine version | 0.1.23 |
| Skill and CLI version | 4.9.0 |
| Extension version | 1.4.0 |

## Non-claims

This exploration does not run Impeccable. It does not start a browser, a development server, or a live session. It does not prove that any rule is correct or that a detection fires on a real page. It reports what the code does at the pinned revision.

It does not compare Impeccable with other design tools. It does not publish packages, create releases, or change the source repository. Every claim traces to the source, the tests, the generated artifacts, or the project documents. Where a limit is real, the page names the file that states it.

Open question: this exploration was written from one read of the tree. Where a page cites a behavior that only a running build can show, the page says so and names the test that would answer it.
