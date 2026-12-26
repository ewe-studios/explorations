# scripts

Add your description here

Source `databend/tests/sqllogictests/scripts/pyproject.toml:1`. This page covers `tests/sqllogictests/scripts` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["tests/sqllogictests/scripts"] --> N2["pyproject.toml"] --> N3["scripts"]
```

## Dependency boundary

Declared dependencies include `pyarrow`, `pyiceberg[pyarrow]`, `pyspark`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["scripts"] --> N1["pyarrow"]
```

## Read the implementation

Source `databend/tests/sqllogictests/scripts/pyproject.toml:1`

```toml
[project]
name = "scripts"
version = "0.1.0"
```

Source `databend/tests/sqllogictests/scripts/pyproject.toml:4`

```toml
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.12"
```

Source `databend/tests/sqllogictests/scripts/pyproject.toml:8`

```toml
    "pyarrow==22.0.0",
    "pyiceberg[pyarrow]==0.12.0",
    "pyspark===4.0.0",
```

## Verification

Start with `tests/sqllogictests/scripts/docker-compose-iceberg-tpch.yml`, `tests/sqllogictests/scripts/docker-compose-paimon.yml`, `tests/sqllogictests/scripts/gen_mutation_key_matrix.py`, `tests/sqllogictests/scripts/gen_table_kind_matrix.py`.

**Integration check.** Resolve `pyarrow` in the environment that builds `scripts`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](70-databend-meta-plugin-cache.md)
