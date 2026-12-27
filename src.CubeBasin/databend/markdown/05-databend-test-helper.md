# databend-test-helper

Testing utilities for starting, configuring, and stopping local databend-meta clusters

Source `databend/scripts/databend_test_helper/pyproject.toml:1`. This page covers `scripts/databend_test_helper` at `7b08e8480d1c`.

## Where the code lives

`scripts/databend_test_helper/src/databend_test_helper/__init__.py`, `scripts/databend_test_helper/src/databend_test_helper/meta_config.py`, `scripts/databend_test_helper/src/databend_test_helper/local_meta_cluster.py`.

Selected declarations and module names in source order include `__getattr__`, `_require_all_or_none`, `_toml_lines`, `MetaGrpcCredential`, `MetaAdminToken`, `MetaSecurityProfile`, `write_password_file`, `MetaClientProfile`, `render_meta_config`, `MetaNodePorts`, `LocalMetaNode`, `LocalMetaCluster`, `_validate_nodes`, `_all_ports`, `_port_in_use`, `_http_get`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["scripts/databend_test_helper"] --> N2["pyproject.toml"] --> N3["databend-test-helper"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["databend-test-helper"] --> N1["Selected code"] --> N2["__init__.py"]
```

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `scripts/databend_test_helper/src/databend_test_helper/local_meta_cluster.py` · 65 matches
- `scripts/databend_test_helper/src/databend_test_helper/meta_config.py` · 41 matches
- `scripts/databend_test_helper/src/databend_test_helper/__init__.py` · 3 matches

## Read the implementation

Source `databend/scripts/databend_test_helper/src/databend_test_helper/__init__.py:6`

```py
from importlib import import_module
from importlib.metadata import PackageNotFoundError, version

try:
```

Source `databend/scripts/databend_test_helper/src/databend_test_helper/meta_config.py:12`

```py
import json
from collections.abc import Mapping
from dataclasses import dataclass
from dataclasses import field
```

Source `databend/scripts/databend_test_helper/src/databend_test_helper/__init__.py:30`

```py
def __getattr__(name):
    """Load public helpers only when callers request them."""
    if name not in _EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
```

## Verification

**Scope check.** Use `scripts/databend_test_helper/pyproject.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](06-databend-bendsave.md)
