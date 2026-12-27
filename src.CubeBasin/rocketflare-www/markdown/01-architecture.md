# rocketflare-www source map

The public site normalizes page addresses and proxies the repository star count. It illustrates why acquisition metrics need canonical page keys.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-www`

Remote `git@github.com:rocketflare-dev/rocketflare-www.git`

Revision `9d6636c26c78b81945d303b5e81d9e2ab5233b59` · 0.0.1 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `No top-level license located`

## Package boundaries

- [rocketflare-www](02-rocketflare-www.md) — `package.json`
- [rocketflare-www-verify](03-rocketflare-www-verify.md) — `scripts/verify/package.json`

The inventory uses tracked files at the recorded revision. It counts 318 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["rocketflare-www"] --> N1["package.json"] --> N2["rocketflare-www"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 284 |
| `scripts/` | 11 |
| `public/` | 10 |
| `worker/` | 2 |
| `.github/` | 1 |
| `docs/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["worker/index.ts:83"]
    N0 --> N2["worker/index.ts:103"]
    N0 --> N3["worker/index.ts:134"]
```

## Entry points

Source `rocketflare-www/worker/index.ts:83`

```ts
export function movedRedirect(url: URL): Response | null {
	const md = url.pathname.endsWith('.md')
	const page = md ? `${url.pathname.slice(0, -3)}/` : url.pathname
```

Source `rocketflare-www/worker/index.ts:103`

```ts
export function canonicalRedirect(url: URL, headers: Headers): Response | null {
	// Only ever redirect a request that really arrived at Cloudflare's edge.
	// `wrangler dev` fabricates BOTH the URL and the Host header from the
```

Source `rocketflare-www/worker/index.ts:134`

```ts
async function githubStars(): Promise<Response> {
	try {
		const res = await fetch(`https://api.github.com/repos/${REPO}`, {
```

## Continue

[First package](02-rocketflare-www.md) · [All repositories](../../README.md) · [leo](../../leo/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
