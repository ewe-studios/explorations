---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-docs
repository: git@github.com:databendlabs/databend-docs.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript, Python
---
# databend-docs — Check engine documentation by locale

The documentation site publishes Databend instructions. Use it to find candidate engine features and then verify them against the deployed reader.

[All repositories](../README.md) · [databend](../databend/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The site setting defaults to cn. It selects Chinese for that value and English otherwise. The production switch is separate. The configuration treats broken links as errors while ignoring broken anchors.

```mermaid
flowchart TD
    N0["Site setting"] --> N1["Language choice"] --> N2["Site configuration"]
```

## What to check in a product

**Key insight.** A working page can still contain an outdated section link. Pin the engine revision with any comparison query. Verify the actual table schema before copying an example into an operational guide.

```mermaid
flowchart TD
    N0["Documentation links"] --> N1["Build validation"] --> N2["Published guide"]
```

## Source evidence

Source `databend-docs/docusaurus.config.ts:8`

```ts
const { site } = process.env;
const siteName = site || "cn";
const isCN = siteName === "cn";
const lang = isCN ? "zh" : "en";

const { site_env } = process.env;
```

Source `databend-docs/docusaurus.config.ts:16`

```ts
const config: Config = {
  title: "Databend",
  staticDirectories: ["static", "./docs/public"],
  tagline,
  url: siteConfig[lang].docsHomeLink, // Your website URL
  baseUrl: "/",
```

Source `databend-docs/docusaurus.config.ts:23`

```ts
  onBrokenAnchors: "ignore",
  onBrokenLinks: "throw",
  favicon: "img/rect-icon.png",
  organizationName: "DatabendLabs",
  projectName: 'Databend', // Usually your repo name.
  future: {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-docs`

Remote `git@github.com:databendlabs/databend-docs.git`

Revision `1e1aad28269eb7ebb4787bbfad65afd317a78083` · 0.0.0 · TypeScript, JavaScript, Python

Repository owner `databendlabs` · License record `LICENSE`
