# drizzle-cube-plugin

Claude Code plugin for Drizzle Cube - MCP tools for semantic layer analytics

Source `drizzle-cube-plugin/package.json:1`. This page covers `.` at `bb0a8f857ef8`.

## Where the code lives

`src/index.ts`, `dist/index.js`, `evals/scripts/build-review.py`, `evals/scripts/grade-programmatic.py`.

Selected declarations and module names in source order include `changed_files`, `main`, `run`, `tail`, `grade_run`.


```mermaid
flowchart TD
    N0["drizzle-cube-plugin source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube-plugin"]
```

## Dependency boundary

Declared dependencies include `@modelcontextprotocol/sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-plugin"] --> N1["@modelcontextprotocol/sdk"]
```

## Source coverage

This directory contains 58 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `dist/index.js` · 1118 matches
- `src/index.ts` · 24 matches
- `evals/scripts/grade-programmatic.py` · 5 matches
- `evals/scripts/build-review.py` · 4 matches

## Read the implementation

Source `drizzle-cube-plugin/src/index.ts:32`

```ts
import { Server } from '@modelcontextprotocol/sdk/server/index.js'
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js'
import { Client } from '@modelcontextprotocol/sdk/client/index.js'
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js'
```

Source `drizzle-cube-plugin/dist/index.js:20637`

```js
import process3 from "node:process";

// node_modules/@modelcontextprotocol/sdk/dist/esm/shared/stdio.js
var ReadBuffer = class {
```

Source `drizzle-cube-plugin/evals/scripts/build-review.py:13`

```py
import filecmp
import json
import shutil
import sys
```

## Verification

Declared script names include `build`, `build:types`, `start`, `dev`.

**Integration check.** Resolve `@modelcontextprotocol/sdk` in the environment that builds `drizzle-cube-plugin`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-plugin](00-overview.md) · [Local index](README.md) · [Next chapter](03-drizzle-cube-plugin-eval-fixture.md)
