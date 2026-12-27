# icelight

Icelight writes behavioral events and reads them through a separate Worker. The read side also stores dashboard definitions in D1. Those records describe charts. They do not contain the event history.

[All repositories](../../README.md) · [houston](../../houston/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Reading order

- [Start here — Product events on Iceberg](00-overview.md)
- [Source map and tests](01-architecture.md)

## Walkthroughs

- [Decide whether a write can be retried](08-delivery.md)
- [Follow a query through both read paths](09-read-contract.md)
- [Separate dashboard state, cache state and event history](10-state.md)
- [Verify the deployment one resource at a time](11-setup.md)

## Packages and workspaces

- [icelight](02-icelight.md) — `package.json`
- [@icelight/core](03-icelight-core.md) — `packages/core/package.json`
- [@icelight/sql-guard](04-icelight-sql-guard.md) — `packages/sql-guard/package.json`
- [event-ingest](05-event-ingest.md) — `workers/event-ingest/package.json`
- [query-api](06-query-api.md) — `workers/query-api/package.json`
- [query-api-ui](07-query-api-ui.md) — `workers/query-api/ui/package.json`
