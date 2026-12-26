# stripe-connectrpc

Reusable ConnectRPC facade over async-stripe. Runs on Cloudflare Workers (feature `worker`) and native tokio/hyper (feature `native`) — same proto + handlers, transport swapped at the edge. Mirrors google_maps feat/cloudflare-workers.

Source `stripe-connectrpc/service/crates/connectrpc/Cargo.toml:1`. This page covers `service/crates/connectrpc` at `92fa90616b26`.

## Where the code lives

`service/crates/connectrpc/src/lib.rs`, `service/crates/connectrpc/src/server.rs`, `service/crates/connectrpc/build.rs`, `service/crates/connectrpc/src/guard.rs`, `service/crates/connectrpc/src/sigma.rs`, `service/crates/connectrpc/src/client.rs`.

Selected declarations and module names in source order include `proto`, `client`, `mirror`, `sigma`, `server`, `catalog`, `billing`, `webhook`, `guard`, `CheckoutServer`.


```mermaid
flowchart TD
    N0["stripe-connectrpc source tree"] --> N1["service/crates/connectrpc"] --> N2["Cargo.toml"] --> N3["stripe-connectrpc"]
```

## Dependency boundary

Other manifests here that declare this name include `stripe-native`, `stripe-worker`.

Declared dependencies include `connectrpc`, `buffa`, `http-body`, `connectrpc-guard`, `async-stripe-types`, `async-stripe-shared`, `async-stripe-client-core`, `async-stripe-checkout`, `async-stripe-product`, `bytes`, `serde`, `serde_json`, `http`, `http-body-util`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["stripe-native"] --> N1["stripe-connectrpc"] --> N2["connectrpc"]
```

## Read the implementation

Source `stripe-connectrpc/service/crates/connectrpc/src/lib.rs:8`

```rs
pub mod proto {
    connectrpc::include_generated!();
}
```

Source `stripe-connectrpc/service/crates/connectrpc/src/lib.rs:13`

```rs
pub use proto::stripe::v1::{
    BillingServiceClient, CancelSubscriptionRequest, CancelSubscriptionResponse,
    CatalogServiceClient, CheckoutServiceClient, CreateBillingPortalRequest,
    CreateBillingPortalResponse, CreateCheckoutSessionRequest, CreateCheckoutSessionResponse,
```

Source `stripe-connectrpc/service/crates/connectrpc/src/lib.rs:24`

```rs
pub use proto::stripe::v1::{
    GetSyncStatusRequest, GetSyncStatusResponse, ListTablesRequest, ListTablesResponse, Row,
    RunQueryRequest, RunQueryResponse, SigmaServiceClient, Table, TableStatus,
};
```

## Verification

**Change impact.** Check the contract in `stripe-native` when changing `stripe-connectrpc`. A package test can pass while its caller still expects the earlier interface.

## Continue

[stripe-connectrpc](00-overview.md) · [Local index](README.md) · [Next chapter](02-service.md)
