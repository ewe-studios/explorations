# agentic-pi

A drop-in coding-agent harness built on earendil-works/pi, designed to replace opencode in workflow-driven systems like lastlight.

Source `lastlight/packages/agentic-pi/package.json:1`. This page covers `packages/agentic-pi` at `d3fc2143434c`.

## Where the code lives

`packages/agentic-pi/src/cli.ts`, `packages/agentic-pi/src/index.ts`, `packages/agentic-pi/src/sandbox/index.ts`, `packages/agentic-pi/src/testing/index.ts`, `packages/agentic-pi/src/telemetry/index.ts`, `packages/agentic-pi/src/extensions/mcp/index.ts`.

Selected declarations and module names in source order include `SandboxBackend`, `SandboxNone`, `SandboxResult`, `BuildSandboxOptions`, `ImageDescriptor`, `BuildSandboxOutcome`, `buildSandbox`, `TelemetryHandle`, `CreateTelemetryDeps`, `createTelemetry`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["packages/agentic-pi"] --> N2["package.json"] --> N3["agentic-pi"]
```

## Dependency boundary

Other manifests here that declare this name include `@lastlight/dashboard`, `lastlight-core`.

Declared dependencies include `@earendil-works/gondolin`, `@earendil-works/pi-ai`, `@earendil-works/pi-coding-agent`, `@earendil-works/pi-mcp`, `@ff-labs/pi-fff`, `@octokit/auth-app`, `@octokit/rest`, `@opentelemetry/api`, `@opentelemetry/core`, `@opentelemetry/exporter-metrics-otlp-http`, `@opentelemetry/exporter-trace-otlp-http`, `@opentelemetry/resources`, `@opentelemetry/sdk-metrics`, `@opentelemetry/sdk-trace-base`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@lastlight/dashboard"] --> N1["agentic-pi"] --> N2["@earendil-works/gondolin"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [lastlight / @lastlight/dashboard](13-lastlight-dashboard.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-core](05-lastlight-core.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-evals](04-lastlight-evals.md) · `devDependencies` · `workspace:*`
- [lastlight / lastlight-evals](04-lastlight-evals.md) · `peerDependencies` · `^0.13.0`

## Source coverage

This directory contains 126 tracked paths outside nested package directories. The index found declarations in 92. The following files have the most matches. Counts include fields and test helpers.

- `packages/agentic-pi/src/extensions/github/client.ts` · 75 matches
- `packages/agentic-pi/src/run.ts` · 71 matches
- `packages/agentic-pi/src/testing/scripted-provider.ts` · 65 matches
- `packages/agentic-pi/src/telemetry/mapper.ts` · 64 matches

## Read the implementation

Source `lastlight/packages/agentic-pi/src/cli.ts:10`

```ts
import { constants as osConstants } from "node:os";

import { applySecretsFrame, readStdin } from "./stdin.js";
import { parseArgs, printHelp, type RunConfig } from "./args.js";
```

Source `lastlight/packages/agentic-pi/src/index.ts:30`

```ts
export { run } from "./run.js";
export type { RunOptions, RunResult, ThinkingLevel } from "./run.js";

export { runOnce } from "./runner.js";
```

Source `lastlight/packages/agentic-pi/src/sandbox/index.ts:9`

```ts
import type { ToolDefinition } from "@earendil-works/pi-coding-agent";

import { buildGondolinSandbox, type GondolinSandbox } from "./gondolin.js";
import { preflightGondolin, type PreflightStatus } from "./preflight.js";
```

## Verification

Start with `packages/agentic-pi/test/args.test.ts`, `packages/agentic-pi/test/bot-branches.test.ts`, `packages/agentic-pi/test/cache-warming.test.ts`, `packages/agentic-pi/test/command-policy.test.ts`.

Declared script names include `build`, `watch`, `start`, `test`, `test:unit`, `test:integration`, `check`, `typecheck`, `lint`, `format`, `fix`, `clean`.

**Change impact.** Check the contract in `@lastlight/dashboard` when changing `agentic-pi`. A package test can pass while its caller still expects the earlier interface.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](08-lastlight.md)
