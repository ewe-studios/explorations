---
title: Builds and BuildKit
---

# Builds and BuildKit

Kiri does not compile Dockerfiles. It runs the real BuildKit (moby/buildkit) inside a managed container on Kiri's own engine, and it implements Docker's BuildKit endpoints well enough that buildx, the Docker CLI plugin for extended builds, uses it. Two routes exist. buildx can use its `docker` driver, which reaches the engine's `POST /grpc`; Kiri proxies that to the managed container. Or buildx can use its `docker-container` driver, which runs `buildctl dial-stdio` inside the same container. Without buildx, the Docker Command Line Interface (CLI), Docker Compose and Software Development Kits (SDKs) send the classic `POST /build`, which the daemon runs with the BuildKit CLI, `buildctl`. The default paths end in the same place: the built image lands in Kiri's image store, and BuildKit keeps the build in its history. A build that asks for `--push` goes to its registry instead.

The core work sits in five source files and one Cargo build script: the managed builder, the HTTP/2 proxy and session bridge, the image mirror, the build history reader and the Docker-builder switch. The source map is broader: it also lists the routing, upgrade and time helpers they call, and the tests. This document walks each one.

## The moving parts, before the detail

Kiri is a container runtime. The `kiri` daemon, or `kiri-win.exe` on Windows, answers the Docker Engine Application Programming Interface (API) on a local socket or a Windows named pipe. On macOS the daemon owns one Linux Virtual Machine (VM) and runs containers in it. On Linux it uses the host kernel. On Windows it runs the Linux engine in Windows Subsystem for Linux 2 (WSL 2). The daemon's container engine, `Engine`, owns containers and tracks their state: `Status::Created`, `Status::Running`, `Status::Exited`. A native window is a front end over the same daemon. See [00-overview.md](00-overview.md) and [01-architecture.md](01-architecture.md).

BuildKit is Docker's build engine. `buildkitd` is its daemon, `buildctl` is its CLI, and a Solve call is one build request: a frontend that reads the Dockerfile, a context of files to build, options, and exporters. An exporter is the destination. The `moby` exporter means the Docker image store on the client, and the `image` exporter means a registry push.

buildx is the Docker CLI plugin that drives BuildKit. A buildx builder is a named BuildKit setup. A builder has one or more nodes, and a node is one BuildKit endpoint. A driver is the part of a builder that runs BuildKit and moves its data. Kiri registers the builder `kiri-build`, with one node, `kiri-build0`, whose BuildKit container is `buildx_buildkit_kiri-build0`. The `docker` driver uses the BuildKit built into the engine, reached through the engine's `POST /grpc`. The `docker-container` driver uses a BuildKit container, reached through `buildctl dial-stdio`. Kiri's engine has no built-in BuildKit, but its `POST /grpc` proxies to the managed container. So both drivers reach the same BuildKit, `buildx_buildkit_kiri-build0`. These messages travel with gRPC, a Remote Procedure Call (RPC) protocol.

## The thesis: Kiri is a client of BuildKit, not a builder

Kiri contains no Dockerfile parser, no layer cache and no build executor. The pinned image does all of the build work (`crates/kiri/src/daemon/builder.rs:33`). Kiri's job is to create that container, keep its cache, point it at Kiri's registries, carry the client's bytes to it, and rewrite one control message so the result lands in Kiri's store instead of vanishing into a builder that has no client to receive it.

The container name is buildx's own name for the BuildKit container of builder `kiri-build`'s node `kiri-build0`. buildx names it `buildx_buildkit_` plus the node name:

```rust
// crates/kiri/src/daemon/builder.rs:60-64
/// `buildx_buildkit_kiri-build0`: buildx's name for the BuildKit container
/// of builder `kiri-build`'s first node.
pub fn container_name() -> String {
    format!("buildx_buildkit_{}0", crate::builds::BUILDER.get())
}
```

`crate::builds::BUILDER` is `Name("kiri-build", "kiri-dev-build")` (`crates/kiri/src/builds.rs:18`). The first field is the normal name and the second is the developer build's. So a normal Kiri uses `buildx_buildkit_kiri-build0`, and a development build uses `buildx_buildkit_kiri-dev-build0`. The cache volume is the same name with `_state` appended (`crates/kiri/src/daemon/builder.rs:66-68`). Because these are buildx's names, a cache made by an earlier build is found again, and one BuildKit serves Kiri's classic builds, the `docker` driver and the `docker-container` driver.

The module comment states the `/grpc` route plainly (`crates/kiri/src/daemon/builder.rs:1-13`). On the `docker-container` builder that `builds.rs` registers, `docker build` reaches the container through `buildctl dial-stdio`. Without buildx, the CLI, Compose and SDKs send `POST /build`, and [`build`] runs it here with `buildctl`. Either way BuildKit keeps the build in its history, which the Kiri window's Builds view reads through buildx.

## The managed builder

It uses no CPU and does no build work between builds. It is created on first need, started on demand, and paused after a few idle minutes. `ensure_running` is the single entry point (`crates/kiri/src/daemon/builder.rs:589-619`):

```rust
// crates/kiri/src/daemon/builder.rs:589-619 (condensed)
pub(super) fn ensure_running(engine: &Engine, say: &mut dyn FnMut(&str)) -> Result<(String, Busy), Error> {
    if find(engine).is_none() {
        // Before the lock: a pull must not hold the builder up for others.
        ensure_image(engine, say)?;
    }
    let _g = ENSURE.lock().unwrap_or_else(|e| e.into_inner());
    let (id, status) = match find(engine) {
        Some(found) => found,
        None => (create(engine, say)?, Status::Created),
    };
    let (stale, busy) = claim_for_build(status == Status::Running, engine.running_execs(&id), stale_now(engine));
    if stale {
        if engine.is_paused(&id) { engine.pause(&id, false)?; }
        engine.stop(&id, Duration::from_secs(10))?;
    }
    if status != Status::Running || stale {
        write_config(engine, &id)?;
        say("Starting Kiri's builder (BuildKit)");
        engine.start(&id)?;
    } else if engine.is_paused(&id) {
        engine.pause(&id, false)?;
    }
    LAST_USE.store(now_secs(), Ordering::Relaxed);
    wait_ready(engine, &id)?;
    Ok((id, busy))
}
```

The function returns the container identifier and a `Busy` guard. `Busy` adds one to a build counter on creation and subtracts it on drop, so the idle watch sees a build in progress. `say` is a callback for slow steps, such as a pull or a start. `stale_now` compares the builder's registry table with today's. `claim_for_build` combines the three inputs into the restart decision and the guard:

```rust
// crates/kiri/src/daemon/builder.rs:48
static BUILDS: AtomicUsize = AtomicUsize::new(0);
```

```rust
// crates/kiri/src/daemon/builder.rs:436-438
fn restart_now(up: bool, busy: bool, stale: bool) -> bool {
    up && !busy && stale
}
```

```rust
// crates/kiri/src/daemon/builder.rs:582-585
fn claim_for_build(up: bool, execs: usize, stale: bool) -> (bool, Busy) {
    let restart = restart_now(up, BUILDS.load(Ordering::Relaxed) > 0 || execs > 0, stale);
    (restart, Busy::new())
}
```

`claim_for_build` takes the staleness test as its third input and returns `restart_now`'s answer as its first output. The caller in `ensure_running` binds that answer to a local named `stale`, but it is a restart decision, not the staleness test itself.

A stale builder restarts only when it runs and nothing uses it. The guard is made after the check, so a builder another build already uses is not restarted.

Two requests can create the container. buildx's `docker-container` driver sends `POST /containers/create` for the exact name; `create_for_buildx` intercepts it, and under `ENSURE` it makes the container itself unless it already exists (`crates/kiri/src/daemon/builder.rs:559-576`). The classic path calls `ensure_running`, which creates it the same way. Both call `find` first and both take `ENSURE`, so one container exists and the other request sees it. buildx then starts it through `POST /containers/<id>/start`, which `builder::start` handles (`crates/kiri/src/daemon/builder.rs:253-268`).

First, the image pull happens before `ENSURE`. buildx looks up the builder container while it bootstraps and gives up after 20 seconds, so a slow pull must not hold the lookup (`crates/kiri/src/daemon/builder.rs:53-59`). A second mutex, `PULL`, keeps pulls to one at a time, apart from `ENSURE` (`crates/kiri/src/daemon/builder.rs:174-187`).

Second, the create body copies buildx's docker-container driver: privileged, the state volume at `/var/lib/buildkit`, and `--allow-insecure-entitlement=network.host`. It sets `"RestartPolicy": {"Name": "no"}`, because the builder starts on demand (`crates/kiri/src/daemon/builder.rs:203-229`). It keeps `NetworkMode`, `Dns`, `DnsSearch`, `DnsOptions`, `ExtraHosts` and `Env` when buildx asks (`crates/kiri/src/daemon/builder.rs:214-227`). The `Dns*` fields are Domain Name System (DNS) resolver settings.

Third, `write_config` writes `buildkitd.toml` into the container. The file sets the garbage collector's limits and the registry tables (`crates/kiri/src/daemon/builder.rs:129-134`). The collector keys are `[worker.oci]` with `gc = true`, `maxUsedSpace = <limit>` and `reservedSpace = <limit / 4>`. The registry part is one `[registry."<name>"]` table per registry, with `mirrors`, `http` and `insecure` (`crates/kiri/src/daemon/mirror.rs:283-330`). The cache cap defaults to one tenth of the disk, clamped between 1 gibibyte (GiB) and 20 GiB, or 20 GiB when the disk size is unknown (`crates/kiri/src/daemon/builder.rs:104-106`). The builder pause time defaults to 300 seconds (`crates/kiri/src/daemon/builder.rs:121-123`).

Fourth, `IMAGE` is the tag `moby/buildkit:buildx-stable-1`, because buildx finds the image by tag. `PINNED` is the digest used for the first pull only. If the tag is already in the store, Kiri uses that image and pulls nothing (`crates/kiri/src/daemon/builder.rs:174-196`). Moving the pin changes what a fresh pull fetches, not an image already under the tag. There is no force flag. To pick up a moved pin, remove the builder container and the image from Kiri's store, so `engine.image(IMAGE)` returns nothing; the next `ensure_image` pulls the new digest.

`wait_ready` polls `buildctl debug workers` every 200 milliseconds for up to 30 seconds (`crates/kiri/src/daemon/builder.rs:622-635`).

The idle watch is a single thread named `kiri-builder-idle`. It looks every 15 seconds (`crates/kiri/src/daemon/builder.rs:640-685`):

```rust
// crates/kiri/src/daemon/builder.rs:666-683 (condensed)
let now = now_secs();
let busy = || BUILDS.load(Ordering::Relaxed) > 0 || engine.running_execs(&id) > 0;
if idle == 0 || busy() || LAST_USE.load(Ordering::Relaxed) == 0 {
    LAST_USE.store(now, Ordering::Relaxed);
    continue;
}
if now.saturating_sub(LAST_USE.load(Ordering::Relaxed)) < idle { continue; }
let _g = ENSURE.lock().unwrap_or_else(|e| e.into_inner());
if busy() { continue; }
crate::diag::info!("builder idle, pausing it", secs = idle);
if let Err(e) = engine.pause_idle_builder(&id) {
    crate::diag::warn!("builder did not pause", error = format!("{e:?}"));
}
```

The watch pauses. It does not remove. `pause_idle_builder` freezes the container, then resumes it at once if an exec started in the same instant, so a build is never cut off (`crates/kiri/src/daemon/engine.rs:5694-5701`). A value of `0` keeps the builder running for ever.

Staleness is separate. `buildkitd.toml` is read only when buildkitd starts. So when `daemon.json` changes by hand, or an image from a new registry enters the store, the running builder holds an old registry table. Kiri records what it last wrote in `WRITTEN` and compares it with today's settings (`crates/kiri/src/daemon/builder.rs:315-340`). A stale builder is stopped before the new file is written, never after, so a builder that refuses to stop keeps running with the table `WRITTEN` records for it (`crates/kiri/src/daemon/builder.rs:377-416`). The next `ensure_running` retries the stop and the write.

```mermaid
flowchart TD
    A["No container"] -->|daemon or buildx creates| B["Created"]
    B -->|start request| C["Running"]
    C -->|idle for idle secs| D["Paused frozen"]
    D -->|ensure running resumes| C
    C -->|stale config and not busy| E["Exited"]
    E -->|ensure running writes config and starts| C
    C -->|stop from the API| E
```

The engine's `Status` values are `Created`, `Running` and `Exited`; `Paused` is a flag on a running container, not a fourth status.

## `POST /grpc` and `POST /session`: why buildx needs them

buildx uses two Docker daemon endpoints that have nothing to do with Representational State Transfer (REST) requests. They are HTTP/1.1 requests that ask to switch the connection to HTTP/2 Cleartext (h2c). Routing is in `crates/kiri/src/daemon/api.rs:271-272`:

```rust
// crates/kiri/src/daemon/api.rs:271-272
("POST", "/grpc") => return super::grpc::grpc(req, engine, w, r),
("POST", "/session") => return super::grpc::session(req, engine, w, r),
```

buildx sends `POST /grpc` to run a Solve call, and `POST /session` to carry the BuildKit session, a reverse stream that asks the client for files, credentials and secrets. These two endpoints serve buildx's `docker` driver. The `docker-container` driver does not use them; it reaches the same container through an exec of `buildctl dial-stdio`. A daemon that answers neither endpoint returns 404; buildx then reports no BuildKit, and the `docker` driver cannot work. Kiri advertises `Builder-Version: 1` on `_ping`. The header tells a classic client that the daemon supports build API version 1, so that client sends `POST /build`. buildx selects its own route: it probes `/grpc` regardless of the header (`crates/kiri/src/daemon/api.rs:172-178`). See [04-docker-engine-api.md](04-docker-engine-api.md) for the full route table.

Both handlers check the upgrade first. An HTTP/1.1 upgrade asks the server to switch protocols on the same connection, and status 101 means the switch happened. Without `Upgrade: h2c` they answer HTTP 400 and return `Next::KeepAlive`, which keeps the connection for the next request (`crates/kiri/src/daemon/grpc.rs:72-75`, `crates/kiri/src/daemon/grpc.rs:145-148`). With it they send 101 and switch; the bytes after that are HTTP/2 (`crates/kiri/src/daemon/http.rs:905-910`). `Next::Close` closes the connection after the response.

buildx's driver-priority probe, the check it runs to rank a driver, dials `/grpc`, checks for 101, then closes without sending one HTTP/2 byte. If Kiri started the builder on the 101 alone, a plain `docker buildx ls` would wake the VM and pull the BuildKit image. So the handler waits for the first client byte before it touches the builder (`crates/kiri/src/daemon/grpc.rs:78-91`). A probe that closes returns `Next::Close`, and a unit test confirms no container is created by it (`crates/kiri/src/daemon/grpc.rs:2133-2157`).

## `grpc.rs` in depth: HTTP/2 by hand

The file is 2,272 lines. It uses no HTTP/2 crate and no HTTP/2 Header Compression (HPACK) crate. It opens with this module comment:

```rust
// crates/kiri/src/daemon/grpc.rs:1-9
//! Docker's BuildKit endpoints (`POST /grpc` and `POST /session`): lets buildx
//! (including a docker CLI inside a container mounting `/var/run/docker.sock`)
//! use its `docker` driver against Kiri's managed BuildKit container
//! (`buildx_buildkit_kiri-build0`), landing built images directly into Kiri's
//! image store without creating a separate unconfigured `default` builder.
//!
//! Zero external crates: minimal HTTP/2 framing, a passive RFC 7541 HPACK
//! decoder for tracking `Control/Solve` streams, and a wire-preserving
//! protobuf rewriter for `SolveRequest` / `SolveResponse` / `BytesMessage`.
```

"Zero external crates" is true for HTTP/2, HPACK and Protocol Buffers (protobuf). The only compression crate that `grpc.rs` uses is `flate2`, for the optional gzip flag on a Solve message (`crates/kiri/Cargo.toml:17`).

### The frames

Every HTTP/2 frame starts with nine bytes: a 24-bit length, an 8-bit type, an 8-bit flags field, and a 32-bit stream identifier (`crates/kiri/src/daemon/grpc.rs:301-324`). Flag bits are per frame type: bit `0x01` means `END_STREAM` on `DATA` and `HEADERS`, but `ACK` on `SETTINGS` and `PING`. The proxy knows eight frame types and five flags (`crates/kiri/src/daemon/grpc.rs:29-42`):

| Frame | Code | Role in the proxy |
|-------|------|-------------------|
| `DATA` | `0x0` | gRPC message bytes, buffered for `Solve` streams |
| `HEADERS` | `0x1` | decoded to find `:path`, then forwarded |
| `RST_STREAM` | `0x3` | forwarded, and clears any buffered Solve state |
| `SETTINGS` | `0x4` | read for `MAX_FRAME_SIZE` and `INITIAL_WINDOW_SIZE` |
| `PING` | `0x6` | acknowledged by the session bridge |
| `GOAWAY` | `0x7` | ends the session bridge |
| `WINDOW_UPDATE` | `0x8` | flow control, sent to keep windows open |
| `CONTINUATION` | `0x9` | header block continuation |

| Flag | Code | Use |
|------|------|-----|
| `END_STREAM` | `0x01` | the last frame of a stream on `DATA` and `HEADERS` |
| `ACK` | `0x01` | a settings or ping acknowledgement |
| `END_HEADERS` | `0x04` | the last header block fragment |
| `PADDED` | `0x08` | strip the pad length byte and trailing padding |
| `PRIORITY` | `0x20` | skip the five priority bytes |

HTTP/2 flow control gives each stream and the connection a send window; a receiver returns `WINDOW_UPDATE` to grant more. The proxy uses this to keep a client sending while it buffers. A frame over `MAX_FRAME_LIMIT`, 4 mebibytes (MiB), is rejected before allocation (`crates/kiri/src/daemon/grpc.rs:311-314`).

The proxy runs two threads. `proxy_grpc` spawns them inside one `std::thread::scope`. The `c2s` thread reads client frames, decodes headers, buffers and rewrites `Solve` requests, and writes them to the builder. The `s2c` thread reads builder frames, rewrites the `Solve` response, and passes every other frame through. Each side's writer sits behind a `Mutex`, so both threads can send (`crates/kiri/src/daemon/grpc.rs:448-680`).

### The passive HPACK decoder

Kiri needs one thing from the headers: the `:path` of each new stream, to tell a `Control/Solve` stream from `Control/Session` or anything else. `HpackDecoder` is passive: it never encodes a request block and never rejects a connection from the headers alone. It decodes enough to find the path and keep the dynamic table in order (`crates/kiri/src/daemon/grpc.rs:1548-1643`):

```rust
// crates/kiri/src/daemon/grpc.rs:1619-1642 (condensed)
while pos < block.len() {
    let b = block[pos];
    if b & 0x80 != 0 {                          // indexed field
        let idx = decode_int(block, &mut pos, 7)?;
        let (k, v) = self.lookup(idx)?;
        push(&mut out, k, v)?;
    } else if b & 0xc0 == 0x40 {                // literal with incremental indexing
        let idx = decode_int(block, &mut pos, 6)?;
        let name = if idx == 0 { decode_str(block, &mut pos)? } else { self.lookup(idx)?.0 };
        let val = decode_str(block, &mut pos)?;
        self.insert(name.clone(), val.clone());
        push(&mut out, name, val)?;
    } else if b & 0xe0 == 0x20 {                // dynamic table size update
        let new_max = decode_int(block, &mut pos, 5)?;
        self.set_max_size(new_max)?;
    } else {                                    // literal without indexing, or never indexed
        let idx = decode_int(block, &mut pos, 4)?;
        let name = if idx == 0 { decode_str(block, &mut pos)? } else { self.lookup(idx)?.0 };
        let val = decode_str(block, &mut pos)?;
        push(&mut out, name, val)?;
    }
}
```

The first byte's top bits select the representation. The remaining N bits hold an integer prefix; if they are all ones, the integer continues in following bytes. `decode_int` reads that N-bit integer, and `decode_str` reads a string, Huffman-coded or plain (`crates/kiri/src/daemon/grpc.rs:1645-1679`). `lookup` maps 1 to 61 to the static table and 62 and up to the dynamic table, where 62 is the newest entry (`crates/kiri/src/daemon/grpc.rs:1592-1605`).

The final branch covers both literal-without-indexing (`0000`) and never-indexed (`0001`). Both use a 4-bit index prefix, and a passive decoder treats them the same: neither adds a dynamic-table entry. The decoded headers are tied to the frame's stream identifier. If any `:path` equals `SOLVE_PATH`, the proxy inserts that `frame.stream_id` into `solve_req_bufs` and `solve_streams` (`crates/kiri/src/daemon/grpc.rs:492-503`):

```rust
// crates/kiri/src/daemon/grpc.rs:492-503 (condensed)
if headers.iter().any(|(k, v)| k == b":path" && v == SOLVE_PATH.as_bytes()) {
    solve_req_bufs.insert(frame.stream_id, (Vec::new(), 0));
    shared.lock().unwrap_or_else(|e| e.into_inner()).solve_streams.insert(frame.stream_id, None);
}
```

The later `FRAME_DATA if solve_req_bufs.contains_key(&frame.stream_id)` arm appends that stream's payload, so the header decode and the DATA buffering meet at the same identifier.

The static table is 61 common header name and value pairs, such as `:method: GET` at index 2 (`crates/kiri/src/daemon/grpc.rs:1393-1455`). Huffman coding shrinks common ASCII bytes; the code-length table has one entry for each of the 256 byte values, and the tree is built once with `OnceLock` (`crates/kiri/src/daemon/grpc.rs:1457-1546`). Leftover padding bits must be at most 7 and all ones (`crates/kiri/src/daemon/grpc.rs:1542-1544`).

Bounds: a header block 1 MiB, a decoded header set 2 MiB, a dynamic table 1 MiB, and at most 32 `CONTINUATION` frames per block (`crates/kiri/src/daemon/grpc.rs:47-57`). A test repeats a table index until the decoded size passes 2 MiB, and the bomb is rejected (`crates/kiri/src/daemon/grpc.rs:2066-2094`).

### The protobuf rewriter

When a `SolveRequest` arrives, Kiri does not decode it into a typed message. It splits it into raw fields, changes only the exporter fields, and copies every other field byte for byte. A protobuf field is a field number and wire type, then a value. Wire type 2 is length-delimited, which a string, bytes or embedded message uses. In `SolveRequest`, field 3 is the exporter type string, field 4 repeats key/value attributes, and field 13 repeats the newer `Exporter` message, which has a type (1) and attributes (2). `pb_split_fields` returns each field's number, wire type, and raw slice (`crates/kiri/src/daemon/grpc.rs:1248-1289`). The rewrite rebuilds fields 3, 4 and 13 and copies the rest (`crates/kiri/src/daemon/grpc.rs:1152-1169`):

```rust
// crates/kiri/src/daemon/grpc.rs:1152-1169 (condensed)
let mut out = Vec::with_capacity(msg.len() + 128);
for f in &fields {
    if matches!(f.num, 3 | 4 | 13) { continue; }
    out.extend_from_slice(f.raw);
}
if let Some(dep) = &new_dep {
    pb_write_string(&mut out, 3, &dep.ty);
    for (k, v) in &dep.attrs { pb_write_map_entry(&mut out, 4, k, v); }
}
for exp in &new_exporters {
    let encoded = pb_encode_exporter(exp);
    pb_write_bytes(&mut out, 13, &encoded);
}
```

`new_dep` is the old-style exporter pair. `new_exporters` is the rebuilt field 13 list. Everything else, including `Ref` (1), `Session` (5), `Frontend` (6) and cache imports (7), is copied unchanged.

The exporter rewrite turns `moby` into `image` (`crates/kiri/src/daemon/grpc.rs:1053-1099`). A `moby` exporter with `push=true` becomes an `image` exporter with the real registry name kept. Without `push`, the name becomes the mirror URL `…/load/<nonce>/image:out`, and `push=true` is added. The moby-only attributes are removed because the `image` exporter does not use them: `unpack`, `dangling-name-prefix`, `name-canonical`, `store`, `registry.insecure` and `push-by-digest`. An exporter that is not `moby` is untouched. A test confirms a `local` exporter returns the identical bytes (`crates/kiri/src/daemon/grpc.rs:1800-1806`).

`SolveResponse` is rewritten the same way. Its field 1 map entries are inspected: `image.name` is replaced by the original tags, and `containerimage.digest` by the stored image's config digest (`crates/kiri/src/daemon/grpc.rs:1175-1206`). `BytesMessage` is just field 1 as bytes, so encode and decode are a few lines each (`crates/kiri/src/daemon/grpc.rs:1345-1361`).

**Aha:** the rewriter keeps the top-level bytes it does not understand, so a newer `SolveRequest` field passes through unchanged. A full protobuf decode into a generated Rust struct would drop every top-level field the local schema does not know about. Kiri would then silently strip a newer top-level hint or field. Because the rewrite copies raw slices for every top-level field except 3, 4 and 13, a newer top-level field survives.

The exporter sub-message is different. `pb_decode_exporter` reads its type and attributes, and `pb_encode_exporter` writes only those, so an unknown field inside `Exporter` is dropped. A new exporter attribute survives, because attributes are map entries that are decoded and re-encoded. The guarantee is: unknown top-level fields and unknown exporter attributes pass through; unknown sub-fields of `Exporter` do not. That holds while the exporter numbers and the attribute map stay stable.

## The BuildKit session

A BuildKit session is not the build. It is the side channel. Inside it, BuildKit calls back to the client for file synchronization (the context and any local `--local` directory), registry authentication, secrets, and Secure Shell (SSH) agent forwarding. The service names appear in the tests as `moby.filesync.v1.Auth/Credentials` and `fsutil.filesync.FileSync/DiffCopy` (`crates/kiri/src/daemon/grpc.rs:1967-1971`).

Kiri carries bytes; it does not implement the services. `session` sends 101, opens its own exec of `buildctl dial-stdio` inside the builder, then acts as an HTTP/2 client with one stream: `POST /moby.buildkit.v1.Control/Session` (`crates/kiri/src/daemon/grpc.rs:747-772`). It copies the `x-docker-expose-session-*` headers into that request, including repeated `x-docker-expose-session-grpc-method` headers, so BuildKit knows which services the client offers (`crates/kiri/src/daemon/grpc.rs:149-154`).

A gRPC message on this stream has a five-byte envelope: one compression flag byte, a 32-bit big-endian length, then the message. The bridge wraps each client read and unwraps each one from BuildKit (`crates/kiri/src/daemon/grpc.rs:948-958`, `crates/kiri/src/daemon/grpc.rs:897-918`). It opens a 1 MiB initial stream window and a 4 MiB connection window, and acknowledges `SETTINGS` and `PING` itself (`crates/kiri/src/daemon/grpc.rs:732-745`, `crates/kiri/src/daemon/grpc.rs:842-869`).

Kiri refuses three things here. A compressed session gRPC message is rejected, because the flag would need decompression in mid-stream (`crates/kiri/src/daemon/grpc.rs:897-901`). A message over 4 MiB is rejected (`crates/kiri/src/daemon/grpc.rs:903-905`). The deframer, the buffer that reassembles gRPC messages from `DATA` payloads, refuses a message larger than `MAX_FRAME_LIMIT` plus 65,536 bytes of headroom for one frame (`crates/kiri/src/daemon/grpc.rs:893-895`). The payloads are never interpreted, so credentials and secrets pass through unread.

Gzip is supported on `Solve` messages but not on session messages. A `Solve` frame with the gRPC compressed flag is decompressed, rewritten and recompressed (`crates/kiri/src/daemon/grpc.rs:960-990`). The session bridge refuses the same flag, because it would have to decompress every message in the middle of the stream.

## `LoadSession`: how a built image lands in the store

On the `docker` driver path, buildx expects the `moby` exporter to hand the image back to the client, which then loads it. Kiri has no such client in the builder container, so `LoadSession` supplies one target. This is what lets the `docker` driver work without a separate `default` builder. buildx's `default` builder is the implicit one that uses the engine's built-in BuildKit and carries no custom configuration; Kiri's `/grpc` route means no such builder is needed.

Kiri runs a small registry, the image mirror, as part of the daemon. It is read-only for normal image reads, and it lets a build use `FROM myapp:dev` for an image Kiri built or loaded and never pushed. A `LoadSession` is a one-shot push target added to that mirror, created when the proxy rewrites a `moby` exporter (`crates/kiri/src/daemon/mirror.rs:469-531`):

```rust
// crates/kiri/src/daemon/mirror.rs:480-530 (condensed)
impl LoadSession {
    pub fn new(engine: Arc<Engine>, target_tags: Vec<String>) -> LoadSession {
        let nonce = super::engine::random_hex(16);
        // ...
        LoadSession { nonce, slot }
    }
    pub fn add_tags(&self, extra: Vec<String>) {
        let mut tags = self.slot.target_tags.lock().unwrap_or_else(|e| e.into_inner());
        let mut seen: HashSet<String> = tags.iter().cloned().collect();
        for t in extra {
            if seen.insert(t.clone()) {
                tags.push(t);
            }
        }
    }
    /// Reference passed to BuildKit's `image` exporter (`push=true`).
    pub fn repo_ref(&self, endpoint: &str) -> String {
        format!("{endpoint}/load/{}/image:out", self.nonce)
    }
    pub fn committed_digest(&self) -> Option<String> {
        self.slot.committed_digest.lock().unwrap_or_else(|e| e.into_inner()).clone()
    }
}
```

The slot holds uploads, target tags and pins; a pin keeps a blob from being garbage-collected. The mirror's read-only path carries a secret token; the load path does not, because it uses a random 16-byte nonce and exposes no image reads. It deletes uncommitted blobs when the session drops (`crates/kiri/src/daemon/mirror.rs:393-468`). Nothing else authenticates the load path. `find_load_slot` accepts only a 32-hex nonce, and the nonce is 16 random bytes. A local process that learns the nonce and can reach the listener could push to it; the random nonce and the short lifetime are the protection.

The mirror listens on the host's loopback at port 47,391 (47,392 for a developer build), or an ephemeral port if that one is taken. On Linux it also binds the default bridge gateway, because containers reach the host there. The builder reaches it at the address `upload_endpoint` returns (`crates/kiri/src/daemon/mirror.rs:305-312`): `127.0.0.1` when the builder shares the host network; on Linux otherwise, the default bridge's gateway; and `198.19.248.254` on macOS. `198.19.248.254` is `HOST_ADDR`, the address containers reach as `host.docker.internal` (`crates/kiri/src/daemon/ports.rs:1677-1678`); it leads anywhere only from the macOS VM. On Linux, `mirror_host` falls back to `HOST_ADDR` when no bridge gateway exists. That is the address in the mirror URL.

BuildKit pushes a normal Docker Registry HTTP API V2 upload to that URL: blobs first, then the manifest. On the manifest `PUT`, `commit_load_manifest` reads the config digest, pins it and every layer, and writes one image record per target tag into the store (`crates/kiri/src/daemon/mirror.rs:1029-1108`):

```rust
// crates/kiri/src/daemon/mirror.rs:1029-1107 (condensed)
fn commit_load_manifest(engine: &Engine, slot: &LoadSlot, raw: &[u8]) -> io::Result<()> {
    // `manifest` is the pushed manifest, or the host platform's entry in an index.
    let config_digest = manifest["config"]["digest"].as_str()...to_owned();
    let config_bytes = engine.store.read_config(&config_digest)?;
    let config_json: Value = serde_json::from_slice(&config_bytes)?;
    let mut extra_pins = vec![engine.store.pin(&config_digest)];
    let mut layers = Vec::new();
    let mut used = vec![config_digest.clone()];
    for l in manifest["layers"].as_array().into_iter().flatten() {
        let digest = l["digest"].as_str()...to_owned();
        extra_pins.push(engine.store.pin(&digest));
        used.push(digest.clone());
        let path = engine.store.blob_path(&digest)?;
        let size = std::fs::metadata(&path)?.len();
        let media_type = l["mediaType"].as_str()...to_owned();
        layers.push(Layer { digest, size, media_type });
    }
    let target_tags = slot.target_tags.lock()...clone();
    let names = if target_tags.is_empty() { vec![config_digest.clone()] } else { target_tags };
    for name in &names {
        let img = kiri_image::archive::from_config(name.clone(), &config_digest, &config_json, layers.clone());
        engine.store.put_image(img)?;
    }
    *slot.committed_digest.lock()... = Some(config_digest);
    Ok(())
}
```

`config_digest` is the manifest's config digest, `config_json` is that config blob, `extra_pins` holds the pins for the config and layers, `layers` is the layer list built in the loop, `used` holds the digests the image references, and `target_tags` is the session's tag list. `from_config` builds an image record from a config digest, config JSON and layer list. The config digest is the digest of the image's config JSON, and it is the image identifier. BuildKit may push an Open Container Initiative (OCI) index that holds a manifest per platform plus attestation manifests, which carry build metadata such as a Software Bill of Materials (SBOM). The selector drops entries whose `vnd.docker.reference.type` is `attestation-manifest` and entries with `os` or `architecture` equal to `unknown`, then takes the entry matching `Platform::host_linux()`, or the first remaining image manifest. If none remains, the function returns `image index contains no runnable manifest` (`crates/kiri/src/daemon/mirror.rs:1036-1059`). An untagged build is stored under its config digest, not under a tag (`crates/kiri/src/daemon/mirror.rs:1095`). `prune_layers` then removes layer records the store no longer needs.

Here is where each path puts the image:

| Route | Mechanism | Destination |
|-------|-----------|-------------|
| classic `POST /build` | `buildctl --output type=docker,dest=-` | Kiri store, through the archive loader |
| `docker` driver `/grpc`, load | `moby`, `push=false` | rewritten to `image` push to the mirror; Kiri store through `LoadSession` |
| `docker` driver `/grpc`, `--push` | `moby`, `push=true` | rewritten to `image` push to the real registry; the registry, not Kiri |
| `docker-container` `kiri-build`, `default-load` | buildx `--load` | buildx sends it to Kiri's image load endpoint; Kiri store |
| `docker-container` `kiri-build`, `--push` | buildx `--push` | the registry, not Kiri |
| any other exporter | passed through | wherever it names |

`default-load=true` belongs to the `docker-container` builder. It makes buildx add `--load` by default, so a plain `docker build -t x .` on `kiri-build` sends the result to Kiri's `POST /images/load`, which writes it into the same store. Without that option, buildx requests no load, and the image stays in the builder cache. On the `docker` driver path the equivalent is the mirror rewrite, not `default-load`. The two routes are alternatives, not two steps of one build.

For the `docker` driver, the path looks like this. The diagram is logical. Kiri relays frames in two threads, one per direction. The `/session` stream is separate and not shown.

```mermaid
sequenceDiagram
    participant BX as buildx
    participant KD as Kiri daemon
    participant BK as BuildKit container
    participant MI as Image mirror in daemon
    participant ST as Kiri store
    BX->>KD: POST to grpc with h2c upgrade
    KD->>BX: 101 switching protocols
    KD->>BK: exec buildctl dial-stdio
    BX->>KD: HEADERS Control Solve then DATA SolveRequest
    KD->>KD: decode path and buffer request
    KD->>KD: rewrite exporter to image push mirror
    KD->>BK: rewritten SolveRequest
    BK->>MI: upload blobs and PUT manifest under load nonce
    MI->>ST: commit image with target tags
    BK->>KD: SolveResponse with mirror name and digest
    KD->>KD: rewrite image name and containerimage digest
    KD->>BX: rewritten SolveResponse
```

A numbered view of a load build through the `docker` driver:

1. buildx sends `POST /grpc` with `Upgrade: h2c`; Kiri answers 101.
2. Kiri opens `buildctl dial-stdio` in the builder. That exec is the transport for every frame after it.
3. buildx sends HEADERS for `/moby.buildkit.v1.Control/Solve`, then a DATA `SolveRequest` whose exporter is `moby` with `push=false`.
4. Kiri decodes the path, buffers the request, and rewrites the exporter to `image` with `push=true` and the mirror URL.
5. BuildKit builds, then pushes blobs and the manifest to the mirror under the nonce.
6. The mirror commits the image under the target tags into Kiri's store.
7. BuildKit returns a `SolveResponse` with the mirror name and digest.
8. Kiri rewrites `image.name` and `containerimage.digest` and forwards the response.

On this route, a `--push` build has no `LoadSession`, so no mirror commit happens. Kiri keeps BuildKit's digest in `containerimage.digest` and the real registry name in `image.name`.

The response rewrite hides the mirror. Buildx asks for `docker.io/library/demo:v1`; Kiri changes `image.name` back and sets `containerimage.digest` to the config digest, so `docker run` finds the image in Kiri (`crates/kiri/src/daemon/grpc.rs:992-1023`).

## The classic path: `POST /build` with `buildctl`

Without buildx, the daemon runs the build itself. `Options::parse` reads the query (`crates/kiri/src/daemon/builder.rs:793-953`). It reads tags, Dockerfile path, target, build arguments, labels, cache-from, platform, network mode, extra hosts, shared-memory size and ulimits. It refuses version 2 of the build API with a pointer to buildx:

```rust
// crates/kiri/src/daemon/builder.rs:834-839
fn parse(req: &Request) -> Result<Options, Error> {
    if req.query("version") == Some("2") {
        return Err(Error::BadRequest(
            "Kiri builds with the classic builder API (version 1): BuildKit sessions go to Kiri's builder through buildx (docker buildx use kiri-build)".into(),
        ));
    }
```

The request body is the build context. The code reads the first 512 bytes and sniffs the format (`crates/kiri/src/daemon/builder.rs:1174-1198`). An empty body is a tar with no entries, which is how an empty context arrives. A `ustar` magic or a V7 header with a valid octal checksum is also a tar. gzip, bzip2 and xz become `tar -x` with `-z`, `-j` or `-J`. Anything else is a bare Dockerfile (`docker build - < Dockerfile`), limited to 8 MiB (`crates/kiri/src/daemon/builder.rs:43-44`, `crates/kiri/src/daemon/builder.rs:1164-1171`). A zstd context is refused with a message that names the accepted formats (`crates/kiri/src/daemon/builder.rs:1191`).

The build command is assembled by `Options::argv` (`crates/kiri/src/daemon/builder.rs:893-952`):

```rust
// crates/kiri/src/daemon/builder.rs:894-950 (condensed)
let mut a = ["buildctl", "build", "--progress", "plain", "--frontend", "dockerfile.v0"].map(str::to_owned).to_vec();
// --opt filename, target, build-arg, label, image-resolve-mode=pull, platform,
// force-network-mode, add-hosts, shm-size, ulimit ...
if self.remote.is_none() {
    let (sub, _) = self.dockerfile.rsplit_once('/').unwrap_or(("", ""));
    a.extend(["--local".into(), format!("context={dir}/context"), "--local".into()]);
    a.push(if sub.is_empty() { format!("dockerfile={dir}/context") } else { format!("dockerfile={dir}/context/{sub}") });
}
a.push("--output".into());
a.push(if self.tags.is_empty() { "type=docker,dest=-".into() } else { format!("type=docker,\"name={}\",dest=-", self.tags.join(",")) });
```

`remote` is the `remote` query, a Git URL. When it is set, argv uses `--opt context=<url>` and `--opt filename=` and no `--local`; BuildKit fetches the context itself. When it is absent, Kiri sends the context it received. `dockerfile.v0` is the Dockerfile frontend, which turns a Dockerfile into BuildKit operations. The double quotes around `name=...` are literal characters in the argv element, not shell quoting: the daemon passes argv directly. BuildKit reads the `--output` value as comma-separated fields, and the quotes keep the whole name list in one field.

Standard error becomes progress lines and standard output becomes the image archive. `buildctl_run` reads both at once. A loader thread runs `kiri_image::archive::load` against Kiri's store, fed by a channel reader (`crates/kiri/src/daemon/builder.rs:1223-1288`). Progress goes to the client as Docker's JSON lines: `{"stream": "..."}`, then `{"aux": {"ID": ...}}`, then `Successfully built <12 hex>`, then one `Successfully tagged` line per tag (`crates/kiri/src/daemon/builder.rs:1103-1121`).

Kiri sends an interim `100 Continue` and a chunked `200 OK` before it reads the body (`crates/kiri/src/daemon/builder.rs:1091-1098`). The client's registry login arrives in `X-Registry-Config`. Kiri decodes the base64 JavaScript Object Notation (JSON), writes a `config.json` for `buildctl`, and sets `DOCKER_CONFIG`, the directory the Docker tools read logins from, to it in the builder (`crates/kiri/src/daemon/builder.rs:957-978`, `crates/kiri/src/daemon/builder.rs:1148-1154`). The context moves into the container through `copy_in`, which opens the engine's copy stream (`copy_op::IN`, `copy_flags::CHUNKED`), sends the tar through it, and waits for `CopyDone` (`crates/kiri/src/daemon/builder.rs:745-757`). The guest is the agent that owns the container's filesystem: the VM agent on macOS, the PID 1 agent on Linux.

If the client disconnects, the build loop notes it and sends `SIGINT` with `pkill -INT -f` to every process whose command line contains the build's work directory, because BuildKit cancels on `SIGINT` (`crates/kiri/src/daemon/builder.rs:1258-1263`). `POST /build/cancel?id=` does the same for a named `buildid` (`crates/kiri/src/daemon/builder.rs:1213-1220`).

```mermaid
flowchart TD
    A["CLI sends POST build"] --> B["sniff first bytes of context"]
    B --> C["unpack tar, compressed tar or Dockerfile into context"]
    C --> D["buildctl build dockerfile frontend"]
    D --> E["stderr progress as JSON lines"]
    D --> F["stdout docker archive"]
    F --> G["archive load into Kiri store"]
    G --> H["aux ID and tag events"]
    E --> I["CLI output"]
    H --> I
```

## Which builder plain `docker build` uses

buildx can point `docker build` at Kiri, and Kiri must be able to give Docker's own builder back. That is `buildwith.rs`. The CLI has three forms: `kiri build-with docker`, `kiri build-with kiri`, and `kiri build-with status`. The first two set the choice. The third only prints the current state (`crates/kiri/src/buildwith.rs:440-478`).

The state file is `build.json`. It keeps `with`, `auto`, and a `before` snapshot of what Kiri changed (`crates/kiri/src/buildwith.rs:192-197`, `crates/kiri/src/buildwith.rs:202-229`). Taking the builder writes two things:

```rust
// crates/kiri/src/buildwith.rs:217-228
let mut cfg = read_object(&self.config())?;
if !cfg["aliases"].is_object() {
    cfg["aliases"] = json!({});
}
if cfg["aliases"]["builder"] != "buildx" {
    cfg["aliases"]["builder"] = "buildx".into();
    write_json(&self.config(), &cfg)?;
}
// buildx's own format, as `docker buildx use --global` writes it.
let current = json!({"Key": self.context, "Name": self.builder, "Global": true});
write_bytes(&self.current(), current.to_string().as_bytes())?;
```

`aliases.builder = "buildx"` makes the Docker CLI hand `docker build` to buildx at all. The `current` file with `Global: true` makes buildx's current builder Kiri's, for Compose and `docker buildx build` too (`crates/kiri/src/buildwith.rs:8-13`). `give_back` restores the snapshot only where the value is still the one Kiri wrote, so a later `docker buildx use` by the user is not overwritten (`crates/kiri/src/buildwith.rs:234-272`).

A Docker context is a named connection to an engine. The `kiri` context points at Kiri's socket or pipe. `shadow` copies Kiri's builder instance file under that context's name, so `docker --context kiri build` uses the same node (`crates/kiri/src/buildwith.rs:159-190`). buildx keeps each builder as a JSON file under `~/.docker/buildx/instances`. `shadow` never replaces a builder of that name that is not a copy of Kiri's. A build through it uses the `docker-container` path: buildx's `--load` sends the result to `POST /images/load`, and `--push` sends it to the registry.

`builds.rs` registers the buildx builder, not the BuildKit container. It creates it with `docker buildx create --name kiri-build --driver docker-container --driver-opt default-load=true kiri` (`crates/kiri/src/builds.rs:490-491`). Without that option, a `docker-container` builder keeps what it builds to itself: `docker build -t x .` builds, but `docker run x` finds nothing. With it, buildx loads the result into Kiri through `POST /images/load`. The CLI output is short and explicit:

```rust
// crates/kiri/src/buildwith.rs:468-476
match (s["with"].as_str(), other) {
    (Some("kiri"), _) if !p.ready() => println!("docker build builds on Kiri once its builder `{builder}` is made (the window or `kiri setup` makes it while Kiri runs)"),
    (Some("kiri"), Some(o)) => println!("docker build and docker compose build run on Kiri, whatever docker context is in use; the images are in Kiri, not {o}. `kiri build-with docker` switches back"),
    (Some("kiri"), None) => println!("docker build and docker compose build run on Kiri (builder `{builder}`)"),
    (_, o) => println!(
        "docker build follows docker's context{}: on Kiri when docker uses Kiri. `kiri build` always builds on Kiri; `kiri build-with kiri` sends every build to Kiri",
        o.map(|o| format!(" ({o}'s builds stay {o}'s)")).unwrap_or_default()
    ),
}
```

On a machine with no other engine, Kiri selects itself (`auto`) and builds with Kiri. On a machine with OrbStack, Docker Desktop or another engine, the window asks once, and "Keep building with Docker" is the default (`crates/kiri/src/buildwith.rs:134-145`). The detection looks at known sockets and installed applications such as OrbStack, Docker Desktop, Rancher Desktop, Colima and Podman (`crates/kiri/src/buildwith.rs:352-395`). `kiri setup` is the setup command, and the Kiri window is the application front end.

## Build history for the Builds view

`builds.rs` reads BuildKit's own history through `docker buildx history`. The first rule protects the machine: only builders whose BuildKit container already exists on Kiri's engine are asked, because asking another would make buildx create one and pull the image, and asking a stopped one would wake the VM (`crates/kiri/src/builds.rs:1-8`, `crates/kiri/src/builds.rs:124-161`).

`list` asks every such builder and merges the results (`crates/kiri/src/builds.rs:165-181`):

```rust
// crates/kiri/src/builds.rs:165-181
pub fn list() -> io::Result<Vec<Value>> {
    let mut all = Vec::new();
    for b in builders()? {
        let Ok((out, _)) = buildx(&["history", "ls", "--builder", &b, "--format", "json"]) else { continue };
        for r in values(&out) {
            let id = r["ref"].as_str().unwrap_or_default().rsplit('/').next().unwrap_or_default().to_owned();
            all.push(json!({
                "builder": b, "id": id, "name": r["name"], "status": r["status"],
                "started": r["created_at"], "completed": r["completed_at"],
                "steps": r["total_steps"], "done": r["completed_steps"], "cached": r["cached_steps"],
            }));
        }
    }
    all.sort_by(|a, b| b["started"].as_str().cmp(&a["started"].as_str()));
    all.truncate(300);
    Ok(all)
}
```

`values` parses one JSON value per line, or several run together. The time handling has two forms. The list sorts `started` as text. That works because BuildKit writes Request for Comments (RFC) 3339 timestamps in one shape and one offset, so lexicographic order equals time order. A record with no `started` has `None`, which orders below `Some`; because the sort is descending, such records go last. The image-layer view needs a real comparison, so it calls `parse_unix` (`crates/kiri/src/daemon/time.rs:29-45`). `parse_unix` reads the year, month, day, hour, minute and second from fixed positions, ignores the fraction, and applies a `+` or `-` offset (`crates/kiri/src/daemon/time.rs:30-44`). It returns 0 when the string is not parseable.

The layer view uses that number. BuildKit dates every history line with the image's own time, cached steps included; Docker's old classic builder dated each step. A line dated more than 3,600 seconds before the image came from the base image; the hour is the margin the comment gives for "well before". `in_base` starts as `made > 0`, so a bad date turns the test off, and it becomes false at the first newer line because the base history is the prefix (`crates/kiri/src/builds.rs:351-371`):

```rust
// crates/kiri/src/builds.rs:356-370 (condensed)
let made = crate::daemon::time::parse_unix(config["created"].as_str().unwrap_or_default());
let mut sizes = manifest["layers"].as_array().into_iter().flatten().map(|l| (l["size"].as_u64().unwrap_or(0), l["digest"].clone()));
let mut rows = Vec::new();
let mut in_base = made > 0;
for h in config["history"].as_array().into_iter().flatten() {
    let empty = h["empty_layer"] == true;
    let (size, digest) = if empty { (0, Value::Null) } else { sizes.next().unwrap_or((0, Value::Null)) };
    let created = h["created"].as_str().unwrap_or_default();
    in_base = in_base && crate::daemon::time::parse_unix(created) < made - 3600;
    rows.push(json!({
        "by": h["created_by"].as_str().unwrap_or_default().trim_end_matches(" # buildkit"),
        "size": size, "digest": digest, "empty": empty, "created": created, "base": in_base,
    }));
}
```

The failure modes are deliberate. Without buildx the `buildx version` probe fails, and the function returns an empty list, not an error (`crates/kiri/src/builds.rs:153-161`). Without a Docker CLI, it reports `no docker CLI found (Kiri.app bundles one)`, because Kiri.app, the macOS application bundle, ships one (`crates/kiri/src/builds.rs:30-32`). A running build makes `history logs` follow it for ever, so `buildx_stderr_for` stops it after two seconds and kills its process group; on Windows it uses `taskkill /F /T` (`crates/kiri/src/builds.rs:60-106`).

BuildKit keeps each build record under a lease, a reference that keeps the record alive. `history rm` deletes the lease. The same `lease "ref_<id>": not found` error comes back for a record another request already removed and for one held by a running build, so a removal error counts as success only when the history no longer lists the build (`crates/kiri/src/builds.rs:393-416`). Builder and build identifiers are checked before they reach a command line, so a value starting with `-` or an identifier with a non-alphanumeric byte is refused as `not a build` (`crates/kiri/src/builds.rs:183-191`).

## The Cargo build script and the share key

This section is about the other meaning of "build". It is not part of the image build. `crates/kiri/build.rs` is the Cargo build script of the crate that also contains the image builder, and it embeds one secret for Kiri Share, the feature that runs Kiri's tunnels. It is nine source lines (`crates/kiri/build.rs:1-9`); the citation line inside the block is not source.

```rust
// crates/kiri/build.rs:1-9
//! Compiles the Kiri Share build key into official releases; the work is
//! in build_share_key.rs, which kiri-win's build script includes too.

include!("build_share_key.rs");

fn main() {
    println!("cargo:rerun-if-changed=build_share_key.rs");
    write_share_build_key();
}
```

A release build sets `KIRI_SHARE_BUILD_KEY=id:hex`, where `hex` is exactly 64 hexadecimal digits (`crates/kiri/build_share_key.rs:5-9`). The script writes `$OUT_DIR/share_build_key.rs`, which `share.rs` includes. Without the variable it writes `const BUILD_KEY: Option<(&str, [u8; 32], [u8; 32])> = None;`, so Kiri still builds and runs, and its tunnels simply show as unverified (`crates/kiri/build_share_key.rs:18-20`).

The key is stored masked. A 32-byte pad is derived from the identifier with `DefaultHasher`, so the same identifier always gives the same pad and the build stays reproducible. The key bytes are exclusive-ORed with that pad, and the pad is emitted beside the masked bytes:

```rust
// crates/kiri/build_share_key.rs:23-31 (condensed)
let mut pad = [0u8; 32];
for (i, chunk) in pad.chunks_mut(8).enumerate() {
    let mut h = DefaultHasher::new();
    (id, i, "kiri share pad").hash(&mut h);
    chunk.copy_from_slice(&h.finish().to_le_bytes());
}
let masked: Vec<u8> = key.iter().zip(pad).map(|(k, p)| k ^ p).collect();
let mut s = String::new();
writeln!(s, "const BUILD_KEY: Option<(&str, [u8; 32], [u8; 32])> = Some(({id:?}, {masked:?}, {pad:?}));").unwrap();
```

Because the pad ships beside the masked bytes, the masking is obfuscation only: it keeps the key from being a plain string in the binary, and the comment says it does not stop a determined reader (`crates/kiri/build_share_key.rs:8-9`). `masked` is a `Vec<u8>` in the build script, but `{masked:?}` writes it as a bracket list such as `[12, 7, …]` with 32 elements. In the generated file that is an array literal, so it matches the `[u8; 32]` in the declared tuple; the `Vec` itself never appears there. The key attests that a build is official, not a fork, for Share; it is not used for image builds. See [15-share.md](15-share.md).

## What is tested end to end

The build tests live in `tests/e2e.sh`, section `docker build (BuildKit in the VM)` (`tests/e2e.sh:1761-1795`). They run through the `docker-container` builder `$BX` that the script creates at the top, with `default-load`. The tested Dockerfile features are: `FROM`, `RUN`, `ARG` with `--build-arg`, `COPY` from the context, `CMD`, `LABEL`, `-f` for an alternate Dockerfile name, `--no-cache`, `--progress plain`, and a failing `RUN` that must report its exit code. Network steps are tested too: `apk add` must reach a package mirror, `/etc/resolv.conf` must carry Kiri's resolver and never `8.8.8.8`, and `nslookup` must resolve. Process limits are checked: a step must see unlimited core size and unlimited processes. Scale is checked with 65 layers, and an empty image from `scratch` must build and then fail at exec, not at mount. A cached rebuild must print `CACHED`.

Here is one concrete trace of a three-layer build through the classic path. The Dockerfile is:

```dockerfile
FROM alpine:3.20
RUN echo built > /built
COPY data.txt /data.txt
```

The three layers are the base image, the `RUN` layer and the `COPY` layer.

1. The CLI sends `POST /build?t=kiri-test/built` with the tar context as the body. `api.rs` routes it to `builder::build` (`crates/kiri/src/daemon/api.rs:268`).
2. `Options::parse` reads the tag and the default Dockerfile name. It does not see `version=2`.
3. The interim `100 Continue` and a `200 OK` chunked header go out before the body is read (`crates/kiri/src/daemon/builder.rs:1091-1098`).
4. `ensure_running` pulls BuildKit by the pinned digest if absent, creates `buildx_buildkit_kiri-build0`, writes `buildkitd.toml`, starts it and waits for `buildctl debug workers` (`crates/kiri/src/daemon/builder.rs:589-619`).
5. Kiri makes `/tmp/kiri-build/<8 hex>/context`, sniffs the body as tar, and copies it into the container through the guest copy protocol, adding two zero blocks so an unpadded archive ends correctly (`crates/kiri/src/daemon/builder.rs:1145-1182`).
6. `buildctl build --frontend dockerfile.v0 --local context=… --local dockerfile=… --output type=docker,"name=kiri-test/built:latest",dest=-` runs inside the builder (`crates/kiri/src/daemon/builder.rs:893-952`).
7. Standard error becomes `{"stream": …}` JSON to the client. Standard output, a Docker archive with three layers, loads into Kiri's store as it arrives (`crates/kiri/src/daemon/builder.rs:1223-1288`).
8. On success Kiri prunes unused layers, sends `{"aux": {"ID": "sha256:…"}}`, `Successfully built <12 hex>`, and `Successfully tagged kiri-test/built:latest` (`crates/kiri/src/daemon/builder.rs:1103-1121`).
9. The work directory is removed, the connection closes, and the builder pauses after 300 idle seconds.

The buildx routes produce the same store result for a load, but the layers travel through the mirror or the image load endpoint, not through `buildctl` standard output. A `--push` build goes to its registry and does not touch Kiri's store.

## Limits and known gaps

Kiri's build support is as wide as BuildKit's, because BuildKit does the work. The gaps are in what Kiri passes through and what it refuses at the edge.

| Limit | What happens |
|-------|--------------|
| Build API version 2 on `POST /build` | Refused with a message that names buildx (`crates/kiri/src/daemon/builder.rs:835-839`) |
| zstd-compressed build context | Refused; tar, gzip, bzip2 and xz are accepted (`crates/kiri/src/daemon/builder.rs:1191`) |
| Bare Dockerfile over 8 MiB | Refused (`crates/kiri/src/daemon/builder.rs:1164-1171`) |
| Dockerfile path outside the context | Refused, including Windows backslash traversal (`crates/kiri/src/daemon/builder.rs:824-831`) |
| Network mode other than host, none, default or bridge | Refused (`crates/kiri/src/daemon/builder.rs:853-857`) |
| Compressed session gRPC message | Refused (`crates/kiri/src/daemon/grpc.rs:897-901`) |
| More than 16 concurrent Solve streams | Refused (`crates/kiri/src/daemon/grpc.rs:53`, `crates/kiri/src/daemon/grpc.rs:492-498`) |
| `SolveRequest` over 16 MiB, or 32 MiB across one connection | Refused (`crates/kiri/src/daemon/grpc.rs:511-521`) |

The classic path has no session. It passes only the context and the Dockerfile to `buildctl`, so a Dockerfile that uses `RUN --mount=type=secret` or `RUN --mount=type=ssh` has no secret and no agent to mount (`crates/kiri/src/daemon/builder.rs:893-952`). Those features work on the buildx routes: the client's session carries the secret and SSH services, either over the `/session` stream on the `docker` driver or over the `dial-stdio` connection on the `docker-container` driver. The classic path also exports a single `type=docker` archive, so it produces one image, not a multi-platform one; multi-platform builds need `docker buildx build` with an `oci` or `image` output. Cache import is supported through `cachefrom` as `--import-cache type=registry,ref=…`, but the classic path exports no cache (`crates/kiri/src/daemon/builder.rs:944-946`). Build arguments with a null value are dropped, not passed empty (`crates/kiri/src/daemon/builder.rs:848-852`).

On the systemd side, `crates/kiri/tests/linux_unit.rs` has no build test. It checks only that the Linux units give containers Docker's process and core-size limits, with `TasksMax=infinity` (no task limit) and `Delegate=yes` (the unit delegates its cgroup subtree) (`crates/kiri/tests/linux_unit.rs:27-38`). Build steps inherit those limits, which is why the e2e test can assert unlimited limits inside a `RUN`.

## Aha: a hand-written HTTP/2 stack to watch one stream

**Aha:** Kiri writes its own HTTP/2 stack for one narrow job: to observe and rewrite BuildKit's control stream, not to be a web server.

Kiri implements HTTP/2 framing and HPACK by hand, with zero external crates, only to track BuildKit control streams (`crates/kiri/src/daemon/grpc.rs:1-9`). The obvious alternative is a full HTTP/2 stack such as `h2` or `hyper`. Kiri does not use one, and the trade is deliberate.

The proxy is not an HTTP/2 server. It never routes requests, never builds an application response, and never owns a stream state machine in the protocol sense. It is a byte pump with one narrow observation: decode the header block of each new stream, look for `:path`, and if the path is `/moby.buildkit.v1.Control/Solve`, buffer and rewrite the request and the reply. Every other frame is forwarded unchanged, and every field Kiri does not rewrite is forwarded as raw bytes. A full stack would force Kiri to terminate the connection, parse every frame into its own types, and re-encode it. That adds three risks: a protocol change in BuildKit, a gRPC extension Kiri's types miss, or a body larger than the stack's buffer policy could break a working build. It would also add an asynchronous runtime and a dependency surface to a daemon whose design removes every process and every piece of code between the client and the container.

The price is that Kiri enforces the bounds itself: frame size, header block size, continuation count, dynamic table size, decoded header size, concurrent Solve streams, request and response body size, and Huffman padding. It supports only the eight frame types BuildKit sends on these endpoints. That is a bounded limit, and the unit tests pin it: RFC 7541 Appendix C.4 decoding, an HPACK decode bomb, a continuation flood, a gzip-compressed Solve request, and a full HTTP/2 Solve exchange against a fake buildkitd (`crates/kiri/src/daemon/grpc.rs:1698-2272`). The wire-preserving rewriter follows the same rule: change the exporter, copy everything else, and future BuildKit fields survive without a code change.

## Source map

| File | Lines | What it holds |
|------|-------|---------------|
| `crates/kiri/src/daemon/builder.rs` | 1-2132 | Managed BuildKit container: image pin, create body, config, idle watch, staleness, `POST /build`, prune |
| `crates/kiri/src/daemon/grpc.rs` | 1-2272 | `POST /grpc` and `POST /session`, HTTP/2 frames, HPACK, protobuf rewriter, session bridge |
| `crates/kiri/src/daemon/mirror.rs` | 1-1699 | Image mirror as a registry, ephemeral `LoadSession`, manifest commit into the store |
| `crates/kiri/src/builds.rs` | 1-694 | Build history through `buildx history`, layer pairing, builder creation, JSON and base64 helpers |
| `crates/kiri/src/buildwith.rs` | 1-668 | Docker-versus-Kiri builder choice, aliases, buildx current builder, restore, CLI |
| `crates/kiri/build.rs` | 1-9 | Cargo build script entry |
| `crates/kiri/build_share_key.rs` | 1-48 | Compiles the share attestation key into the binary, masked |
| `crates/kiri/src/daemon/api.rs` | 268-272 | Routes `/build`, `/build/cancel`, `/build/prune`, `/grpc`, `/session` |
| `crates/kiri/src/daemon/http.rs` | 905-910 | The h2c upgrade response |
| `crates/kiri/src/daemon/time.rs` | 29-45 | RFC 3339 to Unix seconds |
| `tests/e2e.sh` | 1761-1795 | The end-to-end Dockerfile build checks |
| `crates/kiri/tests/linux_unit.rs` | 27-38 | Systemd unit limits; no build test |

## What to read next

- [04-docker-engine-api.md](04-docker-engine-api.md) for the full request routing and the `_ping` capability answer.
- [11-images-and-registries.md](11-images-and-registries.md) for the image store, manifests and layer records the build writes into.
- [10-networking-and-domains.md](10-networking-and-domains.md) for how the builder reaches registries and how build steps get Kiri's resolver.
- [15-share.md](15-share.md) for the attestation key that `build_share_key.rs` embeds.
- [18-security-model.md](18-security-model.md) for the privileged builder container and the mirror token.
- [19-build-test-release.md](19-build-test-release.md) for the release build and the test harness that runs `e2e.sh`.
