# drizzle-cube-plugin-eval-fixture

Tiny app used by the plugin evals: gives prompts a real Drizzle schema and typechecks skill output against the published drizzle-cube package.

Source `drizzle-cube-plugin/evals/fixtures/app/package.json:1`. This page covers `evals/fixtures/app` at `bb0a8f857ef8`.


```mermaid
flowchart TD
    N0["drizzle-cube-plugin source tree"] --> N1["evals/fixtures/app"] --> N2["package.json"] --> N3["drizzle-cube-plugin-eval-fixture"]
```

## Dependency boundary

Declared dependencies include `d3`, `drizzle-cube`, `drizzle-orm`, `express`, `fastify`, `hono`, `mysql2`, `postgres`, `react`, `react-dom`, `recharts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube-plugin-eval-fixture"] --> N1["d3"]
```

## Read the implementation

Source `drizzle-cube-plugin/evals/fixtures/app/package.json:1`

```json
{
  "name": "drizzle-cube-plugin-eval-fixture",
  "private": true,
  "type": "module",
```

Source `drizzle-cube-plugin/evals/fixtures/app/package.json:11`

```json
    "drizzle-cube": "^0.13.0",
    "drizzle-orm": "^0.45.0",
    "express": "^5.0.0",
    "fastify": "^5.0.0",
```

Source `drizzle-cube-plugin/evals/fixtures/app/package.json:21`

```json
  },
  "devDependencies": {
    "@types/express": "^5.0.0",
    "@types/node": "^20.0.0",
```

## Verification

Declared script names include `typecheck`.

**Integration check.** Resolve `d3` in the environment that builds `drizzle-cube-plugin-eval-fixture`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube-plugin](00-overview.md) · [Local index](README.md) · [Next chapter](02-drizzle-cube-plugin.md)
