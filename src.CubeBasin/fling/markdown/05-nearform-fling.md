# @nearform/fling

Fling a folder of static files at a Fling server and get a link back. CLI + MCP server.

Source `fling/apps/cli/package.json:1`. This page covers `apps/cli` at `22f3b9d0bb80`.

## Where the code lives

`apps/cli/src/cli.ts`, `apps/cli/vitest.config.ts`, `apps/cli/src/api.ts`, `apps/cli/src/mcp.ts`, `apps/cli/src/auth.ts`, `apps/cli/src/pull.ts`.

Selected declarations and module names in source order include `FetchLike`, `Method`, `ApiClientOptions`, `QueryValue`, `RequestOptions`, `CliApiError`, `exitCodeForStatus`, `ApiClient`, `buildUrl`, `createApiClient`, `UploadError`, `putUpload`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["apps/cli"] --> N2["package.json"] --> N3["@nearform/fling"]
```

## Dependency boundary

Declared dependencies include `@clack/prompts`, `@modelcontextprotocol/sdk`, `chalk`, `commander`, `esbuild`, `fflate`, `ignore`, `mime`, `open`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@nearform/fling"] --> N1["@clack/prompts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/api](04-fling-api.md) · `devDependencies` · `workspace:*`
- [fling / @fling/doc](08-fling-doc.md) · `devDependencies` · `workspace:*`
- [fling / @fling/shared](10-fling-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [fling / llm-proxy](17-llm-proxy.md) · `devDependencies` · `^0.13.0`
- [fling / photo-board](18-photo-board.md) · `devDependencies` · `^0.27.0`
- [fling / private-data](19-private-data.md) · `devDependencies` · `^0.13.0`
- [fling / workshop-quote](20-workshop-quote.md) · `devDependencies` · `^0.13.0`

## Source coverage

This directory contains 95 tracked paths outside nested package directories. The index found declarations in 86. The following files have the most matches. Counts include fields and test helpers.

- `apps/cli/src/sites.ts` · 90 matches
- `apps/cli/src/locate.ts` · 87 matches
- `apps/cli/src/server/index.d.ts` · 81 matches
- `apps/cli/src/deploy.ts` · 52 matches

## Read the implementation

Source `fling/apps/cli/src/cli.ts:8`

```ts
import {
  DEFAULT_SITE_SORT,
  DELETED_PAGE,
  DELETED_PAGE_MAX,
```

Source `fling/apps/cli/src/cli.ts:20`

```ts
import { METRIC_DAYS, METRIC_MONTHS } from '@fling/shared/metrics'
import { PATHS_TEMPLATE_DESCRIPTIONS, PATHS_TEMPLATE_NAMES } from '@fling/shared/paths-templates'
import chalk from 'chalk'
import { Command, InvalidArgumentError, Option } from 'commander'
```

Source `fling/apps/cli/src/cli.ts:24`

```ts
import { runAdminArchivePolicy, runAdminDeleted } from './commands/admin.ts'
import { runLogin, runLogout, runUse, runWhoami } from './commands/auth.ts'
import { runComment, runComments, runReact, runResolve, runUncomment } from './commands/comments.ts'
import { type DataCommandOptions, runData } from './commands/data.ts'
```

## Verification

Start with `apps/cli/tests/admin.test.ts`, `apps/cli/tests/archive-policy.test.ts`, `apps/cli/tests/audience.test.ts`, `apps/cli/tests/commands.test.ts`.

Declared script names include `dev`, `build`, `build:mcpb`, `typecheck`, `test`.

**Integration check.** Resolve `@clack/prompts` in the environment that builds `@nearform/fling`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](06-fling-web.md)
