---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-aiserver
repository: git@github.com:databendlabs/databend-aiserver.git
explored_at: 2026-12-26T16:02:59+00:00
language: Python
---
# databend-aiserver — Register document and embedding functions

This Python service assembles an artificial intelligence function server on top of databend-udf. It registers file listing, document parsing and embedding functions.

[All repositories](../README.md) · [databend-udf](../databend-udf/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

create_server builds the service address from host and port. It creates a separate metrics address only when a metrics port exists. Runtime detection precedes server construction. The default listener uses port 8815.

```mermaid
flowchart TD
    N0["Host and port"] --> N1["Runtime detection"] --> N2["Function server"]
```

## What to check in a product

**Key insight.** Track enrichment latency and version separately from the original event. A failed document parse should leave the event count unchanged. Quarantine failures and backfill only the missing derived records.

```mermaid
flowchart TD
    N0["Function registry"] --> N1["Document parsing and embeddings"] --> N2["Enriched records"]
```

## Source evidence

Source `databend-aiserver/databend_aiserver/server.py:31`

```py
def create_server(
    host: str = "0.0.0.0", port: int = 8815, metric_port: Optional[int] = None
) -> UDFServer:
    """
    Create a configured UDF server instance.
```

Source `databend-aiserver/databend_aiserver/server.py:47`

```py
    location = f"{host}:{port}"
    metric_location = (
        f"{host}:{metric_port}" if metric_port is not None else None
    )
    detect_runtime()
    server = UDFServer(location, metric_location=metric_location)
```

Source `databend-aiserver/databend_aiserver/server.py:52`

```py
    server = UDFServer(location, metric_location=metric_location)
    server.add_function(ai_list_files)
    server.add_function(ai_embed_1024)
    server.add_function(ai_parse_document)
    return server
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-aiserver`

Remote `git@github.com:databendlabs/databend-aiserver.git`

Revision `07f4a5e82872b55109ba5e527619804652003215` · 0.1.1 · Python

Repository owner `databendlabs` · License record `LICENSE`
