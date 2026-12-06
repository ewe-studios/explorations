---
title: Skill and Provider Distribution
---

# Skill and provider distribution: one source becomes 21 formats

Impeccable ships one canonical skill and generates 21 provider-specific distributions from it. The source is `skill/SKILL.src.md` plus 41 reference files and 4 subagent role definitions. The generator is `scripts/build.js`, which calls `scripts/lib/transformers/factory.js` once per provider configuration. Each pass compiles provider-conditional blocks, replaces placeholders, strips rule markers, copies references and scripts, and emits the provider's agent files and hook manifest. The generated trees are committed so installers can read them straight from the git tree.

## The one source

The source file is named `SKILL.src.md`, not `SKILL.md`, on purpose. The `npx skills` tool copies a directory when it finds a file named `SKILL.md`. A source file with that name would install unresolved placeholders. The `.src` suffix keeps the raw source out of the installer's path.

The source begins with YAML frontmatter that carries the fields each provider will keep or drop:

```markdown
---
name: impeccable
description: "Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, forms, settings, onboarding, empty states, and native iOS or Android screens. Handles UX review, hierarchy, layout, typography, color, motion, UX copy, accessibility, responsive behavior, edge cases, and capturing or documenting design systems (DESIGN.md, tokens). Also for making bland UI bolder, loud UI quieter, or ambitious visual effects. Not for backend-only or non-UI tasks."
claude-code-description: "Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing pages, dashboards, app UI, components, native iOS/Android screens, or a design system (DESIGN.md)."
argument-hint: "[{{command_hint}}] [target]"
user-invocable: true
allowed-tools:
  - Bash(npx impeccable *)
  - Bash({{scripts_path}}/impeccable *)
license: Apache 2.0
---
```

Source: `skill/SKILL.src.md:1-11`

Three source details matter. First, `claude-code-description` is a provider-specific field: Claude Code caps its skill listing at one percent of the context window and shows a bare name for a skill that does not fit, so it gets the short description. Second, `{{command_hint}}` is a placeholder the generator expands from the command metadata. Third, the frontmatter itself contains placeholders, so the source is never directly installable.

The body mixes instruction text with two kinds of markup the generator resolves. Rule markers pin each instruction line to a stable ID for external evaluation tooling:

```markdown
2. Load the request's playbook: its Commands-table reference for an explicit/implied sub-command, or [reference/new-work.md](reference/new-work.md) for a new surface or replacement visual world. Inspect target and incumbent visual truth before editing. <!-- rule:skill-setup-command-ref --> <!-- rule:skill-setup-read-project -->
```

Source: `skill/SKILL.src.md:23`

The command table lists 24 rows. The first two rows show the shape:

```markdown
| `craft [feature]` | Build | Deprecated alias for an ordinary new-work request | [reference/craft.md](reference/craft.md) |
| `shape [feature]` | Build | Plan UX/UI before writing code | [reference/shape.md](reference/shape.md) |
```

Source: `skill/SKILL.src.md:50-51`

The 41 reference files break into four groups that sum exactly to 41. Command playbooks, one per command row, are 24: `craft`, `shape`, `init`, `document`, `extract`, `critique`, `audit`, `polish`, `bolder`, `quieter`, `distill`, `harden`, `onboard`, `animate`, `colorize`, `typeset`, `layout`, `delight`, `overdrive`, `clarify`, `adapt`, `optimize`, `live`, and `generate`. Native variants are 2: `audit.native.md` and `adapt.native.md`. Platform guides are 2: `ios.md` and `android.md`. Shared playbooks are the remaining 13: `component-review`, `craft-floor`, `doctor`, `hooks`, `live-setup`, `mode-operate`, `mode-persuade`, `mode-read`, `new-work`, `operate`, `region-map`, `routing`, and `visualize`. The 4 agent definitions under `skill/agents/` are the subagent roles, and they are separate from the 41 references: `impeccable-asset-producer.md`, `impeccable-documenter.md`, `impeccable-finish-reviewer.md`, and `impeccable-manual-edit-applier.md`.

One agent definition shows the portable frontmatter the generator translates per provider:

```yaml
---
name: impeccable-documenter
codex-name: impeccable_documenter
description: Records DESIGN.md and its sidecar from a finished Impeccable build, deriving the design system from the shipped artifact rather than from intentions.
model: inherit
effort: medium
max-turns: 30
nickname-candidates:
  - System Scribe
  - Token Surveyor
  - Ground Truth
---
```

Source: `skill/agents/impeccable-documenter.md:2-10`

The four agent fields each do one thing. `model` names which model the role runs on; `inherit` means the role inherits the parent agent's model, which is how Cursor maps it to its own `inherit` value. `effort` sets the reasoning effort (`low`, `medium`, `high`, or the model-specific scale), and Codex emits it as `model_reasoning_effort`. `max-turns` caps the role's turn count so a reviewer cannot loop forever. `nickname-candidates` gives Codex a list of display names it may surface for the agent, purely cosmetic.

## The generator

`scripts/build.js` is the entry point. It reads the source files, builds the 21 provider distributions, assembles the universal ZIP, and validates counts. Its header names the output layout:

```javascript
/**
 * Build System for Cross-Provider Design Skills
 *
 * Transforms source skills into provider-specific formats:
 * - Cursor: .cursor/skills/
 * - Claude Code: .claude/skills/
 * - Gemini: .gemini/skills/
 * - Codex: dist/codex/ only (OpenAI-metadata bundle; not synced to repo root)
 * - Agents: .agents/skills/ (Codex repo/user installs)
 * - GitHub: .github/skills/ (GitHub Copilot)
 * - Veto: .veto/skills/ (Veto model-routing harness)
 */
```

Source: `scripts/build.js:4-15`

The provider registry in `scripts/lib/transformers/providers.js` holds 21 configurations:

```javascript
export const PROVIDERS = {
  cursor: { ... },
  'claude-code': { ... },
  gemini: { ... },
  dsh: { ... },
  codex: { ... },
  agents: { ... },
  github: { ... },
  kiro: { ... },
  opencode: { ... },
  pi: { ... },
  omp: { ... },
  qoder: { ... },
  'trae-cn': { ... },
  trae: { ... },
  'rovo-dev': { ... },
  vibe: { ... },
  veto: { ... },
  grok: { ... },
  antigravity: { ... },
  hermes: { ... },
  devin: { ... },
};
```

Source: `scripts/lib/transformers/providers.js:14-224`

21 configurations map to 20 root harness folders. Codex output stays in `dist/codex/`, and `.codex/` at the root holds only `hooks.json`. Google Antigravity writes to `.agent/`. The other 19 configurations each write one root folder, for 20 total.

| Provider key | Harness | Root folder |
|--------------|---------|-------------|
| `claude-code` | Claude Code | `.claude/` |
| `cursor` | Cursor | `.cursor/` |
| `gemini` | Gemini CLI | `.gemini/` |
| `dsh` | DeepSeek Harness | `.dsh/` |
| `codex` | Codex CLI | `dist/codex/` only |
| `agents` | Replit Agent, Codex | `.agents/` |
| `github` | GitHub Copilot | `.github/` |
| `kiro` | Kiro | `.kiro/` |
| `opencode` | OpenCode | `.opencode/` |
| `pi` | Pi | `.pi/` |
| `omp` | Oh My Pi | `.omp/` |
| `qoder` | Qoder | `.qoder/` |
| `trae-cn` | Trae China | `.trae-cn/` |
| `trae` | Trae | `.trae/` |
| `rovo-dev` | Rovo Dev | `.rovodev/` |
| `vibe` | Mistral Vibe | `.vibe/` |
| `veto` | Veto | `.veto/` |
| `grok` | Grok Build | `.grok/` |
| `antigravity` | Google Antigravity | `.agent/` |
| `hermes` | Hermes Agent | `.hermes/` |
| `devin` | Devin | `.devin/` |

## The transform pipeline

`factory.js` exports `createTransformer(config)`. The returned function runs once per provider. The pipeline has eight stages. Each stage is visible in the transform body:

```javascript
let skillBody = compileProviderBlocks(skill.body, providerTags);
skillBody = replacePlaceholders(skillBody, placeholderKey, commandNames, allSkillNames);
skillBody = stripRuleMarkers(skillBody);

const scriptsPath = `${configDir}/skills/${skillName}/scripts`;
skillBody = skillBody.replace(/\{\{scripts_path\}\}/g, scriptsPath);
if (bodyTransform) skillBody = bodyTransform(skillBody, skill);

const content = `${frontmatter}\n\n${skillBody}`.replace(/\{\{scripts_path\}\}/g, scriptsPath);
writeFile(path.join(skillDir, 'SKILL.md'), content);
```

Source: `scripts/lib/transformers/factory.js:329-339`

The stages in order:

1. Build frontmatter from a per-provider field list. Only fields the provider supports are emitted. Claude Code gets `claude-code-description`; Codex puts the version under `metadata.version`; Copilot agents get only `name` and `description`.
2. Compile provider-conditional blocks. A block wrapped in `<claude-code>...</claude-code>` is kept only when the provider tag is active.
3. Replace placeholders.
4. Strip rule markers.
5. Copy the 41 reference files, each through the same compile, replace, and strip.
6. Write the 4 degraded role files into `reference/degraded/` for harnesses with no subagent capability.
7. Copy the scripts, restoring the executable bit on the launcher.
8. Write the provider agents and the hook manifest.

The reference copy loop applies the same three passes:

```javascript
for (const ref of skill.references) {
  let refContent = compileProviderBlocks(ref.content, providerTags);
  refContent = replacePlaceholders(refContent, placeholderKey, [], allSkillNames);
  refContent = stripRuleMarkers(refContent);
  refContent = refContent.replace(/\{\{scripts_path\}\}/g, scriptsPath);
  writeFile(path.join(refDir, `${ref.name}.md`), refContent);
  refCount++;
}
```

Source: `scripts/lib/transformers/factory.js:350-357`

## Placeholders

The placeholder table is per provider. Each provider has its own model name, config file name, ask instruction, and command prefix:

```javascript
export const PROVIDER_PLACEHOLDERS = {
  'claude-code': {
    model: 'Claude',
    config_file: 'CLAUDE.md',
    ask_instruction: 'Ask with the AskUserQuestion tool and wait for the answer before continuing.',
    command_prefix: '/'
  },
  'codex': {
    model: 'GPT',
    config_file: 'AGENTS.md',
    ask_instruction: "Ask with Codex's structured user-input/question tool when available, or directly in chat if it is not, and wait for the answer before continuing.",
    command_prefix: '$'
  },
```

Source: `scripts/lib/utils.js:473-493`

The replace function applies every placeholder:

```javascript
let result = content
  .replace(/\{\{model\}\}/g, placeholders.model)
  .replace(/\{\{config_file\}\}/g, placeholders.config_file)
  .replace(/\{\{ask_instruction\}\}/g, placeholders.ask_instruction)
  .replace(/\{\{command_prefix\}\}/g, cmdPrefix)
  .replace(/\{\{available_commands\}\}/g, commandList);
```

Source: `scripts/lib/utils.js:706-710`

The command prefix is `/` for most providers and `$` for Codex and `.agents`. When the prefix is not `/`, the replace pass rewrites slash invocations like `/impeccable` to `$impeccable`, but only where the slash is not part of a path or URL. The negative lookbehind keeps `.github/hooks/impeccable.json` and `{{scripts_path}}/impeccable <verb>` untouched:

```javascript
if (cmdPrefix !== '/' && allSkillNames.length > 0) {
  const sorted = [...allSkillNames].sort((a, b) => b.length - a.length);
  for (const name of sorted) {
    result = result.replace(
      new RegExp(`(?<![a-zA-Z0-9_./}>-])\\/(?=${escapeRegex(name)}(?:[^a-zA-Z0-9_-]|$))`, 'g'),
      cmdPrefix
    );
  }
```

Source: `scripts/lib/utils.js:719-728`

The placeholders that appear in the source are: `{{model}}`, `{{config_file}}`, `{{ask_instruction}}`, `{{command_prefix}}`, `{{available_commands}}`, `{{command_hint}}`, `{{scripts_path}}`, and `{{reference_path}}`. The last two are resolved with a plain replace, not the provider table. `{{scripts_path}}` becomes the provider-aware path such as `.claude/skills/impeccable/scripts`. `{{reference_path}}` becomes the relative path from an emitted agent file to the reference directory.

## Provider-conditional blocks

A block between `<tag>` and `</tag>` is kept only when the provider's tag set is active. The compiler is a single regular expression:

```javascript
const providerBlockPattern = /(^|\r?\n)[ \t]*<([a-z][a-z0-9-]*)>[ \t]*\r?\n([\s\S]*?)\r?\n[ \t]*<\/\2>[ \t]*(?=\r?\n|$)/g;
let didCompileBlock = false;

const compiled = content.replace(providerBlockPattern, (match, prefix, tag, body) => {
  if (!PROVIDER_BLOCK_TAGS.has(tag)) return match;
  didCompileBlock = true;
  return activeTagSet.has(tag) ? `${prefix}${body}` : prefix;
});

return didCompileBlock ? compiled.replace(/(?:\r?\n){3,}/g, '\n\n') : compiled;
```

Source: `scripts/lib/utils.js:634-651`

When the tag is inactive, the block collapses to nothing and the trailing blank-line normalization removes the leftover empty lines. A tag that is not in the known set passes through unchanged.

## Rule-marker stripping

Rule markers are HTML comments of the form `<!-- rule:id -->`. They pin each instruction line to a stable ID for external evaluation tooling. The staged files must not expose them, so the strip runs during per-provider staging:

```javascript
export function stripRuleMarkers(content) {
  return content.replace(/[ \t]*<!--\s*rule:[a-z0-9-]+\s*-->/g, '');
}
```

Source: `scripts/lib/utils.js:661-663`

The marker and any leading whitespace are removed, so `something. <!-- rule:foo -->` becomes `something.` and a standalone marker line collapses to an empty line.

These rule markers are unrelated to the 62 detector rules. The markers are HTML comments that pin each instruction line in the skill text to a stable id for external evaluation tooling, so a grader can say "this sentence satisfied rule `skill-setup-command-ref`." The detector rules are the `quality` and `slop` registry rows the engine runs over a page. The two share the word "rule" and nothing else: one is an evaluation id for prose, the other is a runtime check over a rendered page.

## Degraded agent roles

A harness with no subagent capability cannot spawn the four roles. Instead, the generator single-sources each agent into a degraded fallback reference file. The role name is the agent name minus the `impeccable-` prefix:

```javascript
const DEGRADED_PREAMBLE = `<!-- Generated from skill/agents/ at build time. Do not edit; edit the agent definition. -->
This harness has no subagent capability, so you are running this role inline. Step fully out of the work you just finished, adopt only this file's instructions for the pass, and disclose the substitution in one line of your closing message to the user, outside the output contract. Where the text below addresses a parent agent, you are both parties: produce the full output contract first, then act on it yourself.`;
```

Source: `scripts/lib/transformers/factory.js:17-21`

The four degraded files land in `reference/degraded/` as `asset-producer.md`, `documenter.md`, `finish-reviewer.md`, and `manual-edit-applier.md`. This is why the provider copy holds 45 files under `reference/`: the 41 real references plus the 4 degraded roles.

## Agent formats

The four roles translate into four file formats. Codex gets TOML (Tom's Obvious, Minimal Language) nested inside the skill. Claude Code gets Markdown with YAML frontmatter. Copilot gets `<name>.agent.md`. Cursor gets plain Markdown with a `readonly` derivation.

The Codex builder writes a TOML agent:

```javascript
function buildCodexAgent(agent, body) {
  const lines = [
    `name = ${formatTomlString(agent.codexName || agent.name.replace(/-/g, '_'))}`,
    `description = ${formatTomlString(agent.description)}`,
  ];

  if (agent.effort) {
    lines.push(`model_reasoning_effort = ${formatTomlString(agent.effort)}`);
  }
  lines.push(`developer_instructions = ${formatTomlMultiline(body)}`);
  return `${lines.join('\n')}\n`;
}
```

Source: `scripts/lib/transformers/factory.js:108-124`

The Cursor builder derives `readonly` from the role's tool lists: a role that denies both Write and Edit is a reader, and Cursor can enforce that:

```javascript
const deniesWrites = denied.includes('Write') && denied.includes('Edit');
if (deniesWrites || (tools.length > 0 && !tools.includes('Write') && !tools.includes('Edit'))) {
  frontmatter.readonly = true;
}
frontmatter.is_background = false;
```

Source: `scripts/lib/transformers/factory.js:178-183`

## The hook manifest

Providers that support hooks opt in with `emitHooks`. The generator writes the manifest to the provider's own location: Claude Code gets `.claude/settings.json`, Codex gets `.codex/hooks.json`, Cursor gets `.cursor/hooks.json`, GitHub gets `.github/hooks/impeccable.json`.

```javascript
if (config.emitHooks) {
  const manifest = hooksJsonFor(config.emitHooks, { configDir });
  if (manifest) {
    const hooksRel = config.hooksManifestRel || path.join('hooks', 'hooks.json');
    writeFile(path.join(providerDir, configDir, hooksRel), JSON.stringify(manifest, null, 2) + '\n');
    hooksEmitted = true;
  }
}
```

Source: `scripts/lib/transformers/factory.js:453-461`

The Claude Code manifest registers two hook events. The edit pass is the `PostToolUse` event: it runs after every edit tool call and reports only the immediate-tier findings. The deep pass is the `Stop` event: it runs at turn end and reports the full rule set with attribution. "Launcher form" repair means the installer rewrites the hook command so it points at the skill's own launcher path, the shell script that execs the engine binary, rather than at a stale or unversioned path the generated manifest may have carried.

## Why 20 root copies are committed

The generated provider trees are committed to the repository root for one reason: installability. Different installers read different paths straight from the git tree, and none of them run the build.

The counts reconcile as 21, 20, 19. There are 21 provider configurations in `scripts/lib/transformers/providers.js`. One of them, Codex, writes only into `dist/codex/` and never into a root folder, so 20 tracked root harness mirrors remain. Of those 20, the installer in `crates/skills/src/providers.rs` manages 19 directories; Veto is the one mirror the installer does not manage, because its `.veto/` folder ships in the tree but has no installer row. The manual-copy table in the README lists 17 of the 19 installer directories and omits Kiro and Oh My Pi, whose harnesses have no global skills folder to copy into; their install is project-scoped through the installer only.

- `npx skills add pbakaus/impeccable` reads `.agents/skills/impeccable` from the GitHub tree.
- The Claude Code marketplace manifest points at `./plugin`.
- Grok Build installs `pbakaus/impeccable#plugin`.
- GitHub Copilot reads `.github/skills`, `.github/agents`, and `.github/hooks`.
- Submodule and direct-clone users read the root harness folders.
- A manual copy instructions table maps each harness folder to its global skills directory.

The trade-off is repository size: about 51 megabytes of generated provider output. The `.gitattributes` file marks each tree `linguist-generated` so GitHub collapses it in pull-request views.

A CI workflow keeps the committed output honest. When source files change on `main`, the workflow rebuilds and commits any drift:

```yaml
name: Sync Generated Provider Output

on:
  push:
    branches: [main]
    paths:
      - ".claude-plugin/**"
      - "cli/engine/**"
      - "skill/**"
      - "scripts/**"
```

Source: `.github/workflows/sync-generated-output.yml:1-11`

The same workflow lists the generated paths it owns:

```yaml
env:
  GENERATED_PATHS: >-
    .agent
    .agents
    .codex
    .claude
    .cursor
    .devin
    .dsh
    .gemini
    .github/agents
    .github/hooks
    .github/skills
    .grok
    .hermes
    .kiro
    .opencode
```

Source: `.github/workflows/sync-generated-output.yml:24-40`

The release script also refuses to tag when the release build changes a generated tree. The build is deterministic: same sources, same bytes.

## Install paths

Each provider has a project scope and, for most, a user scope. The manual-copy table in the README names them. The installer (`impeccable install`) detects 19 harnesses and their project or user skill directories, then copies the matching provider tree.

| Tool | Repo folder | Global skills folder |
|------|-------------|----------------------|
| Claude Code | `.claude/` | `~/.claude/skills/` |
| Cursor | `.cursor/` | none |
| Codex CLI, Replit Agent | `.agents/` | `~/.agents/skills/` |
| Devin | `.devin/` | `${XDG_CONFIG_HOME:-$HOME/.config}/devin/skills/` |
| GitHub Copilot | `.github/` | none |
| Gemini CLI | `.gemini/` | none |
| Google Antigravity | `.agent/` | `~/.gemini/config/skills/` |
| OpenCode | `.opencode/` | none |
| Grok Build | `.grok/` | `~/.grok/skills/` |
| Hermes Agent | `.hermes/` | `${HERMES_HOME:-$HOME/.hermes}/skills/` |
| DeepSeek Harness | `.dsh/` | `${DSH_HOME:-$HOME/.dsh}/skills/` |
| Qoder | `.qoder/` | `~/.qoder/skills/` |
| Rovo Dev | `.rovodev/` | `~/.rovodev/skills/` |
| Mistral Vibe | `.vibe/` | `~/.vibe/skills/` |
| Trae | `.trae/` | `~/.trae/skills/` |
| Trae China | `.trae-cn/` | `~/.trae-cn/skills/` |

A manual copy skips the design hook and the subagents. The installer writes each tool's hook pointing at the right skill path. OpenCode additionally needs `.opencode/commands/impeccable.md` copied into the project's `.opencode/commands/` to provide the `/impeccable` slash command.

## Plugins and the universal ZIP

Three plugin surfaces are built from the provider output, not authored separately. `plugin/` is built from the Claude Code output. `cursor-plugin/` is built from the Cursor output. The OpenAI plugin is staged from the Codex output. The build.js header names the pieces:

```javascript
import { stageOpenAIPlugin } from './lib/openai-plugin.js';
import { stageCursorPlugin } from './lib/cursor-plugin.js';
import { stageVSCodeExtension } from './lib/vscode-extension.js';
```

Source: `scripts/build.js:38-40`

Each plugin is a derivative, which is why the source-of-truth rule holds: a change to a plugin starts in `skill/` or the transformer, and the plugin is regenerated. The universal ZIP assembles all providers into one archive for the installer and the signed release.

The Hermes plugin is different. It is a Python plugin with a `plugin.yaml`, single-sourced from `skill/hermes-plugin/` and copied verbatim into `.hermes/plugins/impeccable-design-hook/` by the provider transform. It is the one harness whose hook is a plugin rather than a manifest, which is why the Hermes install step is `hermes plugins enable impeccable-design-hook`.

## Why the build is deterministic

The whole pipeline is deterministic on purpose. Same sources, same bytes. Three properties make that true.

First, the transform order is fixed. The generator loops providers in registry order, and within a provider it writes the frontmatter, body, references, degraded roles, scripts, agents, and hook manifest in a fixed sequence. There is no map iteration order to worry about.

Second, the placeholders are resolved with fixed tables. The provider placeholders table and the command metadata are committed source, so the expansion is a pure function of the source.

Third, the generated trees are committed and checked. A CI job runs the build on `main` and commits drift, and the release script refuses to tag when the release build changes them. The commit is the proof that the build is reproducible: if it were not, the drift job would produce noise forever.

## The transform in one diagram

```mermaid
flowchart TD
    SRC["skill/SKILL.src.md + 41 refs + 4 agents"] --> READ["readSourceFiles"]
    READ --> LOOP{"for each of 21 providers"}
    LOOP --> FM["build frontmatter per field list"]
    FM --> BLK["compile provider blocks"]
    BLK --> PH["replace placeholders"]
    PH --> STRIP["strip rule markers"]
    STRIP --> WRITE["write SKILL.md"]
    WRITE --> REFS["copy 41 references"]
    REFS --> DEG["write 4 degraded roles"]
    DEG --> SCRIPTS["copy scripts, chmod launcher"]
    SCRIPTS --> AGENTS["write provider agents"]
    AGENTS --> HOOKS["write hook manifest"]
    HOOKS --> PLUGIN["copy plugin payload"]
    PLUGIN --> LOOP
    LOOP --> ZIP["assemble universal ZIP"]
```

## Aha: the source cannot be the artifact

**Aha:** the source file is named `SKILL.src.md` because the install tool copies whatever it finds as `SKILL.md`. The obvious design would be to keep the canonical file named `SKILL.md` and add a build step that fills it in place. The project rejected that. If the raw source were named `SKILL.md`, the `npx skills` tool would copy a file full of unresolved `{{placeholders}}` and rule markers, and a user would install broken instructions. The `.src` suffix makes the raw source invisible to every installer, so the only files an installer can read are the committed generated ones, which are already resolved. One rename replaces an entire class of "user installed the template" bugs.

## What to read next

- [03-rule-engine.md](03-rule-engine.md): the registry and the `Dom` trait that the scripts' launcher invokes.
- [05-context-hook-and-install.md](05-context-hook-and-install.md): the installer that places these provider trees and repairs the hook manifests.
- [09-build-test-release.md](09-build-test-release.md): the release gate that refuses to tag when the generated trees drift.
- [01-architecture.md](01-architecture.md): where the generated trees sit relative to the Rust workspace.
