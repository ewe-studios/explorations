# sm-fjall

An example fjall-backed state machine for `openraft`.

Source `openraft/examples/sm-fjall/Cargo.toml:1`. This page covers `examples/sm-fjall` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/sm-fjall"] --> N2["Cargo.toml"] --> N3["sm-fjall"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `types-kv`.

Declared dependencies include `openraft`, `types-kv`, `fjall`, `futures`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["sm-fjall"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / log-fjall](23-log-fjall.md) · `dev-dependencies` · `../log-fjall`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `examples/sm-fjall/src/state_machine.rs` · 30 matches
- `examples/sm-fjall/src/state_machine/application_test.rs` · 14 matches
- `examples/sm-fjall/src/state_machine/state_machine_test.rs` · 9 matches
- `examples/sm-fjall/src/snapshot_builder.rs` · 6 matches

## Read the implementation

Source `openraft/examples/sm-fjall/Cargo.toml:1`

```toml
[package]
name = "sm-fjall"
description = "An example fjall-backed state machine for `openraft`."
readme = "README.md"
```

Source `openraft/examples/sm-fjall/Cargo.toml:12`

```toml
keywords = ["raft", "consensus"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/sm-fjall/Cargo.toml:23`

```toml
serde_json = { version = "1.0.57" }
tracing    = { version = "0.1.40" }

[dev-dependencies]
```

## Verification

Start with `examples/sm-fjall/src/state_machine/application_test.rs`, `examples/sm-fjall/src/state_machine/state_machine_test.rs`.

**Integration check.** Resolve `openraft` in the environment that builds `sm-fjall`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](41-sm-mem.md)
