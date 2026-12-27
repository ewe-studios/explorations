# grouper

Grouping helper.

Source `lastlight/apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/package.json:1`. This page covers `apps/evals/datasets/fix/repos/fix__env-mismatch-node-version` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/src/group.js`.

Selected declarations and module names in source order include `groupBy`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos/fix__env-mismatch-node-version"] --> N2["package.json"] --> N3["grouper"]
```

## Dependency boundary

Declared dependencies include `tiny-group`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["grouper"] --> N1["tiny-group"]
```

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/src/group.js` · 1 matches

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/src/group.js:2`

```js
export function groupBy(items, keyFn) {
  return Object.groupBy(items, keyFn);
}
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/package.json:1`

```json
{
  "name": "grouper",
  "version": "1.0.0",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/package.json:6`

```json
  "engines": {
    "node": ">=22"
  },
  "scripts": {
```

## Verification

Start with `apps/evals/datasets/fix/repos/fix__env-mismatch-node-version/test/group.test.js`.

Declared script names include `test`.

**Integration check.** Resolve `tiny-group` in the environment that builds `grouper`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](22-poller.md)
