---
title: Server Data Plane
---
# Server Data Plane

Tunnelto exposes a local web server at a public address. A client program on the developer's machine holds one WebSocket (a persistent two-way message channel) open to the server and registers a sub-domain such as `app`. The public data plane accepts visitor connections, reads the first bytes of the head of the first Hypertext Transfer Protocol (HTTP) request, up to 4096, routes by the Host header, and then copies bytes in both directions. It never parses a body.

A visitor is the external Transmission Control Protocol (TCP) peer. A client is the tunnelto program. The control plane is the WebSocket listener that admits clients. An instance is one server process. The owner is the instance whose registry holds the client for a host.

One property protects the request: `TcpStream::peek` reads bytes without removing them (`tunnelto_server/src/remote.rs:177`). The later read in `process_tcp_stream` sees the same bytes. Nothing is consumed or rewritten, so the request reaches the client unchanged.

Three constraints follow. A connection must start with an HTTP/1.x head. The head must carry a Host header. The host must end in an allowed suffix. Every other connection is dropped or answered with a fixed error, except the health path: it is answered 200 before the Host lookup, even without a Host header.

## The listener: one task per connection

`main` starts three listeners: control on `CTRL_PORT`/`CONFIG.control_port` (admits clients), network on `NET_PORT`/`CONFIG.internal_network_port` (answers instances), and data on `PORT`/`CONFIG.remote_port` (takes visitors) (`tunnelto_server/src/main.rs:86`, `tunnelto_server/src/main.rs:89`, `tunnelto_server/src/main.rs:95`). Defaults (`tunnelto_server/src/config.rs:87`): `CTRL_PORT` 5000, `PORT` 8080, `NET_PORT` 6000. `fly.toml` maps public 443 to 8080 and 10001 to 5000; 6000 stays private.

The data plane spawns one task per socket on Tokio, the asynchronous runtime.

```rust
// tunnelto_server/src/main.rs:95
    let listen_addr = format!("[::]:{}", CONFIG.remote_port);
    // …
    let listener = TcpListener::bind(listen_addr)
        .await
        .expect("failed to bind");

    loop {
        let socket = match listener.accept().await {
            Ok((socket, _)) => socket,
            // …
        };

        tokio::spawn(
            async move {
                remote::accept_connection(socket).await;
            }
            .instrument(observability::remote_trace("remote_connect")),
        );
    }
```

Each task gets a trace span (a timed unit in a distributed trace) named `remote_connect` (`tunnelto_server/src/main.rs:116`). The span records the instance identifier (`FLY_ALLOC_ID`, or a generated UUID) and one trace identifier for the connection (`tunnelto_server/src/observability.rs:5`).

## The 4 KiB peek

`accept_connection` calls `peek_http_request_host` first, which holds the only `httparse` pass (a small HTTP/1.x parser) in the data plane (`tunnelto_server/src/remote.rs:169`).

```rust
// tunnelto_server/src/remote.rs:172
    const MAX_HEADER_PEAK: usize = 4096;
    let mut buf = vec![0; MAX_HEADER_PEAK]; //1kb
    // …
    let n = match socket.peek(&mut buf).await {
        Ok(n) => n,
        Err(e) => {
            error!("failed to read from tcp socket to determine host: {:?}", e);
            return None;
        }
    };
    // …
    let mut headers = [httparse::EMPTY_HEADER; 64]; // 30 seems like a generous # of headers
    let mut req = httparse::Request::new(&mut headers);

    if let Err(e) = req.parse(&buf[..n]) {
        error!("failed to parse incoming http bytes: {:?}", e);
        return None;
    }
```

The buffer is 4096 bytes (4 kibibytes, KiB). Only these bytes are inspected. A Host header that starts later in the head is invisible, so the connection is dropped. The header array holds 64 entries.

`httparse::Request::parse` returns `Ok(Status::Complete)`, `Ok(Status::Partial)`, or `Err`. The code tests only `Err`, so a `Partial` result passes with whatever reached the buffer.

The health check runs before the Host lookup.

```rust
// tunnelto_server/src/remote.rs:202
    if req.path.map(|s| s.as_bytes()) == Some(HEALTH_CHECK_PATH) {
        let _ = socket.write_all(HTTP_OK_RESPONSE).await.map_err(|e| {
            error!("failed to write health_check: {:?}", e);
        });

        return None;
    }
```

`HEALTH_CHECK_PATH` is `/0xDEADBEEF_HEALTH_CHECK` (`tunnelto_server/src/remote.rs:160`). `HTTP_OK_RESPONSE` is `HTTP/1.1 200 OK` with `Content-Length: 2` and the body `ok` (`tunnelto_server/src/remote.rs:159`).

```rust
// tunnelto_server/src/remote.rs:224
    if let Some(Ok(host)) = req
        .headers
        .iter()
        .filter(|h| h.name.to_lowercase() == "host".to_string())
        .map(|h| std::str::from_utf8(h.value))
        .next()
    {
        tracing::info!(host=%host, path=%req.path.unwrap_or_default(), "peek request");

        return Some(StreamWithPeekedHost {
            socket,
            host: host.to_string(),
            forwarded_for,
        });
    }
```

Only the first header named `host` is read. If its value is not valid UTF-8, the connection is dropped. `forwarded_for` records `X-Forwarded-For` and is only logged. The socket moves forward; the bytes stay queued for `process_tcp_stream`.

`None` means "do not route this socket": it is dropped, or the health reply is already sent. `Some` means "route this socket by its host".

| Situation | Result | Response |
|---|---|---|
| `peek` returns 0 bytes or an error | `None` | none, socket dropped |
| Path is the health path | `None` | `200 OK`, body `ok` |
| No Host header | `None` | none, socket dropped |
| Host header present but not UTF-8 | `None` | none, socket dropped |
| Host header present and valid UTF-8 | `Some` | continue |

## Parsing the Host header

The raw Host value is not the routing name. `validate_host_prefix` parses it and strips the allowed suffix (`tunnelto_server/src/remote.rs:124`).

```rust
// tunnelto_server/src/remote.rs:124
fn validate_host_prefix(host: &str) -> Option<String> {
    let url = format!("http://{}", host);

    let host = match url::Url::parse(&url)
        .map(|u| u.host().map(|h| h.to_owned()))
        .unwrap_or(None)
    {
        Some(domain) => domain.to_string(),
        None => {
            // …
        }
    };

    let domain_segments = host.split(".").collect::<Vec<&str>>();
    let prefix = &domain_segments[0];
    let remaining = &domain_segments[1..].join(".");
    // …
    if CONFIG.allowed_hosts.contains(remaining) {
        Some(prefix.to_string())
    } else {
        None
    }
}
```

It parses a Uniform Resource Locator (URL) with the `http` scheme. `Url::host` lowercases the host and drops any port, so `app.tunnelto.dev:8080` becomes `app.tunnelto.dev`. A bad value returns `None`, and the caller writes `HTTP_INVALID_HOST_RESPONSE` (`tunnelto_server/src/remote.rs:57`).

The first segment is the tunnel name; the rest form the suffix. The suffix must appear in `CONFIG.allowed_hosts`. The tunnel name is the registered sub-domain.

`allowed_hosts` comes from `ALLOWED_HOSTS`, split on commas without trimming (`tunnelto_server/src/config.rs:50`). `a.com, b.com` stores `" b.com"`, which never matches. `fly.toml` writes `t2-svc.fly.dev,2.tunnelto.dev,t2-old.fly.dev,tunnelto.dev`.

The list is required. When `ALLOWED_HOSTS` is unset the vector is empty. `Vec::contains` then fails for every suffix. Every tunnel host gets 400, and the deployment serves no tunnels. The list is the input that makes the split meaningful.

The split also permits only one label in front of an allowed suffix. With `tunnelto.dev` in the list, `app.tunnelto.dev` gives the name `app`. `a.b.tunnelto.dev` gives the name `a` and the suffix `b.tunnelto.dev`, which fails.

## The bare host and the wormhole

Two hosts do not reach stream allocation. The exact allowed host gets a redirect.

```rust
// tunnelto_server/src/remote.rs:48
    if CONFIG.allowed_hosts.contains(&host) {
        error!("redirect to homepage");
        let _ = socket.write_all(HTTP_REDIRECT_RESPONSE).await;
        return;
    }
```

`HTTP_REDIRECT_RESPONSE` is a 301 to `https://tunnelto.dev/` (`tunnelto_server/src/remote.rs:150`). The `Location` header ends with a slash; the body is `https://tunnelto.dev` without it (`Content-Length: 20`). It compares the full host before the split.

The caller then rebinds `host` to the returned prefix (`tunnelto_server/src/remote.rs:53`). After that line, `host` is the tunnel name.

The second special host is `wormhole`. It exists because the control WebSocket can arrive on public 443. Port 443 maps to the data plane, so the data plane needs a raw path to the control port. The check runs after the split, so the prefix must be `wormhole`.

```rust
// tunnelto_server/src/remote.rs:63
    if host.as_str() == "wormhole" {
        direct_to_control(socket).await;
        return;
    }
```

`direct_to_control` dials the control port and joins two copy loops (`tunnelto_server/src/remote.rs:8`).

```rust
// tunnelto_server/src/remote.rs:8
async fn direct_to_control(mut incoming: TcpStream) {
    let mut control_socket =
        match TcpStream::connect(format!("localhost:{}", CONFIG.control_port)).await {
            Ok(s) => s,
            // …
        };

    let (mut control_r, mut control_w) = control_socket.split();
    let (mut incoming_r, mut incoming_w) = incoming.split();

    let join_1 = tokio::io::copy(&mut control_r, &mut incoming_w);
    let join_2 = tokio::io::copy(&mut incoming_r, &mut control_w);

    match futures::future::join(join_1, join_2).await { /* … */ }
}
```

The control route requires `/wormhole` (`tunnelto_server/src/control_server.rs:16`). A client on 443 reaches the data plane, and the rule forwards it to `localhost:5000`.

## Finding the client

`Connections` is a global registry with two maps: clients by identifier and hosts by sub-domain (`tunnelto_server/src/connected_clients.rs:23`). The control plane inserts into both on admission (`Connections::add`, `tunnelto_server/src/connected_clients.rs:83`). The data plane reads the host map to route and the client map to detect a dead client.

```rust
// tunnelto_server/src/remote.rs:70
    let client = match Connections::find_by_host(&host) {
        Some(client) => client.clone(),
        None => {
            match network::instance_for_host(&host).await {
                Ok((instance, _)) => {
                    network::proxy_stream(instance, socket).await;
                    return;
                }
                Err(network::Error::DoesNotServeHost) => {
                    // …
                    let _ = socket.write_all(HTTP_NOT_FOUND_RESPONSE).await;
                    return;
                }
                Err(error) => {
                    // …
                    let _ = socket.write_all(HTTP_ERROR_LOCATING_HOST_RESPONSE).await;
                    return;
                }
            }
        }
    };
```

`find_by_host` reads the `hosts` map and returns a full `ConnectedClient`, the record with the client identifier, host, anonymity flag, and queue sender (`tunnelto_server/src/connected_clients.rs:79`). The query returns the owner's `ClientId` so the control plane can reject a name that another instance already holds (`tunnelto_server/src/auth/client_auth.rs:208`); the data plane needs only the instance, because the owner allocates the stream.

All fixed responses are byte constants: six in `tunnelto_server/src/remote.rs:150`, and the last in `tunnelto_server/src/network/proxy.rs:6`.

| Constant | Status line | Body | Length |
|---|---|---|---|
| `HTTP_REDIRECT_RESPONSE` | `HTTP/1.1 301 Moved Permanently` | `https://tunnelto.dev` | 20 |
| `HTTP_INVALID_HOST_RESPONSE` | `HTTP/1.1 400` | `Error: Invalid Hostname` | 23 |
| `HTTP_NOT_FOUND_RESPONSE` | `HTTP/1.1 404` | `Error: Tunnel Not Found` | 23 |
| `HTTP_ERROR_LOCATING_HOST_RESPONSE` | `HTTP/1.1 500` | `Error: Error finding tunnel` | 27 |
| `HTTP_TUNNEL_REFUSED_RESPONSE` | `HTTP/1.1 500` | `Tunnel says: connection refused.` | 32 |
| `HTTP_OK_RESPONSE` | `HTTP/1.1 200 OK` | `ok` | 2 |
| `HTTP_ERROR_PROXYING_TUNNEL_RESPONSE` | `HTTP/1.1 500` | `Error: Error proxying tunnel` | 28 |

## Allocating a stream

A local hit creates an `ActiveStream`: the client, a generated identifier, and a queue sender (`tunnelto_server/src/active_stream.rs:9`). The queue is an unbounded channel: the sender never blocks, and messages keep their order.

```rust
// tunnelto_server/src/active_stream.rs:9
    pub fn new(client: ConnectedClient) -> (Self, UnboundedReceiver<StreamMessage>) {
        let (tx, rx) = unbounded();
        (
            ActiveStream {
                id: StreamId::generate(),
                client,
                tx,
            },
            rx,
        )
    }
```

`accept_connection` inserts the stream, splits the socket, and spawns two tasks.

```rust
// tunnelto_server/src/remote.rs:93
    let (active_stream, queue_rx) = ActiveStream::new(client.clone());
    let stream_id = active_stream.id.clone();
    // …
    let (stream, sink) = tokio::io::split(socket);

    ACTIVE_STREAMS.insert(stream_id.clone(), active_stream.clone());

    let span = observability::remote_trace("process_tcp_stream");
    tokio::spawn(
        async move {
            process_tcp_stream(active_stream, stream).await;
        }
        .instrument(span),
    );

    let span = observability::remote_trace("tunnel_to_stream");
    tokio::spawn(
        async move {
            tunnel_to_stream(host, stream_id, sink, queue_rx).await;
        }
        .instrument(span),
    );
```

Two queues exist per stream. `ConnectedClient.tx` carries control packets to the WebSocket writer. `ActiveStream.tx` carries stream messages to the visitor writer. `ACTIVE_STREAMS` lets the control reader find that second queue. The control reader, `process_client_messages`, reads the client WebSocket and routes each packet (`tunnelto_server/src/control_server.rs:190`).

```mermaid
sequenceDiagram
    participant V as Visitor
    participant R as process_tcp_stream
    participant W as tunnel_to_stream
    participant M as ACTIVE_STREAMS
    participant C as Client
    participant P as control reader
    R->>C: Init(stream_id) on ConnectedClient.tx
    C->>C: opens a local TCP connection
    V->>R: request head and body bytes
    R->>C: Data(stream_id, bytes)
    C->>P: Data frame over the WebSocket
    P->>M: get(stream_id)
    M-->>P: ActiveStream clone
    P->>W: StreamMessage::Data on ActiveStream.tx
    W->>V: write_all bytes
    V->>R: end of file
    R->>C: End(stream_id)
```

Lifecycle: `accept_connection` inserts the entry at `tunnelto_server/src/remote.rs:103`. Only `tunnel_to_stream` removes it, at `tunnelto_server/src/remote.rs:335`, when its match yields `None`. That happens on `TunnelRefused`, on `NoClientTunnel`, or when the queue closes. A normal end of file never closes the queue, because the map's stored `ActiveStream` holds a sender, so the entry stays. A read error and a sink write error also leave it.

## Server to client: Init, Data, End

`process_tcp_stream` owns the read half (`tunnelto_server/src/remote.rs:246`).

```rust
// tunnelto_server/src/remote.rs:246
async fn process_tcp_stream(mut tunnel_stream: ActiveStream, mut tcp_stream: ReadHalf<TcpStream>) {
    control_server::send_client_stream_init(tunnel_stream.clone()).await;

    let mut buf = [0; 1024];

    loop {
        // …
        let n = match tcp_stream.read(&mut buf).await {
            Ok(n) => n,
            // …
        };

        if n == 0 {
            // …
            let _ = tunnel_stream
                .client
                .tx
                .send(ControlPacket::End(tunnel_stream.id.clone()))
                .await
                .map_err(|e| {
                    error!("failed to send end signal: {:?}", e);
                });
            return;
        }

        // …
        let data = &buf[..n];
        let packet = ControlPacket::Data(tunnel_stream.id.clone(), data.to_vec());
        // …
    }
}
```

`Init`, `Data`, and `End` open, carry, and close a stream.

`Init` is first (`tunnelto_server/src/control_server.rs:171`). A failed send removes the client. The elided part is the registry check at `tunnelto_server/src/remote.rs:255` and the send at `tunnelto_server/src/remote.rs:257`. That check runs at the top of every loop pass, before each read: when `Connections::get` returns `None`, the task sends `StreamMessage::NoClientTunnel` and closes the queue.

Each read is at most 1024 bytes; `to_vec` copies it because the buffer is reused.

When the client has left, the writer turns `NoClientTunnel` into a 404, and the read half drops when `process_tcp_stream` returns.

A clean end of file sends `End` and returns (`tunnelto_server/src/remote.rs:271`). The entry stays; see the lifecycle above.

A failed `Data` send removes the client, so the next pass exits.

## Client to server: the stream queue

`tunnel_to_stream` owns the write half and the `StreamMessage` queue (`tunnelto_server/src/remote.rs:300`).

```rust
// tunnelto_server/src/remote.rs:300
async fn tunnel_to_stream(
    subdomain: String,
    stream_id: StreamId,
    mut sink: WriteHalf<TcpStream>,
    mut queue: UnboundedReceiver<StreamMessage>,
) {
    loop {
        let result = queue.next().await;

        let result = if let Some(message) = result {
            match message {
                StreamMessage::Data(data) => Some(data),
                StreamMessage::TunnelRefused => {
                    tracing::debug!(?stream_id, "tunnel refused");
                    let _ = sink.write_all(HTTP_TUNNEL_REFUSED_RESPONSE).await;
                    None
                }
                StreamMessage::NoClientTunnel => {
                    tracing::info!(%subdomain, ?stream_id, "client tunnel not found");
                    let _ = sink.write_all(HTTP_NOT_FOUND_RESPONSE).await;
                    None
                }
            }
        } else {
            None
        };

        let data = match result {
            Some(data) => data,
            None => {
                // …
                ACTIVE_STREAMS.remove(&stream_id);
                return;
            }
        };
        // …
    }
}
```

`Data` is written as is. `TunnelRefused` writes the 500 "Tunnel says: connection refused." response. `NoClientTunnel` writes the 404. Both error cases take the shutdown branch (`// …`): `shutdown()` closes the visitor half (`tunnelto_server/src/remote.rs:331`), then the task removes the entry at `tunnelto_server/src/remote.rs:335`.

A closed queue takes the same branch; the read task calls `close_channel` only after `NoClientTunnel` (`tunnelto_server/src/remote.rs:258`).

A sink write error returns without removing the entry (`tunnelto_server/src/remote.rs:342`). The writer task has dropped the visitor write half, so no task can send the rest of the reply, and the entry stays.

`TunnelRefused` comes from `ControlPacket::Refused` (`tunnelto_server/src/control_server.rs:225`).

## Multi-instance routing

The service can run as several instances. A client connects to one, so only that instance holds the host; a visitor can arrive at any instance. The data plane must find the owner before it allocates a stream. The list comes from the Domain Name System (DNS). `Config::from_env` builds `global.{FLY_APP_NAME}.internal` (`tunnelto_server/src/config.rs:65`). On Fly.io, the platform that runs the instances, that name resolves to every instance address in the private network. With `FLY_APP_NAME` unset, `gossip_dns_host` is `None`. `Instance::get_instances` logs "warning! gossip mode disabled!" and returns an empty list (`tunnelto_server/src/network/mod.rs:37`). The warning calls DNS discovery "gossip mode"; no gossip protocol runs. An empty list gives 404.

`get_instances` resolves it with `TokioAsyncResolver::tokio_from_system_conf` (`tunnelto_server/src/network/mod.rs:47`), so the private zone must be visible to the host resolver. Each address becomes an instance, and each gets one HTTP query (`tunnelto_server/src/network/mod.rs:57`):

```rust
// tunnelto_server/src/network/mod.rs:57
    async fn serves_host(self, host: &str) -> Result<(Instance, ClientId), Error> {
        let addr = SocketAddr::new(self.ip.clone(), crate::CONFIG.internal_network_port);
        let url = format!("http://{}", addr.to_string());
        let client = reqwest::Client::new();
        let response = client
            .get(url)
            .timeout(std::time::Duration::from_secs(2))
            .query(&HostQuery { host: host.to_string() })
            .send()
            .await
            .map_err(|e| {
                tracing::error!(error=?e, "failed to send a host query");
                e
            })?;
        let status = response.status();
        let result: HostQueryResponse = response.json().await?;
        // …
        match (status, result.client_id) {
            (StatusCode::OK, Some(client_id)) => Ok((self, client_id)),
            _ => Err(Error::DoesNotServeHost),
        }
    }
```

The request is `GET http://{ip}:{NET_PORT}/?host={name}` with a 2-second timeout. A 200 with `Some(client_id)` is a hit. Any other status whose body parses as `HostQueryResponse` is `DoesNotServeHost`. A connect error, timeout, or JSON parse error is `Error::Request`. The owner answers from its `hosts` map (`tunnelto_server/src/network/server.rs:34`).

`instance_for_host` runs all queries at once (`tunnelto_server/src/network/mod.rs:92`).

```rust
// tunnelto_server/src/network/mod.rs:92
pub async fn instance_for_host(host: &str) -> Result<(Instance, ClientId), Error> {
    let instances = Instance::get_instances()
        .await?
        .into_iter()
        .map(|i| i.serves_host(host).boxed());

    if instances.len() == 0 {
        return Err(Error::DoesNotServeHost);
    }

    let instance = select_ok(instances).await?.0;
    Ok(instance)
}
```

`select_ok` returns the first success; a failure does not cancel the others. If every instance fails, it returns the error of the last future to fail, so completion time, not list order, decides. A parsed answer that is not a hit gives `DoesNotServeHost` (404); a connect error, timeout, or JSON parse error gives `Error::Request` (500). The slowest failure wins, so a timeout that outlasts the other failures produces 500.

`proxy_stream` closes the gap between the visitor socket and the owner (`tunnelto_server/src/network/proxy.rs:9`).

```rust
// tunnelto_server/src/network/proxy.rs:9
pub async fn proxy_stream(instance: Instance, mut stream: TcpStream) {
    let addr = SocketAddr::new(instance.ip, crate::CONFIG.remote_port);
    let mut instance = match TcpStream::connect(addr).await {
        Ok(stream) => stream,
        // …
    };

    let (mut i_read, mut i_write) = instance.split();
    let (mut r_read, mut r_write) = stream.split();

    let _ = futures::future::join(
        tokio::io::copy(&mut r_read, &mut i_write),
        tokio::io::copy(&mut i_read, &mut r_write),
    )
    .await;
}
```

The proxy dials the owner on its public `remote_port`. The `copy` loops run with `join`, not `select_ok`, so both must finish. If one direction stays open after the other ends, `join` keeps the task and both sockets alive until it closes. The owner runs the same pipeline on the new socket. Because the first peek consumed nothing, the owner reads the same head bytes and routes them again.

```mermaid
flowchart TD
    A["Visitor on instance A"] --> B["peek 4096 bytes, take Host"]
    B --> C{"find_by_host(prefix)"}
    C -- "hit" --> D["allocate stream, copy locally"]
    C -- "miss" --> E["get_instances"]
    E --> F["DNS global.FLY_APP_NAME.internal"]
    F --> G["GET per IP on NET_PORT, 2 s timeout"]
    G --> H{"any 200 with client_id?"}
    H -- "no" --> I["404, or 500 on network error"]
    H -- "yes" --> J["proxy_stream dials owner on remote_port"]
    J --> K["instance B repeats the pipeline"]
    K --> L["instance B finds the client"]
```

## Aha: the front door is a header, not a protocol

**Aha:** The data plane inspects the request twice: one `httparse` pass over the head, and one `url::Url` parse of the Host value. Neither consumes nor rewrites the bytes. The peek window is 4096 bytes, but a typical head is only a few hundred. After that the tunnel carries an arbitrary byte stream in both directions. A WebSocket upgrade, an event stream, or a binary protocol with an HTTP head all take this path. The server never sees the body, so it cannot mis-parse it. A protocol that does not start with an HTTP/1.x head, or that lacks a Host header, is dropped with no reply, except the health path, which is answered 200 before the Host check. The Host header of the first request decides the owner for the whole connection. An HTTP client can send several requests on one connection, but a later Host change cannot switch tunnels. The check is a routing key, not a security boundary: the allow list, not the header, decides which suffixes can exist.

## Source map

| File | Key lines | What it decides |
|---|---|---|
| `tunnelto_server/src/main.rs` | 86-118 | listeners, accept, task |
| `tunnelto_server/src/config.rs` | 50-52, 65-67, 87-89 | allow list, DNS, ports |
| `tunnelto_server/src/remote.rs` | 8-30 | raw copy to the control port |
| | 32-122 | peek, lookup, allocation |
| | 124-147 | Host rules |
| | 150-160 | responses |
| | 169-242 | peek, Host |
| | 246-297 | visitor to client |
| | 300-347 | client to visitor |
| `tunnelto_server/src/active_stream.rs` | 1-30 | stream, map |
| `tunnelto_server/src/connected_clients.rs` | 23-89 | registry, host lookup |
| `tunnelto_server/src/network/mod.rs` | 14-27, 37-54 | errors, DNS |
| | 57-105 | query, `select_ok` |
| `tunnelto_server/src/network/server.rs` | 7-39 | internal answer |
| `tunnelto_server/src/network/proxy.rs` | 6-27 | proxy to the owner |
| `tunnelto_server/src/control_server.rs` | 16, 171-186, 190-247 | route, `Init` |
| `tunnelto_lib/src/lib.rs` | 119-136, 151-204 | packets, wire |

## What to read next

- The WebSocket side that receives `Init`, `Data`, and `End`: [Server Control Plane](./04-server-control-plane.md).
- The five packet types and the 9-byte header: [Wire Protocol](./02-wire-protocol.md).
- The client that opens the local connection: [Client](./03-client.md).
- Ports, Transport Layer Security (TLS), and the limits of the host check: [Operations and Security](./07-operations-and-security.md).
