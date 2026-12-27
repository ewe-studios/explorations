# benchmark

Databend benchmark

Source `databend/benchmark/pyproject.toml:1`. This page covers `benchmark` at `7b08e8480d1c`.

## Where the code lives

`benchmark/wait_tcp.py`, `benchmark/update_results.py`, `benchmark/benchmark_cloud_load.py`, `benchmark/test_benchmark_cloud_load.py`, `benchmark/src/bin/benchmark_cloud.rs`.

Selected declarations and module names in source order include `tcp_ping`, `update_results`, `BenchmarkConfig`, `ResultRecord`, `BendSQLRunner`, `load_config`, `ensure_dependencies`, `build_dsn`, `quote_literal`, `query_warehouses`, `wait_for_warehouse`, `execute_sql_file`, `parse_time_output`, `run_timed_query`, `pad_attempts`, `write_result_files`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["benchmark"] --> N2["pyproject.toml"] --> N3["benchmark"]
```

## Dependency boundary

Declared dependencies include `jinja2`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["benchmark"] --> N1["jinja2"]
```

## Source coverage

This directory contains 118 tracked paths outside nested package directories. The index found declarations in 14. The following files have the most matches. Counts include fields and test helpers.

- `benchmark/src/bin/benchmark_cloud.rs` · 100 matches
- `benchmark/benchmark_cloud_load.py` · 53 matches
- `benchmark/test_benchmark_cloud_load.py` · 14 matches
- `benchmark/tpch/create_local.sql` · 8 matches

## Read the implementation

Source `databend/benchmark/wait_tcp.py:4`

```py
import socket
import argparse
import time
import sys
```

Source `databend/benchmark/update_results.py:5`

```py
import json
import glob
import logging
import argparse
```

Source `databend/benchmark/benchmark_cloud_load.py:4`

```py
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
```

## Verification

**Integration check.** Resolve `jinja2` in the environment that builds `benchmark`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](05-databend-test-helper.md)
