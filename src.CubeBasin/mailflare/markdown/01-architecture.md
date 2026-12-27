# mailflare source map

Mailflare handles inbound mail, outgoing queues and webhook retries. These paths have different business meanings.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/mailflare`

Remote `git@github.com:coworkinc/mailflare.git`

Revision `6bd59fee315775aa9ff8c59474d6c45e390f45d8` · 0.6.5 · TypeScript, JavaScript, Python

Repository owner `coworkinc` · License record `LICENSE`

## Package boundaries

- [mailflare](02-mailflare.md) — `package.json`
- [mailflare-email-relay](03-mailflare-email-relay.md) — `deploy/cloudflare-email-relay/package.json`
- [@mailflare/plugin-sdk](04-mailflare-plugin-sdk.md) — `src/plugins/sdk/package.json`

The inventory uses tracked files at the recorded revision. It counts 2747 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["mailflare"] --> N1["package.json"] --> N2["mailflare"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 1947 |
| `tests/` | 316 |
| `drizzle/` | 249 |
| `docs/` | 50 |
| `public/` | 44 |
| `scripts/` | 30 |
| `server/` | 28 |
| `changelog/` | 18 |
| `skills/` | 10 |
| `.github/` | 6 |
| `deploy/` | 6 |
| `screenshots/` | 6 |
| `implementations/` | 3 |
| `.claude/` | 1 |
| `.vscode/` | 1 |

## Verification targets

Test paths include `src/app/api/agent/mcp-credentials/test/route.ts`, `src/app/api/webhooks/[id]/test/route.ts`, `tests/account-alias-selection.test.mjs`, `tests/account-detail-contacts.test.mjs`, `tests/account-password-race.test.mjs`, `tests/account-setup.test.mjs`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["server/index.ts:6"]
    N0 --> N2["server/index.ts:16"]
    N0 --> N3["server/index.ts:33"]
```

## Entry points

Source `mailflare/server/index.ts:6`

```ts
import { getUserAndSessionId } from "@/lib/auth/session";
import { getSessionTokenFromRequest } from "@/lib/realtime/utils";
import { processInboundMessage } from "@/lib/email/inbound";
```

Source `mailflare/server/index.ts:16`

```ts
import { processPluginJob } from "@/lib/plugins/host";
import { applyPluginMigrations } from "@/lib/plugins/migrations";
import { isImportJobMessage, isInboundQueueMessage, isPluginJobMessage, isWebhookRetryMessage } from "../worker-utils";
```

Source `mailflare/server/index.ts:33`

```ts
async function main() {
	const port = Number(process.env.PORT ?? 3000);
	const host = process.env.HOST ?? "0.0.0.0";
```

## Continue

[First package](02-mailflare.md) · [All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
