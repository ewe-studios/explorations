---
title: Architecture
---

# Architecture

Kiri is a container runtime for a desktop or a server. A user installs it on macOS, Linux or Windows and keeps the standard `docker` Command Line Interface (CLI), Compose and buildx. Kiri answers the Docker Engine Application Programming Interface (API) on a local socket, so no plugin and no wrapper is needed. On macOS and Windows the containers run on a Linux kernel, inside a Virtual Machine (VM) or inside the Windows Subsystem for Linux (WSL), version 2.

What a user runs is small. On macOS the Kiri app opens the window and a LaunchAgent, a per-user login service, keeps `kiri daemon`. On Linux a systemd unit runs the daemon, and `kiri ui` opens the window. On Windows `kiri-win.exe` serves the local endpoint, shows the window and starts the engine in WSL. No process exists per container: no runc, no shim and no second daemon.

The code is one Cargo workspace with eight members and one code base that reaches a Linux kernel in three ways. The workspace boundary sets one version, one edition and one profile set. The process boundary keeps a few long-lived processes. The protocol boundary puts cross-boundary bytes into two `no_std` libraries. The target boundary selects platform code at compile time. Inside these boundaries the code uses threads, mutexes and condition variables; there is no async runtime.

## 1. One workspace, eight members

```toml
[workspace]
resolver = "3"
members = ["crates/*", "xtask"]

[workspace.package]
version = "0.0.0"
edition = "2024"
license = "Apache-2.0"
publish = false
```

The glob `crates/*` matches the seven directories under `crates/`. `xtask` is named because it sits at the workspace root (`Cargo.toml:1-3`). The `[workspace.package]` table sets the fields once, and each crate writes `version.workspace = true`. The version is `0.0.0`, not a release number: the private release repository checks out the tagged commit and changes only the version line in `Cargo.toml`, from the tag (`RELEASES.md:19-24`). A checkout build reports `0.0.0` through `env!("CARGO_PKG_VERSION")` (`crates/kiri/src/daemon/mod.rs:310`).

The workspace sets lints in the manifest, not in each crate:

```toml
[workspace.lints.rust]
unsafe_op_in_unsafe_fn = "deny"
missing_debug_implementations = "warn"
```

This is `Cargo.toml:13-18`. The first entry raises a lint to a denial: an unsafe operation inside an `unsafe fn` needs its own `unsafe` block. It is a lint setting, not a language rule.

## 2. The members and their jobs

| Member | Kind | Job | Cargo dependencies | Dependents |
|--------|------|-----|--------------------|------------|
| `kiri` | binary | daemon, Docker Engine API, CLI, window and benchmarks | `kiri-image`, `kiri-proto`, `kiri-share-proto`, `kiri-vmm` on unix, plus external crates | ships to the user |
| `kiri-vmm` | library | boots the guest VM, or starts `kiri-init` on Linux | `objc2` family and `libc` | `kiri` |
| `kiri-init` | binary | Process Identifier 1 (PID 1) and agent in the guest, or the agent on a Linux host | `kiri-proto`, plus Linux archive crates | packed into the guest initramfs |
| `kiri-proto` | library, `no_std` | host to guest wire protocol | none | `kiri`, `kiri-init` |
| `kiri-image` | library | Open Container Initiative (OCI) references, registry pulls and the content-addressed blob store | `serde`, `sha2`, `tar`, `ureq`, `rustls`, root-cert crates | `kiri` |
| `kiri-share-proto` | library, `no_std` | wire protocol for `kiri share` and the Share edge, the public relay | `hmac`, `sha2` | `kiri`, `kiri-win` |
| `kiri-win` | binary | Windows front end: pipe API, WSL 2 carrier, window and tray | `kiri-share-proto`, plus Windows and Transport Layer Security (TLS) crates | ships to the user |
| `xtask` | build tool binary | builds the guest, kernel, host, apps and installers | none | the developer |

Three binaries ship to a user: `kiri`, `kiri-win`, and `kiri-init`, which ships inside the guest image rather than as a user command. `xtask` is the developer tool, and four members are libraries. `kiri-init` links into a small static guest binary and cannot carry the host's image code. Its image is the initial RAM filesystem (initramfs), the small root that the kernel unpacks before the data disk. `xtask` has no library dependencies; it runs `cargo` and `docker` as child processes.

`kiri-proto` is the only code that host and guest share, so it is `no_std` and has no dependencies:

```toml
[dependencies]

[lints]
workspace = true
```

The empty table is deliberate (`crates/kiri-proto/Cargo.toml:9-10`): every dependency would also enter the guest. The crate states its rules: `#![forbid(unsafe_code)]` and `#![cfg_attr(not(test), no_std)]` (`crates/kiri-proto/src/lib.rs:11-12`). `kiri-share-proto` follows with two small crates, both with `default-features = false` (`crates/kiri-share-proto/Cargo.toml:9-12`). `kiri-image` is the OCI client and blob store: a store keyed by the digest of each layer and manifest, not by tag.

## 3. The crate dependency graph

```mermaid
flowchart TD
    kiri["kiri binary"]
    vmm["kiri-vmm library"]
    proto["kiri-proto library no_std"]
    image["kiri-image library"]
    share["kiri-share-proto library no_std"]
    init["kiri-init binary"]
    win["kiri-win binary"]
    xt["xtask build tool"]

    kiri --> image
    kiri --> proto
    kiri --> share
    kiri -->|unix targets only| vmm
    init --> proto
    win --> share
```

Every arrow is a `path` dependency. The `kiri-vmm` arrow sits inside a target table:

```toml
[target.'cfg(unix)'.dependencies]
kiri-vmm = { path = "../kiri-vmm" }
```

`kiri-vmm` is unix-only because it has no Windows implementation. Its target tables hold `libc` for Linux and the `objc2` family for macOS (`crates/kiri-vmm/Cargo.toml:9-35`). The condition keeps a Windows build of `kiri` off the macOS Virtual Machine Monitor (VMM) driver.

One relationship is absent. `kiri-win` compiles `kiri` source files by `#[path]`, because there is no Cargo edge to draw: `kiri` has `src/main.rs`, no `src/lib.rs` and no `[lib]` target (`crates/kiri/Cargo.toml:1-7`). A binary crate cannot be imported. Section 11 examines the alternative.

## 4. The process model on each platform

```mermaid
flowchart TD
    subgraph MAC["macOS"]
        MDAEMON["kiri daemon process"]
        MUI["kiri ui window process"]
        MSOCK["unix socket docker.sock"]
        MVM["Virtual Machine with Virtualization.framework"]
        MAGENT["guest agent kiri-init as PID 1"]
        MCON["containers"]
        MUI -->|Docker Engine API| MSOCK
        MSOCK --> MDAEMON
        MDAEMON -->|virtio socket, guest dials port 1024| MVM
        MVM -->|contains| MAGENT
        MAGENT -->|starts| MCON
    end

    subgraph LINUX["Linux"]
        LDAEMON["kiri daemon process as root"]
        LUI["kiri ui window process"]
        LSOCK["unix socket docker.sock"]
        LAGENT["kiri-init root process"]
        LHOST["host kernel runs the containers"]
        LUI -->|Docker Engine API| LSOCK
        LSOCK --> LDAEMON
        LAGENT -->|dials h port sockets| LDAEMON
        LDAEMON -->|dials g port sockets| LAGENT
        LAGENT -->|starts on host kernel| LHOST
    end

    subgraph WIN["Windows"]
        WKEXE["kiri.exe"]
        WCLI["docker CLI"]
        WEXE["kiri-win.exe"]
        WPIPE["named pipe"]
        WSL["wsl.exe"]
        WBRIDGE["kiri bridge"]
        WENGINE["kiri daemon engine in WSL 2"]
        WCONT["containers on the WSL 2 kernel"]
        WKEXE -->|runs| WCLI
        WKEXE -->|forwards engine commands| WSL
        WCLI -->|Docker Engine API| WPIPE
        WPIPE --> WEXE
        WEXE -->|one long lived connection| WSL
        WSL -->|contains| WBRIDGE
        WBRIDGE --> WENGINE
        WENGINE -->|starts| WCONT
    end
```

### macOS

The LaunchAgent runs `kiri daemon` as the logged-in user. The daemon owns the VM and serves the API on a Unix socket (`crates/kiri/src/daemon/mod.rs:1-3`), by default `~/.kiri/run/docker.sock` (`crates/kiri/src/daemon/mod.rs:72-74`). The app starts `kiri ui` as a second process of the same binary; the window's engine thread is "a client of `kiri daemon`" (`crates/kiri/src/ui/mod.rs:1`, `crates/kiri/src/ui/mod.rs:227-228`).

`cargo xtask kernel` builds `guest/out/Image` and `cargo xtask guest` builds `guest/out/initramfs.cpio` (`docs/development.md:10-15`). The daemon passes both to Virtualization.framework. The kernel starts, `kiri-init` mounts the filesystems, and it dials the host on port 1024 (`crates/kiri-proto/src/lib.rs:18-19`). A container that reaches the daemon through the VM makes the agent dial host port 1036, and `serve_engine_api` carries that stream to the engine (`crates/kiri/src/daemon/engine.rs:2143-2145`). `07-vm-boot.md` follows every stage.

### Linux

`kiri daemon` needs root. `run` calls `ensure_linux_root` before it binds a socket (`crates/kiri/src/daemon/mod.rs:172-177`). The root socket is `/run/kiri/docker.sock`. A root daemon can also bind the invoking user's home socket when `HOME` is theirs, and grants that user access through `SUDO_UID` (`crates/kiri/src/daemon/mod.rs:282-284`). On macOS the user's own daemon uses the home path; the home path is not a root Linux path.

There is no VM. `kiri-vmm` switches to its `process` module, which starts `kiri-init` with `std::process::Command` (`crates/kiri-vmm/src/process.rs:116`, `crates/kiri-vmm/src/process.rs:145`). Before the spawn, that module creates a private directory `/run/kiri-agent-<pid>-<n>` with mode 0700, owned by root; `<pid>` is the daemon's process id and `<n>` a counter, because the directory exists before the agent has a pid (`crates/kiri-vmm/src/process.rs:65-68`, `crates/kiri-vmm/src/process.rs:119-123`). Inside it, each port has one socket:

- `h<port>.sock`: the host side. The daemon binds it, and the agent dials it. Ports are the control port 1024, host-bound services 1026, the Secure Shell agent 1027, outbound container Transmission Control Protocol (TCP) 1038, and Domain Name System relay 1037 (`crates/kiri/src/daemon/engine.rs:2136-2150`; `crates/kiri/src/daemon/ports.rs:1680`, `crates/kiri/src/daemon/ports.rs:2623`).
- `g<port>.sock`: the agent side. The agent binds it, and the daemon dials it. Ports are published-port relay 1025, framed relay 1030, User Datagram Protocol relay 1029, copy 1028 and device 1040 (`crates/kiri/src/daemon/ports.rs:32-38`; `crates/kiri-proto/src/lib.rs:268`, `crates/kiri-proto/src/lib.rs:273`, `crates/kiri-proto/src/lib.rs:282`).

The first connection is the agent's control dial to `h1024.sock`, which produces `Event::GuestConnected` and becomes the `kiri-proto` control stream (`crates/kiri-vmm/src/process.rs:125-131`). The daemon starts the other `h` listeners when it calls `listen`. The agent binds its `g` listeners just after the control dial; the daemon's `Connector::connect` waits up to two seconds for one to appear (`crates/kiri-vmm/src/process.rs:247-258`). The directory and every socket live until the guest is retired: `retire` waits for the process, then removes the directory (`crates/kiri-vmm/src/process.rs:184-205`). A new agent gets a new directory, so a late connection cannot reach the next one. A watcher thread polls the child every 100 ms and sends `Event::Stopped` when it exits, which starts the engine's recovery (`crates/kiri-vmm/src/process.rs:84-105`).

The daemon also binds `docker.container.sock`, derived from its own name by `caller::container_socket` (`crates/kiri/src/daemon/caller.rs:49-53`). When a container asks to mount the daemon's socket, `binds.rs` redirects the mount to this file (`crates/kiri/src/daemon/binds.rs:560-570`). A separate listener accepts it with `Caller::Container` (`crates/kiri/src/daemon/mod.rs:250-255`, `crates/kiri/src/daemon/mod.rs:421-423`). The caller tag comes from the listening socket, never from anything the client says (`crates/kiri/src/daemon/caller.rs:1-24`).

### Windows

`kiri.exe` is the Windows build of the `kiri` CLI. It runs Docker's own commands through the `docker` CLI, and forwards the engine's commands (`k8s` for Kubernetes, `machine`, `diag`, `usb`, `domains`, `registry`, `scan`, `storage`) into WSL with `wsl.exe` (`crates/kiri/src/wsl.rs:19-23`, `crates/kiri/src/main.rs:336-340`). It does not serve the API.

`kiri-win.exe` serves the API and owns the window and tray. It creates a message-mode named pipe `\\.\pipe\kiri` (`crates/kiri-win/src/serve.rs:76-90`; `crates/kiri-win/src/pipe.rs:1-6`). The docker CLI reaches it when the `Kiri (WSL2)` context is current; that context's endpoint is `npipe:////./pipe/kiri`, which `kiri-win` writes and repairs, making it current when no other context is set (`crates/kiri-win/src/engine.rs:918-1004`). `kiri-win` keeps one long-lived `wsl.exe -u root -- kiri bridge`; each pipe connection becomes a connection id inside it, and a new bridge starts only when none answers.

The bridge is a framed multiplexer, and its frames travel on the child's stdin and stdout. A frame has a 9-byte header, kind, connection id (32-bit big-endian) and length (32-bit big-endian), then data. `OPEN` starts a stream, `DATA` carries bytes, `EOF` half-closes, `CLOSE` ends both ways, `ACK` returns credit, `NOTE` is a log line and `PING` checks connection 0. Each connection has a 4 MiB flow-control window (`crates/kiri/src/bridge.rs:43-76`). The bridge opens one Unix socket to the daemon per connection id and copies bytes both ways (`crates/kiri/src/bridge.rs:1-8`). If the daemon is not up, the bridge starts it once for all waiting connections with `/usr/local/bin/kiri-start` or `systemctl start kiri` (`crates/kiri/src/bridge.rs:24-40`, `crates/kiri/src/bridge.rs:99`).

The pipe and the bridge keep half-closes that a TCP stream through WSL's localhost relay loses, and `docker run` and `attach` depend on them (`crates/kiri-win/src/main.rs:1-6`). The installer's login shortcut starts `kiri-win` with `--background` (`crates/kiri-win/src/main.rs:8-11`).

### The Virtual Machine boundary

`kiri-vmm` gives the daemon one interface on both macOS and Linux. `Config` holds the processors, memory, kernel, initial RAM disk (initrd), command line, console, agent port, data disk, shared folders, Rosetta tag and network card address (`crates/kiri-vmm/src/apple.rs:29-50`). `Event` is `GuestConnected` with the guest connection, the agent's control stream, or `Stopped` with an optional reason (`crates/kiri-vmm/src/apple.rs:52-58`). `Vm` offers `start`, `next_event`, `on_stop`, `force_stop`, `is_running`, `retire`, `listen(port, handler)`, `connect(port)` and `connector()`; a `Handler` receives each agent connection (`crates/kiri-vmm/src/apple.rs:142-368`). The macOS module uses Virtualization.framework; the Linux module uses `Command` and Unix sockets (`crates/kiri-vmm/src/process.rs:1-4`). Above the interface the daemon sees the same types and byte stream. Below it the container start differs: the guest agent calls `clone3` in the VM on macOS, and on the host kernel on Linux.

## 5. One request, end to end

Take `docker run -d alpine`, with `alpine` already in the local store. It makes two API calls, and each does its protocol work on one control stream.

1. The client sends `POST /containers/create`. `api::serve` reads it with `http::read_request_with_timeout` (`crates/kiri/src/daemon/api.rs:24-28`; `crates/kiri/src/daemon/http.rs:155`).
2. `route` (`crates/kiri/src/daemon/api.rs:147`) calls `create_by` (`crates/kiri/src/daemon/api.rs:2856`), which parses the request and calls `Engine::create` (`crates/kiri/src/daemon/engine.rs:3888`).
3. `Engine::create` ensures each layer is in the guest with `ensure_layers` and `VmLink::send_layer` (`crates/kiri/src/daemon/engine.rs:3893`; `crates/kiri/src/daemon/vmlink.rs:627`). That writes `Msg::LayerBegin`, then the raw blob, and waits for `Msg::LayerStored`; the agent's loop calls `layers::receive` and answers (`crates/kiri-init/src/linux/agent.rs:500-503`). The engine records the container; the reply is `201`.
4. The client sends `POST /containers/<id>/start`. `route` (`crates/kiri/src/daemon/api.rs:339-352`) calls `Engine::start` (`crates/kiri/src/daemon/engine.rs:3982`), then `start_inner` and `start_on_vm` (`crates/kiri/src/daemon/engine.rs:3986`, `crates/kiri/src/daemon/engine.rs:4037`).
5. `start_on_vm` calls `VmLink::run` (`crates/kiri/src/daemon/vmlink.rs:638`), which encodes `Msg::Run` and waits for `Msg::Started` or `Msg::Error`.
6. The agent's `poll()` loop (`crates/kiri-init/src/linux/agent.rs:177`) decodes `Msg::Run(spec)` (`crates/kiri-init/src/linux/agent.rs:505`) and calls `container::spawn`, which does the `clone3`. It answers `Msg::Started` with the process id (`crates/kiri-init/src/linux/agent.rs:531`); the start reply is `204`.
7. Later the agent sends `Msg::Output` (`crates/kiri-init/src/linux/agent.rs:411`) and `Msg::Exited` (`crates/kiri-init/src/linux/agent.rs:1365`). `VmLink`'s reader calls the engine's `on_event` (`crates/kiri/src/daemon/engine.rs:3179`): `Event::Output` goes to each attached client and to the container log, and `Event::Exited` records the code and calls `notify_all`. A later `docker wait` wakes with the code; `docker logs -f` reads the log.

## 6. The concurrency model

There is no async runtime. The import line lists the whole vocabulary:

```rust
use std::sync::{Arc, Condvar, Mutex, MutexGuard, OnceLock, Weak};
use std::time::{Duration, SystemTime, UNIX_EPOCH};
```

This is `crates/kiri/src/daemon/engine.rs:12-13`. `Arc` shares the engine, `Mutex` protects state, and `Condvar` wakes waiters. `OnceLock` holds process-wide singletons, and `Weak` holds the engine's own weak self-reference, the `me` field.

The engine puts the state and its notifier side by side (four fields of a larger struct):

```rust
    pub store: Store,
    pub networks: Mutex<Networks>,
    state: Mutex<State>,
    changed: Condvar,
```

This is `crates/kiri/src/daemon/engine.rs:1652-1655`. `Store` is the image store, `Networks` the network table, `State` the container records, `Status` a container's running state and `Error` the engine's error type. The excerpt omits `me: OnceLock<Weak<Engine>>`, `layers: Mutex<()>` and `saving: Mutex<()>` (`crates/kiri/src/daemon/engine.rs:1656-1681`). A mutex of the unit type `()` is a lock with no data.

The daemon puts each connection on its own Operating System (OS) thread:

```rust
        let spawned = std::thread::Builder::new().name("kiri-api".into()).spawn(move || {
            let _permit = permit;
            // Checked here, not in the accept loop: a slow user lookup holds up
            // this connection only.
            #[cfg(target_os = "linux")]
            let Ok(_seat) = admit_connection_for(&gate, &conn, pinned, &container_engine) else {
                return;
            };
            serve(conn);
        });
        if let Err(e) = spawned {
            diag::error!("cannot start a connection thread", error = e);
        }
```

This is `crates/kiri/src/daemon/mod.rs:646-659`. `permit` is a slot in a connection cap. `_seat` is an `access::Seat`, the record the Linux group gate returns for an admitted peer; dropping it stops watching that peer (`crates/kiri/src/daemon/access.rs:1187-1197`). `gate` is that gate, and `pinned` holds peer credentials captured at accept. A failed spawn is logged, and the permit drops with the closure, so no slot leaks.

The pool is chosen by the listener, not the peer. Each `accept` call takes a `Caller` chosen where the listener was made: `Host` for the daemon socket, `Wsl(name)` for `/mnt/wsl/kiri/sockets/<name>/docker.sock`, the socket the daemon makes for each integrated WSL distro, and `Container` for `docker.container.sock` (`crates/kiri/src/daemon/mod.rs:456-477`, `crates/kiri/src/daemon/mod.rs:563-568`, `crates/kiri/src/daemon/mod.rs:847-871`). `open_conns_for(&who)` returns the matching cap, and `serve_each_inner` takes the permit before the thread starts (`crates/kiri/src/daemon/mod.rs:618-631`). `admit_connection_for` then verifies the peer against the group; it does not choose the pool. `MAX_HOST_OPEN_CONNS` is 512 and `MAX_CONTAINER_OPEN_CONNS` is 128 (`crates/kiri/src/daemon/mod.rs:483-488`); host and WSL callers share the larger pool.

The cost is concrete: each connection holds a thread with a stack reservation, a kernel task and a scheduler slot. A blocked thread costs no Central Processing Unit (CPU) time, but a wake costs one context switch. When either pool is full, the daemon closes the new connection (`crates/kiri/src/daemon/mod.rs:625-631`). The benefit is blocking code with no executor to debug.

Panics do not unwind in a built binary: the release and dev profiles set `panic = "abort"` (`Cargo.toml:24`, `Cargo.toml:39-40`), so a lock cannot be poisoned there. Cargo leaves test builds unwinding, so a test panic can poison a lock; the `unwrap_or_else` in the wait loop serves that case.

**Aha:** One condition variable notifies every state change, so `docker wait` blocks without polling. The engine states the rule in its header: "Every state change notifies one condition variable, which is what `wait` blocks on" (`crates/kiri/src/daemon/engine.rs:4-6`). The wait is a loop over the shared state (abridged; `self.lock()` returns a guard on `State`, and `resolve` maps an id or name to the id):

```rust
    pub fn wait(&self, key: &str, condition: &str) -> Result<i32, Error> {
        let mut st = self.lock();
        let id = resolve(&st, key)?;
        let exits_before = st.containers.get(&id).map_or(0, |c| c.exits);
        loop {
            match st.containers.get(&id) {
                None => {
                    let code = st.removed.iter().find(|(r, _)| *r == id).map_or(0, |(_, c)| *c);
                    return Ok(code);
                }
                Some(c) => match condition {
                    "removed" => {}
                    "next-exit" if c.exits > exits_before => return Ok(c.exit_code),
                    "next-exit" => {}
                    _ if c.status != Status::Running => return Ok(c.exit_code),
                    _ => {}
                },
            }
            st = self.changed.wait(st).unwrap_or_else(|e| e.into_inner());
        }
    }
```

This is `crates/kiri/src/daemon/engine.rs:5110-5131`. The `condition` string is the API's wait mode, `removed` or `next-exit`; any other value means "not running". `changed.wait(st)` releases the mutex while the thread sleeps. A state change is made, and `notify_all` is called, while that same mutex is held (`crates/kiri/src/daemon/engine.rs:5941`). A waiter therefore either sees the new state in its test before it waits, or is already inside `wait` with the mutex released. There is no third case, so no wakeup is lost. The sleeping thread uses no CPU, and `docker wait` needs no polling timer. The engine has one condition variable for all state, so every change must call `notify_all`; a targeted wake would need one variable per container and a map to find it.

## 7. The module tree of `crates/kiri/src`

The tree is selected; `...` marks a directory with more modules than shown. Rust allows `usb.rs` beside `usb/`, and `guest.rs` beside `guest/`.

```
crates/kiri/src/
├── main.rs          usage and dispatch
├── daemon/
│   ├── mod.rs       sockets and accept loop
│   ├── api.rs       routes and handlers
│   ├── http.rs      request parsing and replies
│   ├── engine.rs    container state
│   ├── time.rs      time helpers, mounted by kiri-win
│   ├── binds.rs     bind mounts and container socket
│   ├── ports.rs     published ports and relays
│   ├── network.rs   networks and addresses
│   ├── volumes.rs   named volumes
│   ├── storage.rs   the data folder
│   ├── pulls.rs     client pull sharing
│   └── ...
├── ui/
│   ├── mod.rs       the window's engine thread
│   ├── mac.rs       AppKit and WebKit
│   ├── gtk.rs       the Linux window
│   ├── assemble.rs  the page, shared with kiri-win
│   ├── lang.rs      window language, shared with kiri-win
│   └── ...
├── diag/
│   ├── mod.rs       one log line per event
│   ├── redact.rs    credential removal
│   └── report.rs    crash reports
├── usb.rs           kiri usb
├── usb/             helper.rs, mac.rs, sysfs.rs, usbip.rs
├── guest.rs         one running guest
├── guest/disk.rs    guest disk image
├── appwatch.rs      deleted program watch
├── bench.rs         benchmarks
├── boot.rs          boot timing
├── bridge.rs        the WSL 2 bridge
├── builds.rs        build history
├── buildwith.rs     builder choice
├── cli_pins.rs      bundled CLI versions
├── client.rs        the daemon client
├── docker.rs        Docker commands
├── dockerctx.rs     docker context choice
├── doctor.rs        install health check
├── domains_cli.rs   domain router ports
├── flavor.rs        Kiri Dev test install
├── hostaccess.rs    Linux host setup
├── hostrelay.rs     WSL host relay
├── images.rs        raw image commands
├── import.rs        import from other engines
├── k8s.rs           single-node Kubernetes
├── kubeconfig.rs    Kubernetes client context
├── machine.rs       Linux machines
├── registry_cli.rs  registry settings
├── run.rs           guest without daemon
├── scan.rs          vulnerability scans
├── scan_cli.rs      terminal scans
├── setup.rs         macOS setup
├── setup_win.rs     Windows setup
├── share.rs         public addresses
├── stale.rs         older kiri on PATH
├── storage_cli.rs   storage and reclaim
├── tools.rs         bundled tools
├── update.rs        update install
├── vm_cli.rs        VM network settings
└── wsl.rs           commands forwarded by WSL
```

The `#[cfg]` attributes prune modules by target: `mod daemon` is `#[cfg(unix)]` (`crates/kiri/src/main.rs:38-39`), `mod ui` needs macOS or the Linux `window` feature (`crates/kiri/src/main.rs:104-105`), and `mod dockerctx` needs a window target or a test build (`crates/kiri/src/main.rs:52-54`).

## 8. The engine's subsystems and their boundary

- Networking (`crates/kiri/src/daemon/network.rs`): the daemon keeps network records, address pools and attachments, and the guest agent builds the bridge and virtual Ethernet pairs with rtnetlink messages, on the VM kernel or the host kernel. `10-networking-and-domains.md`.
- Ports (`crates/kiri/src/daemon/ports.rs`): each `-p` binding gets a host listener; on macOS the connection goes over the VM network to a forwarded guest port or a virtio socket (vsock) relay, and on Linux the kernel forwards non-loopback traffic while the daemon relays loopback with `splice`. `10-networking-and-domains.md`.
- Volumes (`crates/kiri/src/daemon/volumes.rs`): a named volume is a directory at `/var/lib/kiri/volumes/<name>/_data` (`crates/kiri/src/daemon/volumes.rs:1-15`), on the guest data disk on macOS and the host store on Linux and WSL; a bind mount is a virtiofs share on macOS and a host path elsewhere. `12-storage-and-binds.md`.
- Storage (`crates/kiri/src/daemon/storage.rs`): the image store root is a host folder chosen in Settings, while macOS also has the VM data disk for unpacked layers and volumes; the daemon reports, moves and recovers the folder. `12-storage-and-binds.md`.
- Pulls (`crates/kiri/src/daemon/pulls.rs`): the daemon pulls and pushes on the host through `kiri-image`, shares one pull between clients, then streams each layer to the guest once for the agent to unpack. `11-images-and-registries.md`.

## 9. The build profiles

```toml
[profile.release]
opt-level = 3
lto = "fat"
codegen-units = 1
panic = "abort"
# Debug info goes, function names stay: crash reports' backtraces
# (`crate::diag`) then name the functions instead of bare addresses.
strip = "debuginfo"

[profile.fast]
inherits = "release"
lto = "off"
codegen-units = 16
incremental = true

[profile.dev]
panic = "abort"
```

This is `Cargo.toml:20-40`. `opt-level = 3` asks for the strongest optimisation. `lto = "fat"` runs the optimiser over all code generation units together, dependencies included; `codegen-units = 1` puts each crate in one unit, so the optimiser sees the whole crate. The result is the smallest and fastest binary, and the slowest build.

`panic = "abort"` removes the unwinding tables and landing pads, and the dev profile sets it too, so a developer sees the shipping behaviour.

`strip = "debuginfo"` keeps the symbol table and drops debug information, so a crash backtrace names functions instead of bare addresses (`Cargo.toml:25-26`). `strip = "symbols"` would remove the table too, leaving numbers that need the matching binary. The cost is no source line numbers in a panic message.

`[profile.fast]` disables the two settings that serialise the build, fat link time optimisation (LTO) and one code generation unit, and sets 16 units with incremental compilation. The `xtask` comment measures the result: "a rebuild after an edit takes seconds" (`xtask/src/main.rs:42-45`). Feature apps (`cargo xtask app-dev`, `linux-dev`, `windows-dev`) use it; nothing that ships does.

## 10. The `window` feature on Linux

```toml
[target.'cfg(target_os = "linux")'.dependencies]
gtk = { version = "0.18", optional = true }
webkit2gtk = { version = "2.0", optional = true, features = ["v2_40"] }
javascriptcore-rs = { version = "1", optional = true }

[features]
window = ["dep:gtk", "dep:webkit2gtk", "dep:javascriptcore-rs"]
```

This is `crates/kiri/Cargo.toml:44-57`. The crate has one binary target, `kiri`, and the feature changes what it contains. Without the feature, the Linux build is one static engine and CLI with no GTK, WebKitGTK or JavaScriptCore. With `--features window`, the same source and target include the GTK window code (`crates/kiri/src/ui/gtk.rs`). The Linux package builds that variant and installs the binary as `/usr/lib/kiri/kiri-window` (`packaging/linux/build.sh:10-12`, `packaging/linux/build.sh:95-97`). The member is therefore one binary crate with two builds, not two crates.

`kiri ui` without the feature looks for that file and calls `exec`, so the window replaces the current process (`crates/kiri/src/main.rs:536-553`). `kiri-lite`, the engine-only package, and the arm64 packages ship no window.

The engine runs as root on a Linux host and inside containers and minimal systems (`crates/kiri/src/daemon/mod.rs:122-131`). GTK and WebKitGTK need a display, carry version constraints and add a security surface to a root process; a headless server needs none of it. macOS needs no flag: its window is part of the `kiri` binary, with `objc2`, `objc2-app-kit` and `objc2-web-kit` on the `macos` target (`crates/kiri/Cargo.toml:34-42`), and AppKit and WebKit are system frameworks.

## 11. The shared-files pattern between `kiri` and `kiri-win`

To mount a module is to compile a source file into another crate with `#[path]`. `kiri-win` mounts selected files of `kiri`, and one of `kiri-image`:

```rust
#[cfg(windows)]
#[path = "../../kiri/src/flavor.rs"]
mod flavor;
#[cfg(windows)]
#[path = "../../kiri-image/src/roots.rs"]
#[allow(dead_code)]
mod roots;
#[cfg(windows)]
#[path = "../../kiri/src/share.rs"]
#[allow(dead_code)]
mod share;
```

This is `crates/kiri-win/src/main.rs:106-116`. The set also holds `ui/assemble.rs`, `ui/lang.rs`, `hostrelay.rs`, `dockerctx.rs`, `builds.rs`, `buildwith.rs`, `appwatch.rs`, `daemon/time.rs` and `import.rs` (`crates/kiri-win/src/main.rs:21-158`). `roots.rs` is the trust-root file; both binaries compile it, so both trust the same roots, including a company root the system trusts (`crates/kiri-image/src/roots.rs:1-8`).

The cause is that `kiri` is a binary with no library target, so Rust offers no import (`crates/kiri/Cargo.toml:1-7`). A library crate would force a public API for every module. A copied file would drift silently. `#[path]` compiles the original in the consuming crate, so the compiler type-checks it there and fails when the original stops compiling.

The costs are real. Every mounted file is compiled twice. A mounted file sees a different crate root and can use only items that `kiri-win` declares. `share.rs` explains its arrangement: in `kiri`, `main.rs` aliases `kiri_image::roots` as `crate::roots` (`crates/kiri/src/main.rs:3-6`); in `kiri-win`, `roots.rs` is mounted directly as `crate::roots`, so "the same file compiles unchanged" (`crates/kiri-win/src/main.rs:101-112`). `#[path]` inside an inline module resolves from that module's directory, so `kiri-win` mounts `daemon/time.rs` at the top level as `daemon_time` and re-exports it inside `mod daemon` (`crates/kiri-win/src/main.rs:91-98`). `kiri-win` must also declare what the mounted files need, such as the certificate crates for `roots.rs` (`crates/kiri-win/Cargo.toml:13-22`).

The pattern buys identity. The Windows window assembles the same page as the macOS window, and the Share tab runs the same client, attestation library and trust roots. Attestation is proof that a Share client is an official build, made with a compiled-in build key. A bug fixed in one mounted file is fixed on both platforms in one commit.

## 12. Where to start reading the code

1. `crates/kiri/src/main.rs:343` — `main`; follow the `Command` enum through `parse` (`crates/kiri/src/main.rs:260-341`).
2. `crates/kiri/src/daemon/mod.rs:172` — `run`, the daemon start sequence.
3. `crates/kiri/src/daemon/api.rs:24` — `serve`, then `route` at `crates/kiri/src/daemon/api.rs:147`.
4. `crates/kiri/src/daemon/engine.rs:1884` — `Engine::boot`, then `start` at `crates/kiri/src/daemon/engine.rs:3982`.
5. `crates/kiri-proto/src/lib.rs:69` — `Msg`, the host to guest vocabulary.
6. `crates/kiri-vmm/src/lib.rs:1` — the `apple` and `process` modules.
7. `crates/kiri-init/src/linux/agent.rs:177` — the agent's poll loop.
8. `crates/kiri-win/src/main.rs:1` — the Windows front end.
9. `xtask/src/main.rs:155` — the task dispatch.

## Source map

| Claim | Source |
|-------|--------|
| workspace members and version | `Cargo.toml:1-11`; `RELEASES.md:19-24` |
| workspace lints | `Cargo.toml:13-18` |
| release, fast and dev profiles | `Cargo.toml:20-40` |
| `kiri` dependencies and window feature | `crates/kiri/Cargo.toml:9-57` |
| window build and install | `packaging/linux/build.sh:10-12` |
| `kiri-vmm` interface | `crates/kiri-vmm/src/apple.rs:29-368` |
| Linux agent start and sockets | `crates/kiri-vmm/src/process.rs:65-233` |
| protocol and share crates | `crates/kiri-proto/Cargo.toml:9-10`; `crates/kiri-share-proto/Cargo.toml:9-12` |
| `kiri-init` and `kiri-win` dependencies | `crates/kiri-init/Cargo.toml:9-10`; `crates/kiri-win/Cargo.toml:9-38` |
| module gating | `crates/kiri/src/main.rs:1-158` |
| daemon socket path and root rule | `crates/kiri/src/daemon/mod.rs:1-131` |
| caps, pool choice and spawn failure | `crates/kiri/src/daemon/mod.rs:456-488`; `crates/kiri/src/daemon/mod.rs:618-659` |
| container socket and caller tag | `crates/kiri/src/daemon/caller.rs:1-53` |
| request path | `crates/kiri/src/daemon/api.rs:147-352`; `crates/kiri/src/daemon/engine.rs:3888-4060` |
| engine fields and lock vocabulary | `crates/kiri/src/daemon/engine.rs:12-13`; `crates/kiri/src/daemon/engine.rs:1652-1681` |
| `docker wait` loop and notify | `crates/kiri/src/daemon/engine.rs:5110-5131`; `crates/kiri/src/daemon/engine.rs:5941` |
| engine event handler | `crates/kiri/src/daemon/engine.rs:3179` |
| bridge framing | `crates/kiri/src/bridge.rs:43-76` |
| Windows pipe and context | `crates/kiri-win/src/serve.rs:76-90`; `crates/kiri-win/src/engine.rs:918-974` |
| Windows mounts | `crates/kiri-win/src/main.rs:1-158` |
| volume path | `crates/kiri/src/daemon/volumes.rs:1-15` |
| guest agent loop | `crates/kiri-init/src/linux/agent.rs:177-560` |
| kernel and initramfs build | `docs/development.md:10-15` |
| task list | `xtask/src/main.rs:1-35` |

## What to read next

Read [02-cli-dispatch.md](02-cli-dispatch.md) for the argument parser, [03-daemon-lifecycle.md](03-daemon-lifecycle.md) for start and stop, and [04-docker-engine-api.md](04-docker-engine-api.md) for the routes. Read [05-engine-container-model.md](05-engine-container-model.md) for the engine state, and [06-guest-wire-protocol.md](06-guest-wire-protocol.md) with [08-guest-pid1.md](08-guest-pid1.md) for the protocol ends. Read [07-vm-boot.md](07-vm-boot.md) and [09-container-start.md](09-container-start.md) for the measured mechanisms. Read [10-networking-and-domains.md](10-networking-and-domains.md), [11-images-and-registries.md](11-images-and-registries.md) and [12-storage-and-binds.md](12-storage-and-binds.md) for the subsystems above. Read [14-native-window.md](14-native-window.md), [17-windows-wsl.md](17-windows-wsl.md) and [19-build-test-release.md](19-build-test-release.md) for the window, the bridge and the build. Read [20-library-integration.md](20-library-integration.md) to drive the engine over its API.
