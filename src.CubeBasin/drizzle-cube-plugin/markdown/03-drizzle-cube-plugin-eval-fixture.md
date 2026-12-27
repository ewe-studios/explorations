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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.13.0`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `evals/fixtures/app/golden/validate-query.ts` · 14 matches
- `evals/fixtures/app/src/schema.ts` · 8 matches
- `evals/fixtures/app/golden/cubes.ts` · 7 matches
- `evals/fixtures/app/src/db.ts` · 1 matches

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

[drizzle-cube-plugin](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
