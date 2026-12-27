# databend-meta-version

Version information for databend-meta

Source `databend-meta/crates/common/version/Cargo.toml:1`. This page covers `crates/common/version` at `84ad247d07af`.

## Where the code lives

`crates/common/version/src/lib.rs`, `crates/common/version/src/version.rs`, `crates/common/version/src/grpc_feat.rs`, `crates/common/version/src/grpc_spec.rs`, `crates/common/version/src/raft_feat.rs`, `crates/common/version/src/raft_spec.rs`.

Selected declarations and module names in source order include `self`, `changelog`, `version_str`, `version`, `spec`, `raft_spec`, `Version`, `GrpcFeature`, `GrpcSpec`, `RaftFeature`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["crates/common/version"] --> N2["Cargo.toml"] --> N3["databend-meta-version"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-meta-client`, `databend-meta`, `databend-meta-compat-v1-2-873`.

Declared dependencies include `semver`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-client"] --> N1["databend-meta-version"] --> N2["semver"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dependencies` · `crates/common/version`
- [databend-meta / databend-meta-client](05-databend-meta-client.md) · `dev-dependencies` · `crates/common/version`
- [databend-meta / databend-meta](21-databend-meta.md) · `dependencies` · `crates/common/version`
- [databend-meta / databend-meta](21-databend-meta.md) · `dev-dependencies` · `crates/common/version`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 10. The following files have the most matches. Counts include fields and test helpers.

- `crates/common/version/src/grpc_feat.rs` · 39 matches
- `crates/common/version/src/feature_span.rs` · 30 matches
- `crates/common/version/src/version.rs` · 20 matches
- `crates/common/version/src/lib.rs` · 20 matches

## Read the implementation

Source `databend-meta/crates/common/version/src/lib.rs:34`

```rs
mod feature_span;
mod grpc_changelog;
mod grpc_feat;
mod grpc_spec;
```

Source `databend-meta/crates/common/version/src/lib.rs:38`

```rs
mod raft_feat;
mod raft_spec;
mod version;
```

Source `databend-meta/crates/common/version/src/lib.rs:42`

```rs
pub use self::feature_span::FeatureSet;
pub use self::feature_span::FeatureSpan;
pub use self::feature_span::FeatureSpec;
pub use self::grpc_changelog::GrpcVersionCompat;
```

## Verification

Start with `crates/common/version/src/grpc_spec.rs`, `crates/common/version/src/raft_spec.rs`.

**Change impact.** Check the contract in `databend-meta-client` when changing `databend-meta-version`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](14-databend-meta-base.md)
