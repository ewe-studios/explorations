# lastlight-workflow-engine

Port-driven workflow engine extracted from Last Light — durable TypeScript workflows (step port, kernel context, library loops) plus the shared template, verdict and port vocabulary.

Source `lastlight/packages/workflow-engine/package.json:1`. This page covers `packages/workflow-engine` at `d3fc2143434c`.

## Where the code lives

`packages/workflow-engine/src/index.ts`, `packages/workflow-engine/src/durable/index.ts`, `packages/workflow-engine/src/durable/testing/index.ts`, `packages/workflow-engine/src/core/types.ts`, `packages/workflow-engine/src/ports/ports.ts`, `packages/workflow-engine/src/core/intents.ts`.

Selected declarations and module names in source order include `OPENINFERENCE_SPAN_KIND`, `OPENINFERENCE_CHAIN`, `SandboxBackend`, `BuildAssetsLocation`, `OtelConfig`, `ExecutorConfig`, `ExtensionStatus`, `ExtensionStatusMap`, `SkillSummary`, `SkillsStatus`, `ExecutionResult`, `GitAccessProfile`, `GitSandboxAccess`, `CommandSpec`, `ShellFileSpec`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["packages/workflow-engine"] --> N2["package.json"] --> N3["lastlight-workflow-engine"]
```

## Dependency boundary

Other manifests here that declare this name include `lastlight-evals`, `lastlight-core`, `lastlight`, `lastlight-shared`.

Declared dependencies include `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-evals"] --> N1["lastlight-workflow-engine"] --> N2["zod"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [lastlight / lastlight-core](05-lastlight-core.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-evals](04-lastlight-evals.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-shared](10-lastlight-shared.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight](08-lastlight.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 28 tracked paths outside nested package directories. The index found declarations in 22. The following files have the most matches. Counts include fields and test helpers.

- `packages/workflow-engine/src/durable/context.ts` · 183 matches
- `packages/workflow-engine/src/ports/ports.ts` · 112 matches
- `packages/workflow-engine/src/core/types.ts` · 104 matches
- `packages/workflow-engine/src/test-support/fakes.ts` · 62 matches

## Read the implementation

Source `lastlight/packages/workflow-engine/src/index.ts:16`

```ts
export * from "./core/types.js";
export * from "./core/intents.js";
export * from "./core/outcome.js";
export { branchNameError } from "./core/fanout-branch.js";
```

Source `lastlight/packages/workflow-engine/src/durable/index.ts:10`

```ts
export * from "./step.js";
export * from "./middleware.js";
export * from "./define.js";
export * from "./triggers.js";
```

Source `lastlight/packages/workflow-engine/src/durable/testing/index.ts:7`

```ts
export * from "./memory-engine.js";
export * from "./harness.js";
export * from "./conformance.js";
```

## Verification

Declared script names include `build`, `typecheck`, `lint:boundaries`.

**Change impact.** Check the contract in `lastlight-evals` when changing `lastlight-workflow-engine`. A package test can pass while its caller still expects the earlier interface.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](12-lastlight-evals-dashboard.md)
