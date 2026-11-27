# Reads, caching, and long polls

The read path has three reuse layers. `ReadPath` is the Durable Object's storage-read coordinator. It shares identical reads of SQLite or R2. The edge cache reuses complete responses. Long-poll pre-caching turns an append into one origin read for many waiting clients. Correct cache exclusion protects tail freshness and private streams.

## Ordinary reads

`readStream` supports `head`, `now`, and `offset` modes. `HEAD` returns metadata with `Cache-Control: no-store`. `offset=now` returns an empty body at the current tail. Clients use it to establish a live position without downloading history. JavaScript Object Notation streams return `[]`; other streams return zero bytes. An ordinary offset read uses a 262,144-byte target.

```ts
// packages/server/src/http/v1/streams/read/index.ts:74-92
if (mode === "now") {
  const nextOffsetHeader = await ctx.encodeOffset(streamId, meta, meta.tail_offset);
  const headers = baseHeaders({
    "Content-Type": meta.content_type,
    [HEADER_STREAM_NEXT_OFFSET]: nextOffsetHeader,
    [HEADER_STREAM_UP_TO_DATE]: "true",
  });
  if (meta.closed === 1) headers.set(HEADER_STREAM_CLOSED, "true");
  applyExpiryHeaders(headers, meta);
  headers.set("Cache-Control", "no-store");

  const body = isJsonContentType(meta.content_type) ? emptyJsonArray() : new ArrayBuffer(0);

  return {
    status: 200,
    headers,
    body,
  };
}
```

An offset read resolves the token, selects a storage tier, and builds `Stream-Next-Offset`. It adds `Stream-Up-To-Date` only when the returned chunk reaches the tail. It adds `Stream-Closed` only when the stream is closed and that chunk reaches the tail. The entity tag contains stream identifier, start, end, and closed state. A matching `If-None-Match` returns 304 with no body.

Default cache control for a non-expiring stream is `public, max-age=60, stale-while-revalidate=300`. An expiring stream instead returns `public, max-age=N`, where `N` is the smaller of 60 and whole seconds remaining. It does not include stale-while-revalidate. An expired stream uses `no-store`.

## Object-level read reuse

`ReadPath` maintains two maps. `recentReads` holds successful results for 100 milliseconds. `inFlightReads` holds promises for active reads. Both have 1,000-entry limits. The key includes stream, tail, closed state, offset, and chunk size.

```ts
// packages/server/src/http/v1/streams/read/path.ts:54-90
async readFromOffset(
  streamId: string,
  meta: StreamMeta,
  offset: number,
  maxChunkBytes: number,
): Promise<ReadResult> {
  const key = this.readKey(streamId, meta, offset, maxChunkBytes);
  const cached = this.recentReads.get(key);
  const now = Date.now();
  if (cached) {
    if (cached.expiresAt > now) return cached.result;
    this.recentReads.delete(key);
  }

  const existing =
    this.inFlightReads.size < MAX_IN_FLIGHT_READS ? this.inFlightReads.get(key) : undefined;
  if (existing) return await existing;

  const pending = this.readFromOffsetInternal(streamId, meta, offset, maxChunkBytes).then(
    (result) => {
      if (!result.error && this.recentReads.size < MAX_RECENT_READS) {
        this.recentReads.set(key, { result, expiresAt: Date.now() + COALESCE_CACHE_MS });
      }
      return result;
    },
  );

  if (this.inFlightReads.size < MAX_IN_FLIGHT_READS) {
    this.inFlightReads.set(key, pending);
  }

  try {
    return await pending;
  } finally {
    this.inFlightReads.delete(key);
  }
}
```

The key prevents a stale result from being reused after a tail change. Errors are not stored in the recent-result map. Every caller still receives the result of a shared in-flight operation. This reduces duplicate SQLite or R2 work during a simultaneous read burst.

The recent map also reuses successful reads that arrive just after an earlier read completes. It covers back-to-back requests at an unchanged tail, including staggered long-poll releases. At either map's 1,000-entry capacity, new work skips that map. Those callers perform independent storage reads instead of sharing.

## Hot and cold selection

`segment_start` is the absolute position where the current hot SQLite segment begins. An offset at or after `segment_start` reads hot operations. An earlier offset requires a lookup among immutable historical R2 segments. A covering segment selects R2. A segment boundary can produce an empty gap result. Missing or damaged objects produce server errors.

One response comes from one tier. A reader crosses a tier boundary by following `Stream-Next-Offset`. The next token identifies the next `read_seq` or hot segment. This avoids merging two storage formats in one response.

Segment coverage excludes the segment's end offset. At a boundary, the gap result has `Stream-Up-To-Date: false` and keeps the same absolute position. Its returned token names the next segment with relative position zero. The following read therefore advances into that segment instead of stopping on the empty boundary.

```mermaid
flowchart TD
    A[Resolved offset] --> B{R2 configured and offset before segment_start?}
    B -->|No| H[Read hot SQLite operations]
    B -->|Yes| C[Find covering segment with end after offset]
    C -->|Found| R[Read R2 segment]
    C -->|Missing| M{Another segment starts at offset?}
    M -->|Yes| G[Return empty gap with next segment token]
    M -->|No| E[500 SEGMENT_UNAVAILABLE]
    H --> O[Return body and continuation]
    R --> O
    G --> O
```

Hot reads use pages of up to 200 operation rows. Binary reads can slice an operation at a byte offset. JavaScript Object Notation reads rebuild an array from complete messages. Each R2 operation has a four-byte length prefix followed by its payload. R2 reads decode those records and apply the same chunk target. [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md) gives the complete segment format.

## Edge response caching

The edge cache uses the full request address as its key. `X-Debug-Coalesce` is a diagnostic bypass header. Its presence excludes that `GET` from edge caching and coalescing so a developer can observe an independent origin read. Other methods do not participate. A request with `Cache-Control: no-cache` or `no-store` bypasses lookup. A hit returns the cached response with `X-Cache: HIT`. Entity tag revalidation can return 304 at the edge.

Storage rules are selective.

```ts
// packages/server/src/http/middleware/cache.ts:63-83
export function storeInEdgeCache(
  waitUntil: (p: Promise<unknown>) => void,
  cacheUrl: string,
  isLongPoll: boolean,
  streamMeta: StreamMeta | null,
  url: URL,
  wrapped: Response,
): boolean {
  const cc = wrapped.headers.get("Cache-Control") ?? "";
  const atTail = wrapped.headers.get(HEADER_STREAM_UP_TO_DATE) === "true";
  // Don't cache responses at bare URLs for streams with a reader key.
  // Without this guard, an authenticated client without ?rk would populate
  // a cache entry at a guessable URL that anyone could then hit.
  const hasReaderKey = streamMeta?.readerKey;
  const urlHasRk = url.searchParams.has("rk");
  if (!cc.includes("no-store") && (!atTail || isLongPoll) && !(hasReaderKey && !urlHasRk)) {
    waitUntil(caches.default.put(cacheUrl, wrapped.clone()));
    return true;
  }
  return false;
}
```

A plain at-tail response is not cached because a later append changes the correct result. A historical response is immutable and can be cached.

A long-poll response carries a cursor in `Stream-Cursor`. The cursor is a query parameter, so it is part of the full cache address. Response generation advances a current or future client cursor to the next 20-second interval. The next poll therefore uses a new address instead of reusing a stale at-tail loop. A private reader-key stream cannot populate a cache entry at a bare address.

The edge also coalesces concurrent identical misses through its own `inFlight` promise map. `MAX_IN_FLIGHT` is 100,000. A cacheable response remains in that map for 200 milliseconds after resolution. This covers the gap before the asynchronous `caches.default.put()` completes. A non-cacheable response is removed immediately.

## Long-poll behavior

A long poll requires an explicit offset. It first attempts an ordinary read. Available data returns immediately with status 200 and `Cache-Control: public, max-age=20`. This differs from a plain at-tail read because the response cursor changes the next poll's cache address. The 20-second lifetime matches the cursor interval. No data parks a waiter for four seconds. A timeout returns 204 with `Cache-Control: no-store`.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:363-379
const doneWait = ctx.timing?.start("longpoll.wait");
const timedOut = await ctx.longPoll.waitForData(offset, url.toString(), LONG_POLL_TIMEOUT_MS);
doneWait?.();
const current = await ctx.getStream(streamId);
if (!current) return errorResponse(404, ErrorCode.STREAM_NOT_FOUND, "stream not found");

if (timedOut) {
  const headers = buildLongPollHeaders({
    meta: current,
    nextOffsetHeader: await ctx.encodeTailOffset(streamId, current),
    upToDate: true,
    closedAtTail: current.closed === 1 && current.tail_offset === offset,
    cursor: generateResponseCursor(url.searchParams.get("cursor")),
  });
  headers.set("Cache-Control", "no-store");
  return new Response(null, { status: 204, headers });
}
```

A closed stream at the tail returns 204 immediately. The waiter queue holds at most 10,000 entries. At capacity, a new request returns the same 204 timeout response immediately, without waiting four seconds. The client can retry with the returned tail and cursor.

## Pre-cache and stagger after an append

Before waking long polls, the writer finds unique ready waiter addresses. It reads each requested offset and stores a cacheable response in the platform edge cache through `caches.default.put`. `buildPreCacheResponse` sets a 20-second lifetime and an entity tag. Only then does `longPoll.notify` run.

The full append order is pre-cache preparation, ordered storage statements, waiter notification, live broadcasts, then rotation and fan-out scheduling. The write-lifecycle excerpt begins at storage execution, after the pre-cache loop. The two documents therefore describe adjacent parts of one sequence.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:114-148
notify(newTail: number, staggerMs = 0): void {
  // Single-pass partition: split into ready vs remaining
  const ready: Waiter[] = [];
  const remaining: Waiter[] = [];
  for (const w of this.waiters) {
    if (newTail > w.offset) {
      ready.push(w);
    } else {
      remaining.push(w);
    }
  }
  this.waiters = remaining;

  if (staggerMs <= 0 || ready.length <= 1) {
    for (const waiter of ready) {
      clearTimeout(waiter.timer);
      waiter.resolve({ timedOut: false });
    }
    return;
  }

  // Resolve first waiter immediately (the "scout") so its Worker
  // caches the response before the rest reconnect.
  clearTimeout(ready[0].timer);
  ready[0].resolve({ timedOut: false });

  // Spread remaining over [0, staggerMs] random window.
  for (let i = 1; i < ready.length; i++) {
    const delay = Math.random() * staggerMs;
    setTimeout(() => {
      clearTimeout(ready[i].timer);
      ready[i].resolve({ timedOut: false });
    }, delay);
  }
}
```

`LONGPOLL_STAGGER_MS` sets the default stagger to 100 milliseconds. The first waiter is the scout. Its response can reach the edge cache before the others arrive. Pre-caching is the stronger mechanism because the writer has already stored responses for known waiter addresses.

```mermaid
sequenceDiagram
    participant W as Writer
    participant D as StreamDO
    participant C as Edge cache
    participant R1 as Scout reader
    participant RN as Other readers
    W->>D: Commit append
    D->>D: Read ready waiter offsets
    D->>C: Store long-poll responses
    D->>R1: Resolve immediately
    D->>RN: Resolve over 100 milliseconds
    R1->>C: Read cached or origin response
    RN->>C: Reuse cached response
```

**Aha:** Long-poll scalability comes from response reuse, not from keeping promises cheaply. The writer prepares shared responses before releasing waiters. The stagger gives cache propagation extra time. Both mechanisms target the origin-request burst that follows an append.

## Related documents and next step

Read [Write lifecycle](04-write-lifecycle.md) for notification order. [Cloudflare cost controls](10-cloudflare-cost-controls.md) quantifies avoided work. Continue to [Realtime and hibernation](06-realtime-and-hibernation.md) for persistent live readers.

## Next document

Continue to [Realtime and hibernation](06-realtime-and-hibernation.md).
