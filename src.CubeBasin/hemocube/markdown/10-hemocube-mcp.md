# hemocube.mcp

Exposes model operations through the Model Context Protocol.

Source `hemocube/pkg/mcp/package.blood:1`. This page covers `pkg/mcp` at `e67e6217b0ad`.

## Where the code lives

`pkg/mcp/mcp.blood`.

Selected declarations and module names in source order include `tools_json`, `Reply`, `call_tool`, `handle`, `serve`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["pkg/mcp"] --> N2["package.blood"] --> N3["hemocube.mcp"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `hemocube`.

Other manifests here that declare this name include `company.web`, `hemocube.host`, `hemocube.tests`.

Declared dependencies include `hemocube`, `jsonrpc`, `sql`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["company.web"] --> N1["hemocube.mcp"] --> N2["hemocube"]
```

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `pkg/mcp/mcp.blood` · 16 matches

## Read the implementation

Source `hemocube/pkg/mcp/mcp.blood:5`

```blood
pub const MAX_LINE: u64 = 1048576

const VERSION: str = "0.1.0"
const PROTOCOL: str = "2025-06-18"
```

Source `hemocube/pkg/mcp/mcp.blood:36`

```blood
pub struct Reply {
    pub text: str,
    pub failed: bool,
}
```

Source `hemocube/pkg/mcp/mcp.blood:42`

```blood
pub fn call_tool(m: hemocube.Model, scope: hemocube.Scope, name: str, args: std.json.Value) -> Option<Reply> needs { sql.Db, std.sys.Clock } {
    match name {
        "discover" => .Some(discover(m, args))
        "describe" => .Some(describe(m, args))
```

## Verification

**Change impact.** Check the contract in `company.web` when changing `hemocube.mcp`. A package test can pass while its caller still expects the earlier interface.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](11-hemocube-tests.md)
