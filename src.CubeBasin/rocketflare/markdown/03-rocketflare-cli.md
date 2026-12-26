# @rocketflare/cli

Rocketflare command-line interface (login via browser → API key, whoami, tenant-scoped commands)

Source `rocketflare/apps/cli/package.json:1`. This page covers `apps/cli` at `9d7205085f79`.

## Where the code lives

`apps/cli/src/app.ts`, `apps/cli/src/cli.ts`, `apps/cli/src/plugins/index.ts`, `apps/cli/src/plugins/example-feature/index.ts`, `apps/cli/vitest.config.ts`.

Selected declarations and module names in source order include `APP_COMMANDS`, `CLI_PLUGINS`, `cliPlugins`, `ListOptions`, `runExamplePing`, `runExampleNotesList`, `exampleFeatureCli`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["apps/cli"] --> N2["package.json"] --> N3["@rocketflare/cli"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `@rocketflare/shared`.

Declared dependencies include `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `@rocketflare/shared`, `chalk`, `commander`, `open`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/cli"] --> N1["@rocketflare/kit-cli"]
```

## Read the implementation

Source `rocketflare/apps/cli/src/app.ts:8`

```ts
import type { AnyCliPlugin } from '@rocketflare/kit-cli/plugins/types'

export const APP_COMMANDS = [] as const satisfies readonly AnyCliPlugin[]
```

Source `rocketflare/apps/cli/src/cli.ts:2`

```ts
import { type CliNames, envNames } from '@rocketflare/kit-cli/cli-names'
import { runActivityList } from '@rocketflare/kit-cli/commands/activity'
import {
  runAgentRunsList,
```

Source `rocketflare/apps/cli/src/cli.ts:11`

```ts
import { runAuditExport, runAuditList } from '@rocketflare/kit-cli/commands/agents-audit'
import { runConfigGet, runConfigPath, runConfigSet } from '@rocketflare/kit-cli/commands/config'
import {
  runDocsIngest,
```

## Verification

Start with `apps/cli/tests/example-commands.test.ts`.

Declared script names include `dev`, `build`, `typecheck`, `test`, `clean`.

**Integration check.** Resolve `@rocketflare/kit-cli` in the environment that builds `@rocketflare/cli`. Record the version before comparing results across deployments.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](04-rocketflare-evals.md)
