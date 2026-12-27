# databend-meta-admin

Admin HTTP API service for databend-meta

Source `databend/src/meta/admin/Cargo.toml:1`. This page covers `src/meta/admin` at `7b08e8480d1c`.

## Where the code lives

`src/meta/admin/src/lib.rs`, `src/meta/admin/src/auth.rs`, `src/meta/admin/src/http_service.rs`, `src/meta/admin/src/http_service_config.rs`, `src/meta/admin/src/v1/mod.rs`, `src/meta/admin/src/v1/ctrl.rs`.

Selected declarations and module names in source order include `v1`, `auth`, `http_service`, `http_service_config`, `describe_admin_auth`, `HttpService`, `HttpServiceConfig`, `cluster_state`, `config`, `ctrl`, `features`, `metrics`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/admin"] --> N2["Cargo.toml"] --> N3["databend-meta-admin"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-http`.

Other manifests here that declare this name include `databend-meta-binaries`, `databend-common-meta-control`.

Declared dependencies include `databend-base`, `databend-common-http`, `databend-meta`, `anyerror`, `async-trait`, `futures`, `http`, `log`, `poem`, `serde`, `serde_urlencoded`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-binaries"] --> N1["databend-meta-admin"] --> N2["databend-base"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-http](22-databend-common-http.md) · `dependencies` · `src/common/http`
- [databend / databend-common-version](31-databend-common-version.md) · `dev-dependencies` · `src/common/version`
- [databend / databend-meta-runtime](43-databend-meta-runtime.md) · `dev-dependencies` · `src/meta/runtime`

### Manifests that reference this package

- [databend / databend-common-meta-control](38-databend-common-meta-control.md) · `dependencies` · `src/meta/admin`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/admin`

## Source coverage

This directory contains 20 tracked paths outside nested package directories. The index found declarations in 19. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/admin/src/auth.rs` · 17 matches
- `src/meta/admin/src/http_service.rs` · 16 matches
- `src/meta/admin/tests/it/auth.rs` · 11 matches
- `src/meta/admin/src/v1/features.rs` · 10 matches

## Read the implementation

Source `databend/src/meta/admin/src/lib.rs:15`

```rs
mod auth;
mod http_service;
mod http_service_config;
pub mod v1;
```

Source `databend/src/meta/admin/src/auth.rs:21`

```rs
use std::net::SocketAddr;

use databend_meta::admin_auth::AdminAuthDecision;
use databend_meta::admin_auth::AdminTokenChecker;
```

Source `databend/src/meta/admin/src/http_service.rs:15`

```rs
use std::net::SocketAddr;
use std::sync::Arc;

use anyerror::AnyError;
```

## Verification

Start with `src/meta/admin/tests/it/auth.rs`, `src/meta/admin/tests/it/config.rs`, `src/meta/admin/tests/it/features.rs`, `src/meta/admin/tests/it/http_service.rs`.

**Change impact.** Check the contract in `databend-meta-binaries` when changing `databend-meta-admin`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](33-databend-common-meta-api.md)
