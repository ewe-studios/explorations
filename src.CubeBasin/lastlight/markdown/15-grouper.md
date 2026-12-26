# grouper

Grouping helper.

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-version/package.json:1`. This page covers `apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-version` at `d3fc2143434c`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-ve"] --> N2["package.json"] --> N3["grouper"]
```

## Dependency boundary

Declared dependencies include `tiny-group`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["grouper"] --> N1["tiny-group"]
```

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-version/package.json:1`

```json
{
  "name": "grouper",
  "version": "1.0.0",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-version/package.json:6`

```json
  "engines": {
    "node": ">=22"
  },
  "scripts": {
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__env-mismatch-node-version/package.json:11`

```json
  },
  "dependencies": {
    "tiny-group": "^2.0.0"
  }
```

## Verification

Declared script names include `test`.

**Integration check.** Resolve `tiny-group` in the environment that builds `grouper`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](16-poller.md)
