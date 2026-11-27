---
title: Docker Engine API
---

# Docker Engine API

Kiri does not link to Docker's Go code. It speaks a hand-written subset of Hypertext Transfer Protocol version 1.1 (HTTP/1.1) on a Unix socket. It reads the Docker Engine Application Programming Interface (API) version 1.47 and routes each request to an engine that runs in the same process. The `docker` Command Line Interface (CLI), Compose and buildx send the same bytes they send to dockerd. Kiri answers them without a web framework, reverse proxy or second daemon. This document explains the server, version rule, route table, streaming and body paths, errors, filters, events, and BuildKit. It closes with the design trade: the HTTP server is code Kiri owns.

## Terms

| Term|Meaning |
|------|---------|
| Kiri|This container runtime, written in Rust. |
| engine|The `Engine` value inside the daemon; it holds containers, images, networks and volumes. |
| daemon|The `kiri` process that owns the socket. `dockerd` is Docker's daemon, which Kiri replaces. |
| Compose|Docker Compose, the multi-container client. |
| buildx|The Docker CLI plugin that builds with BuildKit. |
| guest|The Linux agent that runs the containers. |
| window|Kiri's desktop application; it calls the private `/kiri/...` routes. |
| Caller|Where a connection arrived: `Host`, `Container`, or `Wsl(distro)`. |
| Streamed|The request's streamed-body state: `No`, `Unread`, `Started`, `Done`, `TooLarge`. |
| Body|The reader for a streamed request body. |
| CLOSE|The `Connection: close` header line constant. |
| PENDING_CONTINUE|The thread-local flag for an unsent `100 Continue`. |
| hijack|Switch a connection from HTTP to a raw stream after the response headers. |
| registry|A server that stores and serves container images. |
| tar|Tape Archive, the archive format `docker cp`, `save` and `load` use. |
| exit record|The engine's stored exit code and time for a container, read by `wait` and `restart`. |
| one-shot|The `stats` query flag that asks for one sample with no baseline. |
| Detach|The exec start field that asks to start without a stream. |

## The HTTP server

Each connection gets one thread named `kiri-api`; it reads, answers, and decides whether to keep the connection (`crates/kiri/src/daemon/api.rs:24`, `crates/kiri/src/daemon/mod.rs:646`).

Connections use two caps: 512 host connections and 128 container connections (`crates/kiri/src/daemon/mod.rs:483-488`). At a cap, the accept loop drops the connection and warns at most every five seconds (`crates/kiri/src/daemon/mod.rs:627-631`, `529-535`). Caller is set from the socket the connection arrived on, never from the request. `Container` uses the container cap; `Host` and `Wsl` use the host cap (`crates/kiri/src/daemon/mod.rs:563-567`, `crates/kiri/src/daemon/caller.rs:18-37`). A container may call only GET, HEAD and `POST /kiri/wake` (`crates/kiri/src/daemon/api.rs:139-145`).

Two request headers adjust side effects. `X-Kiri-Op` ties the engine's log lines for one window action to one operation. `X-Kiri-Background` marks the window's periodic checks, so they do not count as use and the virtual machine (VM) can still sleep (`crates/kiri/src/daemon/api.rs:40-48`).

```rust
// crates/kiri/src/daemon/http.rs:1-4
//! Just enough HTTP/1.1 for Docker clients: keep-alive, Content-Length and
//! chunked bodies, streamed (chunked) responses and connection upgrades for
//! `attach`. Docker clients keep a few connections open, so the server runs
//! one thread per connection and never parses more than it needs.
```

The request type keeps method, decoded path, `/v1.xx` prefix, query pairs, headers, and body. `Streamed` derives `Clone, Copy, Debug, PartialEq, Eq` (`crates/kiri/src/daemon/http.rs:69`), so `Cell<Streamed>` is `Debug` and `Request`'s `Debug` derive compiles (`crates/kiri/src/daemon/http.rs:46-65`).

```rust
// crates/kiri/src/daemon/http.rs:46-65
#[derive(Debug)]
pub struct Request {
    pub method: String,
    /// Path without the `/v1.xx` prefix or the query string, percent-decoded
    /// (`%2F` in an image name is the `/` the router must resolve).
    pub path: String,
    /// The `/v1.xx` prefix, when the path had one.
    pub api_version: Option<(u32, u32)>,
    query: Vec<(String, String)>,
    headers: Vec<(String, String)>,
    pub body: Vec<u8>,
    /// Sent as HTTP/1.0: its connection closes after the response unless it
    /// asks to keep it.
    http10: bool,
    /// Whether `HTTP/1.1 100 Continue` still needs to be sent before reading a
    /// streamed body (RFC 9110 §10.1.1). Cleared once written.
    needs_continue: Cell<bool>,
    /// How much of a streamed body has been read, through [`Body`].
    streamed: Cell<Streamed>,
}
```

`read_request_with_timeout` sets the Socket Receive Timeout option (`SO_RCVTIMEO`) before it calls `read_request`. It clears the timeout only when the read returns `Ok(Some(request))` (`crates/kiri/src/daemon/http.rs:155-166`). On `Ok(None)` the connection ends, so the timeout is irrelevant. On `Err` the connection ends too: `InvalidData` writes `400` and closes; any other error ends the thread. The timeout covers the head and any small buffered body; a streamed body is read after the call returns and after the clear.

```rust
// crates/kiri/src/daemon/http.rs:155-166
pub fn read_request_with_timeout(
    r: &mut BufReader<UnixStream>,
    timeout: std::time::Duration,
    stream: impl Fn(&str, &str) -> bool,
) -> io::Result<Option<Request>> {
    r.get_ref().set_read_timeout(Some(timeout))?;
    let res = read_request(r, stream);
    if matches!(res, Ok(Some(_))) {
        r.get_ref().set_read_timeout(None)?;
    }
    res
}
```

### Limits

| Constant|Value|Reason |
|----------|-------|--------|
| `MAX_BODY`|8 Mebibyte (MiB)|Largest body read into memory; archives stream. `crates/kiri/src/daemon/http.rs:20` |
| `INITIAL_BODY_CAP`|64 Kibibyte (KiB)|Upfront reservation; a large `Content-Length` must not pre-allocate 8 MiB. `crates/kiri/src/daemon/http.rs:23` |
| `MAX_HEAD`|64 KiB|Request line and headers; an endless header must not grow memory. `crates/kiri/src/daemon/http.rs:26` |
| `MAX_CHUNK_LINE`|1 KiB|One chunk-size line; an extension is a semicolon suffix. `crates/kiri/src/daemon/http.rs:28` |
| `MAX_TRAILERS`|8 KiB|Trailer bytes after the body, including the final blank line. `crates/kiri/src/daemon/http.rs:32` |
| `MAX_TRAILER_LINES`|128|Trailer header line count. `crates/kiri/src/daemon/http.rs:34` |
| `MAX_UNREAD`|256 KiB|Streamed body read and dropped to reuse the connection. `crates/kiri/src/daemon/http.rs:38` |
| `LINGER_TIME`|1 second|Close linger time. `crates/kiri/src/daemon/http.rs:43` |
| `LINGER_BYTES`|16 MiB|Close linger byte cap. `crates/kiri/src/daemon/http.rs:44` |
| `HEADER_TIMEOUT`|300 seconds|Idle or slow request-head wait. `crates/kiri/src/daemon/http.rs:146` |

The parser rejects line folding, bad field names, control characters, conflicting lengths, and ambiguous transfer coding. A malformed request gets `400 Bad Request` and closes (`crates/kiri/src/daemon/http.rs:314-357`, `478-483`). The 413 reason phrase is `Request Entity Too Large`, the older name; RFC 9110 calls the status `Content Too Large` (`crates/kiri/src/daemon/http.rs:755`).

docker-modem, a Docker client library, can send an absolute-form target, a full `http://` or `https://` Uniform Resource Locator (URL) instead of a path (`crates/kiri/src/daemon/http.rs:652-679`). It validates the authority and port, then reduces the target to a path and query.

### Keep-alive and close

A connection stays open unless the client asks for close, speaks HTTP/1.0 without keep-alive, or leaves a streamed body unreadable (`crates/kiri/src/daemon/api.rs:53-70`). A handler returns `Next`, which is `KeepAlive` or `Close`.

```rust
// crates/kiri/src/daemon/http.rs:110-113
pub fn wants_close(&self) -> bool {
    let has = |token: &str| self.header("Connection").is_some_and(|v| v.split(',').any(|t| t.trim().eq_ignore_ascii_case(token)));
    has("close") || (self.http10 && !has("keep-alive"))
}
```

The close shuts the write side, then drains what the client still sends, up to `LINGER_BYTES` and `LINGER_TIME`, to prevent a Linux reset (`crates/kiri/src/daemon/http.rs:540-557`). the response writer `head` adds `Connection: close` when the connection ends, unless the response names its own (`crates/kiri/src/daemon/http.rs:812-813`). The `serving` function copies `wants_close` into the thread-local `CLOSING` boolean; `CLOSING` is not the header text, which the `CLOSE` constant holds. `serving` also copies `needs_continue` into the thread-local `PENDING_CONTINUE`, and `head` adds `Connection: close` when it is set, because a client waiting for `100 Continue` must not block. Without it, docker-java and Testcontainers reused a closed socket and failed `start` (`crates/kiri/src/daemon/http.rs:776-780`, `854-859`).

```mermaid
flowchart TD
    A[accept on unix socket] --> B[pick Caller and check cap]
    B --> C[start one thread]
    C --> D[read request head with timeout]
    D --> E{body streams for this route}
    E -->|yes| F[leave body unread]
    E -->|no| G[read body up to 8 MiB]
    F --> H[route method and path]
    G --> H
    H --> I[handler writes response]
    I --> J{reuse connection}
    J -->|yes| D
    J -->|no| K[close connection]
```

## Version negotiation

`API_VERSION` is `"1.47"` and `MIN_API_VERSION` is `(1, 24)` (`crates/kiri/src/daemon/http.rs:11-16`). The reported engine version is `"27.5.1"`, the Docker release Kiri reports for API 1.47 (`crates/kiri/src/daemon/api.rs:489-494`). Clients gate on a Docker version and would read Kiri's own version as an ancient engine.

Only two comparisons exist. A request below `MIN_API_VERSION` is refused with `400` (`crates/kiri/src/daemon/api.rs:148-152`). An image list request below `(1, 43)` reports the old `<none>` tag for an untagged image; from 1.43 it reports empty lists (`crates/kiri/src/daemon/api.rs:677`). The prefix is never compared to `API_VERSION` 1.47. The header is always `Api-Version: 1.47`, even for a newer prefix (`crates/kiri/src/daemon/http.rs:816`).

```rust
// crates/kiri/src/daemon/api.rs:148-152
if req.api_version.is_some_and(|v| v < http::MIN_API_VERSION) {
    let (major, minor) = req.api_version.unwrap_or_default();
    let (min_major, min_minor) = http::MIN_API_VERSION;
    return reply(w, Err(Error::BadRequest(format!("client version {major}.{minor} is too old. Minimum supported API version is {min_major}.{min_minor}, please upgrade your client to a newer version"))), 200);
}
```

`reply` takes the success status as its third argument. The `200` applies only when the result is `Ok`; `Error::BadRequest` maps to `400` through `status_of` (`crates/kiri/src/daemon/api.rs:99-131`). A version newer than 1.47 is served, so a newer client still works (`crates/kiri/src/daemon/http.rs:12-15`).

The `/_ping` GET has `Content-Type: text/plain; charset=utf-8`, `Content-Length: 2`, body `OK`, and `Builder-Version: 1` (`crates/kiri/src/daemon/api.rs:172-178`). HEAD has the same `Content-Type` and `Builder-Version`, an empty body, and `Content-Length: 0` (`crates/kiri/src/daemon/http.rs:878-881`).

## The route table

The path is decoded once: parse the target, strip and record `/vX.Y`, percent-decode the path, then each query key and value (`crates/kiri/src/daemon/http.rs:200-214`). A `%2F` becomes `/`; `+` means a space in a query but stays a plus in a path. Most answers are JavaScript Object Notation (JSON).

`route` first checks the version, the `Caller` rule and the storage guard, which refuses writes while Settings moves the data. It then calls the operations module. A `Some` result from `super::ops::route` is the answer and the function returns; `None` continues (`crates/kiri/src/daemon/api.rs:168-170`). After that come exact matches, `/distribution`, then the prefix families `/images/`, `/containers/`, `/volumes/`, `/networks/` and `/exec/`, then the `404` (`crates/kiri/src/daemon/api.rs:309-419`).

The families differ in how they read a name. `/images/` removes a trailing `/json`, `/get`, `/push`, `/tag` or nothing from the whole rest, so an image name may contain `/` (`crates/kiri/src/daemon/api.rs:314-334`). `/containers/` and `/exec/` split at the first `/` into id and action, so those ids cannot contain `/` (`crates/kiri/src/daemon/api.rs:335-337`, `408-410`). `/volumes/` takes the whole rest, so a volume name may contain `/`; `/networks/` splits at the first `/`, so a network id cannot (`crates/kiri/src/daemon/api.rs:393-407`).

`create_for_buildx` handles only the first buildx create: when the `name` query, with any leading slash removed, equals `buildx_buildkit_{build}0` and no builder container exists, it creates one. It returns `None` for another name or an existing builder; the normal create then answers `409` because the name is taken (`crates/kiri/src/daemon/builder.rs:559-575`).

The Handler column names the function that runs, or says "inline" when the code is in `route`. A Notes cell with only a source path gives that row's source.

| Method|Path|Operation|Handler|Notes |
|--------|------|-----------|---------|-------|
| GET, HEAD|`/_ping`|Liveness probe|inline|`200`, `OK`, `Builder-Version: 1` (`crates/kiri/src/daemon/api.rs:172-178`) |
| GET|`/version`|Version report|`version`|`ApiVersion` 1.47 (`crates/kiri/src/daemon/api.rs:496-514`) |
| GET|`/info`|Engine information|`info`|Counts, memory, Kiri fields (`crates/kiri/src/daemon/api.rs:516-567`) |
| POST|`/auth`|Registry login check|`auth`|`200` (`crates/kiri/src/daemon/api.rs:1384-1394`) |
| GET|`/events`|Event stream|`ops::events`|Newline JSON (`crates/kiri/src/daemon/ops.rs:781`) |
| GET|`/system/df`|Disk usage|`ops::system_df`|Guest-measured sizes (`crates/kiri/src/daemon/ops.rs:475`) |
| GET|`/containers/json`|List containers|`list`|Filters below (`crates/kiri/src/daemon/api.rs:3360-3441`) |
| POST|`/containers/create`|Create container|`create_by`, `builder::create_for_buildx`|`201` (`crates/kiri/src/daemon/api.rs:294-299`) |
| POST|`/containers/prune`|Prune stopped containers|`ops::container_prune`|(`crates/kiri/src/daemon/ops.rs:380-398`) |
| GET|`/containers/{id}/json`|Inspect container|`container_inspect`|(`crates/kiri/src/daemon/api.rs:3303-3336`) |
| DELETE|`/containers/{id}`|Remove container|`engine.remove`|`204` (`crates/kiri/src/daemon/api.rs:389`) |
| POST|`/containers/{id}/start`|Start|inline, `engine.start`|`304` if running, `409` if paused (`crates/kiri/src/daemon/api.rs:339-353`) |
| POST|`/containers/{id}/stop`|Stop|`engine.stop`|`304` if nothing stopped (`crates/kiri/src/daemon/api.rs:354-365`) |
| POST|`/containers/{id}/restart`|Restart|inline|Stops, waits, starts (`crates/kiri/src/daemon/api.rs:366-374`) |
| POST|`/containers/{id}/kill`|Send signal|`engine.kill`|Default `KILL` (`crates/kiri/src/daemon/api.rs:375-378`) |
| POST|`/containers/{id}/pause`|Pause|`engine.pause(id, true)`|`204` (`crates/kiri/src/daemon/ops.rs:41`) |
| POST|`/containers/{id}/unpause`|Unpause|`engine.pause(id, false)`|`204` (`crates/kiri/src/daemon/ops.rs:42`) |
| POST|`/containers/{id}/rename`|Rename|`engine.rename`|`name` query (`crates/kiri/src/daemon/ops.rs:43`) |
| POST|`/containers/{id}/update`|Update limits|`ops::update`|`200` (`crates/kiri/src/daemon/ops.rs:153-165`) |
| GET|`/containers/{id}/top`|Process list|`ops::top`|`ps_args` (`crates/kiri/src/daemon/ops.rs:147-151`) |
| GET|`/containers/{id}/logs`|Logs|`logs`|Chunked (`crates/kiri/src/daemon/api.rs:3903-3987`) |
| GET|`/containers/{id}/stats`|Statistics|`ops::stats`|(`crates/kiri/src/daemon/ops.rs:116-145`) |
| GET|`/containers/{id}/changes`|Filesystem diff|`ops::changes`|Kind 0 changed, 1 added, 2 deleted (`crates/kiri/src/daemon/ops.rs:180-198`) |
| GET|`/containers/{id}/export`|Export root filesystem|`ops::export`|tar (`crates/kiri/src/daemon/ops.rs:200-212`) |
| HEAD, GET|`/containers/{id}/archive`|Copy out or stat|`archive_get`|`X-Docker-Container-Path-Stat` (`crates/kiri/src/daemon/api.rs:4104-4146`) |
| PUT|`/containers/{id}/archive`|Copy in|`archive_put`|Streamed tar (`crates/kiri/src/daemon/api.rs:4247-4318`) |
| POST|`/containers/{id}/attach`|Attach|`attach`|Hijack (`crates/kiri/src/daemon/api.rs:3743-3759`) |
| POST|`/containers/{id}/wait`|Wait for exit|`wait`|One chunk then end (`crates/kiri/src/daemon/api.rs:3722-3741`) |
| POST|`/containers/{id}/resize`|Resize terminal|`resize`|`h`, `w` (`crates/kiri/src/daemon/api.rs:3820-3827`) |
| POST|`/containers/{id}/exec`|Create exec|`exec_create`|`201` (`crates/kiri/src/daemon/api.rs:3829-3851`) |
| POST|`/exec/{id}/start`|Start exec|`exec_start`|Hijack or `200` (`crates/kiri/src/daemon/api.rs:3853-3881`) |
| POST|`/exec/{id}/resize`|Resize exec|`resize`|(`crates/kiri/src/daemon/api.rs:412`) |
| GET|`/exec/{id}/json`|Inspect exec|`exec_inspect`|`ExitCode` (`crates/kiri/src/daemon/api.rs:3883-3901`) |
| POST|`/commit`|Commit container|`ops::commit`|`201` (`crates/kiri/src/daemon/ops.rs:268-355`) |
| GET|`/images/json`|List images|`images`|Filters below (`crates/kiri/src/daemon/api.rs:623-699`) |
| POST|`/images/create`|Pull or import|`pull`, `image_import`|`fromSrc` selects import (`crates/kiri/src/daemon/api.rs:287-288`) |
| POST|`/images/load`|Load image archive|`image_load`|Streamed (`crates/kiri/src/daemon/api.rs:823-862`) |
| GET|`/images/get`|Save images|`image_save`|tar (`crates/kiri/src/daemon/api.rs:290-293`) |
| GET|`/images/search`|Search a registry|`ops::search`|`term`, `limit` (`crates/kiri/src/daemon/ops.rs:682-704`) |
| POST|`/images/prune`|Prune images|`ops::image_prune`|(`crates/kiri/src/daemon/ops.rs:400-441`) |
| GET|`/images/{name}/json`|Inspect image|`image_inspect`|(`crates/kiri/src/daemon/api.rs:713-744`) |
| GET|`/images/{name}/history`|Image history|`ops::history`|(`crates/kiri/src/daemon/ops.rs:653-680`) |
| POST|`/images/{name}/push`|Push image|`push`|Progress lines (`crates/kiri/src/daemon/api.rs:1397-1432`) |
| POST|`/images/{name}/tag`|Tag image|`image_tag`|`201` (`crates/kiri/src/daemon/api.rs:775-788`) |
| GET|`/images/{name}/get`|Save one image|`image_save`|tar (`crates/kiri/src/daemon/api.rs:319-322`) |
| DELETE|`/images/{name}`|Remove image|`image_remove`|`200` (`crates/kiri/src/daemon/api.rs:746-772`) |
| GET|`/distribution/{name}/json`|Registry check|`distribution`|(`crates/kiri/src/daemon/api.rs:1373-1380`) |
| POST|`/build`|Build image|`builder::build`|Streamed (`crates/kiri/src/daemon/api.rs:268`) |
| POST|`/build/cancel`|Cancel build|`builder::cancel`|(`crates/kiri/src/daemon/api.rs:269`) |
| POST|`/build/prune`|Prune cache|`builder::prune`|(`crates/kiri/src/daemon/api.rs:270`) |
| POST|`/grpc`|BuildKit gRPC|`grpc::grpc`|HTTP/2 cleartext (`crates/kiri/src/daemon/api.rs:271`) |
| POST|`/session`|BuildKit session|`grpc::session`|HTTP/2 cleartext (`crates/kiri/src/daemon/api.rs:272`) |
| GET|`/networks`|List networks|`networks`|(`crates/kiri/src/daemon/api.rs:3659-3663`) |
| POST|`/networks/create`|Create network|`network_create`|`201` (`crates/kiri/src/daemon/api.rs:3670-3691`) |
| POST|`/networks/prune`|Prune networks|`network_prune`|(`crates/kiri/src/daemon/api.rs:3693-3720`) |
| GET|`/networks/{id}`|Inspect network|`network_inspect`|(`crates/kiri/src/daemon/api.rs:3665-3668`) |
| DELETE|`/networks/{id}`|Remove network|`network_remove`|`204` (`crates/kiri/src/daemon/api.rs:404`) |
| POST|`/networks/{id}/connect`|Connect container|`ops::connect`|(`crates/kiri/src/daemon/ops.rs:706-713`) |
| POST|`/networks/{id}/disconnect`|Disconnect|`ops::disconnect`|(`crates/kiri/src/daemon/ops.rs:715-719`) |
| GET|`/volumes`|List volumes|`volumes`|(`crates/kiri/src/daemon/api.rs:2449-2463`) |
| POST|`/volumes/create`|Create volume|`volume_create`|`201` (`crates/kiri/src/daemon/api.rs:2401-2414`) |
| POST|`/volumes/prune`|Prune volumes|`volume_prune`|(`crates/kiri/src/daemon/api.rs:2418-2447`) |
| GET|`/volumes/{name}`|Inspect volume|`volume_get`|(`crates/kiri/src/daemon/api.rs:395`) |
| DELETE|`/volumes/{name}`|Remove volume|`volume_remove`|`204` (`crates/kiri/src/daemon/api.rs:396`) |
| any|anything else|Not implemented|fallback|`404` (`crates/kiri/src/daemon/api.rs:417-419`) |

Pause and unpause are separate match arms; they differ only in the boolean passed to `engine.pause` (`crates/kiri/src/daemon/ops.rs:41-42`).

### Private Kiri routes

These routes are not Docker's. They serve Kiri's window, the `kiri` command and platform helpers, including Universal Serial Bus (USB) passthrough and Windows Subsystem for Linux (WSL) integration. A container connection may call only GET, HEAD and `POST /kiri/wake` (`crates/kiri/src/daemon/api.rs:139-145`).

| Method|Path|Operation|Notes |
|--------|------|-----------|-------|
| POST|`/kiri/wake`|Start the VM|`204` (`crates/kiri/src/daemon/api.rs:183-186`) |
| POST|`/kiri/stop`|Stop all|`204` (`crates/kiri/src/daemon/api.rs:188`) |
| POST|`/kiri/sleep`|Sleep the VM|`204` (`crates/kiri/src/daemon/api.rs:189`) |
| GET, POST|`/kiri/proxy`|Read or set the proxy|(`crates/kiri/src/daemon/api.rs:190-191`) |
| PUT|`/kiri/proxy/system`|Set the host proxy|(`crates/kiri/src/daemon/api.rs:192`) |
| PUT|`/kiri/roots/host`|Set Windows drive roots for WSL|Linux only (`crates/kiri/src/daemon/api.rs:194-195`) |
| GET, POST|`/kiri/registries`|Registry settings|(`crates/kiri/src/daemon/api.rs:197-198`) |
| GET, POST|`/kiri/resources`|Memory and central processing unit (CPU)|(`crates/kiri/src/daemon/api.rs:199`, `220`) |
| GET, POST, DELETE|`/kiri/domains`|Domain ports|(`crates/kiri/src/daemon/api.rs:201-204`) |
| GET, POST|`/kiri/wsl`|WSL integration|(`crates/kiri/src/daemon/api.rs:206-207`) |
| POST, GET|`/kiri/usb`|Attach or list USB|macOS (`crates/kiri/src/daemon/api.rs:209-212`) |
| DELETE|`/kiri/usb/{id}`|Detach USB|macOS (`crates/kiri/src/daemon/api.rs:216-219`) |
| GET|`/kiri/usb/nodes`|Host USB nodes|Linux and WSL (`crates/kiri/src/daemon/api.rs:214-215`) |
| POST|`/kiri/containers/{id}/ports`|Set published ports|`204` (`crates/kiri/src/daemon/api.rs:221-224`) |
| GET|`/kiri/containers/{id}/listening`|Listening Transmission Control Protocol (TCP) ports|(`crates/kiri/src/daemon/api.rs:228-231`) |
| POST|`/kiri/k8s/forward`|Forward to a Kubernetes service|(`crates/kiri/src/daemon/api.rs:234`) |
| DELETE|`/kiri/k8s/forward/{port}`|Remove a forward|`204` (`crates/kiri/src/daemon/api.rs:235-238`) |
| POST|`/kiri/containers/{id}/env`|Set environment|`204` (`crates/kiri/src/daemon/api.rs:239-242`) |
| POST|`/kiri/containers/{id}/upper`|Import a writable layer|Streamed tar (`crates/kiri/src/daemon/api.rs:245-248`) |
| GET|`/kiri/images/layers`|Image layers|(`crates/kiri/src/daemon/api.rs:252`) |
| POST|`/kiri/images/scan`|Scan an image|Streamed (`crates/kiri/src/daemon/api.rs:253`) |
| GET|`/kiri/images/scans`|Scan history|(`crates/kiri/src/daemon/api.rs:254`) |
| GET|`/kiri/images/scan`|Open a scan|(`crates/kiri/src/daemon/api.rs:255-258`) |
| GET|`/kiri/images/sbom`|Software Bill of Materials (SBOM)|(`crates/kiri/src/daemon/api.rs:259-266`) |
| GET, POST|`/kiri/storage`|Read or start a move|`202` (`crates/kiri/src/daemon/api.rs:274-276`) |
| POST|`/kiri/storage/check`|Check a target|(`crates/kiri/src/daemon/api.rs:275`) |
| POST|`/kiri/storage/reset`|Start a reset|`202` (`crates/kiri/src/daemon/api.rs:277`) |
| POST|`/kiri/storage/reclaim`|Reclaim space|(`crates/kiri/src/daemon/api.rs:278`) |
| DELETE|`/kiri/storage/old`|Remove old data|(`crates/kiri/src/daemon/api.rs:279`) |
| GET, POST|`/kiri/builder`|Builder settings|(`crates/kiri/src/daemon/api.rs:280-281`) |
| GET|`/kiri/watch-roots`|Watched directories|(`crates/kiri/src/daemon/api.rs:282`) |
| POST|`/kiri/fs-events`|File events|`204` (`crates/kiri/src/daemon/api.rs:283`) |
| GET, POST|`/kiri/win-ports`|Windows ports|(`crates/kiri/src/daemon/api.rs:284-285`) |
| GET|`/kiri/volumes/sizes`|Cached volume sizes|cached 30 seconds (`crates/kiri/src/daemon/ops.rs:559-562`) |

## Response bodies a Compose client uses

These are the required fields. Extra optional fields are omitted.

| Route|Body |
|-------|------|
| `GET /version`|Object: `ApiVersion` string, `MinAPIVersion` string, `Version` string, `Os` string, `Arch` string, `KernelVersion` string, `Components` array. |
| `GET /info`|Object: `Containers`, `ContainersRunning`, `ContainersPaused`, `ContainersStopped`, `Images`, `NCPU`, `MemTotal` integers; `ServerVersion`, `OperatingSystem`, `OSType`, `Architecture`, `DockerRootDir`, `CgroupDriver`, `CgroupVersion`, `DefaultRuntime`, `SystemTime` strings; `Warnings` array of strings. |
| `GET /containers/json`|Array of objects: `Id` string, `Names` array of strings, `Image` string, `ImageID` string, `Command` string, `Created` integer, `State` string, `Status` string, `Ports` array, `Labels` object, `HostConfig` object, `NetworkSettings` object, `Mounts` array. |
| `GET /containers/{id}/json`|Object: `Id` string, `Created` string, `Path` string, `Args` array, `State` object, `Image` string, `Config` object, `HostConfig` object, `NetworkSettings` object, `Mounts` array. |
| `GET /images/json`|Array of objects: `Id` string, `RepoTags` array of strings, `RepoDigests` array, `Created` integer, `Size` integer, `SharedSize` integer, `VirtualSize` integer, `Labels` object. |
| `GET /images/{name}/json`|Object: `Id` string, `RepoTags` array, `RepoDigests` array, `Created` string, `Size` integer, `Architecture` string, `Os` string, `Config` object, `RootFS` object. |
| `GET /events`|Stream of objects: `Type` string, `Action` string, `Actor` object with `ID` string and `Attributes` object, `scope` string, `time` integer, `timeNano` integer. |
| `GET /system/df`|Object: `LayersSize` integer, `Images` array, `Containers` array, `Volumes` array, `BuildCache` array. |

## Chunked streams

A chunked stream uses three calls. `begin_stream` writes the status line, the fixed headers, `Content-Type`, and `Transfer-Encoding: chunked`. `chunk` writes the hexadecimal size, a carriage-return line feed, the bytes, and a second carriage-return line feed. `end` writes the zero chunk (`crates/kiri/src/daemon/http.rs:867-896`).

```rust
// crates/kiri/src/daemon/http.rs:872-875
pub fn begin_stream_with(w: &mut impl Write, status: u16, content_type: &str, extra: &str) -> io::Result<()> {
    head(w, status, &format!("Content-Type: {content_type}\r\nTransfer-Encoding: chunked\r\n{extra}"))?;
    w.flush()
}
```

`begin_stream` calls `head`, so every chunked response carries the fixed headers `Api-Version`, `Docker-Experimental`, `Ostype` and `Server` (`crates/kiri/src/daemon/http.rs:808-820`).

`logs` reads stored records, applies `tail`, then reads live records. A terminal container gets `application/vnd.docker.raw-stream`; a non-terminal gets `application/vnd.docker.multiplexed-stream` (`crates/kiri/src/daemon/api.rs:3927-3929`). `since` and `until` are Unix seconds with an optional fraction of up to nine digits, and `0` or empty means none (`crates/kiri/src/daemon/logfile.rs:602-618`). `tail` is a non-negative line count; `all`, empty, or any non-number means everything (`crates/kiri/src/daemon/logfile.rs:620-624`). Stored output comes first, then live output. The live feed is registered with the stored snapshot, so output is not lost or repeated at the join (`crates/kiri/src/daemon/api.rs:3956-3984`). `since` skips older records in both parts; `until` stops both (`crates/kiri/src/daemon/api.rs:3939`, `3954-3979`).

`stats` has a `stream` query that defaults to true, and a `one-shot` flag. With `stream` false it sends one sample when `one-shot` is set, or two samples 500 milliseconds apart when it is not (`crates/kiri/src/daemon/ops.rs:117-132`). With `stream` true it sends one sample at once, then one each second (`crates/kiri/src/daemon/ops.rs:133-144`). The body has `cpu_stats`, `precpu_stats`, `memory_stats` and the other Docker fields, but no CPU percentage; the client computes it from `cpu_stats.total_usage` and `system_cpu_usage` against the previous sample (`crates/kiri/src/daemon/ops.rs:77-113`).

`events` writes one JSON object and a newline per event (`crates/kiri/src/daemon/ops.rs:794`). `export`, `images/get` and `images/{name}/get` write tar bytes through `chunk`; `images/get` uses a 256 KiB buffer (`crates/kiri/src/daemon/api.rs:992-1005`). `push` and `pull` write newline JSON progress objects. `push` clones the socket behind a mutex, because the registry client calls back once per layer (`crates/kiri/src/daemon/api.rs:1406-1412`). `pull` joins clients that ask for the same image to one job; each follower reads the job's lines (`crates/kiri/src/daemon/api.rs:1453-1473`).

`wait` writes its headers first, then one chunk with `{"StatusCode":n,"Error":null}`, then the zero chunk (`crates/kiri/src/daemon/api.rs:3730-3739`). "Chunked JSON after headers" therefore means one ordinary chunk followed by the end marker.

## Hijacked streams

A hijacked stream leaves HTTP after the response headers. There are five paths: container `attach`, exec start, the macOS `/kiri/usb` attach, `/grpc` and `/session` (`crates/kiri/src/daemon/api.rs:3752`, `3874`, `crates/kiri/src/daemon/usb.rs:190`, `crates/kiri/src/daemon/grpc.rs:76`, `155`). `attach` and exec start use `upgrade_if_asked`; `/kiri/usb` uses `upgrade`; `/grpc` and `/session` use `upgrade_h2c`. `upgrade` always sends `101` with `Upgrade: tcp`; `upgrade_h2c` sends `101` with `Upgrade: h2c`, which is HTTP/2 cleartext (`crates/kiri/src/daemon/http.rs:900-910`).

`upgrade_if_asked` checks only that the `Upgrade` header is present, not its value (`crates/kiri/src/daemon/http.rs:919-925`). A client with any `Upgrade` header gets `101 UPGRADED` with `Content-Type: application/vnd.docker.raw-stream`, `Connection: Upgrade` and `Upgrade: tcp` (`crates/kiri/src/daemon/http.rs:900-903`). A client with no `Upgrade` header gets `200 OK` and the same content type, with no `Content-Length` and no `Transfer-Encoding`; the handler shuts the write side at the end, so the client reads until end of file (`crates/kiri/src/daemon/http.rs:923-924`, `3757`). Docker checks the header's presence the same way; a `101` to docker-java can end its read before the exit code is recorded (`crates/kiri/src/daemon/http.rs:912-918`).

Server to client output is framed when the container or exec is not a terminal. The frame header is eight bytes: the stream number in byte 0, three zero bytes, and the length in big-endian bytes 4 to 7 (`crates/kiri/src/daemon/http.rs:928-935`). The stream numbers are `Stdout = 1` and `Stderr = 2`; Kiri has no stdin stream variant (`crates/kiri-proto/src/lib.rs:734-738`).

```rust
// crates/kiri/src/daemon/http.rs:928-935
pub fn mux_frame(w: &mut impl Write, stream: u8, data: &[u8]) -> io::Result<()> {
    let mut header = [0u8; 8];
    header[0] = stream;
    header[4..].copy_from_slice(&(data.len() as u32).to_be_bytes());
    w.write_all(&header)?;
    w.write_all(data)?;
    w.flush()
}
```

A terminal gets raw bytes with no frames, because it merges both streams (`crates/kiri/src/daemon/api.rs:3802-3815`). Kiri writes no zero-length frame at the end; the stream ends when the handler shuts the write side. `attach` and exec start return `Next::Close` after that (`crates/kiri/src/daemon/api.rs:3757-3758`, `3879-3880`).

Kiri reads client stdin as raw bytes with no frame header and copies them to the process from a socket-cloning thread (`crates/kiri/src/daemon/api.rs:3763-3784`). End of file is the close signal: the thread calls `engine.close_stdin` (`crates/kiri/src/daemon/api.rs:3783`).

The exit code does not travel on the stream. For a container, the client calls `POST /containers/{id}/wait` after the stream ends. For an exec, it calls `GET /exec/{id}/json`; `ExitCode` is an optional integer that is set when the process exits, and a VM stop sets it to 255 (`crates/kiri/src/daemon/api.rs:3883-3901`, `crates/kiri/src/daemon/engine.rs:1186`, `1196-1202`).

```mermaid
sequenceDiagram
    participant C as Client
    participant H as HTTP layer
    participant E as Engine
    C->>H: attach request with Upgrade
    H->>E: engine.attach
    E-->>H: container id, tty flag, output channel
    H-->>C: 101 Upgrade or 200 raw stream
    C->>H: raw stdin bytes
    H->>E: engine.input
    E-->>H: stdout and stderr records
    H-->>C: raw bytes or eight byte frames
    H->>C: shutdown and close
    C->>H: new connection for wait or exec inspect
```

## Streamed request bodies

The server decides whether a body streams, using `streams_body` (`crates/kiri/src/daemon/api.rs:88-92`). For a streamed route the reader stops after the headers; the handler reads a `Body` (`crates/kiri/src/daemon/http.rs:560-650`).

```rust
// crates/kiri/src/daemon/api.rs:88-92
fn streams_body(method: &str, path: &str) -> bool {
    matches!((method, path), ("PUT", p) if p.starts_with("/containers/") && p.ends_with("/archive"))
        || matches!((method, path), ("POST", p) if p.starts_with("/kiri/containers/") && p.ends_with("/upper"))
        || (method == "POST" && matches!(path, "/images/load" | "/images/create" | "/build"))
}
```

| Case|State and result |
|------|------------------|
| No body, or `Content-Length: 0`|`Framing::None`, the parser's three-way enum: none, length or chunked; `Body` is done at once and `Streamed` is `Done`. |
| `Content-Length: n`|Reads exactly `n` bytes; a short body is `UnexpectedEof`. |
| Chunked|Reads chunk lengths and trailers; a zero chunk ends the body. |
| Streaming route with no body|`Streamed::Done` at header time. |
| Handler stops mid-body, `Started`|the `finish_body` check returns false and the connection closes. |
| Handler leaves the body `Unread`|`finish_body` reads and drops up to `MAX_UNREAD`, then reads one more byte; end of file reuses the connection, anything else closes it. |
| Body over `MAX_BODY`, `TooLarge`|`finish_body` returns false and the connection closes. |
| `Unread` with an unsent `100 Continue`|`finish_body` returns false, because the client waits before sending. |

A `100 Continue` is sent when the handler first reads, so an early refusal can answer without asking for a multi-gigabyte upload (`crates/kiri/src/daemon/http.rs:252-258`, `603-611`). The `Body` records progress in `Streamed`; a handler that stops with `Started` makes the connection unsafe to reuse (`crates/kiri/src/daemon/http.rs:506-516`).

```mermaid
flowchart TD
    A[request arrives] --> B{route streams its body}
    B -->|yes| C[leave body for Body reader]
    B -->|no| D{body over 8 MiB}
    D -->|yes| E[413 and close]
    D -->|no| F[read into memory]
    C --> H[route method and path]
    F --> H
    H --> I[handler]
```

A tar upload opens the guest copy session before it reads the body, so a missing container gets `404` with no `100 Continue`. It reads six bytes to detect compression. Plain tar, GNU zip (gzip) and Zstandard (zstd) are accepted; bzip2 and xz are refused (`crates/kiri/src/daemon/api.rs:4161-4169`, `4237-4245`). It then sends length-prefixed chunks to the guest, using the guest protocol in [06-guest-wire-protocol.md](06-guest-wire-protocol.md) rather than HTTP chunking, and waits for `CopyDone` or an error (`crates/kiri/src/daemon/api.rs:4261-4299`).

`image_load` uses the same six-byte probe and the image archive reader in `kiri_image` (`crates/kiri/src/daemon/api.rs:823-861`). `POST /build` reads the same `Body` type in the builder. A non-streamed body over `MAX_BODY`, for `Content-Length` or chunked, is marked too large, answered `413`, and never routed (`crates/kiri/src/daemon/api.rs:36-39`, `crates/kiri/src/daemon/http.rs:248-250`, `280-282`, `469-474`).

## The Docker error model

An error is JSON with one key, `message` (`crates/kiri/src/daemon/http.rs:849-852`). `status_of` maps the engine's `Error` to a status (`crates/kiri/src/daemon/api.rs:122-131`).

```rust
// crates/kiri/src/daemon/api.rs:122-131
fn status_of(e: Error) -> (u16, String) {
    match e {
        Error::NotFound(m) => (404, m),
        Error::Conflict(m) => (409, m),
        Error::BadRequest(m) => (400, m),
        Error::Unauthorized(m) => (401, m),
        Error::Forbidden(m) => (403, m),
        Error::Io(e) => (500, e.to_string()),
    }
}
```

The match covers all six `engine::Error` variants with no wildcard. A success with no value sends `204` or the named status: `201` for create or tag, `200` for connect (`crates/kiri/src/daemon/api.rs:99-109`).

An unimplemented route gets `404 Not Found` and a message naming the method and path. This is deliberate: Docker has hundreds of routes and Kiri serves a subset. A `404` keeps the connection open; a `500` would claim a server fault; a false success would be worse (`crates/kiri/src/daemon/api.rs:417-419`). An image probe is a normal question, so that `404` is logged at debug level (`crates/kiri/src/daemon/http.rs:782-801`).

`error_closing` adds `Connection: close` for a response that ends the connection (`crates/kiri/src/daemon/http.rs:861-864`). Every response from `head` carries `Api-Version: 1.47`, `Docker-Experimental: false`, `Ostype: linux` and `Server: Kiri/{version} (linux)` (`crates/kiri/src/daemon/http.rs:808-820`). `Ostype` keeps Docker's lower-case `s`.

## Filters

The `filters` value is a JSON object. Each key's value may be an array, as in `{"label":["a=b"]}`, the old object form, as in `{"label":{"a=b":true}}`, or a single string (`crates/kiri/src/daemon/filters.rs:18-35`). An empty value means no filters. Values under one key are ORed; different keys are ANDed (`crates/kiri/src/daemon/filters.rs:49-52`). A list refuses an unknown key (`crates/kiri/src/daemon/filters.rs:37-43`).

| List or operation|Accepted keys |
|-------------------|---------------|
| Containers|`id`, `name`, `label`, `label!`, `status`, `ancestor`, `network`, `exited`, `volume`, `health` (`crates/kiri/src/daemon/api.rs:3361`) |
| Images|`reference`, `dangling`, `label`, `label!`, `before`, `since`, `until` (`crates/kiri/src/daemon/api.rs:624`) |
| Networks|`name`, `id`, `driver`, `label`, `label!`, `scope`, `type`, `dangling` (`crates/kiri/src/daemon/api.rs:3657`) |
| Volumes|`name`, `label`, `label!`, `dangling`, `driver` (`crates/kiri/src/daemon/api.rs:2450`) |
| Container prune|`until`, `label`, `label!` (`crates/kiri/src/daemon/ops.rs:381`) |
| Image prune|`dangling`, `until`, `label`, `label!` (`crates/kiri/src/daemon/ops.rs:406`) |
| Network prune|`label`, `label!`, `until` (`crates/kiri/src/daemon/api.rs:3701`) |
| Volume prune|`label`, `label!`, `all` (`crates/kiri/src/daemon/api.rs:2424`) |
| Events|`type`, `event`, `container`, `image`, `network`, `volume`, `label`, `label!`, `daemon`, `scope` (`crates/kiri/src/daemon/ops.rs:782`) |
| Image search|`is-official`, `is-automated`, `stars` (`crates/kiri/src/daemon/ops.rs:686`) |

`label` takes `key` or `key=value` and must match; `label!` uses the same grammar and must not match (`crates/kiri/src/daemon/filters.rs:54-62`). `status` compares the state word: `paused` when paused, otherwise `created`, `running` or `exited` (`crates/kiri/src/daemon/api.rs:3393`, `3570-3572`). `health` compares `starting`, `healthy`, `unhealthy`, or `none` (`crates/kiri/src/daemon/api.rs:3401`, `crates/kiri/src/daemon/health.rs:159-166`). `ancestor` takes an image name or a full or short image ID and resolves it to the image's configuration digest, its `Id` (`crates/kiri/src/daemon/engine.rs:6596-6603`). `network` matches a network name or an ID prefix on the container's primary network or an extra network (`crates/kiri/src/daemon/api.rs:3396-3399`). `volume` matches a named or anonymous volume, or a mount destination or source (`crates/kiri/src/daemon/api.rs:3400`). `exited` matches the numeric exit code (`crates/kiri/src/daemon/api.rs:3394`).

On the image list, `before` and `since` take image names, not times: an unknown name is an error. `until` takes a time in Docker's forms: a Go duration, an RFC 3339 date or time, or Unix seconds (`crates/kiri/src/daemon/api.rs:637-652`, `crates/kiri/src/daemon/time.rs:44-79`).

The `name` filter is a regular expression, not a prefix. Docker sends patterns such as `^[/]?node$` from k3d, `^kind$` from kind, and `^name$` from Compose and Testcontainers. Kiri compiles each value once per request with `regex-lite`, which provides RE2 syntax like Go's `regexp` without the large Unicode tables (`crates/kiri/src/daemon/filters.rs:5`, `32-33`, `crates/kiri/Cargo.toml:25-26`). A pattern matches exactly first, then as an unanchored expression; an invalid expression matches only exactly, as in Docker (`crates/kiri/src/daemon/filters.rs:91-108`). The name is tried both with and without its leading slash, because Docker's container names carry one (`crates/kiri/src/daemon/filters.rs:68-75`).

```rust
// crates/kiri/src/daemon/filters.rs:68-75
pub fn name(&self, name: &str) -> bool {
    if self.names.is_empty() {
        return true;
    }
    let bare = name.trim_start_matches('/');
    let slashed = format!("/{bare}");
    self.names.iter().any(|p| p.matches(bare) || p.matches(&slashed))
}
```

The network `id` filter uses the same pattern type; the container `id` filter is a plain prefix (`crates/kiri/src/daemon/filters.rs:77-83`, `crates/kiri/src/daemon/api.rs:3390`).

## The event stream

`GET /events` writes one JSON object per line with `Type`, `Action`, `Actor` (`ID` and `Attributes`), `scope` set to `local`, `time` in seconds and `timeNano` in nanoseconds (`crates/kiri/src/daemon/engine.rs:4503-4513`). Container events also carry the old `status`, `id` and `from` fields (`crates/kiri/src/daemon/engine.rs:4514-4519`).

The engine keeps the last 512 events and one sender per subscriber (`crates/kiri/src/daemon/engine.rs:1814`, `1820-1821`). `subscribe` returns the kept events and a receiver over a Rust channel that holds 256 events (`crates/kiri/src/daemon/engine.rs:1816`, `4529-4534`). The handler writes kept events inside `since` and `until`, then waits for live events in half-second steps, checking for a disconnected client each time (`crates/kiri/src/daemon/ops.rs:789-817`, `742-754`). A client that leaves disconnects its receiver; the next emit drops the sender. A full queue loses new events but stays subscribed (`crates/kiri/src/daemon/engine.rs:4525`).

The engine emits container events for `create`, `start`, `die`, `destroy`, `stop`, `kill`, `pause`, `unpause`, `rename`, `update`, `commit`, `exec_create`, `exec_start`, `exec_die` and `health_status`. It emits image events for `pull`, `tag`, `untag`, `delete`, `load` and `import`. It emits volume events for `create` and `destroy`, and network events for `connect` and `disconnect` (`crates/kiri/src/daemon/engine.rs:4537-4570`). Event filters match `type`, `event`, `container`, `image`, `network`, `volume`, `label`, `label!`, `daemon` and `scope`; `daemon` and `scope` are accepted but not applied (`crates/kiri/src/daemon/ops.rs:727-740`, `782`).

## BuildKit

`POST /grpc` and `POST /session` are not Docker REST routes. They carry BuildKit's gRPC (Remote Procedure Call) over HTTP/2 cleartext, called h2c. buildx probes `/grpc` directly. The server answers `101 Switching Protocols` with `Upgrade: h2c` and then speaks minimal HTTP/2 framing (`crates/kiri/src/daemon/http.rs:905-910`, `crates/kiri/src/daemon/grpc.rs:1-10`). The framing and the `Solve` stream are in [13-builds-and-buildkit.md](13-builds-and-buildkit.md).

## Aha: the HTTP layer is hand-written on purpose

**Aha:** Kiri writes the HTTP layer itself instead of using a web framework. That choice explains both the strength and the cost of this file.

The strength is exact control. Docker clients depend on behaviours a framework hides. The server must keep a connection alive unless `Connection: close` says otherwise, close after a `204` when the client asked for close and reads until the stream ends, send `101` only to a client that sent any `Upgrade` header, and send `200` to one that sent none, as docker-java does. It must leave a streamed body unread and read it out later, up to 256 KiB, before the next request. It must clear `SO_RCVTIMEO` on the exact socket that a taken-over stdin thread clones. The module comment states the rule: "Just enough HTTP/1.1 for Docker clients" (`crates/kiri/src/daemon/http.rs:1-4`). A framework hides the socket; Kiri needs it, with its reader, write half and timing.

The cost is maintenance. The file is 1,644 lines with tests. It owns request parsing, header validation, body framing, chunk decoding, trailers, `Expect: 100-continue`, absolute-form targets, keep-alive, linger close and three response modes: fixed body, chunked stream and upgrade. It must match RFC 9110 and RFC 9112 for many client libraries, not only the CLI. Tests cover the client failures behind them. Every new client bug becomes a test here. That is the trade: no framework and exact behaviour, at the cost of code Kiri must keep correct.

## Source map

| Path|Responsibility |
|------|----------------|
| `crates/kiri/src/daemon/http.rs`|Parse, framing, responses, upgrade, frames, close |
| `crates/kiri/src/daemon/api.rs`|Loop, routes, most handlers |
| `crates/kiri/src/daemon/ops.rs`|Events, stats, prune, commit, export, search |
| `crates/kiri/src/daemon/filters.rs`|Filter parse, patterns, labels |
| `crates/kiri/src/daemon/names.rs`|Generated names like `bold_turing`, an adjective and a scientist name |
| `crates/kiri/src/daemon/grpc.rs`|BuildKit `/grpc` and `/session` |
| `crates/kiri/src/daemon/mod.rs`|Accept loop, caps, Caller |
| `crates/kiri/src/daemon/engine.rs`|Event store, containers, execs, exits |

## What to read next

- [01-architecture.md](01-architecture.md) places this layer in the system.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md) covers the daemon lifecycle.
- [05-engine-container-model.md](05-engine-container-model.md) covers the container model.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) covers the guest protocol.
- [11-images-and-registries.md](11-images-and-registries.md) covers pull, push, load, save and the image store.
- [13-builds-and-buildkit.md](13-builds-and-buildkit.md) covers `/build`, `/grpc` and `/session`.
- [19-build-test-release.md](19-build-test-release.md) covers the tests for these client behaviours.
- [README.md](README.md) returns to the index.
