# databend-common-meta-process

process meta-service data

Source `databend/src/meta/process/Cargo.toml:1`. This page covers `src/meta/process` at `7b08e8480d1c`.

## Where the code lives

`src/meta/process/src/lib.rs`, `src/meta/process/src/filter_tenant.rs`, `src/meta/process/src/pb_value_decoder.rs`.

Selected declarations and module names in source order include `filter_tenant`, `pb_value_decoder`, `TenantFilterOptions`, `TenantFilterReport`, `filter_tenant_dump`, `decode_pb_value`, `raw_cmd_values`, `decode_cmd_values`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/process"] --> N2["Cargo.toml"] --> N3["databend-common-meta-process"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-proto-conv`.

Other manifests here that declare this name include `databend-common-meta-control`.

Declared dependencies include `anyhow`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-proto-conv`, `databend-meta`, `prost`, `serde`, `serde_json`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-meta-control"] --> N1["databend-common-meta-process"] --> N2["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/meta/proto-conv`

### Manifests that reference this package

- [databend / databend-common-meta-control](38-databend-common-meta-control.md) · `dependencies` · `src/meta/process`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/process/src/filter_tenant.rs` · 94 matches
- `src/meta/process/src/pb_value_decoder.rs` · 10 matches
- `src/meta/process/src/lib.rs` · 2 matches

## Read the implementation

Source `databend/src/meta/process/src/filter_tenant.rs:15`

```rs
use std::collections::BTreeMap;
use std::collections::VecDeque;
use std::fmt;
use std::io::BufRead;
```

Source `databend/src/meta/process/src/filter_tenant.rs:19`

```rs
use std::io::Write;

use anyhow::Context;
use databend_common_meta_api::kv_pb_api::decode_pb;
```

Source `databend/src/meta/process/src/filter_tenant.rs:23`

```rs
use databend_common_meta_app::data_mask::MaskpolicyTableIdList;
use databend_common_meta_app::data_share::ShareId;
use databend_common_meta_app::principal::BUILTIN_ROLE_ACCOUNT_ADMIN;
use databend_common_meta_app::principal::BUILTIN_ROLE_PUBLIC;
```

## Verification

**Change impact.** Check the contract in `databend-common-meta-control` when changing `databend-common-meta-process`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](41-databend-common-proto-conv.md)
