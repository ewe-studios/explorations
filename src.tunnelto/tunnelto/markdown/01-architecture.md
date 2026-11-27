---
title: Architecture
---

# Architecture

Tunnelto gives a local web server a public address. The address is a sub-domain name under a shared domain (`tunnelto_lib/src/lib.rs:32-42`; `tunnelto_server/src/auth/client_auth.rs:74-143`). A visitor opens a Transmission Control Protocol (TCP) connection to a public port on the server. The server reads the Hypertext Transfer Protocol (HTTP) Host header, finds the client that owns that name, and moves the visitor bytes to that client over a WebSocket. The server gives each visitor connection an 8-byte stream identifier (`tunnelto_lib/src/lib.rs:119-135`). `ControlPacket::Init` announces that identifier, but it is informational. The client logs `Init` and does nothing else (`tunnelto/src/main.rs:265-267`). The client opens a local TCP socket when the first `Data` packet for that identifier arrives (`tunnelto/src/main.rs:301-308`). The return path uses the same identifier.

The code is three Rust crates in one Cargo workspace and two logical network planes. `tunnelto_lib` holds the shared wire types. `tunnelto` is the client binary. `tunnelto_server` is the server binary. Both binaries use the Tokio asynchronous runtime. The control plane admits a client, keeps a registry and carries control messages. The data plane carries visitor bytes. The control WebSocket is the only client-to-server transport. Across server instances, the internal HTTP lookup and a TCP proxy carry the query and the bytes (`tunnelto_server/src/network/mod.rs:92-105`; `tunnelto_server/src/network/proxy.rs:9-27`). The planes are two entry paths. The internal lookup is a third listener, not a third plane; it supports the data plane's cross-instance routing.

## 1. Three crates, one workspace

The workspace names three members and excludes one:

```toml
[workspace]

members = [
    "tunnelto_lib",
    "tunnelto",
    "tunnelto_server",
]

exclude = [
    "tunnelto_proxy"
]
```

This is `Cargo.toml:1-11`. Each manifest keeps its own version. The client and the library report `0.1.19`; the server reports `0.1.10` (`tunnelto/Cargo.toml:4`, `tunnelto_lib/Cargo.toml:4`, `tunnelto_server/Cargo.toml:4`).

| Crate | Kind | Job | Key dependencies | Dependents |
|-------|------|-----|------------------|------------|
| `tunnelto_lib` | library | shared hello messages, client and stream identifiers and control packets | `serde`, `serde_json`, `rand`, `base64`, `sha2` (`tunnelto_lib/Cargo.toml:11-16`) | `tunnelto`, `tunnelto_server` |
| `tunnelto` | binary at `tunnelto/src/main.rs` (`tunnelto/Cargo.toml:11-13`) | client: Command Line Interface (CLI), control WebSocket, local stream copy, local dashboard, update check | `tokio`, `tokio-tungstenite`, `warp`, `askama`, `reqwest`, `structopt`, `tunnelto_lib` (`tunnelto/Cargo.toml:15-46`) | ships to the user |
| `tunnelto_server` | binary at `tunnelto_server/src/main.rs` (`tunnelto_server/Cargo.toml:11-13`) | server: admission, registry, public TCP accept, internal lookup, multi-instance proxy | `warp`, `dashmap`, `reqwest`, `trust-dns-resolver`, `rusoto`, `tracing`, `tunnelto_lib` (`tunnelto_server/Cargo.toml:15-46`) | ships to the operator |

`rusoto` is the Rust Amazon Web Services SDK; DynamoDB is its managed NoSQL database. `rusoto` backs the `auth_db` module, which the selected `TokenAuth` does not use (`tunnelto_server/src/auth/auth_db.rs:14-28`; `tunnelto_server/src/main.rs:44`).

## 2. The dependency graph points at the protocol crate

```mermaid
flowchart TD
    client["tunnelto<br/>client binary"]
    server["tunnelto_server<br/>server binary"]
    lib["tunnelto_lib<br/>shared wire types"]
    client -->|"depends on"| lib
    server -->|"depends on"| lib
```

`tunnelto_lib` sits at the bottom. Both binaries point down to it, and nothing points up from it. The library depends on five small crates only:

```toml
[dependencies]
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
rand = "0.7.3"
base64 = "0.11.0"
sha2 = "0.9.1"
```

This is `tunnelto_lib/Cargo.toml:11-16`. The library has no Tokio, `warp`, socket code or HTTP server. It defines data and encodes bytes. Both binaries import it by path (`tunnelto/Cargo.toml:16`, `tunnelto_server/Cargo.toml:16`).

The protocol is a separate crate because two programs must agree on the same bytes. If the types lived in a binary, the other program could not use them. One library keeps the hello messages and control packets in one place. A protocol change compiles into both programs from one source.

## 3. One process per side, with small tasks

The client is one process. It keeps one control WebSocket, one local TCP socket per stream (default `localhost:8000`; `tunnelto/src/config.rs:41-49`) and one dashboard (`tunnelto/src/main.rs:191-192`; `tunnelto/src/local.rs:25`; `tunnelto/src/introspect/mod.rs:44`). It can wrap the local socket in Transport Layer Security (TLS) (`tunnelto/src/local.rs:35-58`). A restart loop wraps the control connection (`tunnelto/src/main.rs:59-105`).

The server is one process with three listeners:

| Listener | Default port | Source | Job |
|----------|--------------|--------|-----|
| Control WebSocket | 5000 | `tunnelto_server/src/config.rs:87`; `tunnelto_server/src/control_server.rs:16` | admit a client, keep the registry, send ping and stream control |
| Internal HTTP lookup | 6000 | `tunnelto_server/src/config.rs:89`; `tunnelto_server/src/main.rs:89` | answer "does this instance serve host H?" |
| Public data TCP | 8080 | `tunnelto_server/src/config.rs:88`; `tunnelto_server/src/main.rs:95-101` | accept a visitor, read Host, run the stream |

`CTRL_PORT` is the control listener (5000), `PORT` is the public data listener (8080), and `NET_PORT` is the internal lookup (6000) (`tunnelto_server/src/config.rs:87-89`). The cross-instance proxy dials `PORT`; the lookup query dials `NET_PORT`. On Fly.io, external `10001` maps to internal `5000`, external `443` maps to internal `8080`, and `NET_PORT` is `10002` (`fly.toml:11`, `fly.toml:19-29`, `fly.toml:38-48`). The Fly edge terminates TLS (`fly.toml:27-29`, `fly.toml:46-48`). The internal port uses the private network (`fly.toml:16-17`). The default control address uses WebSocket Secure: `wss://wormhole.tunnelto.dev:10001/wormhole` (`tunnelto/src/config.rs:11-12`, `tunnelto/src/config.rs:160-165`).

`main` starts the control server (`tunnelto_server/src/main.rs:86`) and the internal service (`tunnelto_server/src/main.rs:89`). It binds `[::]:PORT` and spawns `remote::accept_connection` for each socket (`tunnelto_server/src/main.rs:95-118`).

Each client gets two tasks and a ping task. `tunnel_client` writes frames to the socket. `process_client_messages` reads and routes frames. The ping task sends an application `ControlPacket::Ping` every 30 seconds, not a WebSocket frame (`tunnelto_server/src/control_server.rs:87-136`; `tunnelto_lib/src/lib.rs:146`). There is no client timer and no server timeout. The server removes the client only when a send or read reports a close or error (`tunnelto_server/src/control_server.rs:190-248`). A client Ping only refreshes the registry entry (`tunnelto_server/src/control_server.rs:233-237`). A silent half-open socket can linger until the transport or channel reports an error. Each stream gets two tasks: `process_tcp_stream` moves visitor bytes to the client, and `tunnel_to_stream` moves them back to the visitor (`tunnelto_server/src/remote.rs:106-121`). On the client, `setup_new_stream` starts one task per direction (`tunnelto/src/local.rs:65-82`).

```mermaid
flowchart LR
    visitor["Visitor"]
    subgraph serverProcess["tunnelto_server process"]
        publicListener["Public TCP listener<br/>remote_port 8080"]
        registry["CONNECTIONS<br/>client and host maps"]
        controlListener["Control WebSocket<br/>control_port 5000"]
        lookupListener["Internal HTTP lookup<br/>internal_network_port 6000"]
        activeStream["ACTIVE_STREAMS<br/>one stream per visitor"]
    end
    subgraph clientProcess["tunnelto process"]
        clientSocket["Control WebSocket"]
        localSocket["Local TCP socket<br/>one per stream"]
    end
    localApp["Local web server"]
    visitor -->|"HTTP request"| publicListener
    publicListener -->|"Host value to client lookup"| registry
    registry --> activeStream
    activeStream -->|"ControlPacket Data"| controlListener
    controlListener <-->|"WebSocket frames"| clientSocket
    clientSocket --> localSocket
    localSocket -->|"raw bytes"| localApp
    registry -.->|"host not local"| lookupListener
```

## 4. Module map

```text
tunnelto/src
├── main.rs          entry, global state, control loop, packet handler
├── config.rs        CLI flags, environment, control Uniform Resource Locator (URL), local address
├── local.rs         one local TCP socket per stream, byte copy, optional TLS
├── cli_ui.rs        spinner and startup table
├── error.rs         client error type
├── update.rs        GitHub release check
└── introspect/
    ├── mod.rs       dashboard server, request store, replay
    └── console_log.rs  console output of captured requests
```

The server has more modules:

```text
tunnelto_server/src
├── main.rs               entry, statics, observability, three listeners
├── config.rs             environment to Config
├── control_server.rs     /wormhole admission, per-client tasks, ping
├── remote.rs             public TCP accept, host peek, stream pair
├── connected_clients.rs  CONNECTIONS: client map and host map
├── active_stream.rs      ActiveStream and StreamMessage
├── network/
│   ├── mod.rs            Domain Name System (DNS) discovery, instance_for_host
│   ├── server.rs         internal HTTP lookup and health check
│   └── proxy.rs          TCP proxy to the owning instance
├── auth/
│   ├── mod.rs            AuthService trait, signing key, AuthResult
│   ├── client_auth.rs    hello parse, sub-domain validation, authentication
│   ├── auth_token.rs     static AUTH_TOKEN check
│   ├── auth_db.rs        DynamoDB authentication, compiled but not selected
│   └── reconnect_token.rs  signed, expiring reconnect token
└── observability.rs      tracing spans for Honeycomb, a hosted tracing service
```

The `AUTH_DB_SERVICE` static has a historical name. Its type is `TokenAuth`, not a database client (`tunnelto_server/src/main.rs:44`; `tunnelto_server/src/auth/auth_token.rs:6-26`). "Selected" means the static's type chooses the token check: `TokenAuth` compares the key with `CONFIG.auth_token` (`tunnelto_server/src/auth/auth_token.rs:15-25`), and `tunnelto_server/src/auth/auth_db.rs` stays compiled but unused.

## 5. Two planes, one WebSocket

The planes differ by listener and by who starts the conversation. They do not use two sockets. The client opens the control WebSocket; the visitor opens the data TCP connection.

| Plane | Entry point | Job | Parses HTTP body? |
|-------|-------------|-----|-------------------|
| Control | control WebSocket on port 5000 | admission, registry, ping, stream init and stream end | no |
| Data | public TCP listener on port 8080 | host lookup, stream allocation, byte forwarding | no |

The control plane does four jobs. It checks the blocked Internet Protocol (IP) list (`tunnelto_server/src/control_server.rs:61-65`). It parses the first JavaScript Object Notation (JSON) message and authenticates the sub-domain (`tunnelto_server/src/auth/client_auth.rs:36-143`). It adds the client to `CONNECTIONS` (`tunnelto_server/src/control_server.rs:74-81`). It handles ping and reconnect and sends stream init (`tunnelto_server/src/control_server.rs:104-186`).

The data plane does four jobs. It peeks the request headers and reads Host (`tunnelto_server/src/remote.rs:169-242`). `ALLOWED_HOSTS` is a comma-separated environment variable (`tunnelto_server/src/config.rs:50-52`). A full Host in the list is redirected, and a Host is accepted only when its suffix after the first label is in the list (`tunnelto_server/src/remote.rs:48-60`, `tunnelto_server/src/remote.rs:124-147`). It is an ingress filter, not the sub-domain registry. It finds the client or asks another instance (`tunnelto_server/src/remote.rs:69-90`). It copies bytes both ways and sends stream end on close (`tunnelto_server/src/remote.rs:100-121`, `tunnelto_server/src/remote.rs:271-281`).

The data plane never parses an HTTP body. The dashboard is a local `warp` server in the client; it stores captured copies and serves inspector, detail and replay pages (`tunnelto/src/introspect/mod.rs:40-45`). It is not part of the forwarding decision; the copy sends ignore errors (`tunnelto/src/local.rs:60-63`, `tunnelto/src/local.rs:121`, `tunnelto/src/local.rs:149`). The data plane reads at most the first 4096 bytes:

```rust
/// Note we return out if the host header is not found
/// within the first 4kb of the request.
const MAX_HEADER_PEAK: usize = 4096;
let mut buf = vec![0; MAX_HEADER_PEAK]; //1kb
```

This is `tunnelto_server/src/remote.rs:170-173`. The `//1kb` comment is stale; the constant is 4096. It uses `socket.peek`, so the bytes stay in the socket. It runs `httparse` over the peeked bytes to get the request line and headers (`tunnelto_server/src/remote.rs:193-199`). After that it splits the socket and copies raw bytes (`tunnelto_server/src/remote.rs:100`, `tunnelto_server/src/remote.rs:246-347`). Request and response bodies pass through as opaque bytes.

The visitor bytes travel over the control WebSocket. `process_tcp_stream` sends each read as `ControlPacket::Data` on `tunnel_stream.client.tx` (`tunnelto_server/src/remote.rs:286-295`). The `tunnel_client` task writes that packet to the WebSocket (`tunnelto_server/src/control_server.rs:251-271`). The client reads the packet and writes the bytes to its local socket (`tunnelto/src/main.rs:294-323`; `tunnelto/src/local.rs:125-151`). The return bytes use the client `tunnel_tx` (`tunnelto/src/local.rs:115-119`). The server routes them by stream identifier into `ACTIVE_STREAMS` (`tunnelto_server/src/control_server.rs:240-246`).

```mermaid
sequenceDiagram
    participant V as Visitor
    participant P as Public listener
    participant S as Stream tasks
    participant W as Control WebSocket
    participant C as Client
    participant L as Local service
    Note over W,C: Init is informational; the first Data opens the local socket
    V->>P: TCP connect and HTTP request
    P->>P: peek first 4096 bytes and read Host
    P->>S: spawn stream tasks and insert ActiveStream
    S->>W: ControlPacket Init
    W->>C: Init with stream identifier
    V->>P: request body bytes
    P->>W: ControlPacket Data
    W->>C: Data with stream identifier
    C->>L: TcpStream connect to local address
    C->>L: write bytes
    L->>C: response bytes
    C->>W: ControlPacket Data
    W->>S: route by stream identifier
    S->>V: write bytes
```

## 6. Server global state

The server keeps four lazy statics:

```rust
lazy_static! {
    pub static ref CONNECTIONS: Connections = Connections::new();
    pub static ref ACTIVE_STREAMS: ActiveStreams = Arc::new(DashMap::new());
    pub static ref CONFIG: Config = Config::from_env();
    pub static ref AUTH_DB_SERVICE: crate::auth::auth_token::TokenAuth = crate::auth::auth_token::TokenAuth;
}
```

This is `tunnelto_server/src/main.rs:40-45`. `CONNECTIONS` is a struct with two `DashMap` values:

```rust
pub struct Connections {
    clients: Arc<DashMap<ClientId, ConnectedClient>>,
    hosts: Arc<DashMap<String, ConnectedClient>>,
}
```

This is `tunnelto_server/src/connected_clients.rs:23-26`. The `clients` map answers "is this client connected?". The `hosts` map answers "who owns this sub-domain?". `Connections::add` writes both maps. `Connections::remove` closes the client queue and drops the host only when the same client still owns it (`tunnelto_server/src/connected_clients.rs:36-88`). The server `ACTIVE_STREAMS` is `Arc<DashMap<StreamId, ActiveStream>>` (`tunnelto_server/src/active_stream.rs:22`). Each value holds the visitor-facing stream:

```rust
pub struct ActiveStream {
    pub id: StreamId,
    pub client: ConnectedClient,
    pub tx: UnboundedSender<StreamMessage>,
}
```

This is `tunnelto_server/src/active_stream.rs:2-6`. `CONFIG` is read from the environment at first use (`tunnelto_server/src/config.rs:49-98`).

A global registry fits one server process. In a single instance, every WebSocket and every active stream ends in this process. `DashMap` shards its keys, so lookups from many Tokio tasks do not serialize behind one lock.

Several server processes cannot share memory. Each instance has its own `CONNECTIONS` map. The internal network service answers host ownership for that gap. When a public connection arrives for an unknown host, the accepting instance asks the other instances through their internal HTTP listener (`tunnelto_server/src/remote.rs:69-88`). The lookup response carries the owning `ClientId` (`tunnelto_server/src/network/server.rs:24-39`). The list of instances comes from a DNS name: `global.{FLY_APP_NAME}.internal` (`tunnelto_server/src/config.rs:65-67`). `FLY_APP_NAME` is the Fly application name. If it is absent, `gossip_dns_host` is `None`; `get_instances` returns an empty list and multi-instance lookup is disabled (`tunnelto_server/src/network/mod.rs:38-43`). Each query has a two-second timeout (`tunnelto_server/src/network/mod.rs:58-67`). `instance_for_host` returns the first successful instance (`tunnelto_server/src/network/mod.rs:92-105`).

The accepting instance then connects to the owner's port 8080 and copies bytes both ways (`tunnelto_server/src/network/proxy.rs:9-27`). The owner's public listener peeks the Host again (`tunnelto_server/src/remote.rs:33-103`). It finds its own client in `CONNECTIONS` and allocates the stream there, so the normal chain ends. If the owner no longer has the host, it repeats the lookup and ends at the new owner or a 404; there is no loop counter (`tunnelto_server/src/remote.rs:69-88`). No registry is replicated. The lookup question and the proxied visitor bytes cross the instance boundary.

## 7. Client global state

The client keeps two statics:

```rust
pub type ActiveStreams = Arc<RwLock<HashMap<StreamId, UnboundedSender<StreamMessage>>>>;

lazy_static::lazy_static! {
    pub static ref ACTIVE_STREAMS:ActiveStreams = Arc::new(RwLock::new(HashMap::new()));
    pub static ref RECONNECT_TOKEN: Arc<Mutex<Option<ReconnectToken>>> = Arc::new(Mutex::new(None));
}
```

This is `tunnelto/src/main.rs:33-38`. `ACTIVE_STREAMS` maps a stream identifier to the sender that feeds the local TCP task. The client reuses the name `ACTIVE_STREAMS` with a different type; it holds senders, not `ActiveStream` values. `setup_new_stream` inserts the sender after it connects the local socket (`tunnelto/src/local.rs:74-78`). The data handler reads the map for each incoming packet (`tunnelto/src/main.rs:301-315`). An `RwLock` fits because reads dominate. `RECONNECT_TOKEN` uses a Mutex because the whole token is replaced at once. The token survives the restart loop, so a client could send it on reconnect (`tunnelto/src/main.rs:200-207`). `ClientType` has two variants:

```rust
pub enum ClientType {
    Auth { key: SecretKey },
    Anonymous,
}
```

`ClientHello::reconnect` sets `ClientType::Anonymous` and carries the token (`tunnelto_lib/src/lib.rs:80-87`). The server rejects `Anonymous` before it reads the token (`tunnelto_server/src/auth/client_auth.rs:46-50`), so the shipped client's reconnect path is unreachable. The server handler remains reachable only for a handcrafted `Auth` hello with a token (`tunnelto_server/src/auth/client_auth.rs:91-94`). The server verifies the signature and the two-minute expiry (`tunnelto_server/src/auth/reconnect_token.rs:37-52`; `tunnelto_server/src/control_server.rs:110-118`). On a control transport error the client waits five seconds and restarts (`tunnelto/src/main.rs:65-70`).

## 8. Aha: JSON first, then binary control packets

**Aha:** The control protocol is a binary framing over the same WebSocket that also carries JSON hello messages. The first client message is JSON. After the handshake, every message is a binary control packet. The code sends both kinds through `Message::binary`, so the WebSocket frame type alone does not tell the reader which encoding is inside.

The client encodes a `ClientHello` as JSON and sends it:

```rust
let hello = serde_json::to_vec(&client_hello).unwrap();
websocket
    .send(Message::binary(hello))
    .await
    .expect("Failed to send client hello to wormhole server.");
```

This is `tunnelto/src/main.rs:212-216`. The server answers with `ServerHello`, also as JSON (`tunnelto_server/src/control_server.rs:145-152`). The client parses it with `serde_json::from_slice::<ServerHello>` (`tunnelto/src/main.rs:224-227`). The client sends binary frames. The server also accepts a text frame and decodes its bytes as the same `ControlPacket` (`tunnelto_server/src/control_server.rs:196-218`); the encoding is binary regardless of the frame type.

After the handshake, the binary format starts with one tag byte. The next eight bytes are the stream identifier. Data adds the payload after byte nine:

```rust
pub fn serialize(self) -> Vec<u8> {
    match self {
        ControlPacket::Init(sid) => [vec![0x01], sid.0.to_vec()].concat(),
        ControlPacket::Data(sid, data) => [vec![0x02], sid.0.to_vec(), data].concat(),
        ControlPacket::Refused(sid) => [vec![0x03], sid.0.to_vec()].concat(),
        ControlPacket::End(sid) => [vec![0x04], sid.0.to_vec()].concat(),
        ControlPacket::Ping(tok) => {
            let data = tok.map_or(EMPTY_STREAM.0.to_vec(), |t| {
                vec![TOKEN_STREAM.0.to_vec(), t.0.into_bytes()].concat()
            });
            [vec![0x05], data].concat()
        }
    }
}
```

This is `tunnelto_lib/src/lib.rs:152-165`. The decoder needs at least nine bytes, copies bytes one to eight into a `StreamId`, and switches on byte zero (`tunnelto_lib/src/lib.rs:177-205`). A Ping with no token uses the sentinel `EMPTY_STREAM`; a Ping with a token uses `TOKEN_STREAM` and appends the token text after byte nine (`tunnelto_lib/src/lib.rs:148-163`). The client replies to every Ping with `ControlPacket::Ping(None)` (`tunnelto/src/main.rs:268-275`).

## 9. Source map

| Claim | Source |
|-------|--------|
| workspace members | `Cargo.toml:1-11` |
| library manifest and dependencies | `tunnelto_lib/Cargo.toml:1-16` |
| client manifest and dependency list | `tunnelto/Cargo.toml:1-46` |
| server manifest and dependency list | `tunnelto_server/Cargo.toml:1-46` |
| server statics | `tunnelto_server/src/main.rs:40-45` |
| three listeners and accept loop | `tunnelto_server/src/main.rs:86-118` |
| control routes and handshake | `tunnelto_server/src/control_server.rs:11-29`, `tunnelto_server/src/control_server.rs:140-168` |
| registry struct and cleanup | `tunnelto_server/src/connected_clients.rs:23-89` |
| public accept, host peek, stream pair | `tunnelto_server/src/remote.rs:33-122`, `tunnelto_server/src/remote.rs:169-242` |
| DNS discovery, lookup and proxy | `tunnelto_server/src/network/mod.rs:37-105`; `tunnelto_server/src/network/server.rs:7-39`; `tunnelto_server/src/network/proxy.rs:9-28` |
| client globals and control loop | `tunnelto/src/main.rs:33-183` |
| wire types and framing | `tunnelto_lib/src/lib.rs:26-205` |
| admission, token auth, reconnect | `tunnelto_server/src/auth/client_auth.rs:36-221`; `tunnelto_server/src/auth/auth_token.rs:15-25`; `tunnelto_server/src/auth/reconnect_token.rs:28-52` |

## 10. What to read next

Read [00-overview.md](00-overview.md) for the purpose and request path. Read [02-wire-protocol.md](02-wire-protocol.md) for the hello messages, packet bytes and identifiers. Read [03-client.md](03-client.md) for the client life cycle. Read [04-server-control-plane.md](04-server-control-plane.md) for admission and the registry. Read [05-server-data-plane.md](05-server-data-plane.md) for the public listener and multi-instance routing. Read [06-introspection-dashboard.md](06-introspection-dashboard.md) for the dashboard, and [07-operations-and-security.md](07-operations-and-security.md) for TLS and limits.
