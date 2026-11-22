# Limits and comparison: what the loop cannot prove

`cook` is a strong procedure for a hard problem. It is not a measurement instrument. This chapter lists the claims that the skill cannot support and traces each limit to the source. It then compares the skill with the sibling skill `unlazy` and with generic agent loops. It ends with a change assessment: what would break if a reference, a template, a reference file or the script changed.

The source is a static checkout. This exploration did not run the loop, the script, `ffmpeg`, a render or a critic. It did not verify the demo claims. Every number in this chapter is a source claim or a derived statement about the source. No number is an independent measurement.

## 99.9 percent is not a measured similarity

The most visible number in the skill is 99.9 percent. The source says it is probably not reachable, and that the unreachable value is the point (`references/target-and-bar.md:61`).

```text
# references/target-and-bar.md:61-61
99.9% is probably not reachable. That is the point: the number tells the model the job is not done when it first works. For video, state what the references score (about 8.5/10) and set the target above it (9/10 or more). Use one number per dimension, not one overall number, so the weakest dimension cannot hide behind the others.
```

The skill gives no command that computes a similarity percentage. It gives a colour check that computes saturation and brightness deltas per cell (`references/target-and-bar.md:88-101`). It gives a side-by-side image builder (`scripts/side-by-side.mjs`). Neither computes a similarity score. The source states the rule directly: a similarity percentage is eyeballed unless a command computed it (`references/target-and-bar.md:72`).

```text
# references/target-and-bar.md:72-72
Measured means a command produced the number in this round. Eyeballed means a person or a model judged it. Label every number in ROUNDS.md as one or the other. A similarity percentage is eyeballed unless a command computed it.
```

The critic prompt defines 100 as indistinguishability. The critic scores 0 to 100 on composition, light, colour, materials and detail (`references/loop-and-critics.md:45-48`). That score is a judgement, not a distance function. Two critics can give different scores to the same image. The median reduces the spread, but it does not turn the score into a measurement.

The practical result is this. A user who needs a measured similarity must add a command. The skill does not provide one. A user who accepts the critic score as a proxy must label it as a judgement. The 99.9 percent bar still works as a stopping discipline. It does not certify that the render is 99.9 percent close to the reference.

**Aha:** The strongest number in the skill is deliberately unmeasurable by the skill itself. Its job is to stop early completion, not to certify quality. The number is a lever on behaviour. A reader who treats it as a metric has mistaken the lever for a gauge.

## Critics share model bias

The fresh-context rule removes context leakage. It does not remove training bias. The source admits that critics share some of the self-rating bias (`references/target-and-bar.md:65`). A critic built from the same model family can share the same preferences and the same blind spots.

```text
# references/target-and-bar.md:65-68
- Models rate their own work too high, and critics share some of that bias.
- The user's estimate is the truth. If you said 90% and the user says 60 to 70%, log an offset of about minus 25 and subtract it from the critic medians until the user gives a new estimate. Report calibrated numbers to the user.
- For video, let one critic also rate a reference blind on the same scale. If your render scores above the reference while the user says it is worse, the critics are inflated: raise the target.
- Blind pair test: show a critic the reference and the render without labels and ask which one was made in code and why. A confident, correct answer names your next focus.
```

The critic protocol uses at least two critics. It takes the median per dimension. If the critics differ by more than 10 points, or by 1.0 on a 10-point scale, it adds another critic (`references/loop-and-critics.md:36-37`). The disagreement rule measures instability. It does not measure bias. Several critics from the same model can agree on the same wrong score. A low spread then looks like confidence.

A different model as one critic helps (`references/loop-and-critics.md:36`). The source says it helps. It does not require it. It does not say how different the model must be. It does not give a cross-model calibration procedure. If the harness has only one model, the loop runs with correlated critics.

The blind pair test is the strongest check in the source. A critic sees the reference and the render without labels and says which one was made in code (`references/target-and-bar.md:68`). The test is still a model judgement. It can be wrong. It is more informative than a bare score because it asks for a reason, and the reason names a concrete gap.

The user estimate is the final anchor. The source calls it the truth (`references/target-and-bar.md:66`). It is one person's estimate, possibly from one glance. The loop treats it as authoritative. That is a design choice, not a proof.

**Aha:** The loop replaces one biased judge with several correlated judges and one human anchor. That reduces single-rater error. It does not remove shared model bias. The design is honest about this, and the user anchor is the only outside signal.

## Calibration is a correction, not a measurement

The calibration rule turns the user's estimate into an offset. The example is 90 percent from the agent and 60 to 70 percent from the user. The source says to log an offset of about minus 25 and subtract it from the critic medians until the user gives a new estimate (`references/target-and-bar.md:66`).

The offset changes the reported number. It does not change the render. It does not add information about the true similarity. It aligns the score with the user's perception. If the user's estimate is wrong, the offset inherits that error. If the user's estimate is stale, the offset stays stale, because the source says to keep it until a new estimate arrives.

The ledger keeps both numbers. The critic median is logged raw, and the calibrated number is logged after the offset (`references/loop-and-critics.md:38`). A reader can see the correction. A reader can also see that the correction is a single number applied to every dimension.

The offset is not a per-dimension calibration. The source gives one example and says to apply it to every later score (`SKILL.md:55`). If the user's estimate refers to the whole image, the offset is a global correction. A composition score and a colour score receive the same subtraction. The source does not give a per-dimension method.

The video path has a stronger check. One critic rates a reference blind on the same scale. If the render scores above the reference while the user says the render is worse, the critics are inflated, and the agent raises the target (`references/target-and-bar.md:67`). That check can detect a scale problem. It still depends on the user's judgement.

**Aha:** Calibration is a units conversion into the user's perception. It makes the loop report numbers in the units that the user already uses. It does not make the underlying score interval valid. A calibrated 65 is "65 in the user's units", not "65 percent true similarity".

## References can be copied 1:1

The skill bans copying one reference element 1:1 (`SKILL.md:48`). The Never list repeats the ban and adds third-party reference clips (`SKILL.md:115`). The motion rule says to take from many references and never copy one element in an obvious way (`references/target-and-bar.md:41`).

```text
# SKILL.md:48-48
- Motion references: analyze them frame by frame into a list of effects, transitions and timings. Take from many, never copy one element 1:1.
```

No code checks this rule. The critic may not notice a copy. A high similarity bar creates pressure toward copying, because a copied element scores well on similarity. The rule and the bar pull in opposite directions. The agent must resolve the tension with judgement.

The publish rules reduce the harm of a copy. Publish only references that the user made or owns. Never publish or name third-party clips or screens (`references/ship.md:38`). The working folder `cook/` is local and is never published with third-party references (`references/ship.md:39`). A copy can still exist in the local build and in the final artifact. The skill cannot detect it.

The zero external asset rule reduces one kind of copying. Every mesh, texture, shader and effect is generated in code (`references/rules.md:7`). That rule blocks a downloaded tree or texture. It does not block a copied composition, camera angle or colour scheme.

```text
# references/rules.md:7-10
- Zero external assets by default: every mesh, texture, shader and effect is generated in code. No downloaded models, textures, HDRIs or image files.
- Why: it is the impressive part (people often do not believe it), and it forces the model to build things instead of downloading a tree, which shows what the model can really do.
- It applies when the point is the flex: worlds, environments and films that show what code can do. The brief can relax it.
- If anything external is used, list it in the credits. Never hide it.
```

The ledger has no field for a copy check. The agent can record a decision, but the skill does not require a provenance review. A public release therefore needs a human review of the references and the result. The source gives the rule and the publication limits. It does not give a detector.

**Aha:** A high similarity bar and a no-copy rule are in tension by design. The bar says "match the reference". The rule says "do not reproduce it". The skill relies on the agent's judgement to tell the difference. The ledger records the decision, but not the evidence of originality.

## The time floor is a heuristic

The source gives a demo floor of at least 8 hours. It says that done after 2 hours means something is wrong (`SKILL.md:70`). A small job gets a hard cap of 1.5 hours (`references/intake.md:22`). The main run length is 10 to 40 hours or more (`SKILL.md:10`).

```text
# SKILL.md:70-73
- Demos get a floor: at least 8h, and done after 2h means something is wrong. Big builds can take days. Small jobs get a hard cap.
- Log the start time. Read the clock at every round boundary.
- Pace usage: about 20% of a 5h window per hour, about 99% per window, never 100%.
- Depth over breadth: make one shot, scene or element exceptional before you expand.
```

The source does not state a study that links 8 hours to quality. It does not state that a 9-hour job is better than a 7-hour job. The floor is a diagnostic rule. It treats early completion as a symptom of a low reading, not as an achievement. The rule is useful because a model tends to stop when the work first looks acceptable. The rule is not a guarantee that more time produces a better frame.

The floor can be gamed in principle. An agent can spend time without improving. The ledger records rounds and scores, so a flat score across many rounds is visible. The skill does not define a minimum improvement per round. It says depth over breadth and keep refining (`SKILL.md:73`).

A capped job has no floor. The cap is the limit (`SKILL.md:106`). The agent plans rounds to end before the cap and leaves time for the last log and progress note (`references/loop-and-critics.md:94`). The source does not state how to choose a cap. The default small-job cap is 1.5 hours (`references/intake.md:22`).

**Aha:** The time floor treats early completion as a symptom, not as speed. That inversion is the point. A model that finishes in 2 hours has probably read the references at a glance. The floor forces a second and third look. It is a behavioural guard, not a quality measurement.

## Costs and render times

The source gives one detailed cost example, the Athenaion run. It is self-reported.

```text
# references/ship.md:41-48
Example of honest numbers (Athenaion, built by Claude Opus 5.5):
- 9 AI-generated reference images
- about 45h
- 55 subagents, up to 12 in parallel
- about 45k lines of JavaScript
- about 11M output tokens
- about $1.8k to $2.3k API-equivalent, run on a Max plan
- rendered in 4K on an integrated AMD Radeon 780M
```

The source also states that final renders on a laptop take hours. The Athenaion 4K render took about 13 hours of graphics processing unit (GPU) time on an integrated GPU (`references/ship.md:7`). The README repeats the totals. It lists about 45 hours, 55 subagents with up to 12 in parallel, and about 45k lines of JavaScript. It also lists about 11M output tokens and about $1.8k to $2.3k Application Programming Interface (API) equivalent cost on a Max plan (`README.md:79-88`).

These numbers are one case. The source does not give a per-round cost, a token budget, or a cost formula. It does not state the price of the Max plan. It does not give a render time for a different resolution, a different scene or a different GPU. A reader cannot generalize the figures to another model or another task from this source alone.

The usage pace is a control, not a cost forecast. The source says about 20 percent of a 5-hour window per hour, about 99 percent per window, never 100 percent (`SKILL.md:72`). It does not state the absolute size of the window in tokens or currency. A user must supply the limit (`references/intake.md:26`).

The render design tries to protect the cost. Write frames to disk and skip existing frames on restart, so a crash or a usage stop does not cost the whole render (`references/ship.md:8`). Test the pipeline on 3 to 5 seconds at final settings before the long render (`references/ship.md:6`). Measure seconds per frame and estimate the full render (`references/ship.md:7`). These rules reduce the chance of a wasted export. They do not make the export cheap.

**Aha:** The only cost evidence is one self-reported run at one scale. The skill's cost discipline is procedural: measure seconds per frame, test a short segment, and write restartable frames. A reader can reuse the procedure without trusting the example's totals.

## Privacy and licence risks

The source names several publication risks. References may be third-party. Prompts may contain keys. Sound and music need a licence. External assets need credit. The skill gives rules and one scan command. It does not give a licence database or a secret detector.

The reference rule is strict. Publish only references that the user made or owns. Never publish or name third-party clips or screens (`references/ship.md:38`). `cook/` is working state and is never published with third-party references (`references/ship.md:39`).

```text
# references/ship.md:38-39
- References: publish only references the user made or owns, such as their own generated images. Never publish or name third-party clips or screens.
- `cook/` is working state. Publish it only if the user wants to, and never with third-party references.
```

The sound rule is also strict. Code-made music and sound are allowed only if they truly hold up. Otherwise the run uses professional free sound libraries and licensed music. The agent checks that the licence allows the use, and credits the artist and the source in the README and the post (`references/rules.md:14-15`). A listening skill such as earshot can help. Without it, the agent says plainly that the sound was not reviewed by ear, and checks what can be measured: sync with cuts, levels and clipping (`references/rules.md:16`).

The zero asset rule lists external assets in the credits if the brief relaxes it. Never hide an external asset (`references/rules.md:10`). Launch videos are an exception: real logos, real product screens and real photos beat drawn SVG (Scalable Vector Graphics) people (`references/rules.md:20`).

The privacy scan is a regular expression over the repository, `docs/PROMPT.md` and the README (`references/ship.md:52-53`). It finds common key prefixes, secret names and private key headers. It can miss an unusual token, a personal name that is not in the pattern, or a secret in a binary file. Prompts are the riskiest file, because a real prompt can contain a key pasted in plain text (`references/ship.md:54`). The agent removes the key and tells the user to rotate it.

The source also tells the agent to check that `.gitignore` covers `.env`, render caches and large frame folders (`references/ship.md:55`). The skill's own ignore file covers `node_modules/`, operating system files and comparison images, not `.env` (`.gitignore:1-5`). Each public project needs its own check.

**Aha:** Privacy is a publish-time gate, not a loop-time property. `cook/` can hold sensitive prompts and third-party references safely only while it stays local. The risk appears when the folder or the artifact becomes public. The scan is a last check, not a guarantee.

## Failure modes

The source describes several failure modes, and the loop has answers for most of them. This section lists the main ones with the stated response. The list is not exhaustive. The source does not give a formal fault tree.

The first failure is no references. The bar then rests on the rubric, the critics and the user's estimates. The first stills that the user approves become the reference for later rounds (`references/intake.md:45`). The loop can run, but the target is weaker and later rounds compare against an approved still rather than an original reference.

The second failure is critic inflation. For video, one critic rates a reference blind on the same scale. If the render scores above the reference while the user says it is worse, the critics are inflated, and the agent raises the target (`references/target-and-bar.md:67`). For stills, the blind pair test is the check (`references/target-and-bar.md:68`).

The third failure is a grey or washed-out render. The source says to check the pipeline before repainting materials: output colour space, tone mapping, exposure, fog and haze colour (`references/rules.md:47`). The colour check reports the delta per cell, and a negative saturation delta means the render is greyer (`references/target-and-bar.md:104`).

The fourth failure is a broken build. The workspace rule says to keep the build runnable at the end of every round. A broken build is a failed round (`references/rules.md:67`).

The fifth failure is a usage stop in the middle of a change. The pacing rule says to finish the current step and write the ledger near the end of a window. A hard stop then never lands in the middle of a change (`references/loop-and-critics.md:101`).

The sixth failure is a context reset. The agent reads the brief, the shot list and the last two round entries before the next action (`SKILL.md:29`). The ledger is written for a stranger (`references/loop-and-critics.md:105`).

The seventh failure is an absent user. The gate stays closed, so the agent must not start the final render. It keeps refining and tests the render pipeline on a few short frames (`SKILL.md:96`).

The eighth failure is a hard cap. The agent finishes the round, logs it and reports plainly what is still below the bar (`SKILL.md:109`).

The ninth failure is a stray brief line. The source reports one test in which a stray line saying "There are no photographs" kept agents from using photos at all (`references/intake.md:49`). The brief is a steering surface with no ignore list.

The tenth failure is the absence of subagents. The agent uses a fresh session that gets only the images and the rubric. If that is not possible, it scores the work itself and marks it "self-scored" in the ledger (`references/loop-and-critics.md:39`). A self-score is weak evidence, and the label says so.

The eleventh failure is a missing `ffmpeg`. The script probes `ffmpeg -version` and fails with a clear message if the tool is absent (`scripts/side-by-side.mjs:45-46`).

The twelfth failure is the most general. The Never list is text. No code enforces it (`SKILL.md:111-119`). The agent can violate a rule without a technical error. The ledger may expose the violation, but only if the agent records it.

**Aha:** Most failure modes are detectable in the ledger. Detection depends on the agent writing them down. The skill can require a record, but it cannot force the record. The ledger is therefore evidence of what the agent chose to disclose, not a complete audit.

## What happens when the user is absent

The skill is designed for an absent user. Intake gives every question a default, and the agent does not ask again until the run is done (`SKILL.md:41`). The user can reply "defaults" and go to sleep (`references/intake.md:3`). The agent logs each decision made without asking (`SKILL.md:41`).

Absence changes four things. First, there is no new user estimate, so the calibration offset stays at its last value or stays absent. Second, there is no user feedback, so the focus order falls back to the shot scores and the gap analysis (`references/loop-and-critics.md:14-17`). Third, there is no approval, so the gate stays closed. Fourth, there is no one to resolve a licence or privacy question, so a public release must wait.

The run continues through the first, second and fourth limits. It cannot pass the gate. The agent keeps refining and tests the render pipeline on a few short frames while it waits (`SKILL.md:96`). The final render waits for the user, by design.

The source does not state a maximum wait. It does not say how long the agent should hold a finished run before the user returns. It says to keep refining. A run can therefore continue to spend usage after the bar is met, if the user is absent. The usage pace is the control. The source does not give an idle rule.

**Aha:** Absence is designed for, but the gate is the one place where absence stops progress. The loop can build, compare and refine without the user. It cannot declare the final export. That asymmetry is deliberate: the user controls the spend, not the small steps.

## Comparison with `unlazy`

`cook` names `unlazy` as an optional companion for effort and completion discipline, and calls it the Depth Tree (`SKILL.md:12`). The README says `cook` sets the target and the bar, and `unlazy` makes sure the work behind it gets done (`README.md:103`). The loop file says a big focus can be split the `unlazy` way. The split has subtasks and sub-subtasks, and every leaf gets the effort that the whole task would normally get (`references/loop-and-critics.md:22`).

```text
# SKILL.md:12-12
Optional companions: /unlazy for effort and completion discipline (the Depth Tree), and any goal, loop or long-run mode the harness offers. Cook works without them.
```

```text
# README.md:103-103
- [unlazy](https://github.com/Leonxlnx/unlazy) for effort and completion discipline. Cook sets the target and the bar, unlazy makes sure the work behind it gets done.
```

The `unlazy` exploration in this container describes a sibling skill with a different enforcement point. Its central decision is that a model's opinion of its own work is not evidence, and a deterministic check is evidence ([`../../unlazy/markdown/README.md:21`](../../unlazy/markdown/README.md)). It uses an acceptance ledger, runnable gates with a command and an expected result, an evidence digest, a Stop hook and a parent re-verification step ([`../../unlazy/markdown/README.md:23-29`](../../unlazy/markdown/README.md)).

The two skills share three ideas. Both write a ledger before or during the work. Both distrust the model's own report. Both make a later agent read the record instead of the conversation. The difference is the evidence type. `cook` uses critic medians, a user estimate and a human approval. `unlazy` uses a command exit, an expected-output match and a definition digest.

`cook` can answer "does the work match the references?" only through judgement. `unlazy` can answer "did the declared command produce the declared result?" through a process. A visual similarity target has no deterministic oracle in either skill. A coding completion target can have one.

The two compose in principle. `cook` supplies the target, the shot list, the critics and the gate. `unlazy` supplies the acceptance ledger, the command evidence and the Stop hook. The source names the combination only as an optional companion. It does not give an integration file, a shared schema or a combined run procedure. A team that wants both must define how the `cook` ledger and the `unlazy` ledger refer to each other.

```mermaid
flowchart LR
  C["cook asks does it match references"] --> CE["Critic median plus user approval"]
  U["unlazy asks is each outcome proven"] --> UE["Command exit plus expectation plus digest"]
  CE --> L["Both keep a ledger file"]
  UE --> L
  L --> H["Human or parent reviews"]
```

**Aha:** The two skills put the same distrust in different places. `cook` distrusts the builder's eye, so it adds fresh critics and a user gate. `unlazy` distrusts the builder's report, so it adds command evidence and a digest. Neither trusts the model's summary. A combined run would need both checks, because visual quality and completion evidence are different questions.

## Comparison with generic agent loops and benchmarks

A generic agent loop is a cycle: plan, act, observe and repeat. The model decides when the work is done. The loop may have a step limit, a time limit or a human approval, but the done condition is usually the model's report.

`cook` changes the done condition in four ways. The bar is fixed before the work (`SKILL.md:53`). The critics are external to the builder and isolated from its context (`references/loop-and-critics.md:34`). The time floor blocks an early stop (`SKILL.md:70`). The user gate blocks the final spend (`SKILL.md:96`). The model's own score is logged but never decisive (`SKILL.md:85`).

The source says "Never stop when it first works" (`SKILL.md:90`). That sentence is the direct answer to the generic loop failure. A generic loop often stops at the first acceptable result, because the model is the only judge. `cook` makes the first acceptable result insufficient by construction.

The source cites no benchmark, no controlled study and no success rate. It does not give a test suite. It gives demo claims and one self-reported run (`README.md:79-99`, `references/ship.md:41-48`). A reader cannot compare `cook` with another method from this source alone. A fair comparison would need the same task, the same references, independent judges and a measured similarity. The skill provides none of that as an experiment.

The skill is a run protocol, not an evaluation. It produces artifacts and a ledger, not a score. A benchmark measures a model or a method. `cook` measures nothing outside its own critic scores. A reader who wants a benchmark must build one on top of the artifacts.

The evidence ladder shows the increasing independence.

```mermaid
flowchart TD
  A["Model self score"] --> B["Fresh critic score"]
  B --> C["Median of critics"]
  C --> D["Calibration to user estimate"]
  D --> E["User approval"]
  E --> F["Final file probe"]
```

Each step is more external than the one before. None is a deterministic oracle for visual quality. The final file probe checks the container, not the content. The user approval is a human judgement. The calibration is a correction to a human estimate. The ladder reduces self-report, but it does not reach a measured similarity.

**Aha:** `cook` is not a benchmark. It is a run protocol with an evidence ladder. The ladder increases independence at each step, but it never reaches a deterministic oracle for visual quality. A reader must not confuse a strong protocol with a measurement.

## Change assessment

The skill is a set of text files with many cross-references. No compiler checks those references. A change is safe only if a person traces every dependency. This section lists what would break if a reference, a template or the script changed.

### If the reference set changes

A new reference adds a shot. The agent writes a new row in `cook/SHOTS.md`, with a camera preset and a take-from note (`references/target-and-bar.md:20-26`). The side-by-side command gains a pair, and the comparison image gains a row. The critic sees the new shot, and the ledger gains a column or a row. The bar may need a new dimension or a new value. Past round scores are not directly comparable with new round scores, because the image set changed.

A removed reference removes a shot. The agent must remove its row, its camera preset, its still and its comparison pair. The critic prompt still asks for the weakest area across all images, so the reduced set changes the answer. The best-so-far pointer may refer to a round that used the old set. The ledger does not define a migration for that case.

A changed reference file with the same name is worse. The shot row, the camera preset and the ledger path stay the same, but the target changes. A past comparison image now shows the old reference. The ledger has no reference digest. The source does not state a rule for this case. A team should version the reference set or archive the old set with the round.

The third-party reference rule is a hard constraint. A new third-party clip cannot be published or named (`references/ship.md:38`). If the run must stay public, the clip must be replaced or removed.

### If a template changes

`templates/brief.md` is the user-facing form. The intake file also gives a brief shape (`references/intake.md:52-65`). If one changes and the other does not, the user and the agent write different briefs. Every line steers the run (`references/intake.md:49`), so a renamed or removed line changes behaviour. The ledger header repeats the bar, calibration, usage and gate fields (`templates/ROUNDS.md:5-11`). A brief change that renames the bar field breaks the match with the ledger header.

`templates/ROUNDS.md` is the ledger form. The progress note, the resume read and the Stop check all depend on its fields. If the "Measured" section is removed, the measured versus eyeballed rule has no home. If the "Not checked" section is removed, a gap becomes invisible. If the score columns change, past and new rounds cannot be compared. The template is copied, not imported, so an old `cook/ROUNDS.md` does not receive a later template change. A run in flight keeps the old shape.

### If a reference file changes

`references/target-and-bar.md` defines the six dimensions. The critic prompt names composition, light, colour, materials and detail (`references/loop-and-critics.md:45-47`). The ledger has columns for those dimensions and for motion (`templates/ROUNDS.md:38-40`). The brief bar line lists the same dimensions (`references/intake.md:56`). A new dimension must change all three places, plus the rubric table. The colour check does not depend on the dimension names. The calibration rule is global, not per dimension, so a new dimension inherits the same offset.

`references/loop-and-critics.md` defines the critic prompts and the score format. The prompt ends with a fixed format: `S01: composition NN, light NN, color NN, materials NN, detail NN` (`references/loop-and-critics.md:52`). The agent or a script may parse that format. A label change breaks the parse. The disagreement rule uses 10 points on a 100-point scale and 1.0 on a 10-point scale (`references/loop-and-critics.md:37`). A change to the scale must change that threshold and the calibration example.

`references/rules.md` defines the asset, sound, ban, colour, detail and offline rules. No code enforces these rules. A critic does not check the ban list. A rule change is therefore a change to the prompt that the agent reads, not to a validator. The effect appears in the build, not in an error.

`references/ship.md` defines the encode example, the video specification, the public repository rules, the privacy pattern and the post. A change to the privacy pattern changes what the scan can find. A change to the encode command changes the final file. A change to the publish rule changes who may release the work.

`SKILL.md` defines the step numbers and the routing table (`SKILL.md:121-132`). Every reference citation and every step in this exploration depends on those numbers. A renumbered step breaks the cross-references in the other files and in any external run book.

### If the script changes

`scripts/side-by-side.mjs` has a small command contract. It accepts `--out`, `--height` and `--aspect`. The default height is 540. The default aspect is 16:9. It requires pairs and an even input count. The minimum height is 64. It writes one image (`scripts/side-by-side.mjs:7-8`, `scripts/side-by-side.mjs:24-25`, `scripts/side-by-side.mjs:36-40`).

A change to the defaults changes every comparison image. A change from letterbox to stretch changes the geometry and invalidates the visual comparison. A change to the row order changes which reference sits next to which render. A change to the cell size changes the critic's view. Old comparison images remain valid only if the graph and the defaults are unchanged. The script has no version field and no output metadata beyond a console line. A team should archive the script version with the round if comparison images must stay comparable.

The script is the only executable part. A bug in it can break the harness for every round. The validation and the `ffmpeg` probe catch common errors early (`scripts/side-by-side.mjs:36-46`). The script does not check that the pair order is correct, that the images show the same shot, or that the render is not blank. Those checks belong to the agent and the critic.

```mermaid
flowchart LR
  R["Reference set"] --> S["SHOTS and camera presets"]
  S --> C["Comparison pairs"]
  C --> SC["Critic scores"]
  B["brief template fields"] --> L["Brief and ledger header"]
  L --> SC
  Q["ROUNDS template fields"] --> L
  P["Critic prompt dimensions"] --> SC
  X["Side by side script"] --> C
  SC --> ST["Stop check"]
  ST --> SH["Ship"]
```

**Aha:** The skill's coupling is semantic, not syntactic. No compiler checks that the brief fields match the ledger fields or that the critic prompt matches the rubric. A change is safe only when a human traces the text. The only machine-checked contract is the script's command line and its filter graph.

## Remaining uncertainty

The source states no version, no test suite, no measured evaluation and no independent verification of the demo claims. The Athenaion figures are self-reported. The skill's own rules are text, and the only executable file builds a comparison image. A reader of this exploration should treat the loop as a well-specified protocol with strong procedural discipline and weak measurement guarantees.

The next practical step is not in this exploration. A team that needs a measured claim must add a similarity command, define its scale, run it on the same references, and record the result as measured. The skill does not do that. It gives the bar, the critics, the gate and the ledger. It does not give the metric.
