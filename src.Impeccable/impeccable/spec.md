# Impeccable -- Spec

## Source

- **Location:** `/Volumes/OutsideSSD/GitSources/src.aidesign/impeccable`
- **Repository:** `git@github.com:pbakaus/impeccable.git`
- **Revision read:** `c4cd1924c` (merge of release 4.9.0)
- **Read date:** 2026-12-06
- **Language:** Rust for the engine, JavaScript for the page and build tools,
  Markdown for the skill
- **License:** Apache 2.0
- **Size:** 18 Rust crates, 243,478 Rust source lines, 38,070 Rust test lines
- **Versions:** engine 0.1.23, skill and command-line interface 4.9.0,
  browser extension 1.4.0

## What This Project Is

Impeccable is a design skill for AI coding agents. The skill is Markdown. The
deterministic work is one Rust binary. The same rules also compile to
WebAssembly for the browser extension, the live overlay, and the website.

The skill gives an agent 24 command rows: 23 design commands and the
deprecated `craft` alias. The detector has 62 rules: 31 quality rules and 31
slop rules. The hook runs the detector after every user interface file edit.

## Documentation Goal

A reader should be able to explain and trace:

1. The product, the problem it solves, and the three delivery surfaces
2. The 18 crates, the dependency direction, and why the split exists
3. How one Markdown source becomes 21 provider distributions, and why the
   generated copies are committed
4. How a rule is written, registered, and run by four different engines
5. How a page becomes a snapshot, how the snapshot becomes findings, and how
   findings reach the model
6. How the design hook runs on every edit without a browser, and where the
   browser path runs instead
7. How context, staleness, doctor, install, pin, signals, the concept roll,
   the decision page, and critique storage work
8. How live mode keeps a page warm, wraps an element, accepts a variant, and
   writes it back to source
9. How comp fidelity measures an approved image and gates a build
10. How the account, Pro license, telemetry, and setup uploads work
11. How the build, WebAssembly bundle, oracle, frozen vectors, continuous
    integration, and releases keep the port honest
12. What a production-grade version of this system needs, and what a reader
    should copy or avoid

## Document Scope

| File | Covers | Main sources |
|------|--------|--------------|
| `README.md` | Thesis, map, document table, reading order, non-claims | the whole tree |
| `00-overview.md` | Product, three surfaces, detector loop, numbers | `README.md`, `PRODUCT.md`, `docs/ENGINE.md` |
| `01-architecture.md` | Repository map, crates, dependency graph, data flow | `Cargo.toml`, `crates/*/Cargo.toml`, `docs/ENGINE.md` |
| `02-skill-and-provider-distribution.md` | One source, 21 providers, placeholders, generated output | `skill/`, `scripts/build.js`, `scripts/lib/transformers/` |
| `03-rule-engine.md` | Registry, pure checks, `Dom` trait, findings, rule packs, vectors | `crates/foundation`, `crates/core` |
| `04-engines-and-page-acquisition.md` | Text, static HTML, browser snapshot, hit tests, pixels, CSP | `crates/detect`, `crates/html`, `crates/browser` |
| `05-context-hook-and-install.md` | Context, staleness, doctor, hook, install, pin, signals, roll | `crates/context`, `crates/hook`, `crates/skills` |
| `06-live-mode.md` | Server, injection, wrap, variants, accept, Svelte | `crates/live` |
| `07-comp-fidelity.md` | Comp spec, metrics, diff, gates, approved comp | `crates/comp`, `crates/comp-verbs` |
| `08-account-pro-and-operations.md` | OAuth, credentials, Pro, telemetry, health, setup | `crates/account` |
| `09-build-test-release.md` | Build, WebAssembly, oracle, vectors, CI, releases | `scripts/`, `crates/bundle`, `crates/wasm`, `tests/` |
| `10-end-to-end-workflows.md` | User journeys and command-to-binary map | `skill/`, crate entry points |
| `11-production-grade-lessons.md` | Lessons, costs, blueprint | the whole tree |

## Quality Requirements

- Each deep dive: 3,000 to 6,000 words.
- At least two Mermaid diagrams per deep dive.
- At least ten byte-exact snippets per deep dive, each with `Source: path:line`.
- At least one **Aha:** paragraph per deep dive.
- Tables for comparisons, schemas, and inventories.
- Relative links between pages.
- ASD-STE100 simplified technical English. Short sentences. Active voice.
- Spell out every abbreviation at its first use in each file.
- No em dashes. Use a colon, comma, or parentheses.
- No invented facts. If a claim cannot be verified, write "Open question" and
  name the file that would answer it.
- Use US English spelling.

## Tasks

| Phase | Task | Status |
|-------|------|--------|
| 1 | Create the spec and directory skeleton | DONE |
| 2 | Write README, 00, and 01 | DONE |
| 3 | Write 02 and 03 | DONE |
| 4 | Write 04 and 05 | DONE |
| 5 | Write 06 and 07 | DONE |
| 6 | Write 08 and 09 | DONE |
| 7 | Write 10 and 11 | DONE |
| 8 | Grandfather review | DONE |
| 9 | Fresh-reader review | DONE |
| 10 | Fix every gap | DONE |
| 11 | Build HTML | DONE |

## Build

```bash
cd /Volumes/Outside/Dev/explorations
python3 src.Impeccable/build.py /Volumes/Outside/Dev/explorations/src.Impeccable
```

## Resume Point

The working map is `RESEARCH-NOTES.md` in this directory. It is not part of the
published exploration. Start with the first task marked TODO.
