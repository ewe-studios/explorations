# shadcn-places source map

The places project supplies geographic lookup and localized labels. It can enrich an analytics dimension outside the event write path.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/shadcn-places`

Remote `git@github.com:joeblew999/shadcn-places.git`

Revision `ff2eb9dcc63e048fb2dc76430f0e4713ee58b2fd` · 0.1.0 · TypeScript

Repository owner `joeblew999` · License record `LICENSE`

## Package boundaries

- [shadcn-places](02-shadcn-places.md) — `package.json`
- [shadcn-places-example](03-shadcn-places-example.md) — `example/package.json`

The inventory uses tracked files at the recorded revision. It counts 107 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["shadcn-places"] --> N1["package.json"] --> N2["shadcn-places"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `scripts/` | 23 |
| `src/` | 17 |
| `tests/` | 15 |
| `.plans/` | 12 |
| `example/` | 11 |
| `migrations/` | 8 |
| `data/` | 3 |
| `public/` | 3 |

## Verification targets

Test paths include `tests/api/install.test.ts`, `tests/api/service.test.ts`, `tests/api/zip-live.test.ts`, `tests/repo/d1-import.test.ts`, `tests/repo/data.test.ts`, `tests/repo/geonames.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/index.ts:47"]
    N0 --> N2["src/index.ts:159"]
    N0 --> N3["src/index.ts:168"]
```

## Entry points

Source `shadcn-places/src/index.ts:47`

```ts
export { RefreshNames } from "./refresh.ts"

/**
```

Source `shadcn-places/src/index.ts:159`

```ts
function endonymOf(code: string): string {
  const tag = code === "tl" ? "fil" : code
  try {
```

Source `shadcn-places/src/index.ts:168`

```ts
function nameOf(code: string, inLocale: string): string {
  try {
    return new Intl.DisplayNames([inLocale], { type: "language", fallback: "none" }).of(code) ?? code
```

## Continue

[First package](02-shadcn-places.md) · [All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
