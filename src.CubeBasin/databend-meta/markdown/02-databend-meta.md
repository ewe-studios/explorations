# databend-meta

This Cargo workspace groups the Rust packages for databend-meta. Its build settings apply across members. Resolve inherited versions here before comparing individual crates.

Source `databend-meta/Cargo.toml:1`. This page covers `.` at `84ad247d07af`.

## Where the code lives

`docs/compat.py`, `docs/update-compat-history.py`.

Selected declarations and module names in source order include `draw_meta_to_query_compat`, `read_toml`, `major_version`, `main`.


```mermaid
flowchart TD
    N0["databend-meta source tree"] --> N1["Root"] --> N2["Cargo.toml"] --> N3["databend-meta"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-meta-test-harness`, `databend-meta-compat-new`, `databend-meta-compat-v1-2-873`, `databend-meta-compat-old`, `databend-meta-compat-v260629-12-0`, `databend-meta-compat-v260629-7-0`.



```mermaid
flowchart TD
    N0["databend-meta-test-harness"] --> N1["databend-meta"]
```

## Source coverage

This directory contains 59 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `crates/tests/raft-protocol-compat/test_meta_meta.py` · 90 matches
- `crates/tests/raft-protocol-compat/test_checks.py` · 79 matches
- `docs/update-compat-history.py` · 7 matches
- `tests/certs/tls/cfssl/gencert.sh` · 4 matches

## Read the implementation

Source `databend-meta/docs/compat.py:1`

```py
import semantic_version
import matplotlib.pyplot as plt
import matplotlib.patches as patches
```

Source `databend-meta/docs/update-compat-history.py:10`

```py
import sys
from pathlib import Path

try:
```

Source `databend-meta/docs/compat.py:28`

```py
def draw_meta_to_query_compat(output_file: str):
    fig, ax = plt.subplots(figsize=(12, 8))

    # Parse compatibility data and collect all unique versions
```

## Verification

Start with `crates/tests/raft-protocol-compat/.gitignore`, `crates/tests/raft-protocol-compat/README.md`, `crates/tests/raft-protocol-compat/test_checks.py`, `crates/tests/raft-protocol-compat/test_meta_meta.py`.

**Change impact.** Check the contract in `databend-meta-test-harness` when changing `databend-meta`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend-meta](00-overview.md) · [Local index](README.md) · [Next chapter](03-databend-meta-benchmark.md)
