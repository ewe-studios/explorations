# Repository map

The workspace has nine packages and one dominant implementation package. The `server` package owns the protocol and all deployed state. The other packages consume, administer, demonstrate, or test that implementation. Generated clients and route trees must be distinguished from handwritten source.

## Workspace and package relationships

The root uses `pnpm@10.29.2`. Its scripts run recursive build, formatting, lint, type-check, and test tasks. Some root tasks reference `core` and `subscription` directories that are absent at this commit. The package table below describes directories that exist.

```json
// package.json:1-8
{
  "name": "durable-streams-root",
  "private": true,
  "packageManager": "pnpm@10.29.2",
  "scripts": {
    "build": "pnpm -r run build",
    "clean": "pnpm -r run clean",
    "format": "pnpm -r run format",
```

```mermaid
flowchart TD
    ROOT[Workspace root] --> SERVER[server]
    ROOT --> CLIENT[estuary-client]
    ROOT --> CLI[cli]
    ROOT --> PROXY[proxy]
    ROOT --> ADMIN[admin-core]
    ROOT --> SUBADMIN[admin-subscription]
    ROOT --> DRAW[demo-draw]
    ROOT --> LOAD[loadtest]
    ROOT --> DOCS[docs]
    CLIENT --> SERVER
    ADMIN --> SERVER
    SUBADMIN --> SERVER
    DRAW --> SERVER
    LOAD --> SERVER
    CLI --> SERVER
```

The browser packages depend on `@durable-streams/client`, which is an external package. They do not import the server implementation. The administration applications use service bindings for privileged server-side calls. Browser code receives scoped tokens where required.

## Annotated repository tree

```text
durable-streams-cloudflare/
├── packages/
│   ├── server/
│   │   ├── src/
│   │   │   ├── http/
│   │   │   │   ├── middleware/       Edge security, caching, and WebSocket bridge
│   │   │   │   ├── shared/           Errors, headers, limits, paths, and timing
│   │   │   │   ├── v1/config/        Project configuration handlers
│   │   │   │   ├── v1/streams/       Stream object and protocol domain functions
│   │   │   │   └── v1/estuary/       Subscription and session lifecycle
│   │   │   ├── storage/
│   │   │   │   ├── stream-do/        Hot log, metadata, reads, and batch statements
│   │   │   │   ├── estuary-do/       Reverse subscription records
│   │   │   │   ├── stream-subscribers-do/ Forward subscriber records
│   │   │   │   └── registry.ts       Project and stream metadata in KV
│   │   │   ├── queue/                Fan-out queue consumer
│   │   │   ├── metrics/              Analytics Engine writer
│   │   │   └── util/                 Base64 helpers
│   │   ├── drizzle/                  SQL migration and journal
│   │   ├── test/                     Unit and implementation tests
│   │   └── scripts/                  OpenAPI and client generation
│   ├── estuary-client/src/generated/ Generated TypeScript client
│   ├── cli/src/                      Setup and project creation commands
│   ├── proxy/                        Dockerfile, nginx template, and guide
│   ├── admin-core/src/               Core dashboard routes, server functions, and components
│   ├── admin-subscription/src/       Session dashboard routes, server functions, and components
│   ├── demo-draw/src/                Drawing stream client and React interface
│   ├── loadtest/src/                 Load driver, Worker, metrics, token, and diagnosis
│   └── docs/                         Slidev presentation
├── .changeset/                     Release configuration and changesets
├── .github/                        Continuous integration and publish workflows
├── patches/                        Dependency patches
└── docs/                           Repository-level design material
```

The `packages/server/src/storage/stream-do/index.ts` file is a barrel. It exports storage types and helpers. The actual `StreamDO` class is in `packages/server/src/http/v1/streams/index.ts`. This separation is important when tracing behavior.

## Server source ownership

| Area | Primary files | Responsibility |
|---|---|---|
| Worker entry | `src/http/worker.ts` | Shared module handler, fetch, queue, and exported classes |
| Public routing | `src/http/router.ts` | Middleware order and public version one routes |
| Stream object | `src/http/v1/streams/index.ts` | Object construction, internal routes, hibernation callbacks, and test hooks |
| Write domain | `create/`, `append/`, `delete/` | Validation, idempotency, mutation, notification, and cleanup |
| Read domain | `read/` | Ordinary reads, long polls, upgrades, and hot or cold selection |
| Realtime | `realtime/` | Waiters, frames, cursors, catch-up, and broadcast |
| Storage | `src/storage/` | Drizzle schemas, queries, segments, and registry |
| Fan-out | `src/http/v1/estuary/` | Subscriptions, expiry, inline delivery, and circuit breaking |
| Queue | `src/queue/fanout-consumer.ts` | Retries, stale subscriber removal, and queue metrics |

The server manifest exposes the Worker and a Hono integration.

```json
// packages/server/package.json:16-21
"exports": {
  ".": "./src/http/worker.ts",
  "./hono": "./src/http/hono.ts"
},
"main": "./src/http/worker.ts",
"types": "./src/http/worker.ts",
```

## Configuration and migration files

`packages/server/wrangler.toml` declares three Durable Object bindings, three SQLite migrations, R2, Analytics Engine, KV, and a queue pair. It also enables observability. The migration SQL is imported as text through a Wrangler rule.

```toml
# packages/server/wrangler.toml:60-66
[[rules]]
type = "Text"
globs = ["**/*.sql"]
fallthrough = true

[observability]
enabled = true
```

The Drizzle migration defines seven tables across the three object types. Every object uses the same migration bundle. Only the tables used by that object receive traffic. The stream tables are `stream_meta`, `producers`, `ops`, and `segments`. Subscription state uses `subscribers` and `fanout_state`. Estuary state uses `subscriptions` and `estuary_info`.

```mermaid
flowchart LR
    M[Shared migration bundle] --> S[StreamDO SQLite]
    M --> B[StreamSubscribersDO SQLite]
    M --> E[EstuaryDO SQLite]
    S --> S1[stream_meta, producers, ops, segments]
    B --> B1[subscribers, fanout_state]
    E --> E1[subscriptions, estuary_info]
```

## Tests and generated material

The server test tree separates unit tests, implementation tests, conformance tests, benchmarks, and performance tests. Test configuration files select each group. Implementation tests exercise Worker and Durable Object behavior through the Cloudflare Vitest pool. Conformance tests use the external Durable Streams suite.

The administration applications contain generated `routeTree.gen.ts` files. These are router outputs, not independent route definitions. Their handwritten routes live under `src/routes`. The `estuary-client/src/generated/client.ts` file is generated from the OpenAPI description. Change the server schema and regenerate it rather than treating it as an independent contract.

The load-test Worker is a supporting target for cache experiments. The proxy contains no application code. Its behavior comes from nginx directives and environment substitution. The `docs` package is presentation material, not runtime documentation used by the server.

## Dependency and release direction

The server depends on Hono, ArkType, Drizzle, LogLayer, and related validators. The browser applications use React, TanStack Router, TanStack Start, React Aria Components, and Recharts. The generated client uses Axios and supports TanStack React Query. The command-line tool uses Clack prompts and `jose`.

Changesets control package releases. The root publish flow builds packages before publication. The generated OpenAPI client must be refreshed when route schemas change. Database migrations must be included in the published server package, which is the subject of the explored commit.

**Aha:** The repository keeps protocol domain functions below two routing layers. The outer Worker and inner object application are adapters. This makes the same create, append, and read functions usable through HyperText Transfer Protocol requests and object remote procedure calls without duplicating their rules.

## Related documents and next step

The [System overview](00-overview.md) explains the package purposes. [System architecture](02-system-architecture.md) turns this file map into runtime relationships. [Testing, load, and operations](14-testing-load-and-operations.md) explains the test groups and generated interfaces.

## Next document

Continue to [System architecture](02-system-architecture.md).
