# poller

Polling helper.

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__flaky-promoted/package.json:1`. This page covers `apps/evals/datasets/fix/repos-head/fix__flaky-promoted` at `d3fc2143434c`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos-head/fix__flaky-promoted"] --> N2["package.json"] --> N3["poller"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["poller"] --> N1["Build inputs"] --> N2["package.json"]
```

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__flaky-promoted/package.json:1`

```json
{
  "name": "poller",
  "version": "2.1.0",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__flaky-promoted/package.json:5`

```json
  "description": "Polling helper.",
  "scripts": {
    "test": "node --test"
  },
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__flaky-promoted/package.json:9`

```json
  "devDependencies": {
    "tap-reporter": "^5.0.0"
  }
}
```

## Verification

Declared script names include `test`.

**Scope check.** Use `apps/evals/datasets/fix/repos-head/fix__flaky-promoted/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](17-poller.md)
