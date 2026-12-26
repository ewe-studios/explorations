# Trace a browser query and a saved dashboard

The Icelight browser has two ways to fetch data. A chart uses the cube provider. The query editor sends a statement to the raw endpoint. Saving a dashboard adds a third network path.

```mermaid
flowchart TD
    N0["Analysis builder"] --> N1["CubeProvider"] --> N2["Semantic load"] --> N3["Chart"]
```


Source `icelight/workers/query-api/ui/src/App.tsx:14`

```tsx
// Shared Cube provider configuration
const cubeApiOptions = { apiUrl: '/cubejs-api/v1' };
// enableAI defaults to true in drizzle-cube, but the query API doesn't serve
// the /api/ai routes it needs, so the assistant would only show errors.
// Dashboards use the rows layout only (sections and portlet groups).
const cubeFeatures = { useAnalysisBuilder: true, dashboardModes: ['rows'], enableAI: false };
// Read once: changing the token in the navbar reloads the page
```


Source `icelight/workers/query-api/ui/src/App.tsx:55`

```tsx
    <QueryClientProvider client={queryClient}>
      <CubeProvider
        apiOptions={cubeApiOptions}
        features={cubeFeatures}
        token={cubeToken}
        enableBatching={false}
      >
```

The provider uses /cubejs-api/v1 and receives the bearer value read at startup. The interface enables the analysis builder, selects rows for dashboard layout, disables the assistant and disables batching. A tool endpoint can exist even when the browser has no assistant. The missing /api/ai routes matter independently of /mcp.

## Run one chart

Get metadata before presenting the field picker. Choose Events.count by Events.event and a bounded range. The following example is a semantic load body for a test deployment. It assumes the Events model is visible.

```json
{
  "query": {
    "measures": ["Events.count"],
    "dimensions": ["Events.event"],
    "timeDimensions": [{"dimension":"Events.timestamp","dateRange":["2026-10-01","2026-10-07"]}],
    "order": {"Events.count":"desc","Events.event":"asc"},
    "limit": 20
  }
}
```

Compare the sum of displayed groups with an ungrouped count only after accounting for the limit. A null event name is possible for a page. Label that group explicitly. Use an explicit track filter when the question concerns tracked actions only.


Source `icelight/workers/query-api/ui/src/api/query.ts:27`

```ts
  const response = await fetch('/query', {
    method: 'POST',
    headers,
    body: JSON.stringify(request),
  });

  if (!response.ok) {
```

The editor submits the query as a serialized body. Its result reader expects a structured response. The server also supports comma-separated values. The formatter returns an empty body for both a failed export and an empty result. Inspect status before labeling a download successful. See `icelight/workers/query-api/src/query/formatter.ts:28`.



```mermaid
flowchart TD
    N0["Query editor"] --> N1["Raw query route"] --> N2["Formatter"] --> N3["Table"]
```

**Key insight.** Changing a cube member name can break an existing chart without changing the underlying table. A persisted layout stores the reference to the member. Preserve aliases through a transition or migrate each saved definition after validating it with the new metadata.

## Proposed refresh and access behavior

Give each report a tenant, owner, source key, model version and layout revision. Check the revision on update to avoid overwriting a concurrent edit. After a tenant change, cancel outstanding requests and clear previous query state. Ignore late responses from the prior session. Reload allowed metadata before rendering the next workspace. Test a delayed response from A after switching to B.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](13-engine-parity.md)
