---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/mailflare
repository: git@github.com:coworkinc/mailflare.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript, Python
---
# mailflare — Measure mail delivery transitions

Mailflare handles inbound mail, outgoing queues and webhook retries. These paths have different business meanings.

[All repositories](../README.md) · [icelight](../icelight/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The Node entry imports inbound processing, outbound handling, import jobs and webhook retries separately. It also sets up migrations and runtime services. Distinguish a delivery attempt from the later notification of a delivery.

```mermaid
flowchart TD
    N0["Server runtime"] --> N1["Queue handlers"] --> N2["Mail processing"]
```

## What to check in a product

**Key insight.** If a notification fails twice after one send, record one send and two notification failures. Store opaque identifiers and status categories. Exclude bodies, addresses and subject lines from general analytics.

```mermaid
flowchart TD
    N0["Proposed message key"] --> N1["Attempt records"] --> N2["Final outcome"]
```

## Source evidence

Source `mailflare/server/index.ts:6`

```ts
import { getUserAndSessionId } from "@/lib/auth/session";
import { getSessionTokenFromRequest } from "@/lib/realtime/utils";
import { processInboundMessage } from "@/lib/email/inbound";
import { processAgentDraftJob } from "@/lib/agent/jobs/utils";
import { processOutboundQueue, type OutboundQueueMessage } from "@/lib/email/send";
import { processWebhookRetry, type WebhookRetryMessage } from "@/lib/email/webhooks";
```

Source `mailflare/server/index.ts:16`

```ts
import { processPluginJob } from "@/lib/plugins/host";
import { applyPluginMigrations } from "@/lib/plugins/migrations";
import { isImportJobMessage, isInboundQueueMessage, isPluginJobMessage, isWebhookRetryMessage } from "../worker-utils";
import { createNodeRuntime } from "./runtime/env";
import { resolveMaxHeaderSize } from "./runtime/http-options";
import { isRealtimeOriginAllowed } from "./runtime/realtime-origin";
```

Source `mailflare/server/index.ts:33`

```ts
async function main() {
	const port = Number(process.env.PORT ?? 3000);
	const host = process.env.HOST ?? "0.0.0.0";
	const dev = process.env.NODE_ENV !== "production";
	installPublicFetch();
	const runtime = createNodeRuntime();
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/mailflare`

Remote `git@github.com:coworkinc/mailflare.git`

Revision `6bd59fee315775aa9ff8c59474d6c45e390f45d8` · 0.6.5 · TypeScript, JavaScript, Python

Repository owner `coworkinc` · License record `LICENSE`
