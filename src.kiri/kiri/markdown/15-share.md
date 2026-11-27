---
title: Share
---

# Share

`kiri share 3000` gives a local port a public Hypertext Transfer Protocol Secure (HTTPS) address. The Kiri Share edge is a separate service: it terminates public HTTPS and relays each visitor to the client over one Transport Layer Security (TLS) connection. The client dials out, so no inbound port opens. This document covers the client, the wire protocol, and the window that owns tunnels. The edge's own code is not in this tree.

## 1. The thesis

The edge is `edge.runkiri.com`, at `edge.runkiri.com:443`; tunnels get names under `*.runkiri.cloud` (`crates/kiri/src/share.rs:46`, `crates/kiri/src/share.rs:1-2`). The client offers the Application-Layer Protocol Negotiation (ALPN) value `kiri-share/1`, so the edge can tell a tunnel client from a visitor; a server that does not answer with it is rejected (`crates/kiri-share-proto/src/lib.rs:56-58`, `crates/kiri/src/share.rs:1787-1790`).

The frame shape copies `kiri-proto`, Kiri's other wire format. The crate is `no_std` outside tests: it uses core plus `alloc`, not the full standard library (`crates/kiri-share-proto/src/lib.rs:33-36`). A **lane** is an extra TLS connection carrying `Chunk` frames for the session. **Attestation** is evidence that the client holds a release build key. The **device id** is a random per-install id; the **machine id** hashes the hardware id and is the same for app and command line (`crates/kiri/src/share.rs:216-234`). **Custom domains** are user-owned names the edge verified that also reach the tunnel.

## 2. The public client interface

`resolve` turns an argument into a `Target`. `start` opens a tunnel and returns a `Handle`. `Handle::stop` closes it.

```rust
pub fn resolve(arg: &str) -> io::Result<Target> {
    if let Some(t) = port_or_addr(arg) {
        return Ok(t);
    }
    container_target(arg)
}
```

That is `crates/kiri/src/share.rs:948-953`. `Target` has `addr` (`host:port`), `label` (the hostname's suggested first label) and `display` (text for people) (`crates/kiri/src/share.rs:856-865`).

| Input | Resolved target | Result |
|---|---|---|
| `3000` | `localhost:3000`, label empty | Tunnel, random address |
| `api.internal:8080` | `api.internal:8080`, label `api` | Tunnel, non-local warning |
| container run with `-p 8080:80` | `localhost:8080`, label `web` | Tunnel to the published port |
| `web` not running | none | Error: "container `web` isn't running" |
| `web` with no published ports | none | Error: no port |
| `web` with Kiri not running | none | Error: Kiri is not running |
| `web` on Windows | none | Error: not supported on Windows |

Container lookup: `container_from` (`crates/kiri/src/share.rs:987-1003`). The window uses `resolve_via` with its own lookup (`crates/kiri/src/share.rs:960-968`).

```rust
pub fn start(opts: Options, on_event: impl Fn(Event) + Send + Sync + 'static) -> io::Result<Handle> {
    let cfg = load()?;
    let token = cfg.token.clone().ok_or_else(|| io::Error::other("not signed in; run `kiri share login`"))?;
```

That is `crates/kiri/src/share.rs:1137-1139`. `start` fails at once if the account cannot be loaded or has no token; every later event comes through the callback. `Options` carries `target`, an optional `name` and an `app` flag (`crates/kiri/src/share.rs:1034-1042`). A `Handle` holds a stop flag and the tunnel thread; dropping it does not stop the tunnel, so a caller uses `Handle::stop`, which sets the flag, shuts the socket to wake the reader, and joins (`crates/kiri/src/share.rs:1073-1131`).

Six `Event` variants (`crates/kiri/src/share.rs:1059-1071`): `Connecting { server }`; `Live { url, rate, remaining, warning, domains }`; `Request { method, path, status, ms, bytes_in, bytes_out, at }`; `Notice(String)`; `Reconnecting { reason, delay }`; `Ended { reason, error }`. `Request.status` is `0` when no response came (`crates/kiri/src/share.rs:1049-1050`). `bytes_in` counts visitor to local; `bytes_out` counts local to visitor. `Ended.error` is `false` only for a deliberate stop.

A stream is one visitor TCP connection, not one HTTP request. A keep-alive connection can carry many requests, but the client reads only the first request line and first status line, and emits one `Request` event per stream at its end (`crates/kiri/src/share.rs:1733-1744`). A stream that does not start with a valid request line emits no `Request` event (`crates/kiri/src/share.rs:1008-1019`).

The edge terminates TLS; the client connects to the local service over plain TCP. It is byte-transparent: HTTP/1.1, HTTP/2 frames, WebSocket frames and non-HTTP bytes pass unchanged, and no ALPN is negotiated with the local service.

## 3. The protocol

Each frame is `len: u32 | kind: u16 | payload`, integers little-endian. `len` counts `kind` plus payload, not itself. `MAX_FRAME` counts the whole frame, including the 4-byte length and the 2-byte kind, so a full frame is at most 65,536 bytes and a payload at most 65,530 (`crates/kiri-share-proto/src/lib.rs:372-378`). Strings are `u32` length in bytes plus UTF-8; bad UTF-8 is an error. Booleans are one `u8`, `0` or `1`. A field called "rest" takes every remaining byte with no length prefix. A trailing field that an older peer omits decodes as empty string or `0` (`crates/kiri-share-proto/src/lib.rs:344-352`). There is no general list encoding; `domains` is one comma-separated string.

```rust
pub const HEADER: usize = 6;
pub const MAX_CHUNK: usize = 32 * 1024;
pub const MAX_FRAME: usize = 64 * 1024;
pub const INITIAL_WINDOW: u32 = 256 * 1024;
```

Those are `crates/kiri-share-proto/src/lib.rs:60-71`. `HEADER` is 6 bytes, `MAX_CHUNK` is 32 kibibytes (KiB), `MAX_FRAME` is 64 KiB, `INITIAL_WINDOW` is 256 KiB.

| Kind | Variant | Direction | Fields in wire order |
|---|---|---|---|
| 1 | `Hello` | client to edge | `protocol u16`; five strings `token, device, name, target, client`; `features u32`; strings `machine, host` |
| 2 | `Welcome` | edge to client | string `url`; `rate u32`; `remaining u64`; `warning u8`; string `domains`; `lanes u32`; string `lane_key`; `window u32` |
| 3 | `Refused` | edge to client | rest string |
| 4 | `Open` | edge to client | `stream u32`; rest string `remote` |
| 5 | `Data` | both | `stream u32`; rest bytes |
| 6 | `Window` | both | `stream u32`; `credit u32` |
| 7 | `Close` | both | `stream u32` |
| 8 | `Reset` | both | `stream u32` |
| 9 | `Ping` | both | `u64` |
| 10 | `Pong` | both | `u64` |
| 11 | `Notice` | edge to client | rest string |
| 12 | `Goodbye` | edge to client | `reconnect u8`; rest string `reason` |
| 13 | `Challenge` | edge to client | `nonce [u8; 32]` |
| 14 | `Attest` | client to edge | string `key`; `mac [u8; 32]` |
| 15 | `Join` | client to edge | rest string `key` |
| 16 | `Joined` | edge to client | none |
| 17 | `Chunk` | client to edge | `stream u32`; `seq u32`; `fin u8`; rest bytes |

That table is `crates/kiri-share-proto/src/lib.rs:73-111`, `168-186`, `227-284`.

## 4. The session

The client sends `Hello`; the edge answers `Welcome` or `Refused`. A client that offers attestation may first get `Challenge`. Then the edge sends one `Open` per visitor. Both sides exchange `Data`, `Window`, `Close` and `Reset`. Either side may send `Ping`, and the other answers `Pong`. The edge ends a session with `Goodbye`.

```mermaid
sequenceDiagram
    participant C as Client kiri share
    participant E as Edge edge.runkiri.com
    C->>E: Hello protocol token device name target client features machine host
    opt features has FEATURE_ATTEST
    E-->>C: Challenge nonce 32 bytes
    C->>E: Attest key mac
    end
    alt the edge accepts
    E-->>C: Welcome url rate remaining warning domains lanes lane_key window
    else the edge refuses
    E-->>C: Refused reason
    end
    loop each visitor connection
    E-->>C: Open stream remote
    C->>E: Data stream bytes
    E-->>C: Data stream bytes
    C->>E: Window stream credit
    E-->>C: Window stream credit
    C->>E: Close stream
    E-->>C: Close stream
    C->>E: Reset stream
    E-->>C: Reset stream
    end
    E-->>C: Ping value
    C->>E: Pong value
    C->>E: Ping value
    E-->>C: Pong value
    E-->>C: Goodbye reconnect reason
```

`Hello` names the tunnel: `name` is the preferred first label, `target` is shown on the dashboard, and `features` is the `FEATURE_*` mask (`crates/kiri-share-proto/src/lib.rs:113-136`). `Welcome` carries `url`; `rate` in bytes per second, `0` meaning none; `remaining` in bytes, `u64::MAX` meaning no cap; `warning`; `domains`; `lanes`; `lane_key`; and `window` (`crates/kiri-share-proto/src/lib.rs:138-159`). The edge assigns stream ids in `Open`; the source does not document id reuse.

`Close` is a half-close. The sender sends no more data, and the client shuts only the local write side, so the reverse direction continues (`crates/kiri/src/share.rs:1748-1755`). `Reset` ends both directions, has no error field, and makes the client remove the stream, set its reset flag, and shut the local socket both ways (`crates/kiri/src/share.rs:1553-1558`, `crates/kiri/src/share.rs:1363-1370`). A reset stream's queued lane frames are not purged; its credit is released with the stream.

## 5. Flow control

Each `Stream` owns `credit: Mutex<u32>` and a condition variable. The initial value is the session window; the same value caps every grant. The session value is `Welcome::send_window()`, which is `window`, or `INITIAL_WINDOW` when the field is zero (`crates/kiri-share-proto/src/lib.rs:161-166`; `crates/kiri/src/share.rs:1589-1599`, `crates/kiri/src/share.rs:1300-1305`).

The sender waits while credit is zero, reads at most the credit left and `MAX_CHUNK`, then subtracts what it took (`crates/kiri/src/share.rs:1665-1674`, `crates/kiri/src/share.rs:1704-1707`). The receiver returns credit as it writes locally, at a fixed threshold of `INITIAL_WINDOW / 4`, which is 64 KiB:

```rust
unacked += data.len() as u32;
if unacked >= proto::INITIAL_WINDOW / 4 {
    if self.send(Msg::Window { stream: id, credit: unacked }).is_err() {
        break;
    }
    unacked = 0;
}
```

That is `crates/kiri/src/share.rs:1768-1774`. The peer adds it with `saturating_add`, caps it at the session value, and wakes the waiter (`crates/kiri/src/share.rs:1541-1547`). No minimum is enforced on `Welcome.window`. The return threshold is fixed, so if the edge grants less than 64 KiB, the client can wait for 64 KiB of writes before returning credit while the sender is allowed less; a small negotiated window can therefore hold the sender.

The client never enforces `rate` or `remaining`; it only reports them (`crates/kiri/src/share.rs:1954-1963`). No enforcement code is in this tree, so the edge enforces both; exhaustion handling is not visible here.

## 6. Lanes

One TLS connection has one byte order. A lost packet makes the operating system's Transmission Control Protocol (TCP) stack hold later bytes. With lanes, the client sets `FEATURE_LANES`; if `Welcome` gives `lanes` above zero and a `lane_key`, it opens `w.lanes.min(15)` more connections and joins each with `Join { key }` (`crates/kiri/src/share.rs:1522-1524`). The source gives no reason for the cap of 15.

```mermaid
flowchart TD
    subgraph Client
    S[Each chunk goes on one lane]
    L0[Lane 0 first connection]
    L1[Lane 1 extra connection]
    L2[Lane 2 extra connection]
    end
    E[Edge reassembles by stream and seq]
    V1[Visitor one]
    V2[Visitor two]
    S --> L0
    S --> L1
    S --> L2
    L0 --> E
    L1 --> E
    L2 --> E
    E --> V1
    E --> V2
```

The client sends either `Data` or `Chunk` for a whole stream, never both. With no lanes it sends `Data` frames in order on the first connection. Once a lane exists it sends every byte as `Chunk` with a per-stream `seq` starting at 0 and wrapping (`crates/kiri/src/share.rs:1660-1722`). The edge reassembles by `stream` and `seq`. Chunks of one stream go on the lane with the least queued bytes, measured as the sum of queued frame lengths, with a round-robin start (`crates/kiri/src/share.rs:1308-1315`).

Lanes spread only the upload. Replies are `Data` frames read on the first connection, so a loss there stalls every reply; the download side stays bounded by one TCP connection. Each lane queue is a `sync_channel` of 64 frames; a full queue blocks the stream thread in `send`, and no chunk is dropped (`crates/kiri/src/share.rs:1297`, `1326-1332`). A failed send kills the stream. A joined lane that drops shuts the first connection so the session reconnects, because chunks may be lost (`crates/kiri/src/share.rs:1384-1390`).

## 7. Attestation

A release build has a random 32-byte key. The edge knows each key by an id, as configured on the edge, formatted `id:hex`: an id of 1 to 32 letters, digits, `-`, `_` or `.`, then 64 hex digits (`crates/kiri-share-proto/src/attest.rs:18-25`, `crates/kiri-share-proto/src/attest.rs:53-64`). `KEY_LEN`, `NONCE_LEN` and `MAC_LEN` are all 32. `CONTEXT` is the byte string `kiri-share attest v1`. The proof function returns an unfinished HMAC value; `proof` finalizes it:

```rust
fn mac(key: &[u8; KEY_LEN], nonce: &[u8; NONCE_LEN], token: &str, device: &str) -> Hmac<Sha256> {
    let mut m = <Hmac<Sha256> as KeyInit>::new_from_slice(key).expect("HMAC takes any key length");
    m.update(CONTEXT);
    m.update(nonce);
    m.update(&Sha256::digest(token.as_bytes()));
    m.update(&(device.len() as u32).to_le_bytes());
    m.update(device.as_bytes());
    m
}
pub fn proof(key: &[u8; KEY_LEN], nonce: &[u8; NONCE_LEN], token: &str, device: &str) -> [u8; MAC_LEN] {
    mac(key, nonce, token, device).finalize().into_bytes().into()
}
```

That is `crates/kiri-share-proto/src/attest.rs:30-38` and `42-44`. The construction is HMAC over `CONTEXT`, the nonce, the SHA-256 of the token, then the device length and bytes. `verify` compares in constant time (`crates/kiri-share-proto/src/attest.rs:46-49`). A build with no key sends an empty id and a zero MAC, and the edge shows its tunnel as unverified (`crates/kiri/src/share.rs:55-57`, `crates/kiri/src/share.rs:1568-1577`).

The edge already sees the token in `Hello`, over TLS; attestation does not hide it. It hides the build key: only the id travels, and the MAC carries the token's hash, not the token. The guarantee is exact: the nonce makes each answer single-use, and the token and device bind it, so a recorded answer cannot be replayed or used for another account or device; a live relay inside the same session is not excluded (`crates/kiri-share-proto/src/attest.rs:5-9`).

Provisioning: a release sets `KIRI_SHARE_BUILD_KEY=id:hex` at build time. `build_share_key.rs` derives a pad from `(id, chunk index, "kiri share pad")` with `DefaultHasher`, stores `key XOR pad`, and `build_key` reverses it through `std::hint::black_box` (`crates/kiri/build_share_key.rs:16-36`, `crates/kiri/src/share.rs:58-65`). `black_box` stops the optimizer folding the mask back into a plain key constant; it only slows a person who searches the binary. Revocation is removal of the id on the edge; other releases keep working.

`FEATURE_ATTEST` is `1`; `FEATURE_LANES` is `2`; `FEATURE_WINDOW` is `4`, which says the client uses `Welcome.window` even with no lanes (`crates/kiri-share-proto/src/lib.rs:44-54`).

## 8. The client internals

The client uses threads and blocking input and output. `start` spawns one `share` thread, which runs `run_tunnel` and, inside a session, `read_loop` (`crates/kiri/src/share.rs:1150`, `1823`). Each stream gets `share-stream` (local to edge) and `share-stream-in` (edge to local); each lane gets `share-lane` and `share-lane-out`. Every lock uses `PoisonError::into_inner`, so a panicked thread does not poison the tunnel.

All writes on a connection go through its `Mutex<rustls::ClientConnection>`. The writer holds the lock while it writes plaintext and pushes records to the blocking socket:

```rust
fn write_all_tls(tls: &Mutex<rustls::ClientConnection>, sock: &TcpStream, mut bytes: &[u8]) -> io::Result<()> {
    let mut c = tls.lock().unwrap_or_else(PoisonError::into_inner);
    let mut sock = sock;
    while !bytes.is_empty() {
        let n = c.writer().write(bytes)?;
        bytes = &bytes[n..];
        while c.wants_write() {
            c.write_tls(&mut sock)?;
        }
        if n == 0 {
            return Err(io::ErrorKind::WriteZero.into());
        }
    }
    Ok(())
}
```

That is `crates/kiri/src/share.rs:1335-1349`. The reader reads the raw socket with no lock, on a cloned `TcpStream` and a 32 KiB buffer, then locks to decrypt:

```rust
let n = match reader.read(&mut raw) {
    Ok(0) => return End::Lost("the edge closed the connection".into()),
    Ok(n) => n,
    Err(e) if matches!(e.kind(), io::ErrorKind::WouldBlock | io::ErrorKind::TimedOut) => return End::Lost("the edge stopped answering".into()),
    Err(e) => return End::Lost(e.to_string()),
};
let mut closed = false;
{
    let mut c = sess.tls.lock().unwrap_or_else(PoisonError::into_inner);
    let mut input = &raw[..n];
    while !input.is_empty() {
        if let Err(e) = c.read_tls(&mut input) {
            return End::Lost(e.to_string());
        }
```

That is `crates/kiri/src/share.rs:1834-1846`. Under the lock the decrypted bytes are copied into a plain buffer by `read_to_end`, so parsing them afterwards outside the lock is safe. A partial frame stays in that buffer; the loop consumes whole frames with `frame_len`, drains them, and shrinks a mostly empty buffer above 256 KiB back to 64 KiB (`crates/kiri/src/share.rs:1851-1881`). `Handle::stop` sets the flag, notifies, and shuts the socket; the reader then returns `Lost` and the session ends.

`IDLE` is 90 seconds; the edge pings every 30, so three missed pings end the session. Connect timeouts are 10 and 3 seconds (`crates/kiri/src/share.rs:47-50`).

## 9. Reconnection

`run_tunnel` keeps an `attempt` counter, starting at 0. It resets to 0 only when a session was welcomed, and increments after each retry is scheduled; a stop ends the loop (`crates/kiri/src/share.rs:1205-1258`). `Lost` means the link failed, `Again` means the edge is restarting, and `Final` means the reason is permanent (`crates/kiri/src/share.rs:1170-1177`).

```rust
fn backoff(attempt: u32) -> Duration {
    let base = Duration::from_millis(500) * 2u32.pow(attempt.min(6));
    let base = base.min(Duration::from_secs(30));
    // 50–150 %, so a fleet of clients doesn't reconnect in lockstep.
    let jitter = std::collections::hash_map::RandomState::new().hash_one(Instant::now()) % 1000;
    base * (500 + jitter as u32) / 1000
}
```

That is `crates/kiri/src/share.rs:1179-1185`. The first retry uses `backoff(0)`; the current retry uses `backoff(attempt)`. `Again` adds 200 milliseconds to `backoff(0)`. The 30-second cap applies to the base before jitter, so the real maximum is about 45 seconds.

`Final` stops at once except for one race. The edge frees a dead name only after 90 seconds, checked every 30. `RECLAIM` is 180 seconds: a name that was live within that window and refuses with "already in use" is retried after at least 5 seconds (`crates/kiri/src/share.rs:1187-1195`, `1242-1247`). `Refused` maps to `Final`; `Goodbye` with `reconnect: true` maps to `Again`, and with `reconnect: false` to `Final` (`crates/kiri/src/share.rs:1528`, `1566-1567`). After a welcome the client keeps the issued name, the first label of the `Welcome` URL, so the address survives a reconnect (`crates/kiri/src/share.rs:1780-1782`, `1227-1235`).

## 10. Account handling

The account file is `~/.kiri/share.json`; `KIRI_SHARE_CONFIG` moves it and `KIRI_SHARE_TOKEN` supplies a token for continuous integration, which `load` copies over `Config.token` (`crates/kiri/src/share.rs:84-90`, `277-282`).

```rust
#[derive(Debug, Default, Clone, PartialEq, Serialize, Deserialize)]
pub struct Config {
    pub server: Option<String>,
    pub token: Option<String>,
    pub login: Option<String>,
    pub device: String,
}
```

Those are the fields of `crates/kiri/src/share.rs:69-82`; serde attributes are omitted here, and each `Option` is skipped when `None`. A file is `{"server":"edge.example:8443","token":"ks_...","login":"ada","device":"3f9a0c41d2e87b65c7d1e2a4b6f80913"}`. `load` creates the device id on first use: 16 random bytes as 32 hex characters (`crates/kiri/src/share.rs:273-276`). `save` writes a unique temporary sibling, mode `0600`, then renames (`crates/kiri/src/share.rs:312-377`). On Windows the mode step is Unix-only and the path is under `HOME` or `%USERPROFILE%`; `random_hex` falls back to hasher keys when `/dev/urandom` is absent (`crates/kiri/src/share.rs:84-90`, `201-210`, `325-331`).

`login_dev` posts `{login, device}` to `/v1/login/dev`; only an edge started with `--dev` accepts it (`crates/kiri/src/share.rs:562-567`). The GitHub device flow: `login_start` posts `{}` to `/v1/login/start` and reads `device_code`, `user_code`, `verification_uri`, `interval` (default 5 seconds) and `expires_in` (default 900); both are clamped to 1–3600 seconds (`crates/kiri/src/share.rs:589-612`). `login_poll` posts `{device_code, device}` to `/v1/login/poll`; `202` is `Pending`, and `slow_down` adds 5 seconds. Success is an answer with `token` and `login`, which are saved and returned as `Done` (`crates/kiri/src/share.rs:623-634`). `logout` clears both; `whoami` reads `/v1/whoami`, with `401` mapped to "your sign-in is no longer valid" (`crates/kiri/src/share.rs:636-655`).

`status --json` prints exactly `{"signed_in": bool, "server": string, "login": string|null}` (`crates/kiri/src/share.rs:2248-2255`). The text form calls `whoami` and prints `limits.rate`, `limits.tunnels`, `limits.warning`, `usage.used` and `usage.cap` (`crates/kiri/src/share.rs:2261-2280`).

## 11. The command line

The forms are `kiri share PORT | HOST:PORT | CONTAINER [NAME | --name NAME] [--no-reserve] [--json]`, `kiri share login [--dev LOGIN]`, `kiri share logout`, `kiri share status [--json]`, `kiri share reserve NAME`, `kiri share names` and `kiri share release NAME` (`crates/kiri/src/share.rs:1890-1905`). `run` dispatches on the first argument (`crates/kiri/src/share.rs:2045-2164`). A second positional word means `--name`; `--no-reserve` uses the name only as the start of a random address; `--json` prints one object per event, each with an `event` key plus its fields (`crates/kiri/src/share.rs:2087-2094`, `2225-2242`). `--json` is parsed only for a share and for `status`; `reserve`, `names` and `release` ignore it. `names` takes no argument.

Exit codes come from `main`: `Ok` gives 0; any `Err` prints `kiri: {e}` and gives 1; a bare `kiri share` with no argument prints the usage and gives 1 (`crates/kiri/src/main.rs:511-531`, `crates/kiri/src/share.rs:2052-2053`).

The `kiri 3000` shorthand is in the dispatcher. Any first argument that looks like a port or address becomes `Command::Share`:

```rust
Some(a) if share::is_shorthand(a) => Some(Command::Share(args)),
```

That is `crates/kiri/src/main.rs:298`; it is enabled for Unix and Windows. On Windows, a port or `host:port` works, but a container name returns "container names are not supported by `kiri share` on Windows yet" (`crates/kiri/src/share.rs:1000-1003`); the module is included with `#[path]` from `crates/kiri-win/src/main.rs:114-116`. Login, logout and status work there; the browser opens through `cmd /c start` (`crates/kiri/src/share.rs:2183-2184`).

## 12. The window side

The window process owns the tunnel. There is no daemon hop: the window calls `crate::share` directly, the same library the command line uses (`crates/kiri/src/ui/sharing.rs:1-8`). It keeps one `Link` per share, with source, target, name, address, state, counters and an `Option<share::Handle>` (`crates/kiri/src/ui/sharing.rs:20-34`).

Start order creates one race: the link is recorded, then `share::start` runs, and an early `Ended` can remove the link before the handle is returned; the returned handle then finds no link and is stopped at once (`crates/kiri/src/ui/sharing.rs:172-235`). `close` stops a handle on its own thread; `close_all` stops every handle and closes this machine's account tunnels by machine id or device id (`crates/kiri/src/ui/sharing.rs:239-267`).

Each `Event::Request` becomes a page event with a `request` object (method, path, status, milliseconds, bytes in, bytes out, Unix milliseconds), and adds to per-link counters and to `SERVED`, a process-wide `[requests, bytes_in, bytes_out]` (`crates/kiri/src/ui/sharing.rs:93-109`, `183-195`). A share in another process writes `{url, requests, in, out}` to `~/.kiri/shares/<pid>.json` every 2 seconds while dirty, removes it on `Ended`, and deletes files older than 86,400 seconds at startup; `share::traffic()` maps each URL to `[requests, in, out]` (`crates/kiri/src/share.rs:92-199`). The page is described in [14-native-window.md](14-native-window.md).

## 13. Aha

**Aha:** The reader reads the raw socket with no lock, and takes the write lock only to decrypt. The module says: "Writes go through a `Mutex<ClientConnection>`; the reader reads the raw socket without the lock and only takes it to decrypt" (`crates/kiri/src/share.rs:22-23`).

Reader and writer share one state machine. The reader holds the lock only after bytes arrive: `read_tls`, `process_new_packets`, copying plaintext into its buffer, and any pending `write_tls`. The blocking `read` itself is outside. The writer holds it across `writer().write` and `write_tls` on the socket. So the lock is never held for an idle read wait, but a writer whose socket send buffer is full can hold it while it blocks, and then the reader waits to decrypt.

The real bound is therefore the longer of TLS record processing and a socket write, not the 90-second read timeout. It does not make writes non-blocking: many active visitors still serialize on the writer lock and on the socket, so throughput is bounded by the fastest the edge drains that connection.

## Source map

| Claim | Source |
|---|---|
| thesis, edge, ALPN | `crates/kiri/src/share.rs:1-24`, `46`, `1787-1790`; `crates/kiri-share-proto/src/lib.rs:56-58` |
| resolve, Target, container lookup | `crates/kiri/src/share.rs:856-1003` |
| Options, Event, Handle | `crates/kiri/src/share.rs:1034-1131` |
| frame format, sizes, kind mapping | `crates/kiri-share-proto/src/lib.rs:9-11`, `60-71`, `73-111`, `168-186`, `227-284`, `372-378` |
| stream versus request event | `crates/kiri/src/share.rs:1008-1019`, `1733-1744` |
| flow control and threshold | `crates/kiri/src/share.rs:1541-1547`, `1665-1674`, `1768-1774`; `crates/kiri-share-proto/src/lib.rs:161-166` |
| lanes, queues, cap | `crates/kiri/src/share.rs:1276-1332`, `1297`, `1384-1500`, `1522-1524` |
| attestation, key format, mask | `crates/kiri-share-proto/src/attest.rs:1-127`; `crates/kiri/build_share_key.rs:11-36`; `crates/kiri/src/share.rs:58-65` |
| threads, reader, writer | `crates/kiri/src/share.rs:1150`, `1335-1349`, `1823-1886` |
| backoff, reclaim and cap | `crates/kiri/src/share.rs:1170-1195`, `1242-1257`, `2536-2539` |
| config, load, save | `crates/kiri/src/share.rs:69-90`, `266-377` |
| device flow and whoami | `crates/kiri/src/share.rs:562-655`, `2166-2197` |
| status JSON schema | `crates/kiri/src/share.rs:2244-2282` |
| traffic file schema | `crates/kiri/src/share.rs:92-199` |
| CLI forms, dispatch, exit | `crates/kiri/src/share.rs:1890-1905`, `2045-2164`; `crates/kiri/src/main.rs:298`, `511-531` |
| Windows behavior | `crates/kiri/src/main.rs:295-298`; `crates/kiri/src/share.rs:1000-1003`; `crates/kiri-win/src/main.rs:114-116` |
| window links and locks | `crates/kiri/src/ui/sharing.rs:1-8`, `20-34`, `93-116`, `172-310` |

## What to read next

Read [02-cli-dispatch.md](02-cli-dispatch.md) for the dispatcher, [14-native-window.md](14-native-window.md) for the Share view, [10-networking-and-domains.md](10-networking-and-domains.md) for local ports, [18-security-model.md](18-security-model.md) for tokens and the build key, and [20-library-integration.md](20-library-integration.md) for the frame format. Read [00-overview.md](00-overview.md), [01-architecture.md](01-architecture.md) and [README.md](README.md) for the whole set.
