# frontend

Displays query performance and execution information in the BendSQL frontend.

Source `bendsql/frontend/package.json:1`. This page covers `frontend` at `e01f9b1a7e28`.

## Where the code lives

`frontend/pages/index.tsx`, `frontend/src/utills/index.ts`, `frontend/src/constants/index.ts`, `frontend/next.config.js`, `frontend/postcss.config.js`, `frontend/tailwind.config.js`.

Selected declarations and module names in source order include `getPercent`, `transformErrors`, `ALL_NODE_ID`, `OUTPUT_ROWS`, `pathMoon`, `pathArrow`, `Document`, `formatRelativeTime`, `formatRows`, `getTextWidth`, `mapEdgesLineWidth`, `createRoundedRectPath`, `getDealData`, `getEdges`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["frontend"] --> N2["package.json"] --> N3["frontend"]
```

## Dependency boundary

Declared dependencies include `@ant-design/charts`, `@codemirror/autocomplete`, `@codemirror/lang-python`, `@codemirror/lang-sql`, `@codemirror/language`, `@codemirror/state`, `@codemirror/view`, `@lezer/highlight`, `@uiw/codemirror-theme-github`, `@uiw/codemirror-theme-vscode`, `@uiw/codemirror-theme-xcode`, `@uiw/codemirror-themes`, `@uiw/react-codemirror`, `antd`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["frontend"] --> N1["@ant-design/charts"]
```

## Source coverage

This directory contains 51 tracked paths outside nested package directories. The index found declarations in 33. The following files have the most matches. Counts include fields and test helpers.

- `frontend/src/types/ProfileGraphDashboard.ts` · 96 matches
- `frontend/src/types/notebook.ts` · 28 matches
- `frontend/src/components/NotebookCell.tsx` · 27 matches
- `frontend/src/context/DsnContext.tsx` · 22 matches

## Read the implementation

Source `bendsql/frontend/pages/index.tsx:1`

```tsx
import React from 'react';
import Head from 'next/head';
import SQLQuery from '../src/SQLQuery';
```

Source `bendsql/frontend/src/utills/index.ts:1`

```ts
export * from "./graph";
export * from "./time";

/**
```

Source `bendsql/frontend/src/constants/index.ts:1`

```ts
export const ALL_NODE_ID = "all";

export const OUTPUT_ROWS = "OutputRows";
```

## Verification

Declared script names include `dev`, `build`, `start`, `lint`.

**Integration check.** Resolve `@ant-design/charts` in the environment that builds `frontend`. Record the version before comparing results across deployments.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](07-databend-driver-macros.md)
