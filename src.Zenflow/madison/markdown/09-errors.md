# Translate failures for an operator

@madison/errors lives in `packages/errors`. The package exports error classification and readable fixes. The job failure helper maps patterns to messages and supplies a fallback.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["packages/errors"] --> N0_2["src/job-error.ts"]
```

## Trace the boundary

The production dependency list contains no direct @madison package. Check the entry point for the local modules it loads.

`madison/packages/errors/package.json:1`

```json
{
  "name": "@madison/errors",
  "version": "0.0.0",
  "private": true,
  "description": "What a person reads when something fails: the error id, the plain text, the server log line, and the list of private patterns for the leak tests. No dependencies: every app and the cloud Worker use it.",
  "type": "module",
```


`madison/packages/errors/src/job-error.ts:32`

```ts
export const jobFailureWords = (error: string): string => FAILURES.find(([pattern]) => pattern.test(error))?.[1] ?? NOT_FINISHED;
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** Different underlying failures can yield one fallback message. Retain the original error when investigating.

`madison/packages/errors/package.json:7`

```json
  "sideEffects": false,
  "exports": {
    ".": "./src/index.ts",
    "./anthropic-key": "./src/anthropic-key.ts",
    "./leaks": "./src/leaks.ts",
    "./redact": "./src/redact-url-secrets.ts"
  },
  "scripts": {
    "test": "vitest run",
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Keep business logic portable](08-core.md)

Next · [Construct a job prompt](10-jobs.md)
