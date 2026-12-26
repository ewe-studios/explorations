# daterange

Tiny date-range utility.

Source `lastlight/apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/package.json:1`. This page covers `apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/scripts/lint.mjs`, `apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/src/date-range.ts`.

Selected declarations and module names in source order include `inclusiveDayCount`, `eachDay`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/code-fix/repos/codefix__date-range-off-b"] --> N2["package.json"] --> N3["daterange"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["daterange"] --> N1["Selected code"] --> N2["lint.mjs"]
```

## Read the implementation

Source `lastlight/apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/scripts/lint.mjs:7`

```mjs
import { readdirSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
```

Source `lastlight/apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/src/date-range.ts:5`

```ts
const MS_PER_DAY = 24 * 60 * 60 * 1000;

/**
 * Number of whole days covered by the INCLUSIVE range [start, end].
```

Source `lastlight/apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/scripts/lint.mjs:11`

```mjs
const srcDir = join(dirname(fileURLToPath(import.meta.url)), "..", "src");
const problems = [];
for (const name of readdirSync(srcDir)) {
  if (!name.endsWith(".ts")) continue;
```

## Verification

Start with `apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/test/date-range.test.ts`.

Declared script names include `test`, `lint`, `check`.

**Scope check.** Use `apps/evals/datasets/code-fix/repos/codefix__date-range-off-by-one/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](15-grouper.md)
