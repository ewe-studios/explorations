---
location: /Volumes/MacSSD/GitSources/src.Zernio/unified-inbox
repository: git@github.com:zernio-dev/unified-inbox.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 3d62be18923df6fa22fa01037a2057254553206d
language: TypeScript
---

# unified-inbox · Follow a manual inbox request

Unified Inbox exposes conversations to a browser through server routes. It is a separate client of Zernio. It does not need the ZernFlow graph to read a thread.

```mermaid
flowchart TD
    N0_0["Browser"] --> N0_1["Conversation route"] --> N0_2["Server credential"] --> N0_3["Zernio"]
```

## Trace the boundary

The server chooses the upstream base from ZERNIO_API_URL or its default. It can reject a request when the configured key is absent. The query helper copies selected names. For a history request compare the browser query with the forwarded query before diagnosing a missing page.

`unified-inbox/src/lib/server/zernio.ts:1`

```ts
const BASE = (process.env.ZERNIO_API_URL || 'https://zernio.com/api').replace(/\/$/, '');

// fetch() supports half-duplex streaming bodies but RequestInit doesn't declare `duplex` yet.
interface DuplexRequestInit extends RequestInit {
  duplex: 'half';
}

const FORWARDED_HEADERS = [
  'content-type',
  'x-ratelimit-limit',
```


`unified-inbox/src/lib/server/zernio.ts:20`

```ts
export function hasApiKey(): boolean {
  return Boolean(process.env.ZERNIO_API_KEY);
}

export function missingKeyResponse(): Response {
  return Response.json(
    {
      error: 'ZERNIO_API_KEY is not set. Add it to your environment and restart.',
      code: 'missing_api_key',
    },
    { status: 500 },
  );
}

export function zernioFetch(path: string, init?: RequestInit): Promise<Response> {
  const headers = new Headers(init?.headers);
  headers.set('Authorization', `Bearer ${process.env.ZERNIO_API_KEY}`);
  return fetch(`${BASE}${path}`, { ...init, headers, cache: 'no-store' });
}
```


```mermaid
flowchart TD
    N0_0["Allowed query"] --> N0_1["Forward to upstream"] --> N0_2["Preserve selected response headers"]
    N1_0["Missing credential"] --> N1_1["Local error response"]
```

## What to check

**Key insight** A local error can occur before the upstream sees a request. A successful read here isolates remote history from ZernFlow contact creation. Compare credentials and thread identifiers across both apps before interpreting a difference.

`unified-inbox/src/lib/server/zernio.ts:40`

```ts
function pickForwardHeaders(from: Headers): Headers {
  const headers = new Headers();
  for (const name of FORWARDED_HEADERS) {
    const value = from.get(name);
    if (value) headers.set(name, value);
  }
  return headers;
}

/** Forward an upstream response unchanged: body stream, status, and rate-limit headers. */
export function passthrough(upstream: Response): Response {
  return new Response(upstream.body, {
    status: upstream.status,
    headers: pickForwardHeaders(upstream.headers),
  });
}
```


`unified-inbox/src/lib/server/zernio.ts:64`

```ts
export function forwardQuery(req: Request, allowed: string[]): string {
  const incoming = new URL(req.url).searchParams;
  const out = new URLSearchParams();
  for (const key of allowed) {
    const value = incoming.get(key);
    if (value !== null) out.set(key, value);
  }
  const qs = out.toString();
  return qs ? `?${qs}` : '';
}

/** One-shot proxy: forward allowed query params and (optionally) the JSON body, return passthrough. */
export async function proxy(opts: {
  req: Request;
  path: string;
  method?: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';
  query?: string[];
  jsonBody?: boolean;
}): Promise<Response> {
  const { req, path, method = 'GET', query = [], jsonBody = false } = opts;
  const init: RequestInit = { method };
  if (jsonBody) {
    let body: unknown;
    try {
      body = await req.json();
    } catch {
      return Response.json(
        { error: 'Invalid JSON body', code: 'invalid_field_value' },
        { status: 400 },
      );
    }
    init.body = JSON.stringify(body);
    init.headers = { 'content-type': 'application/json' };
  }
```


## Reading order

- [Follow a manual inbox request](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`3d62be18923df6fa22fa01037a2057254553206d` · TypeScript · MIT License

The source contains 113 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/unified-inbox`.
