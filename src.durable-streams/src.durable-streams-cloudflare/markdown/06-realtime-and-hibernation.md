# Realtime and hibernation

Server-Sent Events are produced by an edge bridge over an internal WebSocket. The Durable Object accepts that socket with the hibernation interface. Connection offsets live in socket attachments. The object can lose in-memory state without losing the client position.

A **Durable Object** is Cloudflare's named, single-location stateful object. One `StreamDO` owns each stream. The **edge middleware** is code in the public Cloudflare Worker that runs before that object. `stub.fetch` calls the object directly. A remote procedure call instead invokes an object method through Cloudflare's serializer, which cannot carry a WebSocket upgrade response.

An **offset** is the durable resume position. Binary offsets count bytes. JavaScript Object Notation offsets count messages. `now` selects the current tail, which is the position after the latest event. The zero token selects the start. A **cursor** is a separate time-derived token used to change live-read cache addresses. It never replaces the durable offset.

The **hot log** is recent stream data in the object's SQLite database. Older operations can rotate into cold R2 object storage. `acceptWebSocket`, `waitUntil`, and `blockConcurrencyWhile` are Cloudflare platform interfaces. `waitUntil` extends work after a response. `blockConcurrencyWhile` is the input gate that prevents other input during asynchronous initialization.

## Why the bridge exists

A browser can consume Server-Sent Events with its built-in `EventSource` interface. A Durable Object can hibernate when it accepts a WebSocket through `state.acceptWebSocket`. The bridge joins those capabilities. The client sees Server-Sent Events. The object sees a WebSocket server connection.

The edge middleware detects `GET` with `live=sse`. It bypasses ordinary response caching and calls `bridgeSseViaWebSocket`. The bridge changes the query to `live=ws-internal` and sends an upgrade through `stub.fetch`.

```ts
// packages/server/src/http/middleware/sse-bridge.ts:19-31
// Build the internal WS upgrade request to the DO.
// Must use stub.fetch() (not RPC) because WebSocket upgrade responses
// can't be serialized over RPC.
const wsUrl = new URL(url);
wsUrl.searchParams.set("live", "ws-internal");
const wsReq = new Request(wsUrl.toString(), {
  headers: new Headers({
    Upgrade: "websocket",
  }),
});

const doneOrigin = timing?.start("edge.origin");
const wsResp = await stub.fetch(wsReq);
```

A successful object response has status 101 and a `webSocket`. The edge accepts its side and returns a `TransformStream` reader to the client. Non-101 responses pass through as errors. The response content type is `text/event-stream`, with `Cache-Control: no-cache` and buffering disabled.

The ordering is explicit: object upgrade 101, browser Server-Sent Events response 200, then background catch-up. The client connection opens before historical messages arrive. The diagram's later data messages occur after both responses.

```mermaid
sequenceDiagram
    participant C as Browser event source
    participant E as Edge bridge
    participant D as StreamDO
    C->>E: GET live=sse and offset
    E->>D: WebSocket upgrade with live=ws-internal
    D->>D: acceptWebSocket and serialize attachment
    D-->>E: 101 and server socket
    E-->>C: 200 text/event-stream
    D->>E: WebSocket data and control messages
    E->>C: Server-Sent Events data and control frames
```

## Accepting and restoring connection state

`handleWsUpgrade` requires an upgrade header and an offset. `offset=now` starts at the current tail. `offset=-1` maps to the zero token. Other tokens go through normal offset resolution. Invalid input returns the same protocol errors as ordinary reads.

The attachment has five fields: `offset`, `contentType`, `useBase64`, `cursor`, and `streamId`. Textual content includes `text/*` and `application/json`. Other content uses base64 payload encoding.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:625-645
const pair = new WebSocketPair();
const [client, server] = [pair[0], pair[1]];

const attachment: WsAttachment = {
  offset,
  contentType,
  useBase64,
  cursor,
  streamId,
};

ctx.state.acceptWebSocket(server, [streamId]);
server.serializeAttachment(attachment);

// Send catch-up data in the background after returning the 101
ctx.state.waitUntil(
  (async () => {
    await Promise.resolve();
    await sendWsCatchUp(ctx, streamId, meta, server, attachment);
  })(),
);
```

The tag is the stream identifier. `ctx.getWebSockets(streamId)` later returns only sockets for that stream. Cloudflare preserves the serialized attachment across hibernation. The official attachment limit is 16,384 serialized bytes. This attachment is small because it stores a position, not stream data.

`webSocketMessage` is a no-op because the connection is server-to-client only. `webSocketClose` records a best-effort disconnect datapoint. `webSocketError` logs and closes with code 1011, which means internal error. Normal closure uses code 1000.

## Catch-up before live tailing

`sendWsCatchUp` starts at the attachment offset. Each loop reads one chunk with a 262,144-byte target, sends its data message, then sends a control message. The control message carries the next offset, up-to-date state, closed state, cursor, and optional write timestamp.

`upToDate` means the returned chunk reached the current tail. `closedAtTail` means the stream is closed and that chunk reached the tail. The loop continues until either condition. It then serializes the updated attachment. A closed stream at the tail closes with normal code 1000 and reason `stream closed`. A catch-up failure closes with internal-error code 1011.

After catch-up, the same tagged socket remains registered with the one object that owns the stream. The append handler on that object can find it through `getWebSockets(streamId)` and broadcast later appends. No second connection or consumer subscription is created.

```ts
// packages/server/src/http/v1/streams/realtime/handlers.ts:721-743
function sendWsData(ws: WebSocket, attachment: WsAttachment, payload: ArrayBuffer): void {
  const msg = buildWsDataMessage(payload, attachment.useBase64);
  ws.send(JSON.stringify(msg));
}

function sendWsControl(
  ws: WebSocket,
  attachment: WsAttachment,
  nextOffsetHeader: string,
  upToDate: boolean,
  streamClosed: boolean,
  writeTimestamp: number = 0,
): void {
  const { message, nextCursor } = buildWsControlMessage({
    nextOffset: nextOffsetHeader,
    upToDate,
    streamClosed,
    cursor: attachment.cursor,
    writeTimestamp,
  });
  if (nextCursor) attachment.cursor = nextCursor;
  ws.send(JSON.stringify(message));
}
```

The data message has `type: "data"`, a payload, and `encoding: "base64"` for binary content. The control message has `type: "control"` and the stream fields. Both are JavaScript Object Notation text messages on the internal WebSocket.

## Append broadcast

After ordered hot-log writes, the same stream object's append handler calls `broadcastWebSocket`. It gets tagged sockets. It returns immediately when there are no sockets or no payload. For each socket, it deserializes the attachment, sends data, advances the offset and cursor, serializes the attachment, and sends control.

A close-only request has no data payload. It calls `broadcastWebSocketControl`, which sends only closed control state. Delete closes every socket with reason `stream deleted`. A send error closes that socket with internal-error code 1011. Other sockets continue.

```mermaid
flowchart TD
    A[Append committed] --> B[Get sockets tagged with streamId]
    B --> C{Sockets and payload exist?}
    C -->|No| Z[Return]
    C -->|Yes| D[Deserialize attachment]
    D --> E[Send data message]
    E --> F[Advance offset and cursor]
    F --> G[Serialize attachment]
    G --> H[Send control message]
    H --> I{Stream closed?}
    I -->|Yes| J[Close code 1000]
    I -->|No| K[Wait for next append or hibernate]
```

The implementation does not inspect `bufferedAmount`, the socket's count of queued-but-unsent bytes. A slow connection can therefore accept queued sends until the platform or socket reports an error. There is no application-level backpressure or drop policy in this loop. This is a remaining scale risk.

## Translation into Server-Sent Events

The edge parses each internal message. A binary base64 payload is decoded before `buildSseDataEvent` constructs the outgoing frame. Text payloads are encoded directly. Multi-line text becomes multiple `data:` lines.

A control message becomes an `event: control` frame. The bridge does not call the cursor generator again. The object already selected the response cursor. Double processing would advance it twice.

```ts
// packages/server/src/http/middleware/sse-bridge.ts:74-97
} else if (msg.type === "control") {
  const controlMsg = msg as WsControlMessage;
  // Build SSE control event directly from the WS message — do NOT
  // use buildSseControlEvent() which would double-process the cursor
  // through generateResponseCursor() (the DO already computed it).
  const control: Record<string, unknown> = {
    streamNextOffset: controlMsg.streamNextOffset,
  };
  if (controlMsg.streamWriteTimestamp && controlMsg.streamWriteTimestamp > 0) {
    control.streamWriteTimestamp = controlMsg.streamWriteTimestamp;
  }
  if (controlMsg.streamClosed) {
    control.streamClosed = true;
  }
  if (controlMsg.streamCursor) {
    control.streamCursor = controlMsg.streamCursor;
  }
  if (controlMsg.upToDate) {
    control.upToDate = true;
  }
  const ssePayload = `event: control\ndata:${JSON.stringify(control)}\n\n`;
  // Fire-and-forget: SSE write to closed/errored stream is non-fatal
  writer.write(sseTextEncoder.encode(ssePayload)).catch(() => {});
}
```

WebSocket close and error events close the Server-Sent Events writer. Writes catch rejection because a disconnected client is non-fatal. Malformed internal JavaScript Object Notation is logged and ignored.

## Cursor rotation

`generateCursor` counts 20-second intervals since 2024-10-09 at midnight Coordinated Universal Time. The cursor is that interval number encoded as a decimal string.

Without a client cursor, the response uses the current interval. An older cursor also receives the current interval because time has already advanced the address. A cursor at the current or a later interval receives `current + 1`. That branch prevents an immediate next poll from reusing the same address.

The cursor travels in the `cursor` query parameter. The edge cache key includes the complete address. A new cursor therefore creates a new cache key. This lets a long-poll response be reused by equivalent waiters without forcing the same client's next poll into a stale loop. The cursor is not a durable offset. The offset remains the authoritative resume position.

## Hibernation limits and unused constants

Cloudflare states that an idle object does not accrue duration while it qualifies for hibernation. Alarms, incoming requests, and scheduled callbacks can prevent actual eviction. Constructor work runs again after eviction. The implementation's constructor creates storage and routing objects and initializes schema inside the input gate. That repeat work adds wake-up latency and resource use, so operators should measure it rather than assuming hibernation is instantaneous.

`SSE_RECONNECT_MS` is 55,000, but current server source only declares it. Some tests mention an older timer-based design, not an active server timer. `MAX_SSE_CLIENTS_DEFAULT` is 10,000 and also has no current enforcement use. Do not describe either constant as an active runtime control at this commit.

**Aha:** The attachment is the realtime cursor store. The object does not query SQLite to rediscover every connection after hibernation. It asks Cloudflare for tagged sockets and deserializes each small attachment. This preserves resumability while keeping idle connection state outside application memory.

## Related documents and next step

Read [Reads, caching, and long polls](05-reads-caching-and-long-polls.md) for the shorter-lived live mode. [Cloudflare cost controls](10-cloudflare-cost-controls.md) explains hibernation billing. Continue to [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md) for the data read during catch-up.

## Next document

Continue to [SQLite, R2, and rotation](07-sqlite-r2-and-rotation.md).
