---
source: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin
repository: multiple independent repositories
revised_at: 2026-12-29T15:11:59Z
workspace: cubebasin-rs
---

# Rebuilding CubeBasin in Rust on Cloudflare

Start with the shop owner asking why five paid orders turn into six when grouped by category. The answer depends on one mixed basket. A successful port keeps that answer, the request the browser sent, the permission that limited it to North and the cost of finding it. The programming language is only one part of the change.

This is a design and an executable documentation example. The sample compiles a narrow set of shop queries and includes a D1 Worker entry point. The remaining chapters describe how to reach a full replacement, how to keep unported behavior working and how to establish whether performance matches. There is no deployed Rust service or measured edge speedup here.

1. [Preserve the API, cube compiler and analysis modes](markdown/23-rust-model.md)
2. [Wire the Workers, Pipelines, Iceberg, Basin SQL and product integrations](markdown/24-rust-cloud.md)
3. [Test equivalence, measure performance and switch traffic safely](markdown/25-rust-performance.md)

[Try the original retail example](markdown/20-store.md) · [Review the source applications](exploration.md) · [All repositories](README.md)

## What stays in place

Use Rust for the Worker handlers, semantic compiler, query adapters, validation and report jobs. Keep D1 for live facts and layouts, Pipelines for event delivery, the Iceberg table in object storage for analytical history, the catalog for table discovery, Basin SQL for execution and KV for eligible cached results. Leave the React builder and its client protocol in place. A native Rust UI rebuild would be a separate product project. The database engine, storage service and consensus implementation remain managed dependencies.

```mermaid
flowchart LR
 UI[Existing product UI and tools] --> L[Live Rust Worker]
 UI --> Q[Historical Rust Worker]
 L --> D[D1 operational tables]
 Q --> K[KV cache]
 Q --> B[Basin SQL]
 Q --> M[D1 dashboards]
 P[Trusted producers] --> I[Rust ingest Worker]
 I --> A[Pipeline adapter]
 A --> T[Iceberg table]
 B --> T
```

The original live and historical applications own different models and use different releases. Compile one shared Rust library into separate Worker artifacts. Avoid an extra network trip to a central compiler. Keep the same public origins and route prefixes during rollout. A browser should not have to know which language answered.

## Proposed Cargo workspace

These are proposed crate boundaries. Begin with modules if only one person owns the code. Split them when separate targets or dependencies justify it.

| Crate | Public responsibility | Dependencies and build target |
|---|---|---|
| cube-wire | Query envelopes, ordered members, events, results and versioned diagnostics | serde 1 and serde_json 1 on native and Wasm |
| cube-model | Registry, permissions, member IDs, relationship graph and typed expressions | cube-wire, no runtime or network |
| cube-plan | Validate, select mode, plan aggregations and produce a result schema | cube-model and thiserror 2 |
| cube-sql | Emit SQLite with values or Basin SQL with typed literals and a page plan | cube-plan, no Worker types |
| cube-events | Validate batches, project rows, preserve IDs and clock semantics | cube-wire and an injected clock and ID source |
| cube-edge | D1, KV, service bindings, rate limits, response mapping and outbound fetch | worker 0.8.7 with d1, Wasm only |
| live-worker, query-worker, ingest-worker | Thin cdylib entry points with distinct bindings and privileges | cube-edge plus only the needed libraries |
| cube-replay | Native fixture comparison, load generation and result diffs | Standard library initially, independent of Worker runtime |

The versions below target the SDK available for this guide. See [Cloudflare’s Rust build guide](https://developers.cloudflare.com/workers/languages/rust/), [worker 0.8.7](https://docs.rs/crate/worker/0.8.7), [Serde](https://docs.rs/serde/1/) and [serde_json](https://docs.rs/serde_json/1/). The example uses Rust 2021 and an exact SDK version. Pin the resolved dependency graph in a real workspace. Keep host-only SQLite libraries, a load generator and any native async runtime out of the Worker binary.

## First working slice

Run these commands from `src.CubeBasin` with Node.js 26, Python 3.11 or later, Cargo and the `wasm32-unknown-unknown` standard library installed. Cargo must be able to resolve the sample dependencies. Use `rustup target add wasm32-unknown-unknown` if that target is missing.

```sh
node shop/run.mjs
python3 check_rust_guide.py
```

The checker extracts the manifest and Rust listing directly from this page into a temporary directory here. It compiles the planner, runs its tests, sends the printed shop questions through it, runs the emitted SQL against the same SQLite views and builds the release Wasm library. The native comparison exercises SQL and bindings. It cannot test Cloudflare networking, JavaScript number conversion, the deployed D1 client or production latency.

```toml
[package]
name = "cubebasin-guide"
version = "0.1.0"
edition = "2021"

[lib]
crate-type = ["cdylib", "rlib"]

[dependencies]
serde = { version = "1", features = ["derive"] }
serde_json = "1"

[target.'cfg(target_arch = "wasm32")'.dependencies]
worker = { version = "=0.8.7", features = ["d1"] }
```

For a local HTTP check install worker-build 0.8.7 and the matching wasm-bindgen CLI for your resolved dependencies. This run used wasm-bindgen 0.2.130 and Node.js 26. Run the following command from the same directory.

```sh
python3 check_rust_guide.py --worker
```

If stable Cargo rejects a nightly-only development backend, run `unset CARGO_PROFILE_DEV_CODEGEN_BACKEND` in the current terminal before the manual build. The checker removes this variable only in its own child processes. The standard Cargo registry and target configuration still apply.

The [checker](check_rust_guide.py) uses a release build with the optional optimization pass disabled for the emulator smoke test. The [runtime harness](check_rust_worker.mjs) creates disposable D1 bindings, loads the exact shop tables and views, sends the printed JSON over the local Worker interface and checks both allowed and unsupported requests. By default it installs Miniflare 4.20260730.0 through npm, including the required platform dependency. If that package is unavailable, set `MINIFLARE_MODULE` to an absolute path to an installed compatible Miniflare module. This run used Miniflare 5.20260926.1-alpha from the local Wrangler installation through its v4 options converter.

One negative test matters especially. The first local Wasm build using the SDK JSON helper accepted an unexpected filters field that the native decoder rejected. Reading bytes and using the same Serde decoder on both targets fixed the difference. The test now expects HTTP 400 for that request in both test stores. Do not drop a condition the client expects to restrict a report.

The listing handles exactly the five printed shop load requests. Rejecting another shape protects against silently dropping a filter or an order clause. The full planner in the next chapter generalizes this dispatcher. In a migration router send other authorized shapes to the existing implementation before invoking this subset. Never treat an authorization failure as a reason to retry with a less restrictive service.

The query cannot supply a store or a SQL identifier. For this isolated example the host sets one store per deployment through `DEMO_STORE`. An operator must keep the demo private. It has no end-user authentication. Replace the single-store resolver with verified membership and a bounded body reader before exposing a route. The output carries the data rows only. Additional client metadata and error envelopes must pass the parity tests before any replacement.

```rust
use serde::Deserialize;
use std::collections::BTreeMap;

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Load { query: Query }

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Query {
    measures: Vec<String>,
    #[serde(default)]
    dimensions: Vec<String>,
    #[serde(default)]
    order: BTreeMap<String, String>,
}

#[derive(Debug, PartialEq)]
pub enum Reject { Shape, Scope }

pub struct Plan<'a> {
    pub sql: &'static str,
    pub store: &'a str,
}

pub fn plan<'a>(load: &Load, store: &'a str) -> Result<Plan<'a>, Reject> {
    if !matches!(store, "north" | "south") { return Err(Reject::Scope); }
    let q = &load.query;
    let grouped = |name: &str| {
        q.dimensions == [name] && q.order.len() == 1 &&
        q.order.get(name).map(String::as_str) == Some("asc")
    };
    let total = q.dimensions.is_empty() && q.order.is_empty();
    let sales = q.measures == ["Sales.orders", "Sales.units", "Sales.netCents"];
    let sql = if sales && grouped("Sales.category") {
        r#"SELECT category AS "Sales.category", count(DISTINCT order_id) AS "Sales.orders",
           sum(qty) AS "Sales.units", sum(net_cents) AS "Sales.netCents"
           FROM sales_lines WHERE store=?1 GROUP BY category ORDER BY category"#
    } else if sales && total {
        r#"SELECT count(DISTINCT order_id) AS "Sales.orders", sum(qty) AS "Sales.units",
           sum(net_cents) AS "Sales.netCents" FROM sales_lines WHERE store=?1"#
    } else if q.measures == ["Checkout.attempts"] && grouped("Checkout.outcome") {
        r#"SELECT outcome AS "Checkout.outcome", count(attempt) AS "Checkout.attempts"
           FROM checkout WHERE store=?1 GROUP BY outcome ORDER BY outcome"#
    } else if q.measures == ["Delivery.orders", "Delivery.tickets",
                             "Delivery.affected", "Delivery.unresolved"] && total {
        r#"SELECT count(order_id) AS "Delivery.orders", sum(tickets) AS "Delivery.tickets",
           sum(affected) AS "Delivery.affected", sum(open_issue) AS "Delivery.unresolved"
           FROM success WHERE store=?1"#
    } else if q.measures == ["Repeat.buyers"] && grouped("Repeat.outcome") {
        r#"SELECT outcome AS "Repeat.outcome", count(customer) AS "Repeat.buyers"
           FROM repeat_buyers WHERE store=?1 GROUP BY outcome ORDER BY outcome"#
    } else { return Err(Reject::Shape); };
    Ok(Plan { sql, store })
}

#[cfg(target_arch = "wasm32")]
mod edge {
    use super::{plan, Load};
    use worker::{event, Context, Env, Method, Request, Response, Result};
    use worker::wasm_bindgen::JsValue;

    #[event(fetch)]
    pub async fn fetch(mut req: Request, env: Env, _: Context) -> Result<Response> {
        if req.path() != "/cubejs-api/v1/load" {
            return Response::error("Unknown route", 404);
        }
        if req.method() != Method::Post {
            return Response::error("POST required", 405);
        }
        let store = env.var("DEMO_STORE")?.to_string();
        let body = req.bytes().await?;
        let Ok(load) = serde_json::from_slice::<Load>(&body) else {
            return Response::error("Invalid load", 400);
        };
        let Ok(p) = plan(&load, &store) else {
            return Response::error("Unsupported scope or query", 400);
        };
        let result = env.d1("DB")?.prepare(p.sql)
            .bind(&[JsValue::from_str(p.store)])?.all().await?;
        let data = result.results::<serde_json::Value>()?;
        Response::from_json(&serde_json::json!({ "data": data }))
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn reject_unhandled_fields() {
        let raw = r#"{"query":{"measures":[],"filters":[]}}"#;
        assert!(serde_json::from_str::<Load>(raw).is_err());
    }
    #[test]
    fn fail_closed() {
        let load: Load = serde_json::from_str(r#"{"query":{"measures":["X"]}}"#).unwrap();
        assert_eq!(plan(&load, "").err(), Some(Reject::Scope));
        assert_eq!(plan(&load, "north").err(), Some(Reject::Shape));
    }
}
```

## Run the example as a private development Worker

To keep a development instance after the checker exits, copy the manifest and Rust block into `Cargo.toml` and `src/lib.rs` in a scratch crate. The transient test driver is unnecessary for this step. Use the same project tools as the smoke check. The following is an illustrative Wrangler configuration for local development with a synthetic database identifier. The tested harness creates equivalent resources directly through Miniflare. No real account identifier belongs in the fixture.

```json
{
  "name": "cubebasin-guide",
  "main": "build/index.js",
  "compatibility_date": "2026-06-01",
  "build": { "command": "worker-build --release" },
  "vars": { "DEMO_STORE": "north" },
  "d1_databases": [
    { "binding": "DB", "database_name": "shop-demo", "database_id": "00000000-0000-0000-0000-000000000001" }
  ]
}
```

Save that as `wrangler.jsonc`. From the scratch crate set `GUIDE` to the absolute path of this library. Run the SQL files once against a new local database. The second script depends on the first. The development server is a separate walkthrough from the automated runtime check.

```sh
GUIDE=/Users/darkvoid/Dev/explorations/src.CubeBasin
wrangler d1 execute shop-demo --local --file "$GUIDE/shop/fixture.sql"
wrangler d1 execute shop-demo --local --file "$GUIDE/shop/reports.sql"
wrangler dev --local --port 8787
```

In a second terminal, request the store total. The order of the three requested measures is significant in this tiny dispatcher.

```sh
curl -i http://localhost:8787/cubejs-api/v1/load -H 'Content-Type: application/json' -d '{"query":{"measures":["Sales.orders","Sales.units","Sales.netCents"]}}'
```

With Wrangler 4.144.0 on an available local port, this request returned HTTP 200 with the following body. Use the same port in the server and client commands.

```json
{"data":[{"Sales.netCents":11500,"Sales.orders":5,"Sales.units":7}]}
```

Expect five orders, seven units and 11500 net cents. If you receive HTML, check which application owns the local port. If a view is missing, check that both SQL files ran against the same local D1 state. If you change the server variable to South and restart, expect one order, one unit and 99999 net cents. A header change alone should have no effect.

## What the types buy you

The plan owns no request strings. SQL comes from the binary, and the scope borrows a server-owned string until the D1 bind copies it. The compiler will reject a plan that outlives that string. The plan contains no mutable connection and holds no lock across an await. The example uses a map only for one sort field. A general planner must preserve the caller’s sort precedence and reject duplicate keys during decoding. Alphabetical order changes multi-column results.

```mermaid
flowchart TD
 A[Decode exact envelope] --> B[Resolve allowed scope]
 B --> C{Recognized report shape?}
 C -->|Yes| D[Static statement plus bound store]
 C -->|No| E[Reject unsupported query]
 D --> F[D1 aggregate]
 F --> G[Rows with original dotted aliases]
```

This diagram describes the planner after the demo host reads its configuration. A production gateway authenticates before processing costly input. A first release can use these reports as a small migration unit while the original compiler continues to handle exploration. Retire each compatibility route only after its own acceptance tests pass.

[Next — Plan the complete semantic layer](markdown/23-rust-model.md)
