---
title: The Client
---

# The Client

The `tunnelto` client is one process with one job. It keeps a control WebSocket (a full-duplex message connection over TCP) open to the server and copies bytes between that WebSocket and a local Transmission Control Protocol (TCP) service. It opens one local TCP connection for each visitor stream. It never listens for visitors. When the control WebSocket fails, a loop in `main` either reconnects or stops the process. This repository is a fork of `agrinman/tunnelto` that uses one static key and rejects anonymous clients.

## Terms and the one-process model

A **visitor** is a public Hypertext Transfer Protocol (HTTP) client. A **stream** is one visitor connection, named by an 8-byte `StreamId`. The **control WebSocket** is the single secure connection from client to server. A **tunnel** is one attempt's whole control connection, shared by its streams. **Introspection** captures raw stream bytes; the local introspection dashboard parses them as HTTP.

The client builds `Config` and starts a dashboard (`tunnelto/src/main.rs:48-51`, `tunnelto/src/main.rs:57`). Each attempt opens one control WebSocket, wrapped in `Wormhole`, the per-attempt connection record (socket, granted sub-domain, hostname) (`tunnelto/src/main.rs:185-189`). A global `ACTIVE_STREAMS` map holds one sender per stream (`tunnelto/src/main.rs:33-36`). Each stream adds a local TCP socket, two copy tasks, two capture channels, and one capture task that drains both channels and stores the HTTP record (`tunnelto/src/local.rs:60-82`, `tunnelto/src/introspect/mod.rs:108-187`). A `CliInterface` is the per-attempt spinner and table (`tunnelto/src/cli_ui.rs:9-13`).

The server pushes `Data` packets (control packets carrying stream bytes); the client connects out, so it can run behind a home router.

```mermaid
flowchart TD
    A["Config::get"] -->|"Err"| Z["return silently"]
    A -->|"Ok"| B["human-panic hook"]
    B --> C["update check"]
    C --> D["start dashboard once"]
    D --> E["loop iteration"]
    E --> F["new CliInterface"]
    F --> G["run_wormhole"]
    G --> H{"wormhole ends, or restart message"}
    H -->|"retryable error"| I["sleep 5 seconds"]
    H -->|"fatal error"| J["print error and return"]
    H -->|"restart message"| K["sleep 3 seconds"]
    H -->|"close frame: no delay or 3 seconds"| E
    I --> E
    K --> E
    J --> Y["process ends"]
```

There is no shutdown sequence: a fatal return drops everything. A retry drops the polled `run_wormhole` future but not its spawned tasks: nothing joins them, so they are detached and keep running. `ACTIVE_STREAMS` is global and uncleared, so a live entry survives and feeds the old attempt's running writer.

## Command line and configuration

`Config::get` turns the `Opts` flags and the environment into one `Config` (`tunnelto/src/config.rs:87-184`). `--host` becomes `local_host`, `--port` becomes `local_port`, and the pair resolves once into `local_addr`, only the forwarding connect target. `Config.host` is a third host value, separate from `local_host` and the control host, and no code reads it; the control host comes only from `CTRL_HOST`.

| Flag | Default | Effect |
|------|---------|--------|
| `-v`, `--verbose` | off | Sets `RUST_LOG=tunnelto=debug` before logging starts (`tunnelto/src/config.rs:91-95`). |
| `-k`, `--key <key>` | none | Secret key; in `set-auth`, a top-level `-k` takes precedence. |
| `-s`, `--subdomain <name>` | none | Requested sub-domain; the server may reject it. |
| `--host <host>` | `localhost` | Forward host; also the Transport Layer Security (TLS) server name. |
| `-t`, `--use-tls` | off | Wraps the local TCP connection in TLS. |
| `-p`, `--port <port>` | `8000` | Forward port. |
| `--dashboard-port <port>` | `0` | Dashboard port; zero is operating-system chosen. |
| `set-auth -k <key>` | none | Subcommand; writes the key, exits 0 on success. |
| `-h`, `--help`, `-V`, `--version` | none | Prints and exits. |

In the environment table below, the first three rows (`CTRL_HOST`, `CTRL_PORT`, `CTRL_TLS_OFF`) control the server address. `HOST_ENV`, `PORT_ENV`, and `TLS_OFF_ENV` are their Rust names (`tunnelto/src/config.rs:6-12`). The `RUST_LOG` and `HOME` rows are general.

```rust
let tls_off = env::var(TLS_OFF_ENV).is_ok();
let host = env::var(HOST_ENV).unwrap_or(format!("{}", DEFAULT_HOST));

let control_host = env::var(HOST_ENV).unwrap_or(format!("{}", DEFAULT_CONTROL_HOST));

let port = env::var(PORT_ENV).unwrap_or(format!("{}", DEFAULT_CONTROL_PORT));

let scheme = if tls_off { "ws" } else { "wss" };
let control_url = format!("{}://{}:{}/wormhole", scheme, control_host, port);
```

(`tunnelto/src/config.rs:156-165`)

| Variable | Default | Effect |
|----------|---------|--------|
| `CTRL_HOST` | `wormhole.tunnelto.dev` for the control host | Control host. Read twice; the first read fills the unused `Config.host`, default `tunnelto.dev`. |
| `CTRL_PORT` | `10001` | Control port; the path is always `/wormhole`. |
| `CTRL_TLS_OFF` | unset | Presence selects `ws`, absence `wss`; the value is ignored. |
| `RUST_LOG` | logger default | Log filter; `--verbose` overwrites it. |
| `HOME` | `dirs::home_dir` | Key-file base; absent means no key is loaded. |

`CTRL` means control. The default is `wss://wormhole.tunnelto.dev:10001/wormhole`, using Rust TLS (`tunnelto/Cargo.toml:21`).

The key file is `~/.tunnelto/key.token`, written by `tunnelto set-auth -k <KEY>` (`tunnelto/src/config.rs:14-15`, `tunnelto/src/config.rs:97-113`). `set-auth` writes verbatim and exits 0; a failed write, or an absent `HOME`, panics.

A later run reads the file only when `--key` is absent (`tunnelto/src/config.rs:118-133`). The read is verbatim, so a trailing newline becomes part of the key; a read error is logged and the key is treated as absent.

`ToSocketAddrs` resolves the forward address, and only the first result is kept (`tunnelto/src/config.rs:140-154`). If `localhost` resolves to an Internet Protocol version 6 address first, a service bound only to Internet Protocol version 4 refuses the connection. Use `--host 127.0.0.1` without `--use-tls`, because the TLS path rejects an Internet Protocol literal at `DNSNameRef`. Failure returns `Err(())`, and `main` returns silently (`tunnelto/src/main.rs:48-51`).

`activation_url` takes the server's `hostname` and returns `https://<hostname>`, or `http://` with `CTRL_TLS_OFF` (`tunnelto/src/config.rs:186-196`). `forward_url` returns `http://<host>:<port>`, or `https://` with `--use-tls` (`tunnelto/src/config.rs:198-201`). `ws_forward_url` and `Config.client_id` are unused (`tunnelto/src/config.rs:170`, `tunnelto/src/config.rs:202-205`).

## Startup order

`main` is short and strictly ordered (`tunnelto/src/main.rs:46-63`).

```rust
#[tokio::main]
async fn main() {
    let mut config = match Config::get() {
        Ok(config) => config,
        Err(_) => return,
    };

    setup_panic!();

    update::check().await;

    let introspect_dash_addr = introspect::start_introspect_web_dashboard(config.clone());
```

The update check makes one Hypertext Transfer Protocol Secure request to the GitHub Application Programming Interface (API) before any tunnel work, so a slow network delays startup. The dashboard starts outside the loop, so its port and stored requests survive reconnects. Each attempt clones `Config`; attempt one has `first_run` true, and `main` sets the original false after every attempt. A first attempt that fails before the `CliInterface` success callback `did_connect` therefore suppresses the table forever (`tunnelto/src/main.rs:63`, `tunnelto/src/cli_ui.rs:44`).

## Connection and hello

`connect_to_wormhole` opens the WebSocket, sends one `ClientHello` as binary JavaScript Object Notation (JSON), and reads one `ServerHello` (`tunnelto/src/main.rs:191-255`).

```rust
let (mut websocket, _) = tokio_tungstenite::connect_async(&config.control_url).await?;

let client_hello = match config.secret_key.clone() {
    Some(secret_key) => ClientHello::generate(
        config.sub_domain.clone(),
        ClientType::Auth { key: secret_key },
    ),
    None => {
        if let Some(reconnect) = RECONNECT_TOKEN.lock().await.clone() {
            ClientHello::reconnect(reconnect)
        } else {
            ClientHello::generate(config.sub_domain.clone(), ClientType::Anonymous)
        }
    }
};
```

(`tunnelto/src/main.rs:192-208`)

A key produces `ClientType::Auth` and fills the sub-domain field with the request or `None`. Without a key, a stored token produces `reconnect`; no token produces `Anonymous`. The reconnect hello leaves the field empty because the token carries the claim. In this fork only the key path is live: the server rejects every `Anonymous` hello (`tunnelto_server/src/auth/client_auth.rs:46-51`) and issues tokens only to anonymous clients (`tunnelto_server/src/control_server.rs:115-126`). A keyless client gets `AuthFailed`. No client is ever anonymous, so no token is ever minted, and the reconnect hello is also `Anonymous`, so that path is dead too (`tunnelto_lib/src/lib.rs:80-87`).

The send uses `.expect`, so a failed send panics (`tunnelto/src/main.rs:212-216`). The hello `id` is deprecated and random (`tunnelto_lib/src/lib.rs:62-78`). Three identifiers exist: this `id`, the unused `Config.client_id`, and the `client_id` in `Success`, which the server derives from the key and the client only logs (`tunnelto_server/src/auth/client_auth.rs:76`, `tunnelto/src/main.rs:235`).

The reply is read once and parsed as `ServerHello`; the match maps every variant to a fate (`tunnelto/src/main.rs:219-248`).

```rust
let (sub_domain, hostname) = match server_hello {
    ServerHello::Success {
        sub_domain,
        client_id,
        hostname,
    } => {
        info!("Server accepted our connection. I am client_{}", client_id);
        (sub_domain, hostname)
    }
    ServerHello::AuthFailed => {
        return Err(Error::AuthenticationFailed);
    }
    ServerHello::InvalidSubDomain => {
        return Err(Error::InvalidSubDomain);
    }
    ServerHello::SubDomainInUse => {
        return Err(Error::SubDomainInUse);
    }
    ServerHello::Error(error) => return Err(Error::ServerError(error)),
};
```

The four error replies stop the process. `Success` yields the `(sub_domain, hostname)` pair; `Wormhole` is built after the match. A missing frame becomes `NoResponseFromServer` through `ok_or`, a frame error becomes `WebSocketError` through `#[from]`, and a JSON parse error becomes `ServerReplyInvalid`, logged first (`tunnelto/src/main.rs:219-227`).

The `hostname` in `Success` already contains the final sub-domain: the server builds `"{sub_domain}.{tunnel_host}"` (`tunnelto_server/src/control_server.rs:146-148`).

## The restart loop

The loop races the tunnel future against a restart channel. `futures::future::select` returns when either side completes (`tunnelto/src/main.rs:59-105`). Only three errors retry:

```rust
Error::WebSocketError(_) | Error::NoResponseFromServer | Error::Timeout => {
    error!("Control error: {:?}. Retrying in 5 seconds.", e);
    tokio::time::sleep(Duration::from_secs(5)).await;
}
```

(`tunnelto/src/main.rs:67-70`)

| Outcome | Delay | Continues |
|---------|-------|-----------|
| A retryable error from the tunnel future | 5 seconds | Yes |
| A fatal error (`AuthenticationFailed` or any other) | none | No |
| An item on the restart channel | 3 seconds | Yes |
| Clean `Ok(())` from `run_wormhole` | none or 3 seconds | Yes |

The channel payload is `Option<Error>`, so `restart_rx.next()` yields `Option<Option<Error>>`: an outer `Some` means one item arrived, and the inner value can be `None`. The writer sends `Some(WebSocketError(e))` on a control-socket send failure, and `Some(Timeout)` when the control packet queue `tunnel_rx` closes because every sender dropped. The read loop sends `None` on a close frame (`tunnelto/src/main.rs:132-149`, `tunnelto/src/main.rs:155-159`).

`run_wormhole` starts the interface, connects, splits the socket, spawns the writer over `tunnel_rx`, and loops on the read half; the writer reports its own failure on the restart channel. It returns `Ok` only in the close-frame branch, after sending `None`. A close frame produces both a channel item and `Ok(())`, so the last two rows race and one path wins. Inner `None` is a clean close; `Some` is a logged reason.

`CliInterface` is rebuilt, so the spinner restarts and the table stays suppressed (`tunnelto/src/main.rs:60`, `tunnelto/src/main.rs:114`).

## Stream setup

The stream is created lazily on the first `Data`, not on `Init`. The server sends `Init(stream_id)` before the first `Data`; the client only logs it (`tunnelto/src/main.rs:265-267`). The tradeoff is that the control read loop awaits the connect (`tunnelto/src/main.rs:294-322`), so a slow connect or TLS handshake stops all control traffic for that client.

`setup_new_stream` first connects to the resolved address (`tunnelto/src/local.rs:25-33`).

```rust
let local_tcp = match TcpStream::connect(config.local_addr).await {
    Ok(s) => s,
    Err(e) => {
        error!("failed to connect to local service: {}", e);
        introspect::connect_failed();
        let _ = tunnel_tx.send(ControlPacket::Refused(stream_id)).await;
        return None;
    }
};
```

This `None` path already sends `Refused(stream_id)`. The caller finds no `ACTIVE_STREAMS` entry and sends `Refused` again (`tunnelto/src/main.rs:301-321`), so the wire can carry two refusals. After a successful setup the same `Data` is forwarded; on failure a `Refused` is sent instead. The server turns the first refusal into `HTTP/1.1 500` with the body `Tunnel says: connection refused.` (`tunnelto_server/src/remote.rs:157-158`, `tunnelto_server/src/control_server.rs:225-227`). The duplicate is ignored: the first refusal ends the server-side stream and removes its `ACTIVE_STREAMS` entry (`tunnelto_server/src/remote.rs:330-336`), so the second finds no stream.

With `--use-tls`, the TCP socket is wrapped before use (`tunnelto/src/local.rs:35-58`).

```rust
let local_tcp: Box<dyn AnyTcpStream> = if config.use_tls {
    let dnsname = config.local_host;
    let mut config = ClientConfig::new();
    config
        .root_store
        .add_server_trust_anchors(&webpki_roots::TLS_SERVER_ROOTS);
    let config = TlsConnector::from(Arc::new(config));
    let dnsname =
        DNSNameRef::try_from_ascii_str(dnsname.as_str()).ok()?;

    let stream = match config.connect(dnsname, local_tcp).await {
        Ok(s) => s,
        Err(e) => {
            error!("failed to connect to TLS service: {}", e);
            introspect::connect_failed();
            let _ = tunnel_tx.send(ControlPacket::Refused(stream_id)).await;
            return None;
        }
    };
    Box::new(stream)
} else {
    Box::new(local_tcp)
};
```

The trust store holds only public roots, so a self-signed certificate fails, and no flag adds a private root or skips verification. A `local_host` that is not a valid Domain Name System (DNS) name makes `DNSNameRef` fail, and `.ok()?` returns `None` with no TLS log. That second `None` path sends no `Refused` inside `setup_new_stream`; the caller sends one. An Internet Protocol literal fails this call, so `--use-tls` cannot target an address.

`introspect_stream()` creates two byte channels (`tunnelto/src/local.rs:60-63`, `tunnelto/src/introspect/mod.rs:95-106`). `request` carries bytes written to the local service; `response` carries bytes read from it. The code splits the socket, starts `process_local_tcp` on the read half with the response sender and `tunnel_tx`, and `forward_to_local_tcp` on the write half with the request sender (`tunnelto/src/local.rs:65-82`). It inserts the `StreamMessage` sender (an in-process `Data(Vec<u8>)` or `Close` message) consumed by `forward_to_local_tcp` into `ACTIVE_STREAMS`; `tunnel_tx` comes from `run_wormhole` and is cloned into the read task.

## Data flow in both directions

```mermaid
flowchart LR
    S["Control WebSocket read loop"] --> P["process_control_flow_message"]
    P -->|"Data for a known stream"| Q["ACTIVE_STREAMS sender"]
    Q --> W["forward_to_local_tcp"]
    W --> L["Local TCP socket"]
    L -->|"read up to 4 KiB"| R["process_local_tcp"]
    R --> T["tunnel_tx queue"]
    T --> U["writer task"]
    U -->|"binary frame"| S2["Control WebSocket sink"]
```

`process_control_flow_message` is the bridge from wire packets to local tasks (`tunnelto/src/main.rs:257-327`). It deserializes a `ControlPacket`: `Init` is logged, `Ping` is handled, `End` starts the delayed close, and `Data` creates the stream if needed and sends `StreamMessage::Data` through `ACTIVE_STREAMS` (`tunnelto/src/main.rs:315`). Any error here maps to `MalformedMessageFromServer` and ends the process (`tunnelto/src/main.rs:161-170`).

`forward_to_local_tcp` writes each `StreamMessage::Data` and calls `sink.shutdown()` on `StreamMessage::Close` or a closed queue (`tunnelto/src/local.rs:125-151`). That closes only the write half; the read task runs until the local service closes.

The local-to-server direction reads into a 4,096-byte buffer (`tunnelto/src/local.rs:95-121`).

```rust
let mut buf = [0; 4 * 1024];
loop {
    let n = stream
        .read(&mut buf)
        .await
        .expect("failed to read data from socket");
    if n == 0 {
        info!("done reading from client stream");
        ACTIVE_STREAMS.write().unwrap().remove(&stream_id);
        return;
    }
    let data = buf[..n].to_vec();
    let packet = ControlPacket::Data(stream_id.clone(), data.clone());
    tunnel.send(packet).await.expect("failed to tunnel packet from local tcp to tunnel");
    let _ = introspect.send(data).await;
}
```

Each read produces one `Data` packet. The header is 9 bytes: one type byte and the 8 raw `StreamId` bytes (`tunnelto_lib/src/lib.rs:152-155`, `tunnelto_lib/src/lib.rs:177-198`). There is no length field; one WebSocket binary message is one packet. The `StreamId` is base64 URL-safe only in logs (`tunnelto_lib/src/lib.rs:119-135`).

After the handshake the client sends only `Data`, `Refused`, and `Ping`, never `Init` or `End`. The server sends `End` at public end of file. When the local service closes first, `process_local_tcp` removes the entry and returns, and the server never learns; the public connection stays open until its own side ends. This looks like a missing signal, not a designed half-close.

## End handling

`End` starts a delayed close task (`tunnelto/src/main.rs:277-293`).

```rust
ControlPacket::End(stream_id) => {
    let stream_id = stream_id.clone();
    info!("got end stream [{:?}]", &stream_id);
    tokio::spawn(async move {
        let stream = ACTIVE_STREAMS.read().unwrap().get(&stream_id).cloned();
        if let Some(mut tx) = stream {
            tokio::time::sleep(Duration::from_secs(5)).await;
            let _ = tx.send(StreamMessage::Close).await.map_err(|e| {
                error!("failed to send stream close: {:?}", e);
            });
            ACTIVE_STREAMS.write().unwrap().remove(&stream_id);
        }
    });
}
```

The server sends `End` when it reads zero bytes from the public socket (`tunnelto_server/src/remote.rs:271-280`). Bytes can still be in flight, and a local HTTP server may write its last bytes after the visitor closes. The 5-second hold keeps the map entry and lets late `Data` reach the local stream before `Close`. The cost is conditional: if the entry is gone, the task does nothing. Otherwise the map entry lives five more seconds, but the socket and copy tasks can outlive it. `Close` shuts only the write half, and the read task runs until the local service closes.

The sender is cloned before the sleep, so removal during the sleep does not cancel `Close`. If late `Data` arrives after removal, the client opens a new local connection and forwards bytes the visitor has already abandoned, so the new connection serves nobody. If the read task already ended, it removed the entry and the `End` task finds nothing.

## Ping and the reconnect token

A `Ping` packet uses the 8-byte identifier field as a marker. All zeros mean `None`; the reserved `TOKEN_STREAM` value means a token string follows (`tunnelto_lib/src/lib.rs:148-150`, `tunnelto_lib/src/lib.rs:191-198`). The client stores a token when one arrives and answers every ping with `ControlPacket::Ping(None)` (`tunnelto/src/main.rs:268-275`). The echo serializes to 9 bytes: the type byte and the empty marker (`tunnelto_lib/src/lib.rs:158-163`). The token is stored in the global `RECONNECT_TOKEN`, an `Arc<Mutex<Option<ReconnectToken>>>` (`tunnelto/src/main.rs:37`).

The server pings every `PING_INTERVAL`, which is 30 seconds (`tunnelto_lib/src/lib.rs:146`, `tunnelto_server/src/control_server.rs:132`). It attaches a token only for anonymous clients. In this fork no connected client is anonymous, so no token is ever produced. The client code that stores a token and the `ClientHello::reconnect` branch are both unreachable.

## The terminal user interface

The spinner ticks every 150 milliseconds with three rotating Earth symbols (`tunnelto/src/cli_ui.rs:87-98`).

```rust
fn new_spinner(message: &str) -> ProgressBar {
    let pb = ProgressBar::new_spinner();
    pb.enable_steady_tick(150);
    pb.set_style(
        ProgressStyle::default_spinner()
            .tick_strings(&["🌎", "🌍", "🌏"])
            .template("{spinner:.blue} {msg}"),
    );
    pb.set_message(message);
    pb
}
```

`run_wormhole` starts it, sleeps 500 milliseconds, then connects (`tunnelto/src/main.rs:114-115`).

`did_connect` finishes the spinner and prints a three-row table to standard error from `activation_url(&full_hostname)`, `forward_url()`, and the introspection port (`tunnelto/src/cli_ui.rs:40-84`). `full_hostname` is `Success.hostname`; the dashboard address is passed into each attempt.

The rows are `Public tunnel URL` (`activation_url`: https, or http with `CTRL_TLS_OFF`), `Local inspect dashboard` (`http://localhost:<port>`), and `Forwarding traffic to` (`forward_url`).

The table prints only when `self.config.first_run` is true, that is, only on a first attempt that reaches `did_connect`; a failed first attempt suppresses it forever (`tunnelto/src/cli_ui.rs:44-46`).

On that first run, a notice prints only when `--subdomain` is set and differs from the granted name (`tunnelto/src/cli_ui.rs:24-38`). With a key, the notice would say to upgrade the billing plan at `https://dashboard.tunnelto.dev`; without one, it would ask for an authentication key. This server grants the requested name or errors, so the notice never fires.

The dashboard binds `[::]:<port>` (`tunnelto/src/introspect/mod.rs:45`). `[::]` is the Internet Protocol version 6 unspecified address, where every bit is zero; `bind_ephemeral` picks a port when it is zero (`tunnelto/src/introspect/mod.rs:82-84`). See [06-introspection-dashboard.md](06-introspection-dashboard.md).

The update check reads the upstream repository, not this fork (`tunnelto/src/update.rs:12`). `CARGO_PKG_VERSION` is the compiled version; it and the release `name` are compared as semantic versions, only a newer release prints, and failures are logged (`tunnelto/src/update.rs:15-50`).

## Error variants

All nine variants are in `tunnelto/src/error.rs:3-31`. Fatal paths print the `Display` text as `Error: <text>`; retryable errors from the tunnel future are logged with the "Retrying in 5 seconds" text.

| Variant | Raised by | Retry |
|---------|-----------|-------|
| `WebSocketError` | Connect failure, frame error | Yes, 5 seconds |
| `AuthenticationFailed` | `ServerHello::AuthFailed` | No, special guidance |
| `MalformedMessageFromServer` | Any control-processing error | No |
| `InvalidSubDomain` | `ServerHello::InvalidSubDomain` | No |
| `SubDomainInUse` | `ServerHello::SubDomainInUse` | No |
| `ServerError` | `ServerHello::Error(text)` | No |
| `ServerReplyInvalid` | `ServerHello` JSON parse failure | No |
| `NoResponseFromServer` | No reply frame | Yes, 5 seconds |
| `Timeout` | Control WebSocket read error or end, or closed packet queue | Yes, 5 seconds |

Delays depend on the path: 5 seconds from the tunnel future, 3 seconds from a writer restart item; one variant can take either. `Timeout` is a label, not a timer: the client sets no read deadline. `AuthenticationFailed` prints `Please use an access key...` without a key, or `Please check your access key...` with one. Fatal paths return from `main`, so the process exits with status 0 even for a rejected key.

`pretty_env_logger` writes to standard error, the spinner's stream, so lines can interleave. `info!` reports connections and streams; `error!` reports the five-second retry; `warn!` reports restart items and lost streams. `--verbose` raises the client filter to debug.

## Aha: the client cannot choose its public name

**Aha:** the client never assigns a sub-domain. It sends a request or nothing, and the server decides.

When a key is present, `ClientHello` carries `ClientType::Auth` and `sub_domain` (`tunnelto/src/main.rs:195-199`). The field holds the `--subdomain` request, or `None`. The server then either assigns a random 8-character lower-case name (`tunnelto_server/src/auth/client_auth.rs:91-98`, `tunnelto_lib/src/lib.rs:45-53`) or validates the request against its authentication database (`tunnelto_server/src/auth/client_auth.rs:74-131`). It also checks a blocked-name list and instance ownership (`tunnelto_server/src/auth/client_auth.rs:196-215`, `tunnelto_server/src/config.rs:54`). The client learns the result only from `ServerHello::Success`.

Every public string is built from the server's `hostname` (`tunnelto/src/cli_ui.rs:48`); the two sub-domain errors are fatal because the client has no fallback name. A keyless client sends the same request, but the server rejects it first.

The client's only local control is the forward target: `--host`, `--port`, and `--use-tls`. Name policy, paid names, blocklists, and ownership stay on the server; a modified client cannot claim a denied name.

## Source map

| File | Role | Key lines |
|------|------|-----------|
| `tunnelto/src/main.rs` | Startup, restart, hello, packets | 46-106, 109-183, 191-255, 257-327 |
| `tunnelto/src/config.rs` | Flags, environment, key | 6-15, 24-65, 87-205 |
| `tunnelto/src/local.rs` | Connect, TLS, copying | 18-151 |
| `tunnelto/src/cli_ui.rs` | Spinner, table, notice | 9-98 |
| `tunnelto/src/update.rs` | Release check | 12-50 |
| `tunnelto/src/error.rs` | Errors | 3-31 |
| `tunnelto/src/introspect/mod.rs` | Dashboard, capture | 44-187 |
| `tunnelto_lib/src/lib.rs` | Hello types, framing | 26-205 |

## What to read next

- [02-wire-protocol.md](02-wire-protocol.md) gives the hello shapes, packet kinds, token payload, and stream identifier.
- [04-server-control-plane.md](04-server-control-plane.md) shows admission, key check, validation, and registry.
- [06-introspection-dashboard.md](06-introspection-dashboard.md) covers the dashboard this client feeds.
- [00-overview.md](00-overview.md) places the client in the visitor-to-service path.
