# stripe-native

Native host for stripe-connectrpc — hyper + ureq JWKS fetch, behind the shared Rauthy-OIDC → Cedar guard. Same service + guard as the CF worker.

Source `stripe-connectrpc/service/native/Cargo.toml:1`. This page covers `service/native` at `92fa90616b26`.

## Where the code lives

`service/native/src/main.rs`, `service/native/src/sigma.rs`.

Selected declarations and module names in source order include `Sqlite`, `SqliteStore`, `query_cli`, `backfill`.


```mermaid
flowchart TD
    N0["stripe-connectrpc source tree"] --> N1["service/native"] --> N2["Cargo.toml"] --> N3["stripe-native"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `stripe-connectrpc`.

Declared dependencies include `stripe-connectrpc`, `connectrpc`, `hyper`, `hyper-util`, `ureq`, `rusqlite`, `serde_json`, `tokio`, `tower`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["stripe-native"] --> N1["stripe-connectrpc"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [stripe-connectrpc / stripe-connectrpc](06-stripe-connectrpc.md) · `dependencies` · `../crates/connectrpc`

## Source coverage

This directory contains 3 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `service/native/src/sigma.rs` · 11 matches
- `service/native/src/main.rs` · 4 matches

## Read the implementation

Source `stripe-connectrpc/service/native/src/main.rs:9`

```rs
use std::sync::Arc;

use connectrpc::{ConnectRpcService, Router as RpcRouter};
use hyper::server::conn::http1;
```

Source `stripe-connectrpc/service/native/src/sigma.rs:7`

```rs
use std::sync::Mutex;

use rusqlite::{Connection, ToSql};
use stripe_connectrpc::mirror::{self, SqlExec, SqlValue};
```

Source `stripe-connectrpc/service/native/src/main.rs:13`

```rs
use hyper_util::rt::TokioIo;
use hyper_util::service::TowerToHyperService;
use stripe_connectrpc::{
    guard, BillingServer, BillingServiceExt, CatalogServer, CatalogServiceExt, CheckoutServer,
```

## Verification

**Integration check.** Resolve `stripe-connectrpc` in the environment that builds `stripe-native`. Record the version before comparing results across deployments.

## Continue

[stripe-connectrpc](00-overview.md) · [Local index](README.md) · [Next chapter](04-stripe-connectrpc-web.md)
