# Select settings by application

@madison/config lives in `packages/config`. The configuration package exports the schema and names the applications that consume it. Tags associate settings with their consumers.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["packages/config"] --> N0_2["src/index.ts"]
```

## Trace the boundary

The production dependency list contains no direct @madison package. Check the entry point for the local modules it loads.

`madison/packages/config/package.json:1`

```json
{
  "name": "@madison/config",
  "version": "0.0.0",
  "private": true,
  "description": "Every setting of Madison, in one varlock schema (.env.schema), and the check that each app runs when it starts.",
  "type": "module",
```


`madison/packages/config/src/index.ts:1`

```ts
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { SCHEMA_PATH } from './schema.ts'

export { itemsWithTag, readSchema, SCHEMA_PATH, type SchemaItem } from './schema.ts'

/** The parts of Madison that check their settings. Each tag of the schema with this name is that app's part. */
export const APPS = ['server', 'web', 'scheduler', 'compose'] as const
export type App = (typeof APPS)[number]

export type Problem = { name: string; message: string }
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** A setting needed by the scheduler can differ from one checked by the web application. Inspect the application tag first.

`madison/packages/config/package.json:7`

```json
  "exports": {
    ".": "./src/index.ts",
    "./schema": "./src/schema.ts"
  },
  "scripts": {
    "test": "node --test 'test/*.test.ts'",
    "typecheck": "tsc --noEmit",
    "check": "node src/cli.ts",
    "env-example": "node scripts/env-example.ts"
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Share a tool definition](06-chat-tools.md)

Next · [Keep business logic portable](08-core.md)
