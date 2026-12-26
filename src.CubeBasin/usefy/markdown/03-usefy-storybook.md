# @usefy/storybook

Presents interactive examples for checking component behavior.

Source `usefy/apps/storybook/package.json:1`. This page covers `apps/storybook` at `aad13425f300`.

## Where the code lives

`apps/storybook/.storybook/main.ts`, `apps/storybook/vitest.config.ts`, `apps/storybook/postcss.config.js`, `apps/storybook/tailwind.config.js`, `apps/storybook/.storybook/manager.ts`, `apps/storybook/.storybook/preview.ts`.

Selected declarations and module names in source order include `storyTheme`, `Default`, `ErrorCorrection`, `Shapes`, `Gradients`, `LogoAndSafety`, `Export`, `WifiRecipe`, `DarkSurface`, `ServerRendered`, `TicketPage`, `InteractionTest`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["apps/storybook"] --> N2["package.json"] --> N3["@usefy/storybook"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-click-any-where`, `@usefy/use-copy-to-clipboard`, `@usefy/use-counter`, `@usefy/use-debounce`, `@usefy/use-debounce-callback`, `@usefy/use-event-listener`, `@usefy/use-geolocation`, `@usefy/use-init`, `@usefy/use-intersection-observer`, `@usefy/use-local-storage`, `@usefy/use-memory-monitor`, `@usefy/confetti`, `@usefy/diff-viewer`, `@usefy/json-viewer`, `@usefy/memory-monitor`, `@usefy/network-indicator`, `@usefy/qr-code`, `@usefy/qr-scanner`, `@usefy/use-user-media`, `@usefy/scroll-progress`, `@usefy/signature-pad`, `@usefy/spotlight-tour`, `@usefy/virtual-keyboard`, `@usefy/use-on-click-outside`, `@usefy/use-resize-observer`, `@usefy/use-session-storage`, `@usefy/use-signal`, `@usefy/use-throttle`, `@usefy/use-throttle-callback`, `@usefy/use-timer`, `@usefy/use-toggle`, `@usefy/use-unmount`, `@usefy/use-timeout`, `@usefy/use-interval`, `@usefy/use-hover`, `@usefy/use-key-press`, `@usefy/use-map`, `@usefy/use-set`, `@usefy/use-list`, `@usefy/use-queue`, `@usefy/use-history-state`, `@usefy/use-step`, `@usefy/use-window-size`, `@usefy/use-network-state`, `@usefy/use-page-visibility`, `@usefy/use-idle`, `@usefy/use-is-client`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-previous`, `@usefy/use-latest`, `@usefy/use-event-callback`, `@usefy/use-update-effect`, `@usefy/use-mount`, `@usefy/use-is-first-render`, `@usefy/use-media-query`, `@usefy/use-preferred-color-scheme`, `@usefy/use-reduced-motion`, `@usefy/use-dark-mode`, `@usefy/use-document-title`, `@usefy/use-controllable-state`, `@usefy/use-merged-refs`, `@usefy/use-disclosure`, `@usefy/use-measure`, `@usefy/use-mutation-observer`, `@usefy/use-scroll-position`, `@usefy/use-scroll-lock`, `@usefy/use-hotkeys`, `@usefy/use-focus-trap`, `@usefy/use-focus-within`, `@usefy/use-long-press`, `@usefy/use-async-fn`, `@usefy/use-async`, `@usefy/use-polling`, `@usefy/use-raf-state`, `@usefy/use-object-state`, `@usefy/use-stack`, `@usefy/use-selection`, `@usefy/use-cookie`, `@usefy/use-infinite-scroll`, `@usefy/use-pagination`, `@usefy/use-permission`, `@usefy/use-script`.

Declared dependencies include `@usefy/use-click-any-where`, `@usefy/use-copy-to-clipboard`, `@usefy/use-counter`, `@usefy/use-debounce`, `@usefy/use-debounce-callback`, `@usefy/use-event-listener`, `@usefy/use-geolocation`, `@usefy/use-init`, `@usefy/use-intersection-observer`, `@usefy/use-local-storage`, `@usefy/use-memory-monitor`, `@usefy/confetti`, `@usefy/diff-viewer`, `@usefy/json-viewer`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-click-any-where"]
```

## Read the implementation

Source `usefy/apps/storybook/.storybook/main.ts:1`

```ts
import type { StorybookConfig } from "@storybook/react-vite";
import tailwindcss from "tailwindcss";
import autoprefixer from "autoprefixer";
```

Source `usefy/apps/storybook/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";
import { storybookTest } from "@storybook/experimental-addon-test/vitest-plugin";
import react from "@vitejs/plugin-react";
```

Source `usefy/apps/storybook/.storybook/manager.ts:1`

```ts
import { addons } from "@storybook/manager-api";
import { create } from "@storybook/theming/create";

const theme = create({
```

## Verification

Declared script names include `storybook`, `prebuild-storybook`, `build-storybook`, `test`, `test:watch`, `test-storybook`, `test-storybook:watch`.

**Integration check.** Resolve `@usefy/use-click-any-where` in the environment that builds `@usefy/storybook`. Record the version before comparing results across deployments.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](04-usefy-web.md)
