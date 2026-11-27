---
title: Wire Protocol
---

# Wire Protocol

Tunnelto carries two phases on one WebSocket. A JavaScript Object Notation (JSON) hello admits a client and names its sub-domain; then binary packets multiplex many streams. A WebSocket is one persistent, two-way message connection.

**The path.** A public visitor opens a Transmission Control Protocol (TCP) connection to the public port of one `tunnelto_server` process. The server calls `peek`, a read that does not consume, so the first 4 KiB stay unread. It reads the Hypertext Transfer Protocol (HTTP) `Host` header and uses the sub-domain as a lookup key. It finds that client, allocates a stream id, and forwards the bytes over the client's WebSocket. The client opens one local TCP socket per stream to the local service. Replies return as `Data` and are written to the visitor. The server defaults to public 8080 (`PORT`) and control 5000 (`CTRL_PORT`); the client defaults to `wormhole.tunnelto.dev:10001` (`tunnelto/src/config.rs:11-12`, `tunnelto_server/src/config.rs:87-89`). `tunnelto` is the client, `tunnelto_server` the server, and `tunnelto_lib` shared.

| Source file | Lines |
|-------------|-------|
| `tunnelto_lib/src/lib.rs` | 5-205 |
| `tunnelto_server/src/auth/client_auth.rs` | 16-173 |
| `tunnelto_server/src/control_server.rs` | 104-238 |

Configuration, provisioning, and multi-instance routing belong to the sibling documents.

## 1. Two phases on one WebSocket

The client opens one WebSocket to `/wormhole` (`tunnelto/src/config.rs:165`), the control connection. The server serves it (`tunnelto_server/src/control_server.rs:16-23`).

**Phase one is the hello.** The client sends `serde_json::to_vec(&ClientHello)` in a binary message (`tunnelto/src/main.rs:212-216`). The server reads the first message as bytes and parses JSON (`tunnelto_server/src/auth/client_auth.rs:19-27`, `:36`). It replies with `serde_json::to_vec(&ServerHello::Success { .. })` in a binary message (`tunnelto_server/src/control_server.rs:145-152`).

**Phase two is binary packets.** Every post-hello message is a control packet, even `Data`, which carries payload bytes. Both sides send `packet.serialize()` in a binary message (`tunnelto/src/main.rs:143`, `tunnelto_server/src/control_server.rs:259`). The server accepts binary and text messages (`tunnelto_server/src/control_server.rs:196`); the client sends binary. A message may be split into WebSocket frames. The library reassembles the frames before `next().await` returns, so the application sees one message and treats it as one control packet.

```mermaid
sequenceDiagram
    participant V as Public visitor
    participant S as tunnelto_server
    participant C as Client
    participant L as Local service
    C->>S: WebSocket upgrade to /wormhole
    C->>S: Binary message with JSON ClientHello
    S->>C: Binary message with JSON ServerHello
    Note over C,S: Phase two starts here
    V->>S: TCP connection with HTTP Host
    S->>C: Init then Data
    C->>L: Local TCP connection
    C->>S: Data with response bytes
    S->>C: Ping every 30 seconds
    S->>C: End
```

## 2. ClientHello and ServerHello

`ClientHello` has four fields; three are public and one is private and deprecated (`tunnelto_lib/src/lib.rs:61-68`).

```rust
#[derive(Serialize, Deserialize, Debug, Clone)]
pub struct ClientHello {
    /// deprecated: just send some garbage
    id: ClientId,
    pub sub_domain: Option<String>,
    pub client_type: ClientType,
    pub reconnect_token: Option<ReconnectToken>,
}
```

The server ignores `id`; it derives `ClientId` from the key or reconnect payload (`tunnelto_server/src/auth/client_auth.rs:76`, `:96`, `:167-169`). `generate` sets `id` and the type; the caller passes `Auth` or `Anonymous`. `reconnect` omits the sub-domain because the token payload carries it, forces `Anonymous`, and stores the token (`tunnelto_lib/src/lib.rs:70-88`).

`ClientType` has two variants (`tunnelto_lib/src/lib.rs:90-94`):

```rust
#[derive(Serialize, Deserialize, Debug, Clone)]
pub enum ClientType {
    Auth { key: SecretKey },
    Anonymous,
}
```

Serde, the Rust serialization library, keys a variant by name, or uses a bare string for a unit variant. So an authenticated client sends `{ "Auth": { "key": "..." } }`; an anonymous client sends `"Anonymous"`. `SecretKey` is transparent, so it becomes a JSON string (`tunnelto_lib/src/lib.rs:5-7`). An authenticated hello:

```json
{"id":"AAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8","sub_domain":"myapp","client_type":{"Auth":{"key":"Xk3pQ9rT2mVb7LcW1nZa8Y"}},"reconnect_token":null}
```

The fork of `agrinman/tunnelto` uses one static token and rejects anonymous clients. Every client using `AUTH_TOKEN` derives the same `ClientId`, so the server sees one identity.

`ServerHello` uses `#[serde(rename_all = "snake_case")]` (`tunnelto_lib/src/lib.rs:30-42`).

```rust
#[derive(Serialize, Deserialize, Debug, Clone)]
#[serde(rename_all = "snake_case")]
pub enum ServerHello {
    Success { sub_domain: String, hostname: String, client_id: ClientId },
    SubDomainInUse,
    InvalidSubDomain,
    AuthFailed,
    Error(String),
}
```

The server replies with `Success`, `AuthFailed`, `SubDomainInUse`, `InvalidSubDomain`, or `Error`. A success reply is `{"success":{...}}` (`tunnelto_server/src/control_server.rs:147`); `hostname` is `<sub_domain>.<TUNNEL_HOST>`, where `TUNNEL_HOST` is the public-domain setting, default `tunnelto.dev`. Bad characters give `invalid_sub_domain`; a blocked or owned name gives `sub_domain_in_use`; a rejection gives `auth_failed` (`tunnelto_server/src/auth/client_auth.rs:183-218`).

On the first run, `Success` prints the public URL; later runs print a success message. `AuthFailed` prints guidance and exits; other errors exit, except `NoResponseFromServer`, `Timeout`, and `WebSocketError`, which retry after 5 seconds (`tunnelto/src/main.rs:66-101`).

**This fork rejects every anonymous client.** The match arm sends `AuthFailed` and returns `None` before any other work (`tunnelto_server/src/auth/client_auth.rs:46-51`).

```rust
let (auth_key, client_id, requested_sub_domain) = match client_hello.client_type {
    ClientType::Anonymous => {
        let data = serde_json::to_vec(&ServerHello::AuthFailed).unwrap_or_default();
        let _ = websocket.send(Message::binary(data)).await;
        return None;
    }
    ClientType::Auth { key } => match client_hello.sub_domain {
        // ...
```

`CONFIG` is the server configuration; the server compares the key to `CONFIG.auth_token`, read from `AUTH_TOKEN` (`tunnelto_server/src/auth/auth_token.rs:20`). `TokenAuth`, the static-token checker, returns `PaymentRequired` for a wrong key; the handshake maps that to `AuthFailed` (`tunnelto_server/src/auth/client_auth.rs:111-119`). Success stores a `ClientHandshake` (the verified identity) and a `ConnectedClient` entry (`tunnelto_server/src/control_server.rs:75-81`).

## 3. ClientId and SecretKey

`SecretKey` is the credential: a transparent newtype over `String` (`tunnelto_lib/src/lib.rs:5-7`). `generate` takes 22 alphanumeric samples from 62 symbols, so the result is a 22-character string (`:9-17`).

```rust
impl SecretKey {
    pub fn generate() -> Self {
        let mut rng = rand::thread_rng();
        Self(
            std::iter::repeat(())
                .map(|_| rng.sample(rand::distributions::Alphanumeric))
                .take(22)
                .collect::<String>(),
        )
    }

    pub fn client_id(&self) -> ClientId {
        ClientId(base64::encode(&sha2::Sha256::digest(self.0.as_bytes()).to_vec()))
    }
}
```

`client_id` hashes the key bytes with SHA-256, where SHA-256 means Secure Hash Algorithm, 256-bit. It then base64-encodes the 32-byte digest, with padding, giving 44 characters. The key `Xk3pQ9rT2mVb7LcW1nZa8Y` gives `OUtqgW7U5yc+3R/8e3xOUrn3MiMtjSa/MKzh8eiKkzI=`.

`ClientId` is a transparent newtype over `String` (`tunnelto_lib/src/lib.rs:96-98`). `generate` uses 32 random bytes and Uniform Resource Locator (URL)-safe base64 with no padding, giving 43 characters. `safe_id` hashes the encoded `ClientId` string with SHA-256, then base64-encodes the 32-byte digest. That gives 44 characters. `safe_id` is unused here.

```rust
pub fn generate() -> Self {
    let mut id = [0u8; 32];
    rand::thread_rng().fill_bytes(&mut id);
    ClientId(base64::encode_config(&id, base64::URL_SAFE_NO_PAD))
}
pub fn safe_id(self) -> ClientId {
    ClientId(base64::encode(&sha2::Sha256::digest(self.0.as_bytes()).to_vec()))
}
```

Only the 43-character `generate` form travels in `ClientHello.id`; the server ignores it. The 44-character `client_id()` form is the server-side identity. **What is secret:** the `SecretKey`; the client sends it in `ClientType::Auth { key }`, and the server compares it to `AUTH_TOKEN` (`tunnelto_server/src/auth/auth_token.rs:20`). The `ClientId` is a SHA-256 digest, so it does not expose the key.

## 4. StreamId

`StreamId` is exactly eight bytes (`tunnelto_lib/src/lib.rs:119-120`).

```rust
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct StreamId([u8; 8]);

impl StreamId {
    pub fn generate() -> StreamId {
        let mut id = [0u8; 8];
        rand::thread_rng().fill_bytes(&mut id);
        StreamId(id)
    }
    pub fn to_string(&self) -> String {
        format!("stream_{}", base64::encode_config(&self.0, base64::URL_SAFE_NO_PAD))
    }
}
```

`generate` fills the array with eight random bytes, giving 64 bits. `to_string` is inherent, not `Display`. It returns `stream_` plus URL-safe base64; eight bytes become 11 characters, so the full form is 18. `00 01 02 03 04 05 06 07` becomes `stream_AAECAwQFBgc`.

Equality and hashing are derived over the eight bytes. The server uses it in a `DashMap`, a concurrent hash map, and the client in a `HashMap` (`tunnelto_server/src/active_stream.rs:22`, `tunnelto/src/main.rs:33`). `ActiveStream::new` calls `StreamId::generate()` for a public connection (`tunnelto_server/src/active_stream.rs:10-18`, `tunnelto_server/src/remote.rs:86-97`), so one public connection maps to one `StreamId` and one local socket.

## 5. ControlPacket: five kinds and the byte layout

`ControlPacket` has five variants (`tunnelto_lib/src/lib.rs:137-149`).

```rust
pub enum ControlPacket {
    Init(StreamId),
    Data(StreamId, Vec<u8>),
    Refused(StreamId),
    End(StreamId),
    Ping(Option<ReconnectToken>),
}
```

The layout is `opcode | stream id | payload`: one opcode byte, eight bytes in the slot, then an optional payload. For `Ping`, the slot is a marker. The payload is empty for `Init`, `Refused`, and `End`, the body for `Data`, and empty or a Unicode Transformation Format, 8-bit (UTF-8) token for `Ping`.

`serialize` concatenates the parts (`tunnelto_lib/src/lib.rs:151-165`):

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

`EMPTY_STREAM` and `TOKEN_STREAM` are the Ping markers in section 6. `deserialize` checks the minimum length, then reads the slot from bytes 1 to 8 (`tunnelto_lib/src/lib.rs:177-205`):

```rust
pub fn deserialize(data: &[u8]) -> Result<Self, Box<dyn std::error::Error>> {
    if data.len() < 9 {
        return Err("invalid DataPacket, missing stream id".into());
    }
    let mut stream_id = [0u8; 8];
    stream_id.clone_from_slice(&data[1..9]);
    let stream_id = StreamId(stream_id);

    let packet = match data[0] {
        0x01 => ControlPacket::Init(stream_id),
        0x02 => ControlPacket::Data(stream_id, data[9..].to_vec()),
        0x03 => ControlPacket::Refused(stream_id),
        0x04 => ControlPacket::End(stream_id),
        0x05 => ControlPacket::Ping(if stream_id == EMPTY_STREAM { None } else {
            Some(ReconnectToken(String::from_utf8_lossy(&data[9..]).to_string()))
        }),
        _ => return Err("invalid control byte in DataPacket".into()),
    };
    Ok(packet)
}
```

The minimum packet is 9 bytes; short messages error. `deserialize` checks only the empty marker, so any other slot is a token ping; `TOKEN_STREAM` is write-side only.

| Opcode | Kind | Payload | Direction | Meaning |
|--------|------|------------------------|-----------|---------|
| `0x01` | `Init` | 8-byte stream id | server to client | Announce a stream. |
| `0x02` | `Data` | 8-byte stream id, then N bytes | both ways | Carry N bytes for one stream. |
| `0x03` | `Refused` | 8-byte stream id | client to server | The local connection failed. |
| `0x04` | `End` | 8-byte stream id | server to client | The public connection closed. |
| `0x05` | `Ping` | 8-byte marker, then an optional UTF-8 token | server to client, and client echo | Keepalive with an optional token. |

The server sends `Init` (`tunnelto_server/src/control_server.rs:171-186`) and `Data` and `End` from the public connection (`tunnelto_server/src/remote.rs:248-296`). The client sends `Data` from the local service (`tunnelto/src/local.rs:115-118`) and `Refused` on a dial failure (`tunnelto/src/local.rs:28-31`) or an unknown id (`tunnelto/src/main.rs:317-321`). The client never sends `End`; on a local read of 0 it drops the stream, so the server learns of a local EOF only when the public side closes (`tunnelto/src/local.rs:103-106`).

```mermaid
flowchart TD
    F["WebSocket binary message"] --> O{"First byte"}
    O -->|"0x01"| I["Init: stream id only"]
    O -->|"0x02"| D["Data: stream id plus bytes"]
    O -->|"0x03"| R["Refused: stream id only"]
    O -->|"0x04"| E["End: stream id only"]
    O -->|"0x05"| P{"Stream slot equals the empty marker?"}
    P -->|"yes"| PN["Ping with no token"]
    P -->|"no"| PT["Ping with token in the payload"]
```

## 6. The two Ping stream identifiers

`Ping` uses the 8-byte slot as a marker. Two private constants define the markers (`tunnelto_lib/src/lib.rs:148-149`).

```rust
const EMPTY_STREAM: StreamId = StreamId([0xF, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]);
const TOKEN_STREAM: StreamId = StreamId([0xF, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x01]);
```

The first element is `0xF`, the byte `0x0F`, not `0xF0`. The wire bytes are:

- Empty marker: `0F 00 00 00 00 00 00 00`, or `0x0F00000000000000`.
- Token marker: `0F 00 00 00 00 00 00 01`, or `0x0F00000000000001`.

An empty ping is nine bytes: `05 0F 00 00 00 00 00 00 00`. A token ping sets the last marker byte to `01`; the token starts at byte 9.

**Why the payload:** the slot is a discriminator; the token varies and follows.

**How the client echoes `Ping(None)`:** on any `Ping`, it stores the token if one is present, then sends `ControlPacket::Ping(None)` (`tunnelto/src/main.rs:268-275`).

```rust
ControlPacket::Ping(reconnect_token) => {
    if let Some(reconnect) = reconnect_token {
        let _ = RECONNECT_TOKEN.lock().await.replace(reconnect.clone());
    }
    let _ = tunnel_tx.send(ControlPacket::Ping(None)).await;
}
```

The echo never carries the token back; it is server-to-client only. The echo tells the server the client is still reading. An inbound `Ping` calls `Connections::add(client.clone())` (`tunnelto_server/src/control_server.rs:233-237`), re-inserting the client into the `ClientId` and host maps (`tunnelto_server/src/connected_clients.rs:83-88`). That refreshes liveness, but with the shared `ClientId` a Ping overwrites any other connection with that id.

## 7. PING_INTERVAL and what a missed ping means

The interval is one constant (`tunnelto_lib/src/lib.rs:146`):

```rust
pub const PING_INTERVAL: u64 = 30;
```

The server uses `Duration::new(PING_INTERVAL, 0)` seconds (`tunnelto_server/src/control_server.rs:132`). It sends the ping first, then sleeps 30 seconds. `reconnect_token` is section 8's token.

```rust
match client.tx.send(ControlPacket::Ping(reconnect_token)).await {
    Ok(_) => {}
    Err(e) => {
        tracing::debug!("Failed to send ping: {:?}, removing client", e);
        Connections::remove(&client);
        return;
    }
};
tokio::time::sleep(Duration::new(PING_INTERVAL, 0)).await;
```

A missed ping does **not** increment a counter; there is no "three missed" rule. The loop treats only one event as death: `client.tx.send` returns an error, meaning the queue is closed. It then removes the client and stops that client's ping task (`tunnelto_server/src/control_server.rs:123-130`).

The server splits the socket into a reader and writer joined by an unbounded queue, `client.tx`. The writer finds a dead socket when `sink.send(...)` fails (`tunnelto_server/src/control_server.rs:257-265`). The client has no ping timer. `Error::Timeout` is only a name: it comes from a WebSocket read error or stream end, not a timer (`tunnelto/src/main.rs:173-180`). With no read timeout, a dead peer is found only when the transport errors or the server closes; a silent half-open socket can hang. The client then waits 5 seconds and retries without bound (`tunnelto/src/main.rs:66-70`).

## 8. ReconnectToken

A `ReconnectToken` is a transparent string (`tunnelto_lib/src/lib.rs:26-28`). The payload is `sub_domain`, `client_id`, and `expires`.

`into_token` mints a token; `verify` checks one (`tunnelto_server/src/auth/reconnect_token.rs:29-52`):

```rust
pub fn into_token(&self, key: &SigKey) -> Result<ReconnectToken, Error> {
    let payload = serde_json::to_string(&self)?;
    let sig = key.sign(payload.as_bytes());
    let tok = ReconnectTokenInner { payload, sig };
    Ok(ReconnectToken(base64::encode(&serde_json::to_vec(&tok)?)))
}
pub fn verify(tok: ReconnectToken, key: &SigKey) -> Result<ReconnectTokenPayload, Error> {
    let tok = base64::decode(tok.0.as_str())?;
    let tok: ReconnectTokenInner = serde_json::from_slice(&tok)?;
    if !key.verify(tok.payload.as_bytes(), &tok.sig) {
        return Err(Error::InvalidSignature);
    }
    let payload: ReconnectTokenPayload = serde_json::from_str(&tok.payload)?;
    if Utc::now() > payload.expires {
        return Err(Error::Expired);
    }
    Ok(payload)
}
```

`ReconnectTokenInner` holds `payload: String` and `sig: Signature`, the hex HMAC string. The signature is a Hash-based Message Authentication Code (HMAC) with SHA-256 over the payload bytes. `SigKey` holds 32 bytes; `sign` uses `hmac_sha256::HMAC::mac` (`tunnelto_server/src/auth/mod.rs:38-50`).

The envelope is padded base64 of `JSON { payload, sig }`; `payload` is itself JSON. `expires` is a Request for Comments (RFC) 3339 timestamp.

**The token lives for 2 minutes.** The ping loop sets `expires` to `Utc::now() + chrono::Duration::minutes(2)` (`tunnelto_server/src/control_server.rs:114`). It mints a new token every 30-second ping, so the client's copy refreshes. `verify` rejects a token when the current time is later (`tunnelto_server/src/auth/reconnect_token.rs:47-49`).

**Only anonymous clients receive a token.** The mint is guarded by `if client.is_anonymous` (`tunnelto_server/src/control_server.rs:110-121`). An authenticated client can reuse its `SecretKey`; an anonymous client has no key, so a short-lived signed token is its only proof.

The token travels in `ClientHello.reconnect_token`; `ClientHello::reconnect` sets `ClientType::Anonymous` (`tunnelto_lib/src/lib.rs:80-87`). With no secret key, the client keeps the newest token in `RECONNECT_TOKEN` (`tunnelto/src/main.rs:37`, `:271-273`) and uses it next (`:202-203`). `handle_reconnect_token` returns `is_anonymous: true` (`tunnelto_server/src/auth/client_auth.rs:145-173`).

The key is `MASTER_SIG_KEY`, the 32-byte HMAC key in hex, or `SigKey::generate()` (`tunnelto_server/src/config.rs:58-63`). A generated key is per process: tokens die on restart and differ per instance.

**In this fork the path is unreachable from the standard client.** `ClientHello::reconnect` sends `Anonymous`, rejected before verification (`tunnelto_server/src/auth/client_auth.rs:46-51`). A custom `Auth` hello with no sub-domain and a token does reach `verify`; a forged token needs `MASTER_SIG_KEY`.

## 9. Aha: no request ids, and Init is only informational

**Aha:** there is no request identifier beyond the stream id, and no acknowledgement at all. `Init` opens nothing on the client. The client logs `Init` (`tunnelto/src/main.rs:264-267`) and creates the local stream only on the first `Data` (`tunnelto/src/main.rs:301-308`).

```rust
ControlPacket::Init(stream_id) => {
    info!("stream[{:?}] -> init", stream_id.to_string());
}
// ...
ControlPacket::Data(stream_id, data) => {
    if !ACTIVE_STREAMS.read().unwrap().contains_key(&stream_id) {
        if local::setup_new_stream(config.clone(), tunnel_tx.clone(), stream_id.clone())
            .await.is_none() {
            error!("failed to open local tunnel")
        }
    }
```

**What this buys.** The client needs no "ready" reply or state machine. The first `Data` is signal and payload, saving a round trip. The format stays one opcode plus eight bytes plus body. A stream with no bytes never opens a local socket.

**What it costs.** There is no "delivered" message; a broken tunnel loses in-flight bytes. A refusal can arrive late: the server may send `Data` before the client finds that the local dial fails. The client then sends `Refused`, and the server writes a fixed HTTP `500`, even for a non-HTTP visitor (`tunnelto_server/src/remote.rs:313-317`). A failed dial can emit two `Refused` packets (`tunnelto/src/local.rs:28-31`, `tunnelto/src/main.rs:317-321`). `Init` also carries no metadata: no host, protocol, size, or timeout. Finally, `End` is not immediate: the client waits 5 seconds before it closes the local socket and removes the stream (`tunnelto/src/main.rs:283-292`).

## 10. A concrete byte example

Take one `Data` packet. The stream id is `00 01 02 03 04 05 06 07`. The body is the five bytes of `hello`: `68 65 6C 6C 6F`. `serialize` produces `[vec![0x02], sid.0.to_vec(), data].concat()` (`tunnelto_lib/src/lib.rs:155`). The result is 14 bytes:

```
02 00 01 02 03 04 05 06 07 68 65 6C 6C 6F
```

| Offset | Bytes | Length | Meaning |
|--------|-------|--------|---------|
| 0 | `02` | 1 | Opcode for `Data` |
| 1-8 | `00 01 02 03 04 05 06 07` | 8 | Stream id |
| 9-13 | `68 65 6C 6C 6F` | 5 | Body, the text `hello` |

The display form is `stream_AAECAwQFBgc` (`tunnelto_lib/src/lib.rs:129-134`).

## 11. What to read next

- [Overview](00-overview.md) places it in the full path.
- [Architecture](01-architecture.md) shows the crates and planes.
- [Client](03-client.md) covers the connect loop, retry, local forwarding, and optional Transport Layer Security (TLS).
- [Server control plane](04-server-control-plane.md) covers admission, the token check, and ping.
- [Server data plane](05-server-data-plane.md) covers the public listener.
