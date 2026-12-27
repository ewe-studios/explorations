# databend-docs-v-2

The documentation site publishes Databend instructions. Use it to find candidate engine features and then verify them against the deployed reader.

Source `databend-docs/package.json:1`. This page covers `.` at `1e1aad28269e`.

## Where the code lives

`src/api/index.tsx`, `src/types/index.ts`, `src/pages/index.tsx`, `static/Koala/index.js`, `static/ReoDev/index.js`, `src/theme/Logo/index.tsx`.

Selected declarations and module names in source order include `getAnswers`, `evaluateDocs`, `ICommonProps`, `Home`, `Logo`, `DocCard`, `DocRoot`, `NotFound`, `DocPaginator`, `StepsWrap`.


```mermaid
flowchart TD
    N0["databend-docs source tree"] --> N1["Root"] --> N2["package.json"] --> N3["databend-docs-v-2"]
```

## Dependency boundary

Declared dependencies include `@ant-design/icons`, `@docusaurus/core`, `@docusaurus/faster`, `@docusaurus/plugin-client-redirects`, `@docusaurus/preset-classic`, `@docusaurus/theme-mermaid`, `@mdx-js/react`, `@types/turndown`, `ahooks`, `antd`, `axios`, `baseline-browser-mapping`, `caniuse-lite`, `clsx`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-docs-v-2"] --> N1["@ant-design/icons"]
```

## Source coverage

This directory contains 3984 tracked paths outside nested package directories. The index found declarations in 90. The following files have the most matches. Counts include fields and test helpers.

- `generate-release-index.js` · 29 matches
- `src/webmcp/loader.ts` · 28 matches
- `src/types/download.ts` · 28 matches
- `src/plugins/fetch-databend-releases.js` · 26 matches

## Read the implementation

Source `databend-docs/src/api/index.tsx:1`

```tsx
import axios from 'axios';
import docusaurusConfig from '@generated/docusaurus.config';
const { customFields: { askBendUrl, cloudLink } = {} } = docusaurusConfig;
export function getAnswers(question: string) {
```

Source `databend-docs/src/types/index.ts:1`

```ts
import { ReactNode } from "react";

export interface ICommonProps {
  children: ReactNode;
```

Source `databend-docs/src/pages/index.tsx:1`

```tsx
import { Redirect } from '@docusaurus/router';

// Production: Vercel rewrites / to /guides/ (URL stays /)
// Development: Client-side redirect to /guides/
```

## Verification

Start with `scripts/webmcp.test.cjs`.

Declared script names include `docusaurus`, `start`, `generate-release-index`, `start:cn`, `start:en`, `generate:robots:cn`, `generate:robots:en`, `dev`, `dev:cn`, `dev:en`, `build`, `build:cn`.

**Integration check.** Resolve `@ant-design/icons` in the environment that builds `databend-docs-v-2`. Record the version before comparing results across deployments.

## Continue

[databend-docs](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
