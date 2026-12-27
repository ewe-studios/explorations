# databend-docs source map

The documentation site publishes Databend instructions. Use it to find candidate engine features and then verify them against the deployed reader.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-docs`

Remote `git@github.com:databendlabs/databend-docs.git`

Revision `1e1aad28269eb7ebb4787bbfad65afd317a78083` · 0.0.0 · TypeScript, JavaScript, Python

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [databend-docs-v-2](02-databend-docs-v-2.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 3984 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["databend-docs"] --> N1["package.json"] --> N2["databend-docs-v-2"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `docs/` | 2849 |
| `static/` | 948 |
| `src/` | 127 |
| `i18n/` | 15 |
| `.github/` | 13 |
| `scripts/` | 9 |
| `pdf/` | 4 |

## Verification targets

Test paths include `scripts/webmcp.test.cjs`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["docusaurus.config.ts:8"]
    N0 --> N2["docusaurus.config.ts:16"]
    N0 --> N3["docusaurus.config.ts:23"]
```

## Entry points

Source `databend-docs/docusaurus.config.ts:8`

```ts
const { site } = process.env;
const siteName = site || "cn";
const isCN = siteName === "cn";
```

Source `databend-docs/docusaurus.config.ts:16`

```ts
const config: Config = {
  title: "Databend",
  staticDirectories: ["static", "./docs/public"],
```

Source `databend-docs/docusaurus.config.ts:23`

```ts
  onBrokenAnchors: "ignore",
  onBrokenLinks: "throw",
  favicon: "img/rect-icon.png",
```

## Continue

[First package](02-databend-docs-v-2.md) · [All repositories](../../README.md) · [databend](../../databend/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
