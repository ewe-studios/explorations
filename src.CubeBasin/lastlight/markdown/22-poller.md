# poller

Polling helper.

Source `lastlight/apps/evals/datasets/fix/repos/fix__flaky-promoted/package.json:1`. This page covers `apps/evals/datasets/fix/repos/fix__flaky-promoted` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/fix/repos/fix__flaky-promoted/src/poll.js`.

Selected declarations and module names in source order include `pollUntil`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos/fix__flaky-promoted"] --> N2["package.json"] --> N3["poller"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["poller"] --> N1["Selected code"] --> N2["poll.js"]
```

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/datasets/fix/repos/fix__flaky-promoted/src/poll.js` · 1 matches

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos/fix__flaky-promoted/src/poll.js:2`

```js
export async function pollUntil(check, { intervalMs = 10, timeoutMs = 200 } = {}) {
  const deadline = Date.now() + timeoutMs;
  for (;;) {
    if (await check()) return true;
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__flaky-promoted/package.json:1`

```json
{
  "name": "poller",
  "version": "2.1.0",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__flaky-promoted/package.json:5`

```json
  "description": "Polling helper.",
  "scripts": {
    "test": "node --test"
  },
```

## Verification

Start with `apps/evals/datasets/fix/repos/fix__flaky-promoted/test/poll.test.js`.

Declared script names include `test`.

**Scope check.** Use `apps/evals/datasets/fix/repos/fix__flaky-promoted/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](23-poller.md)
