# databend-udf source map

The Python package exposes user-defined functions to Databend through Apache Arrow Flight. A separate service runs the function code.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-udf`

Remote `git@github.com:databendlabs/databend-udf.git`

Revision `b10dad99829f5176564bbe8963b40595f6fd1717` · use revision for version · Python

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [databend-udf](02-databend-udf.md) — `python/pyproject.toml`

The inventory uses tracked files at the recorded revision. It counts 28 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["databend-udf"] --> N1["python/pyproject.toml"] --> N2["databend-udf"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `python/` | 23 |
| `.github/` | 2 |

## Verification targets

Test paths include `python/tests/README.md`, `python/tests/__init__.py`, `python/tests/conftest.py`, `python/tests/pytest.ini`, `python/tests/servers/__init__.py`, `python/tests/servers/cancellation_server.py`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["python/databend_udf/udf.py:60"]
    N0 --> N2["python/databend_udf/udf.py:835"]
    N0 --> N3["python/databend_udf/udf.py:889"]
```

## Entry points

Source `databend-udf/python/databend_udf/udf.py:60`

```py
class QueryState:
    """Represents the lifecycle state of a query request."""
```

Source `databend-udf/python/databend_udf/udf.py:835`

```py
    def do_exchange(self, context, descriptor, reader, writer):
        """Call a function from the client."""
        func_name = descriptor.path[0].decode("utf-8")
```

Source `databend-udf/python/databend_udf/udf.py:889`

```py
    def add_function(self, udf: UserDefinedFunction):
        """Add a function to the server."""
        name = udf._name
```

## Continue

[First package](02-databend-udf.md) · [All repositories](../../README.md) · [databend-aiserver](../../databend-aiserver/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
