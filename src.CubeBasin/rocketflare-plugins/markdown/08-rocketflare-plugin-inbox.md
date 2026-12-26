# @rocketflare/plugin-inbox

Registers inbox services and knowledge sources. Treat message contents separately from usage counts.

Source `rocketflare-plugins/plugins/inbox/package.json:1`. This page covers `plugins/inbox` at `032711337618`.

## Where the code lives

`plugins/inbox/src/server.ts`, `plugins/inbox/src/ui/index.ts`, `plugins/inbox/src/schema/index.ts`, `plugins/inbox/src/contracts/index.ts`, `plugins/inbox/scaffold/apps/cli/src/plugins/inbox/index.ts`, `plugins/inbox/scaffold/apps/web/src/plugins/inbox/server.ts`.

Selected declarations and module names in source order include `inboxEngine`, `inboxUiEngine`, `INBOX_ID`, `INBOX_KNOWLEDGE_SOURCES`, `INBOX_PARSE_JOB`, `INBOX_MESSAGE_SUBJECT`, `INBOX_SETTINGS_SUBJECT`, `INBOX_MESSAGES_ENTITY`, `INBOX_SETTINGS_ENTITY`, `INBOX_EXTENSION_KEYS`, `inboxExtensions`, `INBOX_LOCAL_PART_RE`, `INBOX_SENDER_RE`, `INBOX_MAX_ALLOWED_SENDERS`, `INBOX_CONFIRMATION_WINDOW_HOURS`, `INBOX_LOCAL_PART_HOLD_DAYS`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/inbox"] --> N2["package.json"] --> N3["@rocketflare/plugin-inbox"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`, `postal-mime`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-inbox"] --> N1["@rocketflare/kit-contracts"]
```

## Read the implementation

Source `rocketflare-plugins/plugins/inbox/src/server.ts:13`

```ts
import { type Tool, toolCtx } from '@rocketflare/kit-sdk/ai'
import { EMAIL_CATCH_ALL, emailCtx } from '@rocketflare/kit-sdk/email'
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import {
```

Source `rocketflare-plugins/plugins/inbox/src/ui/index.ts:7`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { inboxShared } from '../contracts/index'
import { inboxQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/inbox/src/contracts/index.ts:16`

```ts
import { paginatedResponse, paginationQuerySchema } from '@rocketflare/kit-contracts/pagination'
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { z } from 'zod'
```

## Verification

Start with `plugins/inbox/scaffold/apps/web/src/plugins/inbox/tests/api/routes/forwarded.test.ts`, `plugins/inbox/scaffold/apps/web/src/plugins/inbox/tests/api/routes/inbox-order.test.ts`, `plugins/inbox/scaffold/apps/web/src/plugins/inbox/tests/api/routes/inbox.test.ts`, `plugins/inbox/scaffold/apps/web/src/plugins/inbox/tests/api/routes/sender-trust.test.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-inbox`. Record the version before comparing results across deployments.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](09-rocketflare-plugin-issue-reports.md)
