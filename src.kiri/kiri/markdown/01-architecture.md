---
title: Architecture
---

# Architecture

Kiri has one Cargo workspace with eight members, and one code base that reaches a Linux kernel in three ways. macOS runs a Linux kernel inside a Virtual Machine (VM). Linux runs containers on its own host kernel. Windows runs the Linux engine inside the Windows Subsystem for Linux (WSL), version 2. Four boundaries hold the design. The workspace boundary sets one version, one edition and one profile set for every member (`Cargo.toml:1-11`). The process boundary keeps a few long-lived processes, each with one owner. The protocol boundary puts the bytes that cross a non-shared memory boundary into two `no_std` libraries. The target boundary selects the platform code at compile time. Inside these boundaries the code uses threads, mutexes and condition variables. There is no async runtime.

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

The glob `crates/*` matches the seven directories under `crates/`. `xtask` is named because it sits at the workspace root (`Cargo.toml:1-3`). A new directory under `crates/` becomes a member with no edit here, and a leftover directory is still built at release.

The `[workspace.package]` table sets the fields once, and each crate writes `version.workspace = true`. The version is `0.0.0`, not a release number: a release takes its version from its tag, such as `v0.2.0`, and the release build sets it (`Cargo.toml:5-11`). A binary from a checkout therefore reports `0.0.0` through `env!("CARGO_PKG_VERSION")` (`crates/kiri/src/daemon/mod.rs:310`).

The workspace denies `unsafe_op_in_unsafe_fn` (`Cargo.toml:13-18`), because Rust edition 2024 requires an explicit `unsafe` block inside an `unsafe fn`.

## 2. The members and their jobs

| Member | Kind | Job | Cargo dependencies | Dependents |
|--------|------|-----|--------------------|------------|
| `kiri` | binary | daemon, Docker Engine API, Command Line Interface (CLI), window and benchmarks | `kiri-image`, `kiri-proto`, `kiri-share-proto`, `kiri-vmm` on unix, plus external crates | ships to the user |
| `kiri-vmm` | library | boots the guest VM, or starts `kiri-init` on Linux | `objc2` family and `libc` | `kiri` |
| `kiri-init` | binary | Process Identifier 1 (PID 1) and agent in the guest | `kiri-proto`, plus Linux archive crates | packed into the guest initramfs |
| `kiri-proto` | library, `no_std` | host to guest wire protocol | none | `kiri`, `kiri-init` |
| `kiri-image` | library | Open Container Initiative (OCI) references, registry pulls and the blob store | `serde`, `sha2`, `tar`, `ureq`, `rustls`, root-cert crates | `kiri` |
| `kiri-share-proto` | library, `no_std` | wire protocol for `kiri share` and the Share edge | `hmac`, `sha2` | `kiri`, `kiri-win` |
| `kiri-win` | binary | Windows front end: named-pipe Docker Application Programming Interface (API), WSL 2 carrier, window and tray | `kiri-share-proto`, plus Windows and Transport Layer Security (TLS) crates | ships to the user |
| `xtask` | build tool binary | builds the guest, kernel, host, apps and installers | none | the developer |

Three ship, one is a developer tool and four are libraries. `kiri-init` links into a static guest binary and cannot carry the host's image code. `xtask` has no library dependencies; it runs `cargo` and `docker` as child processes. `kiri-proto` is the only code that host and guest share, so it is `no_std` with no dependencies:

```toml
[dependencies]

[lints]
workspace = true
```

The empty table is deliberate (`crates/kiri-proto/Cargo.toml:9-10`): every dependency would also enter the guest. The crate states its rules: `#![forbid(unsafe_code)]` and `#![cfg_attr(not(test), no_std)]` (`crates/kiri-proto/src/lib.rs:11-12`). `kiri-share-proto` follows with two small crates, both with `default-features = false` (`crates/kiri-share-proto/Cargo.toml:9-12`). It is the only code that the macOS and Windows binaries share. Both protocol crates are `no_std`, so each builds in a small binary.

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

Every arrow is a `path` dependency in a manifest. The `kiri-vmm` arrow sits inside a target table:

```toml
[target.'cfg(unix)'.dependencies]
kiri-vmm = { path = "../kiri-vmm" }
```

`kiri-vmm` is unix-only because it has no Windows implementation. Its target tables hold `libc` for Linux and the `objc2` family for macOS (`crates/kiri-vmm/Cargo.toml:9-35`). The condition keeps a Windows build of `kiri` off the macOS Virtual Machine Monitor (VMM) driver. The graph is shallow on purpose: `kiri-image` and `kiri-vmm` do not know each other, so each is testable alone. `kiri-vmm` gives the daemon a guest connection and shared types on both platforms (`crates/kiri-vmm/src/lib.rs:1-4`).

One relationship is absent. `kiri-win` compiles `kiri` source files by `#[path]`, because there is no Cargo edge to draw: `kiri` has `src/main.rs`, no `src/lib.rs` and no `[lib]` target (`crates/kiri/Cargo.toml:1-7`). A binary crate cannot be imported, and a library target would force a public surface for every module. Section 9 examines the alternative.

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
        LAGENT -->|dials h port socket| LDAEMON
        LDAEMON -->|dials g port socket| LAGENT
        LAGENT -->|starts on host kernel| LHOST
    end

    subgraph WIN["Windows"]
        WCLI["docker CLI"]
        WEXE["kiri-win.exe"]
        WPIPE["named pipe"]
        WSL["wsl.exe"]
        WBRIDGE["kiri bridge"]
        WENGINE["kiri daemon engine in WSL 2"]
        WCONT["containers on the WSL 2 kernel"]
        WCLI -->|Docker Engine API| WPIPE
        WPIPE --> WEXE
        WEXE -->|one long lived connection| WSL
        WSL -->|contains| WBRIDGE
        WBRIDGE --> WENGINE
        WENGINE -->|starts| WCONT
    end
```

### macOS

A LaunchAgent, a macOS per-user login service, starts `kiri daemon` at login (`crates/kiri/src/setup.rs:5`). The daemon owns the VM and serves the Docker Engine API on a Unix socket (`crates/kiri/src/daemon/mod.rs:1-3`), by default `~/.kiri/run/docker.sock` (`crates/kiri/src/daemon/mod.rs:72-74`).

The window is a second process of the same binary. `kiri ui` runs the window in its own process, and its engine thread is "a client of `kiri daemon`" (`crates/kiri/src/ui/mod.rs:1`, `crates/kiri/src/ui/mod.rs:227-228`). A window crash leaves the daemon and the containers alive.

The third process is the VM. `kiri-vmm` boots a Linux kernel with Virtualization.framework, and `kiri-init` is PID 1 inside (`crates/kiri-init/src/main.rs:1-6`). Host and guest speak `kiri-proto` over a virtio socket (vsock); the host listens on port 1024, and the guest dials it on boot (`crates/kiri-proto/src/lib.rs:18-19`).

### Linux

The daemon needs root. `run` calls `ensure_linux_root` before it binds a socket (`crates/kiri/src/daemon/mod.rs:172-177`). The error message gives the reason: containers use the host kernel, and that work needs privilege (`crates/kiri/src/daemon/mod.rs:122-131`).

There is no VM. `kiri-vmm` switches to its `process` module, which starts `kiri-init` with `std::process::Command` (`crates/kiri-vmm/src/process.rs:145`) and turns each vsock port into a Unix socket: the agent listens on `g<port>.sock` (g for guest), the daemon on `h<port>.sock` (h for host) (`crates/kiri-vmm/src/process.rs:1-4`). The module comment gives the goal: "Everything above this module is unchanged." The daemon sees the same types and byte stream, so it cannot tell whether a VM boundary exists.

The root socket is `/run/kiri/docker.sock`, and non-root users get their home path (`crates/kiri/src/daemon/mod.rs:72-74`, `crates/kiri/src/daemon/mod.rs:96-99`). A second socket, `docker.container.sock`, serves containers that mount the engine socket, so the API tags such a caller as a container (`crates/kiri/src/daemon/mod.rs:250-255`).

### Windows

There is no `kiri daemon` on Windows. `kiri.exe` answers with a fixed message: the engine runs in WSL without `kiri daemon` (`crates/kiri/src/main.rs:165`). `kiri-win.exe` serves the Docker API on the named pipe `\\.\pipe\kiri` and carries each connection into WSL 2 over one long-lived `wsl.exe -u root -- kiri bridge`, which multiplexes every Docker connection as a stream inside that one process (`crates/kiri-win/src/main.rs:1-6`). The engine inside WSL 2 is the Linux build of `kiri`.

The source gives the reason: a Transmission Control Protocol (TCP) stream through WSL's localhost relay loses half-closes, which `docker run` and `attach` depend on, and the pipe and the bridge keep them (`crates/kiri-win/src/main.rs:3-5`). A half-close says "no more input" while output still flows. A relay that maps a stream onto a new connection can lose that signal, and then the container never sees the end of its input.

## 5. The concurrency model: threads, mutexes and condition variables

There is no async runtime. The import line lists the whole vocabulary:

```rust
use std::sync::{Arc, Condvar, Mutex, MutexGuard, OnceLock, Weak};
use std::time::{Duration, SystemTime, UNIX_EPOCH};
```

This is `crates/kiri/src/daemon/engine.rs:12-13`. `Arc` shares the engine, `Mutex` protects each part of the state, and `Condvar` wakes waiters. `OnceLock` holds process-wide singletons, and `Weak` holds the engine's own weak self-reference, `me`.

The engine puts the state and its notifier side by side:

```rust
    pub store: Store,
    pub networks: Mutex<Networks>,
    state: Mutex<State>,
    changed: Condvar,
```

This is `crates/kiri/src/daemon/engine.rs:1652-1655`. One mutex holds the container state, and one condition variable signals a change to it. Narrower locks repeat the pattern: `layers: Mutex<()>`, a lock with no data, serialises layer sends, and `saving: Mutex<()>` serialises writes of `containers.json` (`crates/kiri/src/daemon/engine.rs:1656-1662`).

The daemon accepts each connection on its own Operating System (OS) thread:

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
```

This is `crates/kiri/src/daemon/mod.rs:646-655`. The name `kiri-api` appears in a native stack trace, which helps a crash report. `permit` comes from the connection cap, `gate` is the Linux access check, and `pinned` holds peer credentials captured at accept. The permit drops when the thread ends, so a slot cannot leak.

The cap is split by caller. `MAX_HOST_OPEN_CONNS` is 512, and `MAX_CONTAINER_OPEN_CONNS` is 128 (`crates/kiri/src/daemon/mod.rs:483-488`). Host callers and callers in a WSL distro share the larger pool. Containers get the smaller one, so a container never starves host `events`, `docker ps`, `exec` or `kiri stop`.

The cost is concrete. Each connection holds a thread with a stack reservation, a kernel task and a scheduler slot. A blocked thread costs no Central Processing Unit (CPU) time, but a wake costs one context switch. When either pool is full, the daemon refuses the new connection (`crates/kiri/src/daemon/mod.rs:625-631`). The benefit is blocking code with no futures or executor to debug.

Panics do not unwind. The release and dev profiles both set `panic = "abort"` (`Cargo.toml:24`, `Cargo.toml:39-40`). A panic ends the process.

**Aha:** One condition variable notifies every state change, so `docker wait` blocks without polling. The engine states the rule in its header: "Every state change notifies one condition variable, which is what `wait` blocks on" (`crates/kiri/src/daemon/engine.rs:4-6`). The wait is a loop over the shared state:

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

This is `crates/kiri/src/daemon/engine.rs:5110-5131`. The `condition` string is the API's wait mode, `removed` or `next-exit`; any other value means "not running". The loop tests that condition while it holds the mutex. On a false result, `changed.wait(st)` releases the mutex and sleeps in one atomic step. A state change calls `notify_all` under the same mutex, for example after a container is removed (`crates/kiri/src/daemon/engine.rs:5941`). The waiter cannot miss the wakeup between the test and the sleep, because both happen with the mutex held. While it waits, the thread uses no CPU, so `docker wait` has no polling timer. The price is that `notify_all` wakes every waiter, but the waiters are few, so this is cheaper than per-container variables.

## 6. The module tree of `crates/kiri/src`

```
crates/kiri/src/
├── main.rs          usage and dispatch
├── daemon/          VM owner and API server
│   ├── mod.rs       sockets and accept loop
│   ├── api.rs       API routes
│   ├── engine.rs    container state
│   ├── vmnet.rs     VM networking
│   ├── ports.rs     published ports
│   ├── binds.rs     bind mounts
│   ├── storage.rs   data folder states
│   ├── volumes.rs   named volumes
│   ├── network.rs   container networks
│   ├── pulls.rs     client image pulls
│   └── http.rs      HTTP server
├── ui/              native window
│   ├── mod.rs       window engine thread
│   ├── mac.rs       AppKit and WebKit
│   ├── gtk.rs       Linux window
│   └── assemble.rs  shared HTML page
├── diag/            logs and crash reports
│   ├── mod.rs       JSON log lines
│   ├── redact.rs    credential removal
│   └── report.rs    crash sender
├── usb/             USB helpers
├── guest/           guest disk assets
├── appwatch.rs      deleted program watch
├── bench.rs         benchmarks
├── boot.rs          boot timing
├── bridge.rs        WSL 2 bridge end
├── builds.rs        BuildKit history
├── buildwith.rs     builder choice
├── cli_pins.rs      bundled CLI versions
├── client.rs        HTTP client
├── docker.rs        Docker commands
├── dockerctx.rs     docker context choice
├── doctor.rs        install health check
├── domains_cli.rs   router ports
├── flavor.rs        Kiri Dev variant
├── guest.rs         running guest
├── hostaccess.rs    Linux host setup
├── hostrelay.rs     WSL host relay
├── images.rs        raw image commands
├── import.rs        import from engines
├── k8s.rs           single-node cluster
├── kubeconfig.rs    kubectl context
├── machine.rs       Linux machines
├── registry_cli.rs  registry settings
├── run.rs           guest without daemon
├── scan.rs          vulnerability scans
├── scan_cli.rs      terminal scans
├── setup.rs         macOS setup
├── setup_win.rs     Windows setup
├── share.rs         public URLs
├── stale.rs         older kiri on PATH
├── storage_cli.rs   storage and reclaim
├── tools.rs         bundled tools
├── update.rs        update install
├── usb.rs           container USB devices
├── vm_cli.rs        VM network settings
└── wsl.rs           WSL forwarded commands
```

The `#[cfg]` attributes prune modules by target: `mod daemon` is `#[cfg(unix)]` (`crates/kiri/src/main.rs:38-39`), `mod ui` needs macOS or the Linux `window` feature (`crates/kiri/src/main.rs:104-105`), and `mod dockerctx` needs a window target or a test build (`crates/kiri/src/main.rs:52-54`). The workspace yields a macOS binary with AppKit, a static Linux engine and a Windows build with mounts.

## 7. The build profiles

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

This is `Cargo.toml:20-40`. `opt-level = 3` asks for the strongest optimisation. `lto = "fat"` lets the optimiser see every code generation unit, including dependencies. `codegen-units = 1` puts the whole crate into one unit. Together they give one whole-program pass on one core (`xtask/src/main.rs:42-45`): the smallest and fastest binary, and the slowest build.

`panic = "abort"` removes the unwinding tables and landing pads. The dev profile sets it too, so a developer sees the shipping behaviour.

`strip = "debuginfo"` keeps the symbol table and drops the debug information. The comment gives the goal: a crash report's backtrace names functions instead of bare addresses (`Cargo.toml:25-26`). `strip = "symbols"` would remove the symbol table too, and the backtrace would hold numeric addresses that no one can read without the matching binary. The cost is no source line numbers in a panic message, so the function name is the finest clue a report can give.

`[profile.fast]` disables the two settings that serialise the build, fat link time optimisation (LTO) and one code generation unit, and sets 16 units with incremental compilation. The `xtask` comment measures the result: "a rebuild after an edit takes seconds" (`xtask/src/main.rs:42-45`). Feature apps (`cargo xtask app-dev`, `linux-dev`, `windows-dev`) use it; nothing that ships does.

## 8. The `window` feature on Linux

```toml
[target.'cfg(target_os = "linux")'.dependencies]
gtk = { version = "0.18", optional = true }
webkit2gtk = { version = "2.0", optional = true, features = ["v2_40"] }
javascriptcore-rs = { version = "1", optional = true }

[features]
window = ["dep:gtk", "dep:webkit2gtk", "dep:javascriptcore-rs"]
```

This is `crates/kiri/Cargo.toml:44-57`. The comment above it states the rule: the engine and CLI stay one static binary with no desktop libraries, and the window is a separate build that links the system's GTK 3 and WebKitGTK 4.1. Without the feature the Linux build has none of them.

The dispatch shows the split: `kiri ui` looks for a second binary at `/usr/lib/kiri/kiri-window`, and names the packages that have no window when it is absent (`crates/kiri/src/main.rs:536-553`). It calls `exec`, so the new process replaces the current one.

The reason is deployment. The engine runs as root on a Linux host and also inside containers and minimal systems (`crates/kiri/src/daemon/mod.rs:122-131`). GTK and WebKitGTK need a display, carry version constraints and add a security surface to a root process. A headless server needs none of it. The Linux package builds it from this crate with `--features window` (`packaging/linux/build.sh:10-12`); `kiri-lite`, the engine-only package, and the Advanced RISC Machine (ARM) packages ship no window.

macOS needs no feature flag. Its window is part of the `kiri` binary, with `objc2`, `objc2-app-kit` and `objc2-web-kit` on the `macos` target (`crates/kiri/Cargo.toml:34-42`). AppKit and WebKit are system frameworks, so there is nothing extra to link.

## 9. The shared-files pattern between `kiri` and `kiri-win`

`kiri-win` compiles selected files of `kiri`, and one of `kiri-image`, by attribute:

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

This is `crates/kiri-win/src/main.rs:106-116`. The mounted set also holds `ui/assemble.rs`, `ui/lang.rs`, `hostrelay.rs`, `dockerctx.rs`, `builds.rs`, `buildwith.rs`, `appwatch.rs`, `daemon/time.rs` and `import.rs` (`crates/kiri-win/src/main.rs:21-158`).

The cause is a fact about `kiri`: it is a binary with no library target, so Rust offers no import (`crates/kiri/Cargo.toml:1-7`). Three designs could close the gap. A library crate would force a public API for every module. A build script that copies files would give a stale copy and no compile error when the original changes. `#[path]` compiles the original in place and fails when it stops compiling.

Costs are real. Every mounted file is compiled twice, so build time and size grow. A mounted file sees a different crate root and can use only the items that `kiri-win` declares. `share.rs` explains its arrangement: in `kiri`, `main.rs` aliases `kiri_image::roots` as `crate::roots` (`crates/kiri/src/main.rs:3-6`); in `kiri-win`, `roots.rs` is mounted directly as `crate::roots`, so "the same file compiles unchanged" (`crates/kiri-win/src/main.rs:101-112`). A mounted file's `#[cfg]` attributes run against a Windows build. `#[path]` inside an inline module resolves from that module's directory, which is why `daemon/time.rs` is mounted at the top level (`crates/kiri-win/src/main.rs:87-94`). Finally, `kiri-win` must declare what the mounted files need: `roots.rs` needs `rustls-native-certs`, `rustls-pki-types`, `webpki-root-certs` and `schannel` (`crates/kiri-win/Cargo.toml:13-22`). `kiri-image` records the rule: `roots.rs` is self-contained, and `kiri-win` compiles it without `kiri-image` (`crates/kiri-image/Cargo.toml:18-21`).

The pattern buys identity. The Windows window assembles the same HTML page as the macOS window. The Windows Share tab runs the same client, attestation library and trust roots. A bug fixed in one mounted file is fixed on both platforms in one commit.

## 10. Where to start reading the code

1. `crates/kiri/src/main.rs:343` — `main`. Follow the `Command` enum through `parse` (`crates/kiri/src/main.rs:260-341`).
2. `crates/kiri/src/daemon/mod.rs:172` — `run`, the daemon start sequence.
3. `crates/kiri/src/daemon/api.rs:24` — `serve`, one client connection.
4. `crates/kiri/src/daemon/engine.rs:1884` — `Engine::boot`, then `wait` at `crates/kiri/src/daemon/engine.rs:5110`.
5. `crates/kiri-proto/src/lib.rs:69` — `Msg`, the host to guest vocabulary.
6. `crates/kiri-vmm/src/lib.rs:1` — the `apple` and `process` modules.
7. `crates/kiri/src/main.rs:104` — the `ui` gate, then `crates/kiri/src/ui/mod.rs:227`.
8. `crates/kiri-win/src/main.rs:1` — the Windows front end.
9. `xtask/src/main.rs:155` — the task dispatch.

## Source map

| Claim | Source |
|-------|--------|
| workspace members, version and edition | `Cargo.toml:1-11` |
| workspace lints | `Cargo.toml:13-18` |
| release, fast and dev profiles | `Cargo.toml:20-40` |
| `kiri` dependencies | `crates/kiri/Cargo.toml:9-42` |
| Linux `window` feature | `crates/kiri/Cargo.toml:44-57` |
| `kiri-vmm` platform dependencies | `crates/kiri-vmm/Cargo.toml:9-35` |
| `kiri-proto` dependencies | `crates/kiri-proto/Cargo.toml:9-10` |
| `kiri-init` dependencies | `crates/kiri-init/Cargo.toml:9-10` |
| `kiri-share-proto` dependencies | `crates/kiri-share-proto/Cargo.toml:9-12` |
| `kiri-win` dependencies | `crates/kiri-win/Cargo.toml:9-38` |
| module gating and usage text | `crates/kiri/src/main.rs:1-158` |
| daemon doc, socket path, root rule | `crates/kiri/src/daemon/mod.rs:1-131` |
| connection caps | `crates/kiri/src/daemon/mod.rs:479-488` |
| accept loop and thread | `crates/kiri/src/daemon/mod.rs:618-660` |
| one connection served | `crates/kiri/src/daemon/api.rs:24-83` |
| lock vocabulary | `crates/kiri/src/daemon/engine.rs:12-13` |
| state mutex and condition variable | `crates/kiri/src/daemon/engine.rs:1652-1655` |
| `docker wait` loop | `crates/kiri/src/daemon/engine.rs:5110-5131` |
| notify on removal | `crates/kiri/src/daemon/engine.rs:5941` |
| image crate rules | `crates/kiri-image/src/lib.rs:3-17` |
| VMM contract | `crates/kiri-vmm/src/lib.rs:1-4` |
| guest is PID 1 | `crates/kiri-init/src/main.rs:1-6` |
| protocol rules and constants | `crates/kiri-proto/src/lib.rs:11-23` |
| share protocol constants | `crates/kiri-share-proto/src/lib.rs:33-71` |
| Windows front end and mounts | `crates/kiri-win/src/main.rs:1-158` |
| Linux agent as a host process | `crates/kiri-vmm/src/process.rs:1-4` |
| repository architecture and layout | `docs/development.md:96-142` |
| task list | `xtask/src/main.rs:1-35` |

## What to read next

Read [02-cli-dispatch.md](02-cli-dispatch.md) for the argument parser, [03-daemon-lifecycle.md](03-daemon-lifecycle.md) for start and stop, and [04-docker-engine-api.md](04-docker-engine-api.md) for the routes. Read [05-engine-container-model.md](05-engine-container-model.md) for the engine state, and [06-guest-wire-protocol.md](06-guest-wire-protocol.md) with [08-guest-pid1.md](08-guest-pid1.md) for the protocol ends. Read [07-vm-boot.md](07-vm-boot.md) and [09-container-start.md](09-container-start.md) for the measured mechanisms. Read [14-native-window.md](14-native-window.md), [17-windows-wsl.md](17-windows-wsl.md) and [19-build-test-release.md](19-build-test-release.md) for the window, the bridge and the build. Read [20-library-integration.md](20-library-integration.md) to drive the engine over its API.
