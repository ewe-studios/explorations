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
