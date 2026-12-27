# When can two facts share a result?

Suppose a coach has two bookings and three visits. A join on coach alone makes six pairs. Counting the pairs as bookings overstates demand by a factor of three. A better result has one row for the coach with two bookings and three visits. Try that tiny input before measuring latency. A fast answer can still bill a customer for the wrong quantity.

This is a design exercise against the local library at version 0.19.0. The two example Workers use different releases and separate stores. A browser cannot send this proposed query to either deployed endpoint. First make both facts available in one supported execution environment or aggregate each independently as described in [live and historical results](../../markdown/08-live-history.md).

## Read the dispatch conditions

Start at the executor. It receives an already selected map of cubes and a security context. The query has to pass validation even when a cache entry exists.

Source `drizzle-cube/src/server/executor.ts:166`

```ts
  async execute(
    cubes: Map<string, Cube>,
    query: SemanticQuery,
    securityContext: SecurityContext,
    options?: ExecutionOptions
  ): Promise<QueryResult> {
    try {
      const mode = this.modeRouter.resolveMode(query)
      this.modeRouter.validateForMode(mode, cubes, query)
```

The router rejects conflicting modes. An ordinary query can have several measures. That fact alone does not switch it into a special analysis mode.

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

The multi-fact detector answers a narrower planning question. The first check saves work on a single measure. The second catches two different measures that belong to the same cube. For example, both revenue and count can belong to Bookings.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:29`

```ts
export function detectMultiFactMerge(
  query: SemanticQuery,
  cubes: Map<string, Cube>
): MultiFactMergeCubes | null {
  if (!query.measures || query.measures.length < 2) {
    return null
  }

  const measureCubes = new Set<string>()
  for (const measure of query.measures) {
    const [cubeName] = measure.split('.')
    if (cubeName) measureCubes.add(cubeName)
  }
  if (measureCubes.size < 2) {
    return null
  }
```

A dimension describes how to group the measures. Time also participates in this check. Grouping by Coaches.id and Bookings.createdAt introduces two owners even when every booking belongs to a coach. Moving the date to a separate Calendar cube would still leave two owners.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:46`

```ts
  const sharedDimensionCubeNames = new Set<string>()
  for (const dimension of query.dimensions ?? []) {
    const [cubeName] = dimension.split('.')
    if (cubeName) sharedDimensionCubeNames.add(cubeName)
  }
  for (const timeDimension of query.timeDimensions ?? []) {
    const [cubeName] = timeDimension.dimension.split('.')
    if (cubeName) sharedDimensionCubeNames.add(cubeName)
  }

  if (sharedDimensionCubeNames.size !== 1) {
    return null
  }
```

The owner has to exist in the current map. It must be separate from both facts. A query with no grouping columns fails the size check above. A null result means this detector has no merge to offer. It says nothing about the correctness of another plan.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:60`

```ts
  const sharedDimensionCubeName = Array.from(sharedDimensionCubeNames)[0]
  if (measureCubes.has(sharedDimensionCubeName) || !cubes.has(sharedDimensionCubeName)) {
    return null
  }

  const measureCubeNames = Array.from(measureCubes)
  const hasDirectSharedJoin = measureCubeNames.every(cubeName =>
    hasDirectJoinToSharedDimension(cubes.get(cubeName), sharedDimensionCubeName, cubes)
  )

  return hasDirectSharedJoin ? { measureCubeNames, sharedDimensionCubeName } : null
}
```

```mermaid
flowchart TD
  A[Measure owners] --> B{At least two?}
  B -->|No| N[Return null]
  B -->|Yes| C{One dimension owner including time?}
  C -->|No| N
  C -->|Yes| D{Registered and separate from facts?}
  D -->|No| N
  D -->|Yes| E{Direct eligible join from every fact?}
  E -->|No| N
  E -->|Yes| F[Return measure owners and shared owner]
```

Read the relationship from each fact toward the shared cube. A reverse declaration on Coaches alone cannot satisfy this loop. A path through Teams cannot satisfy it either. Model the real relationship. A declaration of one matching row is unsafe if the data has two versions of the same coach.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:146`

```ts
function hasDirectJoinToSharedDimension(
  cube: Cube | undefined,
  sharedDimensionCubeName: string,
  cubes: Map<string, Cube>
): boolean {
  if (!cube?.joins) {
    return false
  }

  for (const [, joinDef] of Object.entries(cube.joins)) {
    const targetCube = resolveCubeReference(joinDef.targetCube, cubes)
    if (!targetCube || targetCube.name !== sharedDimensionCubeName) {
      continue
    }

    if (joinDef.relationship === 'belongsTo' || joinDef.relationship === 'hasOne') {
      return true
    }
  }

  return false
```

## Which filters survive?

Assume the shared cube is Coaches. A filter on Coaches.region can apply to both groups. A paid booking condition applies to the booking group. If a dashboard means visits by people who paid, that second condition alone fails to describe the cohort. Materialize eligible identities with an explicit time window first. Join those identities to visits at the appropriate grain and check distinct visits.

The diagnostic starts by looking for a merge candidate. No filters or no candidate means no diagnostic from this function. Other validators can still reject the query.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:87`

```ts
export function multiFactFilterDiagnostic(
  query: SemanticQuery,
  cubes: Map<string, Cube>
): ValidationDiagnostic | null {
  if (!query.filters?.length) return null
  const merge = detectMultiFactMerge(query, cubes)
  if (!merge) return null
```

A condition on a fourth cube would disappear if the planner copied only the filters each group could read. The code collects all such members before examining mixed alternatives. The caller can surface the offending names to the report author.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:106`

```ts
  const readCubes = new Set([...merge.measureCubeNames, merge.sharedDimensionCubeName])
  const outsideMerge = new Set(
    flattenFilters(query.filters)
      .map(filter => filter.member)
      .filter(member => !readCubes.has(member.split('.')[0]))
  )
  if (outsideMerge.size > 0) {
    return naming('server.errors.multiFactFilterOutsideMerge', outsideMerge)
  }

  const acrossCubes = new Set(query.filters.flatMap(filter =>
    membersOfOrGroupsAcrossCubes(filter, merge.sharedDimensionCubeName)))
  return acrossCubes.size > 0 ? naming('server.errors.multiFactOrGroupAcrossCubes', acrossCubes) : null
}
```

Consider a condition meaning paid booking OR visit from an advertisement. A booking group cannot evaluate the visit branch. Silently dropping that branch narrows the result. The helper checks nested groups as well.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:125`

```ts
function membersOfOrGroupsAcrossCubes(filter: Filter, sharedCube: string): string[] {
  if ('member' in filter) return []
  const orFilters = Array.isArray(filter.or) ? filter.or : []
  const members = flattenFilters(orFilters).map(condition => condition.member)
  if (new Set(members.map(member => member.split('.')[0])).size > 1) {
    // A direct false branch can be absent from a group when every group
    // still applies the remaining shared branches. An all-false OR cannot
    // be dropped, and an AND containing false can lose only part of itself.
```

One exception matters for empty dashboard selections. A direct equals condition with an empty list contributes a false branch. If removing it leaves a condition exclusively on the shared cube, both groups can evaluate what remains. Removing every branch would turn an impossible match into a missing constraint. The length check prevents that mistake.

Source `drizzle-cube/src/server/logical-plan/multi-fact-merge.ts:133`

```ts
    const otherBranches = orFilters.filter(branch => !(
      'member' in branch && branch.operator === 'equals' &&
      Array.isArray(branch.values) && branch.values.length === 0
    ))
    const otherMembers = flattenFilters(otherBranches)
    if (otherMembers.length === 0 || otherMembers.some(({ member }) => member.split('.')[0] !== sharedCube)) {
      return members
    }
  }
  const andFilters = Array.isArray(filter.and) ? filter.and : []
  return [...andFilters, ...orFilters].flatMap(branch => membersOfOrGroupsAcrossCubes(branch, sharedCube))
}
```

```mermaid
flowchart TD
  A[Filters on a detected merge] --> B{Any outside member?}
  B -->|Yes| C[Report outside members]
  B -->|No| D[Inspect OR groups recursively]
  D --> E{Unsafe mixed alternatives?}
  E -->|Yes| F[Report mixed members]
  E -->|No| G[No filter diagnostic here]
```

## A test that distinguishes business meanings

Give the first coach two paid bookings and three visits. Give the second coach one unpaid booking and one visit. Then ask for paid booking count and all visits grouped by coach. Across the two groups expect two paid bookings and four visits if the report retains coaches with visits alone. Decide explicitly whether the second coach appears with zero or a missing measure. Check the returned rows before the chart fills gaps. A chart that drops the second coach makes a different promise.

Repeat the test with the same coach identifier in another tenant. No measure or drill-down should cross tenants. Enforce tenant ownership on each fact and the shared relation before aggregation. A shared display name provides no identity guarantee. Finally remove the direct relationship from one fact. The detector should now return null. Inspect the resulting plan before allowing the report to run.

[Local index](README.md) · [Cache selection](12-cache.md)
