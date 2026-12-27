# udf-server

UDF server for testing

Source `databend/tests/udf/pyproject.toml:1`. This page covers `tests/udf` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["tests/udf"] --> N2["pyproject.toml"] --> N3["udf-server"]
```

## Dependency boundary

Declared dependencies include `databend-udf`, `pyarrow`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["udf-server"] --> N1["databend-udf"]
```

## Source coverage

This directory contains 4 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `tests/udf/udf_server.py` · 46 matches
- `tests/udf/sandbox_udf.py` · 33 matches

## Read the implementation

Source `databend/tests/udf/pyproject.toml:1`

```toml
[project]
name = "udf-server"
version = "0.1.0"
```

Source `databend/tests/udf/pyproject.toml:4`

```toml
description = "UDF server for testing"
requires-python = ">=3.8"
dependencies = [
```

Source `databend/tests/udf/pyproject.toml:7`

```toml
    "databend-udf>=0.2.7",
    "pyarrow",
]
```

## Verification

Start with `tests/udf/pyproject.toml`, `tests/udf/sandbox_udf.py`, `tests/udf/udf_server.py`, `tests/udf/uv.lock`.

**Integration check.** Resolve `databend-udf` in the environment that builds `udf-server`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](12-databend-common-base.md)
