---
title: Tunnelto Overview
---

# Tunnelto Overview

Tunnelto gives a local web server a public Uniform Resource Locator (URL) with one command. A small client keeps one WebSocket open to a control server. A public listener reads the `Host` header of each visitor connection, finds the client that owns that name, and carries the bytes over the WebSocket. This document reads the fork `markdegrootnl/tunnelto` at revision `b9297b8`, which replaces database authentication with one static token. The overview gives the request path, the planes, the crates, the fork change, and the mental model.

## What Tunnelto does

After one setup step, one command starts a tunnel. The client is a Command Line Interface (CLI) program named `tunnelto`.

```shell
tunnelto set-auth --key "$AUTH_TOKEN"   # same value as the server's AUTH_TOKEN
tunnelto --port 8000                    # forward to local port 8000
```

`set-auth` writes the key to `~/.tunnelto/key.token`; `--key` sets it for one run (`tunnelto/src/config.rs:14-15`, `tunnelto/src/config.rs:97-113`). `--port` defaults to 8000; `--host` defaults to `localhost` (`tunnelto/src/config.rs:41-49`). The operator sets `AUTH_TOKEN` on the server and gives the same string to each client (`tunnelto_server/src/config.rs:82`, `tunnelto/src/config.rs:118-134`).

The server answers with `<sub-domain>.<TUNNEL_HOST>`, and `TUNNEL_HOST` defaults to `tunnelto.dev` (`tunnelto_server/src/control_server.rs:145-150`, `tunnelto_server/src/config.rs:80`). Without `--subdomain` it makes an 8-character random name (`tunnelto_lib/src/lib.rs:46-53`). The client prints the public URL, the forward address, and a dashboard address (`tunnelto/src/cli_ui.rs:40-79`). It serves the dashboard on an ephemeral local port, and the page shows captured traffic (`tunnelto/src/introspect/mod.rs:44-86`, `tunnelto/src/main.rs:57`).

## The request path

The server has two planes. The control plane carries the client WebSocket and control frames; the data plane carries visitor bytes. Fly.io, the hosting platform, ends Transport Layer Security (TLS) at its edge for both planes; the server side is plain Transmission Control Protocol (TCP) (`fly.toml:28`, `fly.toml:47`). The planes are one process: the data plane puts packets into the client channel (`tunnelto_server/src/remote.rs:289`), and the control plane WebSocket task sends them (`tunnelto_server/src/control_server.rs:74-92`).

```mermaid
sequenceDiagram
    participant B as Browser
    participant E as Fly.io edge
    participant S as Data plane
    participant C as Tunnelto client
    participant L as Local server

    B->>E: request demo.tunnelto.dev
    E->>S: plain TCP to 8080
    S->>S: peek 4096, parse Host
    S->>S: allocate stream
    S->>C: Init, then Data
    C->>L: TCP connect, write
    L-->>C: reply bytes
    C-->>S: Data
    S-->>E: bytes
    E-->>B: reply
```

The steps are:

1. The browser resolves `demo.tunnelto.dev` through the Domain Name System (DNS) to the Fly.io edge on 443, which forwards plain TCP to 8080 (`fly.toml:38-48`). `main` accepts the socket and calls `accept_connection` (`tunnelto_server/src/main.rs:104-117`, `tunnelto_server/src/remote.rs:33-43`).
2. `peek_http_request_host` peeks up to 4,096 bytes (`peek` consumes nothing and does not wait for more bytes), parses the head, and takes the `Host` header (`tunnelto_server/src/remote.rs:172-177`, `tunnelto_server/src/remote.rs:193-199`, `tunnelto_server/src/remote.rs:224-238`).
3. `validate_host_prefix` uses the first label, `demo`, as the sub-domain; the rest must be in `ALLOWED_HOSTS`, the list of accepted domains, or the visitor gets `400 Error: Invalid Hostname` (`tunnelto_server/src/remote.rs:124-147`, `tunnelto_server/src/remote.rs:151-152`, `fly.toml:10`).
4. `Connections::find_by_host("demo")` looks up the `hosts` map (host string to client) (`tunnelto_server/src/remote.rs:69`, `tunnelto_server/src/connected_clients.rs:79-81`). The server can run several instances; if this one does not own the host, `network::instance_for_host` asks the other instances over the internal network (`tunnelto_server/src/remote.rs:73-77`).
5. The server creates an `ActiveStream` record: an 8-byte stream identifier (ID), the owning client, and a byte channel (`tunnelto_server/src/active_stream.rs:1-19`, `tunnelto_lib/src/lib.rs:120-127`). It sends `ControlPacket::Init`, which only announces the stream (`tunnelto_server/src/remote.rs:248`, `tunnelto_server/src/control_server.rs:171-186`, `tunnelto/src/main.rs:265-267`).
6. The server reads the visitor socket in 1,024-byte parts, one `Data` per part (`tunnelto_server/src/remote.rs:251-289`); the `tunnel_client` task writes each packet as one binary WebSocket message (`tunnelto_server/src/control_server.rs:87-92`, `tunnelto_server/src/control_server.rs:251-271`). The client reads the packet (`tunnelto/src/main.rs:161-171`). On the first `Data` of a stream, `setup_new_stream` opens a TCP connection to `localhost:8000` (`tunnelto/src/main.rs:301-307`, `tunnelto/src/local.rs:25-33`).
7. The client writes the request (`tunnelto/src/local.rs:144-146`), reads the reply in 4,096-byte parts, and returns `Data` (`tunnelto/src/local.rs:95-121`). The server maps it to the stream (`tunnelto_server/src/control_server.rs:220-246`) and writes to the visitor socket (`tunnelto_server/src/remote.rs:340`).
8. When the visitor closes, the server sends `End` (`tunnelto_server/src/remote.rs:271-281`).

Two failures matter. If the local server refuses, the client sends `Refused`, and the visitor gets a `500` with `Tunnel says: connection refused.`. If no client owns the host, the visitor gets a `404` with `Error: Tunnel Not Found` (`tunnelto/src/local.rs:25-32`, `tunnelto_server/src/remote.rs:153-158`, `tunnelto_server/src/remote.rs:312-315`).

The client learns of the local end as EOF on the local socket. It removes the stream, closes the socket, and sends nothing (`tunnelto/src/local.rs:97-107`). It cannot send `End`: the server rejects a client `End` (`tunnelto_server/src/control_server.rs:229-232`). A keep-alive local server never sends EOF, so the stream stays until the visitor closes. After `End`, the client sleeps 5 seconds, then closes the local socket (`tunnelto/src/main.rs:283-292`); the source gives no reason, and the delay lets late bytes arrive. The server does not wait. Cleanup is partial: a stream leaves `ACTIVE_STREAMS` only when its byte queue closes (`tunnelto_server/src/remote.rs:327-337`). A visitor close does not close that queue, because the map keeps a sender, and `Connections::remove` does not drain streams (that code is commented out, `tunnelto_server/src/connected_clients.rs:58-65`).

## Control plane and data plane

Three listeners exist. Two are planes; the third is a side channel between instances.

| Plane | Purpose | Internal port | Public port | Wire protocol |
|---|---|---|---|---|
| Control | Client handshake, token check, control frames | 5000 (`tunnelto_server/src/config.rs:87`) | 10001 (`fly.toml:29`) | WebSocket over Hypertext Transfer Protocol (HTTP) |
| Data | Visitor bytes | 8080 (`tunnelto_server/src/config.rs:88`) | 443 (`fly.toml:48`) | Plain TCP after the edge |
| Internal network | Host lookup and proxy between instances | 6000 default (`tunnelto_server/src/config.rs:89`), 10002 in `fly.toml:11` | None | HTTP query, then TCP proxy |

The control plane starts through `control_server::spawn` (`tunnelto_server/src/main.rs:86`). It is a `warp` HTTP server (a Rust HTTP library) with two routes: `/wormhole` for clients and `/health_check` (`tunnelto_server/src/control_server.rs:11-28`). The data plane is a raw `TcpListener` on `CONFIG.remote_port` (`tunnelto_server/src/main.rs:95-118`).

The internal network is not a third plane. It serves both planes: it answers a host query with JSON (JavaScript Object Notation) (`tunnelto_server/src/network/server.rs:13-18`, `tunnelto_server/src/network/server.rs:34-39`), and it forwards a visitor TCP connection to the instance that owns the host (`tunnelto_server/src/network/mod.rs:57-77`, `tunnelto_server/src/network/proxy.rs:9-27`).

Both TLS paths have the same shape. On the data plane the edge maps public 443 to 8080 (`fly.toml:38-48`). On the control plane the client uses `wss` (WebSocket Secure) to public 10001; the edge ends TLS, and the control server receives plain TCP on 5000 (`tunnelto/src/config.rs:157-165`, `fly.toml:19-29`).

The data plane also routes to the control port. A request for the sub-domain `wormhole` is piped to `localhost:5000` (`tunnelto_server/src/remote.rs:62-66`, `tunnelto_server/src/remote.rs:8-30`). This lets a control WebSocket reach 5000 through the public data port. The server blocks `wormhole` as a user sub-domain (`fly.toml:12`, `tunnelto_server/src/auth/client_auth.rs:196-201`).

The registry is two maps in `CONNECTIONS`. `clients` maps `ClientId` to `ConnectedClient`; `hosts` maps host string to `ConnectedClient`. `Connections::add` writes both (`tunnelto_server/src/connected_clients.rs:23-26`, `tunnelto_server/src/connected_clients.rs:83-88`). A `ConnectedClient` holds the id, host, anonymous flag and an unbounded `ControlPacket` channel (`tunnelto_server/src/connected_clients.rs:5-11`). `ACTIVE_STREAMS` maps `StreamId` to `ActiveStream`, which holds the id, client and an unbounded `StreamMessage` channel (`tunnelto_server/src/active_stream.rs:1-6`, `tunnelto_server/src/active_stream.rs:22`). `StreamMessage` is `Data(bytes)` plus a refusal or close signal (`tunnelto_server/src/active_stream.rs:25-30`, `tunnelto/src/main.rs:40-44`).

One token gives one identity. Two clients with the same token get the same `ClientId`. The `clients` map keeps the newest, the `hosts` map keeps both hosts, and `remove` deletes the shared client entry for both (`tunnelto_server/src/connected_clients.rs:42-66`). Host routing still works, but liveness is shared: a live client can fail `Connections::get(&client.id)` (`tunnelto_server/src/remote.rs:255-259`) until its next ping re-adds it (`tunnelto_server/src/control_server.rs:233-236`); an active stream can then get `NoClientTunnel`, which the data plane answers with `404` (`tunnelto_server/src/remote.rs:317-321`).

## The three crates

| Crate | Kind | One line |
|---|---|---|
| `tunnelto_lib` | Library | Wire types: `ClientHello`, `ServerHello`, `ClientId`, `StreamId`, `ControlPacket` (`tunnelto_lib/src/lib.rs:1-205`) |
| `tunnelto` | Binary | Client: control loop, forwarding, dashboard (`tunnelto/src/main.rs`, `tunnelto/src/local.rs`) |
| `tunnelto_server` | Binary | Server: control server, listener, registry, network (`tunnelto_server/src/main.rs`) |

Both binaries depend on the library; the library depends on neither.

## The fork's change

This source is `markdegrootnl/tunnelto` at revision `b9297b8`; the commit before it replaced database authentication with a static token. `AUTH_TOKEN` holds the secret (`tunnelto_server/src/config.rs:82`), and the server compares the client key with it:

```rust
if CONFIG.auth_token == *_auth_key {
    Ok(AuthResult::Available)
} else {
    Ok(AuthResult::PaymentRequired)
}
```

`tunnelto_server/src/auth/auth_token.rs:15-25`

The global `AUTH_DB_SERVICE` now holds `TokenAuth` (`tunnelto_server/src/main.rs:44`); `PaymentRequired` becomes `AuthFailed` (`tunnelto_server/src/auth/client_auth.rs:110-119`). Anonymous clients are refused before any other check (`tunnelto_server/src/auth/client_auth.rs:46-51`); the old code remains as comments (`tunnelto_server/src/auth/client_auth.rs:52-72`).

`auth_db.rs` still compiles and is re-exported (`tunnelto_server/src/auth/mod.rs:7`, `tunnelto_server/src/main.rs:21`), but no call site uses `AuthDbService`. It would open DynamoDB in `us-east-1` and read three tables (`tunnelto_server/src/auth/auth_db.rs:25`, `tunnelto_server/src/auth/auth_db.rs:30-46`).

The fork does not issue reconnect tokens. The server makes one only for an anonymous client (`tunnelto_server/src/control_server.rs:109-121`), and no accepted client is anonymous. The client sends one only when it has no key (`tunnelto/src/main.rs:200-207`), which creates `ClientType::Anonymous` (`tunnelto_lib/src/lib.rs:80-87`), and the server rejects that.

## The smallest correct mental model

Three rules describe everything.

1. One WebSocket for each client (`tunnelto_server/src/control_server.rs:83-101`).
2. One stream for each visitor TCP connection (`tunnelto_server/src/remote.rs:92-103`).
3. All traffic after the handshake uses `ControlPacket` frames.

```mermaid
flowchart TD
    V1["Visitor 1"] --> S1["stream a"]
    V2["Visitor 2"] --> S2["stream b"]
    S1 --> W["One WebSocket"]
    S2 --> W
    W --> C["Tunnelto client"]
    C --> L["Local sockets, port 8000"]
```

| Packet | First byte | Layout | Direction | Meaning |
|---|---|---|---|---|
| `Init` | `0x01` | 8-byte stream ID | Server to client | Announce a new stream |
| `Data` | `0x02` | 8-byte stream ID, then bytes | Both | Payload |
| `Refused` | `0x03` | 8-byte stream ID | Client to server | Local connect failed |
| `End` | `0x04` | 8-byte stream ID | Server to client | Visitor side finished |
| `Ping` | `0x05` | Constant 8-byte marker, then an optional token | Both | Keepalive |

`serialize` writes one control byte and the 8-byte stream ID, then any payload; `deserialize` rejects frames under 9 bytes (`tunnelto_lib/src/lib.rs:152-165`, `tunnelto_lib/src/lib.rs:178-180`). Each frame is one WebSocket binary message, so the boundary gives the length. The server pings every 30 seconds (`tunnelto_lib/src/lib.rs:146`); the client answers `Ping(None)` (`tunnelto/src/main.rs:268-275`), which the server treats as a pong (`tunnelto_server/src/control_server.rs:233-236`).

The handshake is JSON, not frames: `ClientHello`, then `ServerHello`, then frames (`tunnelto_server/src/auth/client_auth.rs:19-27`).

| Message | Fields |
|---|---|
| `ClientHello` | `id` (deprecated, ignored), `sub_domain` (optional), `client_type` (`Auth { key }` or `Anonymous`), `reconnect_token` (optional) (`tunnelto_lib/src/lib.rs:61-68`, `tunnelto_lib/src/lib.rs:90-94`) |
| `ServerHello` | `Success { sub_domain, hostname, client_id }`, `SubDomainInUse`, `InvalidSubDomain`, `AuthFailed`, `Error(text)` (`tunnelto_lib/src/lib.rs:30-42`) |

Two channel types carry the work. The control packet channel is an unbounded `UnboundedSender<ControlPacket>` per client (`tunnelto_server/src/connected_clients.rs:10`). The per-stream byte channel is an unbounded `UnboundedSender<StreamMessage>`: `Data(Vec<u8>)`, `TunnelRefused` or `NoClientTunnel` on the server (`tunnelto_server/src/active_stream.rs:5`, `tunnelto_server/src/active_stream.rs:25-30`), and `Data(Vec<u8>)` or `Close` on the client (`tunnelto/src/main.rs:40-44`).

**Aha:** The server never parses a body. `peek_http_request_host` reads only the head, takes `Host`, and returns the same socket (`tunnelto_server/src/remote.rs:169-242`). The peek is non-destructive, so the local server gets the original bytes. After the head, the plane copies bytes both ways (`tunnelto_server/src/remote.rs:263-289`, `tunnelto_server/src/remote.rs:340`). So a protocol passes if its first message is an HTTP head with `Host`: a WebSocket upgrade, a chunked upload, an open-ended response. The limit is at the start: the single peek, at most 4,096 bytes, must contain an HTTP head with `Host`, or the connection drops (`tunnelto_server/src/remote.rs:196-199`, `tunnelto_server/src/remote.rs:240-241`). Raw TCP cannot enter. There is no backpressure: both directions use unbounded channels (`tunnelto_server/src/control_server.rs:74`, `tunnelto_server/src/active_stream.rs:10`), so a slow reader grows the queues.

## Source map

| Path | What it shows |
|---|---|
| `fly.toml` | Services, ports, TLS handlers, environment |
| `tunnelto_lib/src/lib.rs` | Hello types, identifiers, frame format |
| `tunnelto/src/main.rs` | Client control loop and packet handling |
| `tunnelto/src/local.rs` | Local TCP setup and forwarding |
| `tunnelto_server/src/main.rs` | Listeners and global state |
| `tunnelto_server/src/remote.rs` | Host peek, stream allocation, copy loops |
| `tunnelto_server/src/control_server.rs` | WebSocket admission, ping, packet routing |
| `tunnelto_server/src/connected_clients.rs` | The two registry maps |
| `tunnelto_server/src/auth/client_auth.rs` | Token handshake and anonymous rejection |
| `tunnelto_server/src/auth/auth_db.rs` | Compiled but unused database code |

## What to read next

- [01-architecture.md](01-architecture.md): crates, processes, dependency direction.
- [02-wire-protocol.md](02-wire-protocol.md): handshake, frames, stream identifier, reconnect token.
- [03-client.md](03-client.md): client life cycle, forwarding, local TLS, reconnect.
- [04-server-control-plane.md](04-server-control-plane.md): admission, token check, sub-domain rules, ping.
- [05-server-data-plane.md](05-server-data-plane.md): peek, stream allocation, refusal, cleanup, multi-instance routing.
- [06-introspection-dashboard.md](06-introspection-dashboard.md): capture, parsing, replay.
- [07-operations-and-security.md](07-operations-and-security.md): deployment, TLS boundary, security limits, unused code.
- [README.md](README.md): index.
