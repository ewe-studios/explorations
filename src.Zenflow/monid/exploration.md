---
location: /Volumes/MacSSD/GitSources/src.Zernio/monid
repository: git@github.com:monid-ai/monid.git
explored_at: 2026-12-26T15:56:32+00:00
revision: fb1d468956c7d117c28e389d6ee7595677024569
language: TypeScript
---

# monid · Load a connector definition before running it

Monid is a separate connector engine. It loads packaged endpoint descriptions and functions. The load step checks compatibility before execution.

```mermaid
flowchart TD
    N0_0["Sealed unit"] --> N0_1["Schema validation"] --> N0_2["Minimum engine version"] --> N0_3["Loaded endpoint"]
```

## Trace the boundary

An invalid document raises BAD_DOC. A valid document that requires a newer engine raises UNSUPPORTED_DOC. Correcting a field can solve the first case. It will leave a version mismatch untouched.

`monid/engine/engine.ts:96`

```ts
export class Engine implements ConnectorEngine {
    private readonly logger: LineLogger;

    constructor(private readonly ctx: EngineCtx) {
        this.logger = bestEffortLogger(ctx.logger ?? NOOP_LOGGER);
    }

    /**
     * Parse + gate + link a sealed unit {doc, fns}. All gates fail closed:
     * BAD_DOC → UNSUPPORTED_DOC → UNKNOWN_FN → LINK_INTEGRITY → UNSUPPORTED_FN_ABI.
     * Linked fns are wrapped in their hook contracts (FN_CONTRACT).
     */
    async load(unitJson: unknown): Promise<LoadedEndpoint> {
        const parsed = zSealedUnit.safeParse(unitJson);
        if (!parsed.success) {
            throw new EngineError(
                EngineErrorCode.BAD_DOC,
                `sealed unit invalid: ${formatZodError(parsed.error)}`,
            );
```


`monid/engine/engine.ts:116`

```ts
        const { doc, fns } = parsed.data;
        if (
            greaterThan(
                parseSemver(doc.minEngineVersion),
                parseSemver(ENGINE_VERSION),
            )
        ) {
            throw new EngineError(
                EngineErrorCode.UNSUPPORTED_DOC,
                `${doc.id} needs engine ${doc.minEngineVersion}, this engine is ${ENGINE_VERSION}`,
            );
        }
        // D32 fail-closed: a bound endpoint without its ownership window
        // must not run — caught HERE (host wiring), never mid-run.
        if (doc.resources && !this.ctx.resources) {
```


```mermaid
flowchart TD
    N0_0["Loaded endpoint"] --> N0_1["Start"] --> N0_2["Poll"]
    N1_0["Loaded resource"] --> N1_1["Resource operations"]
```

## What to check

**Key insight** The endpoint lifecycle can resemble a scheduled action. Its state belongs to Monid. No mapping from a ZernFlow flow_session to a loaded endpoint is established by this code.

`monid/engine/engine.ts:150`

```ts
    async loadResource(unitJson: unknown): Promise<LoadedResource> {
        const parsed = zResourceSealedUnit.safeParse(unitJson);
        if (!parsed.success) {
            throw new EngineError(
                EngineErrorCode.BAD_DOC,
                `resource sealed unit invalid: ${formatZodError(parsed.error)}`,
            );
        }
        const { doc, fns } = parsed.data;
        if (
```


`monid/engine/engine.ts:382`

```ts
    async start(
        runInput: RunInput,
        run?: RunHandle,
    ): Promise<RunStartResult> {
        const doc = this.doc;
        const input = this.deriveInput(runInput);
        const t0 = this.now();

        // D32 ownership pre-gate — before ANY upstream effect, both modes;
        // the gated instances (D43) ride into the lifecycle fns.
```


`monid/engine/engine.ts:461`

```ts
    async poll(
        runInput: RunInput,
        state: RunState,
        run?: RunHandle,
    ): Promise<RunPollResult> {
        if (!this.fns.lifecyclePoll) {
            throw new EngineError(
                EngineErrorCode.NOT_ASYNC,
                `${this.doc.id} has no lifecycle.poll — not a pollable endpoint`,
```


## Reading order

- [Load a connector definition before running it](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`fb1d468956c7d117c28e389d6ee7595677024569` · TypeScript · MIT License

The source contains 3,999 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/monid`.
