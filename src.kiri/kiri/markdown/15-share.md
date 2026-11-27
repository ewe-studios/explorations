---
title: Share
---

# Share

`kiri share 3000` gives a local port a public Hypertext Transfer Protocol Secure (HTTPS) address. The command opens one Transport Layer Security (TLS) connection to the Kiri Share edge. That connection, plus any lanes, carries every visitor as a numbered stream. The streams are multiplexed and flow controlled, so one slow visitor cannot hold up another. The client uses threads, not asynchronous tasks. This document explains the protocol, the streams, the lanes, the attestation, the account and both ends of the tunnel.

## 1. The thesis

The client dials out, so no inbound port opens on the person's computer. The edge holds the public name and accepts visitors. The module header states the design: "One TLS connection to the edge carries every visitor connection as a numbered stream (`kiri-share-proto`). Threads, not async: one reads the edge connection, and each stream has one thread per direction to the local service" (`crates/kiri/src/share.rs:19-22`).

The edge is `edge.runkiri.com`, at `edge.runkiri.com:443` (`crates/kiri/src/share.rs:46`). Tunnels get names under `*.runkiri.cloud` (`crates/kiri/src/share.rs:1-2`). The client offers the Application-Layer Protocol Negotiation (ALPN) value `kiri-share/1`, so the edge can tell a tunnel client from a visitor (`crates/kiri-share-proto/src/lib.rs:56-58`). A server that does not answer with it is rejected (`crates/kiri/src/share.rs:1787-1790`).

The unit of work is the stream. A visitor becomes an `Open` frame with a `u32` stream id, and both sides send `Data` for that id. The window, a per-stream byte budget, bounds the memory one stream can pin.

## 2. The public client interface

Three entry points serve a caller. `resolve` turns an argument into a `Target`. `start` opens a tunnel and returns a `Handle`. `Handle::stop` closes it.

```rust
pub fn resolve(arg: &str) -> io::Result<Target> {
    if let Some(t) = port_or_addr(arg) {
        return Ok(t);
    }
    container_target(arg)
}
```

That is `crates/kiri/src/share.rs:948-953`. A `Target` has `addr`, the `host:port` for each visitor connection; `label`, the suggested first hostname label; and `display`, the text shown to people (`crates/kiri/src/share.rs:856-865`).

| Input | Resolved target | Result |
|---|---|---|
| `3000` | `localhost:3000`, label empty | Tunnel, random address |
| `api.internal:8080` | `api.internal:8080`, label `api` | Tunnel, non-local warning |
| `web` with `-p 8080:80` | `localhost:8080`, label `web` | Tunnel to published port |
| `web` not running | none | Error: "container `web` isn't running" |
| `web` with no published ports | none | Error: no port |
| `web` with Kiri not running | none | Error: Kiri is not running |
| `web` on Windows | none | Error: not supported on Windows |

The last rows come from `container_from` and `container_target` (`crates/kiri/src/share.rs:987-1003`). The window uses `resolve_via` with its own lookup (`crates/kiri/src/share.rs:960-968`).

`start` fails at once if the account cannot be loaded or has no token. Every later event arrives through the callback:

```rust
pub fn start(opts: Options, on_event: impl Fn(Event) + Send + Sync + 'static) -> io::Result<Handle> {
    let cfg = load()?;
    let token = cfg.token.clone().ok_or_else(|| io::Error::other("not signed in; run `kiri share login`"))?;
```

That is `crates/kiri/src/share.rs:1137-1139`. `Options` carries `target`, an optional `name` and an `app` flag (`crates/kiri/src/share.rs:1034-1042`).

A `Handle` holds a stop flag and the tunnel thread. Dropping it does not stop the tunnel; a caller must use `Handle::stop`, which signals the stop flag, shuts the live socket to wake the reader, and joins the thread (`crates/kiri/src/share.rs:1073-1131`). `wait` blocks until the tunnel ends.

Six `Event` variants reach the callback (`crates/kiri/src/share.rs:1059-1071`):

- `Connecting { server }`: a dial starts.
- `Live { url, rate, remaining, warning, domains }`: the edge welcomed the tunnel.
- `Request { method, path, status, ms, bytes_in, bytes_out, at }`: one request ended.
- `Notice(String)`: a message for the person.
- `Reconnecting { reason, delay }`: the link dropped.
- `Ended { reason, error }`: the tunnel is closed for good.

`Request.status` is `0` when the local service never answered (`crates/kiri/src/share.rs:1049-1050`). `Ended.error` is `false` when a person stopped the tunnel.

A stream is one visitor connection, not one HTTP request. The client copies bytes both ways, and reads only the first request line and status line to fill `Request`. `bytes_in` counts visitor to local, and `bytes_out` counts local to visitor.

## 3. The protocol

Each frame is `len: u32 little-endian | kind: u16 little-endian | payload`. The length counts the kind and the payload, not itself. Strings are `u32 len | bytes`. The header states this: "Every frame is `len: u32 LE | kind: u16 LE | payload`, where `len` counts `kind` plus `payload`, as in `kiri-proto`" (`crates/kiri-share-proto/src/lib.rs:9-11`).

Four constants fix the sizes:

```rust
/// Bytes before the payload: length plus kind.
pub const HEADER: usize = 6;

/// Largest `Data` payload a sender puts in one frame.
pub const MAX_CHUNK: usize = 32 * 1024;

/// Largest frame either side accepts; anything bigger is a protocol error.
pub const MAX_FRAME: usize = 64 * 1024;

/// Bytes a sender may have in flight on a new stream before the receiver
/// grants more with `Window`. Bounds the memory one stream can pin.
pub const INITIAL_WINDOW: u32 = 256 * 1024;
```

That is `crates/kiri-share-proto/src/lib.rs:60-71`. `HEADER` is 6 bytes, `MAX_CHUNK` is 32 kibibytes (KiB), `MAX_FRAME` is 64 KiB, and `INITIAL_WINDOW` is 256 KiB.

The crate is `no_std` outside tests and needs only `hmac 0.13` and `sha2 0.11` (`crates/kiri-share-proto/Cargo.toml:9-12`, `crates/kiri-share-proto/src/lib.rs:33-36`).

## 4. The session

The client sends `Hello`. The edge answers `Welcome` or `Refused`. A client that offers attestation may first get a `Challenge`. Then the edge sends one `Open` per visitor. Both sides exchange `Data`, `Window`, `Close` and `Reset` for each stream. Either side may send `Ping`, and the other answers `Pong`.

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

`Hello` has nine fields: `protocol` (`PROTOCOL`, which is `1`), `token`, `device`, `name`, `target`, `client`, `features`, `machine` and `host` (`crates/kiri-share-proto/src/lib.rs:113-136`).

`Welcome` has eight fields (`crates/kiri-share-proto/src/lib.rs:138-159`). `url` is the address; `rate` is bytes per second, and `0` means no limit; `remaining` is bytes this month, and `u64::MAX` means no cap; `warning` marks the browser warning page; `domains` lists verified custom domains; `lanes` is extra connections allowed; `lane_key` is what a lane sends in `Join`; `window` is the per-stream budget, and `0` means `INITIAL_WINDOW`.

Every `Msg` variant, with its fields (`crates/kiri-share-proto/src/lib.rs:73-111`):

- `Hello`: `protocol, token, device, name, target, client, features, machine, host`
- `Welcome`: `url, rate, remaining, warning, domains, lanes, lane_key, window`
- `Refused`: a reason; the edge then closes
- `Open`: `stream: u32`, `remote`
- `Data`: `stream`, `data`; `Window`: `stream`, `credit: u32`
- `Close` and `Reset`: `stream`; `Close` is a half-close
- `Ping` and `Pong`: a `u64` value
- `Notice`: text
- `Goodbye`: `reconnect: bool`, `reason`
- `Challenge`: `nonce: [u8; 32]`; `Attest`: `key`, `mac: [u8; 32]`
- `Join`: `key`; `Joined`: no fields
- `Chunk`: `stream`, `seq: u32`, `fin`, `data`

The frame kinds run from 1 to 17, and the decoder rejects an unknown kind (`crates/kiri-share-proto/src/lib.rs:168-186`). A `Reset` ends both directions.

## 5. Flow control

Each stream has a credit count: how many bytes the sender may still put in flight. The receiver starts it at `Welcome::send_window`, which is `window`, or `INITIAL_WINDOW` when the field is zero (`crates/kiri-share-proto/src/lib.rs:161-166`). The client stores it at `Welcome` with `self.lanes.window.store(w.send_window(), Ordering::Release)` (`crates/kiri/src/share.rs:1519-1521`).

The sender waits while its credit is zero, reads at most the credit left and never more than `MAX_CHUNK`, then subtracts what it took (`crates/kiri/src/share.rs:1665-1674`, `crates/kiri/src/share.rs:1704-1707`).

The receiver returns credit as it writes to the local service. It sends a `Window` frame at a quarter of `INITIAL_WINDOW`, which is 64 KiB:

```rust
unacked += data.len() as u32;
if unacked >= proto::INITIAL_WINDOW / 4 {
    if self.send(Msg::Window { stream: id, credit: unacked }).is_err() {
        break;
    }
    unacked = 0;
}
```

That is `crates/kiri/src/share.rs:1768-1774`. The peer adds the credit back with `saturating_add`, caps it at `self.lanes.window()`, and wakes the sender on that stream (`crates/kiri/src/share.rs:1541-1547`).

The budget is per stream. A visitor that stalls its own stream waits only that stream. Other streams keep their own credit and threads, so they continue.

## 6. Lanes

One TLS connection has one byte order. A lost packet makes the operating system's Transmission Control Protocol (TCP) stack hold later bytes. That single queue would cap the whole tunnel at its worst stall.

Lanes remove the cap. The client sets `FEATURE_LANES`. If `Welcome` gives more than zero `lanes` and a `lane_key`, the client opens `w.lanes.min(15)` more connections and joins each with `Join { key }` (`crates/kiri/src/share.rs:1522-1524`). The edge answers `Joined`, and each lane gets its own writer and queue.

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

Replies travel on the first connection.

Every stream still belongs to the first connection, because the edge learns it from that connection's `Open`. The stream's bytes travel as numbered `Chunk` frames on any lane. A chunk carries `stream`, `seq`, `fin` and `data`, and `fin` ends the data like `Close` (`crates/kiri-share-proto/src/lib.rs:21-28`). The edge puts chunks back in `seq` order. A lost packet on lane 2 stops only that lane's chunks, while lanes 0 and 1 keep delivering. One lossy connection no longer caps the tunnel.

The client picks the lane with the least queued bytes, with a round-robin start so every stream does not choose the same lane (`crates/kiri/src/share.rs:1308-1315`). When the list is empty, the stream sends `Data` on the first connection.

An extra lane dials, joins, then answers pings. When the edge answers `Joined`, the lane becomes a writer:

```rust
Ok(Msg::Joined) if !joined => {
    joined = true;
    let c = conn.clone();
    self.add_lane(move |b| write_all_tls(&c.0, &c.1, b));
}
```

That is `crates/kiri/src/share.rs:1473-1477`. An edge that refuses a lane is ignored. A joined lane that later drops shuts the first connection, so the session reconnects, because a dropped lane may have lost chunks (`crates/kiri/src/share.rs:1384-1390`). Each lane queue holds 64 frames (`LANE_QUEUE`, `crates/kiri/src/share.rs:1297`).

## 7. Attestation

The edge can tell an official Kiri build from a fork. A release build has a random 32-byte key compiled in, and the edge knows each key by an id, in the form `id:hex`. A client that sets `FEATURE_ATTEST` may get a `Challenge` with a fresh nonce, and answers `Attest { key, mac }`, where `key` is the id.

The proof is a Hash-based Message Authentication Code (HMAC) over a fixed context, the nonce, the Secure Hash Algorithm 256 (SHA-256) digest of the token, and the device id with its length in front:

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
```

That is `crates/kiri-share-proto/src/attest.rs:30-38`. `CONTEXT` is `kiri-share attest v1` (`crates/kiri-share-proto/src/attest.rs:28`). The key, nonce and MAC are 32 bytes, and a key id is at most 32 bytes (`crates/kiri-share-proto/src/attest.rs:18-25`). The token is hashed, so the proof does not carry it, and the device length is framed so fields cannot collide (`crates/kiri-share-proto/src/attest.rs:91-95`).

The nonce makes every answer single-use, and the token and device bind it to this session, so a captured answer cannot be replayed or relayed. `verify` compares in constant time (`crates/kiri-share-proto/src/attest.rs:46-49`). A build with no key sends an empty id and a zero MAC rather than stall the edge, and the edge marks its tunnel unverified (`crates/kiri/src/share.rs:1568-1577`).

The key is stored masked. `build_share_key.rs` derives a pad from the id and writes the key exclusive-ored with it, and `build_key` reverses the mask through `std::hint::black_box` (`crates/kiri/build_share_key.rs:22-32`, `crates/kiri/src/share.rs:58-65`).

`FEATURE_ATTEST` is `1`, `FEATURE_LANES` is `2`, and `FEATURE_WINDOW` is `4`. The last says the client uses `Welcome::window` even when `lanes` is zero. Without it, an edge must not send a window larger than `INITIAL_WINDOW` on a session without lanes (`crates/kiri-share-proto/src/lib.rs:51-54`).

The edge learns that the client holds a key with a known id and produced the MAC for this nonce, token and device. It does not learn the key bytes, the token in clear, or the person's identity beyond the account the token names. The header is honest: "A key in a binary can be extracted, so this raises the bar rather than proving anything; a leaked key is revoked by removing its id on the edge, and other releases keep working" (`crates/kiri-share-proto/src/attest.rs:11-13`).

## 8. The client internals

The client uses threads and blocking input and output, because the module says "Threads, not async" (`crates/kiri/src/share.rs:20`). One tunnel thread loops over sessions. One reader thread per connection runs `read_loop`. Each stream has a `share-stream` thread for local to edge and a `share-stream-in` thread for edge to local. Each lane has a dial thread and a writer thread.

All writes on a connection go through its `Mutex<rustls::ClientConnection>`, because a TLS connection is one state machine. The writer locks, writes plaintext, and pushes records to the socket:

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

That is `crates/kiri/src/share.rs:1335-1349`.

The reader is different. It reads the raw socket with no lock, on a cloned `TcpStream` and a 32 KiB buffer. It takes the lock only after bytes arrive:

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

That is `crates/kiri/src/share.rs:1834-1846`. The blocking read is outside the lock, so writers can still send while the reader waits. After bytes arrive, the reader decrypts and flushes TLS output inside the lock, then parses whole frames outside it.

The read timeout is `IDLE`, 90 seconds (`crates/kiri/src/share.rs:47-49`). The edge pings every 30 seconds, so three missed pings end the session as "the edge stopped answering". The connect timeout is 10 seconds and the local connect timeout is 3 seconds (`crates/kiri/src/share.rs:49-50`).

## 9. Reconnection

A tunnel reconnects until a person stops it, the edge refuses it, or the edge says stop. `run_tunnel` loops over `session` (`crates/kiri/src/share.rs:1205-1258`), which returns an `End` and, after a welcome, the issued name, the first label of the `Welcome` URL (`crates/kiri/src/share.rs:1780-1782`). `Lost` means the link failed. `Again` means the edge is restarting. `Final` means the reason is permanent (`crates/kiri/src/share.rs:1170-1177`).

The backoff is exponential with jitter and a cap:

```rust
fn backoff(attempt: u32) -> Duration {
    let base = Duration::from_millis(500) * 2u32.pow(attempt.min(6));
    let base = base.min(Duration::from_secs(30));
    // 50–150 %, so a fleet of clients doesn't reconnect in lockstep.
    let jitter = std::collections::hash_map::RandomState::new().hash_one(Instant::now()) % 1000;
    base * (500 + jitter as u32) / 1000
}
```

That is `crates/kiri/src/share.rs:1179-1185`.

`Again` waits 200 milliseconds plus the first backoff. `Lost` uses the current backoff. `Final` stops at once, with one exception (`crates/kiri/src/share.rs:1242-1247`). The exception is a race on the tunnel name: the edge frees a dead name only after 90 seconds, checked every 30, so a reconnect can get "already in use". `still_closing` treats that as retryable when the tunnel was live within `RECLAIM`, which is 180 seconds, and the client waits at least 5 seconds (`crates/kiri/src/share.rs:1187-1195`).

A `Refused` frame maps to `Final`. A `Goodbye` with `reconnect: true` maps to `Again`, and with `reconnect: false` to `Final` (`crates/kiri/src/share.rs:1528`, `crates/kiri/src/share.rs:1566-1567`). After a welcome, the client keeps the issued name, so the address survives a reconnect (`crates/kiri/src/share.rs:1227-1235`). A stop ends with `Ended { reason: "stopped", error: false }` and a permanent end with `Ended { reason, error: true }` (`crates/kiri/src/share.rs:1254-1257`).

## 10. Account handling

The account lives in `~/.kiri/share.json`. `KIRI_SHARE_CONFIG` moves the file, and `KIRI_SHARE_TOKEN` supplies a token without a sign-in, for continuous integration; `load` replaces `Config.token` with it when set (`crates/kiri/src/share.rs:84-90`, `crates/kiri/src/share.rs:277-282`).

```rust
#[derive(Debug, Default, Clone, PartialEq, Serialize, Deserialize)]
pub struct Config {
    /// Edge to use instead of edge.runkiri.com, as `host[:port]`.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub server: Option<String>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub token: Option<String>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub login: Option<String>,
    /// Random id of this install, so a ban can follow the machine.
    #[serde(default)]
    pub device: String,
}
```

That is `crates/kiri/src/share.rs:69-82`. A written file looks like this:

```json
{
  "server": "edge.example:8443",
  "token": "ks_...",
  "login": "ada",
  "device": "3f9a0c41d2e87b65c7d1e2a4b6f80913"
}
```

`server`, `token` and `login` are absent when they are `None`. `load` reads the file and makes a device id on first use: 16 random bytes as 32 hexadecimal characters (`crates/kiri/src/share.rs:273-276`). `save` writes a unique temporary sibling with mode `0600` and renames it, so no other user can read the token (`crates/kiri/src/share.rs:312-377`).

`login_dev` posts to `/v1/login/dev` with a login name, and only an edge started with `--dev` accepts it (`crates/kiri/src/share.rs:562-567`). The normal form is the GitHub Device Flow. `login_start` posts to `/v1/login/start` and gets a `device_code`, a `user_code`, a `verification_uri`, an `interval` and an `expires_in`. The client clamps both: the interval is 1 to 3600 seconds, and the `expires_in` deadline is at most 3600 seconds away (`crates/kiri/src/share.rs:589-612`).

`login_poll` posts the `device_code` and the `device` id to `/v1/login/poll`. A `202` answer is `Pending`, and `slow_down` adds 5 seconds. An answer with a token and login saves them and returns `Done`; anything else is an error (`crates/kiri/src/share.rs:623-634`). `logout` clears both and saves. `whoami` reads `/v1/whoami`, and a `401` becomes "your sign-in is no longer valid; run `kiri share login`" (`crates/kiri/src/share.rs:636-655`).

The same layer manages reserved names and live tunnels. `names`, `reserve` and `release` manage `NAME.runkiri.cloud` (`crates/kiri/src/share.rs:707-744`). `tunnels` lists every live tunnel on the account, and `close_tunnel` closes one wherever it runs (`crates/kiri/src/share.rs:792-810`). `auto_reserve` reserves the name that `--name` asks for, and never stops a tunnel when it fails (`crates/kiri/src/share.rs:829-852`).

## 11. The command line

`kiri share` has one usage block (`crates/kiri/src/share.rs:1890-1905`). The forms are `kiri share PORT | HOST:PORT | CONTAINER [NAME | --name NAME] [--no-reserve] [--json]`, `kiri share login [--dev LOGIN]`, `kiri share logout`, `kiri share status [--json]`, and `reserve`, `names` and `release`.

`run` dispatches on the first argument (`crates/kiri/src/share.rs:2045-2164`). The default arm resolves the target, optionally reserves the name, starts the tunnel, and waits. A second positional word is the same as `--name`, so `kiri 3000 myapp` means `kiri 3000 --name myapp` (`crates/kiri/src/share.rs:2087-2094`). `--no-reserve` uses the name only as the start of a random address. `--json` prints one object per event (`crates/kiri/src/share.rs:2225-2242`).

The `kiri 3000` shorthand is in the main dispatcher. An argument that looks like a port or address becomes `Command::Share`, and the whole list goes to `share::run`:

```rust
Some(a) if share::is_shorthand(a) => Some(Command::Share(args)),
```

That is `crates/kiri/src/main.rs:298`. `is_shorthand` is true exactly when `port_or_addr` accepts the argument (`crates/kiri/src/share.rs:867-871`). No Kiri or Docker command has that shape. The dispatch table is in [02-cli-dispatch.md](02-cli-dispatch.md).

`status` prints the account and its limits. With `--json`, it prints `{"signed_in", "server", "login"}` (`crates/kiri/src/share.rs:2244-2282`).

## 12. The daemon side

The window uses `crate::share`. It keeps one `Link` per share, with the source, target, name, address, state, counters and an `Option<share::Handle>` (`crates/kiri/src/ui/sharing.rs:20-34`).

`start` spawns a thread, resolves the target, records the link, and calls `share::start` with `Options { target, name, app: true }` (`crates/kiri/src/ui/sharing.rs:111-116`, `crates/kiri/src/ui/sharing.rs:172-183`). The handle is kept so the page can stop the link. If the link ended before the handle arrived, the code stops it at once (`crates/kiri/src/ui/sharing.rs:217-235`). `close` takes the handle and calls `stop` on its own thread (`crates/kiri/src/ui/sharing.rs:239-245`). `close_all` stops every handle, then closes every account tunnel with this machine's id or device id (`crates/kiri/src/ui/sharing.rs:247-267`).

The live request log reaches the page as events. Each `Event::Request` becomes a page event with a `request` object holding method, path, status, milliseconds, bytes in, bytes out and a Unix millisecond time (`crates/kiri/src/ui/sharing.rs:98-101`). The same event adds to the link counters and to a process-wide `SERVED` counter (`crates/kiri/src/ui/sharing.rs:183-195`). A `kiri share` in another process writes its counters to `~/.kiri/shares/<pid>.json` every two seconds; the window reads them through `share::traffic()` and sends a `sharetraffic` event (`crates/kiri/src/share.rs:92-178`, `crates/kiri/src/ui/sharing.rs:304-310`). The bridge and page are in [14-native-window.md](14-native-window.md).

## 13. Aha

**Aha:** The reader reads the raw socket with no lock, and takes the write lock only to decrypt. The module says it in one line: "Writes go through a `Mutex<ClientConnection>`; the reader reads the raw socket without the lock and only takes it to decrypt" (`crates/kiri/src/share.rs:22-23`).

The obvious design holds the mutex across the blocking read. That design fails under load. With many visitors active, every stream writer wants the lock to send a frame. If the reader holds the lock while it waits up to 90 seconds for the next frame, every writer waits behind a socket that has nothing to say. One idle stream would look like a stall to all the others.

This design splits the two jobs. `reader.read(&mut raw)` runs on a cloned socket with no lock. The lock is taken only when bytes exist, for the short, central-processing-unit-bound work of `read_tls`, `process_new_packets` and any pending `write_tls`. The writer's lock is held only for encoding and writing records. The long wait is outside the lock, and the short work is inside it.

## Source map

| Claim | Source |
|---|---|
| thesis, one TLS connection, default edge | `crates/kiri/src/share.rs:1-24`, `crates/kiri/src/share.rs:46` |
| ALPN value and server check | `crates/kiri-share-proto/src/lib.rs:56-58`, `crates/kiri/src/share.rs:1787-1790` |
| `resolve` and container lookup | `crates/kiri/src/share.rs:856-1003` |
| `Options`, `Event`, `Handle` | `crates/kiri/src/share.rs:1034-1131` |
| frame format and sizes | `crates/kiri-share-proto/src/lib.rs:9-11`, `crates/kiri-share-proto/src/lib.rs:60-71` |
| `Msg`, `Hello`, `Welcome` | `crates/kiri-share-proto/src/lib.rs:73-166` |
| flow control | `crates/kiri/src/share.rs:1665-1674`, `crates/kiri/src/share.rs:1768-1774`, `crates/kiri/src/share.rs:1541-1547` |
| lanes and `Chunk` | `crates/kiri/src/share.rs:1276-1332`, `crates/kiri/src/share.rs:1384-1500` |
| attestation | `crates/kiri-share-proto/src/attest.rs:1-127`, `crates/kiri/build_share_key.rs:11-36` |
| reader and writer locks | `crates/kiri/src/share.rs:1335-1349`, `crates/kiri/src/share.rs:1830-1886` |
| backoff and `End` | `crates/kiri/src/share.rs:1170-1195`, `crates/kiri/src/share.rs:1242-1257` |
| config, load and save | `crates/kiri/src/share.rs:69-90`, `crates/kiri/src/share.rs:266-377` |
| device flow and `whoami` | `crates/kiri/src/share.rs:562-655`, `crates/kiri/src/share.rs:2166-2197` |
| CLI dispatch and shorthand | `crates/kiri/src/share.rs:1890-1905`, `crates/kiri/src/share.rs:2045-2282`, `crates/kiri/src/main.rs:298` |
| window links and request log | `crates/kiri/src/ui/sharing.rs:20-34`, `crates/kiri/src/ui/sharing.rs:93-116`, `crates/kiri/src/ui/sharing.rs:172-310` |

## What to read next

Read [02-cli-dispatch.md](02-cli-dispatch.md) for the `kiri 3000` dispatcher. Read [14-native-window.md](14-native-window.md) for the Share view. Read [10-networking-and-domains.md](10-networking-and-domains.md) for local ports, [18-security-model.md](18-security-model.md) for tokens and the build key, and [20-library-integration.md](20-library-integration.md) for the shared frame format. Read [00-overview.md](00-overview.md), [01-architecture.md](01-architecture.md) and [README.md](README.md) for the whole set.
