# openraft-jepsen-app

Exposes a test application for Jepsen consistency checks.

Source `openraft/jepsen/openraft-test-app/Cargo.toml:1`. This page covers `jepsen/openraft-test-app` at `a327dcadfdf6`.

## Where the code lives

`jepsen/openraft-test-app/src/app.rs`, `jepsen/openraft-test-app/src/lib.rs`, `jepsen/openraft-test-app/src/bin/main.rs`, `jepsen/openraft-test-app/src/http_api.rs`, `jepsen/openraft-test-app/src/read_error.rs`.

Selected declarations and module names in source order include `App`, `app`, `http_api`, `read_error`, `network`, `NodeId`, `SnapshotData`, `LogStore`, `StateMachineStore`, `Raft`, `Opt`, `typ`, `start_raft_node`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["jepsen/openraft-test-app"] --> N2["Cargo.toml"] --> N3["openraft-jepsen-app"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `app-http`, `dir-transfer`, `log-rocks`, `network-v2-http`, `openraft`, `sm-rocks`, `types-kv`.

Declared dependencies include `app-http`, `dir-transfer`, `log-rocks`, `network-v2-http`, `openraft`, `sm-rocks`, `types-kv`, `bytes`, `clap`, `futures`, `http-body-util`, `hyper`, `hyper-util`, `reqwest`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["openraft-jepsen-app"] --> N1["app-http"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / app-http](21-app-http.md) · `dependencies` · `../../examples/app-http`
- [openraft / dir-transfer](22-dir-transfer.md) · `dependencies` · `../../examples/dir-transfer`
- [openraft / log-rocks](25-log-rocks.md) · `dependencies` · `../../examples/log-rocks`
- [openraft / network-v2-http](29-network-v2-http.md) · `dependencies` · `../../examples/network-v2-http`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / sm-rocks](42-sm-rocks.md) · `dependencies` · `../../examples/sm-rocks`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../../examples/types-kv`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `jepsen/openraft-test-app/src/lib.rs` · 24 matches
- `jepsen/openraft-test-app/src/http_api.rs` · 12 matches
- `jepsen/openraft-test-app/src/read_error.rs` · 5 matches
- `jepsen/openraft-test-app/src/bin/main.rs` · 3 matches

## Read the implementation

Source `openraft/jepsen/openraft-test-app/src/lib.rs:4`

```rs
use std::num::NonZeroU64;
use std::path::PathBuf;
use std::sync::Arc;
```

Source `openraft/jepsen/openraft-test-app/src/lib.rs:8`

```rs
use clap::Parser;
use openraft::Config;
use openraft::NodeInfo as Node;
use openraft::SnapshotPolicy;
```

Source `openraft/jepsen/openraft-test-app/src/lib.rs:12`

```rs
use openraft::StepDownPolicy;
use openraft::storage::RaftLogStorage;

use crate::app::App;
```

## Verification

**Integration check.** Resolve `app-http` in the environment that builds `openraft-jepsen-app`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](45-openraft-memstore-custom-node-id.md)
