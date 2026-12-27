# tests

openraft integration tests. To prevent memstore from enabling `serde` feature

Source `openraft/tests/Cargo.toml:1`. This page covers `tests` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["tests"] --> N2["Cargo.toml"] --> N3["tests"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft-rt-sim`, `openraft`, `openraft-memstore`, `openraft-legacy`.

Declared dependencies include `openraft-rt-sim`, `openraft`, `openraft-memstore`, `openraft-legacy`, `anyhow`, `derive_more`, `futures`, `lazy_static`, `rand`, `serde`, `tracing`, `tracing-appender`, `tracing-subscriber`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["tests"] --> N1["openraft-rt-sim"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-legacy](03-openraft-legacy.md) · `dependencies` · `../legacy`
- [openraft / openraft-membership](05-openraft-membership.md) · `dev-dependencies` · `../membership`
- [openraft / openraft-memstore](46-openraft-memstore.md) · `dependencies` · `../stores/memstore`
- [openraft / openraft-rt-sim](11-openraft-rt-sim.md) · `dependencies` · `../rt-sim`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../openraft`

## Source coverage

This directory contains 253 tracked paths outside nested package directories. The index found declarations in 218. The following files have the most matches. Counts include fields and test helpers.

- `tests/tests/fixtures/mod.rs` · 119 matches
- `tests/tests/membership/t23_custom_payload.rs` · 87 matches
- `tests/tests/fixtures/held_flush_log_store.rs` · 33 matches
- `tests/tests/metrics/t10_metrics_recorder.rs` · 32 matches

## Read the implementation

Source `openraft/tests/Cargo.toml:1`

```toml
# These tests depend on `memstore`, while `memstore` enables `serde` feature of `openraft`.
# This make it impossible to test openraft with `serde` feature off.

[package]
```

Source `openraft/tests/Cargo.toml:19`

```toml
[dependencies]
# Only enables `sim-log`: with `OPENRAFT_SIM_LOG=<file>`, a test on rt-sim writes a reproducible log.
openraft-rt-sim    = { path = "../rt-sim", features = ["sim-log"], optional = true }
openraft           = { path = "../openraft", version = "0.10.2", features = ["type-alias"] }
```

Source `openraft/tests/Cargo.toml:37`

```toml
openraft-membership = { path = "../membership", version = "0.10.2" }

anyerror           = { workspace = true }
bincode            = { workspace = true }
```

## Verification

Start with `tests/Cargo.toml`, `tests/golden/README.md`, `tests/golden/v0.10.2/entry_blank.bincode`, `tests/golden/v0.10.2/entry_blank.json`.

**Integration check.** Resolve `openraft-rt-sim` in the environment that builds `tests`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](16-bench-compio-idle-spin.md)
