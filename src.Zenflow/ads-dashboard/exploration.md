---
location: /Volumes/MacSSD/GitSources/src.Zernio/ads-dashboard
repository: git@github.com:zernio-dev/ads-dashboard.git
explored_at: 2026-12-26T15:56:32+00:00
revision: f7ee7129bb8f6f4c0aa5d28b8d648b14b51ae302
language: TypeScript and React
---

# ads-dashboard · Constrain the browser to advertising reads

The dashboard proxies selected advertising reads through Next.js. The proxy chooses a credential for each request and restricts the upstream path.

```mermaid
flowchart TD
    N0_0["Dashboard"] --> N0_1["Local GET"] --> N0_2["Path allowlist"] --> N0_3["Credential selection"] --> N0_4["Version 2 read"]
```

## Trace the boundary

A request for v2/ad-accounts reaches the allowed branch. An inbox send is outside this route. The handler returns 404 for a rejected path. For an allowed path it prefers x-zernio-key and falls back to ZERNIO_API_KEY. Missing or malformed keys return 401.

`ads-dashboard/lib/proxy-allowlist.ts:1`

```ts
const SEGMENT_RE = /^[A-Za-z0-9_-]+$/;

// Read-only allowlist: the dashboard only ever needs to list accounts and
// read ads data, so anything outside these v2 reads is refused before it can
// reach the upstream API.
export function resolveUpstreamPath(segments: string[]): string | null {
  if (segments.some((s) => !SEGMENT_RE.test(s))) return null;
  const path = segments.join('/');
  if (path === 'v2/accounts' || path === 'v2/ad-accounts' || path === 'v2/metrics/ad-accounts') {
    return path;
  }
  if (/^v2\/ad-accounts\/[^/]+\/campaigns$/.test(path)) return path;
  if (/^v2\/ads\/[^/]+(\/previews)?$/.test(path)) return path;
  return null;
}
```


`ads-dashboard/app/api/zernio/[...path]/route.ts:19`

```ts
  const params = await segmentData.params;
  const upstreamPath = resolveUpstreamPath(params.path);
  if (!upstreamPath) {
    return NextResponse.json(
      { error: { code: 'not_found', message: 'Path not allowed' } },
      { status: 404 },
    );
  }

  const key = req.headers.get('x-zernio-key') || process.env.ZERNIO_API_KEY;
  if (!key) {
    return NextResponse.json(
      { error: { code: 'unauthorized', message: 'No API key provided' } },
      { status: 401 },
    );
  }
  if (!KEY_RE.test(key)) {
    return NextResponse.json(
      { error: { code: 'unauthorized', message: 'Malformed API key' } },
      { status: 401 },
    );
```


```mermaid
flowchart TD
    N0_0["Upstream response"] --> N0_1["Forward status and retry guidance"]
    N1_0["Transport failure"] --> N1_1["Local 502"]
```

## What to check

**Key insight** A 404 here can come from local validation. Check resolveUpstreamPath before debugging a remote account. A 502 from the catch block means the fetch failed before a response arrived.

`ads-dashboard/app/api/zernio/[...path]/route.ts:42`

```ts
  let upstream: Response;
  try {
    upstream = await fetch(`${API_BASE}/${upstreamPath}${req.nextUrl.search}`, {
      headers: { Authorization: `Bearer ${key}`, 'User-Agent': USER_AGENT },
      cache: 'no-store',
    });
  } catch {
    return NextResponse.json(
      { error: { code: 'upstream_unreachable', message: 'Could not reach the Zernio API' } },
      { status: 502 },
    );
  }

  const body = await upstream.text();
  const headers = new Headers({
    'content-type': upstream.headers.get('content-type') || 'application/json',
  });
  const retryAfter = upstream.headers.get('retry-after');
  if (retryAfter) headers.set('retry-after', retryAfter);
  return new NextResponse(body, { status: upstream.status, headers });
}
```


## Separate browser state from server state

The proxy handles each read independently. The browser can still persist a key in local storage. An explicit key option takes precedence over getStoredKey. A truthy key becomes x-zernio-key. If the header is absent, the server can use its environment key.

For ambiguous_account the browser can retry with the first accepted connection when no connectionId was supplied. That second request includes connectionId. It cannot take the same retry branch again. A 202 response resolves with status and retryAfterSeconds. Treating it as a finished report can hide a backfill in progress.


`ads-dashboard/lib/zernio/key-store.ts:1`

```ts
const STORAGE_KEY = 'zernio-api-key';

export function getStoredKey(): string | null {
  if (typeof window === 'undefined') return null;
  return window.localStorage.getItem(STORAGE_KEY);
}

export function setStoredKey(key: string): void {
  if (typeof window === 'undefined') return;
  window.localStorage.setItem(STORAGE_KEY, key);
}

export function clearStoredKey(): void {
  if (typeof window === 'undefined') return;
  window.localStorage.removeItem(STORAGE_KEY);
}
```



`ads-dashboard/lib/zernio/client.ts:28`

```ts
export async function zernioGet<T>(
  path: string,
  params?: Params,
  opts?: { key?: string },
): Promise<ZernioResult<T>> {
  const search = new URLSearchParams();
  for (const [name, value] of Object.entries(params ?? {})) {
    if (value !== undefined) search.set(name, String(value));
  }
  const qs = search.size > 0 ? `?${search.toString()}` : '';

  const key = opts?.key ?? getStoredKey();
  const headers: Record<string, string> = {};
  if (key) headers['x-zernio-key'] = key;

  const res = await fetch(`/api/zernio/${path}${qs}`, { headers, cache: 'no-store' });
```



`ads-dashboard/lib/zernio/client.ts:45`

```ts
  if (!res.ok && res.status !== 202) {
    let code = `http_${res.status}`;
    let message = `Request failed with status ${res.status}`;
    try {
      const body = (await res.json()) as {
        error?: { code?: string; message?: string; accepted?: string[] };
      };
      if (body.error?.code) code = body.error.code;
      if (body.error?.message) message = body.error.message;
      const connectionId = body.error?.accepted?.[0];
      if (code === 'ambiguous_account' && connectionId && params?.connectionId === undefined) {
        return zernioGet<T>(path, { ...params, connectionId }, opts);
      }
    } catch {
      // non-JSON error body; keep the generic message
    }
    throw new ZernioApiError({ status: res.status, code, message });
  }

  const retryAfter = res.headers.get('retry-after');
  return {
    data: (await res.json()) as T,
    status: res.status,
    retryAfterSeconds: retryAfter ? Number(retryAfter) : null,
  };
}
```

## Reading order

- [Constrain the browser to advertising reads](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`f7ee7129bb8f6f4c0aa5d28b8d648b14b51ae302` · TypeScript and React · MIT License

The source contains 64 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/ads-dashboard`.
