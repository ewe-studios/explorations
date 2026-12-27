# lastlight-code-facts

Deterministic program-analysis facts about a pull request — impact cone, contract delta, constants-minus-literals, dependency delta, scanner patterns and changed-line coverage. The substrate the Last Light reviewer reasons over.

Source `lastlight/packages/code-facts/package.json:1`. This page covers `packages/code-facts` at `d3fc2143434c`.

## Where the code lives

`packages/code-facts/src/cli.ts`, `packages/code-facts/src/index.ts`, `packages/code-facts/src/langs/index.ts`, `packages/code-facts/vitest.config.ts`, `packages/code-facts/src/git.ts`, `packages/code-facts/src/log.ts`.

Selected declarations and module names in source order include `parseArgv`, `runCli`, `GitResult`, `tryGit`, `git`, `isGitRepo`, `resolveSha`, `repoSlug`, `mergeBase`, `DiffBase`, `resolveDiffBase`, `ChangeStatus`, `ChangedPath`, `changedPaths`, `FileHunks`, `diffHunks`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["packages/code-facts"] --> N2["package.json"] --> N3["lastlight-code-facts"]
```

## Dependency boundary

Other manifests here that declare this name include `lastlight-evals`, `lastlight`.

Declared dependencies include `@ast-grep/lang-go`, `@ast-grep/lang-java`, `@ast-grep/lang-python`, `@ast-grep/napi`, `typescript`, `yaml`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-evals"] --> N1["lastlight-code-facts"] --> N2["@ast-grep/lang-go"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [lastlight / lastlight-evals](04-lastlight-evals.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight](08-lastlight.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 102 tracked paths outside nested package directories. The index found declarations in 89. The following files have the most matches. Counts include fields and test helpers.

- `packages/code-facts/src/site-review.ts` · 163 matches
- `packages/code-facts/src/units.ts` · 160 matches
- `packages/code-facts/src/syntactic.ts` · 117 matches
- `packages/code-facts/src/tsgo-extractors.ts` · 99 matches

## Read the implementation

Source `lastlight/packages/code-facts/src/cli.ts:18`

```ts
import {
  checkDischarge,
  dischargeExitCode,
  renderDischargeCheck,
```

Source `lastlight/packages/code-facts/src/cli.ts:24`

```ts
import { EXIT_DEGRADED, EXIT_UNAVAILABLE, EXIT_OK } from "./errors.js";
import { checkFindings, renderFindingsCheck } from "./findings.js";
import { renderStampSeverity, stampDerivedSeverity } from "./finding-severity.js";
import { normalizeFamilyIds } from "./hypotheses.js";
```

Source `lastlight/packages/code-facts/src/cli.ts:28`

```ts
import { prepareTree } from "./prepare.js";
import { checkProbes, renderProbeCheck } from "./probes.js";
import { runExtractor, runWrapped, writeDocument } from "./run.js";
import {
```

## Verification

Start with `packages/code-facts/tests/cli.test.ts`, `packages/code-facts/tests/compiler-isolation.test.ts`, `packages/code-facts/tests/constants.test.ts`, `packages/code-facts/tests/contracts.test.ts`.

Declared script names include `build`, `typecheck`, `test`, `facts`, `selfcheck`, `name-match-gate`, `lint:boundaries`.

**Change impact.** Check the contract in `lastlight-evals` when changing `lastlight-code-facts`. A package test can pass while its caller still expects the earlier interface.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](10-lastlight-shared.md)
