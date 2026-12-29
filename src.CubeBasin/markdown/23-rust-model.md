# Rust 1. Keep the question and the answer stable

Begin with the [compilable shop example](../rust-revision.md). It accepts five report shapes. A customer who changes the grouping from category to SKU has already outgrown it. The next step is a compiler that can assemble new questions from registered parts. The central engineering decision is where to draw the line between customer input and trusted business logic.

## Freeze three different compatibility targets

| Target | Baseline | What to preserve first |
|---|---|---|
| Booking Worker and shop lab | drizzle-cube 0.12.2 on a SQLite interface | Existing load and metadata envelopes, organization switching in the isolated demo, scoped aggregates, time buckets and dotted names |
| Icelight historical Worker | drizzle-cube 0.10.1 with a Postgres-style proxy | Events model, service routes, SQL rendering, historical response metadata, dashboard and tool behavior |
| Local library | drizzle-cube 0.19.0 | Wider compiler features, diagnostics, cube sets, advanced analysis and optional HTTP handlers |

The installed release is the contract for an existing client. A method in the local checkout is evidence for a porting target. Prove it against each running host before promising it there. Maintain a capability table per release, engine, enabled feature and principal. Derive metadata, tool descriptions and query validation from the same table. If a role cannot load a field, check whether it should discover that field at all.

Source `drizzle-cube/src/adapters/hono/index.ts:266`

```ts
  app.post(`${basePath}/load`, (c) => httpHandler.handleLoadPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/load`, (c) => httpHandler.handleLoadGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/batch`, (c) => httpHandler.handleBatchPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/meta`, (c) => httpHandler.handleMetaGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/sql`, (c) => httpHandler.handleSqlPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/sql`, (c) => httpHandler.handleSqlGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/dry-run`, (c) => httpHandler.handleDryRunPost(createHonoPort(c), baseContext(c)))
  app.get(`${basePath}/dry-run`, (c) => httpHandler.handleDryRunGet(createHonoPort(c), baseContext(c)))
  app.post(`${basePath}/explain`, (c) => httpHandler.handleExplainPost(createHonoPort(c), baseContext(c)))
```

Implement GET and POST decoding as separate adapters to the same typed request. Capture the actual query string encoding, POST body, status, content type and response wrapper from the deployed release. Compare both successful and malformed cases. Preserve single-result and multi-result envelopes exactly where present. The JavaScript test helper accepts two shapes for convenience. A client may accept only one. Batch needs independent per-item outcomes, ordering, duplicate handling and a limit on total database work. Record the baseline behavior when one item fails before choosing whether to stop the batch.

## Replace the five-way dispatcher

Use a registry built from trusted definitions. For each member record its public name, internal ID, declaring cube, data type, aggregation, expression, filter support, display metadata and visibility. For each cube record its source, primary key, scope predicate and directed relationships. Assign stable numeric IDs within one registry generation so repeated planner passes compare integers. Never store numeric IDs in a saved dashboard across generations. Store public names and a model version.

```mermaid
flowchart TD
 A[Wire request] --> B[Resolve principal and model]
 B --> C[Resolve member names and validate mode]
 C --> D[Validate operators and values]
 D --> E{Eligible cached result?}
 E -->|Yes| F[Return shaped response]
 E -->|No| G[Construct logical plan]
 G --> H[Emit dialect and execute]
 H --> I[Decode schema and annotate]
 I --> F
```

For example, resolve `Sales.units` to a sum of the integer quantity column and `Sales.sku` to a text grouping. A request asking for units by SKU, filtered to shirts, sorted by descending total and ascending SKU, should produce an operation equivalent to this SQLite example. The parameters are North and tee. The second sort term breaks ties.

```sql
SELECT sku AS "Sales.sku", SUM(qty) AS "Sales.units"
FROM sales_lines
WHERE store = ?1 AND category = ?2
GROUP BY sku
ORDER BY "Sales.units" DESC, "Sales.sku" ASC
```

Execute it on the [shop fixture](../shop/fixture.sql). Expect ocean-M with two and ocean-L with one. A caller’s OR group belongs inside parentheses below the required store predicate. A condition on the summed units belongs after grouping. A condition on the category belongs before aggregation. Moving a mixed OR across these stages changes the population. Reject unsupported combinations with a diagnostic naming the specific member.

Source `drizzle-cube/src/server/types/query.ts:131`

```ts
export interface FilterCondition {
  /** Compare the text of a stored ID when looking up category display labels. */
  compareAs?: 'categoryKey'
  member: string
  operator: FilterOperator
  values: any[]
  dateRange?: string | string[]
}

export interface LogicalFilter {
  and?: Filter[]
  or?: Filter[]
}
```

Use a recursive enum with separate condition, conjunction and disjunction variants. Validate the number and types of operands per operator. Retain the distinction between an absent field, a JSON null and an empty list. In particular, an empty equality selection can represent false. Removing it may broaden a report. Preserve `compareAs` for category keys and keep dates typed separately from display labels. Bound depth and node count before recursively building SQL.

| Capability | Rust design | Regression case |
|---|---|---|
| Equality, membership, ranges, null checks | Typed operand arrays and explicit SQL null predicates | Empty selection, null in a list, exact endpoints |
| Text, patterns, regex, arrays | Dialect capability checks and separate literal versus pattern handling | A literal percent sign, case differences and unsupported SQLite array operations |
| Time | Resolve relative windows once using an injected clock, time zone and calendar | Local midnight, a daylight saving change, leap day, week boundary |
| Missing dates and comparisons | Generate a bounded interval grid and align each comparison period to it | Missing bucket versus a true zero, unequal months |
| Raw rows, totals, pagination | Separate detail, grouped and count plans with deterministic ordering | A page of ten groups can have 200 matching groups overall |
| Calculated measures | Dependency graph, cycle detection and explicit denominator rules | Zero orders and a weighted average across stores |
| Drill-down | Resolve allowed detail fields and reapply the parent filters and scope | Clicking a summary must never expose a hidden customer ID |
| Preview and explain | Reuse the same validated plan and restrict access to SQL and physical plans | Preview and execution must agree on group keys and bind order |

The booking epoch column stores seconds. The event normalization helper treats numeric timestamps as milliseconds. The historical schema comments describe microsecond storage. Represent those units with separate Rust types and checked conversions. Keep original precision through filtering. Formatting every timestamp to seconds before sorting makes real sequence ties indistinguishable.

## Protect the grain through joins

A shirt line with two credits and three support messages becomes six joined rows if both child tables are attached directly. The line price repeats six times. Sum credits by store and line before joining. Count affected orders in a separate plan. If a child only determines eligibility, use an existence test instead of bringing all its rows into the aggregate. Check that composite identities include the store on both sides.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:54`

```ts
  }

  if (sharedDimensionCubeNames.size !== 1) {
    return null
  }

  const sharedDimensionCubeName = Array.from(sharedDimensionCubeNames)[0]
  if (measureCubes.has(sharedDimensionCubeName) || !cubes.has(sharedDimensionCubeName)) {
    return null
  }

  const measureCubeNames = Array.from(measureCubes)
  const hasDirectSharedJoin = measureCubeNames.every(cubeName =>
    hasDirectJoinToSharedDimension(cubes.get(cubeName), sharedDimensionCubeName, cubes)
  )

  return hasDirectSharedJoin ? { measureCubeNames, sharedDimensionCubeName } : null
```

The local detector requires measures from different cubes and a single distinct shared dimension owner, including time dimensions. Each fact needs a direct eligible relationship to that owner. With two facts and a shared coach, aggregate each fact separately at coach grain and combine by the scoped key. A shared label such as Remy is insufficient. A missing merge candidate is not permission to issue a multiplying join. Preserve the [mixed-filter diagnostic](../drizzle-cube/markdown/11-plan.md), including nested alternatives and false branches.

```mermaid
flowchart LR
 A[Scoped order lines] --> B[Aggregate sales by store and SKU]
 C[Scoped credits] --> D[Resolve line and aggregate by store and SKU]
 B --> E[Combine matching keys]
 D --> E
 E --> F[Compute net once]
```

This diagram starts from unadjusted sales. The shop view already subtracts credits. Subtracting the credit aggregate again from `Sales.netCents` would double the refund. Store the semantic meaning of each intermediate result next to its fields. Review the sign convention in the test data before optimizing the query.

## Port the analysis modes

Source `drizzle-cube/src/server/execution/mode-router.ts:37`

```ts
  resolveMode(query: SemanticQuery): QueryExecutionMode {
    const activeModes = getActiveQueryModes(query)
    if (activeModes.length > 1) {
      throw refusal(multipleQueryModesDiagnostic(activeModes))
    }
    return activeModes[0] ?? 'regular'
  }
```

**Regular.** Choose the root fact, resolve joins, apply row predicates, group, evaluate measures and measure filters, order and page. For compare ranges, preserve the mapping from output series to requested intervals. Fill missing buckets only after deciding which series exist. Guard the product of bucket count and series count.

**Funnel.** Resolve binding keys and clocks per participating cube. Build candidate events for each step. For each entity find a valid ordered sequence under the global and per-step windows. Test a late first attempt followed by another successful attempt. Greedily selecting a single earliest event can throw away a valid sequence. Compare step counts, prior-step conversion, cumulative conversion and optional timing distribution against the same baseline. A session, customer and checkout attempt produce different answers.

**Flow.** Select the starting event using the source’s occurrence rule. Partition by entity and order by time with a tested tie policy. Collect bounded positions before and after the anchor. Group transitions by layer and label. Preserve distinct layer IDs when a user revisits the same screen. Test Sankey nodes and links separately from sunburst paths. Use the engine-supported window or lateral strategy only after comparing repeated anchors, terminal paths and the entity limit.

**Retention.** Build the entry cohort and its size before joining return activity. Count each identity once per period. For classic retention test membership in period N. For rolling retention test the existence of activity at N or later, with a stated observation horizon. Summing classic counts counts repeat visitors more than once. Keep breakdown dimensions and cohort sizes aligned. The store’s strict 30-day repeat-purchase window is a separate business measure. It does not become monthly retention by changing the label.

## Keep planning separate from execution

Source `drizzle-cube/src/server/executor.ts:173`

```ts
      const mode = this.modeRouter.resolveMode(query)
      this.modeRouter.validateForMode(mode, cubes, query)

      // Check cache BEFORE expensive operations (after validation, includes security context)
      // Entries older than max-age are a miss; max-age 0 (or skipCache) skips the
      // lookup. The fresh result is still cached later either way.
      const cacheKey = this.resultCache.generateKey(query, securityContext, options?.cubeSetKey)
      const cached = await this.resultCache.lookup(cacheKey, options)
      // Execute inside RLS transaction context if configured.
      // Cache writes happen inside the transaction for simplicity; they are
      // fire-and-forget with swallowed errors so won't block the transaction
      // meaningfully. A future optimisation could split them out.
      const result = cached ?? await this.withRLSContext(securityContext, () =>
        this.executeQueryByModeWithCache(mode, cubes, query, securityContext, cacheKey)
      )
```

Make `ResolvedQuery` constructible only through validation. Give the executor an immutable plan, typed parameters, authorized scope and expected output columns. Keep database handles in the Worker adapter. Native tests can supply a fake executor that records a statement and returns fixture rows. No SQL is issued for a denied query. No cache lookup runs before authorization.

Use separate error variants for malformed input, unknown or unavailable members, unsupported plans, exhausted budgets, upstream errors and schema mismatches. Convert them to the versioned HTTP or tool error at the boundary. Carry a request identifier for investigation. Keep raw SQL, credentials and customer records out of public errors. Rust cannot prove that an aggregate has the right business meaning. The source fixtures and counterexamples supply that proof.

[Design overview](../rust-revision.md) · [Next — Cloudflare runtime](24-rust-cloud.md)
