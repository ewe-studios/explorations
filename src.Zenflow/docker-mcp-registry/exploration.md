---
location: /Volumes/MacSSD/GitSources/src.Zernio/docker-mcp-registry
repository: git@github.com:zernio-dev/docker-mcp-registry.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 7acac061940d9b3d6bbfc7dd26b1e9c2ee17b15c
language: Go and YAML
---

# docker-mcp-registry · Separate server registration from execution

This registry describes servers for the Model Context Protocol (MCP). Its build tasks delegate to Go commands. Registration supplies discovery metadata.

```mermaid
flowchart TD
    N0_0["Server definition"] --> N0_1["Validation"] --> N0_2["Catalog generation"]
```

## Trace the boundary

The create and wizard tasks help author a definition. Build constructs an image. Validation and catalog generation have distinct entry points. A valid definition does not prove that an installed server has usable credentials.

`docker-mcp-registry/Taskfile.yml:3`

```yml
tasks:
  create:
    desc: Create a new mcp server definition
    cmd: go run ./cmd/create {{.CLI_ARGS}}

  build:
    desc: Build a server image
    cmd: go run ./cmd/build {{.CLI_ARGS}}
```


`docker-mcp-registry/Taskfile.yml:12`

```yml
  catalog:
    desc: Generate a test catalog
    cmd: go run ./cmd/catalog {{.CLI_ARGS}}

  wizard:
    desc: Run the wizard
    cmd: go run ./cmd/wizard {{.CLI_ARGS}}

  remote-wizard:
    desc: Run the remote server wizard
    cmd: go run ./cmd/remote-wizard {{.CLI_ARGS}}
```


```mermaid
flowchart TD
    N0_0["Local image"] --> N0_1["Container runtime"]
    N1_0["Remote definition"] --> N1_1["Hosted server"]
```

## What to check

**Key insight** A remote server entry and a local image imply different execution locations. Determine where the tool runs before looking for service logs. Neither task invokes the ZernFlow flow engine.

`docker-mcp-registry/Taskfile.yml:24`

```yml
  validate:
    desc: Validate a server
    cmd: go run ./cmd/validate {{.CLI_ARGS}}
```


`docker-mcp-registry/Taskfile.yml:46`

```yml
  unittest:
    desc: Run Go unit tests
    cmd: go test ./...

  security-reviewer:
    desc: Run the security reviewer agent
```


## Reading order

- [Separate server registration from execution](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`7acac061940d9b3d6bbfc7dd26b1e9c2ee17b15c` · Go and YAML · MIT License

The source contains 569 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/docker-mcp-registry`.
