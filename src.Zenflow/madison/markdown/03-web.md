# Route an unsigned visitor

@madison/web lives in `apps/web`. The proxy reads session state and rewrites the internal page headers. A protected page can redirect to login with a return address.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["apps/web"] --> N0_2["proxy.ts"]
```

## Trace the boundary

The manifest declares these internal dependencies. @madison/config, @madison/core, @madison/errors.

`madison/apps/web/package.json:1`

```json
{
  "name": "@madison/web",
  "version": "0.0.0",
  "private": true,
  "description": "Madison's web app: the landing page, Log in with Zernio and the staff app.",
  "scripts": {
```


`madison/apps/web/proxy.ts:30`

```ts
export function proxy(request: NextRequest): NextResponse {
  const { pathname, search, searchParams } = request.nextUrl;
  const moved = pathname === LOGIN ? '/' : newAddressOf(pathname);
  if (moved) return noStore(NextResponse.redirect(new URL(`${moved}${search}`, request.nextUrl), 307));
  const signedIn = Boolean(getSessionCookie(request));
  const forLogin = asksForLogin(searchParams);
  // For the page: always written or dropped here, so what the browser sends under these names never counts.
  const headers = new Headers(request.headers);
  headers.set(PAGE_ADDRESS, `${pathname}${search}`);
  headers.delete(SHOWS_LOGIN);
  if (pathname === '/' && (forLogin || !signedIn)) {
    headers.set(SHOWS_LOGIN, '1');
    // The query of an old link (`/?view=chat`) is of a page of the app, and the login goes on there. The login's own query is not.
    if (forLogin) headers.delete(PAGE_ADDRESS);
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** A read redirect can preserve its method. A form redirect uses 303 so the browser does not submit the original form to login.

`madison/apps/web/package.json:7`

```json
    "dev": "next dev",
    "build": "next build",
    "start": "node ../../packages/config/src/cli.ts web && next start -H 127.0.0.1",
    "cloud:build": "vite build",
    "test": "vitest run",
    "typecheck": "next typegen && tsc --noEmit"
  },
  "dependencies": {
    "@madison/config": "workspace:*",
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Build the public pages](02-landing.md)

Next · [Place the agent service](04-server.md)
