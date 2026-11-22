# Workflow and quality: start, run, resume, ship

This chapter takes the operator view. A person and an agent use the same files, but they do different work. The person supplies the references, the bar, the time and the feedback. The agent runs the loop, keeps the ledger and sends stills. The harness supplies the session, the tools and the usage limit.

Quality in `cook` is procedural. The skill does not certify that a frame looks good. It certifies that the agent reached the bar, the time floor, the user approval and the final file check. Those four facts are visible in the ledger and in the final file. This chapter shows how a run moves through them.

## Start or resume

The skill decides the state from one file. If `cook/BRIEF.md` exists and the run is not shipped, the agent is resuming. If `cook/` holds a shipped run, the agent archives it and starts at step 1. If there is no `cook/` folder, the agent starts at step 1 (`SKILL.md:26-31`).

```text
# SKILL.md:26-31
## Start or resume

- `cook/BRIEF.md` exists and the run is not shipped: you are resuming. Read BRIEF, SHOTS and the last two ROUNDS entries, then start the next round (step 6). Do not re-ask, restart or rebuild what works.
- After every context compaction, do the same before your next action.
- `cook/` holds a shipped run: move it to `cook-archive/<date>/` and start at step 1.
- No `cook/` folder: start at step 1.
```

The resume rule has three parts. Read the brief, the shot list and the last two ledger entries. Start at the next round. Do not re-ask, restart or rebuild what works. The same rule applies after every compaction, before the next action (`SKILL.md:29`). A compaction is a lossy replacement of old conversation text with a summary. The rule makes the files the source of truth, not the model's memory.

The read order is small but sufficient. The brief holds the target, bar, rules, time, deliverable and permissions. The shot list holds the camera and the take-from notes. The last two ledger entries hold the recent focus, the changes, the scores, the measured results, the open feedback and the next focus. The ledger header adds the calibration offset, the gate state and the best round (`templates/ROUNDS.md:5-11`).

```mermaid
flowchart TD
  New["New run"] --> Running["Running"]
  Running -->|"round finished"| Running
  Running -->|"context compaction"| Compacted["Compacted context"]
  Compacted -->|"read BRIEF SHOTS ROUNDS"| Running
  Running -->|"Stop check true"| Shipped["Shipped"]
  Shipped -->|"move to cook archive"| Archive["Archive"]
  Archive -->|"next run"| New
```

**Aha:** The run state is a file, not a memory. The presence of `cook/BRIEF.md` is the state bit that separates a new run from a resume. That choice makes recovery independent of the model, the session and the time since the last action. A cloud agent and a local agent can take over the same run because they read the same three files.

## The harness before round 1

The harness is the fixed set of tools that makes every round cheap to check. The agent builds it once, before round 1, and reuses it every round (`references/loop-and-critics.md:5-10`).

```text
# references/loop-and-critics.md:5-10
Build these once so every round is cheap to check:
- a camera preset per shot from `cook/SHOTS.md`
- a still renderer that writes `cook/stills/rNN/S01.png` and so on, using the offline quality path
- a side-by-side script: reference left, render right, same height
- the color check from `target-and-bar.md`
- for video: a contact sheet renderer and a short clip renderer
```

The camera preset repeats the shot framing. The still renderer writes one file per shot into the round folder, such as `cook/stills/r01/S01.png`. It uses the offline quality path, so the still is not a low-quality preview (`references/loop-and-critics.md:7`). The side-by-side script puts the reference on the left and the render on the right at the same height (`references/loop-and-critics.md:8`). The colour check is the Python script from `references/target-and-bar.md`. The video path adds a contact sheet renderer and a short clip renderer.

```mermaid
flowchart LR
  A["Build camera presets"] --> B["Build still renderer"]
  B --> C["Build side by side command"]
  C --> D["Add color check"]
  D --> E["Add video sheet and clip renderers"]
  E --> F["Reuse every round"]
```

The exact side-by-side command is in the main file. The agent uses the skill's script, not a project-local copy. The command takes an output path and pairs of reference and render paths (`SKILL.md:77`). The script needs Node.js 18 or newer and `ffmpeg` on the executable search path (`README.md:30`).

The harness is a cost control. A round can reuse the same camera, renderer, comparison command and colour check. The agent spends its time on the visual change, not on rebuilding the measurement. If the harness changes between rounds, the comparison changes too, and the critic scores are no longer comparable. The skill does not say how to version the harness. It only says to build it once and reuse it.

## Focus selection order

Each round starts with one focus. The order is fixed.

```text
# references/loop-and-critics.md:14-20
In this order:
1. Open items in the user feedback inbox.
2. Any shot with a dimension far below the bar.
3. The dimension with the largest total gap across all shots.
4. Far distance and detail density, which are easy to forget.

Depth over breadth. Keep refining the same shot, scene or house until it looks exceptional before expanding. A small exceptional level beats a large mediocre one. Once all parts exist, the remaining time goes into refinement and polish, not into stopping.
```

The user's open items come first. The user may have seen something that no critic caught. A shot with a dimension far below the bar comes second. The dimension with the largest total gap across all shots comes third. Far distance and detail density come last, because they are easy to forget but still matter.

The rule after the list is depth over breadth. The agent keeps refining the same shot, scene or house until it looks exceptional. A small exceptional level beats a large mediocre level. When all parts exist, the remaining time goes into refinement, not into stopping (`references/loop-and-critics.md:20`).

A big focus can be split the `unlazy` way. The source calls this the Depth Tree: subtasks, then their subtasks, and every leaf gets the effort that the whole task would normally get. The step is optional (`references/loop-and-critics.md:22`). The source suggests a round length of 30 to 90 minutes. A round must be long enough for a real change and short enough that the user sees progress on check-in (`references/loop-and-critics.md:24`).

**Aha:** The focus order is a priority queue with a deliberate rank. Human words outrank critic numbers. A catastrophic local score outranks a broad statistic. The last item is the category that statistics usually miss. The order prevents the agent from optimizing the average while the user is asking for one specific fix.

## Parallel builders and critics

The skill uses subagents for two jobs. Builders work on independent parts, such as separate scenes, terrain, trees, water, sky and shaders. Critics rate the work. The Athenaion run used 55 subagents, with up to 12 in parallel (`references/loop-and-critics.md:28`).

```text
# references/loop-and-critics.md:28-30
- Use them for independent parts (separate scenes, terrain, trees, water, sky, shaders) and for critics. The Athenaion run used 55 subagents, up to 12 in parallel.
- Give each builder the brief, the shots it owns, the files it may change and its done condition. You stay the owner: you integrate, decide and keep the ledger.
- Big builds can use roles: owner, performance monitor, tester, independent reviewer, and an inbox file for user feedback. The reviewer only rates work it did not build.
```

Each builder gets four things: the brief, the shots it owns, the files it may change and its done condition. The main agent stays the owner. It integrates the work, makes the decisions and keeps the ledger (`references/loop-and-critics.md:29`). A big build can add roles: owner, performance monitor, tester, independent reviewer and an inbox file. The reviewer only rates work that it did not build (`references/loop-and-critics.md:30`).

The source does not give a merge protocol for parallel builders. It does not say how to resolve two builders that edit the same file, or how to order their commits. It says the owner integrates. That is the only stated control. A real run must add its own file ownership rules if the builders share a codebase.

A subagent is a separate agent instance with its own context. The builder sees the brief and its own shots, not the full conversation. The critic sees only the images and the rubric. The separation is what makes parallel work possible without giving every worker the whole history.

**Aha:** The design makes builders parallel but keeps the ledger single-writer. The owner is the only actor that writes the round entry. Builders can work at once, and critics can rate at once, but the integration and the record stay in one place. That choice avoids a concurrent-write problem in the file that carries the run.

## User feedback inbox

The user feedback inbox is a section in `cook/ROUNDS.md`. It holds the user's exact words. The agent handles those items before critic items (`references/loop-and-critics.md:69`). The ledger template gives the shape.

```text
# templates/ROUNDS.md:18-21
## User feedback inbox

Exact words. Close an item only when a still or clip proves it.
- [time] "[quote]" | round [N] | [open / done, proof: path]
```

The inbox rule turns feedback into a testable item. An item closes only when a still or a clip proves the fix (`templates/ROUNDS.md:20`). The proof is a path, not a claim. That rule stops the agent from marking an item done because it made a change. The change must be visible in an artifact.

Good feedback has a target. The source lists four kinds: a colour, a place, a timecode and a distance (`references/loop-and-critics.md:70`). A colour example is "the sky way bluer, the grass greener and sometimes slightly yellow". A place example is a marked screenshot. A timecode example is "seconds 18 to 38". A distance example is "the trees in the distance look undetailed in half-wide shots". The agent turns each one into a checklist item and closes it with proof.

If the user says something is off but cannot name it, the agent describes in plain words how it built that part. That gives the user words to point at the dislike (`references/loop-and-critics.md:71`). The most common feedback on 3D builds is "too grey". The agent runs the colour check every round so the user does not have to say it (`references/loop-and-critics.md:72`). A user estimate, such as "you are at 60 to 70 percent", updates the calibration offset (`references/loop-and-critics.md:73`).

```mermaid
flowchart TD
  F["User words"] --> I["Inbox entry with exact quote"]
  I --> C["Checklist item with target"]
  C --> N["Next round focus"]
  N --> P["Still or clip proof"]
  P --> D{"Proof closes item"}
  D -->|"yes"| X["Closed with path"]
  D -->|"no"| N
```

**Aha:** The inbox closes an item only with an artifact path. That turns the user's complaint into a small acceptance test. The agent cannot close the item with an intention or a summary. The proof requirement is the same idea as the Stop check, applied at the scale of one complaint.

## Progress note

After every round, the agent sends a progress note. It sends the note without pausing (`references/loop-and-critics.md:77`). The note has a fixed example.

```text
# references/loop-and-critics.md:80-84
Round 7, 11.5h in (floor 8h). Stills: cook/stills/r07/  Side by side: cook/compare/r07/
Changed: far forest rebuilt with three tree species and per-instance color variation.
Scores (critic median, calibrated): composition 91, light 88, color 84, materials 86, detail 79.
Measured: S03 saturation delta -0.06, greyer than the reference.
Next: color in S03 and S05, then far-distance detail.
```

The note has five parts. The first line states the round, the elapsed time against the floor, and the still and comparison paths. The second line states what changed. The third line states the critic median after calibration, per dimension. The fourth line states one measured result with its meaning. The fifth line states the next focus.

The note is evidence, not a stop. The agent sends it with whatever the harness offers: a file-sending tool, inline images, or file paths in a message. Then it keeps working in the same turn (`references/loop-and-critics.md:87`). The user can read the note later. The run does not wait.

The note also binds the user to the evidence. The user sees the stills, the scores and the measured result together. A user who disagrees can point at a specific shot or dimension. That is more useful than a general "not good enough".

## Pacing and usage windows

The skill paces two resources: time and usage. A usage window is the period that a plan allows before a limit resets. The source uses a 5-hour window as its example (`SKILL.md:72`). The start time is in the brief. The agent reads the clock at the start and the end of each round (`references/loop-and-critics.md:92`).

```text
# references/loop-and-critics.md:91-101
Time:
- The start time is in BRIEF.md. Read the clock at the start and end of each round.
- With a floor: if the bar looks met before the floor, it was read too low. Look harder: full-size crops, far distance, color per region, the weakest shot.
- With a cap: plan rounds to end before the cap, with time left for the last log and progress note.

Usage limits:
- If you can read usage (a status command, a usage tool, or numbers the user gave you), check it at every round boundary.
- Aim for about 20% of a 5h window per hour and about 99% of the window in total, never 100%. Do not burn everything in 2 hours and then wait 3.
- Ahead of pace: fewer parallel subagents, more planning, critique and small fixes.
- Behind pace: more parallel subagents on independent parts.
- Near the end of a window: finish the current step and write the ledger, so a hard stop never lands in the middle of a change.
```

The time rule has two branches. With a floor, a bar that looks met before the floor means the bar was read too low. The agent looks harder at full-size crops, far distance, colour per region and the weakest shot (`references/loop-and-critics.md:93`). With a cap, the agent plans rounds to end before the cap and leaves time for the last log and progress note (`references/loop-and-critics.md:94`).

The usage rule has a target pace: about 20 percent of a 5-hour window per hour, about 99 percent per window, and never 100 percent. The agent must not burn everything in 2 hours and then wait 3 (`references/loop-and-critics.md:98`). If the agent can read usage, it checks at every round boundary (`references/loop-and-critics.md:97`).

The correction changes parallelism, not the bar. Ahead of pace, the agent uses fewer parallel subagents, more planning, critique and small fixes. Behind pace, it uses more parallel subagents on independent parts (`references/loop-and-critics.md:99-100`). Near the end of a window, it finishes the current step and writes the ledger, so a hard stop never lands in the middle of a change (`references/loop-and-critics.md:101`).

```mermaid
flowchart LR
  A["Read clock and usage"] --> B{"Ahead of pace"}
  B -->|"yes"| C["Fewer subagents and more planning"]
  B -->|"no"| D{"Behind pace"}
  D -->|"yes"| E["More subagents on independent parts"]
  D -->|"no"| F["Keep the current pace"]
  C --> G["Next round boundary"]
  E --> G
  F --> G
```

**Aha:** Pacing is a control loop with two error signals. The agent measures elapsed time and used budget, then changes the number of parallel workers. It does not lower the bar to fit the budget. The bar is a quality control. The parallelism is the throttle. Separating the two prevents a budget problem from becoming a quality excuse.

## Context-reset recovery

A context reset can happen at any time. The harness compacts the conversation, a new session starts, or another model takes over. The recovery rule is the same as the resume rule. Read the brief, the shot list and the last two ledger entries. Start at the next round. Do not re-ask, restart or rebuild what works (`SKILL.md:28-29`).

The ledger is written for a stranger. The source says that the agent after a compaction, a cloud agent or another model must be able to continue from `BRIEF.md`, `SHOTS.md` and `ROUNDS.md` alone. Entries must be written so a stranger could act on them (`references/loop-and-critics.md:105`).

```text
# references/loop-and-critics.md:105-107
- The ledger is the handoff. You after a compaction, a cloud agent or another model must be able to continue from BRIEF.md, SHOTS.md and ROUNDS.md alone. Write entries a stranger could act on.
- If the project uses git, commit locally at the end of every round, and keep "Best so far" in the ledger pointing at the best round.
- If a round lowers a score, fix it or go back to the best round before moving on, and log why.
```

The recovery reads four kinds of fact. It reads the fixed facts from the brief: target, bar, rules, time and permissions. It reads the fixed facts from the shot list: camera, aspect and take-from notes. It reads the current facts from the ledger header: calibration, gate state and best round. It reads the recent history from the last two round entries: changes, scores, measured results, open feedback and next focus. The source states the file order. It does not give a longer checklist.

If the agent finds an open feedback item, that item becomes the focus. If the agent finds a gate approval, it can proceed toward ship. If the agent finds no approval, it must not start the final render (`SKILL.md:96`). The files carry the permission state, so a new agent does not need to ask the user again.

## Git commits and best-so-far

If the project uses git, the agent commits locally at the end of every round. It keeps "Best so far" in the ledger pointing at the best round (`references/loop-and-critics.md:106`). If a round lowers a score, the agent fixes it or goes back to the best round before moving on. It logs why (`references/loop-and-critics.md:107`).

The commit is a restore point. The ledger pointer is the decision record. The pointer names the round and the artifact path, and optionally a commit or snapshot (`templates/ROUNDS.md:11`). A later agent can compare a new round with the best round, or return to it if the new direction fails.

The skill does not give a commit message format, a branch strategy or a push rule for the working repository. It says commit locally. A push or a publish needs the brief's permission (`SKILL.md:100`). The source therefore separates the local history from the public release.

**Aha:** "Best so far" makes the ledger a decision record, not only a log. A score that goes down is not just a number. It is a signal to fix the regression or to restore the best round. The pointer gives the agent a safe fallback and gives the user a fair basis for comparison.

## The ship procedure

The ship step starts only after the user approves the stills in chat. Without that approval, the agent does not start (`references/ship.md:5`). The pre-render checks are exact.

```text
# references/ship.md:3-10
## Before the final render

- The user approved the stills in chat. Without that, do not start.
- Test the pipeline at final settings on 3 to 5 seconds: frames correct, timing right, audio in sync, the file plays.
- Measure seconds per frame and estimate the full render. Put the estimate in the progress note. Final renders on a laptop take hours: the Athenaion 4K render took about 13h of GPU time on an integrated GPU.
- Write frames to disk and skip existing frames on restart, so a crash or a usage stop does not cost the whole render.
- Encode at the end and mux the audio, for example:
  `ffmpeg -framerate 30 -i frames/%05d.png -i music.wav -c:v libx264 -pix_fmt yuv420p -crf 16 -c:a aac -b:a 320k -shortest -movflags +faststart final.mp4`
```

The first check is approval. The second is a short test at final settings: 3 to 5 seconds, with correct frames, timing, audio sync and playback. The third is a render-time estimate from measured seconds per frame. The fourth is a restartable frame writer that skips existing frames. The fifth is the encode and audio mux at the end.

The encode command is an example. It uses the `libx264` video encoder, the `yuv420p` pixel format and a Constant Rate Factor (CRF) of 16. It uses Advanced Audio Coding (AAC) at 320 kilobits per second, the shortest stream length and the `+faststart` flag. The source presents it as an example (`references/ship.md:9`). It does not claim that these settings are best for every case.

The video specification for X, the social platform, has its own rules. The first frame is the thumbnail and must be impressive on its own. The first 1.5 seconds are the cover image. The best scene comes first. A new place appears every 6 to 7 seconds. The camera moves are slow and cinematic. There is no text on screen. The music is licensed, free and credited. The length is 30 to 60 seconds. 1080p at 30 frames per second is enough (`references/ship.md:14-21`).

The final file check uses `ffprobe`. The agent checks resolution, frames per second, duration and the presence of an audio stream. It exports the first frame and looks at it. It makes a contact sheet of the final video and sends it with the file path (`references/ship.md:23-29`).

```mermaid
flowchart TD
  A["User approves stills"] --> B["Test 3 to 5 seconds at final settings"]
  B --> C["Measure seconds per frame"]
  C --> D["Render frames and skip existing"]
  D --> E["Encode and mux audio"]
  E --> F["Probe final file"]
  F --> G{"Resolution fps duration audio"}
  G -->|"pass"| H["Send file and contact sheet"]
  G -->|"fail"| D
  H --> I["Prepare or publish repo if allowed"]
```

The public repository path is conditional. The agent pushes only if the brief allows it. Otherwise it prepares everything locally and says it is ready (`references/ship.md:33`). A public repository needs a README with a hero image or GIF, a reference versus render comparison, how to run and how to render (`references/ship.md:34`). It needs `docs/PROMPT.md` with the user's real prompt, merged from all their messages and cleaned up, not rewritten. It needs the model, its settings and the number of references (`references/ship.md:35`). It needs credits for music, sound, external assets and libraries (`references/ship.md:36`). It needs honest numbers, with estimates marked as estimates (`references/ship.md:37`).

The source gives the Athenaion numbers as an example of honest reporting. The example lists 9 AI-generated reference images, about 45 hours, and 55 subagents with up to 12 in parallel. It also lists about 45k lines of JavaScript, about 11M output tokens and about $1.8k to $2.3k Application Programming Interface (API) equivalent cost on a Max plan. It ends with a 4K render on an integrated AMD Radeon 780M (`references/ship.md:41-48`). These are self-reported in the source. This exploration repeats them as source claims and does not verify them.

The reference rule is strict. Publish only references that the user made or owns, such as their own generated images. Never publish or name third-party clips or screens. Publish `cook/` only if the user wants it, and never with third-party references (`references/ship.md:38-39`).

The privacy scan comes before anything goes public. The agent searches the repository, `docs/PROMPT.md` and the README for API keys, tokens, `.env` files, private keys, personal paths, emails and private names. The source gives a `git grep` pattern for common key strings (`references/ship.md:52-53`).

```text
# references/ship.md:52-55
- Search the repo, `docs/PROMPT.md` and the README for API keys, tokens, `.env` files, private keys, personal paths, emails and private names:
  `git grep -nIE "(sk-[A-Za-z0-9]|api[_-]?key|secret|token|BEGIN [A-Z ]*PRIVATE KEY)"`
- Prompts are the riskiest file. Real prompts sometimes contain a key pasted in plain text. Remove it and tell the user to rotate it.
- Check that `.gitignore` covers `.env`, render caches and large frame folders.
```

Prompts are the riskiest file, because a real prompt can contain a key pasted in plain text. The agent removes the key and tells the user to rotate it (`references/ship.md:54`). It also checks that `.gitignore` covers `.env`, render caches and large frame folders (`references/ship.md:55`).

The post is the user's action. If the user asks, the agent drafts it. The draft states what the work is, that it is 100 percent code, the model and the time it took, and a link to the repository (`references/ship.md:59`).

## What the ship checks and what it does not

The ship procedure checks the container. It checks resolution, frames per second, duration and the audio stream. It checks the first frame by eye. It checks that the file plays. It does not check that the content matches the references. That check happened in the rounds, through the critics and the user.

The user can approve a file that is below the bar. The skill cannot prevent that. If the user is absent, the gate stays closed, and the agent must not start the final render (`SKILL.md:96`). The agent keeps refining and tests the render pipeline on a few short frames. If a cap or a usage stop arrives, the agent finishes the round, logs it and reports plainly what is still below the bar (`SKILL.md:109`).

The workflow therefore produces evidence, not a guarantee. The evidence is the ledger, the stills, the comparison images, the critic scores, the measured numbers, the approval and the probed file. A reader can audit that evidence. A reader cannot conclude from it that the work is beautiful.

**Aha:** The ship procedure checks the container, and the loop checks the content. The two checks use different authorities. A command can prove the resolution and the audio stream. Only a critic or a user can judge the frame. The skill keeps those checks separate so a technical pass cannot be mistaken for a visual pass.

The next chapter states the limits of this evidence and compares `cook` with the sibling skill `unlazy` and with generic agent loops.
