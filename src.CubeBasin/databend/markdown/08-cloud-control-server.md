# cloud-control-server

Add your description here

Source `databend/tests/cloud_control_server/pyproject.toml:1`. This page covers `tests/cloud_control_server` at `7b08e8480d1c`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["tests/cloud_control_server"] --> N2["pyproject.toml"] --> N3["cloud-control-server"]
```

## Dependency boundary

Declared dependencies include `grpcio`, `grpcio-reflection`, `protobuf`, `tomli`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["cloud-control-server"] --> N1["grpcio"]
```

## Source coverage

This directory contains 20 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `tests/cloud_control_server/simple_server.py` · 75 matches
- `tests/cloud_control_server/task_pb2_grpc.py` · 23 matches
- `tests/cloud_control_server/notification_pb2_grpc.py` · 19 matches
- `tests/cloud_control_server/resource_pb2_grpc.py` · 16 matches

## Read the implementation

Source `databend/tests/cloud_control_server/pyproject.toml:1`

```toml
[project]
name = "cloud-control-server"
version = "0.1.0"
description = "Add your description here"
```

Source `databend/tests/cloud_control_server/pyproject.toml:6`

```toml
requires-python = ">=3.8"
dependencies = [
    "grpcio",
    "grpcio-reflection",
```

Source `databend/tests/cloud_control_server/pyproject.toml:12`

```toml
]

[dependency-groups]
dev = [
```

## Verification

Start with `tests/cloud_control_server/README.md`, `tests/cloud_control_server/notification_pb2.py`, `tests/cloud_control_server/notification_pb2_grpc.py`, `tests/cloud_control_server/pyproject.toml`.

**Integration check.** Resolve `grpcio` in the environment that builds `cloud-control-server`. Record the version before comparing results across deployments.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](09-nox.md)
