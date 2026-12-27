# hemocube.host

Connects model operations to host services.

Source `hemocube/pkg/host/package.blood:1`. This page covers `pkg/host` at `e67e6217b0ad`.

## Where the code lives

`pkg/host/host.blood`.

Selected declarations and module names in source order include `Settings`, `serve`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["pkg/host"] --> N2["package.blood"] --> N3["hemocube.host"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `hemocube`, `hemocube.mcp`.

Other manifests here that declare this name include `hemocube.app`, `company.server`, `start`.

Declared dependencies include `hemocube`, `hemocube.mcp`, `pg`, `sql`, `sql.pg`, `sql.sqlite`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["hemocube.app"] --> N1["hemocube.host"] --> N2["hemocube"]
```

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `pkg/host/host.blood` · 5 matches

## Read the implementation

Source `hemocube/pkg/host/host.blood:4`

```blood
pub struct Settings {
    /// `postgres://...`, or the path of a SQLite file.
    pub url: str,
    /// Whose rows to serve. Empty serves only cubes marked shared.
```

Source `hemocube/pkg/host/package.blood:1`

```blood
/// Serves a hemocube model from SQLite or Postgres over MCP.
Package {
    name: "hemocube.host"
    version: "0.1.0"
```

Source `hemocube/pkg/host/package.blood:5`

```blood
    caps: [.Clock, .Fs, .Net, .Random, .Stdio]
    deps: [
        Dep { name: "hemocube", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube.mcp", source: .Workspace, caps: [.Clock, .Stdio] }
```

## Verification

**Change impact.** Check the contract in `hemocube.app` when changing `hemocube.host`. A package test can pass while its caller still expects the earlier interface.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](10-hemocube-mcp.md)
