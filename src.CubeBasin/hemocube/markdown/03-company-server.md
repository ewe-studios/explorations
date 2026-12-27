# company.server

Serves the company example through a separate application.

Source `hemocube/examples/company-server/package.blood:1`. This page covers `examples/company-server` at `e67e6217b0ad`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["examples/company-server"] --> N2["package.blood"] --> N3["company.server"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `company`, `hemocube`, `hemocube.host`.

Declared dependencies include `company`, `hemocube`, `hemocube.host`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["company.server"] --> N1["company"]
```

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `examples/company-server/main.blood` · 1 matches

## Read the implementation

Source `hemocube/examples/company-server/package.blood:1`

```blood
Package {
    name: "company.server"
    entry: "company.server.main"
```

Source `hemocube/examples/company-server/package.blood:4`

```blood
    caps: [.Clock, .Env, .Fs, .Net, .Random, .Stdio]
    deps: [
        Dep { name: "company", source: .Workspace, caps: [.Clock] }
```

Source `hemocube/examples/company-server/package.blood:7`

```blood
        Dep { name: "hemocube", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube.host", source: .Workspace, caps: [.Clock, .Fs, .Net, .Random, .Stdio] }
    ]
```

## Verification

**Integration check.** Resolve `company` in the environment that builds `company.server`. Record the version before comparing results across deployments.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](04-company-web.md)
