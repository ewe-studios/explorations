# openraft-memstore-custom-node-id

Reproducer for issue #1659: storage test suite must not depend on NodeId Display format.

Source `openraft/stores/memstore-custom-node-id/Cargo.toml:1`. This page covers `stores/memstore-custom-node-id` at `a327dcadfdf6`.

## Where the code lives

`stores/memstore-custom-node-id/src/lib.rs`, `stores/memstore-custom-node-id/src/test.rs`.

Selected declarations and module names in source order include `NodeId`, `AppReq`, `MemStateMachine`, `MemLogStore`, `new_mem_store`, `test_mem_store`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["stores/memstore-custom-node-id"] --> N2["Cargo.toml"] --> N3["openraft-memstore-custom-node-id"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Declared dependencies include `openraft`, `futures`, `serde`, `serde_json`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-memstore-custom-node-id"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `stores/memstore-custom-node-id/src/lib.rs` · 42 matches
- `stores/memstore-custom-node-id/src/test.rs` · 5 matches

## Read the implementation

Source `openraft/stores/memstore-custom-node-id/src/lib.rs:3`

```rs
mod test;

use std::collections::BTreeMap;
use std::fmt::Debug;
```

Source `openraft/stores/memstore-custom-node-id/src/lib.rs:7`

```rs
use std::io;
use std::io::Cursor;
use std::ops::RangeBounds;
use std::sync::Arc;
```

Source `openraft/stores/memstore-custom-node-id/src/lib.rs:12`

```rs
use futures::Stream;
use openraft::EntryPayload;
use openraft::OptionalSend;
use openraft::Vote;
```

## Verification

**Integration check.** Resolve `openraft` in the environment that builds `openraft-memstore-custom-node-id`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](46-openraft-memstore.md)
