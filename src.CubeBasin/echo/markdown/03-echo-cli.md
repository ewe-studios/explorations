# @echo/cli

Echo command-line interface (login via browser → API key, whoami, tenant-scoped commands)

Source `echo/apps/cli/package.json:1`. This page covers `apps/cli` at `68a5dd9c3f3d`.

## Where the code lives

`apps/cli/src/app.ts`, `apps/cli/src/cli.ts`, `apps/cli/src/plugins/index.ts`, `apps/cli/src/plugins/example-feature/index.ts`, `apps/cli/vitest.config.ts`.

Selected declarations and module names in source order include `APP_COMMANDS`, `CLI_PLUGINS`, `cliPlugins`, `ListOptions`, `runExamplePing`, `runExampleNotesList`, `exampleFeatureCli`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["apps/cli"] --> N2["package.json"] --> N3["@echo/cli"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `@rocketflare/shared`.

Declared dependencies include `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `@rocketflare/shared`, `chalk`, `commander`, `open`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/cli"] --> N1["@rocketflare/kit-cli"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-cli](08-rocketflare-kit-cli.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-cli](../../rocketflare/markdown/08-rocketflare-kit-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](../../rocketflare/markdown/20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `apps/cli/src/cli.ts` · 25 matches
- `apps/cli/src/plugins/example-feature/index.ts` · 7 matches
- `apps/cli/tests/example-commands.test.ts` · 2 matches
- `apps/cli/src/plugins/index.ts` · 2 matches

## Read the implementation

Source `echo/apps/cli/src/app.ts:8`

```ts
import type { AnyCliPlugin } from '@rocketflare/kit-cli/plugins/types'

export const APP_COMMANDS = [] as const satisfies readonly AnyCliPlugin[]
```

Source `echo/apps/cli/src/cli.ts:2`

```ts
import { type CliNames, envNames } from '@rocketflare/kit-cli/cli-names'
import { runActivityList } from '@rocketflare/kit-cli/commands/activity'
import {
  runAgentRunsList,
```

Source `echo/apps/cli/src/cli.ts:11`

```ts
import { runAuditExport, runAuditList } from '@rocketflare/kit-cli/commands/agents-audit'
import { runConfigGet, runConfigPath, runConfigSet } from '@rocketflare/kit-cli/commands/config'
import {
  runDocsIngest,
```

## Verification

Start with `apps/cli/tests/example-commands.test.ts`.

Declared script names include `dev`, `build`, `typecheck`, `test`, `clean`.

**Integration check.** Resolve `@rocketflare/kit-cli` in the environment that builds `@echo/cli`. Record the version before comparing results across deployments.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](04-echo-evals.md)
