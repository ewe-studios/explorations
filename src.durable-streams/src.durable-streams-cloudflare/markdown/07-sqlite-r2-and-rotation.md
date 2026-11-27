# SQLite, R2, and rotation

Each stream object has its own SQLite database. Recent operations stay in that database for fast ordered access. Threshold-based rotation writes older operations into one immutable object in R2, Cloudflare's object storage. Stream metadata decides which tier serves each offset.

Binary offsets are byte positions in the concatenated stream body. JavaScript Object Notation offsets count complete messages. `read_seq` is the monotonically increasing sequence number of a rotated segment. `segment_start` is the absolute position where the current hot segment begins.

## Four stream tables

The stream migration defines `stream_meta`, `producers`, `ops`, and `segments`. One object stores one stream, so operation and segment keys do not need a stream identifier column. Query methods accept `_streamId` for interface consistency, but several queries do not use it.

| Table | Key fields | Purpose |
|---|---|---|
| `stream_meta` | `stream_id`, content type, closed state, tail, `read_seq`, `segment_start`, counters, expiry | Current stream state and active hot-segment boundary |
| `producers` | `producer_id`, epoch, last sequence, last offset, update time | Retry suppression and producer fencing |
| `ops` | Start and end offsets, byte size, optional producer fields, body, creation time | Hot ordered log |
| `segments` | `read_seq`, R2 key, start and end, content type, size, message count, expiry | Cold object index |

```ts
// packages/server/src/storage/stream-do/schema.ts:42-60
export const streamMeta = sqliteTable("stream_meta", {
  stream_id: text("stream_id").primaryKey(),
  content_type: text("content_type").notNull(),
  closed: integer("closed").notNull().default(0),
  tail_offset: integer("tail_offset").notNull().default(0),
  read_seq: integer("read_seq").notNull().default(0),
  segment_start: integer("segment_start").notNull().default(0),
  segment_messages: integer("segment_messages").notNull().default(0),
  segment_bytes: integer("segment_bytes").notNull().default(0),
  last_stream_seq: text("last_stream_seq"),
  ttl_seconds: integer("ttl_seconds"),
  expires_at: integer("expires_at"),
  created_at: integer("created_at").notNull(),
  closed_at: integer("closed_at"),
  closed_by_producer_id: text("closed_by_producer_id"),
  closed_by_epoch: integer("closed_by_epoch"),
  closed_by_seq: integer("closed_by_seq"),
  public: integer("public").notNull().default(0),
});
```

`ops.start_offset` is the primary key. `segments.read_seq` is the primary key. The migration also adds indexes on operation start and segment start. A custom Drizzle blob type maps SQLite binary values to `ArrayBuffer`, avoiding a Node.js `Buffer` dependency.

## Hot append representation

A binary request creates one operation. A JavaScript Object Notation array creates one operation per value. Every operation stores its start, end, original byte size, body, and creation time. Producer fields are optional. `stream_seq` records a separate client-supplied, lexicographically ordered string. It detects stale mutations and is distinct from both the durable offset and producer sequence.

The same batch updates the stream tail and active segment counters. Closing adds closed time and optional producer attribution. A producer upsert joins the same statement list. `StreamDoStorage.batch` runs the statements in order inside the object's serialized write path.

There is no timer that groups separate append requests. The word batch means an ordered statement set for one request. `StreamDoStorage.batch()` awaits statements sequentially and does not provide rollback. Rotation also runs after each append, but it does nothing until a threshold is met.

## Hot read representation

The hot reader first looks for an operation containing the requested offset. A binary overlap is sliced. A JavaScript Object Notation overlap must begin exactly at a message boundary.

```ts
// packages/server/src/storage/stream-do/read.ts:26-53
if (offset > 0) {
  const overlap = await storage.selectOverlap(streamId, offset);

  if (overlap) {
    if (isJsonContentType(meta.content_type) && overlap.start_offset !== offset) {
      return {
        body: new ArrayBuffer(0),
        nextOffset: offset,
        upToDate: false,
        closedAtTail: false,
        hasData: false,
        writeTimestamp: 0,
        error: errorResponse(400, ErrorCode.INVALID_OFFSET, "invalid offset"),
      };
    }
    const sliceStart = offset - overlap.start_offset;
    const source = toUint8Array(overlap.body);
    const slice = source.slice(sliceStart);
    chunks.push({
      start_offset: offset,
      end_offset: overlap.end_offset,
      size_bytes: slice.byteLength,
      body: slice,
      created_at: overlap.created_at,
    });
    if (overlap.created_at > maxCreatedAt) maxCreatedAt = overlap.created_at;
  }
}
```

The reader then selects operations in pages of 200 rows. Its internal pagination cursor is the next absolute operation offset. This is unrelated to the time-derived cache cursor used by live reads. The reader stops at the 262,144-byte chunk target, a short page, or no cursor progress. A single operation can exceed that target when it is the first chunk. The append limit of eight mebibytes bounds that case.

Offset zero skips overlap lookup and begins the ordinary page query from the stream start.

JavaScript Object Notation bodies become an array. Binary bodies concatenate. `nextOffset` is the final operation end. `upToDate` compares that end with the tail. `writeTimestamp` is the latest operation creation time in the response.

## Rotation thresholds and trigger

Rotation runs after creation and append through `waitUntil`, the platform interface for background work after a response. Creation with no initial body finds an empty range and returns without rotation. A created stream with initial content can meet a threshold and rotate immediately. Closing sets `force: true`. Otherwise, rotation starts when either condition holds:

- `segment_messages >= SEGMENT_MAX_MESSAGES`, default 1,000.
- `segment_bytes >= SEGMENT_MAX_BYTES`, default 4,194,304 bytes.

The object has a `rotating` flag to prevent overlapping rotation attempts. Without an R2 binding, rotation always returns `rotated: false`.

```ts
// packages/server/src/http/v1/streams/shared/rotate.ts:33-48
if (!env.R2) return { rotated: false };

const meta = await storage.getStream(streamId);
if (!meta) return { rotated: false };

const shouldRotate =
  force || meta.segment_messages >= segmentMaxMessages || meta.segment_bytes >= segmentMaxBytes;
if (!shouldRotate) return { rotated: false };
// #endregion docs-rotate-check

const deleteOps = env.R2_DELETE_OPS !== "0" && !retainOps;

const segmentStart = meta.segment_start;
const segmentEnd = meta.tail_offset;

if (segmentEnd <= segmentStart) return { rotated: false };
```

The active range is `[segment_start, tail_offset)`. Empty ranges do not rotate. The function loads all operations in that range into memory to build one length-prefixed object. Default thresholds target at most 1,000 messages or 4,194,304 body bytes before rotation. One oversized append can exceed the byte target. The function verifies exact gapless coverage. A missing first operation, a gap, or an incorrect final end aborts rotation without uploading a partial segment.

## Cold object format

The R2 key is `stream/{base64url(streamId)}/segment-{readSeq}.seg`. Base64url is URL-safe base64 encoding without padding. Each message has a four-byte unsigned length prefix in big-endian order, meaning the most significant byte comes first. The message body follows. The decoder rejects a message over 67,108,864 bytes and detects truncation. That 64-mebibyte ceiling is a defensive decoder limit, independent of the smaller eight-mebibyte append limit.

```ts
// packages/server/src/storage/segments.ts:16-42
export function buildSegmentKey(streamId: string, readSeq: number): string {
  const encoded = encodeStreamPathBase64Url(streamId);
  return `stream/${encoded}/segment-${readSeq}.seg`;
}

export function encodeSegmentMessages(messages: Uint8Array[]): Uint8Array {
  let total = 0;
  for (const message of messages) {
    if (message.byteLength > MAX_SEGMENT_MESSAGE_BYTES) {
      throw new Error("segment message too large");
    }
    total += LENGTH_PREFIX_BYTES + message.byteLength;
  }

  const out = new Uint8Array(total);
  const view = new DataView(out.buffer);
  let offset = 0;

  for (const message of messages) {
    view.setUint32(offset, message.byteLength);
    offset += LENGTH_PREFIX_BYTES;
    out.set(message, offset);
    offset += message.byteLength;
  }

  return out;
}
```

The object stores the stream content type as R2 HyperText Transfer Protocol metadata. The segment row stores absolute start and end, sequence, key, content type, creation time, expiry, payload size, and message count. Prefix bytes are not included in `sizeBytes`, which is the sum of message body sizes.

## Metadata transition and hot cleanup

After a successful R2 upload and segment insert, rotation performs these changes.

1. Increment `read_seq` by one.
2. Set `segment_start` to the old tail.
3. Recompute counters for operations beginning at or after that boundary.
4. Delete operations whose end is at or before the boundary by default.
5. Run the metadata update and deletion through the ordered storage batch, without rollback.

Normally, no hot operations remain after default deletion. Their counters are zero until the next append. If a newer operation already begins at the boundary, the recomputed counters include it.

```mermaid
flowchart LR
    subgraph Before[Before rotation]
        M1[read_seq = 3<br/>segment_start = 1000<br/>tail = 5000]
        O1[SQLite ops 1000 to 5000]
    end
    Before --> U[Upload segment 3 covering 1000 to 5000]
    U --> After
    subgraph After[After rotation]
        M2[read_seq = 4<br/>segment_start = 5000<br/>tail = 5000]
        R[(R2 segment 3)]
        O2[Old ops deleted by default]
    end
```

`R2_DELETE_OPS=0` retains hot copies. The test-only `retainOps` option does the same for fault and compatibility tests. Retention increases SQLite storage and row counts. It does not change the R2 object.

## Cold reads and errors

A cold read fetches the selected R2 object and decodes messages from its stream. It skips records before the requested position, slices binary overlap where allowed, and stops at the response chunk target.

`SEGMENT_MISSING` means the selected segment row points to an R2 object that cannot be read. `SEGMENT_TRUNCATED` means that object ends before a declared message length. `SEGMENT_UNAVAILABLE` means no covering segment row exists and no next segment starts at the requested position.

At a segment boundary, an empty gap response carries the next segment's sequence and relative position zero. The client follows that token to continue. [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) gives the boundary contract.

```mermaid
sequenceDiagram
    participant C as Client
    participant P as ReadPath
    participant Q as SQLite
    participant R as R2
    C->>P: Historical offset
    P->>Q: Find covering segment row
    Q-->>P: Key, start, end, and content type
    P->>R: Get immutable segment object
    R-->>P: Length-prefixed message stream
    P->>P: Decode, skip, slice, and cap response
    P-->>C: Body and next segment-aware offset
```

The read is bounded by the requested chunk target, but segment lookup and object retrieval still consume resources. Edge caching is important for repeated historical reads.

## Durability and retention limits

The R2 upload completes before metadata advances and hot operations delete. A failed upload therefore leaves the hot log available. A failure after upload can leave an unindexed object, but it does not remove the hot source.

Explicit stream deletion lists segment rows and schedules R2 deletion. Lazy expiry deletes SQLite records and project metadata in the Cloudflare Key-Value registry. It does not list or delete R2 objects. Expired streams can therefore leave cold objects behind. R2 lifecycle rules are not configured by this rotation code.

**Aha:** The object database is already partitioned by stream. The queries do not filter every hot row by stream identifier because no other stream shares that database. This simplifies primary keys and keeps hot reads physically local to the object that orders the stream.

## Related documents and next step

Read [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) for tier selection. [Protocol and offsets](03-protocol-and-offsets.md) explains `read_seq`. Continue to [Producers, expiry, and errors](08-producers-expiry-and-errors.md) for metadata lifecycle and failure responses.

## Next document

Continue to [Producers, expiry, and errors](08-producers-expiry-and-errors.md).
