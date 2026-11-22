# cook: a target, a bar and a clock for long visual builds

`cook` is an agent skill for visual work that must hold up next to reference images, screens or videos. The work can be a three-dimensional (3D) world, a code-rendered film, a launch video, a game or a polished user interface (UI). The source README calls these "ambitious visual builds" (`README.md:7`). The skill is a folder of Markdown (a plain text markup format) instructions. It has one small JavaScript script. It is not a program that draws images.

The thesis of this exploration is simple. `cook` does not make a model a better artist. It changes who is allowed to say that the work is done, and what evidence that person needs. The skill fixes the target before work starts. It sets a numeric bar per visual dimension. It sends the work to critics with no history. It holds the expensive final render until the user approves the stills. It writes every decision and every score into a ledger. The rest of the design follows from those choices.

## What the skill is

A skill is a directory of instructions that an agent loads when a task matches. An agent is a model-driven worker that can read files, run commands and produce artifacts. A subagent is a separate agent instance. The harness is the host program that starts sessions, supplies tools and enforces usage limits. A context is the working memory of one agent conversation. Compaction is the lossy summary that the harness writes when that memory fills.

`cook` gives the agent a sequence of eight steps (`SKILL.md:35-100`). The steps are Intake, Target, Bar, Rules, Time, Loop, Gate and Ship. The agent asks every open question once, with a default for each. It then writes three state files at the project root (`SKILL.md:14-24`). `cook/BRIEF.md` holds the target, bar, rules, time, deliverable and permissions. `cook/SHOTS.md` holds one framed view per reference. `cook/ROUNDS.md` holds the round ledger. After intake, the skill says the agent must not ask another question (`SKILL.md:41`). The user may be asleep.

The loop is a long one. The skill says it is made for runs of 10 to 40 hours or more (`SKILL.md:10`). A round is one pass of the loop. The agent chooses a focus, fixes it, renders stills, compares, measures, scores with critics, logs, sends the stills to the user, and runs the Stop check. The skill suggests a round length of 30 to 90 minutes (`references/loop-and-critics.md:24`).

The core answer is a contract, not a technique. The reference is the floor, not inspiration (`references/target-and-bar.md:5`). The bar is deliberately above easy reach: a stretch target such as 99.9 percent similarity for stills, or 9 out of 10 for video (`SKILL.md:54`). The critic is a fresh-context subagent that sees only the side-by-side images and the rubric (`references/loop-and-critics.md:34`). The user gate comes before the final render (`SKILL.md:96`). The ledger carries the run across context resets and model changes.

## The map

```mermaid
flowchart LR
  A["One intake with defaults"] --> B["BRIEF and SHOTS state files"]
  B --> C["Round build and render"]
  C --> D["Side by side and measurements"]
  D --> E["Fresh context critics"]
  E --> F["Ledger entry and stills sent"]
  F --> G{"User approves stills"}
  G -->|"no"| C
  G -->|"yes"| H["Final render and file check"]
```

The left side is authoring and setup. The middle is the repeated loop. The right side is the human gate and the expensive export. The state files sit between every part, so a new agent can resume from files alone (`SKILL.md:16`).

The ledger is the memory that survives compaction. Compaction replaces older conversation text with a summary, so details drop out. The skill instructs the agent to read `BRIEF.md`, `SHOTS.md` and the last two ledger entries after every compaction (`SKILL.md:29`). It also instructs the agent to write ledger entries that a stranger could act on (`references/loop-and-critics.md:105`). A cloud agent, another model or the same agent in a new session can continue the run from those files. The exploration calls this the file-based handoff.

The ledger also separates two kinds of number. A measured number comes from a command in the current round. An eyeballed number comes from a person or a model. The skill requires a label on every number (`references/target-and-bar.md:72`). This rule stops an opinion from becoming a metric by repetition. A critic score is eyeballed even when two critics agree. A colour delta is measured because a script printed it.

## One round from focus to gate

A round starts with a focus choice, in a fixed order. The agent opens the user feedback inbox first. If the inbox is empty, it takes the weakest dimension in the weakest shot. If that is not clear, it takes the dimension with the largest total gap across all shots. It then checks far distance and detail density, because those are easy to forget (`references/loop-and-critics.md:12-20`). The agent fixes that one area in depth. It does not expand to new areas while the current area is mediocre.

The agent then renders stills from the fixed camera presets. Each still uses the same framing and aspect ratio as its reference. For motion, it renders contact sheets and short clips (`SKILL.md:82`). It builds a side-by-side image with the reference on the left and the render on the right. It measures what a command can measure: colour per region, frame time, seconds per rendered frame (`SKILL.md:84`). It sends the side-by-side images to critics with no history. Each critic gives a score per dimension and lists the three biggest gaps. The agent takes the median. It applies the calibration offset. It writes the round into `cook/ROUNDS.md`. It sends the stills to the user with a short progress note. Then it runs the Stop check (`SKILL.md:79-88`).

The gate is the user approval of the stills. The agent sends stills after every round and does not pause to wait (`SKILL.md:94`). User feedback outranks critic priorities. The agent logs the user's exact words and addresses them in the next round (`SKILL.md:95`). The skill states the final render rule in one clear sentence.

```text
# SKILL.md:96-96
- Never start the final render, or any other long and costly export, before the user approves the stills in chat. While you wait, keep refining and test the render pipeline on a few short frames.
```

That placement matters. A render can take hours. The Athenaion 4K render took about 13 hours of graphics processing unit (GPU) time on an integrated GPU (`references/ship.md:7`). The gate puts the user's decision before that cost, not before every small step.

## Why the bar is deliberately hard

The skill does not expect 99.9 percent to be reachable. It says so directly.

```text
# references/target-and-bar.md:61-61
99.9% is probably not reachable. That is the point: the number tells the model the job is not done when it first works. For video, state what the references score (about 8.5/10) and set the target above it (9/10 or more). Use one number per dimension, not one overall number, so the weakest dimension cannot hide behind the others.
```

The number is a stopping discipline, not a promise about similarity. It pushes the agent past the first result that looks acceptable. The per-dimension rule prevents a strong composition from hiding weak colour. The skill also states that a similarity percentage is eyeballed unless a command computed it (`references/target-and-bar.md:72`). The exploration treats this as a limit, not as a hidden guarantee.

The second discipline is calibration. Models rate their own work too high, and critics share part of that bias (`references/target-and-bar.md:65`). The user's estimate is the truth. If the agent says 90 percent and the user says 60 to 70 percent, the agent logs an offset of about minus 25 and subtracts it from critic medians (`references/target-and-bar.md:66`). The ledger records raw and calibrated numbers (`references/loop-and-critics.md:38`).

## The three stop conditions

The Stop check has three parts (`SKILL.md:104-107`).

```text
# SKILL.md:104-107
Stop only when all of these are true:
- Every dimension in every shot meets the bar, by critic median after calibration.
- The time floor is reached (capped jobs have no floor).
- The user approved the stills, and the final deliverable is rendered and its file checked.
```

The first condition makes the critics and the calibration part of completion. The second condition prevents a fast stop. The third condition joins the human gate to the final file check. If the bar looks met before the time floor, the skill says the bar was read too low (`SKILL.md:109`). If a hard cap or a usage stop arrives first, the agent finishes the round, logs it and reports plainly what is still below the bar (`SKILL.md:109`).

## What the skill contains

The source has twelve files and 866 lines. Five files are references that the agent opens by step. Two files are templates. One file is the script.

```text
# SKILL.md:10-10
This skill runs the Cook Loop: one intake, then a long autonomous loop of build, render, compare, critique and fix until the work holds up next to the references. It is made for runs of 10 to 40 hours or more. The references carry the look. The brief sets the bar, the rules and the time.
```

The instruction layer stays short. The main file points to a deeper file only when a step needs it (`SKILL.md:121-132`). This pattern is progressive disclosure: load the small map first, then load the detailed page for the current step.

## The six documents

| File | Question it answers | Main objects |
|---|---|---|
| [`README.md`](README.md) | What is the thesis, and how should I read the set? | Problem, answer, map, reading order, non-claims |
| [`00-overview.md`](00-overview.md) | What problems and objects come first? | Brief, target, shot, bar, round, critic, gate, ledger |
| [`01-architecture.md`](01-architecture.md) | How is the skill built? | Instruction layer, references, templates, script, state files, trust boundaries |
| [`02-core-mechanism.md`](02-core-mechanism.md) | How does one round work? | Intake, brief, shot list, bar, calibration, critics, colour check, filter graph, Stop check |
| [`03-workflow-and-quality.md`](03-workflow-and-quality.md) | How does a person or agent use it? | Start, harness, focus, feedback, pacing, resume, ship, privacy scan |
| [`04-limits-and-comparison.md`](04-limits-and-comparison.md) | What can it not prove, and how does it compare? | Measurement limits, bias, copying, cost, failure modes, `unlazy`, change assessment |

## Reading order

A new reader should start with this page, then read [`00-overview.md`](00-overview.md). The overview defines the objects and shows the eight steps. Then read [`02-core-mechanism.md`](02-core-mechanism.md) for the exact formulas, defaults and prompts. Read [`01-architecture.md`](01-architecture.md) when the question is where each fact lives. Read [`03-workflow-and-quality.md`](03-workflow-and-quality.md) when the question is how to run or resume a build. Read [`04-limits-and-comparison.md`](04-limits-and-comparison.md) last, because it qualifies every earlier claim.

A skill author should read [`00-overview.md`](00-overview.md), then [`02-core-mechanism.md`](02-core-mechanism.md), then [`03-workflow-and-quality.md`](03-workflow-and-quality.md). The mechanism file gives the exact critic and calibration rules. The workflow file gives the pacing and resume rules. The author should then read [`04-limits-and-comparison.md`](04-limits-and-comparison.md) before writing a skill description that promises measured quality.

A maintainer or reviewer should read [`01-architecture.md`](01-architecture.md) first, then [`02-core-mechanism.md`](02-core-mechanism.md), then [`04-limits-and-comparison.md`](04-limits-and-comparison.md). The architecture file shows the file boundaries and the only executable path. The mechanism file shows the invariants that a change can break. The limits file lists the change assessment for each reference, template and script.

## Non-claims

This exploration is a static reading of the source at commit `b23cac6`. It did not run the side-by-side script, `ffmpeg`, a render, a critic, or an agent loop. It did not verify the Athenaion figures against an external record. The source states those figures about itself, and this exploration repeats them as source claims.

The exploration does not claim that the skill produces good visual work. It does not claim that 99.9 percent similarity is reachable or measured. It does not claim that fresh-context critics remove model bias. It does not claim that the time floor guarantees quality. It does not claim that the skill's rules are enforced by code. Only one file in the skill executes, and it builds a comparison image.

The source does not state a version number, a test suite, a measured evaluation, or a controlled comparison (`spec.md` records the checkout facts; the source has no manifest). Where the source does not state a value, this exploration says so.
