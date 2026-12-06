---
title: Impeccable: the design skill and its Rust engine
---

# Impeccable: the design skill and its Rust engine

This directory explores `/Volumes/OutsideSSD/GitSources/src.aidesign/impeccable`.
Impeccable is a design skill for AI coding agents. The skill is Markdown. The
deterministic work is one Rust binary. The same rules also compile to
WebAssembly for a browser extension, a live page overlay, and the website.

The thesis of this exploration is that Impeccable is a distribution system
around one deterministic rule engine. The product looks like a prompt. Most of
the engineering is in the runtime that measures a page, writes project context,
keeps a browser session warm, and proves that a JavaScript engine was replaced
without changing one observable byte.

## Start here

| Document | What it answers |
|----------|-----------------|
| [README](impeccable/html/README.html) | The thesis and the reading order |
| [Overview](impeccable/html/00-overview.html) | What the product is and the three delivery surfaces |
| [Architecture](impeccable/html/01-architecture.html) | The 18 crates and the dependency direction |
| [Rule engine](impeccable/html/03-rule-engine.html) | How a rule is written and run |
| [Engines](impeccable/html/04-engines-and-page-acquisition.html) | How a page becomes findings |

## The thesis

The repository has three layers:

1. **Policy.** Markdown playbooks tell the model what good design is and what
   to do. The same source becomes 21 harness distributions.
2. **Instrument.** The Rust binary measures what a model cannot measure by
   reading source: computed styles, layout, contrast, pixels, image similarity,
   file state, and session state.
3. **Judgment.** The model reads the findings, verifies them, and edits the
   design. The detector never decides taste.

```mermaid
flowchart LR
    S["Markdown skill<br/>policy"] --> M["Language model<br/>judgment"]
    B["Rust engine<br/>instrument"] --> M
    M --> E["Page or component<br/>source"]
    E --> H["Design hook"]
    H --> B
    B --> M
```

## The set

| Item | Value |
|------|-------|
| Source | `/Volumes/OutsideSSD/GitSources/src.aidesign/impeccable` |
| Revision | `c4cd1924c` |
| License | Apache 2.0 |
| Documents | README plus 12 deep dives |
| Main languages | Rust, JavaScript, Markdown |

## What this set does not claim

The exploration does not run the product, start a browser, or measure a page.
It reads the source at the pinned revision, the tests, the generated artifacts,
and the project documents. It does not compare Impeccable with other products.
Where a limit is real, the exploration names the file that states it.

The full plan, inventory, canonical numbers, and task list are in the
[spec](spec.md).
