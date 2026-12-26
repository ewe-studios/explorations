---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-udf
repository: git@github.com:databendlabs/databend-udf.git
explored_at: 2026-12-26T16:02:59+00:00
language: Python
---
# databend-udf — Serve user-defined functions

The Python package exposes user-defined functions to Databend through Apache Arrow Flight. A separate service runs the function code.

[All repositories](../README.md) · [databend-aiserver](../databend-aiserver/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

UDFServer maintains function registrations. do_exchange receives a descriptor, reader and writer for a call. Query state and cancellation exceptions let the service represent interrupted execution. The client and server are distinct modules.

```mermaid
flowchart TD
    N0["Function registration"] --> N1["Flight server"] --> N2["Exchange"]
```

## What to check in a product

**Key insight.** Enrich a fixed batch twice and compare row order, nulls and output types. Cancel a large request and inspect resource release. Persist expensive enrichment with a version so a dashboard refresh does not recompute it.

```mermaid
flowchart TD
    N0["Query state"] --> N1["Cancellation handling"] --> N2["Termination"]
```

## Source evidence

Source `databend-udf/python/databend_udf/udf.py:60`

```py
class QueryState:
    """Represents the lifecycle state of a query request."""

    def __init__(self, context: Any = None) -> None:
        self._cancelled = False
        self._start_time = time.time()
```

Source `databend-udf/python/databend_udf/udf.py:835`

```py
    def do_exchange(self, context, descriptor, reader, writer):
        """Call a function from the client."""
        func_name = descriptor.path[0].decode("utf-8")
        if func_name not in self._functions:
            raise ValueError(f"Function {func_name} does not exists")
        udf = self._functions[func_name]
```

Source `databend-udf/python/databend_udf/udf.py:889`

```py
    def add_function(self, udf: UserDefinedFunction):
        """Add a function to the server."""
        name = udf._name
        if name in self._functions:
            raise ValueError("Function already exists: " + name)
        self._functions[name] = udf
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-udf`

Remote `git@github.com:databendlabs/databend-udf.git`

Revision `b10dad99829f5176564bbe8963b40595f6fd1717` · use revision for version · Python

Repository owner `databendlabs` · License record `LICENSE`
