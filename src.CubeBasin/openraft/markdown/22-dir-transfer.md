# dir-transfer

Transfer a flat directory of immutable files as an ordered stream of frames.

Source `openraft/examples/dir-transfer/Cargo.toml:1`. This page covers `examples/dir-transfer` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/dir-transfer"] --> N2["Cargo.toml"] --> N3["dir-transfer"]
```

## Dependency boundary

Other manifests here that declare this name include `raft-kv-rocksdb`, `openraft-jepsen-app`.

Declared dependencies include `crc`, `serde`, `serde_bytes`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-rocksdb"] --> N1["dir-transfer"] --> N2["crc"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [openraft / openraft-jepsen-app](44-openraft-jepsen-app.md) · `dependencies` · `../../examples/dir-transfer`
- [openraft / raft-kv-rocksdb](39-raft-kv-rocksdb.md) · `dependencies` · `../dir-transfer`
- [openraft / sm-rocks](42-sm-rocks.md) · `dev-dependencies` · `../dir-transfer`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `examples/dir-transfer/src/writer/writer_test.rs` · 29 matches
- `examples/dir-transfer/src/writer.rs` · 27 matches
- `examples/dir-transfer/src/frame_producer.rs` · 24 matches
- `examples/dir-transfer/src/frame.rs` · 21 matches

## Read the implementation

Source `openraft/examples/dir-transfer/Cargo.toml:1`

```toml
[package]
name = "dir-transfer"
description = "Transfer a flat directory of immutable files as an ordered stream of frames."
readme = "README.md"
```

Source `openraft/examples/dir-transfer/Cargo.toml:10`

```toml
]
categories = ["algorithms", "asynchronous", "data-structures"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"
```

Source `openraft/examples/dir-transfer/Cargo.toml:19`

```toml
tokio       = { version = "1.0", features = ["fs", "io-util"] }

[dev-dependencies]
rmp-serde = { version = "1.3.0" }
```

## Verification

Start with `examples/dir-transfer/src/writer/writer_test.rs`, `examples/dir-transfer/tests/relative_source.rs`, `examples/dir-transfer/tests/relative_target.rs`.

**Change impact.** Check the contract in `raft-kv-rocksdb` when changing `dir-transfer`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](23-log-fjall.md)
