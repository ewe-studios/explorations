# openraft

This Cargo workspace groups the Rust packages for openraft. Its build settings apply across members. Resolve inherited versions here before comparing individual crates.

Source `openraft/Cargo.toml:1`. This page covers `.` at `a327dcadfdf6`.

## Where the code lives

`scripts/check-doc-links.py`, `scripts/build_change_log.py`, `scripts/update_required_checks.py`, `assets/logo/generate_mark.py`, `assets/logo/generate_banner.py`, `scripts/dependents/list_dependents.py`.

Selected declarations and module names in source order include `repo_root`, `markdown_files`, `destinations`, `resolve`, `main`, `cmd`, `list_tags`, `changes`, `replace_subject`, `if_ignore`, `norm_changes`, `build_ver_changelog`, `build_ver_changelog_summary`, `version_chaagelog_fn`, `build_changelog`, `load_cargo_version`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["Root"] --> N2["Cargo.toml"] --> N3["openraft"]
```

## Dependency boundary

Other manifests here that declare this name include `bench-compio-idle-spin`, `bench-durable`, `bench-grpc-groups`, `bench-idle-groups`, `bench-minimal`, `app-http`, `log-fjall`, `log-mem`, `log-rocks`, `log-wal`, `multi-raft-kv`, `network-v1-http`, `network-v2-http`, `raft-kv-log-wal-sm-mem`, `raft-kv-memstore-dedup`, `raft-kv-memstore-grpc`, `raft-kv-memstore-network-v1`, `raft-kv-memstore-opendal-snapshot-data`, `raft-kv-memstore-single-threaded`, `raft-kv-memstore-weighted-membership`, `raft-kv-memstore`, `raft-kv-rkyv`, `raft-kv-rocksdb`, `sm-fjall`, `sm-mem`, `sm-rocks`, `openraft-jepsen-app`, `openraft-legacy`, `openraft-membership`, `openraft-metrics-otel`, `openraft-multi`, `openraft-memstore-custom-node-id`, `openraft-memstore`, `tests-turmoil`, `tests`.



```mermaid
flowchart TD
    N0["bench-compio-idle-spin"] --> N1["openraft"]
```

## Source coverage

This directory contains 508 tracked paths outside nested package directories. The index found declarations in 55. The following files have the most matches. Counts include fields and test helpers.

- `examples/utils/declare_types.rs` · 33 matches
- `assets/logo/generate_mark.py` · 31 matches
- `scripts/dependents/list_dependents.py` · 23 matches
- `benchmarks/reports/2026-12-10-phases-with-network-delay-and-disk/results/instrument_stall.py` · 20 matches

## Read the implementation

Source `openraft/scripts/check-doc-links.py:34`

```py
import argparse
import re
import subprocess
import sys
```

Source `openraft/scripts/build_change_log.py:3`

```py
import argparse
import os
import re
import subprocess
```

Source `openraft/scripts/check-doc-links.py:38`

```py
from pathlib import Path

# A link into this repository at its current state. Only `main` is translated:
# a URL pinned to a commit or tag names a snapshot, not the working tree.
```

## Verification

Start with `jepsen/test/jepsen/openraft/await_test.clj`, `jepsen/test/jepsen/openraft/checker_test.clj`, `jepsen/test/jepsen/openraft/cli_test.clj`, `jepsen/test/jepsen/openraft/client_test.clj`.

**Change impact.** Check the contract in `bench-compio-idle-spin` when changing `openraft`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](03-openraft-legacy.md)
