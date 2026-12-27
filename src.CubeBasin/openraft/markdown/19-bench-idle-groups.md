# bench-idle-groups

Measure the tasks, memory and CPU of many idle Raft groups in one process

Source `openraft/benchmarks/idle-groups/Cargo.toml:1`. This page covers `benchmarks/idle-groups` at `a327dcadfdf6`.

## Where the code lives

`benchmarks/idle-groups/src/main.rs`, `benchmarks/idle-groups/src/mode.rs`, `benchmarks/idle-groups/src/report.rs`, `benchmarks/idle-groups/src/followers.rs`, `benchmarks/idle-groups/src/core_counts.rs`, `benchmarks/idle-groups/src/write_burst.rs`.

Selected declarations and module names in source order include `Failure`, `Bench`, `Case`, `parse_case`, `ChangeSwap`, `git`, `in_revision`, `checked_files`, `artifact_executable`, `build`, `run_cases`, `parse_fields`, `number`, `format_number`, `summarize`, `parse_args`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["benchmarks/idle-groups"] --> N2["Cargo.toml"] --> N3["bench-idle-groups"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `openraft-memstore`, `openraft-multi`.

Declared dependencies include `openraft`, `openraft-memstore`, `openraft-multi`, `base2histogram`, `clap`, `futures`, `libc`, `tokio`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["bench-idle-groups"] --> N1["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-memstore](46-openraft-memstore.md) · `dependencies` · `../../stores/memstore`
- [openraft / openraft-multi](07-openraft-multi.md) · `dependencies` · `../../multiraft`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`

## Source coverage

This directory contains 16 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `benchmarks/idle-groups/scripts/measure_change.py` · 38 matches
- `benchmarks/idle-groups/scripts/measure_change_test.py` · 33 matches
- `benchmarks/idle-groups/src/main.rs` · 28 matches
- `benchmarks/idle-groups/src/report.rs` · 18 matches

## Read the implementation

Source `openraft/benchmarks/idle-groups/src/main.rs:4`

```rs
mod core_counts;
mod counting_alloc;
mod followers;
mod group_network;
```

Source `openraft/benchmarks/idle-groups/src/main.rs:8`

```rs
mod local_members;
mod mode;
mod process_usage;
mod report;
```

Source `openraft/benchmarks/idle-groups/src/main.rs:12`

```rs
mod stub_followers;
mod write_burst;

use std::collections::BTreeSet;
```

## Verification

Start with `benchmarks/idle-groups/scripts/measure_change_test.py`.

**Integration check.** Resolve `openraft` in the environment that builds `bench-idle-groups`. Record the version before comparing results across deployments.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](20-bench-minimal.md)
