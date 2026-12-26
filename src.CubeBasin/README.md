# CubeBasin

Start with the [product guide](markdown/README.md) or open the [HTML library](html/index.html). Each repository has its own index.

## What to check before deployment

- [Tenant boundaries](markdown/06-api.md) cover the demo header, shared token, raw statements, saved charts and tool access.
- [Stream setup](markdown/03-iceberg.md) covers the direct write path. [Scheduled tasks](icelight/markdown/06-query-api.md) explain synthetic events and the dashboard reset.
- [Revenue](markdown/07-metrics.md) follows four events through three different totals. [Reconciliation](markdown/08-live-history.md) shows how to avoid double counting across stores.

## Core path and reference applications

- [basin-cube](basin-cube/markdown/README.md) — Live bookings in D1
- [icelight](icelight/markdown/README.md) — Product events on Iceberg
- [drizzle-cube](drizzle-cube/markdown/README.md) — How a named measure becomes a query
- [houston](houston/markdown/README.md) — Bounded telemetry queries
- [rocketflare-plugins](rocketflare-plugins/markdown/README.md) — A tenant-aware cube service
- [rocketflare-launch](rocketflare-launch/markdown/README.md) — Refresh analytical facts in a real host
- [drizby](drizby/markdown/README.md) — A connection-aware analysis application
- [hemocube](hemocube/markdown/README.md) — Checked queries in Blood

## Interfaces and examples

- [drizzle-cube-plugin](drizzle-cube-plugin/markdown/README.md) — Tool transport and fallback
- [drizzle-cube-express](drizzle-cube-express/markdown/README.md) — Mount an Express router
- [drizzle-cube-fastify](drizzle-cube-fastify/markdown/README.md) — Install the Fastify plugin
- [drizzle-cube-hono](drizzle-cube-hono/markdown/README.md) — Compose routes in Hono
- [drizzle-cube-nextjs](drizzle-cube-nextjs/markdown/README.md) — Dispatch a catch-all route
- [drizzle-cube-try-site](drizzle-cube-try-site/markdown/README.md) — Operate a demonstration site
- [drizzle-cube-help](drizzle-cube-help/markdown/README.md) — Serve the documentation site

## Database engines and storage

- [drizzle-databend](drizzle-databend/markdown/README.md) — Bind values to Databend
- [drizzle-snowflake](drizzle-snowflake/markdown/README.md) — Map Snowflake results
- [bendsql](bendsql/markdown/README.md) — Databend client and bindings
- [databend](databend/markdown/README.md) — Read Iceberg through another engine
- [databend-meta](databend-meta/markdown/README.md) — Replicate database metadata
- [openraft](openraft/markdown/README.md) — Build a replicated service
- [state-machine-api](state-machine-api/markdown/README.md) — Store values and expiration state
- [databend-udf](databend-udf/markdown/README.md) — Serve user-defined functions
- [databend-aiserver](databend-aiserver/markdown/README.md) — Register document and embedding functions
- [databend-docs](databend-docs/markdown/README.md) — Check engine documentation by locale

## Product hosts and adjacent tools

- [rocketflare](rocketflare/markdown/README.md) — Assemble the application host
- [echo](echo/markdown/README.md) — Measure collaboration without collecting messages
- [launch-kit](launch-kit/markdown/README.md) — Check readiness before instrumentation
- [rocketflare-www](rocketflare-www/markdown/README.md) — Keep marketing counts consistent
- [cfld](cfld/markdown/README.md) — Expose a local development server
- [finius](finius/markdown/README.md) — Distinguish telemetry from billed usage
- [fling](fling/markdown/README.md) — Count views of a shared site
- [git-diff-view](git-diff-view/markdown/README.md) — Review semantic model changes
- [lastlight](lastlight/markdown/README.md) — Trace automation outcomes
- [leo](leo/markdown/README.md) — Connect search impressions to visits
- [mailflare](mailflare/markdown/README.md) — Measure mail delivery transitions
- [prime](prime/markdown/README.md) — Understand connection ownership
- [shadcn-places](shadcn-places/markdown/README.md) — Build stable geographic dimensions
- [stripe-connectrpc](stripe-connectrpc/markdown/README.md) — Separate verified payments from clicks
- [usefy](usefy/markdown/README.md) — Instrument interactions without counting renders
- [wise-bank](wise-bank/markdown/README.md) — Reconcile transfers and balances


## Rebuild and verify

Run `python3 build.py` here with Python 3.11 or later. The builder uses the repository renderer and stylesheet. It checks local links. Open `html/index.html` for searchable navigation. Diagrams use Mermaid from a content delivery network.

Run `node verify.mjs` with Node.js 26 and the trusted source checkout to check the booking fixture and pure event and driver functions. See the [verification guide](markdown/10-verification.md) for scope and release tests.

The 476 package and workspace pages include consumer fixtures, examples, build manifests and the Prime library. The repository overviews explain the product connection. The package pages identify source files, selected declarations and declared dependencies. They sample the implementation. They do not provide an exhaustive reference for every private function.
