# consumer-server-only

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-server-only.

Source `drizzle-cube/consumers/server-only/package.json:1`. This page covers `consumers/server-only` at `66e9366bb507`.

## Where the code lives

`consumers/server-only/check.mjs`, `consumers/server-only/entry.mjs`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/server-only"] --> N2["package.json"] --> N3["consumer-server-only"]
```

## Dependency boundary

Declared dependencies include `drizzle-orm`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-server-only"] --> N1["drizzle-orm"]
```

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `consumers/server-only/check.mjs` · 5 matches
- `consumers/server-only/entry.mjs` · 2 matches

## Read the implementation

Source `drizzle-cube/consumers/server-only/check.mjs:3`

```mjs
import { build } from 'esbuild'
import { existsSync, readFileSync, statSync, readdirSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
```

Source `drizzle-cube/consumers/server-only/entry.mjs:1`

```mjs
import { SemanticLayerCompiler } from 'drizzle-cube/server'
import { getCubeTools } from 'drizzle-cube/mcp'

const semanticLayer = new SemanticLayerCompiler({ engineType: 'sqlite' })
```

Source `drizzle-cube/consumers/server-only/check.mjs:7`

```mjs
import { join } from 'node:path'

const failures = []
const mustNotInstall = [
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `drizzle-orm` in the environment that builds `consumer-server-only`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](05-consumer-vite-full-peers.md)
