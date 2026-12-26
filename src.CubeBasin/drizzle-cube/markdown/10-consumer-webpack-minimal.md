# consumer-webpack-minimal

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-webpack-minimal.

Source `drizzle-cube/consumers/webpack-minimal/package.json:1`. This page covers `consumers/webpack-minimal` at `66e9366bb507`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/webpack-minimal"] --> N2["package.json"] --> N3["consumer-webpack-minimal"]
```

## Dependency boundary

Declared dependencies include `react`, `react-dom`, `recharts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-webpack-minimal"] --> N1["react"]
```

## Read the implementation

Source `drizzle-cube/consumers/webpack-minimal/package.json:1`

```json
{
  "name": "consumer-webpack-minimal",
  "private": true,
  "type": "module",
```

Source `drizzle-cube/consumers/webpack-minimal/package.json:8`

```json
  },
  "scripts": {
    "check": "node webpack-check.mjs"
  },
```

Source `drizzle-cube/consumers/webpack-minimal/package.json:16`

```json
  },
  "devDependencies": {
    "webpack": "^5.100.0",
    "esbuild-loader": "^4.5.0",
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `react` in the environment that builds `consumer-webpack-minimal`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](02-drizzle-cube.md)
