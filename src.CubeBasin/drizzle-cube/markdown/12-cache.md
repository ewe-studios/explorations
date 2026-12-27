# What makes an answer reusable?

A saved report can keep the same visible name while its cube definition changes. A cached result also depends on who asked the question and how old an answer the client accepts. Trace those decisions separately when a dashboard shows yesterday’s figure.

## Select a model

Source `drizzle-cube/src/server/compiler.ts:453`

```ts
  private resolveSetId(securityContext: SecurityContext): string {
    if (!this.contextToCubeSetId) return BASE_CUBE_SET_ID

    const resolved = this.contextToCubeSetId(securityContext)
    if (resolved === undefined || resolved === null || resolved === '') {
      return BASE_CUBE_SET_ID
    }
```

A missing resolver and an absent selection both lead to the base model. An unknown identifier follows a different branch. In a tenant-specific application, decide whether that fallback is acceptable before exposing the endpoint. Keep the base model safe for every principal who can reach it.

Source `drizzle-cube/src/server/compiler.ts:461`

```ts
    const setId = String(resolved)
    if (!this.cubeSets.has(setId)) {
      if (this.missingCubeSet === 'throw') {
        throw new Error(t('server.errors.cubeSetNotFound', { setId }))
      }
      return BASE_CUBE_SET_ID
    }
    return setId
  }
```

The compiler combines two generation numbers with the selected identifier. Changes to the base can affect all selections. An overlay change can affect one selection. This key contains no source watermark. A booking insertion alone cannot be inferred from either generation.

Source `drizzle-cube/src/server/compiler.ts:494`

```ts
  private cubeSetCacheKey(setId: string): string {
    const setGeneration = this.cubeSets.get(setId)?.generation ?? 0
    return `${setId}:${this.baseGeneration}.${setGeneration}`
  }
```

```mermaid
flowchart TD
  A[Security context] --> B{Resolver and nonempty selection?}
  B -->|No| C[Base model]
  B -->|Yes| D{Known selection?}
  D -->|Yes| E[Selected model]
  D -->|No| F{Throw on missing?}
  F -->|Yes| G[Error]
  F -->|No| C
```

## Look up a validated query

Source `drizzle-cube/src/server/executor.ts:173`

```ts
      const mode = this.modeRouter.resolveMode(query)
      this.modeRouter.validateForMode(mode, cubes, query)

      // Check cache BEFORE expensive operations (after validation, includes security context)
      // Entries older than max-age are a miss; max-age 0 (or skipCache) skips the
      // lookup. The fresh result is still cached later either way.
      const cacheKey = this.resultCache.generateKey(query, securityContext, options?.cubeSetKey)
      const cached = await this.resultCache.lookup(cacheKey, options)
```

A cache hit can avoid entering the database transaction. The security context used to build the key must distinguish callers whose permitted rows differ. Test with two distinct tenants and identical queries. Run A, B, A and check both values and cache events. Two empty results cannot demonstrate isolation. Seed different totals.

Source `drizzle-cube/src/server/executor.ts:181`

```ts
      // Execute inside RLS transaction context if configured.
      // Cache writes happen inside the transaction for simplicity; they are
      // fire-and-forget with swallowed errors so won't block the transaction
      // meaningfully. A future optimisation could split them out.
      const result = cached ?? await this.withRLSContext(securityContext, () =>
        this.executeQueryByModeWithCache(mode, cubes, query, securityContext, cacheKey)
      )
```

The absence of a key or provider ends lookup early. The caller can still get a freshly executed answer.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:41`

```ts
  async lookup(
    cacheKey: string | undefined,
    options?: Pick<ExecutionOptions, 'skipCache' | 'maxAgeMs'>
  ): Promise<QueryResult | undefined> {
    if (!cacheKey || !this.cacheConfig?.provider) {
      return undefined
    }
```

The option is measured in milliseconds. A negative number or infinity fails the finite nonnegative test. Passing either to force refresh would leave the upper bound undefined. Use zero.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:49`

```ts
    // skipCache is max-age 0, which is always the smaller value
    const requestedMaxAgeMs = options?.maxAgeMs
    const maxAgeMs = options?.skipCache
      ? 0
      : requestedMaxAgeMs !== undefined && Number.isFinite(requestedMaxAgeMs) && requestedMaxAgeMs >= 0
        ? requestedMaxAgeMs
        : undefined
```

A bypass emits a miss with zero duration and avoids a provider read. A miss counter therefore includes intentional refreshes.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:57`

```ts
    // max-age 0 requested - emit a bypass event (miss) and skip the lookup
    if (maxAgeMs === 0) {
      this.cacheConfig.onCacheEvent?.({
        type: 'miss',
        key: cacheKey,
        durationMs: 0
      })
      return undefined
    }
```

At an age exactly equal to the requested bound, an entry passes. One millisecond later it fails. A provider returning a value without metadata can satisfy an unrestricted request but cannot prove an age bound.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:69`

```ts
      const cacheResult = await this.cacheConfig.provider.get<QueryResult>(cacheKey)
      const fresh = cacheResult && (
        maxAgeMs === undefined ||
        (cacheResult.metadata && Date.now() - cacheResult.metadata.cachedAt <= maxAgeMs)
      )
      if (cacheResult && fresh) {
        this.cacheConfig.onCacheEvent?.({
```

```mermaid
flowchart TD
  A[Key and provider] --> B{Zero age or skip?}
  B -->|Yes| C[Miss without read]
  B -->|No| D[Read provider]
  D --> E{Entry satisfies requested age?}
  E -->|Yes| F[Return value with cache information]
  E -->|No| G[Execute query]
  C --> G
```

## Separate storage time from data time

The fallback lifetime is 300000 milliseconds, or five minutes. This argument governs the provider write. A caller asking for a ten-second upper bound can miss an entry still retained by that provider. A refresh can populate the cache for the next request.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:115`

```ts
  async store(cacheKey: string | undefined, result: QueryResult): Promise<void> {
    if (!cacheKey || !this.cacheConfig?.provider) {
      return
    }

    try {
      const startTime = Date.now()
      await this.cacheConfig.provider.set(
        cacheKey,
        result,
        this.cacheConfig.defaultTtlMs ?? 300000
      )
```

The error callback gives operators a way to see write failures. Test with a rejecting provider and a callback that records the operation. Watch database load during the failure. Successful answers can hide a large increase in repeated work.

Source `drizzle-cube/src/server/execution/query-result-cache.ts:127`

```ts
      this.cacheConfig.onCacheEvent?.({
        type: 'set',
        key: cacheKey,
        durationMs: Date.now() - startTime
      })
    } catch (error) {
      this.cacheConfig.onError?.(error as Error, 'set')
      // Continue without caching - failures are non-fatal
    }
  }
```

For an Iceberg report record the newest included event time and the snapshot used to compute the answer alongside cache age. A five-second-old answer may have read a snapshot taken an hour ago. A provider miss cannot cause a pipeline flush. To diagnose a stale chart, locate the event in the committed table first, then compare an uncached result with the cached result using the same access context.

These are checks against the local library. Confirm that the installed adapter forwards the requested options before relying on them in a Worker. Use the [verification guide](../../markdown/10-verification.md) to separate tests against the pinned applications from this reading of the library.

[Local index](README.md) · [Planning two facts](11-plan.md)
