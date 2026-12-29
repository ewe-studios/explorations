# CubeBasin

**[Start with a T-shirt and mug shop](markdown/20-store.md)** · [Find checkout blocks](markdown/21-friction.md) · [Understand customer success and retention](markdown/22-loyalty.md)

Follow five receipts through four working example cubes. Run the retail reports with `node shop/run.mjs` from `src.CubeBasin` or work through the numbers on paper.

[Start the six-lesson course](markdown/14-start.md) · [Choose a learning path](markdown/README.md) · [HTML library](html/index.html)

In the HTML edition, open lesson one to change the rows behind a chart and inspect its API request. Start without a Cloudflare account. Continue through event collection, conversion, retention, dashboard integration and production operations. Each repository below has its own index.

## Rebuild the system in Rust on Cloudflare

[Start with the Rust Worker](rust-revision.md) · [Semantic compiler](markdown/23-rust-model.md) · [Cloudflare integration](markdown/24-rust-cloud.md) · [Performance and migration](markdown/25-rust-performance.md)

Compile the example and check the five storefront report shapes with `python3 check_rust_guide.py`. Add `--worker` to exercise the bundled Worker with local D1. The remaining capabilities have a porting guide and acceptance tests to run before replacing the original services.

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

## Source review across the collection

From this directory run the following commands against the pinned source checkouts. The first rebuilds the source indexes with Python 3.13 and the listed Tree-sitter parsers. It requires uv and may download dependencies. Skip it when verifying an existing publication. The audit reads the existing indexes. It stops on a changed checkout, missing package page, incorrect tracked count, missing selected name or changed numbered excerpt.

```sh
uv run --no-project source_index.py
python3 audit.py
python3 build.py
```

Open a repository in the HTML library and select **Search source and fields**. Start with a file name. Add a field or method name to narrow the rows. Package pages prefill their directory. Clear the input to see files elsewhere in the same repository. Line links go to the recorded revision and require access to that repository. The local index works without GitHub.

The table counts manifest pages, tracked paths, declaration matches and excerpts quoted anywhere in the collection. The last column links to each review record and counts files with syntax errors or unsupported constructs. A zero can still leave files scanned by pattern or listed only by path. The spelling check searches for selected names within their repository. It cannot prove the declaring package, semantic meaning or execution order.

| Repository | Packages | Paths | Declarations | Excerpts | Partial parses |
|---|---|---|---|---|---|
| [basin-cube](basin-cube/markdown/README.md) | 1 | 67 | 62 | 64 | [0](basin-cube/spec.md) |
| [bendsql](bendsql/markdown/README.md) | 19 | 354 | 3564 | 63 | [0](bendsql/spec.md) |
| [cfld](cfld/markdown/README.md) | 1 | 55 | 389 | 9 | [0](cfld/spec.md) |
| [databend](databend/markdown/README.md) | 101 | 7584 | 86244 | 309 | [17](databend/spec.md) |
| [databend-aiserver](databend-aiserver/markdown/README.md) | 1 | 33 | 169 | 9 | [0](databend-aiserver/spec.md) |
| [databend-docs](databend-docs/markdown/README.md) | 1 | 3984 | 455 | 9 | [0](databend-docs/spec.md) |
| [databend-meta](databend-meta/markdown/README.md) | 32 | 604 | 6598 | 102 | [0](databend-meta/spec.md) |
| [databend-udf](databend-udf/markdown/README.md) | 1 | 28 | 250 | 9 | [0](databend-udf/spec.md) |
| [drizby](drizby/markdown/README.md) | 1 | 203 | 1385 | 9 | [3](drizby/spec.md) |
| [drizzle-cube](drizzle-cube/markdown/README.md) | 9 | 1443 | 13956 | 73 | [22](drizzle-cube/spec.md) |
| [drizzle-cube-express](drizzle-cube-express/markdown/README.md) | 1 | 34 | 32 | 9 | [0](drizzle-cube-express/spec.md) |
| [drizzle-cube-fastify](drizzle-cube-fastify/markdown/README.md) | 1 | 34 | 31 | 9 | [0](drizzle-cube-fastify/spec.md) |
| [drizzle-cube-help](drizzle-cube-help/markdown/README.md) | 1 | 1628 | 81 | 9 | [0](drizzle-cube-help/spec.md) |
| [drizzle-cube-hono](drizzle-cube-hono/markdown/README.md) | 1 | 42 | 75 | 9 | [0](drizzle-cube-hono/spec.md) |
| [drizzle-cube-nextjs](drizzle-cube-nextjs/markdown/README.md) | 1 | 36 | 46 | 9 | [0](drizzle-cube-nextjs/spec.md) |
| [drizzle-cube-plugin](drizzle-cube-plugin/markdown/README.md) | 2 | 65 | 1181 | 12 | [0](drizzle-cube-plugin/spec.md) |
| [drizzle-cube-try-site](drizzle-cube-try-site/markdown/README.md) | 1 | 112 | 297 | 9 | [0](drizzle-cube-try-site/spec.md) |
| [drizzle-databend](drizzle-databend/markdown/README.md) | 1 | 79 | 620 | 9 | [0](drizzle-databend/spec.md) |
| [drizzle-snowflake](drizzle-snowflake/markdown/README.md) | 1 | 73 | 604 | 9 | [0](drizzle-snowflake/spec.md) |
| [echo](echo/markdown/README.md) | 21 | 3415 | 38160 | 69 | [24](echo/spec.md) |
| [finius](finius/markdown/README.md) | 1 | 165 | 1405 | 9 | [0](finius/spec.md) |
| [fling](fling/markdown/README.md) | 20 | 1040 | 11167 | 66 | [0](fling/spec.md) |
| [git-diff-view](git-diff-view/markdown/README.md) | 22 | 599 | 2986 | 72 | [5](git-diff-view/spec.md) |
| [hemocube](hemocube/markdown/README.md) | 10 | 103 | 484 | 36 | [0](hemocube/spec.md) |
| [houston](houston/markdown/README.md) | 3 | 467 | 9130 | 18 | [1](houston/spec.md) |
| [icelight](icelight/markdown/README.md) | 6 | 174 | 1251 | 141 | [1](icelight/spec.md) |
| [lastlight](lastlight/markdown/README.md) | 25 | 2246 | 23240 | 81 | [45](lastlight/spec.md) |
| [launch-kit](launch-kit/markdown/README.md) | 2 | 91 | 413 | 12 | [0](launch-kit/spec.md) |
| [leo](leo/markdown/README.md) | 1 | 14 | 89 | 9 | [0](leo/spec.md) |
| [mailflare](mailflare/markdown/README.md) | 3 | 2747 | 19576 | 15 | [47](mailflare/spec.md) |
| [openraft](openraft/markdown/README.md) | 46 | 2107 | 16012 | 144 | [1](openraft/spec.md) |
| [prime](prime/markdown/README.md) | 1 | 223 | 337 | 9 | [0](prime/spec.md) |
| [rocketflare](rocketflare/markdown/README.md) | 20 | 3824 | 42942 | 66 | [38](rocketflare/spec.md) |
| [rocketflare-launch](rocketflare-launch/markdown/README.md) | 11 | 1898 | 24895 | 41 | [34](rocketflare-launch/spec.md) |
| [rocketflare-plugins](rocketflare-plugins/markdown/README.md) | 10 | 678 | 3081 | 41 | [1](rocketflare-plugins/spec.md) |
| [rocketflare-www](rocketflare-www/markdown/README.md) | 2 | 318 | 4477 | 12 | [0](rocketflare-www/spec.md) |
| [shadcn-places](shadcn-places/markdown/README.md) | 2 | 107 | 528 | 12 | [0](shadcn-places/spec.md) |
| [state-machine-api](state-machine-api/markdown/README.md) | 1 | 14 | 68 | 9 | [0](state-machine-api/spec.md) |
| [stripe-connectrpc](stripe-connectrpc/markdown/README.md) | 5 | 89 | 205 | 21 | [0](stripe-connectrpc/spec.md) |
| [usefy](usefy/markdown/README.md) | 86 | 1626 | 6296 | 264 | [11](usefy/spec.md) |
| [wise-bank](wise-bank/markdown/README.md) | 1 | 36 | 464 | 9 | [0](wise-bank/spec.md) |
