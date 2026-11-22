---
title: cook package exploration
source_location: /Users/darkvoid/GitSources/src.aidesign/src.leonnix/cook
repository: Git checkout, local pin b23cac6
explored_at: 2026-11-16
version: not stated
license: MIT
files: 12
documents: 6
languages: Markdown, JavaScript (ECMAScript modules), text
---

# Specification: cook package exploration

## 1. Source

| Property | Value |
|---|---|
| Location | `/Users/darkvoid/GitSources/src.aidesign/src.leonnix/cook` |
| Kind | Git checkout |
| Pin | `b23cac6` (short local commit identifier) |
| Full pin | `b23cac6fd9439dfddcab61b14808e7bf72549b46` |
| Commit date | 2026-10-31 22:48:26 +0100 |
| Commit subject | `Add cook skill: the Cook Loop for reference-matched visual builds` |
| Tracked files | 12, excluding `.git` and `node_modules` |
| Total tracked lines | 866 |
| Licence | MIT (`LICENSE:1`) |
| Stated version | None. No manifest, no version field and no changelog |
| Runtime | Node.js 18 or newer and `ffmpeg` for the one script (`README.md:30`). Every other file is Markdown |

`cook` is an agent skill. It runs long autonomous visual builds that must hold up
next to reference images, screens or videos. The agent asks every open question
once, writes a brief, then loops build, render, compare, critique and fix against
a numeric bar. It sends stills after every round. It does not start the final
render until the user approves the stills.

## 2. Scope

The exploration reads the source at the pinned commit. It explains the state
files, the eight loop steps, the bar and calibration model, the critic protocol,
the rules, the pacing and usage policy, the Stop check, the ship procedure, the
round ledger, the brief template and the one Node.js script.

It does not run the side-by-side script, `ffmpeg`, a render or a critic. It does
not judge the visual quality of any demo. It does not verify the Athenaion
figures against an external record. Where the source states a value, the
exploration quotes the value and the line. Where the source does not state a
value, the exploration says so.

## 3. Document set

| File | Subject |
|---|---|
| `markdown/README.md` | Thesis, map, document table, reading order, non-claims |
| `markdown/00-overview.md` | The problem, the objects, one round from focus to gate |
| `markdown/01-architecture.md` | Instruction layer, one script, state files, trust boundaries |
| `markdown/02-core-mechanism.md` | Intake, brief, bar, calibration, critics, Stop check |
| `markdown/03-workflow-and-quality.md` | Start a run, run rounds, handle feedback, pace, resume, ship |
| `markdown/04-limits-and-comparison.md` | Limits, costs, failure modes, sibling comparison |

Every deep dive has 3,000 to 5,000 words, at least ten byte-exact snippets, at
least two Mermaid diagrams and at least one **Aha:** insight. Every snippet has
a `path:line` header and quotes the source byte for byte. Every document expands
each abbreviation at first use.

## 4. Inventory

| Path | Files | Lines | Role |
|---|---:|---:|---|
| `SKILL.md` | 1 | 132 | The loop, the rules summary, the Stop check and the file table |
| `references/` | 5 | 406 | Intake, target and bar, loop and critics, rules, ship |
| `templates/` | 2 | 119 | Round ledger and user-facing brief |
| `scripts/` | 1 | 75 | Side-by-side comparison image builder |
| `README.md` | 1 | 108 | Install, quick start, loop summary, demos, licence |
| `LICENSE` | 1 | 21 | MIT text |
| `.gitignore` | 1 | 5 | Node.js and local comparison files |

The reference sizes are `loop-and-critics.md` 109 lines, `target-and-bar.md`
104, `intake.md` 67, `rules.md` 67 and `ship.md` 59. `SKILL.md` is the largest
file. No file contains a test, a package manifest or a build step.

## 5. Constants

| Constant | Value | Line |
|---|---|---|
| Run length | 10 to 40 hours or more | `SKILL.md:11` |
| Demo time floor | At least 8 hours | `SKILL.md:70` |
| Small job cap | 1.5 hours | `references/intake.md:22` |
| Usage target | About 20 percent of a 5-hour window per hour, about 99 percent per window, never 100 | `SKILL.md:72` |
| Still bar | A stretch target such as 99.9 percent similarity | `SKILL.md:54` |
| Video bar | Score out of 10. References about 8.5, target 9 or more | `SKILL.md:55` |
| Suggested round length | 30 to 90 minutes | `references/loop-and-critics.md:24` |
| Critic count | At least two, three or more for big builds | `references/loop-and-critics.md:36` |
| Critic disagreement trigger | More than 10 points, or 1.0 on a 10-point scale | `references/loop-and-critics.md:37` |
| Calibration example | Self 90 percent, user 60 to 70 percent, offset about minus 25 | `references/target-and-bar.md:66` |
| Reference count for large builds | 9 to 12 images | `references/target-and-bar.md:11` |
| Motion effect budget | About 20 strong effects plus 50 to 80 small ones | `references/target-and-bar.md:41` |
| Colour check grid | 256 by 144 pixels, 4 by 4 cells | `references/target-and-bar.md:88-96` |
| Side-by-side default | 540 pixel cell height, 16:9 aspect ratio | `scripts/side-by-side.mjs:8` |
| Side-by-side minimum height | 64 pixels, even numbers only | `scripts/side-by-side.mjs:37,48` |
| Frame extraction rate | 10 frames per second, with every frame around cuts | `references/target-and-bar.md:36-37` |
| Contact sheet | 2 frames per second, 480 pixel wide cells, 6 by 5 tile | `references/target-and-bar.md:39` |
| Video delivery | 1080p at 30 frames per second, 30 to 60 seconds | `references/ship.md:20-21` |
| Scene change interval | Every 6 to 7 seconds | `references/ship.md:16` |
| Athenaion totals | 9 references, about 45 hours, 55 subagents, up to 12 in parallel, about 45k lines, about 11M output tokens, about $1.8k to $2.3k | `references/ship.md:41-48` |
| Athenaion render | 4K, about 13 hours of graphics processing unit time on an integrated Radeon 780M | `references/ship.md:7`, `references/ship.md:48` |
| Encoder settings | `libx264`, `yuv420p`, constant rate factor 16, Advanced Audio Coding at 320 kilobits per second, `+faststart` | `references/ship.md:10` |

The source states each number in prose. No file computes a value at run time.
The script is the only executable file.

## 6. Research questions

| # | Question |
|---|---|
| 1 | How does one intake message let an agent run for days without asking again? |
| 2 | How does a reference image become a shot, a bar and a repeatable render preset? |
| 3 | Why does the skill use fresh-context critics, and how does calibration stop self-rating bias? |
| 4 | What exact conditions must hold before the agent may stop or start the final render? |
| 5 | How do the ledger and the brief carry a run across a context reset? |
| 6 | What does the one script do, and why is it the only code in the skill? |
| 7 | What does the skill state about limits, copying, privacy and unmeasured claims? |

## 7. Constraints

- Aerospace and Defence Simplified Technical English (ASD-STE100) applies to every sentence.
- The source is read-only. No file in the source tree is changed.
- No network access. No dependency is installed. No render, encode or critic run occurs.
- One package is in flight. Two subagents work on this package: one writer and one fresh reader.
- A fresh-reader review runs before the package is done. The writer fixes every reported gap that
  the source supports.

## 8. Task table

| # | Task | State |
|---|---|---|
| 1 | Write `spec.md` | DONE |
| 2 | Write the six documents | TODO |
| 3 | Validate snippets against the source | TODO |
| 4 | Validate Simplified Technical English | TODO |
| 5 | Validate links | TODO |
| 6 | Fresh-reader review and repair | TODO |
| 7 | Build HyperText Markup Language (HTML) | TODO |
| 8 | Update the container index and spec | TODO |
| 9 | Commit and push | TODO |

## 9. Resume point

Read the task table. The first `TODO` row is the next action. A task is complete only when its
check passes and the result is recorded in the verification table.

## 10. Verification record

| Check | Result |
|---|---|
| Documents | Pending |
| Snippets | Pending |
| Diagrams and insights | Pending |
| Simplified Technical English | Pending |
| Links | Pending |
| Fresh-reader review | Pending |
| Build | Pending |
| Commit | Pending |
