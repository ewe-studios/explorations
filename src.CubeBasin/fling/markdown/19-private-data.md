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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @nearform/fling](05-nearform-fling.md) · `devDependencies` · `^0.13.0`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `examples/site-servers/private-data/server.ts` · 6 matches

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
