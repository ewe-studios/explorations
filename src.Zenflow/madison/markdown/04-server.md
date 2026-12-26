# Place the agent service

@madison/server lives in `apps/server`. The server imports configuration checks, the Hono server and session management. It binds application work to the agent process.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["apps/server"] --> N0_2["src/main.ts"]
```

## Trace the boundary

The manifest declares these internal dependencies. @madison/chat-tools, @madison/config, @madison/errors, @madison/jobs.

`madison/apps/server/package.json:1`

```json
{
  "name": "@madison/server",
  "version": "0.1.6",
  "private": true,
  "type": "module",
  "scripts": {
```


`madison/apps/server/src/main.ts:1`

```ts
import { chmodSync, mkdirSync, readFileSync } from 'node:fs'
import { userInfo } from 'node:os'
import { join } from 'node:path'
import { assertConfig } from '@madison/config'
import { serve } from '@hono/node-server'
import { Hono } from 'hono'
import { ConnectorError, probeCodexConnectors, probeConnectors, probeGeminiConnectors, SessionManager } from './agent.ts'
import {
  agentCheckPaths,
  checkAgentUser,
  checkShellUser,
  clearRunDir,
  guardHome,
  jobsDirOf,
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** The server imports its session machinery locally. The shared chat package supplies tool definitions. Follow both when a tool appears but cannot run.

`madison/apps/server/package.json:7`

```json
    "start": "node src/main.ts",
    "test": "node --test 'test/*.test.ts'",
    "typecheck": "tsc --noEmit",
    "mcp-status": "node scripts/mcp-status.ts"
  },
  "dependencies": {
    "@anthropic-ai/claude-agent-sdk": "^0.3.296",
    "@hono/node-server": "^2.1.13",
    "@madison/chat-tools": "workspace:*",
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Route an unsigned visitor](03-web.md)

Next · [Start the timed worker](05-scheduler.md)
