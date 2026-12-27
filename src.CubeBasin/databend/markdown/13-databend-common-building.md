# databend-common-building

Supplies common build utilities to Rust packages.

Source `databend/src/common/building/Cargo.toml:1`. This page covers `src/common/building` at `7b08e8480d1c`.

## Where the code lives

`src/common/building/src/lib.rs`, `src/common/building/src/git.rs`, `src/common/building/src/license.rs`.

Selected declarations and module names in source order include `setup`, `setup_commit_authors`, `add_building_env_vars`, `set_env_config`, `add_env_version`, `add_env_license`, `add_license_public_key`, `add_env_telemetry`, `add_env_commit_authors`, `add_env_credits_info`, `add_target_features`, `add_build_profile`, `add_opt_level`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/building"] --> N2["Cargo.toml"] --> N3["databend-common-building"]
```

## Dependency boundary

Declared dependencies include `anyhow`, `base64`, `cargo_metadata`, `log`, `vergen-gitcl`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-building"] --> N1["anyhow"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-common-version](31-databend-common-version.md) · `build-dependencies` · `src/common/building`

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `src/common/building/src/lib.rs` · 19 matches
- `src/common/building/src/license.rs` · 18 matches
- `src/common/building/src/git.rs` · 5 matches

## Read the implementation

Source `databend/src/common/building/src/lib.rs:18`

```rs
mod git;
mod license;

use std::env;
```

Source `databend/src/common/building/src/lib.rs:22`

```rs
use std::path::Path;

use anyhow::Result;
use log::error;
```

Source `databend/src/common/building/src/lib.rs:26`

```rs
use vergen_gitcl::BuildBuilder;
use vergen_gitcl::CargoBuilder;
use vergen_gitcl::Emitter;
use vergen_gitcl::GitclBuilder;
```

## Verification

**Integration check.** Resolve `anyhow` in the environment that builds `databend-common-building`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](14-databend-common-cache.md)
