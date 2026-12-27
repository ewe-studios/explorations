# mailflare

Mailflare handles inbound mail, outgoing queues and webhook retries. These paths have different business meanings.

Source `mailflare/package.json:1`. This page covers `.` at `6bd59fee3157`.

## Where the code lives

`worker.ts`, `server/index.ts`, `src/db/index.ts`, `src/design-system/index.ts`, `src/lib/mcp/server.ts`, `src/db/schema/index.ts`.

Selected declarations and module names in source order include `AppDatabase`, `createDb`, `getDb`, `createMailflareMcpHandler`, `users`, `domains`, `mailboxes`, `mailboxAliases`, `sendAsAddresses`, `autoReplyDeliveries`, `mailboxAccess`, `contacts`, `contactDetails`, `folders`, `conversationLabels`, `jmapMailboxRevisions`.


```mermaid
flowchart TD
    N0["mailflare source tree"] --> N1["Root"] --> N2["package.json"] --> N3["mailflare"]
```

## Dependency boundary

Declared dependencies include `@ai-sdk/anthropic`, `@ai-sdk/openai`, `@ai-sdk/openai-compatible`, `@cloudflare/realtimekit`, `@libsql/client`, `@modelcontextprotocol/server`, `@neondatabase/serverless`, `@phosphor-icons/react`, `@planetscale/database`, `@radix-ui/react-dialog`, `@radix-ui/react-dropdown-menu`, `@radix-ui/react-label`, `@radix-ui/react-select`, `@radix-ui/react-slot`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["mailflare"] --> N1["@ai-sdk/anthropic"]
```

## Source coverage

This directory contains 2428 tracked paths outside nested package directories. The index found declarations in 1968. The following files have the most matches. Counts include fields and test helpers.

- `cloudflare-env.d.ts` · 4085 matches
- `src/app/(admin)/domains/types.d.ts` · 190 matches
- `src/components/icons.tsx` · 187 matches
- `src/components/agent/types.d.ts` · 147 matches

## Read the implementation

Source `mailflare/worker.ts:3`

```ts
import { withDatabase } from "./src/db/with-database";
import { withStorage } from "./src/lib/storage";
import vinextHandler from "vinext/server/fetch-handler";
import { processInboundMessage } from "./src/lib/email/inbound";
```

Source `mailflare/server/index.ts:1`

```ts
import { createServer } from "node:http";
import { join, resolve } from "node:path";
import { parse } from "node:url";
import next from "next";
```

Source `mailflare/worker.ts:7`

```ts
import { handleIncomingMail } from "./src/lib/email/incoming-handler";
import { findMailConnector } from "./src/lib/mail-connectors/registry";
import { processOutboundQueue, type OutboundQueueMessage } from "./src/lib/email/send";
import {
```

## Verification

Start with `src/app/api/agent/mcp-credentials/test/route.ts`, `src/app/api/webhooks/[id]/test/route.ts`, `tests/account-alias-selection.test.mjs`, `tests/account-detail-contacts.test.mjs`.

Declared script names include `dev`, `build`, `build:next`, `start`, `lint`, `deploy`, `deploy:worker`, `deploy:local`, `upload`, `preview`, `cf-typegen`, `push:keys`.

**Integration check.** Resolve `@ai-sdk/anthropic` in the environment that builds `mailflare`. Record the version before comparing results across deployments.

## Continue

[mailflare](00-overview.md) · [Local index](README.md) · [Next chapter](03-mailflare-email-relay.md)
