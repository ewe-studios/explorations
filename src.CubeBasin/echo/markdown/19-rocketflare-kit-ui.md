# @rocketflare/kit-ui

Defines interface units, branding and settings components for the host.

Source `echo/packages/kit-ui/package.json:1`. This page covers `packages/kit-ui` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-ui/src/kit-ui.tsx`, `packages/kit-ui/src/components/shared/index.ts`, `packages/kit-ui/src/components/permissions/index.ts`, `packages/kit-ui/src/display/mcp.ts`, `packages/kit-ui/src/streams/sse.ts`, `packages/kit-ui/src/hooks/useMcp.ts`.

Selected declarations and module names in source order include `KitUiUnit`, `SettingsTabInfo`, `KitSettings`, `KitBrand`, `KitTheme`, `KIT_THEMES`, `KitShell`, `KIT_SHELL`, `ThemeListError`, `NEUTRAL_BRAND`, `KitUiInput`, `KitUi`, `createKitUi`, `NavSourceError`, `KitUiMissingError`, `KitUiProvider`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-ui"] --> N2["package.json"] --> N3["@rocketflare/kit-ui"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`.

Other manifests here that declare this name include `@echo/web`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-contracts`, `date-fns`, `react-markdown`, `remark-gfm`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/web"] --> N1["@rocketflare/kit-ui"] --> N2["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 316 tracked paths outside nested package directories. The index found declarations in 297. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-ui/src/kit-ui.tsx` · 103 matches
- `packages/kit-ui/src/components/agents/timeline/timelineModel.ts` · 75 matches
- `packages/kit-ui/src/navigation/nav-config.ts` · 73 matches
- `packages/kit-ui/src/components/plugins/plugin-slots.ts` · 61 matches

## Read the implementation

Source `echo/packages/kit-ui/src/kit-ui.tsx:18`

```tsx
import { unitChatCardProblem } from '@rocketflare/kit-contracts/ai/chat'
import type { LoginPanelArt } from '@rocketflare/kit-contracts/branding'
import type { KitContractsSlice } from '@rocketflare/kit-contracts/registry/contracts'
import { unitEntityProblem } from '@rocketflare/kit-contracts/registry/realtime'
```

Source `echo/packages/kit-ui/src/kit-ui.tsx:22`

```tsx
import {
  type ComponentType,
  createContext,
  type ReactNode,
```

Source `echo/packages/kit-ui/src/kit-ui.tsx:30`

```tsx
import { installUpdateRecovery } from './api/app-version'
import {
  type AppQueryKeys,
  type MergedQueryKeys,
```

## Verification

Start with `packages/kit-ui/tests/config/date-wording.test.ts`, `packages/kit-ui/tests/config/dev-accounts.test.ts`, `packages/kit-ui/tests/config/document-helpers.test.ts`, `packages/kit-ui/tests/config/input-value-labels.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/web` when changing `@rocketflare/kit-ui`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](20-rocketflare-plugin-example-feature.md)
