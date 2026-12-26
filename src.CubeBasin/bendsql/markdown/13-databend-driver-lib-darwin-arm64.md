# @databend-driver/lib-darwin-arm64

Distributes the native Databend binding for lib-darwin-arm64. Match the operating system, processor and runtime before debugging a connection.

Source `bendsql/bindings/nodejs/npm/darwin-arm64/package.json:1`. This page covers `bindings/nodejs/npm/darwin-arm64` at `e01f9b1a7e28`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/nodejs/npm/darwin-arm64"] --> N2["package.json"] --> N3["@databend-driver/lib-darwin-arm64"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@databend-driver/lib-darwin-arm64"] --> N1["Build inputs"] --> N2["package.json"]
```

## Read the implementation

Source `bendsql/bindings/nodejs/npm/darwin-arm64/package.json:1`

```json
{
  "name": "@databend-driver/lib-darwin-arm64",
  "repository": "https://github.com/databendlabs/bendsql.git",
  "version": "0.35.0",
```

Source `bendsql/bindings/nodejs/npm/darwin-arm64/package.json:7`

```json
  ],
  "cpu": [
    "arm64"
  ],
```

Source `bendsql/bindings/nodejs/npm/darwin-arm64/package.json:13`

```json
    "databend-driver.darwin-arm64.node"
  ],
  "license": "Apache-2.0",
  "engines": {
```

## Verification

**Scope check.** Use `bindings/nodejs/npm/darwin-arm64/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](14-databend-driver-lib-darwin-x64.md)
