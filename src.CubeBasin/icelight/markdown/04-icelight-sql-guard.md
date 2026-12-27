# @icelight/sql-guard

Checks submitted query text before the raw endpoint calls Basin. A valid read can still select rows outside a tenant.

Source `icelight/packages/sql-guard/package.json:1`. This page covers `packages/sql-guard` at `901cfdc5e6c8`.

## Distinguish the library policy from the deployed policy

The defaults allow a maximum string length of 10000 and leave the numeric limit unset. The query route overrides the length, requires a limit on nonaggregate queries and caps the limit. The guard merges options before applying checks.

Source `icelight/packages/sql-guard/src/validator.ts:35`

```ts
const DEFAULT_CONFIG: SqlGuardConfig = {
  selectOnly: true,
  maxQueryLength: 10000,
  blockDangerousFunctions: true,
  maxLimit: undefined,
  requireLimitForNonAggregated: false,
```

The parser identifies statements with the psql dialect and relaxed parsing. Empty text and multiple statements fail. The return object can include the detected statement type, limit and aggregate flag. A statement that passes classification still needs authorization for the table and columns.

Source `icelight/packages/sql-guard/src/validator.ts:105`

```ts
  let statements: Result[];
  try {
    statements = identify(sql, { dialect: 'psql', strict: false });
  } catch (err) {
    return {
      valid: false,
```

For example, a permitted total across all rows could expose customer counts. Give the customer a named measure over a scoped table. Keep arbitrary statement submission behind its own administrative policy.

[Worked example](../../markdown/06-api.md)

## Where the code lives

`packages/sql-guard/src/index.ts`, `packages/sql-guard/src/validator.ts`, `packages/sql-guard/src/identifier.ts`.

Selected declarations and module names in source order include `SqlGuardConfig`, `ValidationResult`, `validateSql`, `isReadOnlyQuery`, `IdentifierValidationResult`, `IdentifierConfig`, `validateIdentifier`, `validateNamespace`, `validateQualifiedTableName`.


```mermaid
flowchart TD
    N0["icelight source tree"] --> N1["packages/sql-guard"] --> N2["package.json"] --> N3["@icelight/sql-guard"]
```

## Dependency boundary

Other manifests here that declare this name include `query-api`.

Declared dependencies include `sql-query-identifier`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["query-api"] --> N1["@icelight/sql-guard"] --> N2["sql-query-identifier"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [icelight / query-api](06-query-api.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/sql-guard/src/validator.ts` · 17 matches
- `packages/sql-guard/src/identifier.ts` · 13 matches

## Read the implementation

Source `icelight/packages/sql-guard/src/index.ts:2`

```ts
export {
  validateSql,
  isReadOnlyQuery,
  type SqlGuardConfig,
```

Source `icelight/packages/sql-guard/src/validator.ts:1`

```ts
import { identify, type Result, type StatementType } from 'sql-query-identifier';

/**
 * Configuration options for SQL validation
```

Source `icelight/packages/sql-guard/src/identifier.ts:4`

```ts
export interface IdentifierValidationResult {
  valid: boolean;
  error?: string;
  /** The sanitized identifier (quoted if necessary) */
```

## Verification

Declared script names include `build`, `typecheck`, `clean`.

**Change impact.** Check the contract in `query-api` when changing `@icelight/sql-guard`. A package test can pass while its caller still expects the earlier interface.

## Continue

[icelight](00-overview.md) · [Local index](README.md) · [Next chapter](05-event-ingest.md)
