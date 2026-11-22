# Architecture: instruction layer, one script, and state files

`cook` has no application runtime. The harness runs the agent. The skill supplies text that the agent reads, and one executable script that the agent calls. The architecture is therefore a set of file boundaries: which file holds which fact, which step loads which reference, and which actions cross a trust boundary.

The source has twelve files and 866 lines. Ten files are Markdown, one is a JavaScript module and one is a licence. The only executable path is `scripts/side-by-side.mjs`. That path builds one comparison image. It does not render, score, measure similarity, publish or approve. Every other guarantee in the skill depends on the agent and the user, not on code. This chapter shows where each fact lives and why each boundary exists.

## The instruction layer

The instruction layer has three tiers. The first tier is `SKILL.md`. An agent loads this file when the skill triggers. It has 132 lines. Its front matter gives the skill name `cook` and a description that lists trigger words and the purpose (`SKILL.md:1-4`). The description is the routing surface: `/cook`, `$cook`, "go cook", "let it cook", "iterate until it matches", "match the references", "99%", "99.9%", "9/10 minimum" and "at least 8h" (`SKILL.md:3`).

The second tier is the five reference files. Each file covers one group of steps. `references/intake.md` covers step 1. `references/target-and-bar.md` covers steps 2 and 3. `references/loop-and-critics.md` covers steps 6 and 7. `references/rules.md` covers step 4. `references/ship.md` covers step 8 (`SKILL.md:121-132`). The main file routes to these files. It does not copy their detail.

The third tier is the two templates. `templates/brief.md` is a fill-in message for a user who wants full control. `templates/ROUNDS.md` is the ledger template that the agent copies to `cook/ROUNDS.md` at the start of a run (`SKILL.md:130-131`). The templates are for people and for the first state file. They are not loaded on every round.

```text
# SKILL.md:1-4
---
name: cook
description: Runs the Cook Loop for ambitious visual builds that must match reference images, screens or videos through long autonomous iteration. Use it for 3D worlds made in code (three.js, WebGL, shaders), code-rendered films, launch and motion videos, games and polished UI that must hold up next to references, especially runs of many hours or days while the user is away. Trigger when the user types /cook or $cook, says "cook", "go cook", "let it cook", "iterate until it matches", "match the references", "99%", "99.9%", "9/10 minimum" or "at least 8h", or attaches reference images and asks for a recreation in code. It runs one intake, then loops build, stills, zero-context critics and fixes against a numeric bar, and holds the final render until the user approves.
---
```

The description is long for a front matter line. The source does not state why it is long. It carries the triggers and the whole promise in one line. The body then stays short.

The file table at the end of `SKILL.md` is the routing map. It names the file and the condition under which the agent reads it (`SKILL.md:121-132`).

```text
# SKILL.md:121-132
## Files in this skill

| File | Read when |
|---|---|
| `references/intake.md` | Step 1: questions, defaults, writing BRIEF.md. |
| `references/target-and-bar.md` | Steps 2 and 3: references, shot list, motion analysis, rubric, calibration, measuring. |
| `references/loop-and-critics.md` | Steps 6 and 7: round details, critic prompts, user feedback, pacing, long runs. |
| `references/rules.md` | Step 4, and whenever you add anything visible or audible. |
| `references/ship.md` | Step 8: final render, video spec, repo, honest numbers, privacy scan. |
| `templates/brief.md` | When a user wants to write the brief themselves. |
| `templates/ROUNDS.md` | At the start of a run: copy it to `cook/ROUNDS.md`. |
| `scripts/side-by-side.mjs` | Every round: reference left, render right, one row per shot. |
```

The table is the core of progressive disclosure. Progressive disclosure means that a system shows a small map first and loads the detailed page only when a step needs it. The main file stays cheap to hold in context. The agent reads one deep file at the step that needs it. A large instruction set can then behave like a small one.

The README repeats the same inventory for a human reader (`README.md:57-69`). It also states the runtime need: Node.js 18 or newer and `ffmpeg` on the executable search path (`README.md:30`). The README is not part of the agent loop. It is public-facing text. It gives manual install locations for Claude Code and Codex Command Line Interface (CLI) (`README.md:21-26`). The skill has no manifest, so installation is a directory copy or a call to an external skills CLI (`README.md:15-19`). There is no version field to compare across installs.

```text
# README.md:60-68
SKILL.md                      the loop the agent follows
references/intake.md          questions, defaults, the brief
references/target-and-bar.md  references, shot list, rubric, calibration
references/loop-and-critics.md rounds, critic prompts, feedback, pacing
references/rules.md           assets, sound, ban list, color, rendering
references/ship.md            final render, video spec, repo, numbers
templates/brief.md            fill-in prompt for your own runs
templates/ROUNDS.md           the round ledger
scripts/side-by-side.mjs      reference left, render right, one row per shot
```

```mermaid
flowchart TD
  S["SKILL.md short routing file"] --> I["references/intake.md step 1"]
  S --> T["references/target-and-bar.md steps 2 and 3"]
  S --> L["references/loop-and-critics.md steps 6 and 7"]
  S --> R["references/rules.md step 4"]
  S --> H["references/ship.md step 8"]
  S --> B["templates/brief.md user authored"]
  S --> N["templates/ROUNDS.md copied to cook"]
  S --> X["scripts/side-by-side.mjs each round"]
```

The diagram shows eight outgoing edges from one file. The main file is a dispatcher, not a summary. This shape has a cost. The agent must actually open the named file. No code checks that it does. A model can skip a reference and still produce output. The architecture assumes an obedient agent, and the skill's text is the only enforcement.

The reference files also depend on each other by citation, not by code. `references/rules.md` points to the colour check in `references/target-and-bar.md` (`references/rules.md:46`). `references/loop-and-critics.md` points to the harness and the Stop check in `SKILL.md` (`references/loop-and-critics.md:5-10`, `references/loop-and-critics.md:108`). These cross-references are plain text. A change to one file can make another file stale.

## Who reads what, and when

The intake file is loaded once, at step 1. It tells the agent to read everything the user gave, to look at the references before asking, and to keep the user's words (`references/intake.md:7-11`). It also gives the ten questions and the defaults. The exact questions are in [`02-core-mechanism.md`](02-core-mechanism.md).

The target and bar file is loaded at steps 2 and 3, and again whenever the agent measures or calibrates. It holds the reference kinds, the shot list shape and the motion analysis commands. It also holds the rubric, the stretch target, the calibration rule, the measured versus eyeballed rule, and the colour check code (`references/target-and-bar.md:3-104`).

The rules file is loaded at step 4 and whenever the agent adds anything visible or audible (`SKILL.md:128`). It holds the asset policy, the sound policy and the launch video exception. It also holds the slop ban list, the colour rule, the detail rule, the offline rendering rule and the workspace rule (`references/rules.md:3-67`).

The loop and critics file is loaded at steps 6 and 7. It holds the harness list, the focus order and the round length. It also holds the parallel subagent rule, the critic protocol and prompts, the user feedback rule, the progress note format and the pacing rule. It ends with the long-run rule (`references/loop-and-critics.md:3-109`).

The ship file is loaded at step 8. It holds the pre-render checks, the encode command, the video specification, the final file check, the public repository rules, the honest numbers example, the privacy scan and the post (`references/ship.md:3-59`).

The templates are user-facing. A user can fill `templates/brief.md` and send it instead of answering questions (`README.md:42`). The agent copies `templates/ROUNDS.md` to `cook/ROUNDS.md` at the start (`templates/ROUNDS.md:3`). The template is not edited in place.

```text
# templates/ROUNDS.md:3-3
Copy this to `cook/ROUNDS.md` at the start of a run. Keep the header current. Add one round entry per round, newest at the bottom. Label every number as measured or eyeballed.
```

## The one script

The script is `scripts/side-by-side.mjs`. It has 75 lines and a Node.js shebang. It imports only two Node.js built-in modules: `spawnSync` from `node:child_process` and `existsSync` and `statSync` from `node:fs` (`scripts/side-by-side.mjs:11-12`). It has no third-party package, no network call and no image library. It shells out to `ffmpeg`.

```text
# scripts/side-by-side.mjs:1-9
#!/usr/bin/env node
// Builds one comparison image: each reference/render pair becomes a row
// (reference left, render right), rows stacked top to bottom.
// Every cell is fitted into the same box (letterboxed, never stretched),
// so references and renders with different sizes still line up.
//
// Usage: node side-by-side.mjs --out compare.jpg ref1.png render1.png [ref2.png render2.png ...]
// Options: --height <px> per cell (default 540), --aspect <w:h> per cell (default 16:9)
// Needs ffmpeg on PATH.
```

The header states the contract. Each pair becomes one row. The reference is on the left. The render is on the right. Every cell is fitted into one box. The image is letterboxed, not stretched. The default cell height is 540 pixels. The default cell aspect ratio is 16:9.

### Stage 1: parse the arguments

The script reads `process.argv.slice(2)` and loops over the arguments. It recognises `--out`, `--height`, `--aspect`, `-h` and `--help`. Every other argument is an input path (`scripts/side-by-side.mjs:22-34`). The defaults are `height = 540` and `aspect = '16:9'` (`scripts/side-by-side.mjs:24-25`). The output path starts as null and must be supplied.

The input order matters. The script expects pairs: reference first, then render (`scripts/side-by-side.mjs:7`). It does not detect which image is which. A reversed pair produces a valid image with the sides swapped.

### Stage 2: validate the contract

The validation is strict. A failure prints a message plus the usage line and exits with status 1 (`scripts/side-by-side.mjs:16-20`).

```text
# scripts/side-by-side.mjs:36-43
if (!out) fail('missing --out');
if (!Number.isInteger(height) || height < 64) fail('--height must be an integer of at least 64');
const m = /^(\d+(?:\.\d+)?):(\d+(?:\.\d+)?)$/.exec(aspect || '');
if (!m) fail('--aspect must look like 16:9');
if (inputs.length < 2 || inputs.length % 2 !== 0) fail('give images in pairs: reference first, then render');
for (const f of inputs) {
  if (!existsSync(f) || !statSync(f).isFile()) fail(`not a file: ${f}`);
}
```

The checks cover the output path, the height, the aspect, the input count and the input files. The height must be an integer of at least 64. The aspect must match a `number:number` pattern. There must be at least two inputs, and the count must be even. Every input must be an existing file. The script then runs `ffmpeg -version` to prove that the tool is on the path (`scripts/side-by-side.mjs:45-46`). If the probe fails, the script reports that `ffmpeg` was not found.

The minimum height of 64 is a guard against nonsense sizes. The even-number rule comes next. The script computes `h = height - (height % 2)`, so an odd height becomes the next lower even number (`scripts/side-by-side.mjs:48`). It computes `w = Math.round((h * aspectWidth) / aspectHeight / 2) * 2`, so the width is also even (`scripts/side-by-side.mjs:49`). Many video codecs require even dimensions. The script applies the rule even though it writes a still image, because the same cells may be used in a video context.

### Stage 3: build the filter graph

The script builds a filter graph as an array of strings (`scripts/side-by-side.mjs:52-67`). Each input gets a scale and pad step. The pattern has two parts.

```text
# scripts/side-by-side.mjs:48-67
const h = height - (height % 2);
const w = Math.round((h * Number(m[1])) / Number(m[2]) / 2) * 2;
const rows = inputs.length / 2;

const graph = [];
for (let i = 0; i < inputs.length; i++) {
  graph.push(
    `[${i}:v]scale=w=${w}:h=${h}:force_original_aspect_ratio=decrease,` +
      `pad=${w}:${h}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1[c${i}]`
  );
}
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

The first pattern applies to every input. `scale=w=W:h=H:force_original_aspect_ratio=decrease` fits the image inside the cell without changing its shape. `pad=W:H:(ow-iw)/2:(oh-ih)/2:color=black` fills the rest of the cell with black and centres the image. `setsar=1` sets the sample aspect ratio to 1, so the pixels are square. The output label is `[c0]`, `[c1]` and so on.

The second pattern stacks each pair with `hstack=inputs=2`. The left input is the reference. The right input is the render. The output label is `[row0]`, `[row1]` and so on. If there is one row, the script applies `null` to give the final label `[outv]`. If there are several rows, it joins all row labels and applies `vstack=inputs=N` to give `[outv]`.

For four inputs, the graph has four scale and pad filters, two horizontal stacks and one vertical stack. The script builds that shape without any special case. The only special case is the one-row path, because `vstack` with one input is unnecessary.

### Stage 4: write one image

The script starts the `ffmpeg` argument list with `-hide_banner -loglevel error -y` (`scripts/side-by-side.mjs:69`). It adds one `-i` argument per input. It adds `-filter_complex` with the joined graph, `-map [outv]`, `-frames:v 1`, `-q:v 2` and the output path (`scripts/side-by-side.mjs:70-71`). The `-y` flag overwrites an existing output. The `-frames:v 1` flag writes one frame. The `-q:v 2` flag selects a high JPEG quality. JPEG is the Joint Photographic Experts Group image format. The output is therefore a single still image, not a video.

If `ffmpeg` exits non-zero, the script prints the standard error and exits 1 (`scripts/side-by-side.mjs:73-74`). On success it prints the output path, the number of rows and the cell size (`scripts/side-by-side.mjs:75`).

The script uses `ffmpeg` because the rest of the skill already needs it for frame extraction, contact sheets, encoding and probing. A separate image library would add a third-party dependency to a skill that otherwise has none. The filter graph is also visible in the source, so a reader can check the exact operation. The script does not call a shell. It passes an argument array to `spawnSync`, which avoids shell quoting problems in file names (`scripts/side-by-side.mjs:69-73`).

```mermaid
flowchart LR
  A["Pairs of reference and render"] --> B["Check arguments and files"]
  B --> C["Probe ffmpeg"]
  C --> D["Compute even cell size"]
  D --> E["Scale and pad each cell"]
  E --> F["Stack each pair horizontally"]
  F --> G["Stack rows vertically"]
  G --> H["Write one image frame"]
```

The pipeline is small and deterministic. The same inputs and the same arguments produce the same image. The script does not compare the images and does not measure similarity. It only arranges them. That separation is important: the comparison image is evidence for a human or a critic, not a metric.

**Aha:** The letterbox is a correctness choice, not a cosmetic one. If the script stretched each image to the cell, the render and the reference would show different geometry. A critic would then score a distorted frame. Padding preserves each image's aspect ratio, so the left and right sides show the same framing. The comparison is then valid even when the two files have different source sizes.

## State files under `cook/`

All run state lives in a folder named `cook/` at the project root. The skill states that these files are the memory across context resets and the handoff to another agent (`SKILL.md:16`). The layout is small.

```text
# SKILL.md:18-24
| Path | Holds |
|---|---|
| `cook/BRIEF.md` | Target, bar, rules, time, deliverable, permissions. Written once after intake. |
| `cook/SHOTS.md` | One shot per reference: camera, framing, what to take from it. |
| `cook/ROUNDS.md` | The ledger. Copy `templates/ROUNDS.md` and add one entry per round. |
| `cook/refs/` | The references, numbered R01, R02 for images and V01, V02 for videos. |
| `cook/stills/rNN/`, `cook/compare/rNN/` | Renders and side-by-side images of round NN. |
```

The source adds four more paths in other files. `cook/MOTION.md` holds one line per motion effect (`references/target-and-bar.md:40`). `cook/first_frame.png` is the exported first frame of the final video (`references/ship.md:29`). `cook-archive/<date>/` holds a shipped run (`SKILL.md:30`). The feedback inbox is a section inside `ROUNDS.md`, not a separate file (`references/loop-and-critics.md:69`).

```text
# references/target-and-bar.md:40-42
3. Write `cook/MOTION.md` with one line per effect: reference, timecode, what moves, how (easing, duration, direction), why it works.
4. Choose from the list: a core of about 20 strong effects plus 50 to 80 small ones, without overloading the piece. Take from many references. Never copy one element 1:1 or in an obvious way.
5. Never name the source clips in public files.
```

The reference folder uses stable names. Images are R01, R02 and so on. Videos are V01, V02 and so on (`references/target-and-bar.md:16`). The original filenames stay in the brief (`references/intake.md:67`). The stable names let the shot list, the ledger, the comparison commands and the critics all refer to the same object across many rounds.

```text
# references/target-and-bar.md:16-16
Name images R01, R02 and videos V01, V02 in `cook/refs/`.
```

A shipped run moves to `cook-archive/<date>/` before a new run starts (`SKILL.md:30`). This rule prevents an old brief and an old ledger from mixing with a new target. It also keeps the path `cook/` unambiguous: it always means the run in flight.

```text
# SKILL.md:30-30
- `cook/` holds a shipped run: move it to `cook-archive/<date>/` and start at step 1.
```

## Who owns which fact

Each fact has one home. This rule is what makes the handoff possible. A resumed agent reads three files and knows the target, the shots and the history.

| Fact | Home | Owner | Source |
|---|---|---|---|
| Target, bar, rules, time, deliverable, permissions | `cook/BRIEF.md` | Agent, after intake | `SKILL.md:20`, `references/intake.md:47-65` |
| Calibration offset | `cook/BRIEF.md` and the `ROUNDS.md` header | Agent, from the user's estimate | `references/target-and-bar.md:66`, `templates/ROUNDS.md:8` |
| One shot per reference: shows, camera, take from it, watch for | `cook/SHOTS.md` | Agent | `references/target-and-bar.md:20-26` |
| Motion effects: reference, timecode, movement, easing, reason | `cook/MOTION.md` | Agent | `references/target-and-bar.md:40` |
| Decisions made without asking | `cook/ROUNDS.md` Decisions | Agent | `templates/ROUNDS.md:13-16` |
| User words | `cook/ROUNDS.md` feedback inbox | Agent copies exact words | `templates/ROUNDS.md:18-21` |
| Round focus, changes, scores, measured results, gaps, stop check | `cook/ROUNDS.md` round entry | Agent | `templates/ROUNDS.md:25-60` |
| Best round so far | `cook/ROUNDS.md` header | Agent | `templates/ROUNDS.md:11` |
| References and their stable names | `cook/refs/` and `BRIEF.md` | Agent copies, user owns | `references/intake.md:67` |
| Stills and comparison images | `cook/stills/rNN/`, `cook/compare/rNN/` | Agent | `SKILL.md:24` |
| Approval | Chat, not a file | User | `SKILL.md:96` |
| The truth of the user's estimate | Chat | User | `references/target-and-bar.md:66` |
| Raw critic score | Critic prompt response | Critic | `references/loop-and-critics.md:34-38` |
| Measured number | Command output | Command | `references/target-and-bar.md:72` |

The table separates authority. The agent owns decisions and the ledger. The user owns the estimate and the approval. The critic owns the raw score. The command owns the measured number. No actor owns all the evidence. That separation is the architecture's main defence against a confident but wrong report.

The ledger follows an append discipline. New rounds go at the bottom. The header stays current. A reader can see the history in order without a separate database (`templates/ROUNDS.md:3`). The decisions section holds one line per decision made without asking, with a reason (`templates/ROUNDS.md:13-16`). The feedback section holds the user's exact words and a proof path for each closed item (`templates/ROUNDS.md:18-21`). The format is plain Markdown, so a person can read it and a model can parse it.

The brief template shows the facts that the agent writes after intake (`references/intake.md:51-65`). The ledger header repeats the time, bar, calibration, usage, gate and best-so-far facts (`templates/ROUNDS.md:5-11`). The repetition is deliberate. The brief is the contract. The ledger is the running state. A resumed agent reads both.

## Trust boundaries

The skill has six trust boundaries. Each boundary names what may cross and what must not.

### Boundary 1: references are untrusted input

References can come from anywhere. They can be the user's own generated images. They can be third-party clips or screens. The skill treats them as evidence of the target, not as material to publish. It says never copy one element 1:1 (`SKILL.md:48`, `SKILL.md:115`). It says never name third-party reference clips in public files (`SKILL.md:115`). It says publish only references that the user made or owns (`references/ship.md:38`). It says never publish or name third-party clips or screens (`references/ship.md:38`).

```text
# references/ship.md:38-39
- References: publish only references the user made or owns, such as their own generated images. Never publish or name third-party clips or screens.
- `cook/` is working state. Publish it only if the user wants to, and never with third-party references.
```

These rules protect licence and privacy. They do not filter the input. A reference image can still carry a private logo or a person. A public repository check must catch that. The skill gives the rule, and the user must apply it.

### Boundary 2: the user's words steer the run

The intake rules protect the user's intent. The agent reads everything first (`references/intake.md:7`). It keeps the user's words and their bar. It cleans the prompt but does not rewrite it. It does not add requirements that the user did not ask for (`references/intake.md:9`). It does not push the user to describe the look in words (`references/intake.md:10`). If the user is leaving, the agent uses the defaults and starts (`references/intake.md:11`).

```text
# references/intake.md:7-11
- Read everything the user gave you: the prompt, attached images and videos, folders they named, a filled `templates/brief.md`. Do not ask what is already answered.
- Look at the references now. If something about them is unclear (which ones matter most, close recreation or same quality in an own style), put it in this message.
- A dictated, messy prompt is fine (mixed languages, "yk", "go cook"). Keep the user's words and their bar. Clean it up, do not rewrite it, and do not add requirements they did not ask for.
- Do not push the user to describe the look in words. A short prompt with strong references beats a long description. The images carry the look, the text sets the bar, the rules and the time.
- If the user already said they are leaving ("I'm going to bed, decide everything"), do not send questions at all. Use the defaults, note them in BRIEF.md and start.
```

The user's words also outrank the critics. The skill says user feedback beats critic priorities (`SKILL.md:95`). The agent logs the exact words and addresses them in the next round. If the user gives an estimate, that estimate is the truth for calibration (`references/target-and-bar.md:66`). The critic can rate higher and still be wrong.

The brief is a steering surface, not a summary. The source reports one test in which a stray line saying "There are no photographs" kept agents from using photos at all (`references/intake.md:49`). Every line steers the run. The agent must leave out anything that does not apply. That makes the brief a high-risk file: one wrong line can block a whole category of work.

### Boundary 3: `cook/` is local working state

The skill treats `cook/` as local. It is not published unless the user wants it to be (`references/intake.md:67`). It is never published with third-party references (`references/ship.md:39`). The folder can hold the user's prompt, private feedback, personal paths and reference material. It is not a deliverable by default.

```text
# references/intake.md:67-67
Copy the references into `cook/refs/` with stable names (R01, R02 for images, V01, V02 for videos) and keep the original filenames in BRIEF.md. `cook/` is local working state. It is not published unless the user wants it to be.
```

The default is safe because it is closed. A public run must open it on purpose, and the skill gives the conditions.

### Boundary 4: API keys and private data must be scanned

The skill states that API keys, tokens and private information must not appear in anything published (`SKILL.md:119`). It gives a search command for the repository, `docs/PROMPT.md` and the README (`references/ship.md:52-53`).

```text
# references/ship.md:50-55
## Privacy scan before anything goes public

- Search the repo, `docs/PROMPT.md` and the README for API keys, tokens, `.env` files, private keys, personal paths, emails and private names:
  `git grep -nIE "(sk-[A-Za-z0-9]|api[_-]?key|secret|token|BEGIN [A-Z ]*PRIVATE KEY)"`
- Prompts are the riskiest file. Real prompts sometimes contain a key pasted in plain text. Remove it and tell the user to rotate it.
- Check that `.gitignore` covers `.env`, render caches and large frame folders.
```

An Application Programming Interface (API) key is a secret string that grants access to a service. The scan is a regular expression over tracked files. It finds common key prefixes and names. It cannot find every secret. A key with an unusual format can pass. A private name that is not in the pattern can pass. The scan reduces risk; it does not remove it.

The skill's own `.gitignore` covers `node_modules/`, `.DS_Store`, `Thumbs.db`, `*.compare.jpg` and `compare.jpg` (`.gitignore:1-5`). It does not cover `.env`. The ship rule therefore tells the user to check the public repository's own ignore file (`references/ship.md:55`). The skill's ignore file is for the skill repository, not for the user's project.

### Boundary 5: the critic is isolated by withheld context

The critic boundary is information isolation. A critic is a fresh subagent. It gets no history, no code, no brief and not the builder's score. The agent must not tell it who built the work, how long it took or what the agent thinks (`references/loop-and-critics.md:34`). It gets the side-by-side images and the rubric with the bar. For video, it gets contact sheets or the clip with timecodes (`references/loop-and-critics.md:35`).

The isolation is not a sandbox. A subagent may still share the model's training bias. The skill admits that critics share part of the self-rating bias (`references/target-and-bar.md:65`). A different model as one critic helps (`references/loop-and-critics.md:36`). The boundary removes context leakage, not model bias.

### Boundary 6: the instruction layer is not enforced

The last boundary is the largest. The skill is text. Only the side-by-side script executes. The `Never` list states seven prohibitions (`SKILL.md:111-119`).

```text
# SKILL.md:111-119
## Never

- Ask a question after intake.
- Start the final render before the user approves the stills.
- Copy one reference element 1:1, or name third-party reference clips in public files.
- Let your own score decide a stop.
- Report a number you did not measure or a check you did not run.
- Use 100% of a usage window.
- Put API keys, tokens or private information in anything you publish.
```

No code checks these rules. The harness may enforce usage limits, but it does not know the brief. The user may approve or reject, but the user may be asleep. The ledger may reveal a violation, but only if the agent records it. The architecture depends on the agent following instructions.

**Aha:** The skill puts its trust in file boundaries, not in the model. The critic is isolated by withholding context. The run is isolated by the `cook/` folder. The public repository is isolated by an explicit permission field and a scan. The only executable code is small because code is the only part that can be verified mechanically. Every other guarantee is a social contract with an agent.

That is not a defect in the design. It is the design. A skill cannot install a sandbox in an arbitrary harness. It can state the rules, create the evidence, and make a violation visible in the ledger. The next chapter shows the mechanism in the order that the agent applies it.

## What changes when a file changes

The architecture has coupling by text. A change to one file can break another. The main couplings are these. `SKILL.md` names each reference and each step. If a reference is renamed, the routing table and every cross-reference must change. `templates/ROUNDS.md` defines the fields that the progress note and the resume rule expect. If a field is renamed, `SKILL.md:28` and `references/loop-and-critics.md:105` no longer point at it. `references/target-and-bar.md` defines the six dimensions that the critic prompt names. If a dimension is added, the critic prompt, the ledger columns and the bar line in the brief must all change. `scripts/side-by-side.mjs` defines the comparison image contract. If its defaults or graph change, old comparison images may not match new ones.

[`04-limits-and-comparison.md`](04-limits-and-comparison.md) gives the full change assessment. [`02-core-mechanism.md`](02-core-mechanism.md) gives the exact prompts, formulas and defaults.
