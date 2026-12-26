# @rocketflare/kit-ui

Defines interface units, branding and settings components for the host.

Source `rocketflare/packages/kit-ui/package.json:1`. This page covers `packages/kit-ui` at `9d7205085f79`.

## Where the code lives

`packages/kit-ui/src/kit-ui.tsx`, `packages/kit-ui/src/components/shared/index.ts`, `packages/kit-ui/src/components/permissions/index.ts`, `packages/kit-ui/src/display/mcp.ts`, `packages/kit-ui/src/streams/sse.ts`, `packages/kit-ui/src/hooks/useMcp.ts`.

Selected declarations and module names in source order include `KitUiUnit`, `SettingsTabInfo`, `KitSettings`, `KitBrand`, `KitTheme`, `KIT_THEMES`, `KitShell`, `KIT_SHELL`, `ThemeListError`, `NEUTRAL_BRAND`, `KitUiInput`, `KitUi`, `createKitUi`, `NavSourceError`, `KitUiMissingError`, `KitUiProvider`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-ui"] --> N2["package.json"] --> N3["@rocketflare/kit-ui"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`.

Other manifests here that declare this name include `@rocketflare/web`, `@rocketflare/kit-sdk`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-contracts`, `date-fns`, `react-markdown`, `remark-gfm`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/web"] --> N1["@rocketflare/kit-ui"] --> N2["@rocketflare/kit-contracts"]
```

## Read the implementation

Source `rocketflare/packages/kit-ui/src/kit-ui.tsx:18`

```tsx
import { unitChatCardProblem } from '@rocketflare/kit-contracts/ai/chat'
import type { LoginPanelArt } from '@rocketflare/kit-contracts/branding'
import type { KitContractsSlice } from '@rocketflare/kit-contracts/registry/contracts'
import { unitEntityProblem } from '@rocketflare/kit-contracts/registry/realtime'
```

Source `rocketflare/packages/kit-ui/src/kit-ui.tsx:22`

```tsx
import {
  type ComponentType,
  createContext,
  type ReactNode,
```

Source `rocketflare/packages/kit-ui/src/kit-ui.tsx:30`

```tsx
import { installUpdateRecovery } from './api/app-version'
import {
  type AppQueryKeys,
  type MergedQueryKeys,
```

## Verification

Start with `packages/kit-ui/tests/config/date-wording.test.ts`, `packages/kit-ui/tests/config/dev-accounts.test.ts`, `packages/kit-ui/tests/config/document-helpers.test.ts`, `packages/kit-ui/tests/config/input-value-labels.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/web` when changing `@rocketflare/kit-ui`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](20-rocketflare-plugin-example-feature.md)
