# stripe-worker

Cloudflare Worker mounting stripe-connectrpc (typed Connect RPCs over the worker::Fetch Stripe transport).

Source `stripe-connectrpc/service/worker/Cargo.toml:1`. This page covers `service/worker` at `92fa90616b26`.

## Where the code lives

`service/worker/src/lib.rs`, `service/worker/src/webhook.rs`, `service/worker/src/dispatcher.rs`, `service/worker/src/sigma_store.rs`.

Selected declarations and module names in source order include `handle`, `Dispatcher`, `DoStore`.


```mermaid
flowchart TD
    N0["stripe-connectrpc source tree"] --> N1["service/worker"] --> N2["Cargo.toml"] --> N3["stripe-worker"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `stripe-connectrpc`.

Declared dependencies include `stripe-connectrpc`, `worker`, `worker-macros`, `connectrpc`, `http`, `http-body-util`, `bytes`, `tower`, `getrandom`, `js-sys`, `wasm-bindgen`, `serde`, `serde_json`, `console_error_panic_hook`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["stripe-worker"] --> N1["stripe-connectrpc"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [stripe-connectrpc / stripe-connectrpc](06-stripe-connectrpc.md) · `dependencies` · `../crates/connectrpc`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `service/worker/src/dispatcher.rs` · 28 matches
- `service/worker/src/sigma_store.rs` · 7 matches
- `service/worker/src/lib.rs` · 6 matches
- `service/worker/src/webhook.rs` · 1 matches

## Read the implementation

Source `stripe-connectrpc/service/worker/src/lib.rs:6`

```rs
use std::sync::Arc;

use connectrpc::{ConnectRpcBody, ConnectRpcService, Router as RpcRouter};
use http_body_util::Full;
```

Source `stripe-connectrpc/service/worker/src/webhook.rs:3`

```rs
use stripe_webhook::Webhook;
use worker::*;

pub async fn handle(mut req: Request, ctx: RouteContext<()>) -> Result<Response> {
```

Source `stripe-connectrpc/service/worker/src/dispatcher.rs:16`

```rs
use std::time::Duration;

use serde::Deserialize;
use stripe_connectrpc::mirror::{self, SqlExec, SqlValue};
```

## Verification

**Integration check.** Resolve `stripe-connectrpc` in the environment that builds `stripe-worker`. Record the version before comparing results across deployments.

## Continue

[stripe-connectrpc](00-overview.md) · [Local index](README.md) · [Next chapter](06-stripe-connectrpc.md)
