# hemocube.app

Starts the Blood command-line application.

Source `hemocube/apps/hemocube/package.blood:1`. This page covers `apps/hemocube` at `e67e6217b0ad`.

## Where the code lives

`apps/hemocube/main.blood`.

Selected declarations and module names in source order include `main`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["apps/hemocube"] --> N2["package.blood"] --> N3["hemocube.app"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `hemocube`, `hemocube.file`, `hemocube.host`.

Declared dependencies include `hemocube`, `hemocube.file`, `hemocube.host`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["hemocube.app"] --> N1["hemocube"]
```

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `apps/hemocube/main.blood` · 2 matches

## Read the implementation

Source `hemocube/apps/hemocube/main.blood:3`

```blood
const USAGE: str = """
usage: hemocube MODEL.yaml

Serves an Ossie semantic model to an agent, as an MCP server on stdin and stdout.
```

Source `hemocube/apps/hemocube/main.blood:13`

```blood
pub fn main() -> u8 fails { std.sys.IoError } {
    provide { std.sys.Host } {
        let args = std.os.args()
        let .Some(url) = std.sys.Env.var("HEMOCUBE_DB") else {
```

Source `hemocube/apps/hemocube/package.blood:1`

```blood
Package {
    name: "hemocube.app"
    entry: "hemocube.app.main"
```

## Verification

**Integration check.** Resolve `hemocube` in the environment that builds `hemocube.app`. Record the version before comparing results across deployments.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](03-company-server.md)
