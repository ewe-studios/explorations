# @rocketflare/houston

Command line for houston: search logs and traces, tail live, query metrics, dashboards and notebooks, manage monitors, from a terminal or an agent

Source `houston/cli/package.json:1`. This page covers `cli` at `15edbd4545ab`.

## Where the code lives

`cli/src/cli.ts`, `cli/build.mjs`, `cli/src/api.ts`, `cli/src/config.ts`, `cli/src/errors.ts`, `cli/src/github.ts`.

Selected declarations and module names in source order include `Query`, `ApiError`, `apiError`, `Client`, `client`, `DEFAULT_URL`, `DEFAULT_PROFILE`, `Profile`, `ConfigFile`, `Env`, `configPath`, `loadConfig`, `saveConfig`, `Resolved`, `resolve`, `redact`.


```mermaid
flowchart TD
    N0["houston source tree"] --> N1["cli"] --> N2["package.json"] --> N3["@rocketflare/houston"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@rocketflare/houston"] --> N1["Selected code"] --> N2["cli.ts"]
```

## Source coverage

This directory contains 38 tracked paths outside nested package directories. The index found declarations in 28. The following files have the most matches. Counts include fields and test helpers.

- `cli/src/commands/search.ts` · 47 matches
- `cli/src/commands/monitors.ts` · 41 matches
- `cli/src/commands/notebook.ts` · 35 matches
- `cli/src/commands/send.ts` · 30 matches

## Read the implementation

Source `houston/cli/src/cli.ts:2`

```ts
import chalk from 'chalk'
import { buildProgram } from './program.ts'

// https://no-color.org: chalk only looks at the terminal
```

Source `houston/cli/build.mjs:2`

```mjs
import { build } from 'esbuild'
import { chmod, rm } from 'node:fs/promises'

const outfile = new URL('./dist/cli.js', import.meta.url).pathname
```

Source `houston/cli/src/api.ts:3`

```ts
import { CliError, EXIT } from './errors.ts'
import { VERSION } from './version.ts'

export type Query = Record<string, string | number | boolean | undefined | null>
```

## Verification

Start with `cli/src/api.test.ts`, `cli/src/commands/cube.test.ts`, `cli/src/commands/deploy.test.ts`, `cli/src/commands/issues.test.ts`.

Declared script names include `build`, `prepublishOnly`.

**Scope check.** Use `cli/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[houston](00-overview.md) · [Local index](README.md) · [Next chapter](04-rocketflare-houston-otel.md)
