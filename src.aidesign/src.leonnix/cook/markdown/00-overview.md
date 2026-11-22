# Overview: the problem, the objects, and one round

`cook` is a skill for long visual builds that must match references. A skill is a folder of instructions that an agent loads when a task matches. An agent is a model-driven worker that can read files, run commands and write artifacts. A subagent is a separate agent instance with its own context. A context is the working memory of one conversation. Compaction is the lossy summary that a host program writes when that memory fills. The host program is the harness. It starts sessions, supplies tools and enforces usage limits.

The source is a Git checkout at commit `b23cac6`. It has twelve tracked files and 866 tracked lines. It uses the Massachusetts Institute of Technology (MIT) licence (`LICENSE:1`). It has no package manifest, no version field, no test suite and no build step. One file executes: a 75-line JavaScript script that builds comparison images. Every other file is Markdown or text. This fact matters for every claim in this document. The skill is mostly instruction, not enforcement.

The thesis of the design is that a long visual build fails for reasons that are not artistic. Three of those reasons come first.

## Problem one: the build outlives the context

The skill is made for runs of 10 to 40 hours or more (`SKILL.md:10`). One agent conversation cannot hold that much work. The harness compacts the context when it fills. Compaction removes detail and keeps a summary. The agent then continues with a weaker memory of the target, the rules and the last decisions. The build can drift.

```text
# SKILL.md:10-10
This skill runs the Cook Loop: one intake, then a long autonomous loop of build, render, compare, critique and fix until the work holds up next to the references. It is made for runs of 10 to 40 hours or more. The references carry the look. The brief sets the bar, the rules and the time.
```

The skill answers with files. All run state lives in `cook/` at the project root. The skill calls those files "your memory across context resets and the handoff to any other agent" (`SKILL.md:16`). A reset is any new context: after compaction, after a new session, or on another model. The files carry the target, the shot list and the ledger. The agent does not need the old conversation.

```text
# SKILL.md:16-16
All run state lives in `cook/` at the project root. These files are your memory across context resets and the handoff to any other agent.
```

The design assumes that the agent will forget. It does not assume that the agent will remember. That assumption drives the file layout and the ledger rules in the later documents.

## Problem two: the model grades its own work too high

The skill states the problem in one line: "Models rate themselves too high" (`SKILL.md:55`). A model that built a frame is a poor judge of that frame. It knows what it intended. It sees the parts it worked on. It does not see the frame as a new viewer sees it.

```text
# SKILL.md:55-55
- Models rate themselves too high. When the user gives an estimate, log the gap as the calibration offset and apply it to every later score.
```

The skill makes three moves against this bias. The builder's own score is logged but never decisive (`SKILL.md:85`). The score comes from fresh-context critics that see only the comparison images and the rubric (`references/loop-and-critics.md:34`). The user's estimate corrects the critic median through a calibration offset (`references/target-and-bar.md:66`). The next document explains the exact rules.

A critic is a rater, not a builder. A rubric is a fixed list of dimensions and checks. Calibration is a correction applied to scores, not a new measurement. The skill is careful about the difference, and this exploration keeps that care.

## Problem three: the last step is expensive and irreversible

A final render can take hours. The Athenaion 4K render took about 13 hours of graphics processing unit (GPU) time on an integrated GPU (`references/ship.md:7`). A usage limit can stop the run in the middle of that render. A wrong camera or a wrong colour then costs the whole export.

The skill puts a human gate before that cost. The agent sends stills after every round. The user approves the stills in chat. The agent starts the final render only after that approval (`SKILL.md:96`). The gate is not a pause after every round. The agent keeps working while it waits, and it refines the weakest parts (`SKILL.md:94-96`).

A gate is a condition that must hold before a named action. This gate holds before the final render and before any other long or costly export. The skill does not gate each small change, because that would stop the autonomous loop. It gates the spend.

## Why images instead of words

A fourth problem supports the other three. Words are a poor carrier for a visual target. One image tells the model the light, the colours, the composition, the materials and the mood at once. The source says words cannot carry that as well (`references/target-and-bar.md:7`). A short brief with strong references can therefore beat a long written description.

```text
# references/target-and-bar.md:5-7
Every reference is the floor the work has to reach, not loose inspiration. If a frame would not hold up next to them, it is not done. Study every reference at full size before writing code, and use them as the shot list.

One image tells the model the light, the colors, the composition, the materials and the mood at once. Words cannot carry that as well. That is why the text of a brief can stay short.
```

That choice inverts normal requirements work. The artifact is the specification, and the text only sets the bar, the rules and the time. The reference is the floor, not an inspiration board. If a frame would not hold up next to the references, the frame is not done.

## The object model

The skill uses a small set of objects. Each object has one home and one owner. The rest of the exploration uses these names.

A brief is the one-page file `cook/BRIEF.md`. It holds the target, the bar, the rules, the time, the deliverable and the permissions. The agent writes it once, after intake (`SKILL.md:20`). It is short and uses the user's words where possible (`references/intake.md:49`).

A target is what the work must match. The target is the set of references plus the written interpretation of them. The references are the floor. The target is not a mood board or a style hint.

A shot is one framed view taken from one reference. A shot has a camera preset, a framing, a time of day and a list of what to take from the reference (`SKILL.md:47`). The shot list lives in `cook/SHOTS.md`. For a user interface (UI), a shot is one screen state at a fixed viewport size (`references/target-and-bar.md:29`).

A bar is one number per dimension. The still dimensions are composition, light, colour, materials and detail density. The motion dimension is separate. A still bar can be a stretch target such as 99.9 percent similarity. A video bar is a score out of 10, with 9 or more as the target (`SKILL.md:54`).

A round is one pass of the loop. A round selects a focus, fixes it, renders stills, compares, measures, scores, logs, sends a progress note and runs the Stop check (`SKILL.md:79-88`). A suggested round lasts 30 to 90 minutes (`references/loop-and-critics.md:24`).

A critic is a fresh-context subagent that scores the comparison images against the rubric. The critic gets no history, no code, no brief and not the builder's score (`references/loop-and-critics.md:34`).

A gate is the user approval of the stills before the final render (`SKILL.md:96`). A deliverable is the approved stills and then the final artifact: a video, a realtime demo or a UI (`references/intake.md:24`).

A ledger is `cook/ROUNDS.md`. It holds the run header, decisions made without asking, the user feedback inbox, one entry per round, the measured and eyeballed numbers, and the best round so far (`templates/ROUNDS.md:5-11`).

A calibration offset is a number subtracted from critic medians to align them with the user's estimate (`references/target-and-bar.md:66`). A usage window is the period that a plan allows before a limit resets. The source uses a 5-hour window as its example (`SKILL.md:72`). An offline render is a render that writes frames one by one at full quality, not a realtime preview. Sub-frame accumulation is the averaging of several sub-frames per output frame to produce motion blur, soft shadows, depth of field and anti-aliasing (`references/rules.md:60`).

```mermaid
flowchart LR
  U["User words and estimate"] --> B["BRIEF"]
  R["References"] --> S["SHOTS"]
  B --> RND["Round"]
  S --> RND
  RND --> CMP["Comparison images"]
  CMP --> CR["Critics"]
  CR --> L["ROUNDS ledger"]
  RND --> L
  L --> GATE["User approval gate"]
  GATE --> D["Deliverable"]
  B --> L
  S --> L
```

The diagram shows one important path. The user's words and the user's estimate enter the brief. The references enter the shot list. The round consumes both. The critics consume only the comparison images. The ledger consumes the round and the critic scores. The gate consumes the ledger evidence and the stills. The deliverable consumes the approval. The brief and shot list also enter the ledger, so a resumed agent can reconstruct the round.

## The eight steps

The main skill file gives eight steps (`SKILL.md:35-100`). The order is fixed. Each step names the deeper reference file that holds its details.

```mermaid
flowchart TD
  A["Step 1 Intake once"] --> B["Step 2 Target and shot list"]
  B --> C["Step 3 Bar per dimension"]
  C --> D["Step 4 Rules"]
  D --> E["Step 5 Time and usage"]
  E --> F["Step 6 Loop rounds"]
  F --> G["Step 7 Gate stills to user"]
  G -->|"feedback"| F
  G -->|"approval"| H["Step 8 Ship final file"]
  F --> F
```

### Step 1: Intake (once)

The agent asks every open question in one message. Each question has a default, so the user can answer by number or reply "defaults" (`SKILL.md:37`). The agent first reads everything the user supplied. It does not ask what is already answered (`references/intake.md:7`). If the user says they are leaving, the agent does not send questions at all. It uses the defaults and logs them (`references/intake.md:11`).

```text
# SKILL.md:37-41
Ask every open question in one message, each with a default, so the user can answer by number or reply "defaults". Skip what the prompt, the attachments or a filled `templates/brief.md` already answer. If nothing is open, say so and start. Questions and defaults: `references/intake.md`.

Collect: what to build, references, bar, time budget, hard rules, deliverable, hardware, usage limits, and what you may download or publish.

Then write `cook/BRIEF.md` and `cook/ROUNDS.md` and start. From now on, never ask a question. The user may be asleep. Decide, log the decision under Decisions in ROUNDS.md, and keep working.
```

The intake message ends with a fixed sentence. The user gets one last chance to add a requirement (`references/intake.md:30`). After that sentence, the agent works without asking until the run is done.

```text
# references/intake.md:3-3
One message, every open question, a default for each. The user should be able to answer in two minutes, or reply "defaults" and go to sleep. After this message you do not ask again until the run is done.
```

### Step 2: Target

The agent studies every reference at full size before it writes code. It writes one shot per reference image. Each shot records the camera, the framing, the time of day and what to take from the reference: light, colour, composition, materials or timing (`SKILL.md:45-49`). For a motion reference, the agent analyzes the video frame by frame. It takes from many references and never copies one element 1:1 (`SKILL.md:48`).

The shot list is not a list of file names. It is a list of visual decisions. A fixed camera preset makes every later render use the same framing. That repeatability is what makes a round comparable with the last round.

### Step 3: Bar

The agent writes a number per dimension into the brief (`SKILL.md:53`). A still bar can be a stretch target such as 99.9 percent similarity. A video bar is a score out of 10. If the references score about 8.5, the target is 9 or more (`SKILL.md:54`). The agent keeps measured numbers apart from eyeballed numbers (`SKILL.md:56`).

The bar is per dimension, not overall. The source gives the reason: the weakest dimension cannot hide behind the others (`references/target-and-bar.md:61`).

### Step 4: Rules

The rules are defaults unless the brief changes them (`SKILL.md:60`). The default asset rule is zero external assets: every mesh, texture, shader and effect is generated in code (`SKILL.md:61`). Sound is code-made only if it truly holds up. Otherwise the run uses licensed free libraries with credits (`SKILL.md:62`). A ban list blocks common visual filler, such as eyebrow labels, purple gradients, glowing orbs and decorative particles (`SKILL.md:64`). Colour must match the references and be neither grey nor oversaturated (`SKILL.md:65`). A weak GPU gets quality from offline rendering, not from a lower target (`SKILL.md:66`).

The rules are not only taste. They protect the claim that the result is code-made. They also stop the model from filling space with stock visual devices.

### Step 5: Time

A demo or visual build gets a floor of at least 8 hours. If the agent is done after 2 hours, something is wrong. A small job gets a hard cap of 1.5 hours (`SKILL.md:70`, `references/intake.md:22`). The agent logs the start time and reads the clock at every round boundary (`SKILL.md:71`). It paces usage to about 20 percent of a 5-hour window per hour, about 99 percent per window, and never 100 percent (`SKILL.md:72`). It puts depth over breadth (`SKILL.md:73`).

```text
# SKILL.md:70-73
- Demos get a floor: at least 8h, and done after 2h means something is wrong. Big builds can take days. Small jobs get a hard cap.
- Log the start time. Read the clock at every round boundary.
- Pace usage: about 20% of a 5h window per hour, about 99% per window, never 100%.
- Depth over breadth: make one shot, scene or element exceptional before you expand.
```

The time step has two jobs. The floor stops early completion. The usage pace stops a burst that leaves the run idle for the rest of the window. Both jobs protect the length of the run.

### Step 6: Loop

Before round 1, the agent builds the harness. The harness is the fixed set of tools that makes each round cheap to check. It has a camera preset per shot, a still renderer, a side-by-side builder and a colour check. For video it also has a contact sheet renderer and a short clip renderer (`references/loop-and-critics.md:5-10`).

Each round has nine actions: focus, fix, render, compare, measure, score, log, send, and Stop check (`SKILL.md:79-88`). The next section walks through one round.

### Step 7: Gate

The agent sends the stills after every round with a short note. It does not pause and does not end its turn to wait (`SKILL.md:94`). User feedback beats critic priorities. The agent logs the exact words and addresses them in the next round (`SKILL.md:95`). It never starts the final render before the user approves the stills (`SKILL.md:96`).

The gate is asynchronous. The user can answer hours later. The agent keeps refining and tests the render pipeline on a few short frames while it waits (`SKILL.md:96`).

### Step 8: Ship

After approval, the agent renders the final deliverable and checks the file (`SKILL.md:100`). For a video on X, the social platform, the first frame is the thumbnail and must be impressive. The best scene comes first. A new scene appears every 6 to 7 seconds. There is no text on screen. Licensed music is credited. 1080p at 30 frames per second is enough. For a public repository, the agent needs a README, credits, the real prompt and honest numbers. The agent pushes or publishes only if the brief allows it (`SKILL.md:100`).

## One round from focus to gate

This section follows one round in order. The round starts after the harness exists and after round 1.

The agent chooses one focus. The order is fixed (`references/loop-and-critics.md:13-17`).

```text
# references/loop-and-critics.md:14-20
In this order:
1. Open items in the user feedback inbox.
2. Any shot with a dimension far below the bar.
3. The dimension with the largest total gap across all shots.
4. Far distance and detail density, which are easy to forget.

Depth over breadth. Keep refining the same shot, scene or house until it looks exceptional before expanding. A small exceptional level beats a large mediocre one. Once all parts exist, the remaining time goes into refinement and polish, not into stopping.
```

The user feedback inbox is a list in `cook/ROUNDS.md`. It holds the user's exact words. The agent handles those items before critic items (`references/loop-and-critics.md:69`). If the inbox is empty, the agent uses the scores. It picks the weakest dimension in the weakest shot. If two shots are close, it picks the dimension with the largest total gap across all shots. Far distance and detail density are the last fallback because they are easy to forget.

The agent fixes the focus in depth. It can split independent parts across parallel subagents (`SKILL.md:81`). Each builder gets the brief, the shots it owns, the files it may change and a done condition (`references/loop-and-critics.md:29`). The main agent stays the owner. It integrates, decides and keeps the ledger.

The agent renders stills from the shot presets. Each still uses the same framing and aspect ratio as its reference (`SKILL.md:82`). For motion, it renders contact sheets and short clips. Then it builds side-by-side images with the reference on the left and the render on the right (`SKILL.md:83`).

The agent measures what a command can measure: colour per region, frame time, and seconds per rendered frame (`SKILL.md:84`). The colour check is a Python script in the reference file. It resizes both images to 256 by 144 pixels and divides them into a 4 by 4 grid. It reports the mean saturation and brightness difference per cell (`references/target-and-bar.md:88-101`). The exact computation is in [`02-core-mechanism.md`](02-core-mechanism.md).

The agent sends the comparison images to critics. A critic gets only the side-by-side images and the rubric with the bar. It gets no history, no code, no brief and not the agent's score (`references/loop-and-critics.md:34-35`). The agent uses at least two critics, and three or more for a big build. It takes the median per dimension. If two critics differ by more than 10 points, or by 1.0 on a 10-point scale, it adds another critic (`references/loop-and-critics.md:36-37`). It applies the calibration offset and logs both raw and calibrated numbers (`references/loop-and-critics.md:38`).

```text
# references/loop-and-critics.md:34-39
- Fresh context: a new subagent with no history, no code, no brief and not your score. Do not tell it who built the work, how long it took or what you think of it.
- Input: the side-by-side images and the rubric with the bar. For video, contact sheets or the clip, with timecodes.
- At least two critics per round, three or more for big builds. A different model as one of them helps.
- Take the median per dimension. If critics differ by more than 10 points (or 1.0 on a 10-point scale), add another critic.
- Apply the calibration offset. Log raw and calibrated numbers.
- Without subagents, use a fresh session that gets only the images and the rubric. If that is not possible either, score it yourself and mark it "self-scored" in the ledger.
```

The agent logs the round in `cook/ROUNDS.md`. The entry has a fixed shape. It records the focus and the changes. It records the stills and comparison paths. It records the critic median after calibration, the raw medians and the agent's own score. It also records the measured results, what was not checked, the top gaps and the next focus (`templates/ROUNDS.md:25-60`).

```text
# templates/ROUNDS.md:25-36
## Round [NN]

Time: [start] to [end] | total elapsed [h]
Usage: [% of window at the end of the round, or "not readable"]
Focus: [shot and dimension], because [user feedback / lowest score / largest gap]

Changes:
- [what changed, where]

Stills: `cook/stills/r[NN]/` | Side by side: `cook/compare/r[NN]/`

Scores, eyeballed: critic median after calibration ([n] critics, [models or "same model"])
```

The agent sends the stills and a progress note to the user. The note says what changed, the scores, the measured results and the next focus. The agent sends it with whatever the harness offers: a file-sending tool, inline images, or file paths in a message. Then it keeps working in the same turn (`references/loop-and-critics.md:87`).

```mermaid
sequenceDiagram
  participant A as Agent
  participant H as Harness
  participant C as Critics
  participant U as User
  A->>H: render stills from presets
  H-->>A: stills
  A->>A: build side by side and measure
  A->>C: send images and rubric only
  C-->>A: scores and gaps
  A->>A: median and calibration
  A->>U: stills and progress note
  U-->>A: approval or feedback
  A->>A: Stop check
```

The round ends with the Stop check. The agent does not stop because a round ended. It stops only when all three conditions hold. If one condition fails, it starts the next round now (`SKILL.md:88`).

## The three stop conditions

The Stop check has three conditions. Each condition closes a different shortcut.

```text
# SKILL.md:104-107
Stop only when all of these are true:
- Every dimension in every shot meets the bar, by critic median after calibration.
- The time floor is reached (capped jobs have no floor).
- The user approved the stills, and the final deliverable is rendered and its file checked.
```

The first condition is visual. Every dimension in every shot must meet the bar. The score is the critic median after calibration. The agent's own score does not decide (`SKILL.md:115`). A single strong shot does not carry the run.

The second condition is temporal. The time floor must be reached. A capped job has no floor, because the cap is the limit (`SKILL.md:106`). If the bar looks met before the floor, the skill says the bar was read too low (`SKILL.md:109`). The agent rereads the references at full size, checks far distance, colour and the weakest shot, and starts another round.

The third condition is procedural. The user must approve the stills. The final deliverable must be rendered. The file must be checked (`SKILL.md:107`). Approval alone is not enough. A render alone is not enough. Both are needed.

The check has one more rule. A hard cap or a usage stop can arrive before the work is done. Then the agent finishes the round, logs it, and reports plainly what is still below the bar (`SKILL.md:109`). It does not claim a check that it did not run. It does not report a number that it did not measure (`SKILL.md:117`). If something was not measured, it writes "not measured" (`SKILL.md:90`).

The check does not ask whether the user is happy. It asks for approval of the stills and a checked file. A user can approve a frame that is below the bar. The skill cannot prevent that. The critic median and the ledger make the gap visible. The next documents treat that gap as a limit, not as a defect in the loop.

**Aha:** The skill does not try to prove that a frame is good. It makes "done" expensive to claim. The unreachable bar adds cost to a premature stop. The fresh critic removes the builder's authority. The time floor makes early completion look like a low reading. The gate moves the user's judgement to the point of spend. Each mechanism closes a different shortcut, and the three stop conditions combine them.

**Aha:** The reference is the floor, so the target is not a written specification. It is a set of images plus a shot list. Normal requirements work writes the target in text and checks the text. This skill puts the artifact first and uses text only to bound the run. That inversion is why the brief can stay short and why the critic prompt can fit on one page.

## What comes next

The overview gives the vocabulary and the loop. [`01-architecture.md`](01-architecture.md) shows where each fact lives, how the instruction layer discloses detail, and what the only script does. [`02-core-mechanism.md`](02-core-mechanism.md) gives the exact intake questions, templates, formulas, critic prompts, colour check and Stop check. [`03-workflow-and-quality.md`](03-workflow-and-quality.md) shows how a person and an agent run and resume the loop. [`04-limits-and-comparison.md`](04-limits-and-comparison.md) states what the skill cannot prove and compares it with the sibling skill `unlazy` and with generic agent loops.
