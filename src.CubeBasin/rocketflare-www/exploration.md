---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-www
repository: git@github.com:rocketflare-dev/rocketflare-www.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# rocketflare-www — Keep marketing counts consistent

The public site normalizes page addresses and proxies the repository star count. It illustrates why acquisition metrics need canonical page keys.

[All repositories](../README.md) · [leo](../leo/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

movedRedirect handles renamed paths. canonicalRedirect normalizes the host and scheme. githubStars fetches a repository count through a shared request. These are site delivery operations.

```mermaid
flowchart TD
    N0["Old address"] --> N1["Moved redirect"] --> N2["New address"]
```

## What to check in a product

**Key insight.** Group visits by the final canonical path. Preserve an allowed campaign field separately. Filter redirect requests before counting views. A cached star count is a snapshot. Summing that value across visits would multiply it by traffic.

```mermaid
flowchart TD
    N0["Browser"] --> N1["Stars proxy"] --> N2["GitHub"]
```

## Source evidence

Source `rocketflare-www/worker/index.ts:83`

```ts
export function movedRedirect(url: URL): Response | null {
	const md = url.pathname.endsWith('.md')
	const page = md ? `${url.pathname.slice(0, -3)}/` : url.pathname
	const path = page.endsWith('/') ? page : `${page}/`
	// Exact moves first, so an old address answers with one redirect; then the whole renamed section.
	const to = MOVED[path] ?? (path.startsWith('/capabilities/') ? path.replace('/capabilities/', '/guide/') : undefined)
```

Source `rocketflare-www/worker/index.ts:103`

```ts
export function canonicalRedirect(url: URL, headers: Headers): Response | null {
	// Only ever redirect a request that really arrived at Cloudflare's edge.
	// `wrangler dev` fabricates BOTH the URL and the Host header from the
	// configured custom domain — the Worker is handed
	// http://rocketflare.dev/… while the reader is on 127.0.0.1 — and then
	// rewrites Location back to the local address, so trusting either one
```

Source `rocketflare-www/worker/index.ts:134`

```ts
async function githubStars(): Promise<Response> {
	try {
		const res = await fetch(`https://api.github.com/repos/${REPO}`, {
			headers: {
				// GitHub rejects requests without one.
				'User-Agent': 'rocketflare-www',
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-www`

Remote `git@github.com:rocketflare-dev/rocketflare-www.git`

Revision `9d6636c26c78b81945d303b5e81d9e2ab5233b59` · 0.0.1 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `No top-level license located`
