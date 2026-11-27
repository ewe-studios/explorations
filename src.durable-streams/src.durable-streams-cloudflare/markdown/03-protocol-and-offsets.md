# Protocol and offsets

The public protocol uses ordinary HyperText Transfer Protocol methods on one stream path. Offset tokens identify a segment and a position within it. Binary offsets count bytes. JavaScript Object Notation offsets count messages. Response headers carry the next position and stream state.

## Operations and paths

The stream path is `/v1/stream/{projectId}/{streamId}`. The parser separates the first path part after `/v1/stream/` from everything after it. The first part is the project identifier. The remainder is the stream identifier and can contain slashes.

For example, `/v1/stream/proj/shop/orders` has project `proj` and stream `shop/orders`. The legacy form `/v1/stream/logs` has stream `logs` and project `_default`. Project identifiers contain letters, digits, underscores, and hyphens.

| Operation | Method | Success status | Main effect |
|---|---|---:|---|
| Create | `PUT` | 201, or 200 for an identical existing stream | Stores metadata and optional initial messages |
| Append | `POST` | 204, or 200 with producer headers | Adds messages and returns the new tail |
| Close | `POST` with `Stream-Closed: true` | 204, or 200 with producer headers | Prevents later data appends |
| Read | `GET` | 200 or 304 | Uses a 256-kibibyte chunk target; one large operation can exceed it |
| Metadata | `HEAD` | 200 | Returns content type, tail, closed state, and expiry |
| Delete | `DELETE` | 204 | Removes hot data, cold objects, connections, and registry metadata |

The create request body becomes optional initial stream content. It is not a configuration document. A close request can be empty, or it can append a final body with `Stream-Closed: true`.

A read accepts `offset=-1`, `offset=now`, or an offset token. `-1` means the stream start and is the default when the query parameter is absent. `now` returns the current tail without historical data.

The `cursor` query parameter is an opaque cache-position token. A client first receives it in `Stream-Cursor` and returns it on later live reads. Response generation advances the token when needed so the next request has a different cache address. Live modes are `live=long-poll`, `live=sse`, and the internal `live=ws-internal`.

```ts
// packages/server/src/http/v1/streams/read/http.ts:39-55
const offsetParam = url.searchParams.get("offset") ?? "-1";
const cursor = url.searchParams.get("cursor");

let mode: "head" | "now" | "offset";
if (offsetParam === "now") {
  mode = "now";
} else {
  mode = "offset";
}

// 3. Call THE ONE function
const result = await readStream(ctx, {
  streamId,
  mode,
  offset: offsetParam,
  cursor,
});
```

**Maintainer note:** One route description still mentions `Prefer: wait=N`. The current long-poll implementation instead uses `live=long-poll` with a fixed four-second timeout. This is a specific stale description, not an alternative client mode.

## Offset token structure

`OFFSET_WIDTH` is 16. `encodeOffset` joins two zero-padded decimal numbers with an underscore.

```text
0000000000000003_0000000000000100
| segment sequence | relative position
```

The first number is `read_seq`, the sequence number of the segment containing the position. The second is a byte offset or message index relative to that segment. The zero token is sixteen zeroes, an underscore, and sixteen more zeroes. A token is safe for lexicographic ordering when its numeric fields retain the fixed width.

```ts
// packages/server/src/http/v1/streams/shared/offsets.ts:22-42
const offsetToken = type("string").pipe((s, ctx) => {
  const match = OFFSET_PATTERN.exec(s);
  if (!match) return ctx.error("invalid offset format");
  const readSeq = Number(match[1]);
  const byteOffset = Number(match[2]);
  if (!Number.isSafeInteger(readSeq) || !Number.isSafeInteger(byteOffset))
    return ctx.error("offset out of safe integer range");
  if (readSeq < 0 || byteOffset < 0) return ctx.error("offset must be non-negative");
  return { readSeq, byteOffset };
});

export function decodeOffset(token: string): number | null {
  const parsed = decodeOffsetParts(token);
  return parsed ? parsed.byteOffset : null;
}

export function decodeOffsetParts(token: string): { readSeq: number; byteOffset: number } | null {
  const result = offsetToken(token);
  if (result instanceof type.errors) return null;
  return result;
}
```

Resolution checks the segment sequence and relative position. A future or missing segment returns `INVALID_OFFSET`. A relative position beyond a historical segment's end also returns `INVALID_OFFSET`. A resolved position beyond the current stream tail returns `OFFSET_BEYOND_TAIL`. For a historical segment, the absolute position is `segment.start_offset + byteOffset`.

```mermaid
flowchart TD
    A[Offset token] --> B{Valid format and safe integers?}
    B -->|No| E1[400 INVALID_OFFSET]
    B -->|Yes| C{Segment sequence available and not future?}
    C -->|No| E1
    C -->|Current| D[Absolute = segment_start + relative]
    C -->|Historical| H[Load segment by read_seq]
    H --> I[Absolute = historical start + relative]
    I --> X{At or before historical segment end?}
    X -->|No| E1
    X -->|Yes| J{Position at or before tail?}
    D --> J
    J -->|No| E2[400 OFFSET_BEYOND_TAIL]
    J -->|Yes| K[Read selected tier]
```

## Binary and JavaScript Object Notation positions

A binary append creates one operation whose end is `start + sizeBytes`. An **overlapping operation** contains the requested byte inside its stored range. The reader slices that operation from the requested byte. A binary read can therefore resume inside a message.

The chunker stops before adding another operation when existing data would cross the target. A single large operation can exceed the target. Initial overlap slicing can also produce a partial message. Clients must follow the returned offset rather than assuming message-aligned responses.

A JavaScript Object Notation append parses one value or an array. Each value becomes a separate message. Its end is `start + 1`. An empty array **on append** is rejected with `EMPTY_JSON_ARRAY`. Creation treats an empty array as no initial messages instead. A read from between message indices is invalid. The response reconstructs an array from the selected messages.

| Input | Content type | Stored operations | Tail before | Tail after |
|---|---|---:|---:|---:|
| `hello` | `application/octet-stream` | One operation of five bytes | 0 | 5 |
| ` world` | `application/octet-stream` | One operation of six bytes | 5 | 11 |
| `{"a":1}` | `application/json` | One message | 0 | 1 |
| `[{"b":2},{"c":3}]` | `application/json` | Two messages | 1 | 3 |

```ts
// packages/server/src/storage/stream-do/append-batch.ts:81-102
for (let i = 0; i < messages.length; i += 1) {
  const message = messages[i];
  const messageStart = tailOffset;
  const messageEnd = isJson ? messageStart + 1 : messageStart + message.sizeBytes;

  operations.push(
    storage.insertOpStatement({
      streamId,
      startOffset: messageStart,
      endOffset: messageEnd,
      sizeBytes: message.sizeBytes,
      streamSeq: opts.streamSeq ?? null,
      producerId: opts.producer?.id ?? null,
      producerEpoch: opts.producer?.epoch ?? null,
      producerSeq: opts.producer?.seq ?? null,
      body: message.body,
      createdAt: now,
    }),
  );

  tailOffset = messageEnd;
}
```

Each loop iteration inserts one operation and advances the tail by one message or by the message byte length.

## Response headers

| Header | Meaning |
|---|---|
| `Stream-Next-Offset` | Position for the next read |
| `Stream-Up-To-Date: true` | The response reached the current tail |
| `Stream-Closed: true` | The stream is closed at the returned position |
| `Stream-Cursor` | Cache-oriented cursor for live reads |
| `Stream-Write-Timestamp` | Latest included operation's creation time in milliseconds since 1970 |
| `Stream-TTL` | Remaining time to live in seconds |
| `Stream-Expires-At` | Absolute expiry in International Organization for Standardization date format |
| `Producer-Epoch` and `Producer-Seq` | Accepted producer generation and sequence |
| `ETag` | Validator derived from stream identifier, returned chunk start, returned chunk end, and closed state |
| `Location` | Request address after stream creation |

`Stream-Next-Offset` is not always the absolute tail. It is the continuation for the returned chunk. `Stream-Up-To-Date` tells the reader whether more data currently exists.

## Concrete request trace

Consider a binary stream `proj/logs`.

1. `PUT /v1/stream/proj/logs` creates the stream with `Content-Type: application/octet-stream` and body `hello`.
2. The operation covers absolute bytes `[0,5)`. The response status is 201.
3. `Stream-Next-Offset` is `0000000000000000_0000000000000005`.
4. A second append contains ` world`. The new operation covers `[5,11)`.
5. A read from the zero token returns `hello world` and next offset eleven.
6. A read with token `0000000000000000_0000000000000008` starts inside the second operation. It returns `rld` and next offset eleven.
7. A read with `offset=now` returns an empty body and `Stream-Up-To-Date: true`.

```mermaid
sequenceDiagram
    participant C as Client
    participant D as StreamDO
    C->>D: PUT body hello
    D-->>C: 201 and relative offset 5
    C->>D: POST body space world
    D-->>C: 204 and relative offset 11
    C->>D: GET zero offset
    D-->>C: hello world and offset 11
    C->>D: GET offset now
    D-->>C: Empty body and up-to-date
```

For a JavaScript Object Notation stream, the same requests produce message offsets. `{"a":1}` advances the tail to one. An array with two values advances it to three. The read body is a JavaScript Object Notation array, even when the original append was one object.

## Status and validation summary

Validation returns a structured error with `code` and `error` fields. Common statuses include 400 for malformed input, 401 for missing authentication, 403 for insufficient scope, 404 for missing streams, and 409 for conflicts. Create or append bodies over eight mebibytes return 413. A storage quota check returns 507. Conditional reads return 304. The internal WebSocket route returns 426 when its request lacks an upgrade.

The complete error catalog appears in [Producers, expiry, and errors](08-producers-expiry-and-errors.md). Write-specific conflicts appear in [Write lifecycle](04-write-lifecycle.md).

**Aha:** The segment sequence is inside the client offset. Rotation does not rewrite old client cursors. The server can resolve an old segment and its relative position without storing a separate cursor for every reader.

## Related documents and next step

Read [System architecture](02-system-architecture.md) for the request layers. Continue to [Write lifecycle](04-write-lifecycle.md) for exact mutation order and status behavior. [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md) explains segment resolution after rotation.

## Next document

Continue to [Write lifecycle](04-write-lifecycle.md).
