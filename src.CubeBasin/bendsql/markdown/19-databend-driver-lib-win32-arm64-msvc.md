# @databend-driver/lib-win32-arm64-msvc

Distributes the native Databend binding for lib-win32-arm64-msvc. Match the operating system, processor and runtime before debugging a connection.

Source `bendsql/bindings/nodejs/npm/win32-arm64-msvc/package.json:1`. This page covers `bindings/nodejs/npm/win32-arm64-msvc` at `e01f9b1a7e28`.


```mermaid
flowchart TD
    N0["bendsql source tree"] --> N1["bindings/nodejs/npm/win32-arm64-msvc"] --> N2["package.json"] --> N3["@databend-driver/lib-win32-arm64-msvc"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@databend-driver/lib-win32-arm64-msvc"] --> N1["Build inputs"] --> N2["package.json"]
```

## Read the implementation

Source `bendsql/bindings/nodejs/npm/win32-arm64-msvc/package.json:1`

```json
{
  "name": "@databend-driver/lib-win32-arm64-msvc",
  "repository": "https://github.com/databendlabs/bendsql.git",
  "version": "0.35.0",
```

Source `bendsql/bindings/nodejs/npm/win32-arm64-msvc/package.json:7`

```json
  ],
  "cpu": [
    "arm64"
  ],
```

Source `bendsql/bindings/nodejs/npm/win32-arm64-msvc/package.json:13`

```json
    "databend-driver.win32-arm64-msvc.node"
  ],
  "license": "Apache-2.0",
  "engines": {
```

## Verification

**Scope check.** Use `bindings/nodejs/npm/win32-arm64-msvc/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[bendsql](00-overview.md) · [Local index](README.md) · [Next chapter](20-databend-driver-lib-win32-x64-msvc.md)
