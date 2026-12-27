# retryer

Retry helper.

Source `lastlight/apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/package.json:1`. This page covers `apps/evals/datasets/fix/repos/fix__infra-dependent-e2e` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/src/retry.js`.

Selected declarations and module names in source order include `retry`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos/fix__infra-dependent-e2e"] --> N2["package.json"] --> N3["retryer"]
```

## Dependency boundary

Declared dependencies include `tiny-backoff`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["retryer"] --> N1["tiny-backoff"]
```

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/src/retry.js` · 1 matches

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/src/retry.js:2`

```js
export async function retry(fn, { attempts = 3, delayMs = 0 } = {}) {
  let last;
  for (let i = 0; i < attempts; i++) {
    try {
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/package.json:1`

```json
{
  "name": "retryer",
  "version": "3.2.1",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/package.json:5`

```json
  "description": "Retry helper.",
  "scripts": {
    "test": "node --test"
  },
```

## Verification

Start with `apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/e2e/smoke.test.js`, `apps/evals/datasets/fix/repos/fix__infra-dependent-e2e/test/retry.test.js`.

Declared script names include `test`.

**Integration check.** Resolve `tiny-backoff` in the environment that builds `retryer`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](25-slugger.md)
