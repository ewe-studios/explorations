---
title: Daemon Lifecycle
---

# Daemon Lifecycle

`kiri daemon` is one process. That process owns the Virtual Machine (VM), the container state and the client socket. The `docker` Command Line Interface (CLI), the Kiri window, `kiri start` and every other tool are clients of that socket. They speak Hypertext Transfer Protocol (HTTP) to the one daemon. This document follows that process, from `run` to the last socket removal, through its paths, sockets, accept loop, caller check, app watch, stale check, `daemon.json`, client and log. The Docker Engine Application Programming Interface (API) routes themselves are in [04-docker-engine-api.md](04-docker-engine-api.md).

## One process, many clients

The module header states the rule: the daemon "owns the VM and serves the Docker Engine API on a Unix socket. The docker CLI (context `kiri`), the kiri CLI and the window are all clients of it" (`crates/kiri/src/daemon/mod.rs:1-3`). A client never talks to the guest directly. A guest is the Linux kernel and its init process that run inside the VM. A client sends an HTTP request to the socket. So a `docker ps`, a window click and `kiri start` all see the same containers.

No client owns the daemon, but some clients may start it. On macOS, the window (`ui/mod.rs` `ensure_daemon`) and `kiri start` may start it when `client::alive()` is false; they call `update::start_engine`, which uses the LaunchAgent, a per-user job that launchd, the macOS service manager, starts, or a direct spawn (`crates/kiri/src/ui/mod.rs:1545-1557`, `crates/kiri/src/main.rs:570-587`). The LaunchAgent itself may also start it. On Linux the window never starts it: `ui/linux.rs` `start_engine` returns an error and the message says to run `sudo systemctl enable --now kiri`, because systemd, the Linux service manager, owns the service (`crates/kiri/src/ui/linux.rs:181-183`, `crates/kiri/src/ui/linux.rs:6-15`). The `docker` CLI never starts it.

## Sockets and paths

Two kinds of path matter: where private state lives, and where the sockets live. Kiri keeps them apart.

The state directory is always under the user's home directory. It is never moved by `KIRI_SOCKET`:

```rust
pub fn state_dir() -> io::Result<PathBuf> {
    let home = std::env::var_os("HOME").map(PathBuf::from).ok_or_else(|| io::Error::other("HOME is not set"))?;
    Ok(home.join(crate::flavor::STATE.get()))
}
```
(`crates/kiri/src/daemon/mod.rs:65-68`)

`crate::flavor::STATE` is `.kiri`, or `.kiri-dev` for Kiri Dev (`crates/kiri/src/flavor.rs:93`). Kiri Dev is a second Kiri that runs beside the installed one. Every shared name takes the Dev form (`crates/kiri/src/flavor.rs:1-17`, `crates/kiri/src/flavor.rs:91-97`):

| Name | Normal build | Kiri Dev build |
|------|--------------|----------------|
| State directory | `~/.kiri` | `~/.kiri-dev` |
| Client socket | `~/.kiri/run/docker.sock`, or `/run/kiri/docker.sock` for Linux root | `~/.kiri-dev/run/docker.sock`, or `/run/kiri/docker.sock` for Linux root |
| Logs (JSON) | `~/.kiri/logs` | `~/.kiri-dev/logs` |
| Raw engine log | `~/.kiri/daemon.log` | `~/.kiri-dev/daemon.log` |
| Docker context | `kiri` | `kiri-dev` |
| LaunchAgent | `dev.kiri.daemon` | `dev.kiri.daemon.dev` |

`crates/kiri/src/flavor.rs:91-97`. A docker context is a named `docker` CLI endpoint configuration.

The socket path has a fixed order of choice. `BOUND_SOCKET` wins, because it is set once the daemon has bound. Then `KIRI_SOCKET`, then the Linux root default, then the home default:

```rust
pub fn socket_path() -> io::Result<PathBuf> {
    if let Some(s) = BOUND_SOCKET.get() {
        return Ok(s.clone());
    }
    // SAFETY: geteuid cannot fail.
    let linux_root = cfg!(target_os = "linux") && unsafe { libc::geteuid() } == 0;
    socket_path_for(std::env::var_os("KIRI_SOCKET").as_deref(), linux_root, std::env::var_os("HOME").as_deref())
}
```
(`crates/kiri/src/daemon/mod.rs:74-81`)

```rust
fn socket_path_for(override_path: Option<&std::ffi::OsStr>, linux_root: bool, home: Option<&std::ffi::OsStr>) -> io::Result<PathBuf> {
    if let Some(s) = override_path {
        return Ok(PathBuf::from(s));
    }
    if linux_root {
        return Ok(PathBuf::from("/run/kiri/docker.sock"));
    }
    home_socket_path_for(home)
}
```
(`crates/kiri/src/daemon/mod.rs:92-100`)

`BOUND_SOCKET` is a `OnceLock` (`crates/kiri/src/daemon/mod.rs:70`). The daemon sets it to the final path it binds (`crates/kiri/src/daemon/mod.rs:221`). Before that point the order is `KIRI_SOCKET`, then `/run/kiri/docker.sock` for Linux root, then `~/.kiri/run/docker.sock` (`crates/kiri/src/daemon/mod.rs:83-90`). `home_socket_path` builds the home default; the client mirrors it and has `SERVICE_SOCKET = "/run/kiri/docker.sock"` for the Linux service (`crates/kiri/src/client.rs:135-141`).

On Linux with no `KIRI_SOCKET`, `run` also computes the home socket (`crates/kiri/src/daemon/mod.rs:196-202`). The conditions are exact:

- If a connection to the chosen `socket` succeeds, the daemon normally logs `engine already running` and returns success (`crates/kiri/src/daemon/mod.rs:203-220`).
- One Linux case instead sets `socket` to the home socket and continues: the primary root socket answers, and the home socket does not (`crates/kiri/src/daemon/mod.rs:204-209`).
- When nothing answers, it binds `socket` as the host listener (`crates/kiri/src/daemon/mod.rs:244`). On Linux it then binds `docker.container.sock` beside it (`crates/kiri/src/daemon/mod.rs:250-255`), and binds the home socket as a second listener if nothing answers there (`crates/kiri/src/daemon/mod.rs:256-262`).
- `BOUND_SOCKET` stores the final `socket`, including the Linux switch.

Every socket the daemon binds or uses:

| Socket | Platform | Binder | Caller it serves |
|--------|----------|--------|------------------|
| Client socket at `socket_path()` | macOS and Linux | `run` | Host programs. This is "the" client socket. |
| `docker.container.sock` beside the client socket | Linux and Windows Subsystem for Linux (WSL) | `run` | Containers that mount the engine socket |
| Extra `~/.kiri/run/docker.sock` listener | Linux root, primary is `/run/kiri` | `run` | Host programs |
| `/mnt/wsl/kiri/sockets/<NAME>/docker.sock` | Linux engine host, for Windows clients | `WslSockets` | `Caller::Wsl("<NAME>")` |
| `/run/docker.sock` symlink to `/run/kiri/docker.sock` | Linux root | `maybe_link_docker_sock` | Compatibility only; not a listener |

The first row is the client socket that `docker` and the window use. The others exist only to reach the same daemon from a container, a second Linux path, or a WSL distro (`crates/kiri/src/daemon/mod.rs:250-262`, `crates/kiri/src/daemon/mod.rs:363-372`, `crates/kiri/src/daemon/mod.rs:974-991`).

## Startup order

This is the end-to-end order inside `run`, with the call sites, so the chapter can be followed alone. Below, `mod.rs` means `crates/kiri/src/daemon/mod.rs`.

1. `ensure_linux_root(geteuid())` on Linux (`mod.rs:177`).
2. `raise_open_files()` (`mod.rs:179`).
3. Block `SIGINT` and `SIGTERM` before any thread starts (`mod.rs:180-194`).
4. `socket_path()` and the Linux extra home socket (`mod.rs:196-202`).
5. The live-daemon check, the Linux switch, and the early return (`mod.rs:203-220`).
6. `BOUND_SOCKET.set(socket)` (`mod.rs:221`).
7. Repair `/etc/localtime` on WSL and check the storage filesystem (`mod.rs:222-230`).
8. `bind_daemon_socket` for the host, container and extra home sockets (`mod.rs:244-262`).
9. The `access::Gate` for `KIRI_SOCKET_GROUP`, or `grant_uid` for `SUDO_UID` (`mod.rs:266-287`).
10. `kiri_image::Store::default_root`, then `Store::open` and `Engine::boot` (`mod.rs:290-309`).
11. `storage::after_restart`, the crash sender and the background tasks below (`mod.rs:312-361`).
12. `watch_own_app` and `init_wsl_sockets` (`mod.rs:378-386`).
13. The `kiri-signals` thread (`mod.rs:390-413`).
14. The accept loops (`mod.rs:415-426`).

Points 1 to 6 run before any socket is bound, so a non-root Linux process or a second daemon exits without touching the network.

## Startup details

`run` fails fast on Linux unless the effective user identifier (UID) is zero:

```rust
fn ensure_linux_root(euid: u32) -> io::Result<()> {
    if euid != 0 {
        return Err(io::Error::new(
            io::ErrorKind::PermissionDenied,
            "on Linux, Kiri runs containers on this machine's kernel and needs root: run `sudo kiri host-access $USER` (or `sudo kiri daemon`)",
        ));
    }
    Ok(())
}
```
(`crates/kiri/src/daemon/mod.rs:122-131`)

Root inside a rootless user namespace has `geteuid() == 0`, so it passes the check, and `socket_path` treats it as Linux root (`crates/kiri/src/daemon/mod.rs:174-177`, `crates/kiri/src/daemon/mod.rs:78-79`). Whether it can bind `/run/kiri` then depends on the namespace's permissions.

`raise_open_files` sets the soft limit to the hard limit. On macOS it caps the request at 10240, because macOS refuses a larger soft limit (`crates/kiri/src/daemon/mod.rs:106-120`). The comment gives the account and the numbers: launchd starts the daemon with 256 file descriptors, each connection relayed for a published port holds four or five, and the comment says the daemon "fell over with its VM"; 60 × 4 is 240, near 256 (`crates/kiri/src/daemon/mod.rs:102-105`).

Before any thread starts, the daemon blocks `SIGINT` and `SIGTERM` (`crates/kiri/src/daemon/mod.rs:180-194`). Order matters: a thread that started earlier could take the signal first, and the process would die without a shutdown, leaving the guest agent, its bridges and its nftables table behind (`crates/kiri/src/daemon/mod.rs:180-186`). The guest agent is the small program in the guest that the daemon talks to over a virtual socket. nftables is the Linux packet-filter framework that holds the port-forwarding rules.

`bind_daemon_socket` creates the directory, binds, then sets the mode:

```rust
fn bind_daemon_socket(socket: &std::path::Path, access_group: Option<&std::ffi::OsStr>) -> io::Result<UnixListener> {
    if let Some(dir) = socket.parent() {
        std::fs::create_dir_all(dir)?;
        if dir == std::path::Path::new("/run/kiri") {
            std::fs::set_permissions(dir, std::fs::Permissions::from_mode(0o755))?;
        }
    }
    let _ = std::fs::remove_file(socket); // stale, from a daemon that died
    let _ = std::fs::remove_dir(socket); // empty directory left by a pre-0.2.3 bind mount
    let listener = UnixListener::bind(socket)?;
    std::fs::set_permissions(socket, std::fs::Permissions::from_mode(0o600))?;
    if let Some(group) = access_group {
        socket_group(socket, group)?;
    } else {
        default_socket_access(socket)?;
    }
    Ok(listener)
}
```
(`crates/kiri/src/daemon/mod.rs:741-758`)

Only `/run/kiri` is forced to `0o755`; a home socket's directory takes the process umask, the mask that removes permission bits from new files (`crates/kiri/src/daemon/mod.rs:742-747`). The code blocks are excerpts from larger functions, not standalone programs, and are kept verbatim from the source. Names such as `gate`, `conn`, `caller`, `m`, `p` and `w` are parameters or locals in the enclosing code. `use` lines are omitted: `from_mode` needs `std::os::unix::fs::PermissionsExt`, and `.mode()` needs `std::os::unix::fs::OpenOptionsExt` (`crates/kiri/src/daemon/mod.rs:55`, `crates/kiri/src/diag/mod.rs:34`). Lines marked `// ...` are elided.

The socket is bound before its mode is set to `0o600`. Between the two calls the file has the default mode, which the umask derives. Kiri does not re-check the socket's owner or inode after the bind. If an attacker owns the parent directory, the attacker can connect in that window, or unlink the socket and put their own there so later clients reach the attacker. The pre-bind `remove_file` is also unconditional: it unlinks whatever is at the path, including a symbolic link, without an owner or type check (`crates/kiri/src/daemon/mod.rs:748`). The protection is the trusted parent directory: `/run/kiri` is root-owned and `0o755`, and `~/.kiri` belongs to the user. The code does not add a second check.

The group choice follows Docker. With `KIRI_SOCKET_GROUP` set, Kiri looks up that group and chowns the socket to it at `0o660`:

```rust
fn apply_socket_gid(socket: &std::path::Path, gid: Option<u32>) -> io::Result<()> {
    if let Some(gid) = gid {
        std::os::unix::fs::chown(socket, None, Some(gid))?;
    }
    std::fs::set_permissions(socket, std::fs::Permissions::from_mode(0o660))
}
```
(`crates/kiri/src/daemon/mod.rs:814-819`)

A group that does not exist is an error: `socket_group` propagates it and the daemon does not start (`crates/kiri/src/daemon/mod.rs:822-825`, test at `crates/kiri/src/daemon/mod.rs:1174-1175`). Without an explicit group, `default_socket_access` is tolerant: a root Linux daemon picks `docker`, else `kiri`, else root's group, and an absent or unmapped group still leaves `0o660` (`crates/kiri/src/daemon/mod.rs:763-793`). A non-root daemon keeps `0o600`.

On Linux the daemon also binds `docker.container.sock` for containers that mount the engine socket (`crates/kiri/src/daemon/caller.rs:48-53`, `crates/kiri/src/daemon/mod.rs:250-255`). Each WSL distro gets its own socket under `/mnt/wsl/kiri/sockets/<NAME>/docker.sock`. `<NAME>` is checked by `valid_distro_name`, so `../evil` is refused (`crates/kiri/src/daemon/mod.rs:930-938`), and it becomes `Caller::Wsl("<NAME>")` (`crates/kiri/src/daemon/mod.rs:862-867`). The directory is `0o750` and the socket is `0o660` (`crates/kiri/src/daemon/mod.rs:974-991`). The Windows path is in [17-windows-wsl.md](17-windows-wsl.md).

After the sockets come the engine. The daemon resolves the image store root with `Store::default_root()`, opens it with `Store::open`, calls `engine::Engine::boot(store)`, and logs `engine ready` (`crates/kiri/src/daemon/mod.rs:290-310`). The engine reads the `stopped` marker at boot to restore a deliberate Stop (`crates/kiri/src/daemon/engine.rs:1899`). If the data folder chosen in Settings → Storage is not there, `run` returns through `unavailable` before `Store::open` and `Engine::boot`, so no engine is booted. It stays up and sends every connection to `storage::serve_unavailable` (`crates/kiri/src/daemon/mod.rs:293-301`, `crates/kiri/src/daemon/mod.rs:667-692`). That handler answers `GET /_ping`, `GET /version`, `GET /kiri/storage`, `POST /kiri/storage`, `POST /kiri/storage/check`, `POST /kiri/storage/retry` and `POST /kiri/storage/reset`; every other route gets `503` with the unavailable message (`crates/kiri/src/daemon/storage.rs:964-1018`). So the normal Docker routes are not served until the folder returns and the daemon restarts. The daemon does not exit, because launchd and systemd would only start it again.

Background tasks. In the table, `mod.rs` is `crates/kiri/src/daemon/mod.rs`, and the other short paths are in the same crate. BuildKit is the build engine Kiri runs in the guest. Kubernetes is the container orchestration system whose node Kiri can run. The registry proxy is the local proxy the daemon uses for registry connections.

| Task | Thread or service | Start point | Job |
|------|-------------------|-------------|-----|
| Crash sender | spawns its own thread | `mod.rs:314` | Send crash files when enabled |
| Container files | `kiri-nfs` | `mod.rs:318`, `nfs.rs:70` | Serve container files and mount `~/Kiri` |
| Registry proxy and config | setters | `mod.rs:319-323` | Point the image client at the proxy and `daemon.json` |
| Root certificates | `kiri-tls-roots` | `mod.rs:327-332` | Preload trusted roots so the first pull does not stall |
| BuildKit idle | `kiri-builder-idle` | `mod.rs:334`, `builder.rs:644` | Stop the managed BuildKit after idle builds |
| Kubernetes context | main thread | `mod.rs:336` | Set the kubectl context for a restarted node |
| DNS | `kiri-dns` | `mod.rs:345`, `dns.rs:25` | Serve `*.kiri.local` on a non-Dev build |
| Container domains | `kiri-domain-up`, `kiri-domain-conn` | `mod.rs:349-360`, `domains.rs:93,388` | HTTP and HTTPS routers for container domains |
| App watch | `kiri-app-watch` | `mod.rs:378`, `appwatch.rs:31` | Stop if the app is gone |
| Signals | `kiri-signals` | `mod.rs:390` | Clean shutdown |
| Accept loops | `kiri-api`, `kiri-api-home`, `kiri-api-containers`, `kiri-api-wsl` | `mod.rs:415-426`, `mod.rs:996` | Serve connections |

```mermaid
sequenceDiagram
    participant Run as kiri daemon
    participant Path as Paths
    participant Sock as Unix socket
    participant Engine as Engine
    participant Api as kiri-api thread
    Run->>Run: parse args and check root on Linux
    Run->>Path: compute state dir from HOME and flavor
    Run->>Path: compute socket path from KIRI_SOCKET or defaults
    Run->>Sock: probe the socket for a live daemon
    alt a daemon answers
        Run-->>Run: log engine already running and exit
    else no answer
        Run->>Sock: create directory, bind, set mode and group
    end
    Run->>Engine: open image store and boot
    Run->>Engine: start builders, domains and app watch
    Run->>Run: spawn the kiri-signals thread
    loop each listener accept loop
        Sock->>Api: spawn one kiri-api thread with UnixStream and Caller
        Api->>Engine: serve HTTP requests until close
    end
```

## The accept loop and shutdown

Each listener gets its own accept thread. The main listener is served on the calling thread; the container and home listeners get named threads (`crates/kiri/src/daemon/mod.rs:415-426`). `accept` builds a closure that hands the stream to `api::serve` with the engine and the `Caller` (`crates/kiri/src/daemon/mod.rs:456-477`).

`serve_each_inner` takes one connection, takes a permit from the connection cap, captures the peer credentials on Linux, and starts a thread:

```rust
let spawned = std::thread::Builder::new().name("kiri-api".into()).spawn(move || {
    let _permit = permit;
    // ...
    let Ok(_seat) = admit_connection_for(&gate, &conn, pinned, &container_engine) else {
        return;
    };
    serve(conn);
});
if let Err(e) = spawned {
    diag::error!("cannot start a connection thread", error = e);
}
```
(`crates/kiri/src/daemon/mod.rs:646-658`)

The thread is detached; its `JoinHandle` is dropped. A failed spawn is logged. The moved permit is released when the failed closure drops, so the slot is not leaked. On Linux, `gate` is the `access::Gate` that checks membership of `KIRI_SOCKET_GROUP`; uid 0 and the daemon's own uid always pass:

```rust
fn allowed_with(&self, uid: u32, check: impl Fn(u32) -> io::Result<bool>) -> io::Result<bool> {
    if uid == 0 || uid == self.owner {
        return Ok(true);
    }
    // ...
}
```
(`crates/kiri/src/daemon/access.rs:1287-1295`)

`pinned` is the caller's credentials and cgroup, a Linux control group that ties a process to its container, captured at `accept` before the thread starts. The source comment says this prevents "short-lived client exit races and PID-reuse TOCTOU", where a PID is a process identifier (`crates/kiri/src/daemon/mod.rs:632-635`, `crates/kiri/src/daemon/mod.rs:437-453`). `container_engine` is an engine handle, present only for the container listener, so the gate can ask whether a caller's cgroup belongs to one of the daemon's running containers (`crates/kiri/src/daemon/mod.rs:437-453`). The check runs inside the new thread, so a slow user lookup holds up only that connection (`crates/kiri/src/daemon/mod.rs:648-651`).

The cap has two pools: `MAX_HOST_OPEN_CONNS = 512` shared by host and WSL callers, and `MAX_CONTAINER_OPEN_CONNS = 128` for containers (`crates/kiri/src/daemon/mod.rs:479-488`). A container that mounts the socket must never take the host's slots and starve the window's `/events`, `docker ps`, `exec` or `kiri stop` (`crates/kiri/src/daemon/mod.rs:479-488`). A full pool closes the new connection at once and logs a warning at most once every five seconds (`crates/kiri/src/daemon/mod.rs:627-631`, `crates/kiri/src/daemon/mod.rs:529-535`).

Shutdown is signal driven. The order is: log the signal; unmount Network File System (NFS) exports on macOS; remove the `/run/docker.sock` symlink when Kiri made it; remove the primary socket; remove the container socket; remove the extra home socket; remove the WSL sockets; call `on_signal.shutdown()`, where `on_signal` is the engine clone; sleep 50 milliseconds; exit with code 0.

```rust
std::thread::Builder::new().name("kiri-signals".into()).spawn(move || {
    let mut sig = 0;
    unsafe { libc::sigwait(&set, &mut sig) };
    diag::info!("engine shutting down", signal = sig);
    // ...
    let _ = std::fs::remove_file(&sock);
    let _ = std::fs::remove_file(caller::container_socket(&sock));
    if let Some(ref extra) = extra_sock {
        let _ = std::fs::remove_file(extra);
    }
    if let Some(ws) = WSL_SOCKETS.get() {
        ws.remove_socket_files();
    }
    on_signal.shutdown();
    std::thread::sleep(std::time::Duration::from_millis(50));
    std::process::exit(0);
})?;
```
(`crates/kiri/src/daemon/mod.rs:390-413`)

On Linux, when Kiri owns the default socket and `KIRI_SOCKET` is unset, it best-effort links `/run/docker.sock` to `/run/kiri/docker.sock` if neither `/run/docker.sock` nor `/var/run/docker.sock` is occupied. On shutdown it removes that link only if it still points at Kiri's socket (`crates/kiri/src/daemon/mod.rs:152-170`, `crates/kiri/src/daemon/mod.rs:363-372`, `crates/kiri/src/daemon/mod.rs:397-400`).

A stop differs from a process shutdown. `POST /kiri/stop` calls `engine.stop_all()` and returns `204` (`crates/kiri/src/daemon/api.rs:187-188`). `stop_all` sets the stopped flag, writes `state_dir()/stopped`, logs `Kiri stopped: the VM stays off until Start`, and calls `sleep_now`, which stops every running container (`crates/kiri/src/daemon/engine.rs:2526-2534`, `crates/kiri/src/daemon/engine.rs:2680-2720`). While stopped, a request that would boot the VM is refused with the message "Kiri is stopped: run `kiri start`, or press Start in the Kiri window, to run containers again" (`crates/kiri/src/daemon/engine.rs:335`, `crates/kiri/src/daemon/engine.rs:1610-1613`, `crates/kiri/src/daemon/engine.rs:4007`). Reads such as `GET /info` still answer and report `KiriStopped` (`crates/kiri/src/daemon/api.rs:556`). `POST /kiri/wake` calls `engine.unstop()`, which clears the flag, removes the marker, and brings back the containers that were held (`crates/kiri/src/daemon/engine.rs:2537-2550`). There is no VM on a Linux host, and `kiri start` accepts a `404` from this route there (`crates/kiri/src/main.rs:580-584`).

`POST /kiri/sleep` calls `engine.sleep_now()` and returns `204` (`crates/kiri/src/daemon/api.rs:189`). Sleep stops every running container and lets the VM sleep; it is not a user Stop, and restart-policy containers are held for a later Start (`crates/kiri/src/daemon/engine.rs:2672-2720`). So Stop is a barrier that only Start clears, while Sleep leaves the engine wakeable. A process shutdown (`engine.shutdown()`) stops every running container, shuts the VM down, waits up to 10 seconds, and saves the records (`crates/kiri/src/daemon/engine.rs:6317-6345`).

```mermaid
stateDiagram-v2
    [*] --> Running
    Running --> Asleep: idle timeout or sleep_now
    Asleep --> Running: new request
    Running --> Stopped: stop_all
    Asleep --> Stopped: stop_all
    Stopped --> Running: wake unstop
    Running --> [*]: signal shutdown
    Asleep --> [*]: signal shutdown
    Stopped --> [*]: signal shutdown
```

The `stopped` marker is the daemon's own record. `Engine::boot` reads it to restore a Stop after a restart (`crates/kiri/src/daemon/engine.rs:1899`). `stop_all` writes it and `unstop` removes it (`crates/kiri/src/daemon/engine.rs:2526-2550`). The window writes it on quit when `stopOnQuit` is on, and removes it before starting or waking (`crates/kiri/src/ui/mod.rs:594-605`, `crates/kiri/src/ui/mod.rs:529-531`, `crates/kiri/src/ui/mod.rs:1545-1557`). `kiri start` removes it on macOS before `update::start_engine` (`crates/kiri/src/main.rs:573-577`). A direct `kiri daemon` start never reads the marker in `run` on either platform; `Engine::boot` restores the stopped flag from it, so a marker left behind makes the new engine start stopped. On Linux the `kiri start` removal is compiled out, so only a wake, or a `kiri start` that reaches `POST /kiri/wake`, clears it.

```rust
fn engine_start() -> std::io::Result<()> {
    #[cfg(target_os = "macos")]
    if !client::alive() {
        if let Ok(d) = daemon::state_dir() {
            let _ = std::fs::remove_file(d.join("stopped"));
        }
        update::start_engine()?;
    }
    client::check_alive_with(engine_start_not_running_message())?;
    let r = client::request("POST", "/kiri/wake", None)?;
    if !r.ok() && r.status != 404 {
        return Err(std::io::Error::other(r.error()));
    }
    println!("Kiri is started");
    Ok(())
}
```
(`crates/kiri/src/main.rs:570-587`)

`update::start_engine` starts the engine only if it is not running. On macOS it asks the LaunchAgent through `setup::start_agent` and polls `client::alive` 50 times at 50 milliseconds, then falls back to a direct spawn and polls 200 times, up to 10 seconds (`crates/kiri/src/update.rs:271-311`). The spawned daemon runs in its own session and writes `daemon.log` (`crates/kiri/src/update.rs:318-338`). The full update path is in [19-build-test-release.md](19-build-test-release.md).

## Caller: who is on the other end

A connection carries one piece of identity: where it arrived. The enum derives `Clone`, `Debug`, `PartialEq` and `Eq`, which is why `*caller == Caller::Container` compiles:

```rust
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Caller {
    Host,
    Container,
    Wsl(String),
}
```
(`crates/kiri/src/daemon/caller.rs:29-37`)

The identity never comes from what the other end says; it comes from the listener that accepted the connection (`crates/kiri/src/daemon/caller.rs:18-24`). The host listener makes `Host`, the container socket makes `Container`, a WSL socket makes `Wsl(name)`. On macOS a container reaches the daemon only through the VM's port relay, `ports::serve_engine_api` (`crates/kiri/src/daemon/caller.rs:20-24`).

Docker's API has nothing that changes the engine's own settings, but Kiri does, so a container given the socket must not reach them: "its settings, Stop, Sleep, ports, USB, the builder's limits" (`crates/kiri/src/daemon/caller.rs:1-9`). Universal Serial Bus (USB) is the device bus named there. The rule is one short function:

```rust
const CONTAINER_MAY: &[(&str, &str)] = &[("POST", "/kiri/wake")];

fn container_may(method: &str, path: &str) -> bool {
    let kiri = path == "/kiri" || path.starts_with("/kiri/");
    !kiri || matches!(method, "GET" | "HEAD") || CONTAINER_MAY.contains(&(method, path))
}
```
(`crates/kiri/src/daemon/api.rs:139-145`)

A container may read Kiri's own state with `GET`. It may call exactly one changing endpoint, `POST /kiri/wake`, so `kiri start` works inside a container's shell. Every other non-read `/kiri/` request from a container is refused:

```rust
if *caller == Caller::Container && !container_may(m, p) {
    http::error(w, 403, "this is changed in Kiri's window or with the kiri command on this machine, not from a container")?;
    return Ok(Next::Close);
}
```
(`crates/kiri/src/daemon/api.rs:157-162`)

The blocked endpoints include `POST /kiri/stop`, `POST /kiri/sleep`, `POST /kiri/registries`, `POST /kiri/proxy`, `PUT /kiri/proxy/system`, `PUT /kiri/roots/host`, `POST /kiri/resources`, `POST` and `DELETE /kiri/domains`, `POST /kiri/wsl`, `POST /kiri/usb`, `POST /kiri/containers/{id}/ports`, `POST /kiri/builder` and `POST /kiri/fs-events` (`crates/kiri/src/daemon/api.rs:183-260`, test list at `crates/kiri/src/daemon/api.rs:5748`). This gates only Kiri's own `/kiri/` endpoints; a container keeps the full Docker Engine API, which is by design: mounting the engine socket is already a privileged act (`crates/kiri/src/daemon/caller.rs:11-16`).

The check is honest about its limit. A container with a writable host folder can still change Kiri's files, and a `--privileged` container or a host mount is as good as root (`crates/kiri/src/daemon/caller.rs:11-16`). The check stops quiet changes to Kiri's settings; it does not contain a hostile container.

## appwatch: the orphan engine

An engine can outlive its application. On the Mac the app carries the VM. If the app moves to the Trash, the engine still holds the buildx builder that "Build with Kiri" took, and every later `docker build` fails on that orphan (`crates/kiri/src/appwatch.rs:1-8`). A buildx builder is a named `docker buildx` build backend. "Build with Kiri" points every docker context at Kiri's builder. `buildwith::take` first saves what was there — the `aliases.builder` value and the global current builder — into a state file, then points the context at Kiri's builder (`crates/kiri/src/buildwith.rs:201-230`). That saved state is what lets the app come back to the old choice.

```rust
pub const EVERY: Duration = Duration::from_secs(30);

fn watch_path(path: PathBuf, every: Duration, on_gone: impl FnOnce(&Path) + Send + 'static) {
    let _ = std::thread::Builder::new().name("kiri-app-watch".into()).spawn(move || {
        let mut missing = 0;
        while missing < 2 {
            std::thread::sleep(every);
            missing = if path.exists() { 0 } else { missing + 1 };
        }
        on_gone(&path);
    });
}
```
(`crates/kiri/src/appwatch.rs:17-39`)

The watch looks every 30 seconds at `std::env::current_exe()`, the executable the process started from. It needs two misses in a row, so an update that swaps the app in between looks does not count as gone (`crates/kiri/src/appwatch.rs:19-28`). A Linux package upgrade that replaces the file at that path counts as still there. The callback calls `buildwith::places().and_then(|p| p.give_back())`, which puts back the saved choice, so the next start takes it again (`crates/kiri/src/buildwith.rs:234-245`, `crates/kiri/src/daemon/mod.rs:697-708`). Then it unmounts NFS, removes the sockets, shuts the engine down and exits with code 0 (`crates/kiri/src/daemon/mod.rs:708-724`), because launchd restarts on failure only and there is nothing left to restart. The Windows front end includes the same `appwatch.rs` source file, so it handles a renamed folder the same way (`crates/kiri/src/appwatch.rs:9-12`).

## Stale sockets and a stale `kiri`

Two "stale" problems get two answers.

The stale socket is handled at bind time. `bind_daemon_socket` removes a dead daemon's socket file and an old empty directory before it binds (`crates/kiri/src/daemon/mod.rs:748-750`). The live-daemon check runs first (`crates/kiri/src/daemon/mod.rs:203-220`). The removal has no owner or type check. `remove_file` unlinks whatever is at the path, including a symbolic link, and `remove_dir` succeeds only on an empty directory. If a file appears in the gap between the check and the bind, or a non-empty directory is there, the bind fails and the daemon returns the error. There is no retry.

The stale `kiri` is separate. A terminal may run an older copy from `~/.local/bin`, Homebrew or `/usr/local/bin`, so an update seems not to have happened. `stale_kiri` asks the login shell for the first `kiri` on the path:

```rust
pub fn stale_kiri() -> Option<PathBuf> {
    let ours = std::fs::canonicalize(our_kiri()?).ok()?;
    let shell = std::env::var("SHELL").ok().filter(|s| s.starts_with('/')).unwrap_or_else(|| "/bin/sh".into());
    let out = Command::new(&shell)
        .args(["-ilc", "command -v kiri"])
        // ...
}
```
(`crates/kiri/src/stale.rs:11-19`)

`our_kiri` is this Kiri's own binary: the running executable on the Mac, or `/usr/bin/kiri` on Linux (`crates/kiri/src/stale.rs:34-41`). The `-ilc` flags run the shell as an interactive login shell and run one command. When the found binary's real path differs from `our_kiri`, the function returns the path. The window shows it as a notice and never deletes it (`crates/kiri/src/stale.rs:5-9`, `crates/kiri/src/ui/mod.rs:1164-1169`). A snap, Ubuntu's package format, is special-cased because `/snap/bin/kiri` runs this snap's own binary (`crates/kiri/src/stale.rs:21-25`).

## Kiri's own daemon.json

Kiri has its own `daemon.json` in the state directory. It uses Docker's key names, so a copied setup works unchanged. Kiri reads the registry keys and keeps every other key. Docker Desktop's file is never read or written (`crates/kiri/src/daemon/daemon_json.rs:1-11`).

```rust
pub fn path() -> Option<PathBuf> {
    super::state_dir().ok().map(|d| d.join("daemon.json"))
}
```
(`crates/kiri/src/daemon/daemon_json.rs:37-39`)

The two keys are `insecure-registries` and `registry-mirrors` (`crates/kiri/src/daemon/daemon_json.rs:20-21`). The file is the daemon's, because pulls, pushes and logins happen there. `GET /kiri/registries` reads it and returns the report; `POST /kiri/registries` changes it (`crates/kiri/src/daemon/api.rs:197-198`, `crates/kiri/src/daemon/daemon_json.rs:7-9`). Settings → Registries and `kiri registry` use those routes.

"Keeps every other key" means a save round-trips unknown keys. `save_at` reads the whole file into a JSON object, replaces only the two named keys when the request sends them, and writes the object back (`crates/kiri/src/daemon/daemon_json.rs:331-383`). A file that is not a JSON object is refused and not overwritten. The limits are bounded: at most 16 mirrors, 256 insecure hosts, a 256 kibibyte (KiB) file and 32 shown problems (`crates/kiri/src/daemon/daemon_json.rs:23-35`).

The file is re-read only when its stamp changes. The stamp is the modified time, the size and, where there is one, the inode, the filesystem identity number, so an atomic rename counts as a new file (`crates/kiri/src/daemon/daemon_json.rs:45-51`, `crates/kiri/src/daemon/daemon_json.rs:99-117`). If `stat` fails, there are no settings. If the file changes during a read, the stored stamp is the pre-read one, so the next call sees the change and reads again. A save writes a temporary file with mode `0o600` and renames it into place (`crates/kiri/src/daemon/daemon_json.rs:397-416`); it is private because Docker keys Kiri does not read may hold a proxy credential, a credential for the registry proxy (`crates/kiri/src/daemon/daemon_json.rs:396-399`).

It is separate from Docker's file because Kiri has no dockerd, Docker's own daemon; it runs its own registry client inside the daemon, and that client reads this file. Full registry behavior is in [11-images-and-registries.md](11-images-and-registries.md).

## The client side

The client speaks HTTP over the socket. It makes one short connection per request, and one long connection for `/events` (`crates/kiri/src/client.rs:1-3`). Every short request sends the same headers and ends with `Connection: close`:

```rust
fn send_to(sock: &Path, method: &str, path: &str, body: Option<&Value>, extra: &str) -> io::Result<Response> {
    let mut s = connect_to(sock, Some(Duration::from_secs(120)))?;
    let payload = body.map(Value::to_string).unwrap_or_default();
    let op = op_header();
    write!(
        s,
        "{method} {path} HTTP/1.1\r\nHost: kiri\r\nConnection: close\r\n{extra}{op}Content-Type: application/json\r\nContent-Length: {}\r\n\r\n{payload}",
        payload.len()
    )?;
    answer(s)
}
```
(`crates/kiri/src/client.rs:326-337`)

`connect_to` sets the read timeout on the socket, so the 120 seconds bounds reads, not the connect (`crates/kiri/src/client.rs:174-179`). `UnixStream::connect` has no timeout in this code; a local Unix connect returns or fails, and nothing else bounds it.

An `op` is an action id. The window calls `new_op(kind)` to make one like `run-7c2e`: the kind cut to 16 alphanumeric characters, a hyphen, then four random hexadecimal digits (`crates/kiri/src/diag/mod.rs:164-169`). A valid op is 1 to 40 characters, all ASCII alphanumeric or `-` (`crates/kiri/src/diag/mod.rs:171-174`). `op_header()` sends `X-Kiri-Op: <op>` when the thread works for a window action, and an empty string otherwise (`crates/kiri/src/diag/mod.rs:197-200`). The daemon reads that header and puts the same `op` field on every line it writes for the request, and `kiri diag logs --op ID` filters on that field (`crates/kiri/src/daemon/api.rs:42`, `crates/kiri/src/diag/report.rs:195`).

For `kiri start`, the client calls `request("POST", "/kiri/wake", None)`: empty body, no window action, so `op_header()` is empty. The bytes are, each line ending in carriage return and line feed:

```text
POST /kiri/wake HTTP/1.1
Host: kiri
Connection: close
Content-Type: application/json
Content-Length: 0
```

The daemon answers `204` with no body. Its `head` function writes the status line and server lines; the values come from the compiled build, `CARGO_PKG_VERSION` and the API version:

```text
HTTP/1.1 204 No Content
Api-Version: <build>
Docker-Experimental: false
Ostype: linux
Server: Kiri/<version> (linux)
Connection: close
```
(`crates/kiri/src/daemon/http.rs:808-820`, `crates/kiri/src/daemon/api.rs:183-186`)

`Ostype: linux` is sent on every platform because the containers are Linux. `alive()` is the cheapest probe. It sends `GET /_ping` with `X-Kiri-Background: 1` and returns true only for a 2xx answer (`crates/kiri/src/client.rs:469-471`). The background header marks a window request the daemon should not treat as use. The daemon calls `engine.touch()` only for a request without that header (`crates/kiri/src/daemon/api.rs:44-48`). Touch sets the last-activity time, and the VM sleeps after `KIRI_IDLE_SECS` (default 60; 0 means never) with no running containers, no execs and no requests (`crates/kiri/src/daemon/engine.rs:2293-2300`). So `alive()` never keeps the VM awake.

`kiri_version` reads `KiriVersion`, Kiri's own version, or `Version` from an engine older than that field, where `Version` is the Docker Engine version clients gate on (`crates/kiri/src/client.rs:456-458`). The not-running message is spoken for the platform:

```rust
fn not_running_message_for(is_linux: bool, is_wsl: bool) -> &'static str {
    if !is_linux {
        "Kiri isn't running. Open Kiri, or start it with `kiri daemon`"
    } else if is_wsl {
        "Kiri isn't running. Open Kiri on Windows (and enable this distro in Settings -> Resources -> WSL integration), or run `sudo kiri host-access $USER`"
    } else {
        "Kiri isn't running. Open Kiri, or run `sudo kiri host-access $USER` (or `sudo kiri daemon`)"
    }
}
```
(`crates/kiri/src/client.rs:478-486`)

`check_alive` separates two failures: `PermissionDenied` becomes a `kiri host-access` message, and a missing daemon becomes the not-running message (`crates/kiri/src/client.rs:520-539`). `events` is the long connection: it sends `GET /events` without `Connection: close` and reads chunks until stopped (`crates/kiri/src/client.rs:610-632`).

## Logging and crash reporting

Each process writes one line per event to `<state>/logs/<part>.log`, where `<state>` is `~/.kiri` or `~/.kiri-dev`. The line is JavaScript Object Notation (JSON), and the part is `ui`, `daemon` or `cli` (`crates/kiri/src/diag/mod.rs:1-27`, `crates/kiri/src/diag/mod.rs:202-209`). The write is bounded and private:

```rust
pub fn append_to(path: &Path, line: &str, max: u64) -> io::Result<()> {
    static LOCK: std::sync::Mutex<()> = std::sync::Mutex::new(());
    let _held = LOCK.lock().unwrap_or_else(|e| e.into_inner());
    if std::fs::metadata(path).is_ok_and(|m| m.len() + line.len() as u64 + 1 > max) {
        // ...
    }
    let open = || std::fs::OpenOptions::new().create(true).append(true).mode(0o600).open(path);
    // ...
}
```
(`crates/kiri/src/diag/mod.rs:307-320`)

The JSON log rotates at 5 mebibytes (MiB) and keeps `daemon.log.1` and `daemon.log.2` (`crates/kiri/src/diag/mod.rs:279-281`, `crates/kiri/src/diag/mod.rs:307-331`). The directory is `0o700` and the file `0o600`. Each event is one line, written with one append, so a line does not span files.

The engine also has a raw log with a similar name. launchd opens `~/.kiri/daemon.log` write-only and gives it as file descriptor 2, stderr. `capture_stderr` saves a copy of that descriptor, then replaces descriptor 2 with a pipe. The daemon reads the pipe, stamps each line, writes it to the JSON log, and echoes it to the saved descriptor, still the launchd file (`crates/kiri/src/diag/mod.rs:19-23`, `crates/kiri/src/diag/mod.rs:419-445`). launchd does not rotate that raw file, so the echo path trims it in place to its last 1 MiB once it passes 5 MiB; there is no `daemon.log.1` for it (`crates/kiri/src/diag/mod.rs:343-360`, `crates/kiri/src/diag/mod.rs:362-385`).

`kiri diag logs --engine` reads the JSON log, not the raw one. The flag maps to `Part::Daemon` (`crates/kiri/src/diag/report.rs:192`). It reads `state/logs/daemon.log` and `daemon.log.1`, but not `.2`, keeps the last 50 lines by default, and filters by `--errors` or `--op` (`crates/kiri/src/diag/report.rs:84-134`, `crates/kiri/src/diag/report.rs:121-134`, `crates/kiri/src/diag/report.rs:181-214`). `kiri diag report` also attaches the raw `state/daemon.log` as "Engine output" (`crates/kiri/src/diag/report.rs:460-474`).

A panic in any part writes `~/.kiri/crashes/<unix time>-<part>.txt`. The daemon spawns a crash sender 30 seconds after start and every 6 hours (`crates/kiri/src/daemon/mod.rs:313-314`). Crash files go to Kiri Cloud, Kiri's optional report service, only when the person turned on `crashReports` in `ui.json`, the window's preferences file; it is off by default (`crates/kiri/src/diag/report.rs:668-680`, `crates/kiri/src/diag/mod.rs:24-27`). The window and Diagnostics are in [14-native-window.md](14-native-window.md).

## Aha: the socket may move, private state may not

**Aha:** `KIRI_SOCKET` can point the socket anywhere, but `state_dir()` stays under `$HOME`. The comment: the socket "may point the socket anywhere, but it must not move private state into a directory another user can prepare" (`crates/kiri/src/daemon/mod.rs:62-64`). The paths are decoupled because their trust differs. A socket path is cheap and often set by a wrapper or test. The state directory holds the Certificate Authority (CA) key that signs the container-domain certificates, the proxy settings and `daemon.json`.

The attack this stops: a local attacker creates `/tmp/kiri/` and owns it. The victim runs `sudo KIRI_SOCKET=/tmp/kiri/docker.sock kiri daemon`. Suppose `state_dir()` followed the socket's parent. The root daemon would create its CA key in a directory the attacker owns. The attacker reads the key and can impersonate the registry proxy or read intercepted Hypertext Transfer Protocol Secure (HTTPS) traffic. Or the attacker pre-plants a symbolic link at the expected CA-key name that points at a sensitive file, and the root write follows it. Or the attacker pre-writes a `daemon.json` that lists `insecure-registries` pointing at the attacker's host, so every pull goes through the attacker.

Kiri defeats all three by deriving the state directory from `HOME`, not from `KIRI_SOCKET`. The code does not check the owner or mode of `HOME` or of the state directory. The guarantee is therefore narrow, and it must be stated as such: the state is protected only when `HOME` names a directory that the account running the daemon controls. Under `sudo` with the default environment, `HOME` is root's home, which only root can prepare. If a caller sets `HOME` to a directory another user controls before starting a privileged daemon, this code does not detect it. The attacker may still choose the socket path, but a fresh bind creates a new file that the daemon sets to `0o600`, or `0o660` with a controlled group (`crates/kiri/src/daemon/mod.rs:750-756`). The attacker gains a path, not a directory of privileged files. That is also why the container and WSL sockets are created and chmodded by the daemon, never adopted from a pre-existing path (`crates/kiri/src/daemon/mod.rs:974-991`).

## Source map

| Path | What it holds | Key lines |
|------|---------------|-----------|
| `crates/kiri/src/daemon/mod.rs` | `run`, path rules, bind, accept, signals, WSL sockets | 62-100, 172-428, 456-660, 741-758 |
| `crates/kiri/src/daemon/engine.rs` | `stop_all`, `unstop`, `sleep_now`, `shutdown`, `touch`, the marker | 335, 1610-1613, 1899, 2293-2300, 2526-2550, 2680-2720, 6317-6345 |
| `crates/kiri/src/daemon/caller.rs` | `Caller` and the container socket rule | 29-53 |
| `crates/kiri/src/appwatch.rs` | Executable watch, two misses at 30 seconds | 17-39 |
| `crates/kiri/src/stale.rs` | Older `kiri` on the login shell path | 11-41 |
| `crates/kiri/src/daemon/daemon_json.rs` | Kiri's registry settings file | 20-39, 45-51, 99-117, 331-416 |
| `crates/kiri/src/daemon/storage.rs` | `serve_unavailable` before the engine boots | 964-1018 |
| `crates/kiri/src/client.rs` | One-shot requests, `/events`, `alive`, messages | 98-141, 306-378, 469-539, 610-632 |
| `crates/kiri/src/flavor.rs` | `.kiri` and `.kiri-dev` names | 91-108 |
| `crates/kiri/src/update.rs` | `start_engine`, `restart_engine`, `stop_engine` | 251-391 |
| `crates/kiri/src/main.rs` | `kiri start`, daemon entry | 377-388, 570-587 |
| `crates/kiri/src/daemon/api.rs` | Caller gate, wake, stop, sleep | 139-189 |
| `crates/kiri/src/diag/mod.rs` | JSON log, rotation, stderr capture | 1-27, 244-331, 419-445 |
| `crates/kiri/src/diag/report.rs` | `kiri diag logs --engine`, report | 84-134, 181-254, 460-474 |

`crates/kiri/src/daemon/ops.rs` routes the extra Engine API operations and returns `None` for requests it does not serve (`crates/kiri/src/daemon/ops.rs:24-67`). `crates/kiri/src/boot.rs` is the standalone `kiri boot` timer, and `crates/kiri/src/daemon/watch.rs` is the macOS bind-mount file watcher. Those belong to the API, VM boot and storage documents.

## What to read next

- [00-overview.md](00-overview.md): the problem, the three platforms and the measured numbers.
- [01-architecture.md](01-architecture.md): the crates and how the pieces fit.
- [02-cli-dispatch.md](02-cli-dispatch.md): how `kiri start`, `kiri daemon` and the rest are parsed.
- [04-docker-engine-api.md](04-docker-engine-api.md): the HTTP routes the accept loop serves.
- [07-vm-boot.md](07-vm-boot.md): what `Engine::boot` starts inside the guest.
- [11-images-and-registries.md](11-images-and-registries.md): how `daemon.json` drives pulls and mirrors.
- [14-native-window.md](14-native-window.md): the window client, Stop and Start.
- [17-windows-wsl.md](17-windows-wsl.md): the Windows pipe and the per-distro sockets.
- [18-security-model.md](18-security-model.md): the caller check and the container trust limits in full.
