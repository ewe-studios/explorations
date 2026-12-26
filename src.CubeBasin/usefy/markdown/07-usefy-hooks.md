# @usefy/hooks

A collection of useful React hooks

Source `usefy/packages/hooks/package.json:1`. This page covers `packages/hooks` at `aad13425f300`.

## Where the code lives

`packages/hooks/src/index.ts`, `packages/hooks/tsup.config.ts`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks"] --> N2["package.json"] --> N3["@usefy/hooks"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/use-click-any-where`, `@usefy/use-copy-to-clipboard`, `@usefy/use-counter`, `@usefy/use-signal`, `@usefy/use-toggle`, `@usefy/use-debounce`, `@usefy/use-debounce-callback`, `@usefy/use-throttle`, `@usefy/use-throttle-callback`, `@usefy/use-local-storage`, `@usefy/use-session-storage`, `@usefy/use-on-click-outside`, `@usefy/use-event-listener`, `@usefy/use-timer`, `@usefy/use-unmount`, `@usefy/use-init`, `@usefy/use-geolocation`, `@usefy/use-intersection-observer`, `@usefy/use-resize-observer`, `@usefy/use-memory-monitor`, `@usefy/use-timeout`, `@usefy/use-interval`, `@usefy/use-hover`, `@usefy/use-key-press`, `@usefy/use-map`, `@usefy/use-set`, `@usefy/use-list`, `@usefy/use-queue`, `@usefy/use-history-state`, `@usefy/use-user-media`, `@usefy/use-step`, `@usefy/use-window-size`, `@usefy/use-is-client`, `@usefy/use-isomorphic-layout-effect`, `@usefy/use-previous`, `@usefy/use-latest`, `@usefy/use-event-callback`, `@usefy/use-update-effect`, `@usefy/use-mount`, `@usefy/use-is-first-render`, `@usefy/use-media-query`, `@usefy/use-preferred-color-scheme`, `@usefy/use-reduced-motion`, `@usefy/use-dark-mode`, `@usefy/use-document-title`, `@usefy/use-controllable-state`, `@usefy/use-merged-refs`, `@usefy/use-disclosure`, `@usefy/use-measure`, `@usefy/use-mutation-observer`, `@usefy/use-scroll-position`, `@usefy/use-scroll-lock`, `@usefy/use-hotkeys`, `@usefy/use-focus-trap`, `@usefy/use-focus-within`, `@usefy/use-long-press`, `@usefy/use-async-fn`, `@usefy/use-async`, `@usefy/use-polling`, `@usefy/use-raf-state`, `@usefy/use-object-state`, `@usefy/use-stack`, `@usefy/use-selection`, `@usefy/use-cookie`, `@usefy/use-infinite-scroll`, `@usefy/use-pagination`, `@usefy/use-network-state`, `@usefy/use-page-visibility`, `@usefy/use-idle`, `@usefy/use-permission`, `@usefy/use-script`.

Declared dependencies include `@usefy/use-click-any-where`, `@usefy/use-copy-to-clipboard`, `@usefy/use-counter`, `@usefy/use-signal`, `@usefy/use-toggle`, `@usefy/use-debounce`, `@usefy/use-debounce-callback`, `@usefy/use-throttle`, `@usefy/use-throttle-callback`, `@usefy/use-local-storage`, `@usefy/use-session-storage`, `@usefy/use-on-click-outside`, `@usefy/use-event-listener`, `@usefy/use-timer`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/hooks"] --> N1["@usefy/use-click-any-where"]
```

## Read the implementation

Source `usefy/packages/hooks/src/index.ts:4`

```ts
export {
  useClickAnyWhere,
  type UseClickAnyWhereOptions,
  type ClickAnyWhereHandler,
```

Source `usefy/packages/hooks/src/index.ts:11`

```ts
export {
  useCopyToClipboard,
  type UseCopyToClipboardOptions,
  type UseCopyToClipboardReturn,
```

Source `usefy/packages/hooks/src/index.ts:19`

```ts
export { useCounter, type UseCounterReturn } from "@usefy/use-counter";

// useSignal
export {
```

## Verification

Declared script names include `build`, `dev`, `typecheck`, `clean`.

**Integration check.** Resolve `@usefy/use-click-any-where` in the environment that builds `@usefy/hooks`. Record the version before comparing results across deployments.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](08-usefy-json-viewer.md)
