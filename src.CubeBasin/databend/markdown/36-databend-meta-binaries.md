# databend-meta-binaries

databend-meta command line tools

Source `databend/src/meta/binaries/Cargo.toml:1`. This page covers `src/meta/binaries` at `7b08e8480d1c`.

## Where the code lives

`src/meta/binaries/metactl/main.rs`, `src/meta/binaries/metabench/main.rs`, `src/meta/binaries/metaverifier/main.rs`, `src/meta/binaries/meta/entry.rs`, `src/meta/binaries/meta/ee_main.rs`, `src/meta/binaries/metabench/ddl.rs`.

Selected declarations and module names in source order include `entry`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/binaries"] --> N2["Cargo.toml"] --> N3["databend-meta-binaries"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-expression`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-control`, `databend-common-meta-store`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-meta-admin`, `databend-meta-cli-config`, `databend-meta-plugin-semaphore`, `databend-meta-runtime`, `databend-meta-ver`.

Declared dependencies include `databend-base`, `databend-common-base`, `databend-common-expression`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-meta-control`, `databend-common-meta-store`, `databend-common-storage`, `databend-common-tracing`, `databend-common-version`, `databend-meta`, `databend-meta-admin`, `databend-meta-cli-config`, `databend-meta-client`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-meta-binaries"] --> N1["databend-base"]
```

## Read the implementation

Source `databend/src/meta/binaries/metactl/main.rs:17`

```rs
use std::collections::BTreeMap;
use std::io::Read;
use std::io::{self};
use std::sync::Arc;
```

Source `databend/src/meta/binaries/metactl/main.rs:22`

```rs
use clap::CommandFactory;
use clap::Parser;
use clap::Subcommand;
use databend_common_meta_control::admin::MetaAdminClient;
```

Source `databend/src/meta/binaries/metactl/main.rs:26`

```rs
use databend_common_meta_control::admin_client_config::AdminClientConfig;
use databend_common_meta_control::admin_client_config::AdminClientConfigArgs;
use databend_common_meta_control::args::BenchArgs;
use databend_common_meta_control::args::DumpRaftLogWalArgs;
```

## Verification

**Integration check.** Resolve `databend-base` in the environment that builds `databend-meta-binaries`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](37-databend-meta-cli-config.md)
