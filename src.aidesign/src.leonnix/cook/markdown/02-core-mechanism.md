# Core mechanism: intake, bar, critics, colour check, Stop check

This chapter follows the mechanism in the order that the agent applies it. The order is intake, brief, shot list, ledger, bar, calibration, measurement, critic scoring, comparison image and Stop check. The only executable part is the comparison script. The rest is a set of text rules that the agent must follow. This chapter quotes the exact defaults, prompts and formulas so a reader can reproduce the reasoning without opening the source.

## Intake and defaults

Intake is one message. The skill states the goal: one message, every open question, a default for each. The user can answer in two minutes or reply "defaults" and go to sleep. After that message the agent does not ask again until the run is done (`references/intake.md:3`).

```text
# references/intake.md:3-3
One message, every open question, a default for each. The user should be able to answer in two minutes, or reply "defaults" and go to sleep. After this message you do not ask again until the run is done.
```

The agent prepares before it asks. It reads the prompt, the attached images and videos, the folders the user named and any filled `templates/brief.md`. It does not ask what is already answered (`references/intake.md:7`). It looks at the references now. Two things may be unclear: which reference matters most, and whether the user wants a close recreation or the same quality in an own style. The agent puts those questions in the same message (`references/intake.md:8`).

The agent keeps the user's words. A messy or dictated prompt is acceptable. The agent cleans it up but does not rewrite it. It does not add requirements that the user did not ask for (`references/intake.md:9`). It does not push the user to describe the look in words. A short prompt with strong references beats a long description (`references/intake.md:10`).

If the user already said they are leaving, the agent sends no questions. It uses the defaults, notes them in the brief and starts (`references/intake.md:11`). This rule protects the long run. A question that waits until morning would waste the night.

The agent numbers the questions and asks only the open ones (`references/intake.md:15`). The source gives ten questions and one default for each.

```text
# references/intake.md:17-28
| # | Question | Default when unanswered |
|---|---|---|
| 1 | What are we building, in one sentence, and in which stack? | Required. If the user has no idea yet, see "No idea yet". |
| 2 | Where are the references? Recreate them closely, or match their quality in an own style? | The attached files. Recreate closely. |
| 3 | What is the bar? | 99.9% similarity per dimension for stills. For video, the references count as about 8.5/10 and the target is at least 9/10. |
| 4 | How much time: a floor or a hard cap? | Demo or visual build: a floor of 8h. Small job: a hard cap of 1.5h. |
| 5 | Hard rules: assets, sound, extra bans, things that must appear? | Zero external assets. Code-made sound only if it truly holds up, otherwise licensed free audio with credits. The default slop ban list. |
| 6 | What is the deliverable? | Approved stills, then a video of about 1 minute, 1080p 30fps, no text on screen, licensed music. |
| 7 | What hardware renders it? | A weak integrated GPU: realtime kept cheap, quality from offline rendering. |
| 8 | What usage limits apply? | A 5h window: about 20% per hour, about 99% per window, never 100%. |
| 9 | May I download audio, push to a public repo or publish anything? | Download free licensed audio only and credit it. Prepare the repo locally, do not push or publish. |
| 10 | Anything else before you leave? | Nothing. |
```

The first question is required. If the user has no idea, the agent moves to the "No idea yet" path. It does not run with its first random idea. It researches ideas first, including niche places such as Reddit. It offers 3 to 5 ideas, one or two lines each, with what would make each one impressive. It iterates on the idea with the user until the idea is fixed. That is still intake. The run starts once the idea is fixed (`references/intake.md:32-37`).

The first question also names the stack. The stack is the rendering or application technology, such as three.js, WebGL or Remotion. A Graphics Processing Unit (GPU) is the processor that draws the frames. A weak integrated GPU is the default hardware (`references/intake.md:25`).

The default for question 2 is the attached files and a close recreation. The default for question 3 is 99.9 percent similarity per dimension for stills, and at least 9 out of 10 for video, with references at about 8.5 (`references/intake.md:20-21`). The default for question 4 is an 8-hour floor for a demo or visual build, or a 1.5-hour hard cap for a small job (`references/intake.md:22`). The default for question 6 is approved stills and then a video of about 1 minute at 1080p and 30 frames per second, with no text and licensed music (`references/intake.md:24`). The default for question 8 is a 5-hour usage window at about 20 percent per hour, about 99 percent per window, and never 100 percent (`references/intake.md:26`). The default for question 9 is to download free licensed audio only, credit it, prepare the repository locally and not publish (`references/intake.md:27`).

The message ends with a fixed sentence. It gives the user one final chance to add a requirement (`references/intake.md:30`).

```text
# references/intake.md:30-30
End the message with: "If you have anything else, tell me now. After this I work without asking until it is done."
```

If the user has no references yet, the agent offers three paths. For a 3D world or environment, it suggests generating 9 to 12 target images with an image model, for example GPT Image. For a user interface (UI), it suggests real product screens, for example from Mobbin. For a motion or launch video, it suggests a folder of reference videos (`references/intake.md:41-43`). If the user wants to start without references, the agent writes "no references" in the brief. The bar then rests on the rubric, the critics and the user's estimates. The first stills that the user approves become the reference for later rounds (`references/intake.md:45`).

```mermaid
flowchart TD
  A["Read prompt and references"] --> B{"Any open question"}
  B -->|"no"| C["State so and start"]
  B -->|"yes"| D["One message with numbered defaults"]
  D --> E{"User answers or says defaults"}
  E --> F["Write BRIEF and ROUNDS"]
  F --> G["No more questions"]
  C --> F
```

**Aha:** Intake turns questions into decision rules. The value is not the answer. The value is that every unanswered question has a known fallback, so the run never stalls on the user's absence. The decisions are logged in the ledger (`SKILL.md:41`). A wrong default is then visible and correctable. The design accepts a bounded risk of a wrong default in exchange for a run that can start immediately.

## Writing `cook/BRIEF.md`

The agent writes the brief right after the answers. The brief is short and uses the user's words where possible. Every line steers the run, so the agent leaves out anything that does not apply (`references/intake.md:49`). The source reports a test in which a stray line saying "There are no photographs" kept agents from using photos at all (`references/intake.md:49`). That is why the brief is a one-page contract, not a long description.

The intake file gives the exact template.

```text
# references/intake.md:52-64
# Brief: [project]

Target: [one sentence]. Stack: [stack].
References: cook/refs/R01 to R[NN], [recreate closely / same quality, own style].
Bar: composition [99.9], light [99.9], color [99.9], materials [99.9], detail near and far [99.9], motion [9/10].
Calibration offset: [none yet].
Rules: [assets]. [sound]. Extra bans: [list]. Must include: [list].
Time: [floor 8h / cap 1.5h]. Started: [timestamp].
Usage: [5h window, about 20% per hour, never 100%].
Hardware: [GPU]. Realtime cheap, final quality offline.
Deliverable: [approved stills, then a 1 minute video at 1080p 30fps / realtime demo / UI].
Permissions: download [yes/no], push [yes/no], publish [yes/no].
User's words: "[the key lines of the prompt, verbatim]"
```

Each line has a job. The target line states what to build and in which stack. The references line names the stable reference range and the interpretation mode. The bar line gives one number per dimension. The calibration line starts as "none yet". The rules line states the asset policy, the sound policy, extra bans and anything that must appear. The time line states the floor or cap and the start time. The usage line states the window and the pace. The hardware line states the GPU and the offline quality path. The deliverable line states the final artifact. The permissions line states what the agent may download, push or publish. The user's words line keeps the key prompt lines verbatim.

The agent copies the references into `cook/refs/` with stable names. Images are R01, R02 and so on. Videos are V01, V02 and so on. The original filenames stay in the brief (`references/intake.md:67`). The stable names make every later command and ledger entry unambiguous.

The brief is the only file that holds the permissions. The ship step checks it before any push or publish (`SKILL.md:100`). The permissions are therefore a control, not a note. A missing "yes" means the agent prepares the work locally and does not publish it.

## Writing `cook/SHOTS.md`

The shot list turns each reference into a framed view. The source says a shot is one row per reference image (`references/target-and-bar.md:20`). The row has six fields: shot name, reference, what it shows, the camera, what to take from it, and what to watch for.

```text
# references/target-and-bar.md:20-26
`cook/SHOTS.md` has one row per reference image:

| Shot | Ref | Shows | Camera | Take from it | Watch for |
|---|---|---|---|---|---|
| S01 | R01 | [temple on a cliff at dusk] | [low, 28mm, looking west, sun behind] | [warm rim light, haze layers, marble tone] | [far olive trees need detail] |

- Give every shot a fixed camera preset in code (position, target, field of view, time of day), so every round renders the identical framing.
```

The camera field becomes a fixed preset in code: position, target, field of view and time of day. Every round renders that identical framing. The comparison still uses the aspect ratio of the reference (`references/target-and-bar.md:27`). Without a fixed preset, a round cannot be compared with the last round, because the camera change becomes a confound.

The "take from it" field is selective. One reference can lead on light and be ignored on layout (`references/target-and-bar.md:28`). The "watch for" field records a known risk, such as far trees that need detail. For a UI, a shot is one screen state at a fixed viewport size (`references/target-and-bar.md:29`).

```mermaid
flowchart LR
  R["Reference image"] --> S["SHOT row with camera and take from"]
  S --> P["Fixed camera preset"]
  P --> N["Render still at reference aspect"]
  N --> C["Side by side with reference"]
```

A motion reference gets a separate analysis. The source says the phrase "All the text moves like this" is about 1 percent of what a reference video holds. The agent must extract all the small things (`references/target-and-bar.md:33`). The steps are exact.

```text
# references/target-and-bar.md:35-41
1. Extract frames:
   `ffmpeg -i cook/refs/V01.mp4 -vf fps=10 cook/refs/V01/f_%04d.png`
   Around cuts and transitions, extract every frame of that range by adding `-ss` and `-to` and dropping the fps filter.
2. Make contact sheets to see the rhythm:
   `ffmpeg -i cook/refs/V01.mp4 -vf "fps=2,scale=480:-1,tile=6x5" cook/refs/V01_sheet_%02d.png`
3. Write `cook/MOTION.md` with one line per effect: reference, timecode, what moves, how (easing, duration, direction), why it works.
4. Choose from the list: a core of about 20 strong effects plus 50 to 80 small ones, without overloading the piece. Take from many references. Never copy one element 1:1 or in an obvious way.
```

The first command extracts 10 frames per second. The agent adds `-ss` and `-to` around a cut and drops the frames-per-second filter, so it captures every frame in that range. The second command makes a contact sheet at 2 frames per second, 480 pixels wide per cell, in a 6 by 5 tile. The tile shows the rhythm at a glance. The third step writes one line per effect into `cook/MOTION.md`. The fourth step selects a budget: about 20 strong effects plus 50 to 80 small ones. The agent takes from many references and does not copy one element 1:1.

## Writing `cook/ROUNDS.md`

The agent copies `templates/ROUNDS.md` to `cook/ROUNDS.md` at the start. It keeps the header current and adds one entry per round, newest at the bottom. It labels every number as measured or eyeballed (`templates/ROUNDS.md:3`). The header holds the facts that persist across rounds.

```text
# templates/ROUNDS.md:5-11
Started: [YYYY-MM-DD HH:MM, timezone]
Time: floor [8h] | cap [none]
Bar: composition [99.9] | light [99.9] | color [99.9] | materials [99.9] | detail [99.9] | motion [9/10]
Calibration offset: [none yet] (from [user estimate, date])
Usage: [5h window], about 20% per hour, never 100%
Gate: stills approved [no] | final render [not started]
Best so far: round [N], `cook/stills/r[NN]/`, [commit or snapshot]
```

The header repeats the bar and the calibration from the brief. It also records the gate state and the best round. The "best so far" field is a pointer, not a score. It names the round and the artifact path that a later agent should use as the fallback if a new round is worse.

The ledger has three sections. The decisions section holds one line per decision made without asking, with a reason (`templates/ROUNDS.md:13-16`). The feedback inbox holds the user's exact words and a proof path for each closed item (`templates/ROUNDS.md:18-21`). The round entries hold the evidence. A round entry records the focus and the changes. It records the stills and comparison paths, and the scores. It records the measured results, what was not checked, the top gaps, the progress-note time, the Stop check and the next focus (`templates/ROUNDS.md:25-60`).

The measured section is separate from the score table. This separation is the mechanism that stops an opinion from looking like a metric.

```text
# templates/ROUNDS.md:46-51
Measured (command and result):
- [color check S01: saturation delta [+/-0.00], brightness delta [+/-0.00]]
- [render: [N] s per frame at [resolution], [N] sub-frames]

Not checked this round:
- [what, and why]
```

The "not checked" line is as important as the measured line. It makes a gap visible. An agent that did not measure colour, or did not check sound, must say so. The skill's general rule is the same: if something was not measured, write "not measured" (`SKILL.md:90`).

## The stretch bar

The bar is one number per dimension. The still dimensions are composition, light, colour, materials and detail density near and far. The motion dimension is separate (`SKILL.md:53`). The bar is deliberately hard.

```text
# references/target-and-bar.md:61-61
99.9% is probably not reachable. That is the point: the number tells the model the job is not done when it first works. For video, state what the references score (about 8.5/10) and set the target above it (9/10 or more). Use one number per dimension, not one overall number, so the weakest dimension cannot hide behind the others.
```

The source does not claim that 99.9 percent is reachable. It says the opposite. The number is a stopping discipline. It tells the model that the first working version is not the end. For video, the source says the references score about 8.5 out of 10 and the target is 9 or more. The per-dimension rule prevents a strong composition from hiding weak colour. If the agent used one overall number, it could average a weak area against a strong one. The per-dimension bar removes that escape.

The bar is not a similarity command. The source gives no command that computes a 99.9 percent similarity. It gives a colour check that computes saturation and brightness deltas (`references/target-and-bar.md:79-104`). It gives a side-by-side image builder (`scripts/side-by-side.mjs`). A similarity percentage is therefore eyeballed unless a command computed it (`references/target-and-bar.md:72`). [`04-limits-and-comparison.md`](04-limits-and-comparison.md) treats this gap as a limit.

## The calibration offset

The source names the bias directly. Models rate their own work too high, and critics share some of that bias (`references/target-and-bar.md:65`). The user's estimate is the truth. The calibration rule turns the difference into a correction.

```text
# references/target-and-bar.md:63-68
## Calibration

- Models rate their own work too high, and critics share some of that bias.
- The user's estimate is the truth. If you said 90% and the user says 60 to 70%, log an offset of about minus 25 and subtract it from the critic medians until the user gives a new estimate. Report calibrated numbers to the user.
- For video, let one critic also rate a reference blind on the same scale. If your render scores above the reference while the user says it is worse, the critics are inflated: raise the target.
- Blind pair test: show a critic the reference and the render without labels and ask which one was made in code and why. A confident, correct answer names your next focus.
```

The example is concrete. The agent said 90 percent. The user said 60 to 70 percent. The source says to log an offset of about minus 25 and subtract it from the critic medians. Read the offset as the signed correction: a raw score of 90 becomes about 65 when the user says the work is at 60 to 70 percent. The source does not give an algebraic formula. It says to apply the correction until the user gives a new estimate, and to report calibrated numbers (`references/target-and-bar.md:66`).

The video path adds a blind reference rating. One critic rates a reference on the same scale without knowing which file is the reference. If the render scores above the reference while the user says the render is worse, the critics are inflated. The agent then raises the target (`references/target-and-bar.md:67`).

The blind pair test is the strongest check. The critic sees the reference and the render without labels. It answers which one was made in code and why. A confident, correct answer names the next focus (`references/target-and-bar.md:68`). If the critic cannot tell the two apart, the render is close on the dimensions that the critic uses. If the critic can tell, the reason is a concrete gap.

The calibration is a correction, not a measurement. It aligns the reported number with the user's estimate. It does not add information about the true similarity. If the user's estimate is wrong, the correction inherits that error. The ledger keeps the raw median and the calibrated number, so a reader can see both (`references/loop-and-critics.md:38`).

**Aha:** The calibration offset makes the report agree with the only external estimate in the loop, and it admits that the external estimate is the authority. The design does not pretend that the critic is objective. It gives the user a way to move every later score with one sentence, and it records the move.

## Measured versus eyeballed

The distinction is exact. A measured number comes from a command in the current round. An eyeballed number comes from a person or a model. Every number in the ledger gets one label (`references/target-and-bar.md:72`). A similarity percentage is eyeballed unless a command computed it.

```text
# references/target-and-bar.md:70-77
## Measured and eyeballed

Measured means a command produced the number in this round. Eyeballed means a person or a model judged it. Label every number in ROUNDS.md as one or the other. A similarity percentage is eyeballed unless a command computed it.

Worth measuring:
- Color per region: mean saturation and brightness on a grid, reference against render. This catches "too grey" before the user has to say it.
- Frame time in realtime, seconds per frame in offline rendering, memory.
- The final file: resolution, fps, duration, audio stream (see `ship.md`).
```

The source lists three useful measurements. The first is colour per region: mean saturation and brightness on a grid, reference against render. The second is frame time in realtime, seconds per frame in offline rendering, and memory. The third is the final file: resolution, frames per second, duration and audio stream.

The label is not bureaucracy. It stops metric laundering. A critic score repeated ten times is still an opinion. A colour delta printed by a script is evidence for the specific quantity that the script computed. The two are not interchangeable. The ledger keeps them apart.

## The critic protocol

A critic is a fresh-context subagent. The source defines the isolation in detail.

```text
# references/loop-and-critics.md:34-39
- Fresh context: a new subagent with no history, no code, no brief and not your score. Do not tell it who built the work, how long it took or what you think of it.
- Input: the side-by-side images and the rubric with the bar. For video, contact sheets or the clip, with timecodes.
- At least two critics per round, three or more for big builds. A different model as one of them helps.
- Take the median per dimension. If critics differ by more than 10 points (or 1.0 on a 10-point scale), add another critic.
- Apply the calibration offset. Log raw and calibrated numbers.
- Without subagents, use a fresh session that gets only the images and the rubric. If that is not possible either, score it yourself and mark it "self-scored" in the ledger.
```

The critic gets no history, no code, no brief and not the builder's score. The agent does not tell it who built the work, how long it took or what the agent thinks. It gets the side-by-side images and the rubric with the bar. For video, it gets contact sheets or the clip with timecodes.

The agent uses at least two critics per round, and three or more for a big build. A different model as one critic helps. The agent takes the median per dimension. If critics differ by more than 10 points on a 100-point scale, or by 1.0 on a 10-point scale, the agent adds another critic. The disagreement is a signal that the score is unstable. The agent applies the calibration offset and logs both raw and calibrated numbers.

The fallback path matters for harnesses without subagents. The agent uses a fresh session that gets only the images and the rubric. If that is also impossible, it scores the work itself and marks it "self-scored" in the ledger (`references/loop-and-critics.md:39`). A self-score is a known weak evidence class, and the label says so.

The still prompt is exact.

```text
# references/loop-and-critics.md:44-54
You are a strict art director seeing this work for the first time.
Each image shows a reference on the left and a render on the right.
For each image, score how close the right side is to the left side, 0 to 100, on:
composition, light, color, materials, detail density (near and far).
100 means a viewer could not tell which one is the reference. The bar is [99].
Then list the 3 biggest gaps per image: where (region), what is wrong, what to change.
End with the single weakest area across all images.
Format:
S01: composition NN, light NN, color NN, materials NN, detail NN
S01 gaps: 1) ... 2) ... 3) ...
Weakest: ...
```

The prompt sets a role: a strict art director seeing the work for the first time. It states the layout: reference left, render right. It defines the scale: 0 to 100 per dimension. It defines the top of the scale: 100 means a viewer could not tell which one is the reference. It gives the bar, for example 99. It asks for three gaps per image, with a region, a fault and a change. It ends with the single weakest area across all images. The format is fixed so the agent can parse the response.

The video prompt is also exact.

```text
# references/loop-and-critics.md:60-64
You are a strict film editor seeing this video for the first time.
Rate it from 1 to 10. Strong reference films in this style rate about [8.5].
Score separately: first frame, composition, light, color, motion and transitions, pacing,
and sound (write "not reviewed" if you cannot hear it).
List the 5 weakest moments with timecodes, what is wrong and what to change.
```

The video prompt sets a different role: a strict film editor. It uses a 1 to 10 scale. It states that strong reference films in this style rate about 8.5. It asks for separate scores for the first frame, composition, light, colour, motion and transitions, pacing, and sound. The sound line has an explicit escape: write "not reviewed" if the critic cannot hear it. The critic then lists the five weakest moments with timecodes, the fault and the change.

The zero-context rule has a reason. A critic that knows the brief may score what the agent tried to do. A critic that knows the code may score the effort. A critic that knows the builder's score may anchor on it. The skill removes all three cues so the critic scores the visible result. The source also admits that critics share part of the model bias (`references/target-and-bar.md:65`). The isolation removes context leakage, not training bias.

```mermaid
sequenceDiagram
  participant A as Agent
  participant C1 as Critic one
  participant C2 as Critic two
  A->>C1: images and rubric only
  A->>C2: images and rubric only
  C1-->>A: per dimension scores and gaps
  C2-->>A: per dimension scores and gaps
  A->>A: median per dimension
  A->>A: add critic if disagreement is high
  A->>A: apply calibration offset
```

**Aha:** The critic prompt defines 100 as indistinguishability, not as a perfect match. That single sentence converts the goal into a perceptual test. The agent never needs a mathematical similarity function to apply the bar. The critic answers the only question that matters: can a viewer tell which image is the reference? The score is still an opinion, but the question is well formed.

## The colour check computation

The colour check catches a common failure before the user has to name it. The source says "too grey" is the most common feedback on 3D builds, and the check should run every round (`references/loop-and-critics.md:72`). The check uses Python, Pillow and NumPy. Both images need the same aspect ratio. The resize size changes if the aspect ratio is not 16:9 (`references/target-and-bar.md:79`).

```text
# references/target-and-bar.md:82-101
# usage: python color_check.py reference.png render.png
import sys
import numpy as np
from PIL import Image

def cells(path, grid=4):
    img = Image.open(path).convert("RGB").resize((256, 144)).convert("HSV")
    hsv = np.asarray(img).astype(float) / 255.0
    h, w = hsv.shape[:2]
    out = []
    for y in range(grid):
        for x in range(grid):
            c = hsv[y * h // grid:(y + 1) * h // grid, x * w // grid:(x + 1) * w // grid]
            out.append((c[..., 1].mean(), c[..., 2].mean()))
    return np.array(out)

d = cells(sys.argv[2]) - cells(sys.argv[1])
for name, col in (("saturation", 0), ("brightness", 1)):
    worst = d[np.abs(d[:, col]).argmax(), col]
    print(f"{name}: mean delta {d[:, col].mean():+.3f}, worst cell {worst:+.3f}")
```

The function `cells(path, grid=4)` opens the image and converts it to red, green and blue (RGB). It resizes the image to 256 by 144 pixels and converts it to hue, saturation and value (HSV). Hue is the colour family. Saturation is the colour intensity. Value is the brightness. The array is converted to float and divided by 255, so every channel is in the range 0 to 1.

The code reads the height and width. It loops over four rows and four columns. For each cell, it slices the matching block of the image. It computes the mean of channel 1, which is saturation, and the mean of channel 2, which is value or brightness. It appends the pair to a list. It returns a NumPy array of 16 pairs. With a 256 by 144 resize and a 4 by 4 grid, each cell is 64 by 36 pixels.

The difference line is `d = cells(sys.argv[2]) - cells(sys.argv[1])`. The second argument is the render. The first argument is the reference. The difference is therefore render minus reference. A negative saturation delta means the render is greyer than the reference (`references/target-and-bar.md:104`). A positive saturation delta means the render is more saturated. The same sign logic applies to brightness.

The loop prints two lines, one for saturation and one for brightness. For each line, it finds the cell with the largest absolute delta. It prints the mean delta across all 16 cells and the worst cell delta, both with a sign and three decimal places. The mean shows the overall drift. The worst cell shows the local failure. A grey sky cannot hide behind a saturated foreground, because the worst cell reports it.

```mermaid
flowchart LR
  A["Reference image"] --> B["Resize to 256 by 144 and convert to HSV"]
  R["Render image"] --> B
  B --> C["Split into 4 by 4 cells"]
  C --> D["Mean saturation and brightness per cell"]
  D --> E["Render minus reference"]
  E --> F["Mean delta and worst cell"]
```

The check has limits. It compares per-cell means, not structure. A render with the same mean colour and a different composition can pass. It uses brightness in HSV, not a perceptual luminance. It requires the same aspect ratio before the resize. It does not align the two images. It is a fast signal for colour drift, not a similarity metric. [`04-limits-and-comparison.md`](04-limits-and-comparison.md) lists these limits.

**Aha:** The sign convention makes the output actionable. A negative saturation delta is not an abstract number. It says the render is greyer than the reference. The worst-cell report turns a global average into a local target. The agent can then fix the sky or the ground, not repaint the whole scene. The check is cheap enough to run every round, so the user does not have to repeat "too grey".

## The side-by-side filter graph

The comparison image is the input to the critic and to the user. The skill gives the command in the harness section.

```text
# SKILL.md:77-77
Before round 1, build the harness: a fixed camera preset per shot, a still renderer and a color check. For side-by-side images use `scripts/side-by-side.mjs` from this skill (Node 18+ and ffmpeg): `node <skill>/scripts/side-by-side.mjs --out cook/compare/r01/all.jpg cook/refs/R01.png cook/stills/r01/R01.png ...`. Every round reuses the harness.
```

The script builds one image for all shots. Each pair becomes one row. The reference is left and the render is right. The graph construction is the core.

```text
# scripts/side-by-side.mjs:59-67
for (let r = 0; r < rows; r++) {
  graph.push(`[c${2 * r}][c${2 * r + 1}]hstack=inputs=2[row${r}]`);
}
if (rows === 1) {
  graph.push('[row0]null[outv]');
} else {
  const all = Array.from({ length: rows }, (_, r) => `[row${r}]`).join('');
  graph.push(`${all}vstack=inputs=${rows}[outv]`);
}
```

The loop takes cell `c0` and cell `c1` for the first row, `c2` and `c3` for the second row, and so on. It applies `hstack=inputs=2` to each pair. If there is one row, it applies `null` to give the final output label. If there are several rows, it concatenates all row labels and applies `vstack=inputs=N`. The result is one image with one row per shot.

The cell preparation is the other half. Each input is scaled to fit the cell without a shape change, then padded with black and centred (`scripts/side-by-side.mjs:52-58`). The left and right sides keep their own aspect ratios. The cell box is the common frame. A critic can compare the two sides without a distortion artefact.

The one-image format also supports the critic prompt. The prompt says "each image shows a reference on the left and a render on the right" and asks for the single weakest area across all images (`references/loop-and-critics.md:44-50`). One comparison file per round gives the critic every shot in one view.

## The Stop check

The Stop check is the loop condition. It runs at the end of every round. The agent stops only when all three conditions hold.

```text
# SKILL.md:102-109
## Stop check

Stop only when all of these are true:
- Every dimension in every shot meets the bar, by critic median after calibration.
- The time floor is reached (capped jobs have no floor).
- The user approved the stills, and the final deliverable is rendered and its file checked.

Done before the floor means the bar was read too low. Reread the references at full size, check far distance, color and the weakest shot, and start another round. If a hard cap or a usage stop comes first, finish the round, log it and report plainly what is still below the bar.
```

The first condition is visual. Every dimension in every shot must meet the bar. The score is the critic median after calibration. The agent's own score does not decide (`SKILL.md:115`). The second condition is temporal. The time floor must be reached. A capped job has no floor (`SKILL.md:106`). The third condition is procedural. The user must approve the stills. The final deliverable must be rendered. The file must be checked (`SKILL.md:107`).

The conjunction is the mechanism. A single false condition sends the agent back to the round. The default state is continue, not stop. That is why the skill says "Never stop when it first works" (`SKILL.md:90`). A first working version fails the bar, the floor or both.

If the bar looks met before the floor, the skill says the bar was read too low. The agent rereads the references at full size. It checks far distance, colour and the weakest shot. It starts another round (`SKILL.md:109`). This rule turns early completion into evidence of a weak reading, not evidence of speed.

If a hard cap or a usage stop arrives first, the agent finishes the round, logs it and reports plainly what is still below the bar (`SKILL.md:109`). The report must not claim a check that was not run, or a number that was not measured (`SKILL.md:117`).

```mermaid
flowchart TD
  Start["Start"] --> Round["Round"]
  Round --> Check["Stop check"]
  Check -->|"any condition false"| Round
  Check -->|"all three true"| Ship["Ship"]
  Check -->|"cap or usage stop"| Cap["Cap report"]
  Ship --> End["End"]
  Cap --> End
```

**Aha:** The Stop check is a conjunction of three different evidence types. One is a calibrated opinion from critics. One is a clock. One is a human approval plus a file check. No single actor can satisfy all three alone. The critic cannot approve the render. The user cannot raise the critic median. The clock cannot check the file. The conjunction forces the loop to keep all three authorities in agreement before it ends.

The next chapter follows the same mechanism from the workflow side. It shows how a person starts a run and how an agent resumes after a reset. It shows how feedback enters the loop, how usage is paced, and how the final file is shipped.
