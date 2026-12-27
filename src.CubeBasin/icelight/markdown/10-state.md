# Separate dashboard state, cache state and event history

A dashboard definition, a cached answer and a stream record have different owners. Resetting the dashboard changes a stored layout. It does not delete events or invalidate every aggregate.

## Reconstruct a layout

Source `icelight/workers/query-api/src/db/schema.ts:9`

```ts
export const dashboards = sqliteTable('dashboards', {
  id: text('id').primaryKey(),
  name: text('name').notNull(),
  description: text('description'),
  config: text('config').notNull(), // JSON string of DashboardConfig
  displayOrder: integer('display_order').notNull().default(0),
  isActive: integer('is_active', { mode: 'boolean' }).notNull().default(true),
  isDefault: integer('is_default', { mode: 'boolean' }).notNull().default(false),
  createdAt: text('created_at').notNull(),
  updatedAt: text('updated_at').notNull(),
});
```

The dashboard database is a D1 binding. Its table stores a text identifier, name, optional description and serialized configuration. Display order controls list position. The active flag controls visibility. The default flag selects a landing layout. Created and updated times are text. The table has no tenant or owner column.

Source `icelight/workers/query-api/src/dashboards/routes.ts:41`

```ts
 */
function parseRow(row: typeof dashboards.$inferSelect): DashboardRecord {
  return {
    id: row.id,
    name: row.name,
    description: row.description,
    config: JSON.parse(row.config) as DashboardConfig,
    displayOrder: row.displayOrder,
    isActive: row.isActive,
    isDefault: row.isDefault,
    createdAt: row.createdAt,
    updatedAt: row.updatedAt,
```

parseRow reconstructs the configuration with JSON.parse. The type assertion gives the editor a declared shape. It does not validate a stored value at runtime. Preserve a known-good configuration and a revision when migrating a chart. Check the required cube members against the new metadata before marking a migrated layout current.

## Walk every route

All paths in the table are relative to /api/dashboards. The main Worker applies its authentication and request limits before entering the dashboard router. The router checks the DB binding. Without it even a route that returns a template can fail.

| Request | Transition or result | Source line in routes.ts |
|---|---|---|
| GET / | Active rows by display order, then latest creation first | 71 |
| GET /default | Read the active default or insert the built-in record | 86 |
| POST /default/reset | Replace the selected default layout, or return 404 | 132 |
| GET /:id | Read one active record or return 404 | 168 |
| POST / | Create a record, return 201 | 186 |
| PUT /:id | Update supplied properties on an active record | 244 |
| DELETE /:id | Clear active and default flags | 301 |
| GET /config/default | Return the packaged configuration | 327 |
| POST /:id/reset | Replace the requested layout with the packaged configuration | 332 |
| POST /:id/set-default | Clear existing defaults and promote the selected row | 369 |

Source `icelight/workers/query-api/src/dashboards/routes.ts:86`

```ts
  app.get('/default', async (c) => {
    const db = createDb(c.env.DB!);

    const rows = await db
      .select()
      .from(dashboards)
      .where(and(eq(dashboards.isDefault, true), eq(dashboards.isActive, true)))
      .limit(1);

    if (rows.length === 0) {
      // No default dashboard exists, create one from the default config
      const defaultDashboardRecord = getDefaultDashboardRecord();
      const timestamp = now();
      const newDashboard = {
```

The initial default read can insert a new row. Watch the difference between a read of the current default and a read of the packaged configuration. The second gives a caller the template without selecting the current active dashboard.

Source `icelight/workers/query-api/src/dashboards/routes.ts:194`

```ts
    if (!body.name || typeof body.name !== 'string') {
      return c.json({ success: false, error: 'Name is required' } satisfies DashboardResponse, 400);
    }

    if (!body.config || !body.config.portlets) {
      return c.json({ success: false, error: 'Config with portlets is required' } satisfies DashboardResponse, 400);
    }

    const db = createDb(c.env.DB!);
    const id = generateId();
    const timestamp = now();

    // If this is set as default, unset any existing default
    if (body.isDefault) {
      await db
        .update(dashboards)
        .set({ isDefault: false, updatedAt: timestamp })
        .where(eq(dashboards.isDefault, true));
    }
```

Creation checks for a name and a configuration with portlets. It does not prove each portlet is executable. A caller that requests default status triggers an update clearing prior defaults before the insert. The two statements can fail independently. The database migration creates a filtered index for defaults. The index is not declared unique.

Source `icelight/workers/query-api/migrations/0000_create_dashboards.sql:14`

```sql
-- Index for querying active dashboards sorted by display order
CREATE INDEX IF NOT EXISTS idx_dashboards_active_order ON dashboards (is_active, display_order);

-- Index for finding the default dashboard
CREATE INDEX IF NOT EXISTS idx_dashboards_default ON dashboards (is_default) WHERE is_default = 1;
```

Source `icelight/workers/query-api/src/dashboards/routes.ts:277`

```ts
    // Build update object
    const updates: Partial<typeof dashboards.$inferInsert> = {
      updatedAt: timestamp,
    };

    if (body.name !== undefined) updates.name = body.name;
    if (body.description !== undefined) updates.description = body.description;
    if (body.config !== undefined) updates.config = JSON.stringify(body.config);
    if (body.displayOrder !== undefined) updates.displayOrder = body.displayOrder;
    if (body.isDefault !== undefined) updates.isDefault = body.isDefault;

    await db.update(dashboards).set(updates).where(eq(dashboards.id, id));

    // Fetch updated record
```

Updates apply defined properties individually. An omitted property retains its existing value. A request changing only the name does not replace the layout. An explicit configuration is serialized. Add validation before accepting a shared definition containing filters, links or member names.

```mermaid
stateDiagram-v2
    [*] --> Empty
    Empty --> BuiltIn: Read default
    BuiltIn --> TwoActive: Create second layout
    TwoActive --> CustomDefault: Promote second
    CustomDefault --> NoDefault: Delete second
    NoDefault --> BuiltIn: Promote original
```

The local contract creates the original dashboard, inserts another, promotes it and renames it. A subsequent delete makes its identifier return 404. At this point the original still exists but is no longer the selected default. The reset-default route returns 404. Promoting the original restores a selection.

**Key insight.** The missing-default branch inserts a fixed primary key. A table can have no active default and still contain that identifier. A fresh insert can conflict with the existing record. A production implementation should separate initial provisioning from viewing. Reuse the existing record deliberately and promote it in one protected operation. Do not rely on a page reload for repair.

## Reconcile three different reset operations

Source `icelight/workers/query-api/src/dashboards/routes.ts:143`

```ts
      return c.json({ success: false, error: 'No default dashboard found' } satisfies DashboardResponse, 404);
    }

    const timestamp = now();

    // Reset the config to the default
    await db
      .update(dashboards)
      .set({
        config: JSON.stringify(getDefaultDashboardConfig()),
        updatedAt: timestamp,
      })
      .where(eq(dashboards.id, existing[0].id));
```

The web default-reset route selects the active default. The per-identifier route selects the requested active row. Both replace configuration and change the update time. The scheduled task instead uses DEFAULT_DASHBOARD_ID directly.

Source `icelight/workers/query-api/src/cron/handler.ts:118`

```ts
    const now = new Date().toISOString();

    await db
      .update(schema.dashboards)
      .set({
        config: JSON.stringify(getDefaultDashboardConfig()),
        updatedAt: now,
      })
      .where(eq(schema.dashboards.id, DEFAULT_DASHBOARD_ID));

    return { success: true };
  } catch (error) {
```

A user can promote another dashboard. The scheduled update can then change the original without changing what the user sees first. The job reports success after the statement completes. It does not check an affected-row count. Verify the intended record when diagnosing a reported reset.

## Read and expire cache entries

Source `icelight/workers/query-api/src/index.ts:32`

```ts
const queryApp = createQueryApp({
  cubes: [eventsCube],
  cache: {
    providerFactory: (kv) => new CloudflareKVProvider(kv),
    defaultTtlMs: 3600000, // 60 minutes
    keyPrefix: 'drizzle-cube:',
    includeSecurityContext: true,
  },
});
```

The application asks for a one-hour default. The provider constructor has a separate five-minute fallback. An explicit lifetime supplied to set wins over that provider fallback. Distinguish milliseconds used in application code from seconds used by the key-value service.

Source `icelight/workers/query-api/src/cache/cloudflare-kv-provider.ts:83`

```ts
  async set<T>(key: string, value: T, ttlMs?: number): Promise<void> {
    const ttl = ttlMs ?? this.defaultTtlMs
    // KV requires TTL in seconds, minimum 60
    const ttlSeconds = Math.max(60, Math.ceil(ttl / 1000))

    const entry: KVCacheEntry<T> = {
      value,
      cachedAt: Date.now(),
      ttlMs: ttl
    }

    await this.kv.put(key, JSON.stringify(entry), {
      expirationTtl: ttlSeconds
    })
```

A requested lifetime of 1500 milliseconds becomes a physical expiration of at least 60 seconds. The entry also retains cachedAt and ttlMs. After two seconds a raw lookup might still find data. The provider computes remaining lifetime and returns a miss. The separate has method tests physical presence only. It can therefore disagree with get.

Source `icelight/workers/query-api/src/cache/cloudflare-kv-provider.ts:57`

```ts
  async get<T>(key: string): Promise<CacheGetResult<T> | null> {
    const entry = await this.kv.get<KVCacheEntry<T>>(key, 'json')
    if (!entry) return null

    const now = Date.now()
    const ttlRemainingMs = entry.cachedAt + entry.ttlMs - now

    // KV handles expiration automatically, but check for edge cases
    // where our stored TTL differs from KV's (e.g., minimum 60s enforcement)
    if (ttlRemainingMs <= 0) return null

    return {
      value: entry.value,
      metadata: {
        cachedAt: entry.cachedAt,
        ttlMs: entry.ttlMs,
```

```mermaid
flowchart TD
    A["Cube request"] --> B{"Cache configured and bound"}
    B -->|no| Q["Execute query"]
    B -->|yes| C{"Entry present"}
    C -->|no| Q
    C -->|yes| D{"Positive remaining lifetime"}
    D -->|no| Q
    D -->|yes| E["Return cached value"]
    Q --> F["Store result if configured"]
```

The anonymous request helper removes X-Cache-Control. In the local test two identical loads generated one transport call. The second request included a no-cache header. A production gateway must also partition entries by verified caller scope. Including an empty context in the key cannot distinguish customers.

Source `icelight/workers/query-api/src/cache/cloudflare-kv-provider.ts:118`

```ts
    // KV uses prefix-based listing, not glob patterns
    // Extract the prefix from the pattern for efficient listing
    let prefix = pattern
    if (pattern.endsWith('*')) {
      prefix = pattern.slice(0, -1)
    } else if (pattern.includes('*')) {
      // For middle wildcards like 'prefix*suffix', use the part before *
      prefix = pattern.split('*')[0]
    }

    let deleted = 0
    let cursor: string | undefined

    do {
      const result = await this.kv.list({ prefix, cursor })

      for (const key of result.keys) {
        // Verify the key matches the full pattern (not just prefix)
        if (this.matchesPattern(key.name, pattern)) {
          await this.kv.delete(key.name)
          deleted++
```

deletePattern limits listing by prefix where possible. It checks each returned key against the full pattern before deletion. The cursor advances until listing finishes. A suffix pattern can require scanning the whole namespace. A generation-specific prefix can make rollovers predictable. Publishing a new prefix changes which answers readers can see. Retain an explicit expiry for old entries.

## Product acceptance checks

Create two tenants with the same dashboard name and different filter values. Test every operation in the route table. A denied user must not read the other title or change the other default. Concurrent promotions must leave one active default per tenant. Seed a stale result and change role membership. Verify the next query cannot return data protected by the old role. These are product requirements. The shared demonstration schema does not satisfy them.

## Continue

[Deployment settings](11-setup.md) · [Read contract](09-read-contract.md) · [Browser integration](../../markdown/12-dashboard.md)
