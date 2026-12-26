# private-data

Demonstrates the private data site server. Keep its example data separate from the shared site service.

Source `fling/examples/site-servers/private-data/package.json:1`. This page covers `examples/site-servers/private-data` at `22f3b9d0bb80`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["examples/site-servers/private-data"] --> N2["package.json"] --> N3["private-data"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["private-data"] --> N1["Build inputs"] --> N2["package.json"]
```

## Read the implementation

Source `fling/examples/site-servers/private-data/package.json:1`

```json
{
  "private": true,
```

Source `fling/examples/site-servers/private-data/package.json:3`

```json
  "type": "module",
  "devDependencies": {
```

Source `fling/examples/site-servers/private-data/package.json:6`

```json
    "@types/node": "^24.0.0"
  }
```

## Verification

**Scope check.** Use `examples/site-servers/private-data/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](20-workshop-quote.md)
