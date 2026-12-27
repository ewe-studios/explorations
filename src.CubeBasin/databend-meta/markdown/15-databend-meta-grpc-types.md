# databend-meta-grpc-types

The JSON of MetaService on the server, and the conversions of its protobuf messages to and from the in-memory types

Source `databend-meta/crates/server/grpc-types/Cargo.toml:1`. This page covers `crates/server/grpc-types` at `84ad247d07af`.

## Where the code lives

`crates/server/grpc-types/src/lib.rs`, `crates/server/grpc-types/src/seq_v.rs`, `crates/server/grpc-types/src/change.rs`, `crates/server/grpc-types/src/kv_meta.rs`, `crates/server/grpc-types/src/request.rs`, `crates/server/grpc-types/src/match_seq.rs`.

Selected declarations and module names in source order include `change`, `kv_meta`, `kv_transaction`, `match_seq`, `meta_spec`, `request`, `seq_v`, `txn_reply`, `txn_request`, `upsert_kv`, `SeqV`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/server/grpc-types"] --> N2["Cargo.toml"] --> N3["databend-meta-grpc-types"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-meta-proto`, `databend-meta-types`.

Other manifests here that declare this name include `databend-meta`.

Declared dependencies include `databend-meta-proto`, `databend-meta-types`, `log`, `serde`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta"] --> N1["databend-meta-grpc-types"] --> N2["databend-meta-proto"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dev-dependencies` · `crates/client/client`
- [databend-meta / databend-meta-proto](10-databend-meta-proto.md) · `dependencies` · `crates/common/proto`
- [databend-meta / databend-meta-raft-types](20-databend-meta-raft-types.md) · `dev-dependencies` · `crates/server/raft-types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dependencies` · `crates/server/types`
- [databend-meta / databend-meta-types](28-databend-meta-types.md) · `dev-dependencies` · `crates/server/types`

### Manifests that reference this package

- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/server/grpc-types`

## Source coverage

This directory contains 15 tracked paths outside nested package directories. The index found declarations in 14. The following files have the most matches. Counts include fields and test helpers.

- `crates/server/grpc-types/src/upsert_kv.rs` · 13 matches
- `crates/server/grpc-types/src/txn_reply/tests.rs` · 12 matches
- `crates/server/grpc-types/src/request.rs` · 12 matches
- `crates/server/grpc-types/src/lib.rs` · 11 matches

## Read the implementation

Source `databend-meta/crates/server/grpc-types/src/lib.rs:37`

```rs
mod change;
mod kv_meta;
mod kv_transaction;
mod match_seq;
```

Source `databend-meta/crates/server/grpc-types/src/seq_v.rs:15`

```rs
use crate::KVMeta;

/// A record with its seq, as the `KvApi` reply carries it.
/// Copies the serde shape of `databend_meta_types::SeqV`.
```

Source `databend-meta/crates/server/grpc-types/src/lib.rs:41`

```rs
mod meta_spec;
mod request;
mod seq_v;
mod txn_reply;
```

## Verification

Start with `crates/server/grpc-types/src/meta_spec.rs`, `crates/server/grpc-types/src/same_encoding_test.rs`.

**Change impact.** Check the contract in `databend-meta` when changing `databend-meta-grpc-types`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](16-databend-meta-leveled-store.md)
