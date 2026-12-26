---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/finius
repository: git@github.com:cliftonc/finius.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# finius — Distinguish telemetry from billed usage

Finius tracks coding tool usage and cost. Its Hono service accepts signals through OpenTelemetry Protocol routes.

[All repositories](../README.md) · [houston](../houston/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The app constructor takes storage, events and retention settings. Signal routes distinguish metrics, logs and traces. readOtlpBody receives the signal kind. A decoder failure should remain visible separately from a legitimate zero measurement.

```mermaid
flowchart TD
    N0["OpenTelemetry payload"] --> N1["Signal decoder"] --> N2["Usage service"]
```

## What to check in a product

**Key insight.** Compare the same session observed through a log and a metric. Pick one authoritative token counter before calculating cost. Keep provider, model, currency and price revision. Never treat a repeated cumulative counter as a new increment.

```mermaid
flowchart TD
    N0["Metrics or logs"] --> N1["Local storage"] --> N2["Cost analysis"]
```

## Source evidence

Source `finius/src/server/app.ts:39`

```ts
export function createApp({ storage, events, cronToken, rawRetentionDays = 7, authSecret, oauth }: AppOptions) {
  const app = new Hono();
  const github = oauth?.github;
  const githubEnabled = !!(github?.enabled && github.clientId && github.clientSecret && github.requiredOrg && github.callbackUrl);
  // Secure Mode is active when EITHER a master password is set OR GitHub OAuth is configured. OAuth
  // alone must lock the server (otherwise the login button would be decorative and every endpoint open).
```

Source `finius/src/server/app.ts:214`

```ts
  app.post("/otlp/v1/metrics", async (c) => {
    const body = await readOtlpBody(c, "metrics");
    if (body instanceof OtlpDecodeError) return c.json({ error: body.message }, body.status as 400 | 415);
    const result = await storage.ingestOtelMetrics(body, await telemetryIdentity(c, storage));
    if (!result.duplicate) events.publish("ingest", { signal: "metrics", ...result });
    return c.json(result);
```

Source `finius/src/server/app.ts:641`

```ts
async function readOtlpBody(c: Context, kind: OtlpSignal): Promise<unknown | OtlpDecodeError> {
  const raw = Buffer.from(await c.req.arrayBuffer());
  const debugPath = process.env.FINIUS_DEBUG_OTEL;
  if (debugPath) {
    const line = JSON.stringify({ kind, at: Date.now(), contentType: c.req.header("content-type") ?? null, rawBase64: raw.toString("base64") });
    try {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/finius`

Remote `git@github.com:cliftonc/finius.git`

Revision `37c9a160d215dab3e296b3facce167cc2afe3789` · 0.1.15 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`
