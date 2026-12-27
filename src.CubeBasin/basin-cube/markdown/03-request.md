# From a coach selection to a database row

The booking application keeps its model in one place and builds a new request handler from the current database binding. That distinction matters when a browser switches organizations.

## Understand the four identifiers

A booking has a numeric primary key. Its organization is a separate text value. The application passes that organization under the name orgId. The editor calls the business entity Bookings. These identifiers describe different things. A cube member such as Bookings.id is a reference to a field in the model. It does not tell the server which bookings the current caller can see.

A Worker is the server program that receives the request. A binding is a resource supplied to that program by its runtime. D1 is the SQLite database binding in this example. The Drizzle object-relational mapper describes which database column supplies each property.

Source `basin-cube/workers/app/src/schema.ts:4`

```ts
export const bookings = sqliteTable('bookings', {
  id: integer('id').primaryKey(),
  orgId: text('org_id').notNull(),
  coach: text('coach').notNull(),
  amount: real('amount').notNull(),
  bookedAt: integer('booked_at', { mode: 'timestamp' }).notNull(),
})

export const schema = { bookings }
```

The mapping converts a stored integer to a timestamp for bookedAt. The seed uses epoch seconds. The first fixed row has booked_at equal to 1790812800. That instant is the start of 1 October 2026 in Coordinated Universal Time. The Icelight event helper interprets numeric timestamps as milliseconds. Passing this integer to that helper unchanged moves the event into January 1970. Convert seconds to milliseconds once at the producer boundary. Use a string with an explicit time offset in the event contract when possible.

The SQL schema uses REAL for amount. It has no currency field and no payment status. The name revenue means a sum of sample booking amounts. It cannot answer how much a customer paid, what remains outstanding or how to convert currencies.

Source `basin-cube/workers/app/migrations/0001_bookings.sql:2`

```sql
CREATE TABLE bookings (
  id INTEGER PRIMARY KEY,
  org_id TEXT NOT NULL,
  coach TEXT NOT NULL,
  amount REAL NOT NULL,
  booked_at INTEGER NOT NULL
);
CREATE INDEX bookings_org_booked_at ON bookings (org_id, booked_at);
```

The index starts with org_id and then booked_at. A query for one organization over a date interval can use both index components. A query for a coach across organizations has a different access pattern. Measure that query with its own permitted population. Never widen scope to improve a chart.

## Browser state and request scope

```mermaid
sequenceDiagram
    participant U as User
    participant R as React
    participant P as CubeProvider
    participant H as Hono
    participant D as D1
    U->>R: Select org-a
    R->>P: New provider keyed by org-a
    P->>H: Load revenue with organization header
    H->>D: Sum amounts within org-a
    D-->>H: 1800
    H-->>P: Result rows
    U->>R: Select org-b
    R->>P: Replace provider
    P->>H: Load revenue with org-b
    H->>D: Sum amounts within org-b
    D-->>H: 9999
```

The browser starts with the first value in ORGS. The development sample therefore opens on remy. The two smaller organizations hold the controlled test data. The analysis builder is enabled. The artificial intelligence feature is off because the app does not implement its supporting routes.

Source `basin-cube/workers/app/ui/src/App.tsx:6`

```tsx
const ORGS = ['remy', 'org-a', 'org-b']
// enableAI needs /api/ai routes this Worker doesn't serve.
const features = { useAnalysisBuilder: true, enableAI: false }

export function App() {
  const [org, setOrg] = useState(ORGS[0])
  return (
```

A click updates the component state. The button’s pressed state reflects the current choice. Changing the key on the provider replaces the provider and its component subtree. Passing headers separately changes what the server receives. A client that memoizes queries outside that subtree must invalidate its own results as well.

Source `basin-cube/workers/app/ui/src/App.tsx:17`

```tsx
        <nav className="orgs" aria-label="Organisation">
          {ORGS.map((o) => (
            <button key={o} aria-pressed={o === org} onClick={() => setOrg(o)}>{o}</button>
          ))}
        </nav>
      </header>
      {/* key: a new provider per organisation, so no cached results leak across tenants */}
      <CubeProvider key={org} apiOptions={{ apiUrl: '/cubejs-api/v1', headers: { 'x-organisation-id': org } }} features={features}>
        <main>
          <AnalysisBuilder maxHeight="calc(100vh - 72px)" />
        </main>
```

**Key insight.** Resetting the editor prevents stale results from confusing a user. It does not establish identity. Anyone who can make a request can select the demonstration header. A production implementation must resolve the session first. It can then accept a workspace selector only after checking membership.

## How requests reach the application

There are two development paths. The built application receives static files from the assets binding. The development server proxies selected requests to the Worker. Both must present the same path to Hono.

Source `basin-cube/workers/app/wrangler.jsonc:9`

```jsonc
  "assets": {
    "directory": "./ui/dist",
    "not_found_handling": "single-page-application",
    "run_worker_first": ["/cubejs-api/*", "/mcp", "/mcp/*"]
  },
```

The static site can serve the application shell for a missing asset. The run_worker_first entries reserve the cube and tool paths. When a client receives a successful response containing markup, inspect the response content type and the routing rule before debugging SQL.

Source `basin-cube/workers/app/vite.config.ts:6`

```ts
const worker = process.env.WORKER_URL || 'http://localhost:8787'

export default defineConfig({
  root: 'ui',
  plugins: [react()],
  build: { outDir: 'dist', emptyOutDir: true },
  server: { port: 5173, proxy: { '/cubejs-api': worker, '/mcp': worker } },
})
```

The development server listens on port 5173. It proxies the two configured path prefixes to WORKER_URL. The fallback only applies when that variable is absent or empty. A nonempty invalid address remains invalid. The [deployment review](05-deployment.md) identifies the port values in the pinned checkout.

Source `basin-cube/workers/app/src/worker.ts:6`

```ts
type Env = { DB: AnyD1Database }

export default {
  // Built per request from the binding, like icelight's query-api Worker.
  fetch: (req: Request, env: Env, ctx: unknown) => createApp(env.DB).fetch(req, env, ctx as any),
}
```

The Worker entry receives the request, environment and execution context. It extracts DB and calls createApp. It forwards the request to the newly created application. This path does not open a connection string or select an Iceberg warehouse. A missing DB binding is a deployment problem. Changing a cube name cannot repair it.

Source `basin-cube/workers/app/src/app.ts:7`

```ts
export const ORG_HEADER = 'x-organisation-id'
export const DEFAULT_ORG = 'remy'

export function createApp(d1: AnyD1Database) {
  return createCubeApp({
    cubes: [bookingsCube], drizzle: drizzle(d1, { schema }) as any, schema, engineType: 'sqlite',
    // Demo only: any caller can pick a tenant with this header. Not safe in public.
    extractSecurityContext: async (c) => ({ orgId: c.req.header(ORG_HEADER) ?? DEFAULT_ORG }),
  })
}
```

The configuration has one registered cube. Drizzle wraps the D1 handle with the supplied schema. The engine name selects the SQLite dialect. The extractor reads the organization header from the Hono context. The fallback uses the nullish operator. An absent header chooses remy. An empty string is still a supplied value. Reject empty values in a real authorization layer.

## Read the cube as a query contract

```mermaid
flowchart TD
    A["Verified context in a production host"] --> B["Organization predicate"]
    C["Requested members"] --> D["Grouping and aggregation"]
    B --> D
    E["Optional coach equality"] --> D
    D --> F["One row per visible coach"]
```

Source `basin-cube/workers/app/src/cubes.ts:6`

```ts
export const bookingsCube = defineCube('Bookings', {
  sql: (ctx) => ({ from: bookings, where: eq(bookings.orgId, ctx.securityContext.orgId as string) }),
  measures: {
    count: { name: 'count', type: 'count', sql: bookings.id },
    revenue: { name: 'revenue', type: 'sum', sql: bookings.amount },
  },
  dimensions: {
```

The base relation is bookings. A query that contains no user filter still gets the organization equality. Count uses the primary key. That key cannot be null in a valid row. Revenue sums amount. The coach dimension changes how many rows the client receives. A time dimension changes the grouping or restricts the period according to the query.

Source `basin-cube/workers/app/src/cubes.ts:12`

```ts
  dimensions: {
    id: { name: 'id', type: 'number', sql: bookings.id, primaryKey: true },
    coach: { name: 'coach', type: 'string', sql: bookings.coach },
    bookedAt: { name: 'bookedAt', type: 'time', sql: bookings.bookedAt },
  },
})
```

Ask for revenue by coach and order by coach ascending. This body goes to POST /cubejs-api/v1/load with the demo header set to org-a.

```json
{
  "query": {
    "measures": ["Bookings.revenue"],
    "dimensions": ["Bookings.coach"],
    "order": {"Bookings.coach": "asc"}
  }
}
```

The organization filter leaves rows 1 through 4. Grouping creates the sets {3,4} and {1,2}. The two amounts of 300 belong to separate records. Adding them gives 600. The other group contains 500 and 700. Adding them gives 1200. Ascending coach order presents Nok before Remy. The response values are available under the qualified member names. Convert a numeric string only after checking that the field exists. A missing field means a broken contract, even if a chart could display zero.

Now request only the measure. A single aggregate of 1800 replaces both groups. Select org-b with the same query and expect 9999. Repeat org-a and expect 1800. The local contract suite exercises all three reads through the real application constructor. It uses a SQLite implementation of the D1 statements used in this path.

## Extend the model without breaking charts

Suppose the product needs net bookings by coach after cancellations. First decide whether a cancellation belongs to the original booking date or to the day it occurred. A single mutable amount cannot support both historical interpretations. A stable booking identifier and immutable adjustment records can.

Define a distinct measure for the new meaning. Keep Bookings.revenue stable while old dashboards still refer to it. Add a fixture with one fully cancelled booking and another with a partial refund. Check the result across both organizations and on both sides of midnight. If the chart needs an Iceberg breakdown, send the immutable change key and verified tenant with the event. The current schema has no such link.

## Continue

[Run the fixture checks](04-fixtures.md) · [Read the product compiler trace](../../markdown/04-compiler.md) · [Local index](README.md)
