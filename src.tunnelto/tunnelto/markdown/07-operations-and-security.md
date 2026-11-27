---
title: Operations and Security
---

# Operations and Security

Tunnelto deploys as one Rust process with three Transmission Control Protocol (TCP) listeners. A Fly.io edge sits in front of two of them. The edge ends Transport Layer Security (TLS). The process reads plain bytes. The only client admission check is one shared token; visitors present no token at all. The security boundary is the edge configuration and the Fly.io private network, not this code. This document gives the deployment, build, telemetry, and security limits. It reads revision `b9297b8` of the `markdegrootnl/tunnelto` fork.

## The deployed shape

`main` starts three listeners in one process (`tunnelto_server/src/main.rs:86-118`). The control listener is a `warp` Hypertext Transfer Protocol (HTTP) server. The data listener is a raw `TcpListener`. The network listener is a second `warp` server. The edge reaches the first two; the network listener is private.

All three bind every interface: control on `0.0.0.0` (`main.rs:86`), data and network on `[::]` (`:89`, `:95`). Any host that can route to the machine reaches all three.

```mermaid
flowchart LR
    C["tunnelto client<br/>TLS :10001 /wormhole"]
    V["visitor<br/>TLS :443"]
    E1["Fly.io edge<br/>TLS and HTTP"]
    E2["Fly.io edge<br/>TLS and HTTP"]
    P["one tunnelto_server process"]
    K["control listener<br/>plain TCP :5000"]
    D["data listener<br/>plain TCP :8080"]
    N["network listener<br/>plain HTTP :10002"]

    C -->|"TLS"| E1
    V -->|"TLS"| E2
    E1 -->|"plain"| K
    E2 -->|"plain"| D
    E2 -.->|"Host wormhole"| K
    P --- K
    P --- D
    P --- N
```

The services share a process and tables. The data listener normally routes a 443 connection to one tunnel client. If the Host's first label is `wormhole`, it copies the raw connection to `localhost:5000` instead (`remote.rs:63-66`). The port split is routing, not privilege.

When no local client owns a host, the server asks the other instances (`network/mod.rs:92-104`). The owner answers with the hosted client's `ClientId`. The first instance dials the owner's private address on the data port and copies bytes (`network/proxy.rs:9-27`). Document 05 gives the flow.

## Fly.io services and checks

`protocol = "tcp"` is the internal hop. The `tls` handler ends TLS at the edge. The `http` handler adds HTTP and WebSocket routing. The container still gets plain TCP (`fly.toml:19-29`, `:38-48`).

| Service | Internal | Public | Edge handlers | Health check | Purpose |
|---|---|---|---|---|---|
| Control | 5000 (`config.rs:87`) | 10001 (`fly.toml:29`) | `tls`, `http` | `GET /health_check`, 10 s / 20 s | Client WebSocket at `/wormhole` |
| Data | 8080 (`config.rs:88`) | 443 (`fly.toml:48`) | `tls`, `http` | `GET /0xDEADBEEF_HEALTH_CHECK`, 10 s / 20 s | Visitor byte stream |
| Network | 10002 (`fly.toml:11`), 6000 default (`config.rs:89`) | None | None | None | Host lookup and instance proxy |

Both services cap concurrency at 25 hard and 20 soft (`fly.toml:23-25`, `:42-44`). The soft limit sends new connections to another instance. The hard limit refuses them. These are the only admission caps.

Each path tests one listener. The control route returns `ok` (`control_server.rs:12-15`). The data path is handled in the header peek before the Host lookup (`remote.rs:202-208`), so it works even when `ALLOWED_HOSTS` is empty. Both are public.

`private_network=true` gives each machine a private address on an organization network (`fly.toml:16-17`). The app is `t2-old` (`fly.toml:3`); it stops after 5 seconds on interrupt (`:5-6`).

The sample sets `ALLOWED_HOSTS=t2-svc.fly.dev,2.tunnelto.dev,t2-old.fly.dev,tunnelto.dev` and `BLOCKED_SUB_DOMAINS=wormhole,dashboard,2,myapp` (`fly.toml:10-12`). It sets no `AUTH_TOKEN` or `MASTER_SIG_KEY`. A deploy from this file treats the empty string as the token and makes an ephemeral key (`config.rs:58-63`, `:82`).

## TLS ends at the edge

Neither binary has a TLS server. The control server runs on a plain socket (`tunnelto_server/src/control_server.rs:28`), the data listener on plain TCP (`tunnelto_server/src/main.rs:99-101`). Encryption stops at the edge.

The client asks for TLS by default. It builds a WebSocket Secure (wss) address unless `CTRL_TLS_OFF` is present (`tunnelto/src/config.rs:157-165`). It uses public trust roots (`tunnelto/Cargo.toml:18-20`) with no pinning. This has three consequences.

First, the server cannot see the TLS name. It reads the plain `Host` header (`tunnelto_server/src/remote.rs:224-238`). The edge supplies that header; on the data plane it is the only routing input.

Second, the control server does not check `Host`. The route is a path filter on `/wormhole` (`control_server.rs:16`). Any host name that reaches 5000 can try the upgrade. Admission depends only on the token.

Third, the private network is not encrypted. The instance proxy dials the owner at `instance.ip:remote_port` with a plain `TcpStream` (`network/proxy.rs:9-27`). A peer that can route to the private address reaches 8080, 5000, and 10002 directly. That path skips the edge, its TLS, and its `Fly-Client-IP` header. The Fly.io private network, called 6PN, is inside the trust boundary.

## Environment variables

The server reads `CONFIG` once, at first use (`tunnelto_server/src/main.rs:43`). The client reads `Config::get` once (`tunnelto/src/config.rs:87`). No value is re-read.

Two server secrets exist: `AUTH_TOKEN` is the shared admission key, and `MASTER_SIG_KEY` signs reconnect tokens. The client field `secret_key` holds the `AUTH_TOKEN` value.

| Server variable | Default | Code | Effect |
|---|---|---|---|
| `ALLOWED_HOSTS` | empty | `config.rs:50-52` | Suffixes for tunnels. No trim. Empty rejects all. |
| `BLOCKED_SUB_DOMAINS` | empty | `config.rs:54-56` | Names refused at registration after lowercasing (`client_auth.rs:196-201`). |
| `BLOCKED_IPS` | empty | `config.rs:71-78` | Addresses refused on control only. |
| `CTRL_PORT` | 5000 | `config.rs:87` | Control listener. |
| `PORT` | 8080 | `config.rs:88` | Data listener. |
| `NET_PORT` | 6000 | `config.rs:89` | Instance lookup; sample 10002. |
| `MASTER_SIG_KEY` | ephemeral | `config.rs:58-63` | 32-byte key as hex; the reconnect path is dead. |
| `AUTH_TOKEN` | `""` | `config.rs:82` | The shared admission secret. |
| `TUNNEL_HOST` | `tunnelto.dev` | `config.rs:80` | Returned host suffix. |
| `FLY_APP_NAME` | unset | `config.rs:65-67` | Sets the instance-discovery Domain Name System (DNS) name to `global.<app>.internal`. |
| `FLY_ALLOC_ID` | random Universally Unique Identifier (UUID) | `config.rs:70` | Instance identifier in spans. |
| `HONEYCOMB_API_KEY` | unset | `config.rs:69` | Enables the Honeycomb layer. |

| Client variable | Default | Code | Effect |
|---|---|---|---|
| `CTRL_HOST` | `wormhole.tunnelto.dev` | `tunnelto/src/config.rs:6`, `:160` | Control host. |
| `CTRL_PORT` | `10001` | `tunnelto/src/config.rs:7`, `:162` | Control port. |
| `CTRL_TLS_OFF` | unset | `tunnelto/src/config.rs:8`, `:157`, `:164` | If present, the scheme is plain WebSocket. The value is ignored. |

The client takes the key from `--key` or `~/.tunnelto/key.token` (`tunnelto/src/config.rs:115-134`). It stores it with `std::fs::write` and the default mode (`tunnelto/src/config.rs:106-109`). The dashboard port defaults to `0`, an ephemeral port (`tunnelto/src/config.rs:178`).

## Build and release

The build makes musl binaries and copies them into Alpine.

| Item | Value | Source |
|---|---|---|
| Build stage | `clux/muslrust:stable` | `Dockerfile:1` |
| Build command | `cargo build --bins --release` | `Dockerfile:5` |
| Runtime base | `alpine:3.21` | `Dockerfile:8` |
| Packages | `tini`, `openssl` | `Dockerfile:10` |
| Entry point | `tini` as process 1 | `Dockerfile:11` |
| Binaries | `tunnelto`, `tunnelto_server` | `Dockerfile:13` |
| Default command | `tunnelto` (the client) | `Dockerfile:15` |

The default command starts the client. A server deployment must override it with `tunnelto_server`; the image carries both.

`Procfile` names the server with a relative path and does not build it (`Procfile:1`). A platform that reads a Procfile starts this line; Fly.io ignores it. `musl_build.sh` builds only the server (`musl_build.sh:3`); its `-it` flags make it a developer tool, not a Continuous Integration (CI) step. `.dockerignore` excludes `target` and `.env` (`.dockerignore:1-4`).

| Workflow | Trigger | Runners | Output |
|---|---|---|---|
| `check.yml` | Push or pull request to `master` (`:3-7`) | Ubuntu, macOS, Windows (`:15`) | Build, then `cargo test --all` (`:34-38`) |
| `release.yml` | Any tag (`:3-6`) | Ubuntu, macOS (`:14`), Windows (`:44-45`) | Client binaries as artifacts (`:34-42`, `:63-70`) |
| `publish_crate.yml` | Tag or manual dispatch (`:3-7`) | Ubuntu | `tunnelto_lib`, then `tunnelto` (`:21-22`) |

The release job builds `tunnelto` only (`release.yml:35`). It names macOS archives as Homebrew bottles and creates a GitHub release (`:98-113`). The crate job skips `tunnelto_server`.

No workflow builds the Dockerfile or deploys `t2-old`; both happen outside this repository.

The workspace excludes `tunnelto_proxy` (`Cargo.toml:9-11`), which is absent here. `.gitignore` also hides it (`.gitignore:5`).

`tracing-honeycomb` comes from a personal Git revision (`tunnelto_server/Cargo.toml:41`). The server still lists Amazon Web Services (AWS) Rusoto dependencies for the dead database module (`:43-46`). Both enlarge the build.

## Observability

The server uses `tracing`. With `HONEYCOMB_API_KEY`, it adds a Honeycomb layer for dataset `t2-service` to a registry that always holds a formatting layer (`main.rs:53-69`). The batch limits are `max_batch_size` 50 events, `max_concurrent_batches` 10, `batch_timeout` 1000 milliseconds, and `pending_work_capacity` 5,000 (`main.rs:59-65`).

Without the key, only the formatting layer remains (`main.rs:77-82`).

`LevelFilter::INFO` is a hard filter. `fly.toml` sets `RUST_LOG=tunnelto_server=debug` (`fly.toml:13`), but the server never reads it.

| Span | Wraps | Source |
|---|---|---|
| `remote_connect` | One data socket | `tunnelto_server/src/main.rs:116` |
| `handle_websocket` | One control upgrade | `tunnelto_server/src/control_server.rs:20` |
| `tunnel_client` | WebSocket writer | `tunnelto_server/src/control_server.rs:91` |
| `process_client` | WebSocket reader | `tunnelto_server/src/control_server.rs:100` |
| `control_ping` | Ping loop | `tunnelto_server/src/control_server.rs:135` |
| `process_tcp_stream` | Visitor to client | `tunnelto_server/src/remote.rs:106` |
| `tunnel_to_stream` | Client to visitor | `tunnelto_server/src/remote.rs:115` |

`remote_trace` makes a new trace identifier per call and registers it as a root (`tunnelto_server/src/observability.rs:5-19`). Each span carries the instance identifier, a source label, and the trace identifier. The source label names the task, such as `remote_connect`. Nested tasks call it again, so one visitor connection appears as several traces in Honeycomb, not one tree.

Telemetry carries personal data. The control plane logs the client Internet Protocol (IP) address and sub-domain (`control_server.rs:72`); the data plane logs each Host and path (`remote.rs:231`). The library sends those values to Honeycomb.

## Security analysis

The fork uses one string compare instead of the upstream DynamoDB lookup. It works for the happy path but is not an identity system.

```mermaid
flowchart TD
    A["Connection"] --> B{"Public port"}
    B -->|"10001"| C["Edge ends TLS, plain to 5000"]
    B -->|"443"| D["Edge ends TLS, plain to 8080"]
    C --> E{"Path /wormhole and token match?"}
    E -->|"yes"| F["Admit client"]
    E -->|"no"| G["AuthFailed"]
    D --> H{"Host suffix allowed?"}
    H -->|"yes"| I["Route bytes to tunnel"]
    H -->|"no"| J["400 or drop"]
```

### One shared secret gives one identity

```rust
// tunnelto_server/src/auth/auth_token.rs:15-25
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
```

The sub-domain is ignored. Every token holder is one principal. `ClientId` is base64 of the Secure Hash Algorithm 256-bit (SHA-256) digest of the key (`tunnelto_lib/src/lib.rs:19-23`). Two holders share a `ClientId`. The in-use check compares that `ClientId` (`auth/client_auth.rs:205-214`), and `Connections::add` replaces both the client and host entries (`connected_clients.rs:83-88`). A second holder can displace the first. Revocation means a new token for all.

### The compare is not constant time

Rust string equality stops at the first different byte. `SigKey::verify` does the same (`auth/mod.rs:43-50`). Network noise helps, but the compare is not constant time.

### An empty token is a password, not an off switch

`std::env::var` returns `Err` when unset and `Ok("")` when empty; both become `""` (`config.rs:82`). The compare accepts only the empty key. A client with `--key ""` passes. Ordinary keys get `PaymentRequired`, which the handshake turns into `AuthFailed` before it closes. No warning is logged; an unset token sets an empty password, not no authentication.

### The token crosses the edge in a JSON hello

The client sends `ClientType::Auth { key }` in a `ClientHello` (`tunnelto_lib/src/lib.rs:61-68`, `:91-94`). It serialises the hello as JavaScript Object Notation (JSON) and sends it as the first binary WebSocket frame (`tunnelto/src/main.rs:194-216`). TLS protects it on the public path. After the edge it is plain. The server omits the hello bytes from its trace span (`auth/client_auth.rs:30`). The client stores it with default permissions (`tunnelto/src/config.rs:108`).

### There is no rate limit

No code counts failed hellos or limits connections per address. For these services, the only cap is Fly.io's hard limit of 25; the soft limit of 20 only moves load (`fly.toml:23-25`). An attacker can retry freely. `SecretKey::generate` makes a 22-character key (`tunnelto_lib/src/lib.rs:9-17`), but the client never calls it; the operator supplies the token, and the server checks no length.

### The Host header is trusted

The data plane reads `Host` from the first head (`remote.rs:224-238`) and checks only the suffix against `ALLOWED_HOSTS` (`remote.rs:124-147`). The first label is the tunnel name. Any visitor who guesses it reaches the client's local web server; there is no visitor authentication. `BLOCKED_SUB_DOMAINS` stops registration only.

### The data port serves any protocol whose first head has a Host

The listener peeks 4 kibibytes (KiB), parses an HTTP/1.x head, and copies bytes both ways (`remote.rs:169-242`). It never parses the body. A WebSocket upgrade, event stream, or binary protocol with an HTTP head all pass. The HTTP/2 preface has no Host and is dropped. The server reads only the first head, then copies raw bytes; later requests may carry another Host, but the bytes stay.

### The internal port and dashboard have no authentication

The network server exposes a query route and a health route (`network/server.rs:7-22`). Any peer that reaches `NET_PORT` can ask which client owns a host and get a `ClientId`. The proxy then dials the owner with plain TCP. Fly.io limits 6PN membership; the code adds no check.

The dashboard runs on the client machine, not the server. It binds `[::]` on an ephemeral port (`introspect/mod.rs:44-45`). No route checks a token. It serves captured bodies and accepts replays. The printed `localhost` link (`cli_ui.rs:50`) hides that the socket accepts every interface.

### Blocked addresses depend on proxy headers

`client_ip` prefers `Fly-Client-IP`, then `X-Forwarded-For`, then the peer address (`control_server.rs:31-56`). The edge sets them, but a direct private client can forge them. The check runs after the upgrade, so the handshake completes before the close (`control_server.rs:18-20`, `:59-65`). The data plane never reads `BLOCKED_IPS`, so a blocked address can still use a tunnel on 443.

### The update check points upstream

```rust
// tunnelto/src/update.rs:12
const UPDATE_URL: &str = "https://api.github.com/repos/agrinman/tunnelto/releases/latest";
```

Every client start calls this address over TLS (`update.rs:33-40`), compares the local version with the release tag, and prints a link. It does not download or run code. The repository is `agrinman/tunnelto`, not this fork, so a fork build can report a mismatched release. The call also tells GitHub the client address and User-Agent. There is no off switch.

**Aha:** The system trusts the edge for encryption and the token for admission. Everything behind the edge is plain. The code is a byte mover with one string compare. It has no TLS server, no per-user identity, no rate limit, no visitor authentication, and no internal check. The real controls are the Fly.io service map, the TLS handlers, 6PN membership, and the secret store. A code-only review misses most of the attack surface. Hardening only the code leaves plain ports and the shared token exposed.

## Dead and unused code

The fork compiles a full DynamoDB path it never uses, plus dead helpers and reconnect code.

| Item | Where | State |
|---|---|---|
| Database authentication | `auth/auth_db.rs:1-205` | DynamoDB service, never constructed. The global `AUTH_DB_SERVICE` holds `TokenAuth` (`main.rs:44`). |
| Rusoto dependencies | `tunnelto_server/Cargo.toml:43-46` | Build cost for dead code. |
| `NoAuth` | `auth/mod.rs:76-91` | No callers. |
| `Connections::update_host` | `connected_clients.rs:36-40` | No callers. |
| Anonymous comment | `auth/client_auth.rs:52-72` | Dead comment. |
| Reconnect path | `lib.rs:80-87`, `client_auth.rs:46-51`, `:91-93`, `:145-173` | Unreachable from the client. |
| `host` client field | `tunnelto/src/config.rs:73`, `:158`, `:174` | Written, never read. |
| `DEFAULT_HOST` | `tunnelto/src/config.rs:10`, `:158` | Feeds only that field. |
| `prefixed_random_domain` | `lib.rs:55-58` | No callers. |
| `RUST_LOG` for server | `fly.toml:13`, `main.rs:71-81` | No effect. |
| `tunnelto_proxy` | `Cargo.toml:9-11`, `.gitignore:5` | Excluded and absent. |

The reconnect path is dead. The client can try it when it has no secret key and a stored token (`tunnelto/src/main.rs:200-207`). But `ClientHello::reconnect` sets the type to `Anonymous` (`tunnelto_lib/src/lib.rs:80-87`), and the server rejects every anonymous hello before it reads the token (`auth/client_auth.rs:46-51`). The server mints tokens only for anonymous clients, and none connect, so no usable token is issued. A handcrafted `Auth` hello with no sub-domain and a valid signed token would reach `handle_reconnect_token` (`client_auth.rs:91-93`), but that needs the process's `MASTER_SIG_KEY`. The sample sets none, so the key is random per process.

No free function named `update_host` exists. The method `Connections::update_host` at `connected_clients.rs:36-40` has no callers. The client update check is `UPDATE_URL` at `update.rs:12`.

## Deployment checklist

1. Set `AUTH_TOKEN` in the platform secret store, not `fly.toml`. Use a long random value.
2. Set `MASTER_SIG_KEY` to 64 hexadecimal characters only if you restore reconnect. Today that path is dead.
3. Set `ALLOWED_HOSTS` to exact suffixes, without spaces; the parser does not trim (`config.rs:50-52`). Point DNS for `<name>.<TUNNEL_HOST>` at the edge.
4. Add `wormhole` and `dashboard` to `BLOCKED_SUB_DOMAINS`; they would shadow the control bridge and dashboard link. The list blocks registration only.
5. Keep `private_network=true`. Limit organization membership. Treat 6PN as trusted.
6. Confirm 10001 maps to 5000 and 443 maps to 8080, with both handlers and checks.
7. Keep the configured caps at 25 hard and 20 soft, or add a rate limiter.
8. Do not publish 5000, 8080, or 10002. Expose only the two services.
9. Override the image command with `tunnelto_server`. The default runs the client (`Dockerfile:15`).
10. Leave `HONEYCOMB_API_KEY` unset unless client addresses and host names may leave the network.
11. On the client machine, firewall the dashboard port. It has no authentication and binds every interface.
12. Rotate the token by distributing a new value to every client. There is no per-client revoke. Use `CTRL_TLS_OFF` only on a trusted network.
13. Verify the image digest and pinned `tracing-honeycomb` revision.

## Source map

| Files | What they show | Lines |
|---|---|---|
| `fly.toml` | App, environment, services, limits | 3-55 |
| `Dockerfile`, `.github/workflows/*.yml` | Image build, CI, release | 1-15, 1-113 |
| `tunnelto_server/src/main.rs` | Listeners and observability | 47-118 |
| `tunnelto_server/src/auth/*.rs` | Token, validation, reconnect | 9-221 |

## What to read next

- Short model and crates: [Overview](./00-overview.md), [Architecture](./01-architecture.md)
- Admission and token: [Server Control Plane](./04-server-control-plane.md)
- Wire format and client loop: [Wire Protocol](./02-wire-protocol.md), [Client](./03-client.md)
- Host routing: [Server Data Plane](./05-server-data-plane.md)
- Dashboard and replay: [Introspection Dashboard](./06-introspection-dashboard.md)
- Index: [Tunnelto Documentation](./README.md)
