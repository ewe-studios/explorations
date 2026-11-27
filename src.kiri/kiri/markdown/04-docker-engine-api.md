---
title: Docker Engine API
---

# Docker Engine API

Kiri does not link to Docker's Go code. It speaks a hand-written subset of Hypertext Transfer Protocol version 1.1 (HTTP/1.1) on a Unix socket. It reads the Docker Engine Application Programming Interface (API) version 1.47 and routes each request to an engine that runs in the same process. The `docker` Command Line Interface (CLI), Compose and buildx send the same bytes they send to dockerd. Kiri answers them without a web framework, without a reverse proxy and without a second daemon. This document explains the server, the version rule, the route table, streaming, body handling, errors, filters, events, and the BuildKit endpoints. It closes with the design trade: the HTTP server is code Kiri owns.

Several names recur. Kiri is this container runtime, written in Rust. The engine is the `Engine` value inside the daemon; it holds containers, images, networks and volumes. The daemon is the `kiri` process that owns the socket. The guest is the Linux agent that runs the containers. `dockerd` is Docker's daemon, which Kiri replaces. The `docker` CLI, Docker Compose and buildx are clients; BuildKit is Docker's build engine. Kiri's window is the desktop application that calls the private routes.

## The HTTP server is a loop and a thread

The server reads one request, answers it, and decides whether to keep the connection. Each accepted connection gets one thread. `serve` takes the socket and loops (`crates/kiri/src/daemon/api.rs:24`). The accept side starts the thread and names it `kiri-api` (`crates/kiri/src/daemon/mod.rs:647`). Host connections are capped at 512 and container connections at 128, so a container that mounts the socket cannot starve the window's own clients (`crates/kiri/src/daemon/mod.rs:483-488`).

Two request headers adjust side effects. `X-Kiri-Op` ties the engine's log lines for one window action to one operation. `X-Kiri-Background` marks the window's periodic checks, so they do not count as use and the virtual machine (VM) can still sleep (`crates/kiri/src/daemon/api.rs:40-48`).

```rust
// crates/kiri/src/daemon/http.rs:1-4
//! Just enough HTTP/1.1 for Docker clients: keep-alive, Content-Length and
//! chunked bodies, streamed (chunked) responses and connection upgrades for
//! `attach`. Docker clients keep a few connections open, so the server runs
//! one thread per connection and never parses more than it needs.
```

The request type keeps the method, decoded path, optional `/v1.xx` prefix, query pairs, headers in wire order, and buffered body. Three fields track side state: the HTTP/1.0 flag, an owed `100 Continue`, and streamed-body progress (`crates/kiri/src/daemon/http.rs:46-65`).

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

`read_request_with_timeout` bounds the request head with a socket read timeout, then clears it when the head is complete (`crates/kiri/src/daemon/http.rs:155-166`). Its last argument is the predicate that says whether a body streams; `streams_body` supplies it later. The kernel applies the Socket Receive Timeout option (`SO_RCVTIMEO`) to the socket, so the clear also affects cloned handles that a connection which `attach` or `exec` later takes over reads (`crates/kiri/src/daemon/http.rs:148-154`). Long streams and uploads therefore never time out.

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

The idle timeout is 300 seconds (`crates/kiri/src/daemon/http.rs:146`). It covers an idle keep-alive connection and a client that starts a header and stops. It is cleared before the body, so a slow upload is allowed.

### Every limit and its reason

| Constant|Value|Reason |
|----------|-------|--------|
| `MAX_BODY`|8 Mebibyte (MiB)|Largest body read into memory; archives and image loads stream instead. `crates/kiri/src/daemon/http.rs:20` |
| `INITIAL_BODY_CAP`|64 Kibibyte (KiB)|Upfront reservation; a large `Content-Length` must not pre-allocate 8 MiB before bytes arrive. `crates/kiri/src/daemon/http.rs:23` |
| `MAX_HEAD`|64 KiB|Request line and headers; an endless header must not grow memory. `crates/kiri/src/daemon/http.rs:26` |
| `MAX_CHUNK_LINE`|1 KiB|One chunk-size line; an extension is a semicolon suffix. `crates/kiri/src/daemon/http.rs:28` |
| `MAX_TRAILERS`|8 KiB|Total trailer bytes after the body, including the final blank line. `crates/kiri/src/daemon/http.rs:32` |
| `MAX_TRAILER_LINES`|128|Trailer header line count. `crates/kiri/src/daemon/http.rs:34` |
| `MAX_UNREAD`|256 KiB|Streamed body read out to reuse the connection; past this it closes. `crates/kiri/src/daemon/http.rs:38` |
| `LINGER_TIME`|1 second|How long a closing connection reads and drops leftover client bytes. `crates/kiri/src/daemon/http.rs:43` |
| `LINGER_BYTES`|16 MiB|Byte cap for the same linger read. `crates/kiri/src/daemon/http.rs:44` |
| `HEADER_TIMEOUT`|300 seconds|Idle or slow request-head wait. `crates/kiri/src/daemon/http.rs:146` |

The parser is strict. It rejects obsolete line folding (a header split over lines), bad field names, control characters, conflicting `Content-Length` values, and ambiguous transfer coding (more than one body framing) (`crates/kiri/src/daemon/http.rs:314-357`). A malformed request gets `400 Bad Request` and closes (`crates/kiri/src/daemon/http.rs:478-483`).

The body framing rule follows Request for Comments (RFC) 9112. A body is either absent, `Content-Length`, or chunked. A buffered body over `MAX_BODY` is not read and is not routed. The server answers `413 Request Entity Too Large` and closes (`crates/kiri/src/daemon/http.rs:469-474`).

Clients do not always use the common form. docker-modem can send an absolute-form request target such as `GET http://127.0.0.1:2376/containers/json HTTP/1.1` over a Unix socket (`crates/kiri/src/daemon/http.rs:652-679`). The parser accepts the `http` and `https` schemes, validates the authority and port, and reduces the target to a path and query. It decodes the path once, so `%2F` in an image name becomes the `/` the router needs (`crates/kiri/src/daemon/http.rs:200-206`). It decodes query values too, where `+` means a space (`crates/kiri/src/daemon/http.rs:712-723`).

### Keep-alive and connection close

A connection stays open by default. It closes on three conditions: the client asks with `Connection: close`, the client speaks HTTP/1.0 without `Connection: keep-alive`, or the handler left part of a streamed body that cannot be read out, which means read and dropped (`crates/kiri/src/daemon/api.rs:53-70`). A handler returns `Next::KeepAlive` or `Next::Close` to state its wish.

```rust
// crates/kiri/src/daemon/http.rs:110-113
pub fn wants_close(&self) -> bool {
    let has = |token: &str| self.header("Connection").is_some_and(|v| v.split(',').any(|t| t.trim().eq_ignore_ascii_case(token)));
    has("close") || (self.http10 && !has("keep-alive"))
}
```

The close shuts the write side first, so the client sees the end. Then it reads and drops what the client still sends, up to `LINGER_BYTES` and `LINGER_TIME` (`crates/kiri/src/daemon/http.rs:540-557`). This prevents a Linux reset, which happens when a socket closes with unread data.

The server adds `Connection: close` when it will close after the response, unless the response names its own `Connection` (`crates/kiri/src/daemon/http.rs:812-813`). `serving` copies the request's `wants_close` result into the thread-local `CLOSING` flag, and `head` reads it (`crates/kiri/src/daemon/http.rs:776-780`). Without this header, docker-java and Testcontainers reused a closed socket, and `start` failed with "Broken pipe" (`crates/kiri/src/daemon/http.rs:854-859`).

The server chooses buffering or streaming from the method and path before routing, so a large archive stays out of memory.

```mermaid
flowchart TD
    A[accept on unix socket] --> B[start one thread]
    B --> C[read request head with timeout]
    C --> D{body streams for this route}
    D -->|yes| E[leave body unread]
    D -->|no| F[read body up to 8 MiB]
    E --> G[route method and path]
    F --> G
    G --> H[handler writes response]
    H --> I{reuse connection}
    I -->|yes| C
    I -->|no| J[close connection]
```

## Version negotiation

`API_VERSION` is `"1.47"` and `MIN_API_VERSION` is `(1, 24)` (`crates/kiri/src/daemon/http.rs:11-16`). The reported engine version is `"27.5.1"`, the Docker release Kiri reports for API 1.47 (`crates/kiri/src/daemon/api.rs:489-494`). This matters because clients gate on a Docker version and would read Kiri's own version as an ancient engine.

The route function checks the prefix before any other work. A request that names a version older than 1.24 gets a `400` with an exact message (`crates/kiri/src/daemon/api.rs:148-152`).

```rust
// crates/kiri/src/daemon/api.rs:148-152
if req.api_version.is_some_and(|v| v < http::MIN_API_VERSION) {
    let (major, minor) = req.api_version.unwrap_or_default();
    let (min_major, min_minor) = http::MIN_API_VERSION;
    return reply(w, Err(Error::BadRequest(format!("client version {major}.{minor} is too old. Minimum supported API version is {min_major}.{min_minor}, please upgrade your client to a newer version"))), 200);
}
```

`reply` takes the success status as its third argument. The `200` shown applies only when the result is `Ok`; `Error::BadRequest` maps to `400` through `status_of` (`crates/kiri/src/daemon/api.rs:99-131`).

A version newer than 1.47 is served. `strip_version` removes any `/vX.Y` prefix during the read, so `req.path` is already unversioned; the prefix survives only in `req.api_version` (`crates/kiri/src/daemon/http.rs:697-704`). No later code compares that prefix to `API_VERSION`. A client built against a newer Docker that does not negotiate works today, and refusing it would gain nothing (`crates/kiri/src/daemon/http.rs:12-15`). An older prefix inside the served range changes one shape: before API 1.43 an untagged image reports the old `<none>` tag, which Docker used before it reported empty lists (`crates/kiri/src/daemon/api.rs:676-681`).

## The route table

Routing is a match on method and decoded path. Kiri's API function first calls the operations module, then matches its own routes, then tries prefix families for images, containers, volumes, networks and exec. A request that matches nothing gets a `404` with a message (`crates/kiri/src/daemon/api.rs:417-419`). The path is percent-decoded once during the read, so a repository slash encoded as `%2F` reaches the router as `/` (`crates/kiri/src/daemon/http.rs:200-206`). Most answers are JavaScript Object Notation (JSON). Two routes, `POST /grpc` and `POST /session`, carry BuildKit's gRPC, a Remote Procedure Call (RPC) protocol over HTTP/2.

The Operation column says what the route does. The Handler column names the function that runs, or says "inline" when the code is in `route`. A Notes cell with only a source path gives that row's source.

The `/_ping` answer is a compatibility switch, not only a health check. The `Builder-Version: 1` header keeps classic clients, older Compose and software development kits (SDKs) without buildx on `POST /build`. buildx probes `POST /grpc` directly and uses the `docker` driver instead (`crates/kiri/src/daemon/api.rs:173-175`). A HEAD request gets the same headers and no body (`crates/kiri/src/daemon/api.rs:176`).

| Method|Path|Operation|Handler|Notes |
|--------|------|-----------|---------|-------|
| GET, HEAD|`/_ping`|Liveness probe|inline `route`|`200`, body `OK` on GET, `Builder-Version: 1` (`crates/kiri/src/daemon/api.rs:172-178`) |
| GET|`/version`|Version report|`version`|`ApiVersion` 1.47, `MinAPIVersion` 1.24 (`crates/kiri/src/daemon/api.rs:496-514`) |
| GET|`/info`|Engine information|`info`|Container and image counts, memory, Kiri fields (`crates/kiri/src/daemon/api.rs:516-567`) |
| POST|`/auth`|Registry login check|`auth`|`200` with `Login Succeeded` (`crates/kiri/src/daemon/api.rs:1384-1394`) |
| GET|`/events`|Event stream|`ops::events`|Newline JSON, chunked (`crates/kiri/src/daemon/ops.rs:781`) |
| GET|`/system/df`|Disk usage|`ops::system_df`|Guest-measured layer, container and volume sizes (`crates/kiri/src/daemon/ops.rs:475`) |
| GET|`/containers/json`|List containers|`list`|Filters: id, name, label, label!, status, ancestor, network, exited, volume, health (`crates/kiri/src/daemon/api.rs:3360-3441`) |
| POST|`/containers/create`|Create container|`create_by` or `builder::create_for_buildx`|`201`; buildx create is diverted (`crates/kiri/src/daemon/api.rs:294-299`) |
| POST|`/containers/prune`|Prune stopped containers|`ops::container_prune`|Filters: until, label, label! (`crates/kiri/src/daemon/ops.rs:380-398`) |
| GET|`/containers/{id}/json`|Inspect container|`container_inspect`|(`crates/kiri/src/daemon/api.rs:3303-3336`) |
| DELETE|`/containers/{id}`|Remove container|`engine.remove`|`204`; `force` and `v` flags (`crates/kiri/src/daemon/api.rs:389`) |
| POST|`/containers/{id}/start`|Start container|inline, `engine.start`|`304 Not Modified` if already running, `409 Conflict` if paused (`crates/kiri/src/daemon/api.rs:339-353`) |
| POST|`/containers/{id}/stop`|Stop container|`engine.stop`|`304 Not Modified` when nothing stopped (`crates/kiri/src/daemon/api.rs:354-365`) |
| POST|`/containers/{id}/restart`|Restart container|inline|Stops, waits for the exit record, then starts (`crates/kiri/src/daemon/api.rs:366-374`) |
| POST|`/containers/{id}/kill`|Send signal|`engine.kill`|`signal` query, default `KILL` (`crates/kiri/src/daemon/api.rs:375-378`) |
| POST|`/containers/{id}/pause`|Pause|`engine.pause`|`204` (`crates/kiri/src/daemon/ops.rs:41`) |
| POST|`/containers/{id}/unpause`|Unpause|`engine.pause`|`204` (`crates/kiri/src/daemon/ops.rs:42`) |
| POST|`/containers/{id}/rename`|Rename|`engine.rename`|`name` query (`crates/kiri/src/daemon/ops.rs:43`) |
| POST|`/containers/{id}/update`|Update limits|`ops::update`|`200` with `{"Warnings": []}` (`crates/kiri/src/daemon/ops.rs:153-165`) |
| GET|`/containers/{id}/top`|Process list|`ops::top`|`ps_args` query (`crates/kiri/src/daemon/ops.rs:147-151`) |
| GET|`/containers/{id}/logs`|Container logs|`logs`|Chunked; raw or multiplexed by terminal mode (`crates/kiri/src/daemon/api.rs:3903-3987`) |
| GET|`/containers/{id}/stats`|Resource statistics|`ops::stats`|One JSON sample per second when streaming (`crates/kiri/src/daemon/ops.rs:116-145`) |
| GET|`/containers/{id}/changes`|Filesystem diff|`ops::changes`|Kind 0 changed, 1 added, 2 deleted (`crates/kiri/src/daemon/ops.rs:180-198`) |
| GET|`/containers/{id}/export`|Export root filesystem|`ops::export`|`application/x-tar`, chunked (`crates/kiri/src/daemon/ops.rs:200-212`) |
| HEAD, GET|`/containers/{id}/archive`|Copy out or stat|`archive_get`|`X-Docker-Container-Path-Stat` header on HEAD, tar on GET (`crates/kiri/src/daemon/api.rs:4104-4146`) |
| PUT|`/containers/{id}/archive`|Copy in|`archive_put`|Streamed tar upload (`crates/kiri/src/daemon/api.rs:4247-4318`) |
| POST|`/containers/{id}/attach`|Attach streams|`attach`|Upgrade to raw stream, or `200` (`crates/kiri/src/daemon/api.rs:3743-3759`) |
| POST|`/containers/{id}/wait`|Wait for exit|`wait`|Chunked JSON after headers (`crates/kiri/src/daemon/api.rs:3722-3741`) |
| POST|`/containers/{id}/resize`|Resize terminal|`resize`|`h` and `w` query (`crates/kiri/src/daemon/api.rs:3820-3827`) |
| POST|`/containers/{id}/exec`|Create exec|`exec_create`|`201` with `Id` (`crates/kiri/src/daemon/api.rs:3829-3851`) |
| POST|`/exec/{id}/start`|Start exec|`exec_start`|Detach or hijack (`crates/kiri/src/daemon/api.rs:3853-3881`) |
| POST|`/exec/{id}/resize`|Resize exec terminal|`resize`|(`crates/kiri/src/daemon/api.rs:412`) |
| GET|`/exec/{id}/json`|Inspect exec|`exec_inspect`|Exit code, process identifier (PID), process config (`crates/kiri/src/daemon/api.rs:3883-3901`) |
| POST|`/commit`|Commit container|`ops::commit`|`201` with image `Id` (`crates/kiri/src/daemon/ops.rs:268-355`) |
| GET|`/images/json`|List images|`images`|Filters: reference, dangling, label, label!, before, since, until (`crates/kiri/src/daemon/api.rs:623-699`) |
| POST|`/images/create`|Pull or import|`pull` or `image_import`|`fromSrc` present selects import (`crates/kiri/src/daemon/api.rs:287-288`) |
| POST|`/images/load`|Load image archive|`image_load`|Streamed, plain, GNU zip (gzip) or Zstandard (zstd) (`crates/kiri/src/daemon/api.rs:823-862`) |
| GET|`/images/get`|Save images|`image_save`|`names` repeated query, tar (`crates/kiri/src/daemon/api.rs:290-293`) |
| GET|`/images/search`|Search a registry|`ops::search`|`term`, `limit`, default 25 (`crates/kiri/src/daemon/ops.rs:682-704`) |
| POST|`/images/prune`|Prune images|`ops::image_prune`|Filters: dangling, until, label (`crates/kiri/src/daemon/ops.rs:400-441`) |
| GET|`/images/{name}/json`|Inspect image|`image_inspect`|(`crates/kiri/src/daemon/api.rs:713-744`) |
| GET|`/images/{name}/history`|Image history|`ops::history`|Newest first (`crates/kiri/src/daemon/ops.rs:653-680`) |
| POST|`/images/{name}/push`|Push image|`push`|Newline JSON progress (`crates/kiri/src/daemon/api.rs:1397-1432`) |
| POST|`/images/{name}/tag`|Tag image|`image_tag`|`201`; `repo` and `tag` query (`crates/kiri/src/daemon/api.rs:775-788`) |
| GET|`/images/{name}/get`|Save one image|`image_save`|(`crates/kiri/src/daemon/api.rs:319-322`) |
| DELETE|`/images/{name}`|Remove image|`image_remove`|`force` flag, `200` (`crates/kiri/src/daemon/api.rs:746-772`) |
| GET|`/distribution/{name}/json`|Registry manifest check|`distribution`|Registry answer without a pull (`crates/kiri/src/daemon/api.rs:1373-1380`) |
| POST|`/build`|Build image|`builder::build`|Streamed request and response (`crates/kiri/src/daemon/api.rs:268`) |
| POST|`/build/cancel`|Cancel a build|`builder::cancel`|(`crates/kiri/src/daemon/api.rs:269`) |
| POST|`/build/prune`|Prune build cache|`builder::prune`|(`crates/kiri/src/daemon/api.rs:270`) |
| POST|`/grpc`|BuildKit gRPC|`grpc::grpc`|HTTP/2 cleartext upgrade (`crates/kiri/src/daemon/api.rs:271`) |
| POST|`/session`|BuildKit session|`grpc::session`|HTTP/2 cleartext upgrade (`crates/kiri/src/daemon/api.rs:272`) |
| GET|`/networks`|List networks|`networks`|(`crates/kiri/src/daemon/api.rs:3659-3663`) |
| POST|`/networks/create`|Create network|`network_create`|`201`; bridge only (`crates/kiri/src/daemon/api.rs:3670-3691`) |
| POST|`/networks/prune`|Prune networks|`network_prune`|(`crates/kiri/src/daemon/api.rs:3693-3720`) |
| GET|`/networks/{id}`|Inspect network|`network_inspect`|(`crates/kiri/src/daemon/api.rs:3665-3668`) |
| DELETE|`/networks/{id}`|Remove network|`network_remove`|`204` (`crates/kiri/src/daemon/api.rs:404`) |
| POST|`/networks/{id}/connect`|Connect container|`ops::connect`|(`crates/kiri/src/daemon/ops.rs:706-713`) |
| POST|`/networks/{id}/disconnect`|Disconnect container|`ops::disconnect`|(`crates/kiri/src/daemon/ops.rs:715-719`) |
| GET|`/volumes`|List volumes|`volumes`|(`crates/kiri/src/daemon/api.rs:2449-2463`) |
| POST|`/volumes/create`|Create volume|`volume_create`|`201` (`crates/kiri/src/daemon/api.rs:2401-2414`) |
| POST|`/volumes/prune`|Prune volumes|`volume_prune`|`all` filter (`crates/kiri/src/daemon/api.rs:2418-2447`) |
| GET|`/volumes/{name}`|Inspect volume|`volume_get`|(`crates/kiri/src/daemon/api.rs:395`) |
| DELETE|`/volumes/{name}`|Remove volume|`volume_remove`|`204` (`crates/kiri/src/daemon/api.rs:396`) |
| any|anything else|Not implemented|fallback|`404` with a message (`crates/kiri/src/daemon/api.rs:417-419`) |

### Private Kiri routes

These routes are not Docker's. They serve Kiri's window, the `kiri` command and platform helpers, including Universal Serial Bus (USB) passthrough and Windows Subsystem for Linux (WSL) integration. A connection from a container may call only GET, HEAD and `POST /kiri/wake` (`crates/kiri/src/daemon/api.rs:139-145`).

| Method|Path|Operation|Notes |
|--------|------|-----------|-------|
| POST|`/kiri/wake`|Clear stopped and start the VM|`204` (`crates/kiri/src/daemon/api.rs:183-186`) |
| POST|`/kiri/stop`|Stop all and stay off|`204` (`crates/kiri/src/daemon/api.rs:188`) |
| POST|`/kiri/sleep`|Sleep the VM now|`204` (`crates/kiri/src/daemon/api.rs:189`) |
| GET, POST|`/kiri/proxy`|Read or set the proxy|(`crates/kiri/src/daemon/api.rs:190-191`) |
| PUT|`/kiri/proxy/system`|Set the host proxy|(`crates/kiri/src/daemon/api.rs:192`) |
| PUT|`/kiri/roots/host`|Set Windows roots|Linux only (`crates/kiri/src/daemon/api.rs:194-195`) |
| GET, POST|`/kiri/registries`|Read or set registry settings|(`crates/kiri/src/daemon/api.rs:197-198`) |
| GET, POST|`/kiri/resources`|Read or set memory and central processing unit (CPU)|(`crates/kiri/src/daemon/api.rs:199`, `220`) |
| GET, POST, DELETE|`/kiri/domains`|Read, set or reset domain ports|(`crates/kiri/src/daemon/api.rs:201-204`) |
| GET, POST|`/kiri/wsl`|Read or set WSL integration|(`crates/kiri/src/daemon/api.rs:206-207`) |
| POST, GET|`/kiri/usb`|Attach or list USB|macOS (`crates/kiri/src/daemon/api.rs:209-212`) |
| DELETE|`/kiri/usb/{id}`|Detach USB|macOS (`crates/kiri/src/daemon/api.rs:216-219`) |
| GET|`/kiri/usb/nodes`|Host USB device nodes|Linux and WSL (`crates/kiri/src/daemon/api.rs:214-215`) |
| POST|`/kiri/containers/{id}/ports`|Set published ports|`204` (`crates/kiri/src/daemon/api.rs:221-224`) |
| GET|`/kiri/containers/{id}/listening`|Listening Transmission Control Protocol (TCP) ports|(`crates/kiri/src/daemon/api.rs:228-231`) |
| POST|`/kiri/k8s/forward`|Forward a loopback port to a Kubernetes service|(`crates/kiri/src/daemon/api.rs:234`) |
| DELETE|`/kiri/k8s/forward/{port}`|Remove a forward|`204` (`crates/kiri/src/daemon/api.rs:235-238`) |
| POST|`/kiri/containers/{id}/env`|Set environment|`204` (`crates/kiri/src/daemon/api.rs:239-242`) |
| POST|`/kiri/containers/{id}/upper`|Import a writable layer|Streamed tar (`crates/kiri/src/daemon/api.rs:245-248`) |
| GET|`/kiri/images/layers`|Image layer list|(`crates/kiri/src/daemon/api.rs:252`) |
| POST|`/kiri/images/scan`|Scan an image|Streamed JSON lines (`crates/kiri/src/daemon/api.rs:253`) |
| GET|`/kiri/images/scans`|Scan history|(`crates/kiri/src/daemon/api.rs:254`) |
| GET|`/kiri/images/scan`|Open one scan|(`crates/kiri/src/daemon/api.rs:255-258`) |
| GET|`/kiri/images/sbom`|Software Bill of Materials (SBOM)|Raw JSON bytes (`crates/kiri/src/daemon/api.rs:259-266`) |
| GET, POST|`/kiri/storage`|Read storage or start a data move|Move answers `202` (`crates/kiri/src/daemon/api.rs:274-276`) |
| POST|`/kiri/storage/check`|Check a target|(`crates/kiri/src/daemon/api.rs:275`) |
| POST|`/kiri/storage/reset`|Start a reset|`202` (`crates/kiri/src/daemon/api.rs:277`) |
| POST|`/kiri/storage/reclaim`|Reclaim space|(`crates/kiri/src/daemon/api.rs:278`) |
| DELETE|`/kiri/storage/old`|Remove old data|(`crates/kiri/src/daemon/api.rs:279`) |
| GET, POST|`/kiri/builder`|Read or set builder settings|(`crates/kiri/src/daemon/api.rs:280-281`) |
| GET|`/kiri/watch-roots`|Directories watched for binds|(`crates/kiri/src/daemon/api.rs:282`) |
| POST|`/kiri/fs-events`|Feed file events|`204` (`crates/kiri/src/daemon/api.rs:283`) |
| GET, POST|`/kiri/win-ports`|Read or sync Windows ports|(`crates/kiri/src/daemon/api.rs:284-285`) |
| GET|`/kiri/volumes/sizes`|Cached volume sizes|`30`-second cache (`crates/kiri/src/daemon/ops.rs:559-562`) |

## Streaming responses write as data arrives

Every stream uses the same three calls. `begin_stream` writes the status line and `Transfer-Encoding: chunked`. `chunk` writes one hexadecimal length, the bytes and a carriage-return line feed. `end` writes the zero chunk (`crates/kiri/src/daemon/http.rs:867-896`).

```rust
// crates/kiri/src/daemon/http.rs:883-896
pub fn chunk(w: &mut impl Write, data: &[u8]) -> io::Result<()> {
    if data.is_empty() {
        return Ok(());
    }
    write!(w, "{:x}\r\n", data.len())?;
    w.write_all(data)?;
    w.write_all(b"\r\n")?;
    w.flush()
}

pub fn end(w: &mut impl Write) -> io::Result<()> {
    w.write_all(b"0\r\n\r\n")?;
    w.flush()
}
```

`logs` reads stored and live records. A terminal gets `application/vnd.docker.raw-stream`; a non-terminal gets `application/vnd.docker.multiplexed-stream` (`crates/kiri/src/daemon/api.rs:3927-3929`). Records gather into chunks of up to 32 KiB, because one write per line would make a long log slow (`crates/kiri/src/daemon/api.rs:3930-3966`). `--since`, `--until` and `--tail` narrow the stored part; `follow` keeps the live receiver.

`stats` writes one sample each second after an immediate first sample. A stopped container or a failed write ends the loop (`crates/kiri/src/daemon/ops.rs:133-144`). Without `stream=1` it sends two samples 500 milliseconds apart, or one when `one-shot` is set, so the CPU figure has a baseline (`crates/kiri/src/daemon/ops.rs:124-132`).

`events` writes one JSON object and a newline per event (`crates/kiri/src/daemon/ops.rs:793-794`). `export`, `images/get` and `images/{name}/get` write tar bytes through `chunk`. `images/get` wraps the writer in a 256 KiB buffer, so the archive leaves in few large writes and is never held in memory (`crates/kiri/src/daemon/api.rs:992-1005`). `push` and `pull` write newline JSON progress objects. `push` clones the socket behind a mutex, because the registry client calls back once per layer during the push (`crates/kiri/src/daemon/api.rs:1406-1412`). `pull` joins clients that ask for the same image to one job; each follower reads the job's lines (`crates/kiri/src/daemon/api.rs:1453-1473`).

### The attach hijack

`attach` is the one response that changes the connection protocol. The client sends `Upgrade: tcp`. The server answers `101 UPGRADED` with `Connection: Upgrade` and `Upgrade: tcp`, then sends Docker's multiplexed frames (`crates/kiri/src/daemon/http.rs:900-903`). A client that does not ask for an upgrade gets `200 OK` and the same raw stream as the body. Docker does the same, and the comment gives the reason: docker-java and Testcontainers do not ask, and a `101` to them can end the read before the exit code is recorded (`crates/kiri/src/daemon/http.rs:912-925`).

```rust
// crates/kiri/src/daemon/http.rs:919-925
pub fn upgrade_if_asked(req: &Request, w: &mut impl Write) -> io::Result<()> {
    if req.header("Upgrade").is_some() {
        return upgrade(w);
    }
    head(w, 200, "Content-Type: application/vnd.docker.raw-stream\r\n")?;
    w.flush()
}
```

After the upgrade, the handler starts a stdin thread when the client asked for stdin. That thread copies the taken-over socket into the process and sends the engine's close-stdin request at end of file (`crates/kiri/src/daemon/api.rs:3763-3786`). The output pump writes raw bytes for a terminal, or a frame for a multiplexed stream. Docker's frame header is eight bytes: the stream number in byte 0, three zero bytes, and the length in big-endian bytes 4 to 7 (`crates/kiri/src/daemon/api.rs:3802-3818`, `crates/kiri/src/daemon/http.rs:928-935`). At the end the handler shuts the write side and returns `Next::Close`.

```mermaid
sequenceDiagram
    participant C as Client
    participant H as HTTP layer
    participant E as Engine
    C->>H: attach request
    H->>E: engine.attach
    E-->>H: container id and output channel
    H-->>C: 101 Upgrade or 200 raw stream
    C->>H: stdin bytes
    H->>E: engine.input
    E-->>H: stdout and stderr frames
    H-->>C: raw or multiplexed frames
    H->>C: shutdown and close
```

`exec` start uses the same path. A start with `Detach` true sends `200` with no body and drains output on a thread (`crates/kiri/src/daemon/api.rs:3867-3873`). A start with `Detach` false upgrades and pumps exactly like `attach` (`crates/kiri/src/daemon/api.rs:3874-3880`).

## Streaming request bodies

A request body is streamed only when its route needs it. The server decides at header time with `streams_body` (`crates/kiri/src/daemon/api.rs:88-92`).

```rust
// crates/kiri/src/daemon/api.rs:88-92
fn streams_body(method: &str, path: &str) -> bool {
    matches!((method, path), ("PUT", p) if p.starts_with("/containers/") && p.ends_with("/archive"))
        || matches!((method, path), ("POST", p) if p.starts_with("/kiri/containers/") && p.ends_with("/upper"))
        || (method == "POST" && matches!(path, "/images/load" | "/images/create" | "/build"))
}
```

For a streamed route the reader stops after the headers. The handler gets a `Body` value that implements `Read` and reads either a `Content-Length` body or a chunked body as bytes arrive (`crates/kiri/src/daemon/http.rs:560-650`). A `100 Continue` is deferred until the handler first reads. This is deliberate. An early refusal can answer with a 4xx and close, without asking the client to upload a multi-gigabyte archive (`crates/kiri/src/daemon/http.rs:252-258`, `crates/kiri/src/daemon/http.rs:603-611`).

```mermaid
flowchart TD
    A[request arrives] --> B{route streams its body}
    B -->|yes| C[hand Body to handler]
    B -->|no| D{body over 8 MiB}
    D -->|yes| E[413 and close]
    D -->|no| F[read into memory]
    C --> G[handler reads Body]
    F --> G
```

A tar upload follows one pattern. The handler opens the guest copy session before it reads the body, so a missing container fails with `404` and no `100 Continue`. It reads the first six bytes to detect compression. Plain tar, gzip and zstd are accepted; bzip2 and xz are refused with a clear message (`crates/kiri/src/daemon/api.rs:4161-4169`, `4237-4245`). Then it sends length-prefixed chunks to the guest, using the guest protocol rather than HTTP chunking, and waits for a `CopyDone` or an error frame (`crates/kiri/src/daemon/api.rs:4261-4299`). The `kiri_proto` names in the snippet, such as `copy_op`, belong to that protocol.

```rust
// crates/kiri/src/daemon/api.rs:4261-4284
    // Resolve the container and open the guest copy session before reading the
    // body so missing containers fail with 404 without emitting `100 Continue`.
    let stream = match engine.copy(id, kiri_proto::copy_op::IN, &path, flags) {
        Ok(s) => s,
        Err(e) => {
            error_closing(w, e)?;
            return Ok(Next::Close);
        }
    };
    // Docker takes the archive plain or compressed; the guest unpacks tar.
    use std::io::Read;
    let mut body = http::Body::new(req, r);
    let mut head = Vec::with_capacity(6);
    (&mut body).take(6).read_to_end(&mut head)?;
    let gzip = upload_compression(&head) == Upload::Gzip;
    let mut archive = match upload_reader(head, body) {
        Ok(a) => a,
        Err(e) => {
            error_closing(w, e)?;
            return Ok(Next::Close);
        }
    };
```

`image_load` uses the same six-byte probe and hands the decompressed reader to the image archive reader in `kiri_image` (`crates/kiri/src/daemon/api.rs:823-861`). `POST /build` delegates to the builder, which reads the same `Body` type; this document does not repeat that path. The build context, the Dockerfile and the BuildKit session belong to [13-builds-and-buildkit.md](13-builds-and-buildkit.md).

A non-streamed body has a hard cap. If a `Content-Length` body is over `MAX_BODY`, or a chunked body grows past it, the parser marks the request too large and returns it to the loop. The loop answers `413` and closes without routing (`crates/kiri/src/daemon/api.rs:36-39`, `crates/kiri/src/daemon/http.rs:248-250`, `280-282`, `469-474`). A handler must never run on a body it did not fully see. An empty create request would create a container with no image and no command.

## The Docker error model

Kiri keeps Docker's error shape. An error is JSON with one key, `message` (`crates/kiri/src/daemon/http.rs:849-852`).

```rust
// crates/kiri/src/daemon/http.rs:849-852
/// Docker's error shape: `{"message": "..."}`.
pub fn error(w: &mut impl Write, status: u16, message: &str) -> io::Result<()> {
    json(w, status, &serde_json::json!({ "message": message }).to_string())
}
```

The engine's error type, `engine::Error`, maps to a status in one place (`crates/kiri/src/daemon/api.rs:122-131`).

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

A route that succeeds with no value sends `204`, or the exact status the route names: `201` for a create or a tag, `200` for a connect or a disconnect (`crates/kiri/src/daemon/api.rs:99-109`). A route that answers before reading the whole upload asks for a closing response, which adds `Connection: close`, so the client does not write into a closed socket (`crates/kiri/src/daemon/http.rs:861-864`).

An unimplemented route gets `404 Not Found` and a message that names the method and path. This is deliberate. Docker has hundreds of routes, and Kiri serves a subset. A `404` keeps the connection open for the next request; a `500` would claim a server fault, and a false success would be worse. The miss is logged at warning level (`crates/kiri/src/daemon/api.rs:417-419`). A `404` is logged at debug level in the request log when a client probes for an image, because that probe is a normal question (`crates/kiri/src/daemon/http.rs:782-801`).

Every response carries fixed headers from `head`: `Api-Version: 1.47`, `Docker-Experimental: false`, `Ostype: linux` and `Server: Kiri/{version} (linux)` (`crates/kiri/src/daemon/http.rs:808-820`). `Ostype` keeps Docker's spelling, with a lower-case `s`.

```rust
// crates/kiri/src/daemon/http.rs:808-820
fn head(w: &mut impl Write, status: u16, extra: &str) -> io::Result<()> {
    if status >= 400 {
        note_failure(status);
    }
    // A response that names its own Connection (an upgrade, `CLOSE`) keeps it.
    let closing = if (CLOSING.with(std::cell::Cell::get) || PENDING_CONTINUE.with(std::cell::Cell::get)) && !extra.contains("Connection:") { CLOSE } else { "" };
    write!(
        w,
        "HTTP/1.1 {status} {}\r\nApi-Version: {API_VERSION}\r\nDocker-Experimental: false\r\nOstype: linux\r\nServer: Kiri/{} (linux)\r\n{extra}{closing}\r\n",
        reason(status),
        env!("CARGO_PKG_VERSION")
    )
}
```

## Filters follow Docker's rules

The `filters` query value is JSON. It accepts the current array form and the old object form (`crates/kiri/src/daemon/filters.rs:18-35`). For example, `{"label":["a=b"]}` is the array form and `{"label":{"a=b":true}}` is the old object form. Values under one key are ORed; different keys are ANDed (`crates/kiri/src/daemon/filters.rs:49-52`). A list refuses a key it does not know, as Docker does (`crates/kiri/src/daemon/filters.rs:37-43`). `ancestor` names an image, `health` takes a status, and `before`, `since` and `until` take a time or an image name.

| List or operation|Accepted filter keys |
|-------------------|----------------------|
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

The `name` filter is a regular expression, not a prefix. Docker sends patterns such as `^[/]?node$` from k3d, a tool that runs Kubernetes clusters in containers, `^kind$` from kind, a tool that runs Kubernetes nodes as containers, and `^name$` from Compose and Testcontainers. Kiri compiles each value once per request with `regex-lite` (`crates/kiri/src/daemon/filters.rs:5`, `32-33`). The crate is small, uses Go's syntax, and omits the large Unicode tables (`crates/kiri/Cargo.toml:25-26`).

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

A pattern matches exactly first, then as an unanchored expression. A value that is not a valid expression matches only exactly, as in Docker (`crates/kiri/src/daemon/filters.rs:91-108`). The name is tried both with and without its leading slash, because Docker's container names carry one. The network `id` filter uses the same pattern type; the container `id` filter is a plain prefix, which is Docker's rule (`crates/kiri/src/daemon/filters.rs:77-83`, `crates/kiri/src/daemon/api.rs:3390`).

Labels follow Docker's AND rule. `label=key` requires the key; `label=key=value` requires the exact value; `label!` requires the match to be absent (`crates/kiri/src/daemon/filters.rs:54-62`). The wire key is `label!`, sent as `{"label!":["debug"]}`.

## The event stream

`GET /events` writes one JSON object per line. The object has `Type`, `Action`, `Actor` with `ID` and `Attributes`, `scope` set to `local`, `time` in seconds and `timeNano` in nanoseconds (`crates/kiri/src/daemon/engine.rs:4503-4513`). Container events also carry the old `status`, `id` and `from` fields, because old clients read them (`crates/kiri/src/daemon/engine.rs:4514-4519`).

The engine keeps the last 512 events for replay and one sender per subscriber (`crates/kiri/src/daemon/engine.rs:1814`, `1820-1821`). `subscribe` returns the kept events and a receiver over a Rust channel that holds 256 events (`crates/kiri/src/daemon/engine.rs:1816`, `4529-4534`). The handler writes kept events inside `since` and `until`, then waits for live events in half-second steps (`crates/kiri/src/daemon/ops.rs:789-817`). Each timeout checks for a disconnected client with a poll that does not wait and a read that does not consume (`crates/kiri/src/daemon/ops.rs:742-754`). A client that leaves disconnects its receiver, and the next emit drops the sender. A slow subscriber that fills its queue loses new events but stays subscribed (`crates/kiri/src/daemon/engine.rs:4525`).

The engine emits container events for `create`, `start`, `die`, `destroy`, `stop`, `kill`, `pause`, `unpause`, `rename`, `update`, `commit`, `exec_create`, `exec_start`, `exec_die` and `health_status`. It emits image events for `pull`, `tag`, `untag`, `delete`, `load` and `import`. It emits volume events for `create` and `destroy`, and network events for `connect` and `disconnect` (`crates/kiri/src/daemon/engine.rs:4537-4570`). Event filters match type, action, an actor ID prefix, name, image and labels (`crates/kiri/src/daemon/ops.rs:727-740`).

## `/grpc` and `/session` belong to BuildKit

`POST /grpc` and `POST /session` are not Docker REST routes. They carry BuildKit's gRPC over HTTP/2 cleartext (h2c). buildx probes `/grpc` directly and uses the `docker` driver. The server answers with `101 Switching Protocols` and `Upgrade: h2c`, then speaks minimal HTTP/2 framing itself (`crates/kiri/src/daemon/http.rs:905-910`, `crates/kiri/src/daemon/grpc.rs:1-10`). The framing, the header compression and the rewriting of the `Solve` request stream are in [13-builds-and-buildkit.md](13-builds-and-buildkit.md).

## Aha: the HTTP layer is hand-written on purpose

**Aha:** Kiri could have used a Rust web framework. It does not. It writes the HTTP layer itself, and that choice explains both the strength and the cost of this file.

The strength is exact control. Docker clients depend on behaviours that a general framework hides or changes. The server must keep a connection alive unless `Connection: close` says otherwise. It must close after a `204` when the client reads until the stream ends. It must send `101` only to a client that asked to upgrade, and `200` to docker-java. It must leave a streamed body unread and read it out later, up to 256 KiB, before the next request. It must clear `SO_RCVTIMEO` on the exact socket that a taken-over stdin thread later clones. The module comment states the rule directly: "Just enough HTTP/1.1 for Docker clients" (`crates/kiri/src/daemon/http.rs:1-4`). A framework gives request and response objects. Kiri needs the socket, reader, write half and timing.

The cost is maintenance. The file is 1,644 lines including its tests. It owns request-line parsing, header validation, body framing, chunk decoding, trailer bounds, `Expect: 100-continue`, absolute-form request targets, percent-decoding, keep-alive, linger close and three response modes: a fixed body, a chunked stream and an upgrade. It must match RFC 9110 and RFC 9112 for many client libraries, not only the official CLI. The tests cover the paths that real clients broke: a chunked trailer that ate the next request, an absolute-form target from docker-modem, a `101` sent to docker-java, a close that lost a `204`, and a large upload that must not pre-allocate 8 MiB. Every new client bug becomes a test here. That is the trade: no framework dependency and exact behaviour, at the cost of code Kiri must keep correct.

## Source map

| Path|Responsibility |
|------|----------------|
| `crates/kiri/src/daemon/http.rs`|HTTP/1.1 parse, limits, framing, responses, chunks, upgrade, mux frames, close |
| `crates/kiri/src/daemon/api.rs`|Connection loop, route table, most Docker handlers, build and image entry points |
| `crates/kiri/src/daemon/ops.rs`|Events, stats, top, update, changes, export, commit, prune, system df, search, network connect |
| `crates/kiri/src/daemon/filters.rs`|`filters` JSON parse, `name` and `id` patterns, labels |
| `crates/kiri/src/daemon/names.rs`|Generated `adjective_scientist` container names |
| `crates/kiri/src/daemon/grpc.rs`|BuildKit `/grpc` and `/session` HTTP/2 handling |
| `crates/kiri/src/daemon/mod.rs`|Accept loop, one thread per connection, connection caps |
| `crates/kiri/src/daemon/engine.rs`|Event store, subscribers, emit calls, container and image state |

## What to read next

- [01-architecture.md](01-architecture.md) places this API layer among the daemon, the guest and the virtual machine.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md) explains when the socket exists and how the daemon starts and stops.
- [05-engine-container-model.md](05-engine-container-model.md) gives the container model behind create, start, stop and inspect.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) explains the guest protocol that `archive`, `export`, `commit` and `stats` call.
- [11-images-and-registries.md](11-images-and-registries.md) covers pull, push, load, save and the image store.
- [13-builds-and-buildkit.md](13-builds-and-buildkit.md) covers `/build`, `/grpc` and `/session`.
- [19-build-test-release.md](19-build-test-release.md) covers the tests that protect the client behaviours above.
- [README.md](README.md) returns to the documentation index.
