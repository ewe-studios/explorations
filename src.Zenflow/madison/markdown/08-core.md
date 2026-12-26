# Keep business logic portable

@madison/core lives in `packages/core`. This package shares logic between the web application and the scheduler. Conditional imports select host-specific implementations.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["packages/core"] --> N0_2["zernio-api/client.ts"]
```

## Trace the boundary

The manifest declares these internal dependencies. @madison/chat-tools, @madison/errors.

`madison/packages/core/package.json:1`

```json
{
  "name": "@madison/core",
  "version": "0.0.0",
  "private": true,
  "description": "Madison's logic, shared by the web app (apps/web/) and the scheduler (apps/scheduler/) through the @madison/core/* path alias.",
  "imports": {
```


`madison/packages/core/zernio-api/client.ts:227`

```ts
export const zernioApiKey = (env: Env): string | undefined =>
  inCloud(env) ? (workspaceContext()?.zernioKey ?? undefined) : (envZernioKey(env) ?? held.__madisonStoredZernioKey);

const ZERNIO_V2 = 'https://api.zernio.com/v2';

/** Where v2 is. Another `ZERNIO_URL` than Zernio's own (a test server) serves v2 under `/v2`. */
export function zernioV2Url(env: Env = process.env): string {
  const site = env.ZERNIO_URL?.replace(/\/$/, '');
  return !site || site === 'https://zernio.com' ? ZERNIO_V2 : `${site}/v2`;
}

/** The client for v2, whose paths start after `/v2`: `/account-health`. */
export function zernioV2(
  apiKey: string,
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** A single import can resolve differently under a worker. Verify the selected host before comparing configuration reads.

`madison/packages/core/package.json:7`

```json
    "#company-settings": {
      "workerd": "./madison/company-settings.worker.ts",
      "browser": "./madison/company-settings.browser.ts",
      "default": "./madison/company-settings.ts"
    }
  },
  "scripts": {
    "test": "vitest run",
    "typecheck": "tsc --noEmit",
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Select settings by application](07-config.md)

Next · [Translate failures for an operator](09-errors.md)
