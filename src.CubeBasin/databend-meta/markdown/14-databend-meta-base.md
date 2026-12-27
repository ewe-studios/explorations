# databend-meta-base

Foundational types with minimal dependencies for the databend-meta service.

Source `databend-meta/crates/server/base/Cargo.toml:1`. This page covers `crates/server/base` at `84ad247d07af`.

## Where the code lives

`crates/server/base/src/lib.rs`, `crates/server/base/src/node.rs`, `crates/server/base/src/time.rs`, `crates/server/base/src/with.rs`, `crates/server/base/src/change.rs`, `crates/server/base/src/cascade.rs`.

Selected declarations and module names in source order include `cascade`, `flexible_timestamp`, `node`, `normalize_meta`, `time`, `change`, `endpoint`, `invalid_reply`, `meta_spec`, `operation`, `seq_num`, `upsert_kv`, `with`, `Node`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/base"] --> N2["Cargo.toml"] --> N3["databend-meta-base"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-meta`, `databend-meta-types`.

Declared dependencies include `anyerror`, `deepsize`, `derive_more`, `display-more`, `map-api`, `seq-marked`, `serde`, `state-machine-api`, `thiserror`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-base"] --> N2["anyerror"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/base`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/base`

## Source coverage

This directory contains 15 tracked paths outside nested package directories. The index found declarations in 14. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/base/src/time.rs` · 26 matches
- `crates/server/base/src/change.rs` · 19 matches
- `crates/server/base/src/normalize_meta.rs` · 15 matches
- `crates/server/base/src/upsert_kv.rs` · 14 matches

## Read the implementation

Source `databend-meta/crates/server/base/src/lib.rs:20`

```rs
pub mod cascade;
mod change;
mod endpoint;
pub mod flexible_timestamp;
```

Source `databend-meta/crates/server/base/src/node.rs:15`

```rs
use std::fmt;

use serde::Deserialize;
use serde::Serialize;
```

Source `databend-meta/crates/server/base/src/lib.rs:24`

```rs
mod invalid_reply;
mod meta_spec;
mod operation;
mod seq_num;
```

## Verification

Start with `crates/server/base/src/meta_spec.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-base`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](15-databend-meta-grpc-types.md)
