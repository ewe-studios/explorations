# consumer-vite-react18

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-vite-react18.

Source `drizzle-cube/consumers/vite-react18/package.json:1`. This page covers `consumers/vite-react18` at `66e9366bb507`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/vite-react18"] --> N2["package.json"] --> N3["consumer-vite-react18"]
```

## Dependency boundary

Declared dependencies include `react`, `react-dom`, `recharts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-vite-react18"] --> N1["react"]
```

## Read the implementation

Source `drizzle-cube/consumers/vite-react18/package.json:1`

```json
{
  "name": "consumer-vite-react18",
  "private": true,
  "type": "module",
```

Source `drizzle-cube/consumers/vite-react18/package.json:9`

```json
  "scripts": {
    "check": "tsc -p . && vite build"
  },
  "dependencies": {
```

Source `drizzle-cube/consumers/vite-react18/package.json:17`

```json
  "devDependencies": {
    "vite": "^8.0.0",
    "@vitejs/plugin-react": "^6.0.0",
    "typescript": "^7.0.0",
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `react` in the environment that builds `consumer-vite-react18`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](08-consumer-vite-runtime.md)
