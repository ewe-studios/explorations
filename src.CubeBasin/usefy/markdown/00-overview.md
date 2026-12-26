# usefy — Instrument interactions without counting renders

Usefy packages React utilities. A product can use those utilities around an analytical interface.

[All repositories](../../README.md) · [drizby](../../drizby/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Execution boundary

The hooks entry re-exports individual packages such as click and clipboard helpers with their option types. The aggregate import is a convenience for the interface. The host still owns event semantics.

```mermaid
flowchart TD
    N0["Individual hooks"] --> N1["Aggregate exports"] --> N2["React client"]
```

## What to check in a product

**Key insight.** Count a successful export after the operation completes. Track a button click separately from a successful copy. Repeat after a component remount and check that rendering the button alone produces no business events.

```mermaid
flowchart TD
    N0["Proposed user action"] --> N1["Confirmed operation"] --> N2["Event"]
```

## Source evidence

Source `usefy/packages/hooks/src/index.ts:3`

```ts
// useClickAnyWhere
export {
  useClickAnyWhere,
  type UseClickAnyWhereOptions,
  type ClickAnyWhereHandler,
} from "@usefy/use-click-any-where";
```

Source `usefy/packages/hooks/src/index.ts:10`

```ts
// useCopyToClipboard
export {
  useCopyToClipboard,
  type UseCopyToClipboardOptions,
  type UseCopyToClipboardReturn,
  type CopyFn,
```

Source `usefy/packages/hooks/src/index.ts:20`

```ts

// useSignal
export {
  useSignal,
  type UseSignalReturn,
  type SignalOptions,
```

## Continue

[Architecture and packages](01-architecture.md) · [Local index](README.md)
