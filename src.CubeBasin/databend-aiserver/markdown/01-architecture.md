# databend-aiserver source map

This Python service assembles an artificial intelligence function server on top of databend-udf. It registers file listing, document parsing and embedding functions.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-aiserver`

Remote `git@github.com:databendlabs/databend-aiserver.git`

Revision `07f4a5e82872b55109ba5e527619804652003215` · 0.1.1 · Python

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [databend-aiserver](02-databend-aiserver.md) — `pyproject.toml`

The inventory uses tracked files at the recorded revision. It counts 33 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["databend-aiserver"] --> N1["pyproject.toml"] --> N2["databend-aiserver"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `tests/` | 17 |
| `databend_aiserver/` | 10 |
| `.github/` | 1 |

## Verification targets

Test paths include `tests/__init__.py`, `tests/conftest.py`, `tests/data/2206.01062.pdf`, `tests/data/lorem_ipsum.docx`, `tests/integration/__init__.py`, `tests/integration/conftest.py`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["databend_aiserver/server.py:31"]
    N0 --> N2["databend_aiserver/server.py:47"]
    N0 --> N3["databend_aiserver/server.py:52"]
```

## Entry points

Source `databend-aiserver/databend_aiserver/server.py:31`

```py
def create_server(
    host: str = "0.0.0.0", port: int = 8815, metric_port: Optional[int] = None
) -> UDFServer:
```

Source `databend-aiserver/databend_aiserver/server.py:47`

```py
    location = f"{host}:{port}"
    metric_location = (
        f"{host}:{metric_port}" if metric_port is not None else None
```

Source `databend-aiserver/databend_aiserver/server.py:52`

```py
    server = UDFServer(location, metric_location=metric_location)
    server.add_function(ai_list_files)
    server.add_function(ai_embed_1024)
```

## Continue

[First package](02-databend-aiserver.md) · [All repositories](../../README.md) · [databend-udf](../../databend-udf/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
