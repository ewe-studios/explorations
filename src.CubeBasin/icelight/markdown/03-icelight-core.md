# @icelight/core

Validates event shape and maps identifiers, timestamps and nested properties to the stream schema. A batch shares its receipt time.

Source `icelight/packages/core/package.json:1`. This page covers `packages/core` at `901cfdc5e6c8`.

## Map the wire fields

| Input | Output | Rule |
|---|---|---|
| messageId | message_id | Generate a value if absent |
| userId and anonymousId | user_id and anonymous_id | Require at least one truthy identity |
| type | type | Accept track, identify, page, screen, group or alias |
| event and name | event and name | Keep event for track and name where present |
| properties, traits and context | Same three fields | Preserve nested values when present |
| timestamp | timestamp | Normalize or fall back to receipt time |
| sentAt | sent_at | Normalize or return null for an invalid string |
| Worker clock | received_at | Use one receipt instant per batch |

Source `icelight/packages/core/src/validation.ts:22`

```ts
  // Must have userId or anonymousId
  if (!e.userId && !e.anonymousId) {
    errors.push('Event must have either userId or anonymousId');
  }

  // Must have valid type
```

The validator returns multiple errors for a malformed object. The batch validator adds an array index. The validator checks presence for several fields. It cannot establish that a claimed user belongs to the sender. Enforce value types, lengths, allowed properties and tenant ownership before accepting sensitive events.

Source `icelight/packages/core/src/validation.ts:104`

```ts
export function toIsoString(value: string | number | Date | undefined | null): string | null {
  if (value === undefined || value === null) {
    return null;
  }
  if (typeof value === 'number') {
    // Convert Unix milliseconds to ISO string
```

An out-of-range numeric date can throw during conversion. A valid number measured in seconds can instead yield a plausible date near 1970. Enforce units before normalization. Preserve a rejection reason outside the analytics table.

[Worked example](../../markdown/02-events.md)

## Where the code lives

`packages/core/src/index.ts`, `packages/core/src/config.ts`, `packages/core/src/validation.ts`, `packages/core/src/event-schema.ts`.

Selected declarations and module names in source order include `IngestConfig`, `QueryConfig`, `PipelineConfig`, `DEFAULT_INGEST_CONFIG`, `DEFAULT_PIPELINE_CONFIG`, `ValidationResult`, `validateEvent`, `validateBatch`, `generateMessageId`, `toSnakeCase`, `toIsoString`, `flattenEvent`, `flattenBatch`.


```mermaid
flowchart TD
    N0["icelight source tree"] --> N1["packages/core"] --> N2["package.json"] --> N3["@icelight/core"]
```

## Dependency boundary

Other manifests here that declare this name include `event-ingest`, `query-api`.



```mermaid
flowchart TD
    N0["event-ingest"] --> N1["@icelight/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [icelight / event-ingest](05-event-ingest.md) · `dependencies` · `workspace:*`
- [icelight / query-api](06-query-api.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `packages/core/src/event-schema.ts` · 73 matches
- `packages/core/src/config.ts` · 16 matches
- `packages/core/src/validation.ts` · 11 matches

## Read the implementation

Source `icelight/packages/core/src/index.ts:2`

```ts
export type {
  EventType,
  EventContext,
  PageContext,
```

Source `icelight/packages/core/src/config.ts:5`

```ts
export interface IngestConfig {
  /** Enable authentication (default: false) */
  authEnabled?: boolean;
  /** Allowed origins for CORS (default: ['*']) */
```

Source `icelight/packages/core/src/validation.ts:1`

```ts
import type { AnalyticsEvent, AnalyticsBatch, EventType, FlattenedEvent } from './event-schema.js';

const VALID_EVENT_TYPES: EventType[] = ['track', 'identify', 'page', 'screen', 'group', 'alias'];
```

## Verification

Declared script names include `build`, `typecheck`, `clean`.

**Change impact.** Check the contract in `event-ingest` when changing `@icelight/core`. A package test can pass while its caller still expects the earlier interface.

## Continue

[icelight](00-overview.md) · [Local index](README.md) · [Next chapter](04-icelight-sql-guard.md)
