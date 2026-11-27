---
title: Server Control Plane
---
# Server Control Plane

The server control plane is the control-port WebSocket listener in the `tunnelto_server` process. The same process runs the public data plane on `PORT`, which accepts visitor Transmission Control Protocol (TCP) connections, and the internal network service on `NET_PORT`, which answers host queries. The control plane admits one client per WebSocket, registers the host that the client asks for, and moves control packets between that client and its visitor streams. The public listener performs the host-to-client lookup. The control plane routes by stream identifier. A WebSocket is a persistent two-way message channel that starts as a Hypertext Transfer Protocol (HTTP) request.

`main` calls `control_server::spawn(([0, 0, 0, 0], CONFIG.control_port))`, so the control listener binds `0.0.0.0:{CTRL_PORT}` (`tunnelto_server/src/main.rs:86`). This document reads revision `b9297b8` of `git@github.com:markdegrootnl/tunnelto.git`, a fork of `https://github.com/agrinman/tunnelto`. The fork replaces the database in the running authentication path: the `AUTH_DB_SERVICE` static holds `TokenAuth`, while the `AuthDbService` type still compiles unused. It assumes Rust and async Rust fluency.

## Two routes on one control port

`control_server::spawn` serves two warp routes. Warp is the HTTP server library. `or` tries the first route and falls back to the second only when the first rejects.

```rust
// tunnelto_server/src/control_server.rs:16
    let client_conn = warp::path("wormhole").and(client_ip()).and(warp::ws()).map(
        move |client_ip: IpAddr, ws: Ws| {
            ws.on_upgrade(move |w| {
                async move { handle_new_connection(client_ip, w).await }
                    .instrument(observability::remote_trace("handle_websocket"))
            })
        },
    );

    let routes = client_conn.or(health_check);
    tokio::spawn(warp::serve(routes).run(addr.into()));
```

`/health_check` is a GET that returns `"ok"` (`tunnelto_server/src/control_server.rs:12`). The IP filter applies only to `/wormhole`. A plain GET to `/wormhole` passes the path filter, rejects at `warp::ws()` because the request is not an upgrade, then falls to the health route. That route requires the path `/health_check`, so it rejects too. Warp turns the combined rejection into a 404.

Defaults are 5000 for the control `CTRL_PORT`, 8080 for the data-plane `PORT`, and 6000 for the internal `NET_PORT` (`tunnelto_server/src/config.rs:87`). `CONFIG` is a lazy static built once by `Config::from_env` (`tunnelto_server/src/main.rs:43`). The other three statics are `CONNECTIONS`, `ACTIVE_STREAMS`, and `AUTH_DB_SERVICE` (`tunnelto_server/src/main.rs:40`). `MASTER_SIG_KEY` must be 64 hexadecimal (base-16) characters, which decode to the 32 bytes in `SigKey` (`tunnelto_server/src/config.rs:58`). An unset key is random per process, so a token from one instance fails on another, and every token dies on restart.

Each upgrade and task runs in a `remote_trace` span, which records `instance_id`, a source, and a trace identifier (`tunnelto_server/src/observability.rs:5`). Honeycomb needs `HONEYCOMB_API_KEY` (`tunnelto_server/src/main.rs:50`).

## Finding the client Internet Protocol address

`client_ip` collects the client Internet Protocol (IP) address during the HTTP request. It does not enforce the block list.

```rust
// tunnelto_server/src/control_server.rs:31
fn client_ip() -> impl Filter<Extract = (IpAddr,), Error = Rejection> + Copy {
    warp::any()
        .and(warp::header::optional("Fly-Client-IP"))
        .and(warp::header::optional("X-Forwarded-For"))
        .and(warp::addr::remote())
        .map(
            |client_ip: Option<String>, fwd: Option<String>, remote: Option<SocketAddr>| {
                let client_ip = client_ip.map(|s| IpAddr::from_str(&s).ok()).flatten();
                let fwd = fwd
                    .map(|s| {
                        s.split(",")
                            .into_iter()
                            .next()
                            .map(IpAddr::from_str)
                            .map(Result::ok)
                            .flatten()
                    })
                    .flatten();
                let remote = remote.map(|r| r.ip());
                client_ip.or(fwd).or(remote)
                    .unwrap_or(IpAddr::from([0, 0, 0, 0]))
            },
        )
}
```

1. `Fly-Client-IP`.
2. The first item of `X-Forwarded-For`, split on a comma.
3. The TCP peer address.
4. `0.0.0.0` when all three are absent or fail to parse.

`BLOCKED_IPS` is a comma-separated list of exact addresses, not ranges; invalid entries are dropped (`tunnelto_server/src/config.rs:71`). The list is enforced inside `handle_new_connection`, which runs as the `ws.on_upgrade` callback. The HTTP upgrade therefore completes first. On a match, the server calls `websocket.close().await` (`tunnelto_server/src/control_server.rs:63`). That sends a WebSocket close frame on the upgraded connection. It does not send an HTTP 403 and does not reject the TCP connection.

Behind the Fly.io proxy the first two headers are trusted. On a direct connection a client can forge them, so the block list is only as strong as the proxy in front.

## Admission in order

Admission is a pipeline. The registry is untouched until every check passes.

```mermaid
flowchart TD
    A["TCP connection"] --> B{"blocked IP?"}
    B -- "yes" --> C["WebSocket close frame"]
    B -- "no" --> D["read first WebSocket frame"]
    D --> E{"valid ClientHello?"}
    E -- "no" --> F["AuthFailed"]
    E -- "yes" --> G{"client type"}
    G -- "Anonymous" --> F
    G -- "Auth" --> H{"sub_domain?"}
    H -- "yes" --> I["sanitize and instance check"]
    I -- "fail" --> J["InvalidSubDomain or SubDomainInUse"]
    I -- "pass" --> K["TokenAuth"]
    H -- "no" --> L{"reconnect token?"}
    L -- "yes" --> M["verify token; return early"]
    M -- "fail" --> F
    M -- "pass" --> P["ServerHello::Success"]
    L -- "no" --> O["random 8-character name"]
    O --> K
    K -- "Available or ReservedByYou" --> P
    K -- "PaymentRequired or error" --> F
    K -- "ReservedByOther" --> Q["SubDomainInUse"]
    P --> R["Connections::add to both maps"]
    R --> S["writer, reader, ping tasks"]
```

The block list runs before the first WebSocket message, not before the HTTP upgrade. `handle_new_connection` is the upgrade callback (`tunnelto_server/src/control_server.rs:58`).

The runtime order is set by the call sites. `handle_new_connection` calls `try_client_handshake` at line 67 (`tunnelto_server/src/control_server.rs:67`). That function reads the hello, authenticates it, and sends `ServerHello::Success` (`:145`). Only after it returns does `handle_new_connection` build the `ConnectedClient`, call `Connections::add`, and spawn the tasks (`:74`, `:81`, `:87`). The order is hello and checks, then `ServerHello::Success`, then the registry insert, then the three tasks.

`try_client_handshake` (`tunnelto_server/src/control_server.rs:139`) calls `auth_client_handshake` (`tunnelto_server/src/auth/client_auth.rs:16`). `auth_client_handshake` reads the first frame with no timeout and calls `auth_client`; a silent socket holds the handler open.

The frame is JavaScript Object Notation (JSON) `ClientHello` (`tunnelto_lib/src/lib.rs:61`). `ClientId` is a string identity. For a key-authenticated client it is the standard base64 text of the SHA-256 digest of the key (`tunnelto_lib/src/lib.rs:19`). For a reconnect client it comes from the token. The fields are:

- `id: ClientId`, a private field. The source comment says "deprecated: just send some garbage" (`tunnelto_lib/src/lib.rs:63`). Serde still deserializes it, but the server cannot read it because the field is private.
- `sub_domain: Option<String>`, the requested name.
- `client_type: ClientType`, either `Auth { key: SecretKey }` or `Anonymous`.
- `reconnect_token: Option<ReconnectToken>`.

`ClientType::Anonymous` sends `ServerHello::AuthFailed` and stops (`tunnelto_server/src/auth/client_auth.rs:46`). It never reaches the registry. For `Auth`, the code branches on `sub_domain`:

- `Some(name)`: call `sanitize_sub_domain_and_pre_validate` first. The token check runs after it.
- `None` and `reconnect_token: Some(token)`: call `handle_reconnect_token` and return before the token check.
- `None` and no token: generate a random 8-character name, then run the token check.

`auth_client` returns `ClientHandshake { id, sub_domain, is_anonymous }`. `try_client_handshake` sends `ServerHello::Success { sub_domain, hostname, client_id }`, with `hostname = "{sub_domain}.{TUNNEL_HOST}"` (`tunnelto_server/src/control_server.rs:145`). `TUNNEL_HOST` defaults to `tunnelto.dev` (`tunnelto_server/src/config.rs:80`).

```rust
// tunnelto_server/src/control_server.rs:74
    let (tx, rx) = unbounded::<ControlPacket>();
    let mut client = ConnectedClient {
        id: handshake.id,
        host: handshake.sub_domain,
        is_anonymous: handshake.is_anonymous,
        tx,
    };
    Connections::add(client.clone());

    let (sink, stream) = websocket.split();
    // … the three tokio::spawn blocks follow
```

The queue is a `futures::channel::mpsc::unbounded` channel. `mpsc` means multi-producer, single-consumer: many clones may send, and one receiver drains. The sender `tx` lives in the client. The receiver `rx` goes to the writer, `tunnel_client`. The data plane and the ping loop clone `tx` to enqueue `Init`, `Data`, `End`, and `Ping`. The tasks are the writer (`tunnelto_server/src/control_server.rs:87`), the reader `process_client_messages` (`:96`), and the ping loop (`:104`).

## Authentication in this fork

`auth_sub_domain` returns one of five `AuthResult` values (`tunnelto_server/src/auth/mod.rs:53`, `:68`). `NoAuth` always returns `Available` and is unused (`:77`). The static `AUTH_DB_SERVICE` holds `TokenAuth` (`tunnelto_server/src/main.rs:44`).

```rust
// tunnelto_server/src/auth/auth_token.rs:10
impl AuthService for TokenAuth {
    type Error = ();
    type AuthKey = String;

    async fn auth_sub_domain(
        &self,
        _auth_key: &Self::AuthKey,
        _subdomain: &str,
    ) -> Result<AuthResult, Self::Error> {
        if CONFIG.auth_token == *_auth_key {
            Ok(AuthResult::Available)
        } else {
            Ok(AuthResult::PaymentRequired)
        }
    }
}
```

`TokenAuth` ignores the sub-domain. It compares `CONFIG.auth_token` with `auth_key.0`, the `String` inside the tuple newtype `SecretKey` (`tunnelto_lib/src/lib.rs:5`). The call is `AUTH_DB_SERVICE.auth_sub_domain(&auth_key.0, &requested_sub_domain)` (`tunnelto_server/src/auth/client_auth.rs:106`). A match gives `Available`; a mismatch gives `PaymentRequired`.

| `AuthResult` | Server hello | Accepted |
|---|---|---|
| `Available`, `ReservedByYou` | none; the flow continues | yes |
| `PaymentRequired`, `ReservedByYouButDelinquent` | `AuthFailed` | no |
| `ReservedByOther` | `SubDomainInUse` | no |
| `Err(...)` | `AuthFailed` | no |

A wrong key gives `PaymentRequired`, so the client sees `AuthFailed`.

### Who can connect, and what `is_anonymous` means

One model covers the two meanings of anonymous.

- `ClientType::Anonymous` is a hello value. It is rejected at admission and never registers a client.
- `ConnectedClient.is_anonymous` is a registry flag. It is false for every `TokenAuth` admission (`tunnelto_server/src/auth/client_auth.rs:140`). It is true only for an `Auth` hello that carries a valid reconnect token and no sub-domain (`tunnelto_server/src/auth/client_auth.rs:170`).

So two admissions can succeed in this fork:

1. `ClientType::Auth` with a key equal to `AUTH_TOKEN`, with or without a sub-domain. This is the normal client, and its flag is false.
2. `ClientType::Auth` with a reconnect token, no sub-domain, and a valid signature. The key is ignored on this path. Its flag is true.

The ping loop mints a reconnect token only when `is_anonymous` is true (`tunnelto_server/src/control_server.rs:110`). That flag can only become true through a reconnect-token admission. A fresh deployment therefore cannot mint the first token: the minting path requires the path it feeds. Only a token from another build, or one signed by a holder of `MASTER_SIG_KEY`, can seed the chain. After that first token is accepted, the client's flag is true, and the ping loop can mint successors.

### What an empty `AUTH_TOKEN` does

`AUTH_TOKEN` unset and `AUTH_TOKEN=` both give `""` (`tunnelto_server/src/config.rs:82`): `std::env::var` returns `Err` for unset and `Ok("")` for empty, and `unwrap_or` maps both to `""`. `TokenAuth` uses `==`, so only the empty key matches.

- `ClientType::Auth { key: SecretKey("") }` passes with `Available`.
- Any non-empty key gets `PaymentRequired`, then `AuthFailed`, and the socket closes.
- A client with no key sends `Anonymous`. It is rejected before the comparison.

The client key comes from `-k` or `~/.tunnelto/key.token` (`tunnelto/src/config.rs:115`); an empty file or `-k ""` gives `SecretKey("")`. An unset token therefore accepts only that empty key and rejects ordinary keys and keyless clients. The server logs no warning.

The random-domain path still runs `TokenAuth`. Skipping validation does not skip the key check.

### The reconnect token path, and the bypass

The early return happens only when three conditions hold: `client_type` is `Auth { key }`, `sub_domain` is `None`, and `reconnect_token` is `Some(token)` (`tunnelto_server/src/auth/client_auth.rs:91`). In that case `auth_client` calls `handle_reconnect_token` and returns its value. The later `AUTH_DB_SERVICE.auth_sub_domain` call at line 106 is never reached, so the `key` is ignored. The token's `sub_domain` is not sanitized and not checked against other instances.

`into_token` signs the payload JSON with a keyed-hash message authentication code (HMAC) using the Secure Hash Algorithm 256-bit (SHA-256) under `master_sig_key`. It stores the payload string and hex signature in `ReconnectTokenInner { payload, sig }`, serialises that, and applies standard padded base64 (`tunnelto_server/src/auth/reconnect_token.rs:29`). `verify` reverses the steps, then checks the signature and expiry (`tunnelto_server/src/auth/reconnect_token.rs:37`). There is no nonce or single-use store, so a stolen token is accepted until it expires.

The payload's `client_id` comes from the token, not from the key. A `TokenAuth` identifier is base64 text of SHA-256 of the key (`tunnelto_lib/src/lib.rs:19`). A reconnect identifier is whatever the signer put in the token. They need not match.

The stock client cannot use this path. With a key it sends `Auth` and never attaches the token (`tunnelto/src/main.rs:196`). Without a key it sends `Anonymous`, either plain or via `ClientHello::reconnect` (`tunnelto_lib/src/lib.rs:80`), and admission rejects that. A hand-written `Auth` plus token client can use it. Anyone who knows the `MASTER_SIG_KEY` value can sign a token and bypass the static check.

### The database service is compiled but unused

`auth_db` is declared (`tunnelto_server/src/auth/mod.rs:7`) and re-exported (`tunnelto_server/src/main.rs:21`), so it compiles; declaring is enough, and the re-export only changes visibility. `AuthDbService` reads three Amazon Web Services (AWS) DynamoDB tables: `tunnelto_domains`, `tunnelto_auth`, and `tunnelto_record` (`tunnelto_server/src/auth/auth_db.rs:14`). No code constructs it, and the `AUTH_DB_SERVICE` static is not its type. The database code is dead; `TokenAuth` is the only value in use.

## Sub-domain rules

A requested name passes four rules.

```rust
// tunnelto_server/src/auth/client_auth.rs:175
async fn sanitize_sub_domain_and_pre_validate(
    mut websocket: WebSocket,
    requested_sub_domain: String,
    client_id: &ClientId,
) -> Option<(WebSocket, String)> {
    let sub_domain = requested_sub_domain.to_lowercase();

    if sub_domain.chars()
        .filter(|c| !(c.is_alphanumeric() || c == &'-'))
        .count() > 0
    {
        let data = serde_json::to_vec(&ServerHello::InvalidSubDomain).unwrap_or_default();
        let _ = websocket.send(Message::binary(data)).await;
        return None;
    }

    if CONFIG.blocked_sub_domains.contains(&sub_domain) {
        let data = serde_json::to_vec(&ServerHello::SubDomainInUse).unwrap_or_default();
        let _ = websocket.send(Message::binary(data)).await;
        return None;
    }
```

```rust
// tunnelto_server/src/auth/client_auth.rs:205
    match crate::network::instance_for_host(&sub_domain).await {
        Err(crate::network::Error::DoesNotServeHost) => {}
        Ok((_, existing_client)) => {
            if &existing_client != client_id {
                let data = serde_json::to_vec(&ServerHello::SubDomainInUse).unwrap_or_default();
                let _ = websocket.send(Message::binary(data)).await;
                return None;
            }
        }
        Err(e) => {
            tracing::debug!("Got error checking instances: {:?}", e);
        }
    }

    Some((websocket, sub_domain))
```

1. Lowercase the request.
2. Every character must be alphanumeric or a hyphen. A failure sends `InvalidSubDomain`. `char::is_alphanumeric` accepts Unicode letters and digits, not only Latin ones.
3. `BLOCKED_SUB_DOMAINS` is a comma-separated list (`tunnelto_server/src/config.rs:54`). A match sends `SubDomainInUse`, not `InvalidSubDomain`.
4. The name must be free on every reachable instance. The check fails open: when the Domain Name System (DNS) lookup is off, the instance list is empty, or a lookup errors, the name is treated as free.

`instance_for_host` sends a GET to each instance at `NET_PORT`, with `HostQuery { host }` and a 2-second timeout. Each answers `HostQueryResponse { client_id }` (`tunnelto_server/src/network/mod.rs:57`; `tunnelto_server/src/network/server.rs:34`). `DoesNotServeHost` means free. Other errors are logged and ignored. With `FLY_APP_NAME` unset, `gossip_dns_host` is `None`, the list is empty, and every name passes (`tunnelto_server/src/config.rs:65`).

`CONNECTIONS` is in-process. There is no replication. "Free on every instance" is a network query, not a shared map.

The comparison uses `client_id`. This fork has one shared `AUTH_TOKEN`, so every `TokenAuth` client has the same identifier. The in-use check therefore passes for any of them, and a second client can claim a host that another client already holds. `Connections::add` then overwrites the host entry.

There is no empty-name or length check. `Some("")` passes the local rules and, when the name is unused, the remote check. It becomes host key `""` with hostname `.tunnelto.dev`.

### The random domain

When an `Auth` client sends no sub-domain and no reconnect token, the associated function `ServerHello::random_domain` returns 8 alphanumeric characters, lowercased (`tunnelto_lib/src/lib.rs:46`). The path (`tunnelto_server/src/auth/client_auth.rs:95`) skips `sanitize_sub_domain_and_pre_validate` and the remote check. It does not consult `BLOCKED_SUB_DOMAINS` and does not look for an existing host. `TokenAuth` still runs, so the key must match.

A collision is possible because `Connections::add` inserts the generated name without a check. An upsert is an insert or a replace. If the name already exists, `add` replaces the host entry with the new client. A generated name is never compared with the block list. If it matches an entry, it is accepted, and `add` overwrites any existing host entry with that name. The 8-character random space makes both cases unlikely, but neither is guarded.

## The registry

`Connections` lives in the `CONNECTIONS` static (`tunnelto_server/src/main.rs:41`). It holds each client twice.

```rust
// tunnelto_server/src/connected_clients.rs:5
#[derive(Clone)]
pub struct ConnectedClient {
    pub id: ClientId,
    pub host: String,
    pub is_anonymous: bool,
    pub tx: UnboundedSender<ControlPacket>,
}

// tunnelto_server/src/connected_clients.rs:23
pub struct Connections {
    clients: Arc<DashMap<ClientId, ConnectedClient>>,
    hosts: Arc<DashMap<String, ConnectedClient>>,
}
```

`DashMap` is a concurrent hash map. `id` is the identity key. `host` is the sub-domain without the tunnel suffix. `is_anonymous` is true only for a reconnect-token admission. `tx` is the queue to the writer.

`add` is the only insert path that is called (`tunnelto_server/src/connected_clients.rs:83`). It is an upsert: it inserts a new key or replaces the value at an existing key. `update_host` writes only `hosts` and is never called (`:36`). `get` checks registration (`tunnelto_server/src/remote.rs:255`), `find_by_host` routes locally (`:69`), and `client_for_host` answers another instance with the id (`tunnelto_server/src/network/server.rs:34`).

`remove` closes the queue, then checks the host entry before deleting it.

```rust
// tunnelto_server/src/connected_clients.rs:42
    pub fn remove(client: &ConnectedClient) {
        client.tx.close_channel();

        // ensure another client isn't using this host
        if CONNECTIONS.hosts.get(&client.host)
            .map_or(false, |c| c.id == client.id)
        {
            CONNECTIONS.hosts.remove(&client.host);
        };

        CONNECTIONS.clients.remove(&client.id);
```

The guard compares identifiers. If the host now maps to a different id, the host entry stays. The id entry always goes. A reader or ping task holds a clone made at admission, and any of them can call `remove`.

The reader also calls `add` on every application Ping (`tunnelto_server/src/control_server.rs:235`). That call uses the reader's own clone, which still holds the `id` and `host` from admission. This is a stale-write path, and the next section explains the hazard.

## Active streams

An `ActiveStream` is one visitor stream.

```rust
// tunnelto_server/src/active_stream.rs:1
#[derive(Debug, Clone)]
pub struct ActiveStream {
    pub id: StreamId,
    pub client: ConnectedClient,
    pub tx: UnboundedSender<StreamMessage>,
}

// tunnelto_server/src/active_stream.rs:22
pub type ActiveStreams = Arc<DashMap<StreamId, ActiveStream>>;

// tunnelto_server/src/active_stream.rs:25
#[derive(Debug, Clone)]
pub enum StreamMessage {
    Data(Vec<u8>),
    TunnelRefused,
    NoClientTunnel,
}
```

`StreamId` is 8 random bytes (`tunnelto_lib/src/lib.rs:119`). The wire carries those raw 8 bytes. The display form is the literal `stream_` followed by 11 base64 characters in the Uniform Resource Locator (URL)-safe, no-padding alphabet (`tunnelto_lib/src/lib.rs:129`). That string is a log label, not wire data. `ACTIVE_STREAMS` is an instance of the alias (`tunnelto_server/src/main.rs:42`). The data plane inserts an entry at `tunnelto_server/src/remote.rs:103` and removes it at `:335`.

`ActiveStream.tx` is the queue to the data-plane task `tunnel_to_stream`. The control reader sends `StreamMessage::Data` and `StreamMessage::TunnelRefused`. The data plane sends `StreamMessage::NoClientTunnel` into the same queue when `get` shows that the client has left (`tunnelto_server/src/remote.rs:255`). `tunnel_to_stream` writes `Data` to the socket, a 500 for `TunnelRefused`, and a 404 for `NoClientTunnel` (`tunnelto_server/src/remote.rs:312`, `:317`).

## Packet flow in both directions

The socket splits into a sink and a stream. One task writes, one reads, and one pings; only the writer touches the sink.

```mermaid
sequenceDiagram
    participant D as Data plane
    participant P as Ping loop
    participant W as Writer
    participant C as Client
    participant R as Reader
    participant S as Stream task
    D->>W: Init or Data or End via client.tx
    P->>W: Ping token via client.tx
    W->>C: one binary frame per packet
    C->>R: Data or Refused or Ping(None)
    R->>S: Data or TunnelRefused via stream.tx
    D->>S: NoClientTunnel via stream.tx
    R->>R: Connections::add on Ping
```

### The reader accepts `Data` and `Refused`

`process_client_messages` is the inbound half (`tunnelto_server/src/control_server.rs:190`).

```rust
// tunnelto_server/src/control_server.rs:220
        let (stream_id, message) = match packet {
            ControlPacket::Data(stream_id, data) => {
                (stream_id, StreamMessage::Data(data))
            }
            ControlPacket::Refused(stream_id) => {
                (stream_id, StreamMessage::TunnelRefused)
            }
            ControlPacket::Init(_) | ControlPacket::End(_) => {
                error!("invalid protocol control::init message");
                continue;
            }
            ControlPacket::Ping(_) => {
                tracing::trace!("pong");
                Connections::add(client.clone());
                continue;
            }
        };

        let stream = ACTIVE_STREAMS.get(&stream_id).map(|s| s.value().clone());
        if let Some(mut stream) = stream {
            let _ = stream.tx.send(message).await.map_err(|error| {
                tracing::trace!(?error, "Failed to send to stream tx");
            });
        }
```

`Data` becomes `StreamMessage::Data`; `Refused` becomes `StreamMessage::TunnelRefused`. `Init` and `End` are server-to-client packets, so the reader logs an error and continues. `Ping` logs "pong", re-inserts the client into both maps, and continues. A missing stream or closed queue drops the packet without removing the client.

The reader accepts binary and text frames with a non-empty body, and passes the bytes to the same parser. A text frame is not decoded as text first. It is treated as packet bytes, so a JSON text frame fails at its first byte unless that byte is a valid opcode.

A close with a reason removes the client and logs the reason. Every other frame falls to the final arm and removes the client. That includes a close without a reason and, if the stream yields them, WebSocket ping and pong frames. The server never sends a standard WebSocket ping frame; its keepalive is the application-level `ControlPacket::Ping`. The catch-all is the only reason a standard ping or pong is fatal, and the code does not comment on it. The behaviour is exact, and it is likely unintended.

Parsing needs at least 9 bytes (`tunnelto_lib/src/lib.rs:178`). A shorter frame returns `Err("invalid DataPacket, missing stream id")`, and an unknown first byte returns `Err("invalid control byte in DataPacket")`. The reader logs "invalid data packet" and continues; it does not remove the client. The first byte is the type: `0x01` `Init`, `0x02` `Data`, `0x03` `Refused`, `0x04` `End`, `0x05` `Ping`. The next 8 bytes are the stream slot. `Data` keeps the rest as payload.

`Ping` uses the slot as a marker. `Ping(None)` writes `EMPTY_STREAM`, the bytes `0F 00 00 00 00 00 00 00`. `Ping(Some(token))` writes `TOKEN_STREAM`, the bytes `0F 00 00 00 00 00 00 01`, then the token text (`tunnelto_lib/src/lib.rs:148`). The token text is every remaining byte of the frame, decoded with lossy Unicode Transformation Format, 8-bit (UTF-8). There is no length prefix and no delimiter; the frame boundary ends the token. The decoder checks only for `EMPTY_STREAM`. Any other 8-byte slot with opcode `0x05` becomes `Ping(Some(...))`, even if it is not `TOKEN_STREAM`. `Ping(None)` is 9 bytes; `Ping(Some(...))` is longer.

### The writer serialises every packet

`tunnel_client` is the outbound half (`tunnelto_server/src/control_server.rs:250`). It reads the unbounded queue and writes each packet as one binary frame. It handles `Init`, `Data`, `End`, and `Ping` without inspecting the variant; `ControlPacket::serialize` owns that choice (`tunnelto_lib/src/lib.rs:152`). One writer per socket means two tasks never interleave bytes in one frame. A send error removes the client and closes the queue for the other tasks. A closed queue means the client is already removed, so the writer returns.

### The ping loop and the reconnect token

The third task sends first, then sleeps. The first ping is immediate.

`PING_INTERVAL` is 30, a shared constant in the library crate (`tunnelto_lib/src/lib.rs:146`). The token expires 2 minutes after it is made (`tunnelto_server/src/control_server.rs:114`). The payload holds the host, the `ClientId`, and the expiry. A token is built only when `is_anonymous` is true. In this fork that means only a client admitted by a reconnect token; a normal `TokenAuth` client gets `Ping(None)`.

The client program replies to every server Ping with `Ping(None)`, regardless of the hello it sent (`tunnelto/src/main.rs:268`). In this fork the admitted client is the `Auth` type, and its flag is false unless it arrived by token. The reader treats the reply as a re-registration and calls `add` with its admission-time clone. The serialiser writes the empty marker for `None` (`tunnelto_lib/src/lib.rs:158`), and the 9-byte frame decodes back to `Ping(None)` (`tunnelto_lib/src/lib.rs:191`). A send failure removes the client.

## Aha: one value under two keys, and two ways for a stale clone to win

**Aha:** `Connections` does not hold one record per connection. It holds one `ConnectedClient` value twice, under `ClientId` and under the host string. Each key serves a different caller. The data plane routes with `find_by_host`. The internal network service answers another instance with `client_for_host`. Cleanup uses `get`. A reconnect needs no move operation, because `add` is an upsert on both maps. A new socket replaces the value under either key or both.

The first hazard is the stale remove. The old socket still holds a clone, and its reader, writer, or ping loop will call `remove` when that socket dies. The guard `hosts.get(&client.host).map_or(false, |c| c.id == client.id)` makes the host delete conditional. While identities are distinct, a stale task removes the host only when the host still points to the same identifier, so one client cannot delete another client's host. The id entry always goes.

The second hazard is the stale add. The reader calls `add` on every application Ping, and it uses the clone made at admission. With one shared token, two connections share an identifier. The in-use check lets the second client claim the first client's host, because both ids match. If they share a host, the second admission overwrites the host entry, and the first connection's next Ping re-overwrites it with the old clone. `find_by_host` then returns the old client, so the data plane sends new visitor streams to the old socket. The `clients` entry flips the same way, because both clones use the same id. `get` and `remove` then act on whichever clone wrote last, so one connection's death can tear down the other's streams.

The guard is identity-based, not connection-based. A `TokenAuth` identifier is the SHA-256 digest of the authentication key, not a per-socket value, and this fork has one shared token. Every `TokenAuth` client therefore presents the same identifier. Two such connections are indistinguishable to both the add and the remove path. A reconnect client presents the identifier inside its signed token, which need not equal the shared digest. `update_host` looks like the missing move operation, but no code calls it. The guard is correct only while identities are distinct, which the shared-token fork does not guarantee.

## Source map

| File | Key lines | What it decides |
|---|---|---|
| `tunnelto_server/src/control_server.rs` | 11-29, 31-56, 58-137, 139-188, 189-272 | routes, IP, admission, tasks, ping, hello, init, reader, writer |
| `tunnelto_server/src/auth/client_auth.rs` | 15-28, 30-143, 145-173, 175-221 | first frame, hello, auth, reconnect, rules |
| `tunnelto_server/src/auth/auth_token.rs` | 9-26 | token comparison |
| `tunnelto_server/src/auth/auth_db.rs` | 14-206 | DynamoDB service, unused |
| `tunnelto_server/src/auth/reconnect_token.rs` | 28-59 | sign and verify |
| `tunnelto_server/src/auth/mod.rs` | 7-92 | modules, `SigKey`, `AuthService`, `AuthResult`, `NoAuth` |
| `tunnelto_server/src/connected_clients.rs` | 5-89 | client, two maps, guard |
| `tunnelto_server/src/active_stream.rs` | 1-30 | stream, map type, messages |
| `tunnelto_server/src/config.rs` | 7-109 | environment |
| `tunnelto_server/src/observability.rs` | 5-19 | trace root |
| `tunnelto_server/src/main.rs` | 40-45, 86 | four statics, bind call |
| `tunnelto_lib/src/lib.rs` | 5-59, 61-146, 147-204 | `SecretKey`, hello, types, markers, packets |
| `tunnelto_server/src/network/mod.rs` | 57-105 | instance query |
| `tunnelto_server/src/network/server.rs` | 34-39 | host answer |
| `tunnelto_server/src/remote.rs` | 69, 103, 255, 312, 317, 335 | registry and stream uses |
| `tunnelto/src/config.rs`, `tunnelto/src/main.rs` | 115; 196, 268 | client key; hello, pong reply |

## What to read next

- Type bytes and hello shapes: [Wire Protocol](./02-wire-protocol.md).
- The hello sender and local forwarding: [Client](./03-client.md).
- The public listener that creates streams: [Server Data Plane](./05-server-data-plane.md).
- Deployment and static-token limits: [Operations and Security](./07-operations-and-security.md).
- The crate split and process model: [Architecture](./01-architecture.md).
