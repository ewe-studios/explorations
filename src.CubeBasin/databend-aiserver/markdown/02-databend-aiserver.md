# databend-aiserver

Databend AI Server: bridge object storage and AI workloads via UDFs.

Source `databend-aiserver/pyproject.toml:1`. This page covers `.` at `07f4a5e82872`.

## Where the code lives

`databend_aiserver/main.py`, `databend_aiserver/server.py`, `databend_aiserver/config.py`, `databend_aiserver/runtime.py`, `databend_aiserver/__init__.py`, `databend_aiserver/udfs/stage.py`.

Selected declarations and module names in source order include `_parse_args`, `_configure_logging`, `main`, `create_server`, `_default_chunk_size`, `DeviceRequest`, `DeviceChoice`, `RuntimeCapabilities`, `Runtime`, `_env_bool`, `_parse_force_device`, `_detect_torch_device`, `_get_cuda_total_memory`, `_visible_cuda_devices`, `_detect_onnx_providers`, `detect_runtime`.


```mermaid
flowchart TD
    N0["databend-aiserver source tree"] --> N1["Root"] --> N2["pyproject.toml"] --> N3["databend-aiserver"]
```

## Dependency boundary

Declared dependencies include `databend-udf`, `opendal`, `pypdf`, `python-docx`, `uvicorn`, `huggingface-hub`, `transformers`, `torch`, `accelerate`, `docling`, `openai-whisper`, `imageio-ffmpeg`, `numba`, `llvmlite`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-aiserver"] --> N1["databend-udf"]
```

## Source coverage

This directory contains 33 tracked paths outside nested package directories. The index found declarations in 23. The following files have the most matches. Counts include fields and test helpers.

- `databend_aiserver/runtime.py` · 41 matches
- `databend_aiserver/stages/operator.py` · 20 matches
- `databend_aiserver/udfs/embeddings.py` · 17 matches
- `databend_aiserver/udfs/docparse.py` · 16 matches

## Read the implementation

Source `databend-aiserver/databend_aiserver/main.py:17`

```py
from __future__ import annotations

import argparse
import logging
```

Source `databend-aiserver/databend_aiserver/server.py:17`

```py
from __future__ import annotations

from typing import Optional
```

Source `databend-aiserver/databend_aiserver/config.py:3`

```py
import os
from pathlib import Path

# Default embedding model used across UDFs.
```

## Verification

Start with `tests/__init__.py`, `tests/conftest.py`, `tests/data/2206.01062.pdf`, `tests/data/lorem_ipsum.docx`.

Declared script names include `databend-aiserver`.

**Integration check.** Resolve `databend-udf` in the environment that builds `databend-aiserver`. Record the version before comparing results across deployments.

## Continue

[databend-aiserver](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
