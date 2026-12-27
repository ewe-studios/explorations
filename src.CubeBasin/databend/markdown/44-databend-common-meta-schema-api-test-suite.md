# databend-common-meta-schema-api-test-suite

Supporting utilities for tests.

Source `databend/src/meta/schema-api-test-suite/Cargo.toml:1`. This page covers `src/meta/schema-api-test-suite` at `7b08e8480d1c`.

## Where the code lives

`src/meta/schema-api-test-suite/src/lib.rs`, `src/meta/schema-api-test-suite/src/support.rs`, `src/meta/schema-api-test-suite/src/testing.rs`, `src/meta/schema-api-test-suite/src/db_table_harness.rs`, `src/meta/schema-api-test-suite/src/schema_api_test_suite.rs`.

Selected declarations and module names in source order include `schema_api_test_suite`, `SchemaApiTestSuite`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/schema-api-test-suite"] --> N2["Cargo.toml"] --> N3["databend-common-meta-schema-api-test-suite"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-proto-conv`, `databend-common-protos`.

Declared dependencies include `anyhow`, `chrono`, `databend-common-base`, `databend-common-exception`, `databend-common-expression`, `databend-common-meta-api`, `databend-common-meta-app`, `databend-common-proto-conv`, `databend-common-protos`, `databend-meta-client`, `fastrace`, `log`, `maplit`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-meta-schema-api-test-suite"] --> N1["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [databend / databend-common-base](12-databend-common-base.md) · `dependencies` · `src/common/base`
- [databend / databend-common-exception](18-databend-common-exception.md) · `dependencies` · `src/common/exception`
- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/query/expression`
- [databend / databend-common-meta-api](33-databend-common-meta-api.md) · `dependencies` · `src/meta/api`
- [databend / databend-common-meta-app](35-databend-common-meta-app.md) · `dependencies` · `src/meta/app`
- [databend / databend-common-proto-conv](41-databend-common-proto-conv.md) · `dependencies` · `src/meta/proto-conv`
- [databend / databend-common-protos](42-databend-common-protos.md) · `dependencies` · `src/meta/protos`

### Manifests that reference this package

- [databend / databend-common-meta-schema-api-tests](45-databend-common-meta-schema-api-tests.md) · `dev-dependencies` · `src/meta/schema-api-test-suite`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/schema-api-test-suite/src/schema_api_test_suite.rs` · 98 matches
- `src/meta/schema-api-test-suite/src/db_table_harness.rs` · 29 matches
- `src/meta/schema-api-test-suite/src/support.rs` · 9 matches
- `src/meta/schema-api-test-suite/src/lib.rs` · 5 matches

## Read the implementation

Source `databend/src/meta/schema-api-test-suite/src/lib.rs:21`

```rs
mod db_table_harness;
mod schema_api_test_suite;
mod support;
mod testing;
```

Source `databend/src/meta/schema-api-test-suite/src/support.rs:15`

```rs
use std::collections::BTreeMap;
use std::sync::Arc;

use databend_common_meta_api::kv_app_error::KVAppError;
```

Source `databend/src/meta/schema-api-test-suite/src/testing.rs:17`

```rs
use std::ops::Deref;

use databend_common_meta_api::deserialize_struct;
use databend_common_meta_api::kv_app_error::KVAppError;
```

## Verification

**Integration check.** Resolve `anyhow` in the environment that builds `databend-common-meta-schema-api-test-suite`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](45-databend-common-meta-schema-api-tests.md)
