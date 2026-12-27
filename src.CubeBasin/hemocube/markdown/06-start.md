# start

Introduces the minimal example model for the Blood planner.

Source `hemocube/examples/start/package.blood:1`. This page covers `examples/start` at `e67e6217b0ad`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["examples/start"] --> N2["package.blood"] --> N3["start"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `hemocube`, `hemocube.host`.

Declared dependencies include `hemocube`, `hemocube.host`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["start"] --> N1["hemocube"]
```

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `examples/start/main.blood` · 3 matches
- `examples/start/shop.sql` · 2 matches

## Read the implementation

Source `hemocube/examples/start/package.blood:1`

```blood
Package {
    name: "start"
    entry: "start.main"
```

Source `hemocube/examples/start/package.blood:4`

```blood
    caps: [.Clock, .Fs, .Net, .Random, .Stdio]
    deps: [
        Dep { name: "hemocube", source: .Workspace, caps: [.Clock] }
```

Source `hemocube/examples/start/package.blood:7`

```blood
        Dep { name: "hemocube.host", source: .Workspace, caps: [.Clock, .Fs, .Net, .Random, .Stdio] }
    ]
}
```

## Verification

**Integration check.** Resolve `hemocube` in the environment that builds `start`. Record the version before comparing results across deployments.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](07-hemocube.md)
