# @cliftonc/finius

Local-first Claude Code usage & cost tracker — OTLP + transcript ingest with a live dashboard.

Source `finius/package.json:1`. This page covers `.` at `37c9a160d215`.

## Where the code lives

`src/cli/index.ts`, `src/server/app.ts`, `src/client/main.tsx`, `src/server/index.ts`, `vite.config.ts`, `drizzle.config.ts`.

Selected declarations and module names in source order include `createApp`, `StartServerOptions`, `RunningServer`, `startServer`, `BANNER_LINES`, `TAGLINE`, `renderBanner`, `banner`, `panel`, `ask`.


```mermaid
flowchart TD
    N0["finius source tree"] --> N1["Root"] --> N2["package.json"] --> N3["@cliftonc/finius"]
```

## Dependency boundary

Declared dependencies include `@clack/prompts`, `@heroui/react`, `@hono/node-server`, `@internationalized/date`, `@opentelemetry/otlp-proto-exporter-base`, `@tanstack/react-query`, `ansi-to-html`, `arctic`, `chartgpu`, `clsx`, `dompurify`, `drizzle-orm`, `framer-motion`, `hono`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@cliftonc/finius"] --> N1["@clack/prompts"]
```

## Source coverage

This directory contains 165 tracked paths outside nested package directories. The index found declarations in 125. The following files have the most matches. Counts include fields and test helpers.

- `src/server/types.ts` · 105 matches
- `src/shared/api-types.ts` · 97 matches
- `src/server/otel.ts` · 68 matches
- `src/server/storage/adapter.ts` · 66 matches

## Read the implementation

Source `finius/src/cli/index.ts:2`

```ts
import { runCodexHook } from "./codex.js";
import { CONFIG_PATH, configExists, loadConfig } from "./config.js";
import { runDoctor } from "./doctor.js";
import { runHook } from "./hook.js";
```

Source `finius/src/server/app.ts:1`

```ts
import { createHash, createHmac, randomBytes, timingSafeEqual } from "node:crypto";
import { appendFileSync, existsSync, readFileSync } from "node:fs";
import { homedir } from "node:os";
import { resolve } from "node:path";
```

Source `finius/src/client/main.tsx:1`

```tsx
import { HeroUIProvider } from "@heroui/react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import React from "react";
import ReactDOM from "react-dom/client";
```

## Verification

Start with `tests/api.test.ts`, `tests/auth.test.ts`, `tests/claude-settings.test.ts`, `tests/claude.test.ts`.

Declared script names include `dev`, `dev:server`, `dev:client`, `build`, `copy:migrations`, `db:generate`, `db:generate:pg`, `build-link`, `start`, `cli`, `lint`, `lint:fix`.

**Integration check.** Resolve `@clack/prompts` in the environment that builds `@cliftonc/finius`. Record the version before comparing results across deployments.

## Continue

[finius](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
