# finius source map

Finius tracks coding tool usage and cost. Its Hono service accepts signals through OpenTelemetry Protocol routes.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/finius`

Remote `git@github.com:cliftonc/finius.git`

Revision `37c9a160d215dab3e296b3facce167cc2afe3789` · 0.1.15 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [@cliftonc/finius](02-cliftonc-finius.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 165 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["finius"] --> N1["package.json"] --> N2["@cliftonc/finius"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 112 |
| `tests/` | 22 |
| `docs/` | 9 |
| `.github/` | 2 |
| `public/` | 2 |
| `scripts/` | 2 |
| `setup/` | 1 |

## Verification targets

Test paths include `tests/api.test.ts`, `tests/auth.test.ts`, `tests/claude-settings.test.ts`, `tests/claude.test.ts`, `tests/client.test.ts`, `tests/codex-config.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/server/app.ts:39"]
    N0 --> N2["src/server/app.ts:214"]
    N0 --> N3["src/server/app.ts:641"]
```

## Entry points

Source `finius/src/server/app.ts:39`

```ts
export function createApp({ storage, events, cronToken, rawRetentionDays = 7, authSecret, oauth }: AppOptions) {
  const app = new Hono();
  const github = oauth?.github;
```

Source `finius/src/server/app.ts:214`

```ts
  app.post("/otlp/v1/metrics", async (c) => {
    const body = await readOtlpBody(c, "metrics");
    if (body instanceof OtlpDecodeError) return c.json({ error: body.message }, body.status as 400 | 415);
```

Source `finius/src/server/app.ts:641`

```ts
async function readOtlpBody(c: Context, kind: OtlpSignal): Promise<unknown | OtlpDecodeError> {
  const raw = Buffer.from(await c.req.arrayBuffer());
  const debugPath = process.env.FINIUS_DEBUG_OTEL;
```

## Continue

[First package](02-cliftonc-finius.md) · [All repositories](../../README.md) · [houston](../../houston/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
