# @databend-driver/lib-linux-arm64-musl

Distributes the native Databend binding for lib-linux-arm64-musl. Match the operating system, processor and runtime before debugging a connection.

Source `bendsql/bindings/nodejs/npm/linux-arm64-musl/package.json:1`. This page covers `bindings/nodejs/npm/linux-arm64-musl` at `e01f9b1a7e28`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/nodejs/npm/linux-arm64-musl"] --> N2["package.json"] --> N3["@databend-driver/lib-linux-arm64-musl"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@databend-driver/lib-linux-arm64-musl"] --> N1["Build inputs"] --> N2["package.json"]
```

## Read the implementation

Source `bendsql/bindings/nodejs/npm/linux-arm64-musl/package.json:1`

```json
{
  "name": "@databend-driver/lib-linux-arm64-musl",
  "repository": "https://github.com/databendlabs/bendsql.git",
  "version": "0.35.0",
```

Source `bendsql/bindings/nodejs/npm/linux-arm64-musl/package.json:8`

```json
  "cpu": [
    "arm64"
  ],
  "main": "databend-driver.linux-arm64-musl.node",
```

Source `bendsql/bindings/nodejs/npm/linux-arm64-musl/package.json:15`

```json
  "license": "Apache-2.0",
  "engines": {
    "node": ">= 10"
  },
```

## Verification

**Scope check.** Use `bindings/nodejs/npm/linux-arm64-musl/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](17-databend-driver-lib-linux-x64-gnu.md)
