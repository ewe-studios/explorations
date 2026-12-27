# lastlight

Last Light CLI — a lean global client + host-local `server` lifecycle for the Last Light GitHub maintenance agent, plus the Claude Code plugin.

Source `lastlight/packages/cli/package.json:1`. This page covers `packages/cli` at `d3fc2143434c`.

## Where the code lives

`packages/cli/src/cli.ts`, `packages/cli/vitest.config.ts`, `packages/cli/src/setup.ts`, `packages/cli/src/pr-cli.ts`, `packages/cli/src/mcp-cli.ts`, `packages/cli/src/fork-cli.ts`.

Selected declarations and module names in source order include `SetupConfig`, `isPositiveInt`, `isPemFile`, `isSlackBotToken`, `isSlackAppToken`, `buildEnvContent`, `buildOverlayConfig`, `CADDY_DISABLED_OVERRIDE`, `ensureOverrideSymlink`, `parseManagedRepos`, `MIN_ADMIN_PASSWORD_LENGTH`, `adminPasswordError`, `ensureSecretsDir`, `writeSecretFile`, `runSetup`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["packages/cli"] --> N2["package.json"] --> N3["lastlight"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `lastlight-code-facts`, `lastlight-shared`, `lastlight-workflow-engine`.

Declared dependencies include `@clack/prompts`, `chalk`, `cli-table3`, `diff`, `lastlight-code-facts`, `lastlight-shared`, `lastlight-workflow-engine`, `openworkflow-graph`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight"] --> N1["@clack/prompts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [lastlight / lastlight-code-facts](09-lastlight-code-facts.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-shared](10-lastlight-shared.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-workflow-engine](11-lastlight-workflow-engine.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 56 tracked paths outside nested package directories. The index found declarations in 43. The following files have the most matches. Counts include fields and test helpers.

- `packages/cli/src/cli-server.ts` · 134 matches
- `packages/cli/src/cli.ts` · 67 matches
- `packages/cli/src/fork-cli.ts` · 62 matches
- `packages/cli/src/setup.ts` · 61 matches

## Read the implementation

Source `lastlight/packages/cli/src/cli.ts:23`

```ts
import crypto from "node:crypto";
import readline from "node:readline";
import path from "node:path";
import { readFileSync } from "node:fs";
```

Source `lastlight/packages/cli/src/cli.ts:27`

```ts
import { fileURLToPath } from "node:url";
import { openBrowser } from "./open-browser.js";
import * as p from "@clack/prompts";
import chalk from "chalk";
```

Source `lastlight/packages/cli/src/cli.ts:31`

```ts
import {
  resolveTarget,
  saveConfig,
  loadConfig,
```

## Verification

Start with `packages/cli/tests/activity-cli.test.ts`, `packages/cli/tests/cli-config.test.ts`, `packages/cli/tests/cli-server-db.test.ts`, `packages/cli/tests/cli-server.test.ts`.

Declared script names include `prepare`, `prebuild`, `prepack`, `build`, `typecheck`, `test`, `cli`, `lint:boundaries`.

**Integration check.** Resolve `@clack/prompts` in the environment that builds `lastlight`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](09-lastlight-code-facts.md)
