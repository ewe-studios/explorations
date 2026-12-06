---
source_location: /Volumes/OutsideSSD/GitSources/src.aidesign/impeccable
repository: git@github.com:pbakaus/impeccable.git
revision: c4cd1924c
explored_at: 2026-12-06
packages: 1
license: Apache 2.0
languages: Rust, JavaScript, TypeScript, Markdown, Cascading Style Sheets (CSS), HyperText Markup Language (HTML)
---

# Spec: the src.Impeccable exploration

## 1. Source

| Property | Value |
|----------|-------|
| Location | `/Volumes/OutsideSSD/GitSources/src.aidesign/impeccable` |
| Remote | `git@github.com:pbakaus/impeccable.git` |
| Revision read | `c4cd1924c` (merge of release 4.9.0) |
| Read date | 2026-12-06 |
| License | Apache 2.0 |
| Size | 18 Rust crates, 243,478 Rust source lines, 38,070 Rust test lines |
| Versions | engine 0.1.23, skill and command-line interface 4.9.0, browser extension 1.4.0 |

This directory holds one complete exploration of one project. The source is a
single Git repository. The exploration is separate from the `src.aidesign`
package set because Impeccable is large enough to need its own deep dive. It is
not a short chapter.

## 2. What the project is

Impeccable is a design skill for AI coding agents. It gives an agent a shared
design vocabulary, a deterministic anti-pattern detector, and a set of runtime
tools. The tools write project context, run a browser scan, keep a live page
open for variant iteration, and measure a composition against a built page.

The repository ships one product through three delivery surfaces:

1. Markdown instructions, transformed into 21 agent harness formats.
2. One static Rust binary per platform, with no Node at run time.
3. The same Rust rules compiled to WebAssembly for the extension, the live
   overlay, and the website.

## 3. Scope

The exploration covers every crate, every runtime verb, the build and release
system, the test gates, the generated provider distributions, and the limits of
each part.

It does not run the product. It does not start a browser, a development server,
or a live session. Every claim comes from the source at the pinned revision,
the tests, the generated artifacts, or the project documents. Where a limit is
real, the exploration names the file that states it.

## 4. Depth

Each deep dive has:

- 3,000 to 6,000 words.
- At least two Mermaid diagrams that match the code.
- At least ten byte-exact snippets, each with a `Source: path:line` citation.
- At least one **Aha:** paragraph that explains a non-obvious decision.
- Tables for structured comparisons.
- Relative links to related pages.

The README has the thesis, one overview diagram, the document table, the
reading order, and the non-claims. Each file spells out every abbreviation at
its first use in that file. The writing follows ASD-STE100 simplified technical
English: short sentences, active voice, one idea per sentence.

## 5. Document inventory

| File | Covers | Main sources |
|------|--------|--------------|
| `README.md` | Thesis, map, reading order, non-claims | the whole tree |
| `00-overview.md` | Product, problem, three surfaces, the detector loop, the numbers | `README.md`, `PRODUCT.md`, `CLAUDE.md`, `docs/ENGINE.md` |
| `01-architecture.md` | Repository map, 18 crates, dependency graph, source and generated trees, data flow | `Cargo.toml`, `crates/*/Cargo.toml`, `docs/ENGINE.md` |
| `02-skill-and-provider-distribution.md` | One source, 21 providers, placeholders, rule markers, why generated output is committed, install paths | `skill/`, `scripts/build.js`, `scripts/lib/transformers/`, `.gitattributes` |
| `03-rule-engine.md` | Rule registry, pure checks, the `Dom` trait, findings, motion example, rule packs, frozen vectors | `crates/foundation`, `crates/core` |
| `04-engines-and-page-acquisition.md` | Text engine, static HTML parser and cascade, browser and snapshot engine, hit tests, pixels, CSP, native limits | `crates/detect`, `crates/html`, `crates/browser`, `browser-bundle/` |
| `05-context-hook-and-install.md` | Context boot, staleness tiers, doctor, design hook, install and update, pin, signals, concept roll, decision page, critique storage | `crates/context`, `crates/hook`, `crates/skills` |
| `06-live-mode.md` | Live server, injection adapters, wrap, variants, accept, bake, manual edits, Svelte, state and concurrency | `crates/live` |
| `07-comp-fidelity.md` | Comp spec, image metrics, diff verdicts, build-phase gates, approved comp, plan review | `crates/comp`, `crates/comp-verbs`, `crates/context/src/component_review` |
| `08-account-pro-and-operations.md` | OAuth sign-in, credential store, Pro trust chain, telemetry and health uploads, setup report | `crates/account`, `docs/RUNTIME-ENV.md` |
| `09-build-test-release.md` | Build pipeline, WebAssembly bundle, xtask, oracle goldens, call vectors, test suites, CI, releases | `scripts/`, `crates/bundle`, `crates/wasm`, `crates/xtask`, `tests/`, `.github/workflows/` |
| `10-end-to-end-workflows.md` | User journeys: init, audit, critique, live, generate, comp build, install; command-to-binary map; degraded modes | `skill/SKILL.src.md`, `skill/reference/*.md`, the crate entry points |
| `11-production-grade-lessons.md` | Architecture lessons, costs, what to copy, what to avoid, a blueprint for a similar system | the whole tree |

## 6. Canonical facts

Use these numbers. Verify them again if a page depends on one.

| Fact | Value |
|------|-------|
| Rust crates | 18 |
| Rust source lines | 243,478 |
| Rust test lines | 38,070 |
| Registered rules | 62 (31 quality, 31 slop; 16 advisory, 2 error) |
| Command rows | 24 (23 design commands plus the deprecated `craft` alias) |
| Reference files | 44 |
| Skill subagent roles | 4 |
| Provider configurations | 21 |
| Root harness copies | 20 |
| Generated provider footprint | about 51 MB |
| Oracle goldens | 1,372 |
| Frozen call vectors | 16,058, about 5.7 MB |
| Anti-pattern fixture files | 272 |
| Git commits | 2,944 |
| Rust engine commit | `e2ff625b6`, 2026-09-04, 1,676 files changed |
| Design hook timeout | 5 seconds per edit, 30 seconds at Stop |
| Browser snapshot cap | 200 MiB |
| Comp gate thresholds | hero 0.72, responsive 0.65, plate 0.4 |
| Detect exit codes | 0 clean, 1 a target failed, 2 primary findings |

## 7. Abbreviations

Each document must spell out an abbreviation at its first use in that document.
This table is a reference, not a substitute for the expansion.

| Short form | Expansion |
|------------|-----------|
| API | application programming interface |
| CDP | Chrome DevTools Protocol |
| CI | continuous integration |
| CLI | command-line interface |
| CSP | Content Security Policy |
| CSS | Cascading Style Sheets |
| CSSOM | CSS Object Model |
| DOM | Document Object Model |
| HMR | hot module replacement |
| HTML | HyperText Markup Language |
| HTTP | Hypertext Transfer Protocol |
| JSX | JavaScript XML |
| TSX | TypeScript XML |
| JSON | JavaScript Object Notation |
| JSONL | JSON Lines |
| MCP | Model Context Protocol |
| npm | Node Package Manager |
| OAuth | Open Authorization |
| PKCE | Proof Key for Code Exchange |
| PNG | Portable Network Graphics |
| POSIX | Portable Operating System Interface |
| SHA-256 | Secure Hash Algorithm, 256-bit |
| SSE | Server-Sent Events |
| SSIM | Structural Similarity Index Measure |
| TLS | Transport Layer Security |
| UI | user interface |
| URL | Uniform Resource Locator |
| UTF-16 | 16-bit Unicode Transformation Format |
| WASM | WebAssembly |

## 8. Tasks

| Phase | Task | Status |
|-------|------|--------|
| 1 | Create the spec and directory skeleton | DONE |
| 2 | Write the README and documents 00 and 01 | DONE |
| 3 | Write documents 02 and 03 | DONE |
| 4 | Write documents 04 and 05 | DONE |
| 5 | Write documents 06 and 07 | DONE |
| 6 | Write documents 08 and 09 | DONE |
| 7 | Write documents 10 and 11 | DONE |
| 8 | Grandfather review: names, numbers, flows, missing items | DONE |
| 9 | Fresh-reader review: every lost point and thin section | DONE |
| 10 | Fix every reported gap | DONE |
| 11 | Build the HyperText Markup Language (HTML) | DONE |

## 9. Build

```bash
cd /Volumes/Outside/Dev/explorations
python3 src.Impeccable/build.py /Volumes/Outside/Dev/explorations/src.Impeccable
```

The build finds every `markdown/` directory, writes a matching `html/`
directory, and writes an index for the parent and each project.

## 10. Non-claims

The exploration does not run Impeccable, start a browser, or measure a page.
It does not prove that a rule is correct. It reports what the code does. It
does not compare Impeccable with other products. It does not publish packages
or create releases.
