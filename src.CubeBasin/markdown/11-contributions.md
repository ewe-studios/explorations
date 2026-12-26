# Add a tenant-safe cube from another plugin

The FreeAgent plugin contributes cubes over its accounting mirror. Its code demonstrates a real cross-package join and the risk of sharing local identifiers among customers.

```mermaid
flowchart TD
    N0["FreeAgent mirror"] --> N1["Extension records"] --> N2["Feature selection"] --> N3["Cube registry"]
```

## Follow the extension

FreeAgent supplies plain definitions and isolation cases through the analytics extension keys. The definitions can exist in a host without the analytics plugin. The analytics service obtains the complete schema from the request database. It registers cubes selected for the enabled features. An installed table and a visible cube are therefore separate states.


Source `rocketflare-plugins/plugins/analytics/src/services/semantic-layer.ts:33`

```ts
    schema: allTables(db),
    engineType: 'postgres',
  })
  // Filtered per call (feature flags): `allCubes` stays whole so the isolation test can prove every
  // cube's tenant scoping even while its feature ships dark.
  for (const cube of cubesFor(ctx, features)) layer.registerCube(cube)
  return layer
```


Source `rocketflare-plugins/plugins/freeagent/src/cubes/index.ts:35`

```ts
export function tenantOf(ctx: CubeQueryContext): string {
  const tenantId = ctx.securityContext.tenantId
  if (typeof tenantId !== 'string' || tenantId.length === 0) {
    throw new Error('freeagent cube queried without a tenant in the security context')
  }
  return tenantId
}
```

The context reader requires a nonempty tenant string. It throws on a missing value. The transaction, category and explanation cubes apply a tenant equality condition in the base relation. The explanation cube also declares a compound join.


Source `rocketflare-plugins/plugins/freeagent/src/cubes/index.ts:150`

```ts
  joins: {
    FreeAgentCategories: {
      targetCube: () => freeagentCategoriesCube,
      relationship: 'belongsTo',
      on: [
        { source: ex.categoryUrl, target: cat.url },
        { source: ex.tenantId, target: cat.tenantId },
```

## Construct the failure before testing the fix

Create category URL /v2/categories/285 for tenants A and B. Label one Travel and one Equipment. Give tenant A a single explanation worth 80 that refers to that address. A join on the address alone can produce two matches when the category relation is unrestricted. The sum can become 160. A tenant predicate on the explanation alone cannot prevent the second match.



```mermaid
flowchart TD
    N0["Tenant A explanation"] --> N1["Tenant A and category URL"] --> N2["Tenant A category"]
```

**Key insight.** The tenant is part of the relationship. Include it in the join even when a filter also scopes the base. Test the label as well as the amount. A wrong label can disclose data while the sum stays correct.

## Copy the pattern for booking products

Define a booking member over tenant and booking key. Give a related coach the same two-part identity using tenant and coach key. Check that a missing coach has an explicit reporting policy. For a many-to-one relation, verify that each source row resolves to at most one target row. Keep historical coach assignment stable if users can change teams.

The [Launch route](../rocketflare-launch/markdown/00-overview.md) enables the embedded tool server at `rocketflare-launch/apps/web/src/plugins/analytics/api/routes/cube-api.ts:50`. The [standalone plugin](../rocketflare-plugins/markdown/00-overview.md) disables it in `rocketflare-plugins/plugins/analytics/src/services/cube-api.ts:42`. Launch declares 0.8.3 in its web package. The plugin declares 0.17.2. Trace the mounted routes in the chosen host before configuring the agent.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](12-dashboard.md)
