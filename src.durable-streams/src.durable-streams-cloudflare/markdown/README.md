# Durable Streams on Cloudflare exploration

This document set explains the Cloudflare implementation of **Durable Streams**, an external append-only stream protocol. The repository implements that protocol for Cloudflare Workers and Durable Objects, and adds publish-subscribe fan-out. An **estuary** is this repository's durable session stream that receives copies from source streams. This set covers the protocol, storage, realtime delivery, subscriptions, supporting packages, tests, and Cloudflare cost model. The implementation is authoritative when repository prose differs from code. It describes commit `9d4025ce20eabc121c79afb8ba23ccf91510bb44`.

Cloudflare terms used below: **R2** is Cloudflare object storage. **KV** is Cloudflare Key-Value storage. The **hot log** is recent stream data in an object's SQLite database. **Hibernation** lets an idle Durable Object leave memory while its accepted WebSockets remain open. The **edge bridge** is Worker code that translates between browser Server-Sent Events and the object's internal WebSocket.

## Reading path

| Order | Document | Main question |
|---:|---|---|
| 1 | [Overview](00-overview.md) | What does the repository provide? |
| 2 | [Repository map](01-repository-map.md) | Where does each package and file belong? |
| 3 | [System architecture](02-system-architecture.md) | How do requests cross the Worker and Durable Objects? |
| 4 | [Protocol and offsets](03-protocol-and-offsets.md) | What do clients send and receive? |
| 5 | [Write lifecycle](04-write-lifecycle.md) | How do create, append, close, and delete work? |
| 6 | [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) | How does the system avoid repeated origin reads? |
| 7 | [Realtime and hibernation](06-realtime-and-hibernation.md) | How do live readers stay connected while objects sleep? |
| 8 | [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md) | Where does stream data live? |
| 9 | [Producers, expiry, and errors](08-producers-expiry-and-errors.md) | How do retries and failures behave? |
| 10 | [Estuary publish and subscribe](09-estuary-publish-subscribe.md) | How does one append reach many session streams? |
| 11 | [Cloudflare cost controls](10-cloudflare-cost-controls.md) | Why does the design avoid continuous idle charges? |
| 12 | [Security and configuration](11-security-and-configuration.md) | Which settings and trust checks apply? |
| 13 | [Client, command line, and proxy](12-client-command-line-and-proxy.md) | How do users install and reach the service? |
| 14 | [Administration and demonstration](13-admin-and-demonstration.md) | How do the browser applications use streams? |
| 15 | [Testing, load, and operations](14-testing-load-and-operations.md) | What is tested and how is it operated? |
| 16 | [Critical assessment](15-critical-assessment.md) | Which limitations and defects matter? |
| 17 | [Glossary](16-glossary.md) | What do the technical terms mean? |

## System at a glance

```mermaid
flowchart LR
    C[Client] --> W[Worker edge]
    W -->|Remote procedure call| S[StreamDO]
    S --> Q[(SQLite hot log)]
    S -->|Rotated segments| R[(R2)]
    W -->|Internal WebSocket| S
    S --> B[StreamSubscribersDO]
    B --> E[Estuary StreamDO instances]
    W --> K[(KV registry)]
    W --> M[Analytics Engine]
```

A stream has one `StreamDO`. That object serializes mutations and stores the hot log. Old operations move into immutable R2 objects. The Worker authenticates requests and caches suitable responses. Live Server-Sent Events use an internal WebSocket. The Durable Object can hibernate between events. One `StreamSubscribersDO` exists per source stream. One `EstuaryDO` exists per estuary. The Worker also reads project settings from the KV registry and may write metrics to Analytics Engine.

```mermaid
sequenceDiagram
    participant C as Client
    participant W as Worker
    participant D as StreamDO
    participant S as SQLite
    participant R as R2
    C->>W: POST /v1/stream/project/events
    W->>W: Authenticate and authorize
    W->>D: routeStreamRequest
    D->>D: blockConcurrencyWhile
    D->>S: Ordered operation and metadata writes
    D-->>C: Stream-Next-Offset header
    D->>D: Notify live readers
    D->>R: Rotate when thresholds are met
```

## Source evidence

The package is an ECMAScript module workspace pinned to `pnpm@10.29.2`.

```json
// package.json:1-5
{
  "name": "durable-streams-root",
  "private": true,
  "packageManager": "pnpm@10.29.2",
  "scripts": {
```

The central limits show the main resource boundaries. They are code constants, not tuning suggestions. `MAX_CHUNK_BYTES` is the read target. `MAX_APPEND_BYTES` is the maximum append body. `OFFSET_WIDTH` is the width of each offset field. `SSE_RECONNECT_MS` is a declared reconnection hint. `LONG_POLL_TIMEOUT_MS` is the waiter timeout. `LONG_POLL_CACHE_SECONDS` is the cache lifetime for a long-poll result.

```ts
// packages/server/src/http/shared/limits.ts:1-6
export const MAX_CHUNK_BYTES = 256 * 1024;
export const MAX_APPEND_BYTES = 8 * 1024 * 1024;
export const OFFSET_WIDTH = 16;
export const SSE_RECONNECT_MS = 55_000;
export const LONG_POLL_TIMEOUT_MS = 4_000;
export const LONG_POLL_CACHE_SECONDS = 20;
```

The WebSocket upgrade uses the hibernation interface and stores resumable state on the socket.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:636-637
ctx.state.acceptWebSocket(server, [streamId]);
server.serializeAttachment(attachment);
```

**Aha:** The design separates a client-facing Server-Sent Events connection from the Durable Object connection. The edge bridge translates WebSocket messages into Server-Sent Events. This lets the object hibernate without asking browser clients to use a different protocol. Read [Realtime and hibernation](06-realtime-and-hibernation.md) and [Cloudflare cost controls](10-cloudflare-cost-controls.md) for the mechanism and its limits.

## Review and status conventions

References use repository-relative paths and one-based line numbers. Numeric limits come from implementation constants. Platform prices cite official Cloudflare pages and an access date. The [Critical assessment](15-critical-assessment.md) distinguishes demonstrated behavior from defects and stale configuration.

The source repository reached this commit on 2026-11-03. This exploration was written on 2026-11-24. Generated HyperText Markup Language mirrors the Markdown sources.

## Next document

Continue to the [Overview](00-overview.md) for the system purpose, package boundaries, and primary design decisions.
