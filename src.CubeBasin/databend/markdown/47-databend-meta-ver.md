# databend-meta-ver

Databend binary version compatibility constants between query and meta-service

Source `databend/src/meta/ver/Cargo.toml:1`. This page covers `src/meta/ver` at `7b08e8480d1c`.

## Where the code lives

`src/meta/ver/src/lib.rs`, `src/meta/ver/compat_docs/scripts/tsv.py`, `src/meta/ver/compat_docs/scripts/find_compat.py`, `src/meta/ver/compat_docs/scripts/update_lib_rs.py`, `src/meta/ver/compat_docs/scripts/extract_from_git.py`, `src/meta/ver/compat_docs/scripts/resolve_versions.py`.

Selected declarations and module names in source order include `parse_tsv`, `load_resolved_versions`, `find_compat_range`, `fmt_range`, `print_version_compat`, `print_all_version_compat`, `main`, `last_data_line`, `parse_versions`, `version_to_rust`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/meta/ver"] --> N2["Cargo.toml"] --> N3["databend-meta-ver"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-binaries`, `databend-meta-binaries`, `databend-meta-cli-config`.

Declared dependencies include `semver`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-binaries"] --> N1["databend-meta-ver"] --> N2["semver"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-binaries](07-databend-binaries.md) · `dependencies` · `src/meta/ver`
- [databend / databend-meta-binaries](36-databend-meta-binaries.md) · `dependencies` · `src/meta/ver`
- [databend / databend-meta-cli-config](37-databend-meta-cli-config.md) · `dependencies` · `src/meta/ver`

## Source coverage

This directory contains 17 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `src/meta/ver/compat_docs/scripts/resolve_versions.py` · 17 matches
- `src/meta/ver/compat_docs/scripts/format_raft_compat.py` · 12 matches
- `src/meta/ver/compat_docs/scripts/find_compat.py` · 11 matches
- `src/meta/ver/compat_docs/scripts/extract_from_git.py` · 10 matches

## Read the implementation

Source `databend/src/meta/ver/src/lib.rs:21`

```rs
use std::sync::LazyLock;

use semver::Version;
```

Source `databend/src/meta/ver/compat_docs/scripts/tsv.py:4`

```py
def parse_tsv(path: str, min_columns: int) -> list[list[str]]:
    """Parse a whitespace-separated file, skipping headers and separators.

    Header lines (starting with a letter) and separator lines (starting
```

Source `databend/src/meta/ver/compat_docs/scripts/find_compat.py:11`

```py
import argparse
import os
import sys
from packaging.version import InvalidVersion
```

## Verification

**Change impact.** Check the contract in `databend-binaries` when changing `databend-meta-ver`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](48-databend-common-ast.md)
