# retryer

Retry helper.

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e/package.json:1`. This page covers `apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e` at `d3fc2143434c`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e"] --> N2["package.json"] --> N3["retryer"]
```

## Dependency boundary

Declared dependencies include `tiny-backoff`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["retryer"] --> N1["tiny-backoff"]
```

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e/package.json:1`

```json
{
  "name": "retryer",
  "version": "3.2.1",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e/package.json:5`

```json
  "description": "Retry helper.",
  "scripts": {
    "test": "node --test"
  },
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__infra-dependent-e2e/package.json:9`

```json
  "dependencies": {
    "tiny-backoff": "^4.0.0"
  }
}
```

## Verification

Declared script names include `test`.

**Integration check.** Resolve `tiny-backoff` in the environment that builds `retryer`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](19-slugger.md)
