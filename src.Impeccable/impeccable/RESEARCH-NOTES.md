# Impeccable: research notes (working file, not the exploration)

Status: source read complete. This file holds the verified understanding used to
seed the later exploration. It is not the final document and does not follow the
documentation directive's page structure.

Source: /Volumes/OutsideSSD/GitSources/src.aidesign/impeccable
Remote: git@github.com:pbakaus/impeccable.git
Commit: c4cd1924c (Merge pull request #1426, release 4.9.0)
Engine version: 0.1.23
Skill and CLI version: 4.9.0
Extension version: 1.4.0
Commits: 2,944. First commit 2025-11-15.
License: Apache 2.0.

---

## 1. What the product is

Impeccable is a design skill for AI coding agents. It gives an agent:

1. A shared design vocabulary: 24 command rows (`bolder`, `quieter`, `critique`,
   `audit`, `polish`, `live`, ...). 23 are design commands; `craft` is a
   deprecated alias.
2. Deterministic anti-pattern detection: 62 built-in rules. 31 are `quality`
   rules, 31 are `slop` rules. 16 carry `advisory` severity, 2 carry `error`,
   the rest default to `warning`.
3. Context files written into the user's project: `PRODUCT.md`, `DESIGN.md`,
   `.impeccable/` state.

Supported harnesses (21 provider configs): Claude Code, Cursor, Gemini CLI,
Codex CLI, GitHub Copilot, Kiro, OpenCode, Pi, Oh My Pi (omp), Qoder, Trae,
Trae China, Rovo Dev, Mistral Vibe, Veto, Grok Build, Google Antigravity,
Hermes Agent, Devin, DeepSeek Harness, and Replit Agent via `.agents`.

## 2. Three delivery surfaces, one rule core

| Surface | How it runs | Code |
|---|---|---|
| Agent skill | Markdown instructions. The agent runs `<skill>/scripts/impeccable <verb>`. | `skill/` generated into 20 harness folders |
| Engine binary | One static Rust binary per platform. No Node at runtime. | `crates/` |
| Browser | The same Rust rules compiled to WebAssembly for the Chrome extension, live overlay, and site. | `crates/core` -> `crates/wasm` -> `crates/bundle` |

The launcher `skill/scripts/impeccable` is a POSIX shell script. It finds a
binary in this order: `IMPECCABLE_BIN`, the sibling `scripts/bin/<os>-<arch>/`,
`~/.impeccable/bin/`, the version-pinned cache, `impeccable` on PATH, then a
checksum-verified download. It uses `engine-probe` (prints
`impeccable-engine <version>`) to tell this engine from the retired 3.x npm
command-line interface (CLI).

The npm package `impeccable` (`cli/bin/cli.js`) is only a locator and exec
shim. It resolves the platform package `@impeccable/cli-<os>-<arch>` or the
cache, verifies SHA-256 (Secure Hash Algorithm, 256-bit) against
`skill/scripts/engine-checksums.txt`, and execs the binary. `--version` is
answered by the shim with the npm package version.

## 3. Repository map: source, generated, gitignored

### Source of truth

- `skill/SKILL.src.md`, `skill/reference/*.md` (44 files), `skill/agents/*.md`
  (4 subagent definitions), `skill/scripts/` (launcher, page JavaScript,
  `command-metadata.json`, `VERSION`), `skill/hermes-plugin/`.
- `scripts/` build and release tooling (`build.js`, `lib/transformers/*`).
- `crates/` the Rust workspace.
- `browser-bundle/*.js` hand-written page JavaScript.
- `extension/` Chrome extension shell (manifest, service worker, content
  script, popup, devtools, offscreen, shared CSS).
- `cli/` npm shim and platform package templates.
- `ui/component-review`, `vscode/`, `demos/`, `tests/`, `docs/`.
- `.claude-plugin/`, `.cursor-plugin/marketplace.json`, `.github/workflows/`.

### Generated and tracked (installability)

20 root harness folders: `.agent/`, `.agents/`, `.claude/`, `.cursor/`,
`.devin/`, `.dsh/`, `.gemini/`, `.github/skills|agents|hooks/`, `.grok/`,
`.hermes/`, `.kiro/`, `.omp/`, `.opencode/`, `.pi/`, `.qoder/`, `.rovodev/`,
`.trae/`, `.trae-cn/`, `.vibe/`, `.veto/`; plus `plugin/` and
`cursor-plugin/`. `.codex/` holds only `hooks.json`; Codex skill output stays
in `dist/` because Codex no longer reads `.codex/skills`.

Each provider copy holds about 58 to 63 files: `SKILL.md`, 44 references,
4 degraded agent role files, and 11 scripts. Total generated footprint is
about 51 MB.

Tracked generated files also include:
- `crates/live/assets/detect-antipatterns-browser.js` (3.1 MB, one line).
- `crates/live/assets/antipatterns.json` (the rule registry).
- `tests/oracle/golden/**` (1,372 files).
- `tests/oracle/vectors/calls/**` (16,058 recorded calls, about 5.7 MB).

### Generated and gitignored

- `dist/`, `build/`.
- `extension/detector/` (5 files: `snapshot.js`, `overlay.js`, `core.js`,
  `core_bg.wasm`, `antipatterns.json`).
- `skill/scripts/bin/` and every provider `scripts/bin/` (engine binaries).

## 4. Why the same skill appears in many files

One canonical source:
`skill/SKILL.src.md` plus `skill/reference/*.md` plus `skill/agents/*.md`.

`scripts/build.js` calls `scripts/lib/transformers/factory.js` once per
provider config in `scripts/lib/transformers/providers.js` (21 configs). Each
transform does these steps:

1. Build provider frontmatter. Only fields the provider supports are emitted.
   Example: Claude Code uses a short `claude-code-description`; Codex puts the
   version under `metadata.version`.
2. Compile provider-conditional blocks (`<claude-code>...</claude-code>`).
3. Replace placeholders:
   - `{{model}}`
   - `{{config_file}}`
   - `{{ask_instruction}}`
   - `{{command_prefix}}` (`/` for most; `$` for Codex and `.agents`)
   - `{{available_commands}}`
   - `{{command_hint}}` (expanded from `command-metadata.json` categories)
   - `{{scripts_path}}` (for example `.claude/skills/impeccable/scripts`)
   - `{{reference_path}}` (agent bodies)
4. Strip evaluation markers `<!-- rule:... -->`.
5. Copy references and scripts.
6. Write provider agents in the provider's format (Markdown, TOML, or
   Copilot `.agent.md`).
7. Write the provider hook manifest (Claude `settings.json`, Cursor
   `hooks.json`, Codex `hooks.json`, GitHub `hooks/impeccable.json`, Grok,
   Gemini).
8. Build `plugin/` from the Claude Code output, `cursor-plugin/` from the
   Cursor output, and the OpenAI plugin from the Codex output.

Why commit generated output:
- `npx skills add pbakaus/impeccable` reads `.agents/skills/impeccable` from
  the GitHub tree.
- The Claude Code marketplace manifest points at `./plugin`.
- Grok installs `pbakaus/impeccable#plugin`.
- GitHub Copilot reads `.github/skills`, `.github/agents`, `.github/hooks`.
- Submodule and direct-clone users read the root harness folders.

The source file is named `SKILL.src.md`, not `SKILL.md`, on purpose. The
`npx skills` tool copies a directory when it finds `SKILL.md`. A source
`SKILL.md` would install unresolved placeholders.

Evidence:
- `.gitattributes` marks every provider tree `linguist-generated`.
- `.github/workflows/sync-generated-output.yml` runs `bun run build:release`
  on `main` and commits drift back to `main`.
- CI runs `git diff --exit-code` on the generated trees.
- `scripts/release.mjs` refuses to tag when the release build changes them.

## 5. The JavaScript: what is generated, hand-written, or vendored

| Kind | Examples | Status |
|---|---|---|
| Generated wasm bundle | `crates/live/assets/detect-antipatterns-browser.js`, `extension/detector/core.js` | Header says `GENERATED -- do not edit`. Built by `cargo xtask bundle`. |
| Generated provider copies | `.claude/skills/.../scripts/*.js` and every other harness copy | Copied verbatim by the build. |
| Hand-written page JavaScript | `browser-bundle/00-header.js` ... `99-footer.js` (10 files) | Source. The DOM probe, snapshot producer, overlay user interface, scan API, extension offscreen core. No rule logic; every decision is a WebAssembly call. |
| Hand-written live JavaScript | `skill/scripts/live-browser*.js`, `live-browser-session.js`, `live-browser-dom.js`, `live-browser-ignores.js` | Source. Served by the live server. |
| Vendored library | `skill/scripts/modern-screenshot.umd.js` | Third-party screenshot library, minified. |
| Build and test tooling | `scripts/*.js`, `*.mjs` | Source. |
| npm shim | `cli/bin/cli.js` | Source. |
| Extension shell | `extension/**` except `detector/` | Source. |
| Test fixtures | `tests/fixtures/**`, `.jsx`, `.tsx`, `.svelte`, `.vue`, `.astro` | Test input. |

The generated bundle is assembled as:
`browser-bundle/*.js` (in fixed order) + wasm-bindgen glue + the WebAssembly
module as base64. `crates/bundle/src/lib.rs` owns the order and the assembly.
`cargo xtask bundle` writes the bundle, the registry JSON, the tracked copies
in `crates/live/assets/`, and the five gitignored extension pieces.
`check_capture_contract()` fails the build if the snapshot property lists and
the rule core disagree.

## 6. The Rust engine: why it exists and how it is built

Commit `e2ff625b6` (2026-09-04): "The Rust engine: one binary replaces every
script and the JS detector, fully open (#714)". 1,676 files changed,
133,110 insertions, 110,024 deletions.

Reasons visible in the code and docs:
1. One runtime for 21 harnesses. No Node, npm, or Python at run time.
2. A static binary per platform (macOS arm64/x64, Linux x64/arm64 musl,
   Windows x64). One implementation, checksum-verified.
3. Speed. The design hook runs this binary on every file edit, so process
   start-up and rule cost matter.
4. One rule implementation shared by the native binary and WebAssembly. The
   extension, live overlay, site, and CLI cannot drift.
5. Determinism. Behavior goldens and function-call vectors pin the output.

The port is byte-for-byte from the old JavaScript engine. The porting guide
says: port the behavior, including bugs; mark odd ports with `// JS-PARITY:`;
never change a threshold, message, or order. This explains:

- `crates/foundation/src/js.rs`: ECMAScript `Number::toString`,
  `toFixed`, `Math.round`, `Math.max/min`, truthiness, UTF-16 indexing,
  JavaScript `\s` and case folding.
- `crates/foundation/src/fdlibm_trig.rs`: the Freely Distributable Math
  Library sine and cosine that the V8 engine uses. Color conversion needs the
  same last-bit values.
- `crates/common/src/jsp.rs`: Node `path` semantics on both platforms.
- `serde_json` `preserve_order`: JSON (JavaScript Object Notation) key order
  is part of the output contract.
- 1,389 `// JS:` provenance annotations.

Test gates:
- `tests/oracle/`: 1,372 verb-level goldens, recorded from the JavaScript
  scripts before they left the tree. Byte-equal is the bar. Reviewed deltas
  live in `DELTAS.md` (607 KB).
- `tests/oracle/vectors/calls/`: 16,058 function-level calls, frozen. They
  cannot be regenerated because the instrumented JavaScript no longer exists.
- `cargo test --workspace`, `bun run test`, and opt-in end-to-end (E2E),
  framework, and model-behavior suites.

Size:
- Rust source: 243,478 lines. Rust tests: 38,070 lines. Total 282,243.
- JavaScript source (excluding generated provider copies): about 74,215 lines.
- Rust is about 3.3 times the JavaScript. Comments and parity helpers account
  for much of the difference.

## 7. The 18 crates

Dependency direction (arrows mean "depends on"):

```
common ──────────────┐
comp                 │
foundation -> core   │
core -> detect -> html, browser
detect, html, browser, core -> cli
context -> comp-verbs, hook, live, skills, account, comp-verbs
core -> wasm -> bundle -> xtask
```

Full graph from `cargo metadata`:

| Crate | Depends on |
|---|---|
| impeccable-common | none |
| impeccable-foundation | none |
| impeccable-comp | none |
| impeccable-core | foundation |
| impeccable-detect | common, core |
| impeccable-html | common, core, detect |
| impeccable-browser | common, core, detect |
| impeccable-context | common, comp, core |
| impeccable-comp-verbs | common, comp, context |
| impeccable-hook | common, comp-verbs, context, core, detect |
| impeccable-live | common, context, core, hook |
| impeccable-skills | common, context, detect |
| impeccable-agents | common |
| impeccable-account | common, context |
| impeccable-bundle | core |
| impeccable-wasm | core, detect, html (optional) |
| impeccable (cli) | all of the above |
| xtask | bundle |

### 7.1 `foundation` (13,442 source lines)

The vocabulary every rule is written against. No file system, process, or
network access. Compiles to WebAssembly.

Modules: `js`, `js_ext_a`, `js_ext_b`, `fdlibm_trig`, `color`, `constants`,
`findings`, `fonts`, `inline_ignores`, `page`, `registry`, `rule_pack`,
`rules/`, `css/`, `browser/`, `vectors/`.

Key items:
- `Finding` with exact JavaScript key order.
- `ANTIPATTERNS`: 62 rules plus `IMMEDIATE_TIER_RULES` for the edit hook.
- `registry::extend`: a rule pack can append rows. Id collisions panic.
  Registration is process-wide and append-only.
- `Dom` trait: the measurement interface over a page. `ElId` is a `u32`;
  0 means null.
- `SnapshotDom`: a serialized page. It answers selectors with a
  Chrome-shaped selector engine. Two facts need a live page: hit tests and
  pixels; they are supplied through `Needs`/`Facts`.
- `FakeDom`: a table-driven test double.
- `RulePack` trait: `check_text`, `check_element_dom`, `check_page_dom`.
- `RulePackSet`: the pair of text/browser pack and static HTML pack.

### 7.2 `core` (78,777 source lines)

The rule logic. Re-exports foundation so callers name one crate. No I/O.

`checks/`: pure checks and shared heuristics.
- `rules`: borders, colors, hover contrast, icon tile, italic serif, hero
  eyebrow, kicker, motion, glow, flat type hierarchy.
- `css_scan`: CSS text scanners (glow, grid background, radial halo, pseudo
  and inset stripes, marquee, pulsing dot, organic clip-path, buried raster).
- `row_stripe`, `html_patterns`, `measures`, `decorative_text`,
  `text_rules`, `text_context`, `embedded_content`, `gradient_geometry`,
  `hard_offset_shadow`.
- `vectors_a`, `vectors_b`: replay arms for the frozen call vectors.

`browser/`: the same rules over the `Dom` trait.
- `driver`: `collect_browser_findings`, the single entry point.
- `element_checks`, `page_checks`, `quality`, `painted`, `visual`,
  `text_collectors`, `hidden_mockup`, `text_layers`, `background`,
  `line_breaks`, `field_label`.

`script_errors`: classifies recoverable React hydration errors, media
`AbortError`, and third-party advertising errors as advisory.
`third_party`: names widget and ad-technology vendors in findings.

The element and document adapters are not in core. Static ones live in
`crates/html`; browser ones live in `crates/core/src/browser`.

### 7.3 `detect` (14,541 source lines)

The `impeccable detect` command, plus the text engine.

- `cli.rs`: flags, targets, stdin, output, exit codes. Exit 0 = clean, 1 =
  a target could not be scanned, 2 = primary findings. Operational failure
  wins over findings.
- `config.rs`: `.impeccable/config.json` and `config.local.json`:
  `ignoreRules`, `ignoreFiles`, `ignoreValues`, `designSystem.enabled`,
  `extensions`, advisory rules.
- `detect_text.rs` and `regex_matchers.rs`: the regex engine for CSS,
  JavaScript XML (JSX), TypeScript XML (TSX), Vue, Svelte, Astro, and other
  non-HTML source. It strips comments, extracts style blocks and CSS-in-JS,
  runs line matchers and page analyzers, dedupes, and applies inline ignores.
- `file_system.rs`: directory walk, import graph, framework detection,
  dev-server port probe.
- `ignores.rs`: `impeccable ignores add-rule|add-file|add-value|remove|clear|
  list`.
- `design_system.rs`: DESIGN.md discovery and source checks.
- `engines.rs`: `HtmlEngine` and `UrlEngine` traits plus `Engines`. This is
  dependency inversion, not engine selection. The binary wires the concrete
  engines.
- `github_annotations.rs`, `list_rules.rs`, `profiler.rs`,
  `project_tokens.rs`, `cdp_endpoint.rs`.

### 7.4 `html` (13,427 source lines)

The static HTML engine. It parses and applies a cascade without a browser.

Pipeline:
1. Parse with `html5ever` + `scraper` + `ego_tree`. Deliberately reproduces
   the old htmlparser2 tree shape (synthesized wrapper removal, template
   flattening, script/style node types).
2. Collect CSS from `<style>` and local `<link rel=stylesheet>`. Remote sheets
   are skipped. `@import` is not followed.
3. Parse rules with a ported css-tree subset. All `@media` and `@supports`
   blocks apply unconditionally. `@layer` is descended but its order is not
   modeled.
4. Build the specified store: selector match, specificity `[ids, classes,
   types]`, source order, `!important`, inline styles.
5. Compute styles in pre-order: inheritance, custom properties, defaults,
   minimal user-agent italic rules, hover color pass, placeholder color pass.
6. Run `STATIC_ELEMENT_RULES` in fixed order.
7. On full pages only: typography, flat hierarchy, kicker, numbered labels,
   repeated text, layout, cream palette, skipped heading, HTML patterns, row
   stripes, text analyzers.
8. Design-system merge, one rule-pack pass, inline ignores.

Known limits: no layout, no media evaluation, no full user-agent stylesheet,
no interaction state, no `@import`, no layer precedence. The engine stands
down or keeps a finding when it cannot measure. `StaticHtmlEngine` is the
`HtmlEngine` adapter.

### 7.5 `browser` (12,711 source lines)

The Uniform Resource Locator (URL) and Chrome DevTools Protocol (CDP) engine.

- `discovery.rs`: finds Chrome, Chromium, Edge, or Brave. Overrides:
  `IMPECCABLE_BROWSER`, `PUPPETEER_EXECUTABLE_PATH`, `CHROME_PATH`.
- `cdp.rs`: hand-written synchronous JSON-RPC over one WebSocket
  (`tungstenite`). It does not use the `headless_chrome` crate because that
  crate has different launch flags and navigation semantics from Puppeteer,
  which is the behavior contract. It reproduces Puppeteer lifecycle waits,
  evaluation error text, and screenshot parameters.
- `snapshot_engine.rs`: injects only the plain-JavaScript snapshot producer,
  captures the page as JSON (up to 200 MiB), parses it into `SnapshotDom`,
  and runs `collect_browser_findings` natively in the Rust process. This
  avoids injecting WebAssembly and avoids `Page.setBypassCSP`. Strict
  Content Security Policy (CSP) sites become scannable. Hit tests are
  answered over CDP in a fixpoint loop.
- `consent.rs`: hides known consent managers by CSS. It never clicks or
  records a consent choice.
- `overlays.rs`: hides product tours, builder badges, and preloaders.
- `validity.rs`: refuses to report on challenge pages, HTTP error pages, and
  consent walls.
- `attach.rs`: `--cdp` attach mode. Loopback only. Isolated world. Never
  navigates, resizes, or closes the page. Restores scroll and video state.
- `fullpage.rs`, `screenshot_contrast.rs`: evidence capture and pixel-based
  contrast fallback.
- `html_snapshot.rs`: unrelated to URL scans. Immutable static-file capture
  used by component previews.

### 7.6 `live` (35,159 source lines, largest non-core crate)

Live variant mode. The user opens a running development server, picks an
element in the browser, and cycles design variants. Accepted variants are
written back to source.

Core design:
- No proxying. A separate helper server binds `127.0.0.1` and serves only the
  overlay scripts. The user's development server continues to serve the app.
- The source file is the truth. Variants are written into the real template
  inside `data-impeccable-variant` wrappers with one
  `<style data-impeccable-css>` block. The framework hot module replacement
  (HMR) renders them. Accept is a deterministic source rewrite.
- The agent talks to the server through HTTP long-poll (`GET /poll`). The
  browser talks through Server-Sent Events (SSE) and `POST /events`. Every
  harness can run a shell command, so no harness-specific transport is
  needed.
- Turnstile ordering reconstructs Node's single-thread ordering. Requests are
  read in parallel, then wait in arrival order before they touch state.
- A durable session journal (append-only JSONL) plus a snapshot cache keyed
  by journal byte length gives crash recovery.
- Per-file locks use a lock file with a dead-process check.
- Accept receipts make a repeated accept idempotent.
- `--bake` rewrites variant rules mechanically onto the element anchor in the
  owning stylesheet; otherwise accept leaves a marked carbonize block.
- Svelte is the one Node exception: a small JavaScript helper runs under the
  project's own Node and uses `svelte/compiler` over JSON lines. Vue has no
  compiler path; `.vue` is treated as HTML-like with `<component is="style">`.
- Manual copy edits run through a server-verified transaction. The model may
  only claim entries the server can prove in source. Any unreported write
  rolls the whole batch back. The default agent process is `codex exec`
  (or `claude --print`) with approvals and sandboxing off, controlled by
  `IMPECCABLE_LIVE_COPY_AGENT`.

Injection adapters: SvelteKit, Nuxt, TanStack Start, Astro, Next, Vite, plain
HTML. A journal records every injected artifact so removal is complete.

Security: loopback bind, per-run token, token checks on stateful routes,
origin checks, symlink-confined `/source`, holder-only agent-target results.

### 7.7 `context` (23,871 source lines)

The `impeccable context` boot output and utility commands.

`context` reads PRODUCT.md and DESIGN.md, resolves project root, repo root,
monorepo root, and surface brief. It prints directives plus the documents,
inside a 24,000-character budget. When over budget it demotes large documents
to `DOCUMENT_NOT_INLINED` pointers, so the small directives survive harness
output truncation.

Staleness has two tiers, and the split is a performance contract:
- Tier 1 runs at boot. Only in-memory markdown, bounded stats, and small JSON
  files. No directory walks, no git, no cross-workspace sweep. Emits one
  `CONTEXT_STALE` directive; `mention` and `route` findings are throttled for
  7 days per project.
- Tier 2 runs only in `impeccable doctor`. Git history drift, workspace sweep,
  coverage, detector-ignore validation, hook launcher resolution.

Finding shape: `{id, artifact, path, severity, summary, fix}`. Severity means
what to do: `auto` (apply silently on the next write), `mention` (state once),
`route` (name the owning command).

Other verbs:
- `concept-seed`: deterministic seeded roll of design worlds and
  compositions. The catalog lives in the private site repo or the API.
  Seed references are salted SHA-256 values (`seed:<16 hex>`), never the raw
  key. Telemetry is opt-out and separable from the roll.
- `serve-question`: the decision page server. Cards, component previews,
  build-path toggle, re-roll, follow-up rounds.
- `generate-image`: OpenAI image generation, with a deterministic fake mode.
- `embed-prompt`: stores a prompt in a Portable Network Graphics (PNG) `tEXt`
  chunk or a JPEG comment.
- `detect-csp`: classifies the project's CSP insertion shape.
- `palette`: deterministic palette seed.
- `pin`: writes a per-harness shortcut skill (or an OpenCode command) for one
  command.
- `critique-storage`, `audit-storage`: critique and audit snapshot lifecycle.
- `component_review`: opt-in plan and asset review packets, bound to reviewed
  pixels and source hashes.

### 7.8 `hook` (7,075 source lines)

The design hook. It runs on every edit and at turn end, and always exits 0.

- `hook`: PostToolUse per-edit pass, plus the Stop deep pass.
- Per-edit: parse the harness event, normalize harness-specific keys, resolve
  edited files, expand to co-located stylesheets, claim the event once across
  duplicate hooks, scan, filter, split immediate and deferred findings,
  dedupe against `.impeccable/hook.cache.json`, and print one JSON document.
- Immediate tier: broken output, objective contrast and legibility,
  single-property mechanical slop, design-system drift. Everything else is
  deferred to Stop.
- Stop: nearest cache root plus every root the session recorded, discovery of
  shell-written files since session start, conservative attribution against a
  verified pre-edit baseline. Findings are `new`, pre-existing, or
  `[attribution unknown]`.
- `hooks on|off|status|ignore-rule|ignore-file|ignore-value|reset`: config and
  manifest administration. `on` records consent; the engine never grants
  consent by itself.
- Harness wiring: Claude `PostToolUse` + `Stop`; Codex `Edit|Write|apply_patch`;
  Cursor `postToolUse`; GitHub `edit|create|apply_patch`; Grok; Gemini
  `BeforeTool`/`AfterAgent`.

### 7.9 `skills` (6,007 source lines)

`impeccable install|update|check|link|help|skills`.

- Detects 19 harnesses and their project or user skill directories.
- Downloads `universal.zip` from the signed release pointer. Requires an
  Ed25519 signature over a canonical payload, using keys compiled into the
  binary. Verification failure is fatal even over an existing install.
- Extracts with ZIP-bomb limits. Copies skills, agents, and the OpenCode
  command bridge. Repairs hook manifests to the launcher form.
- Downloads and verifies the engine binary against the skill's own checksum
  manifest. A missing checksum refuses the download.
- Freshness is a content comparison (file list plus SHA-256 after provider
  path normalization), not a version or modification-time comparison.
- `link` symlinks provider skill directories to a checkout or submodule.

### 7.10 `comp` (3,585 source lines)

Pure comp-fidelity measurement. A "comp" is the approved composition image.
The crate decodes images, measures them, and fingerprints lettering. No command
verbs, no browser, no dependency on `core`.

- `raster`: RGBA raster, crop, area-average shrink, bilinear grow, blit, a
  5x7 bitmap label font.
- `png_io`: PNG decode to 8-bit RGBA; WebP, JPEG, and GIF through the `image`
  crate. Non-PNG sources are decoded from their own bytes on every call, so an
  edited source cannot be shadowed by a stale conversion.
- `jsnum`: JavaScript `Math.round`, `Uint8Array` semantics, `toFixed`,
  hexadecimal.
- `metrics`: grayscale in 32-bit float, box blur, Structural Similarity Index
  Measure (SSIM) with shift search, CIELAB color difference, 4,096-bin color
  histogram, dominant palette, detail energy grid, horizontal band detection.
- `font_fingerprint`: about 36 size-invariant shape features (advance widths,
  x-height ratio, stem width, contrast, serif ratio, ink density, vertical
  profile, run lengths, quantiles).
- `font_index`: about 3,100 Google Fonts faces at 48 px and 14 px, packed in
  base 36. Candidates are ranked by weighted L1 distance.
- `hero`: ink box, ink color, text region check, chrome strip check, invented
  ink, plate clip check, Scalable Vector Graphics (SVG) illustration detection.
- `source_pixels`: detects a comp crop reused as a plate (normalized
  cross-correlation at least 0.995 and root-mean-square error at most 7/255).

### 7.11 `comp-verbs` (11,053 source lines)

The orchestrators that gate the build.

- `comp-spec`: turns the approved comp into a measured spec
  (`.impeccable/build/spec.json`). Regions have kinds `plate`, `image`,
  `texture`, `text`, `control`, `chrome`, `band`. It writes a 10x10 grid,
  measures region boxes, palettes, detail, and flags painted material.
- `comp-diff`: aligns the capture, scores structure, color, detail, and bands,
  and gives each region a verdict: `match`, `drift`, `missing`, or
  `contradicted`. It writes side-by-side and heatmap images plus JSON. Exit 3
  means below threshold.
- `font-match`: measures the comp's lettering and ranks candidate faces. A
  browser `FontRenderer` trait is injected by the command-line interface.
- `build-phase`: the phase state machine `comps -> spec -> plates -> hero ->
  sections -> motion -> responsive -> review`. Gates: hero at least 0.72,
  responsive at least 0.65, plates at least 0.4. `--force` needs a reason that
  quotes the user.
- `approved_comp`: stores the approved comp and a SHA-256 of its decoded
  pixels. Every measuring entry point refuses if the pixels changed. This
  blocks "edit the comp until the build matches".
- `displacement`: distinguishes a section pushed below the fold from a missing
  section.
- `completion`, `asset_capture`, `entry_capture`, `map_inspection`.
- The plan-review gate lives in `context::component_review::plan::gate`. A
  spec with raster regions or flagged code regions cannot proceed until a
  human accepts the plan and plates.

### 7.12 `agents` (4,906 source lines)

A user-scoped install engine for Claude Code and Codex. It manages hooks,
managed instruction blocks, and Model Context Protocol (MCP) server
registrations and approvals. It is transactional: one lock, a write-ahead
journal, atomic writes, and `recover`. It is not a subagent installer; the
`skills` crate copies subagent files.

### 7.13 `account` (7,096 source lines)

Sign-in, licensing, and telemetry.

- OAuth 2.1 authorization code flow with Proof Key for Code Exchange (PKCE),
  loopback redirect, state and issuer checks.
- Credential store: macOS Keychain or Windows Credential Manager, or a private
  file (mode 0600) in a directory (mode 0700). One lock; every writer bumps a
  generation. A refresh adopts a newer token instead of reusing a rotated
  refresh token.
- Pro tier: a signed manifest (Ed25519) names the artifact, a revision floor
  prevents rollback, and an EdDSA JSON Web Signature lease binds the artifact
  to the sign-in. If verification fails, the open engine runs unchanged.
- Uploads: health scans (counts and truncated hashes, no code or paths),
  critiques (metadata), design (DESIGN.md only when enabled), setup inventory
  (installation shape, no paths). Every upload is bounded and honors CI and
  telemetry opt-outs.

### 7.14 `common` (3,835 source lines)

Shared plumbing.

- `Io`: stdout, stderr, lazy stdin (64 MiB cap), environment map, current
  directory, TTY flag. Verbs are `fn run(args, io) -> i32`; only the binary
  exits the process.
- `http`: a small HTTP/1.1 server core. One thread per connection, request
  parsing with a body cap, a 10-second read deadline, SSE and parked-poll
  streaming, `SerialServer` for one-at-a-time handling, and `Turnstile` for
  live-server arrival ordering. It replaces `tiny_http`, whose connection pool
  could drop part of a browser burst.
- `fsx`: atomic writes through a sibling temporary file and rename.
- `git`: reads `.git` layout from disk and never starts git.
- `jsp`: Node path semantics.
- `proc`: process reachability, detach, signals, shell.
- `seed`: 128-bit random keys and salted one-way references.

### 7.15 `bundle`, `wasm`, `xtask`

- `bundle`: embeds `browser-bundle/*.js` with `include_str!`, concatenates in
  fixed order, embeds the wasm as base64, builds the three extension pieces,
  writes the registry JSON, checks the capture contract, and calls
  `wasm-pack`. It writes no files; the caller places bytes.
- `wasm`: exports over `core`. `JsDom` implements the `Dom` trait over
  JavaScript imports. `SnapshotDom` supports the extension offscreen document.
  `exports_pure`, `exports_detect`, `exports_visual`, `exports_driver`.
  `pure-exports` and `detect` features are size-gated.
- `xtask`: `cargo xtask bundle [--check] [--pure]`. Writes
  `dist/detect-antipatterns-browser.js`, `dist/antipatterns.json`, the tracked
  `crates/live/assets/` copies, and the gitignored extension pieces.
  `--check` is the continuous integration (CI) staleness gate.

### 7.16 `cli` (5,951 source lines)

The `impeccable` binary.

- `main.rs`: argument collection, Pro dispatch for scans, `run`, flush, exit.
- `router.rs`: one `match` over verbs. Aliases: `signals` for
  `context-signals`, `hooks` for `hook-admin`. A path-shaped or URL-shaped
  first argument becomes a detect target.
- `detect()` also schedules the health upload after output.
- `capture_service`, `component_capture`, `entry_capture`, `reviewed_entry`,
  `capture_snapshot`, `asset_capture`: browser capture glue for comp review.
- `loop_connect`, `loop_install`: the macOS app connection.
- `setup_report`: a detached daily installation report.
- `font_render`: headless font specimen rendering over CDP.

## 8. The four detection engines and where they differ

| Engine | Input | What it can measure |
|---|---|---|
| Text | CSS, JSX, TSX, JS, TS, Vue, Svelte, Astro, other source | Regex patterns, style blocks, CSS-in-JS, page analyzers. No element rules. |
| Static HTML | `.html` plus local CSS | Parsed tree, author cascade, pseudo-elements, hover color. No layout. |
| Browser snapshot | URL or `file://` | Real DOM, computed style, layout, hit tests, scroll reveal, pixels. |
| Visual | Browser and screenshot | Contrast over images and complex backgrounds. |

Shared: `Finding`, registry, inline ignores, rule packs, JS semantics, color,
and the pure `core::checks` functions.

They disagree by design:
- Static applies all media queries; browser evaluates them.
- Static has no layout; browser has rectangles and line boxes.
- Static uses a css-select-shaped selector engine; browser uses Chrome's.
- Static cannot see font loading; browser can.
- Text is an explicit undercount and says so.
- URL scans do not load DESIGN.md; `file://` scans do. Project source scans do.

## 9. Extension mechanism: rule packs

A downstream crate can add rules without forking:
1. Declare `static ROWS: &[Antipattern]` with namespaced ids.
2. Call `impeccable_core::rule_pack::install(&PACK)` once.
3. Pass the pack to the text, static HTML, or browser engine.

Hooks run after built-in rules and before inline ignores, so built-in output
with no pack stays byte-identical. Pristine (a pull-request review bot) is the
first consumer, through `crates/wasm --features detect`.

## 10. Design decisions worth teaching ("aha" moments)

1. Byte parity as the architecture. Every output character is a contract.
   This is why a Rust design linter has a JavaScript runtime semantics module
   and a port of a C math library.
2. The frozen vectors are evidence, not tests. They were recorded from the
   real JavaScript before deletion and cannot be regenerated.
3. One rule core, three probes. `Dom` with honest `None` for missing facts
   prevents engines from inventing data.
4. Snapshot instead of in-page wasm for URL scans. Passive on strict CSP,
   replayable, deterministic. The cost is large JSON captures and a hit-test
   fixpoint.
5. The source file is the live-mode truth. Accept is a source rewrite, not a
   DOM patch. Framework state survives, and the accepted result is real code.
6. The approved comp is immutable by pixel hash. This closes the "edit the
   comp until it matches" loophole.
7. Gates need quoted user authority. `--force` requires a quote that names the
   user and downgrades comp authority.
8. Boot output is directive-first. Large documents are demoted, not truncated,
   so the imperatives survive.
9. Staleness is split by cost. Tier 1 is a boot budget; Tier 2 is an on-demand
   doctor pass.
10. Hook fail-open. Always exit 0, one JSON document, dedupe across duplicate
    hooks, cache per session and file.
11. Generated output is committed for installability, but binaries never are.
12. Signed bundles with compiled-in keys. The public key in a download is
    ignored.
13. The npm shim and launcher share one verification manifest and one cache.
14. Seed references are salted hashes. A committed reference cannot be
    reversed without the local salt.

## 11. Does the structure make sense?

Yes, mostly. The layering is acyclic and each crate has a real reason.

Strong points:
- One rule implementation for native, WebAssembly, extension, and site.
- Clear dependency inversion at the engine seam (`Engines`, `HtmlEngine`,
  `UrlEngine`).
- Pure cores (`foundation`, `core`, `comp`) separated from I/O and browser.
- The build is deterministic and gated: counts, prose, versions, line endings,
  capture contract, staleness, and the oracle.
- Install, licensing, and capture are isolated so the hot path stays small.

Costs and friction:
- 243,000 lines of Rust for a product whose instructions are markdown. The
  parity constraint is the main cause.
- 51 MB of generated provider copies in git. This is a deliberate trade for
  installability.
- Live mode is 35,000 lines and must model Node ordering, locks, journals,
  framework adapters, and one Node exception for Svelte.
- Two ignore systems (project config and inline or scoped attributes) and
  several engine-specific behaviors are easy to confuse.
- Naming: the `agents` crate is not the skill's subagents; `skills` means
  install verbs; `comp` is the measurement library and `comp-verbs` the
  command orchestrators.
- Residual "closed `core` crate" comments refer to the earlier open/closed
  repository split, not the current license.
- The static HTML engine deliberately approximates a browser. It is honest
  about it, but users can see different results from source and URL scans.

## 12. External services and protocols

- GitHub Releases: `engine-v<version>` binaries, `skill-v<version>` ZIPs.
- npm: `impeccable` and `@impeccable/cli-<os>-<arch>`.
- `api.impeccable.style`: OAuth, entitlement, Pro manifest and lease, roll
  API, choice telemetry, critiques, health, setup reports.
- `impeccable.style`: catalog and download pointer.
- Local loopback servers: live helper, decision page, component review.
- Chrome DevTools Protocol over WebSocket.
- OpenAI images API for `generate-image`.
- Optional `codex` or `claude` command-line agents for live copy edits.

## 13. Open questions for the exploration

1. Exact rule-by-rule catalogue with fixture examples.
2. The build transformer output matrix per provider.
3. The live protocol state machine, step by step.
4. The comp gate arithmetic and evidence files.
5. The Pro artifact trust chain, end to end.
6. The staleness finding catalogue and when each fires.
7. How the wasm bundle and the native binary stay in contract.
8. What a reader needs to know to add a rule, a command, or a provider.
9. What a production-grade version would change (for example, generated
   output moved out of git, or a smaller live mode).
