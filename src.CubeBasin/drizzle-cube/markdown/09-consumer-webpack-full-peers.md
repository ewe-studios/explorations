# consumer-webpack-full-peers

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-webpack-full-peers.

Source `drizzle-cube/consumers/webpack-full-peers/package.json:1`. This page covers `consumers/webpack-full-peers` at `66e9366bb507`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/webpack-full-peers"] --> N2["package.json"] --> N3["consumer-webpack-full-peers"]
```

## Dependency boundary

Declared dependencies include `react`, `react-dom`, `recharts`, `@nivo/heatmap`, `@xyflow/react`, `elkjs`, `exceljs`, `modern-screenshot`, `react-grid-layout`, `react-is`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-webpack-full-peers"] --> N1["react"]
```

## Read the implementation

Source `drizzle-cube/consumers/webpack-full-peers/package.json:1`

```json
{
  "name": "consumer-webpack-full-peers",
  "private": true,
  "type": "module",
```

Source `drizzle-cube/consumers/webpack-full-peers/package.json:11`

```json
  },
  "dependencies": {
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
```

Source `drizzle-cube/consumers/webpack-full-peers/package.json:21`

```json
    "react-grid-layout": "^2.1.1",
    "react-is": "^19.0.0"
  },
  "devDependencies": {
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `react` in the environment that builds `consumer-webpack-full-peers`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](10-consumer-webpack-minimal.md)
