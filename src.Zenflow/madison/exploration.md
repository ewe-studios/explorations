---
location: /Volumes/MacSSD/GitSources/src.Zernio/madison
repository: git@github.com:zernio-dev/madison.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 12a4c389f0564110c7577801f8dfa3b903dbbb5e
language: TypeScript
---

# madison · Follow an advertising query through Madison

Madison manages advertising work in its own applications. It reads Zernio data through a client in packages/core. The scheduler starts after the database migration command succeeds.

```mermaid
flowchart TD
    N0_0["Local startup"] --> N0_1["Migration"] --> N0_2["Scheduler"]
    N1_0["Advertising request"] --> N1_1["Core client"] --> N1_2["Zernio"]
```

## Trace the boundary

For an ad set filter containing two identifiers, the client joins values with a comma. An empty list could broaden a query to every set. The client refuses it. A comma inside one value would change the number of selected items. The same guard rejects that case.

`madison/package.json:3`

```json
  "private": true,
  "description": "Madison is an open source AI agent for your Google and Meta ads",
  "scripts": {
    "start": "MADISON_MIGRATE_ON_START=1 pnpm migrate && exec pnpm --filter @madison/scheduler start",
    "rotate-keys": "pnpm --filter @madison/scheduler rotate-keys",
    "sync-rules": "pnpm --filter @madison/scheduler sync-rules",
    "migrate": "node packages/core/db/migrate.ts",
    "test": "pnpm --recursive --filter '!@madison/e2e' --if-present test",
    "typecheck": "pnpm --recursive --if-present typecheck",
```


`madison/packages/core/zernio-api/client.ts:73`

```ts

function urlOf(baseUrl: string, path: string, query: ZernioApiQuery = {}): string {
  if (!path.startsWith('/')) throw new Error(`the path must start with /: ${path}`);
  const url = new URL(`${baseUrl.replace(/\/$/, '')}${path}`);
  for (const [key, value] of Object.entries(query)) {
    if (value === undefined) continue;
    if (Array.isArray(value)) {
      if (value.length === 0) throw new Error(`${key} is an empty list, which Zernio reads as no filter`);
      const withComma = value.find((item) => item.includes(','));
      if (withComma !== undefined) throw new Error(`${key} has an item with a comma: ${withComma}`);
    }
    url.searchParams.set(key, Array.isArray(value) ? value.join(',') : String(value));
  }
  return url.toString();
```


```mermaid
flowchart TD
    N0_0["Valid response"] --> N0_1["Schema check"] --> N0_2["Typed result"]
    N1_0["Wrong shape"] --> N1_1["Diagnostic with field path"]
```

## What to check

**Key insight** A successful transport can return an unusable answer. The schema check distinguishes that failure from rate limiting or timeout. Check the error reason before changing a filter. Cloud and local installations also select credentials differently.

`madison/packages/core/zernio-api/client.ts:16`

```ts

export class ZernioApiError extends Error {
  constructor(
    message: string,
    public readonly reason: ZernioApiErrorReason,
    public readonly details: {
      status?: number;
      code?: string;
      retryAfterSeconds?: number;
      /** Zernio's own text. */ said?: string;
      /** v2's `error.details`. */ info?: unknown;
    } = {},
  ) {
    super(message);
    this.name = 'ZernioApiError';
```


`madison/packages/core/zernio-api/client.ts:180`

```ts
    const parsed = schema.safeParse(answer);
    if (!parsed.success) {
      const issue = parsed.error.issues[0];
      throw new ZernioApiError(`${name}: unexpected answer (${issue?.path.join('.') || 'body'}: ${issue?.message ?? 'invalid'})`, 'shape', {
        status: response.status,
      });
    }
    return parsed.data;
  }

  return {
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
  env: Env = process.env,
  options: Pick<ZernioApiOptions, 'timeoutMs' | 'fetchImpl'> = {},
): ZernioApi {
  return createZernioApi({ baseUrl: zernioV2Url(env), apiKey, ...options });
```


## Reading order

- [Follow an advertising query through Madison](markdown/00-overview.md)
- [Install the local application](markdown/01-cli.md)
- [Build the public pages](markdown/02-landing.md)
- [Route an unsigned visitor](markdown/03-web.md)
- [Place the agent service](markdown/04-server.md)
- [Start the timed worker](markdown/05-scheduler.md)
- [Share a tool definition](markdown/06-chat-tools.md)
- [Select settings by application](markdown/07-config.md)
- [Keep business logic portable](markdown/08-core.md)
- [Translate failures for an operator](markdown/09-errors.md)
- [Construct a job prompt](markdown/10-jobs.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`12a4c389f0564110c7577801f8dfa3b903dbbb5e` · TypeScript · Apache License

The source contains 2,581 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/madison`.
