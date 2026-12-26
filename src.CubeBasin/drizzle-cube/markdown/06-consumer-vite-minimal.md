# consumer-vite-minimal

Exercises the published library from a separate consumer environment. Check its dependency list when a build succeeds inside the library but fails in consumer-vite-minimal.

Source `drizzle-cube/consumers/vite-minimal/package.json:1`. This page covers `consumers/vite-minimal` at `66e9366bb507`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["consumers/vite-minimal"] --> N2["package.json"] --> N3["consumer-vite-minimal"]
```

## Dependency boundary

Declared dependencies include `react`, `react-dom`, `recharts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["consumer-vite-minimal"] --> N1["react"]
```

## Read the implementation

Source `drizzle-cube/consumers/vite-minimal/package.json:1`

```json
{
  "name": "consumer-vite-minimal",
  "private": true,
  "type": "module",
```

Source `drizzle-cube/consumers/vite-minimal/package.json:9`

```json
  "scripts": {
    "check": "tsc -p . && vite build"
  },
  "dependencies": {
```

Source `drizzle-cube/consumers/vite-minimal/package.json:17`

```json
  "devDependencies": {
    "vite": "^8.0.0",
    "@vitejs/plugin-react": "^6.0.0",
    "typescript": "^7.0.0",
```

## Verification

Declared script names include `check`.

**Integration check.** Resolve `react` in the environment that builds `consumer-vite-minimal`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](07-consumer-vite-react18.md)
