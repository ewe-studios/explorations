# databend-udf

Databend UDF Server

Source `databend-udf/python/pyproject.toml:1`. This page covers `python` at `b10dad99829f`.

## Where the code lives

`python/example/server.py`, `python/example/jev.py`, `python/databend_udf/udf.py`, `python/databend_udf/client.py`, `python/databend_udf/__init__.py`.

Selected declarations and module names in source order include `add_signed`, `add_unsigned`, `add_float`, `bool_select`, `gcd`, `gcd_batch`, `split_and_join`, `binary_reverse`, `hex_to_dec`, `decimal_div`, `add_days_py`, `add_hours_py`, `array_access`, `array_index_of`, `map_access`, `json_access`.


```mermaid
flowchart TD
    N0["databend-udf source tree"] --> N1["python"] --> N2["pyproject.toml"] --> N3["databend-udf"]
```

## Dependency boundary

Declared dependencies include `pyarrow`, `prometheus-client`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-udf"] --> N1["pyarrow"]
```

## Source coverage

This directory contains 23 tracked paths outside nested package directories. The index found declarations in 16. The following files have the most matches. Counts include fields and test helpers.

- `python/databend_udf/udf.py` · 91 matches
- `python/example/jev.py` · 28 matches
- `python/example/server.py` · 24 matches
- `python/tests/servers/types_server.py` · 20 matches

## Read the implementation

Source `databend-udf/python/example/server.py:15`

```py
import logging
import datetime
from decimal import Decimal
import time
```

Source `databend-udf/python/example/server.py:19`

```py
from typing import List, Dict, Any, Tuple, Optional

from databend_udf import udf, UDFServer
# from test import udf, UDFServer
```

Source `databend-udf/python/example/server.py:28`

```py
def add_signed(a, b, c, d):
    return a + b + c + d
```

## Verification

Start with `python/tests/README.md`, `python/tests/__init__.py`, `python/tests/conftest.py`, `python/tests/pytest.ini`.

**Integration check.** Resolve `pyarrow` in the environment that builds `databend-udf`. Record the version before comparing results across deployments.

## Continue

[databend-udf](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
