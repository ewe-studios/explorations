# openraft-golden-gen

Writes the serialized bytes of persisted types with released Openraft crates

Source `openraft/tests/golden/gen/Cargo.toml:1`. This page covers `tests/golden/gen` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["tests/golden/gen"] --> N2["Cargo.toml"] --> N3["openraft-golden-gen"]
```

## Dependency boundary

Declared dependencies include `bincode`, `maplit`, `openraft-v0-9-26`, `openraft-v0-10-2`, `serde`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-golden-gen"] --> N1["bincode"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `tests/golden/gen/src/v0_10_2.rs` · 5 matches
- `tests/golden/gen/src/v0_9_26.rs` · 4 matches
- `tests/golden/gen/src/main.rs` · 4 matches

## Read the implementation

Source `openraft/tests/golden/gen/Cargo.toml:1`

```toml
[package]
name = "openraft-golden-gen"
description = "Writes the serialized bytes of persisted types with released Openraft crates"
version = "0.0.0"
```

Source `openraft/tests/golden/gen/Cargo.toml:6`

```toml
publish = false

# Its own workspace: it depends on released versions of `openraft`, not on the path crates.
[workspace]
```

Source `openraft/tests/golden/gen/Cargo.toml:12`

```toml
bincode = "1"
maplit = "1"
openraft-v0-9-26 = { package = "openraft", version = "=0.9.26", features = ["serde"] }
openraft-v0-10-2 = { package = "openraft", version = "=0.10.2", features = ["serde", "type-alias"] }
```

## Verification

Start with `tests/golden/gen/Cargo.toml`, `tests/golden/gen/src/main.rs`, `tests/golden/gen/src/v0_10_2.rs`, `tests/golden/gen/src/v0_9_26.rs`.

**Integration check.** Resolve `bincode` in the environment that builds `openraft-golden-gen`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
