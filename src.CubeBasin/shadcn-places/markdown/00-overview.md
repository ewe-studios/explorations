# shadcn-places — Build stable geographic dimensions

The places project supplies geographic lookup and localized labels. It can enrich an analytics dimension outside the event write path.

[All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Execution boundary

The Worker exports staging, build and name refresh workflows. Its label helpers distinguish local names from locale-specific presentation. Use stable codes in events and resolve display text at the edge of the report.

```mermaid
flowchart TD
    N0["Source staging"] --> N1["Database build"] --> N2["Place lookup"]
```

## What to check in a product

**Key insight.** A language change should alter the chart label without splitting a country into two groups. Save the reference release for historical attribution. Map unknown codes to a visible bucket and keep location precision to the minimum required.

```mermaid
flowchart TD
    N0["Place code"] --> N1["Locale choice"] --> N2["Display name"]
```

## Source evidence

Source `shadcn-places/src/index.ts:47`

```ts
export { RefreshNames } from "./refresh.ts"

/**
 * The ETL's top half, staged on Cloudflare rather than on somebody's laptop.
 *
 * Exported here for the same reason as the refresh: a `[[workflows]]` binding
```

Source `shadcn-places/src/index.ts:159`

```ts
function endonymOf(code: string): string {
  const tag = code === "tl" ? "fil" : code
  try {
    return new Intl.DisplayNames([tag], { type: "language", fallback: "none" }).of(tag) ?? code
  } catch {
    return code
```

Source `shadcn-places/src/index.ts:168`

```ts
function nameOf(code: string, inLocale: string): string {
  try {
    return new Intl.DisplayNames([inLocale], { type: "language", fallback: "none" }).of(code) ?? code
  } catch {
    return code
  }
```

## Continue

[Architecture and packages](01-architecture.md) · [Local index](README.md)
