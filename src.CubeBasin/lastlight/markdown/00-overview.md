# lastlight — Trace automation outcomes

Last Light runs software automation workflows. Its dispatcher offers a useful event boundary for an engineering analytics product.

[All repositories](../../README.md) · [echo](../../echo/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Execution boundary

The dispatcher declares injected dependencies and explicit outcome types. Routing work and running work are different operations. Use an accepted dispatch as the start of a workflow only if that is the metric definition.

```mermaid
flowchart TD
    N0["Incoming event"] --> N1["Dispatcher"] --> N2["Routing outcome"]
```

## What to check in a product

**Key insight.** One issue can cause multiple attempts. Use an attempt key for duration and a workflow key for completion. A routing reply alone cannot prove success. Exclude repository contents and prompt text from product events.

```mermaid
flowchart TD
    N0["Proposed workflow start"] --> N1["Attempt records"] --> N2["Terminal outcome"]
```

## Source evidence

Source `lastlight/apps/server/src/engine/dispatcher.ts:76`

```ts
export interface DispatchDeps {
  /**
   * The prompt-injection screen for an answer to a reply gate (default
   * `screenForInjection`). A test seam: an answer is screened as a mention is.
   */
  screen?: (text: string) => Promise<{ flagged: boolean; reason?: string }>;
```

Source `lastlight/apps/server/src/engine/dispatcher.ts:145`

```ts
export type DispatchOutcome =
  | { kind: "ignored"; reason: string }
  | { kind: "replied"; message: string }
  | { kind: "skipped"; reason: string }
  | { kind: "handled"; handler: string }
  | { kind: "dispatched"; workflow: string }
```

Source `lastlight/apps/server/src/engine/dispatcher.ts:173`

```ts
export async function dispatch(
  inbound: EventEnvelope,
  deps: DispatchDeps,
): Promise<DispatchOutcome> {
  const routing = toRouting(
    await (deps.route ?? routeEvent)(inbound, {
```

## Continue

[Architecture and packages](01-architecture.md) · [Local index](README.md)
