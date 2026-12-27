# log-fjall

An example fjall-backed log storage for `openraft`.

Source `openraft/examples/log-fjall/Cargo.toml:1`. This page covers `examples/log-fjall` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/log-fjall"] --> N2["Cargo.toml"] --> N3["log-fjall"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Declared dependencies include `openraft`, `fjall`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["log-fjall"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-memstore](46-openraft-memstore.md) · `dev-dependencies` · `../../stores/memstore`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`

### Manifests that reference this package

- [openraft / sm-fjall](40-sm-fjall.md) · `dev-dependencies` · `../log-fjall`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `examples/log-fjall/src/lib.rs` · 26 matches
- `examples/log-fjall/src/test.rs` · 7 matches

## Read the implementation

Source `openraft/examples/log-fjall/Cargo.toml:1`

```toml
[package]
name = "log-fjall"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/log-fjall/Cargo.toml:12`

```toml
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/log-fjall/Cargo.toml:23`

```toml

[dev-dependencies]
openraft = { path = "../../openraft", version = "0.10.2", default-features = false, features = ["proptest"] }
openraft-memstore = { path = "../../stores/memstore", version = "0.10.2" }
```

## Verification

**Integration check.** Resolve `openraft` in the environment that builds `log-fjall`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](24-log-mem.md)
