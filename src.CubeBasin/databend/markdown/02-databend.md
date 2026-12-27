# databend

This Cargo workspace groups the Rust packages for databend. Its build settings apply across members. Resolve inherited versions here before comparing individual crates.

Source `databend/Cargo.toml:1`. This page covers `.` at `7b08e8480d1c`.

## Where the code lives

`src/meta/compat.py`, `scripts/ci/wait_tcp.py`, `scripts/ci/test_ci_linters.py`, `scripts/bench_common/runner.py`, `.github/scripts/bump_version.js`, `scripts/bench_common/bendsql.py`.

Selected declarations and module names in source order include `draw_meta_to_query_compat`, `tcp_ping`, `load_script`, `TestModuleLayoutTests`, `add`, `a`, `b`, `ColumnIdCastTests`, `StatelessNamingTests`, `DocLinksTests`, `OptimizerRulePatternTests`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["Root"] --> N2["Cargo.toml"] --> N3["databend"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["databend"] --> N1["Selected code"] --> N2["compat.py"]
```

## Source coverage

This directory contains 1018 tracked paths outside nested package directories. The index found declarations in 199. The following files have the most matches. Counts include fields and test helpers.

- `scripts/benchmark/analyze_histogram_bench.py` · 76 matches
- `scripts/benchmark/meta/cluster.py` · 48 matches
- `tests/metactl/subcommands/cmd_secured_consumers.py` · 43 matches
- `tests/fuzz/tlp.py` · 34 matches

## Read the implementation

Source `databend/src/meta/compat.py:1`

```py
import semantic_version
import matplotlib.pyplot as plt
import matplotlib.patches as patches
```

Source `databend/scripts/ci/wait_tcp.py:4`

```py
import socket
import argparse
import time
import sys
```

Source `databend/scripts/ci/test_ci_linters.py:7`

```py
from __future__ import annotations

import importlib.util
import sys
```

## Verification

Start with `tests/certs/ca.pem`, `tests/certs/server.key`, `tests/certs/server.pem`, `tests/certs/tls/README.md`.

**Scope check.** Use `Cargo.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](03-databend-benchmark.md)
