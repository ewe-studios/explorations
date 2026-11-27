---
title: Introspection Dashboard
---

# Introspection Dashboard

Tunnelto gives a local web server a public address. Its client keeps one control WebSocket open to a tunnelto server, and the server carries each visitor's Transmission Control Protocol (TCP) connection over it. A stream is one such visitor connection. The client records its own streams and serves a local web page so a developer can read the recorded Hypertext Transfer Protocol (HTTP) requests and responses. This page is a debugging tool. It does not change forwarding, and it is not a proxy feature. The dashboard is always on; `--dashboard-port` fixes the port.

## A local recorder, not a proxy

The dashboard is a side channel on the forwarding path. A stream still copies bytes between the control WebSocket and the local TCP service. Capture adds two channel sends; it does not read, rewrite, delay, or block a byte.

The dashboard starts once in `main`, before the reconnect loop (`tunnelto/src/main.rs:57`). One port and one request store (`REQUESTS`) therefore survive every reconnect. The address goes to `run_wormhole` and then to the Command Line Interface (CLI) table (`tunnelto/src/main.rs:114`). A capture failure is not a tunnel failure: both sends use `let _ =`, which discards the send result, so a closed channel stops recording but not forwarding.

## Where the dashboard starts

`start_introspect_web_dashboard` is the entry point (`tunnelto/src/introspect/mod.rs:44`). It builds one socket address. This starts the server; per-stream capture begins when `setup_new_stream` calls `introspect_stream`.

```rust
pub fn start_introspect_web_dashboard(config: Config) -> SocketAddr {
    let dash_addr = SocketAddr::from(([0, 0, 0, 0, 0, 0, 0, 0], config.dashboard_port));
```

(`tunnelto/src/introspect/mod.rs:44-45`)

The eight zero bytes are the Internet Protocol version 6 (IPv6) unspecified address, `[::]`. The port is `config.dashboard_port`, set from the parsed options by `opts.dashboard_port.unwrap_or(0)` (`tunnelto/src/config.rs:178`). The default zero asks the operating system for an ephemeral port.

`warp` is the web server library. `bind_ephemeral` binds the address and returns the real address, so the chosen port replaces a requested zero; `tokio::spawn` then runs the server (`tunnelto/src/introspect/mod.rs:82-86`). `main` passes it to `run_wormhole`; `did_connect` prints the link as the `Local inspect dashboard` row (`tunnelto/src/cli_ui.rs:50-68`). The link says `localhost`, though the bind is `[::]`; see "Limits".

## Capture wiring: two channels, opposite roles

`introspect_stream` creates an identifier, two unbounded channels (no capacity limit, so memory grows until drained), and one collector task (`tunnelto/src/introspect/mod.rs:95-106`).

```rust
let id = Uuid::new_v4();
let (request_tx, request_rx) = unbounded::<Vec<u8>>();
let (response_tx, response_rx) = unbounded::<Vec<u8>>();

tokio::spawn(async move { collect_stream(id, request_rx, response_rx).await });

IntrospectChannels {
    request: request_tx,
    response: response_tx,
}
```

The identifier is a Universally Unique Identifier (UUID); it becomes the `Request.id` and the detail-page key, not the eight-byte tunnel `StreamId`. `setup_new_stream`, which opens one local connection for one stream, hands each sender to the matching task (`tunnelto/src/local.rs:60-82`).

```rust
let IntrospectChannels {
    request: introspect_request,
    response: introspect_response,
} = introspect_stream();

let (stream, sink) = split(local_tcp);
tokio::spawn(async move {
    process_local_tcp(stream, tunnel_tx, stream_id_clone, introspect_response).await;
});

let (tx, rx) = unbounded();
ACTIVE_STREAMS.write().unwrap().insert(stream_id.clone(), tx.clone());
tokio::spawn(async move {
    forward_to_local_tcp(sink, rx, introspect_request).await;
});
```

`split(local_tcp)` gives a read half (`stream`) and a write half (`sink`). `ACTIVE_STREAMS` maps each `StreamId` to an `UnboundedSender<StreamMessage>` that feeds `forward_to_local_tcp`; `setup_new_stream` returns a clone of it. `ControlPacket` is the control-WebSocket type; `StreamMessage` is the local queue type.

The names describe the HTTP role of the bytes, not the direction of travel. On a real stream, the control loop receives `ControlPacket::Data`, converts it to `StreamMessage::Data`, and sends it to the `ACTIVE_STREAMS` queue; `forward_to_local_tcp` reads that queue and writes the bytes to the local socket (`tunnelto/src/main.rs:294-322`). Those are the visitor's request bytes, and the same bytes go to `introspect_request` (`tunnelto/src/local.rs:144-149`). `ControlPacket::Data` is the tunnel payload in both directions.

```rust
sink.write_all(&data)
    .await
    .expect("failed to write packet data to local tcp socket");

let _ = introspect.send(data).await;
```

`process_local_tcp` reads bytes from the local socket. Those bytes are the response from the local service. After it sends each read to the tunnel, it sends the same bytes to `introspect_response` (`tunnelto/src/local.rs:109-121`).

```mermaid
flowchart LR
    V["Visitor request bytes from tunnel"] --> F["forward_to_local_tcp"]
    F -->|"write_all"| L["Local TCP socket"]
    F -->|"introspect_request"| CR["request channel"]
    L -->|"read"| P["process_local_tcp"]
    P -->|"ControlPacket::Data"| T["Control packet queue"]
    T --> W["Control WebSocket writer"]
    P -->|"introspect_response"| CS["response channel"]
    CR --> C["collect_stream"]
    CS --> C
    C -->|"httparse and store"| R["REQUESTS"]
    R --> D["Dashboard pages"]
```

## Collection: wait for both ends, parse once, store

`collect_stream` runs one task per stream. It drains the request channel first, then the response channel (`tunnelto/src/introspect/mod.rs:113-126`). The response drain waits for the request channel to close, so response bytes buffer.

```rust
let started = chrono::Local::now().naive_local();
let mut collected_request: Vec<u8> = vec![];
let mut collected_response: Vec<u8> = vec![];

while let Some(next) = request_rx.next().await {
    collected_request.extend(next);
}
while let Some(next) = response_rx.next().await {
    collected_response.extend(next);
}
```

The first loop ends when `forward_to_local_tcp` returns and drops the request sender. The second loop ends when `process_local_tcp` reaches end of file on the local socket.

The request parse uses `httparse` (a Rust HTTP parser) with a 100-slot header array (`tunnelto/src/introspect/mod.rs:126-136`). `Status::Complete` means the whole head parsed. `parts_len` marks the end of the head; the bytes after it are the body. The response uses the same head/body cut, but a failed response parse is not fatal (`tunnelto/src/introspect/mod.rs:139-146`). A bad request is dropped with a warning; a bad response is stored whole with status `0`. More than 100 headers does not parse as `Complete`. A failed local connect creates no record.

The record is a `Request` (`tunnelto/src/introspect/mod.rs:13-27`).

```rust
pub struct Request {
    id: String,
    status: u16,
    is_replay: bool,
    path: Option<String>,
    method: Option<String>,
    headers: Vec<(String, String)>,
    body_data: Vec<u8>,
    response_headers: Vec<(String, String)>,
    response_data: Vec<u8>,
    started: chrono::NaiveDateTime,
    completed: chrono::NaiveDateTime,
    entire_request: Vec<u8>,
}
```

| Field | Meaning | Source |
|-------|---------|--------|
| `id` | UUID string, also the detail-page key | `tunnelto/src/introspect/mod.rs:151` |
| `status` | Response code, or `0` when absent | `tunnelto/src/introspect/mod.rs:165` |
| `is_replay` | Always written as `false` | `tunnelto/src/introspect/mod.rs:179` |
| `path` | Request target, as text | `tunnelto/src/introspect/mod.rs:152` |
| `method` | Request method, as text | `tunnelto/src/introspect/mod.rs:153` |
| `headers` | Request header pairs; each empty array slot is filtered out | `tunnelto/src/introspect/mod.rs:154-163` |
| `body_data` | Request body bytes | `tunnelto/src/introspect/mod.rs:164` |
| `response_headers` | Response header pairs | `tunnelto/src/introspect/mod.rs:166-175` |
| `response_data` | Response body bytes | `tunnelto/src/introspect/mod.rs:176` |
| `started`, `completed` | Local times around the stream | `tunnelto/src/introspect/mod.rs:113`, `tunnelto/src/introspect/mod.rs:178` |
| `entire_request` | Full raw request bytes, head and body | `tunnelto/src/introspect/mod.rs:180` |

The `elapsed` method subtracts `started` from `completed` (`tunnelto/src/introspect/mod.rs:29-38`). It includes idle time before the first byte. Sub-second values print in milliseconds; one second or more prints in whole seconds, so 1500 milliseconds prints as `1s`.

The record goes into `REQUESTS` (`tunnelto/src/introspect/mod.rs:183-186`).

**Aha:** the collector is batch, not streaming. A request appears only after both channels close, so the page needs a `Load new data` button.

The `is_replay` field is a leftover: `collect_stream` always writes `false` (`tunnelto/src/introspect/mod.rs:179`), nothing writes `true`, and no template reads it. A replay is captured again as a new request.

## The routes

The dashboard mounts five `warp` filters and a default `404` (`tunnelto/src/introspect/mod.rs:68-80`).

```rust
let web_explorer = warp::get()
    .and(warp::path::end())
    .and_then(inspector)
    .or(warp::get()
        .and(warp::path("detail"))
        .and(warp::path::param())
        .and_then(request_detail))
    .or(warp::post()
        .and(warp::path("replay"))
        .and(warp::path::param())
        .and_then(move |id| replay_request(id, config.clone())))
    .or(css)
    .or(logo);
```

| Method | Path | Filter or handler | Result |
|--------|------|-------------------|--------|
| `GET` | `/` | `inspector` | The request list |
| `GET` | `/detail/:id` | `request_detail` | One detail page, or `404` |
| `POST` | `/replay/:id` | `replay_request` | `303` to `/`, or `404` |
| `GET` | `/static/css/styles.css` | `css` | Cascading Style Sheets (CSS) file |
| `GET` | `/static/img/logo.png` | `logo` | Portable Network Graphics (PNG) image |
| other | any other path | none | `404` |

Both assets are compiled into the binary (`tunnelto/src/introspect/mod.rs:47-66`). `css` uses `include_str!` and sets `text/css`; `logo` uses `include_bytes!` and sets `image/png`. Nothing is read at run time.

`request_detail` and `replay_request` return `warp::reject::not_found()` for an unknown identifier (`tunnelto/src/introspect/mod.rs:237`, `tunnelto/src/introspect/mod.rs:275`). An unmatched path gives the default `404`.

`askama` is the template library. The `Page<T>` wrapper renders any askama template and answers `200` with `text/html` for a successful page (`tunnelto/src/introspect/mod.rs:300-315`). It calls `render().unwrap()`, so a template error panics the warp task that serves the request.

## Templates and pages

`askama` maps each struct to its `#[template(path = ...)]` file. The list page is `Inspector`; the detail page is `InspectorDetail` (`tunnelto/src/introspect/mod.rs:189-201`). `base.html` is the shared skeleton; it sets the title `tunnelto inspector` and the heading `Request Inspector` (`tunnelto/templates/base.html:15-29`).

`index.html` starts with a `Load new data` button that links to `/` (`tunnelto/templates/index.html:4-9`). The empty state is one line.

```html
{% if requests.is_empty() %}
<p class="is-size-6 has-text-centered has-text-white is-family-code mb-4 mt-4">No requests yet</p>
{% else %}
```

(`tunnelto/templates/index.html:10-12`)

The sort is newest first (`tunnelto/src/introspect/mod.rs:229`).

```rust
requests.sort_by(|a, b| b.completed.cmp(&a.completed));
```

The table has the columns `Time Start`, `Duration`, `Status`, `Method`, `Path`, `IN`, and `OUT` (`tunnelto/templates/index.html:15-24`). A row click opens `/detail/<id>` (`tunnelto/templates/index.html:27`). The status color follows the code class: `2xx` success, `3xx` info, `4xx` warning, `5xx` danger (`tunnelto/templates/index.html:36-48`). The method prints uppercase. `IN` and `OUT` show integer kilobytes from `body_data.len() / 1024` and `response_data.len() / 1024`, so a fraction is cut (`tunnelto/templates/index.html:55-60`).

`detail.html` repeats the summary row and adds a `Replay` form that posts to `/replay/<id>` (`tunnelto/templates/detail.html:59-61`). Two boxes follow: `Request` and `Response`. Each includes `headers_detail.html` and `body_detail.html` with a prefix of `req` or `resp`, which names the generated element identifiers so the includes do not collide (`tunnelto/templates/detail.html:70-92`). The `{% if 1 == 1 %}` block lets the template declare local names with `{% let %}` before an include (`tunnelto/templates/detail.html:72-79`).

`headers_detail.html` is a two-column table that loops over the header pairs (`tunnelto/templates/headers_detail.html:8-17`).

`body_detail.html` draws two tabs. `Raw` is always present. `JSON` (JavaScript Object Notation) is present only when the body type is `DataType::Json` (`tunnelto/templates/body_detail.html:17-25`). Both panes print `{{ body.raw }}` (`tunnelto/templates/body_detail.html:28-35`), and inline script switches the active tab (`tunnelto/templates/body_detail.html:37-75`).

`get_body_data` returns a `BodyData` of `data_type`, `content`, and `raw`; `DataType` is `Json` or `Unknown` (`tunnelto/src/introspect/mod.rs:203-220`, `tunnelto/src/introspect/mod.rs:249-267`).

```rust
match serde_json::from_slice::<serde_json::Value>(input) {
    Ok(v) => {
        body.data_type = DataType::Json;
        body.content = serde_json::to_string(&v).ok();
    }
    _ => {}
}
```

`raw` is the body as text, or `No UTF-8 Data`. A valid JSON body sets the type to `Json` and fills `content`, but the templates show only `raw`, so the `JSON` tab adds no new text. The type still controls whether the tab appears.

## Console logging

`collect_stream` calls `log` after it parses both sides (`tunnelto/src/introspect/mod.rs:148`). Each call writes one colored line to standard error (`tunnelto/src/introspect/console_log.rs:7-20`).

```rust
pub fn log(request: &httparse::Request, response: &httparse::Response) {
    let out = match response.code {
        Some(code @ 200..=299) => format!("{}", code).green(),
        Some(code) => format!("{}", code).red(),
        _ => "???".red(),
    };

    let method = request.method.unwrap_or("????");
    let path = request.path.unwrap_or("");

    eprint!("{}", out);
    eprintln!("\t\t{}\t{}", method.to_uppercase().yellow(), path.blue());
}
```

A `2xx` code is green. Every other known code is red. A missing code prints `???` in red. The status prints first without a newline, then two tabs, the uppercase method, a tab, and the path.

A connection failure prints `CONNECTION REFUSED` in red on standard error (`tunnelto/src/introspect/console_log.rs:3-5`). `setup_new_stream` calls `connect_failed` when the local TCP connect fails and when the local Transport Layer Security (TLS) connect fails (`tunnelto/src/local.rs:29`, `tunnelto/src/local.rs:49`).

## Replay

`replay_request` copies a stored raw request into a new local stream (`tunnelto/src/introspect/mod.rs:269-298`).

```rust
async fn replay_request(
    rid: String,
    config: Config,
) -> Result<Box<dyn warp::Reply>, warp::reject::Rejection> {
    let request: Request = match REQUESTS.read().unwrap().get(&rid) {
        Some(r) => r.clone(),
        None => return Err(warp::reject::not_found()),
    };

    let (tx, rx) = unbounded::<ControlPacket>();
    tokio::spawn(async move {
        let mut rx = rx;
        while let Some(_) = rx.next().await {}
    });

    let tx = local::setup_new_stream(config, tx, StreamId::generate()).await;

    if let Some(mut tx) = tx {
        let _ = tx.send(StreamMessage::Data(request.entire_request)).await;
    } else {
        error!("failed to replay request: local tunnel could not connect");
        return Err(warp::reject::not_found());
    }

    Ok(Box::new(warp::redirect(Uri::from_static("/"))))
}
```

The steps are: read the record or return `404`; make a control channel with a dummy receiver; generate a new tunnel `StreamId` of eight random bytes (`tunnelto_lib/src/lib.rs:122-127`); call `setup_new_stream`, which opens a local connection and two capture channels; send one `StreamMessage::Data` with `entire_request`; and reply `303 See Other` to `/`.

The dashboard does not show or wait for the response; the visible result is the redirect. The new stream captures the replayed request and its response in the background, so the original record stays and a second record appears only after that stream ends.

Two details keep this safe. The dummy receiver keeps the control channel open for `ControlPacket::Refused` sends from `setup_new_stream`; no writer task (the task that sends control packets) runs, so no packet reaches the server. The returned `StreamMessage` sender feeds the same queue as the clone in `ACTIVE_STREAMS`. It is dropped after one send, but that clone keeps the queue open (`tunnelto/src/local.rs:74-78`). The write side stays open until `process_local_tcp` reaches end of file and removes that entry (`tunnelto/src/local.rs:103-107`). If the local service keeps the connection open, the record is delayed.

```mermaid
sequenceDiagram
    participant B as Browser
    participant D as Dashboard handler
    participant S as setup_new_stream
    participant F as forward_to_local_tcp
    participant P as process_local_tcp
    participant L as Local service
    participant C as collect_stream

    B->>D: POST /replay/:id
    D->>D: clone Request from REQUESTS
    D->>D: spawn dummy ControlPacket receiver
    D->>S: setup_new_stream(config, tx, new StreamId)
    S->>L: new TCP or TLS connection
    S->>F: spawn with request channel
    S->>P: spawn with response channel
    S-->>D: StreamMessage sender
    D->>F: StreamMessage::Data(entire_request)
    F->>L: write raw request bytes
    F->>C: request bytes
    L-->>P: response bytes
    P->>C: response bytes
    D-->>B: 303 See Other to /
    Note over C: record appears only after both channels close
```

## Aha: replay reuses the visitor path

**Aha:** the dashboard does not have a special replay channel. It calls the same `setup_new_stream` that serves a real visitor. It passes a locally generated `StreamId`, and it never sends that identifier to the server. The local service sees one new TCP or TLS connection and one valid HTTP request. It cannot tell a replay from any other fresh visitor.

The tunnel server has no record of the replayed stream, because no control frame (a `ControlPacket`) leaves the process. The replay cannot route to another client, because it never uses the control WebSocket. And it has the real side effects; a replayed `POST` changes state again.

## Limits

| Limit | Detail | Source |
|-------|--------|--------|
| Memory only | `REQUESTS` is an in-process `Arc<RwLock<HashMap<...>>>`. A restart loses every record. | `tunnelto/src/introspect/mod.rs:40-42` |
| No bound | Records are never removed. Each holds request bytes, response bytes, and a copy in `entire_request`. | `tunnelto/src/introspect/mod.rs:13-27`, `tunnelto/src/introspect/mod.rs:183-186` |
| No authentication | No route checks a token. Any client that reaches the port can read all traffic and post replays. | `tunnelto/src/introspect/mod.rs:68-80` |
| Network exposure | The bind address is `[::]`, which usually accepts connections on every interface, so the local network can reach it. The printed link still says `localhost`. | `tunnelto/src/introspect/mod.rs:45`, `tunnelto/src/cli_ui.rs:50` |
| Plain HTTP | The dashboard uses `warp::serve`, which speaks `http`, not `https`, so traffic is not encrypted. | `tunnelto/src/introspect/mod.rs:82-84` |
| Best-effort capture | Both capture sends use `let _ =`. A closed channel stops recording without an error. | `tunnelto/src/local.rs:121`, `tunnelto/src/local.rs:149` |
| Streaming delay | A record appears only after both directions close, so a long stream may never appear. | `tunnelto/src/introspect/mod.rs:117-123` |
| Header ceiling | A message with more than 100 headers does not parse as `Complete`. | `tunnelto/src/introspect/mod.rs:126`, `tunnelto/src/introspect/mod.rs:139` |
| Dead field | `is_replay` is always `false`; nothing sets it or reads it. | `tunnelto/src/introspect/mod.rs:179` |
| Template panic | `Page` calls `render().unwrap()`, so a template error panics the request task. | `tunnelto/src/introspect/mod.rs:307` |

Network exposure is the most important limit. The dashboard shows bodies, headers, cookies, and form data, and accepts replays. Use it on a trusted machine and network, with a firewall that blocks the port.

## Source map

| File | Role | Key lines |
|------|------|-----------|
| `tunnelto/src/introspect/mod.rs` | Bind, routes, capture, store, templates, replay | 13-42, 44-106, 108-187, 189-232, 234-267, 269-315 |
| `tunnelto/src/introspect/console_log.rs` | Colored status line, refused message | 3-20 |
| `tunnelto/src/local.rs` | Capture wiring in `setup_new_stream`, both copy tasks | 18-85, 87-123, 125-151 |
| `tunnelto/src/main.rs` | Dashboard start, address handoff, packet path | 57-61, 114, 294-322 |
| `tunnelto/src/cli_ui.rs` | Printed dashboard address | 40-84 |
| `tunnelto/src/config.rs` | `--dashboard-port` and default `0` | 52-54, 178 |
| `tunnelto_lib/src/lib.rs` | `StreamId::generate` | 119-135 |
| `tunnelto/templates/base.html` | Shared page skeleton | 1-37 |
| `tunnelto/templates/index.html` | List, empty state, status colors | 1-75 |
| `tunnelto/templates/detail.html` | Detail summary, replay form, includes | 1-95 |
| `tunnelto/templates/body_detail.html` | Raw and JSON tabs | 1-76 |
| `tunnelto/templates/headers_detail.html` | Header table | 1-22 |

## What to read next

- [03-client.md](03-client.md) shows the control loop, stream setup, and both copy tasks that feed the capture channels.
- [02-wire-protocol.md](02-wire-protocol.md) explains `ControlPacket` and the `StreamId` that replay does not send.
- [05-server-data-plane.md](05-server-data-plane.md) shows the server side of a visitor stream, which a replay bypasses.
- [04-server-control-plane.md](04-server-control-plane.md) explains the control WebSocket that a replay never uses.
- [00-overview.md](00-overview.md) places the dashboard in the full request path.
