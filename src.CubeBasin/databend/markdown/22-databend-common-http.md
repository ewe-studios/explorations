# databend-common-http

TLS for poem HTTP servers, backed by rustls + ring.

Source `databend/src/common/http/Cargo.toml:1`. This page covers `src/common/http` at `7b08e8480d1c`.

## Where the code lives

`src/common/http/src/lib.rs`, `src/common/http/src/tls.rs`, `src/common/http/src/errors.rs`, `src/common/http/src/health.rs`, `src/common/http/src/http_shutdown_handlers.rs`, `src/common/http/src/debug/mod.rs`.

Selected declarations and module names in source order include `debug`, `errors`, `health`, `http_shutdown_handlers`, `tls`, `TlsConfig`, `HttpError`, `HealthCheckResponse`, `HealthCheckStatus`, `health_handler`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/http"] --> N2["Cargo.toml"] --> N3["databend-common-http"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`.

Other manifests here that declare this name include `databend-meta-admin`, `databend-query`.

Declared dependencies include `anyerror`, `databend-common-base`, `databend-common-exception`, `futures`, `http`, `log`, `poem`, `rustls`, `serde`, `tempfile`, `thiserror`, `tokio`, `tokio-rustls`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-admin"] --> N1["databend-common-http"] --> N2["anyerror"]
```

## Read the implementation

Source `databend/src/common/http/src/lib.rs:17`

```rs
mod debug;
mod errors;
mod health;
mod http_shutdown_handlers;
```

Source `databend/src/common/http/src/tls.rs:21`

```rs
use std::io;
use std::pin::Pin;
use std::sync::Arc;
use std::task::Context;
```

Source `databend/src/common/http/src/errors.rs:15`

```rs
use anyerror::AnyError;

#[derive(Debug, Clone, thiserror::Error)]
pub enum HttpError {
```

## Verification

Start with `src/common/http/tests/it/health.rs`, `src/common/http/tests/it/main.rs`.

**Change impact.** Check the contract in `databend-meta-admin` when changing `databend-common-http`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](23-databend-common-io.md)
