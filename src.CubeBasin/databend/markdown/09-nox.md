# nox

Defines the Python test environment under tests/nox.

Source `databend/tests/nox/pyproject.toml:1`. This page covers `tests/nox` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["tests/nox"] --> N2["pyproject.toml"] --> N3["nox"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["nox"] --> N1["Build inputs"] --> N2["pyproject.toml"]
```

## Source coverage

This directory contains 78 tracked paths outside nested package directories. The index found declarations in 48. The following files have the most matches. Counts include fields and test helpers.

- `tests/nox/noxfile.py` · 69 matches
- `tests/nox/suites/http_handler/test_session.py` · 34 matches
- `tests/nox/sqllogic/tpcds.sql` · 24 matches
- `tests/nox/sqllogic/hooks.py` · 23 matches

## Read the implementation

Source `databend/tests/nox/pyproject.toml:1`

```toml
[tool.pytest.ini_options]
```

Source `databend/tests/nox/pyproject.toml:2`

```toml
addopts = "-s -vv"
```

Source `databend/tests/nox/pyproject.toml:3`

```toml
testpaths = ["suites"]
```

## Verification

Start with `tests/nox/maven-settings.xml`, `tests/nox/noxfile.py`, `tests/nox/pyarrow_compat/__init__.py`, `tests/nox/pyarrow_compat/test_parquet_unload.py`.

**Scope check.** Use `tests/nox/pyproject.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](10-databend-sqllogictests.md)
