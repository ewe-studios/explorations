---
title: Daemon Lifecycle
---

# Daemon Lifecycle

`kiri daemon` is one process. That process owns the Virtual Machine (VM), the container state and one Unix socket. The `docker` Command Line Interface (CLI), the Kiri window, `kiri start`, and every other tool are clients of that socket. They do not each start a daemon. They open a connection and speak Hypertext Transfer Protocol (HTTP) to the one daemon. This document follows that process, from `run` to the last socket removal, through its paths, bind, accept loop, caller check, app watch, stale check, `daemon.json`, client and log. The Engine API routes themselves are in [04-docker-engine-api.md](04-docker-engine-api.md).

## One process, many clients

The module header states the rule: the daemon "owns the VM and serves the Docker Engine API on a Unix socket. The docker CLI (context `kiri`), the kiri CLI and the window are all clients of it" (`crates/kiri/src/daemon/mod.rs:1-3`). A client never talks to the guest directly. It sends an HTTP request to the socket. So a `docker ps`, a window click and `kiri start` all see the same containers.

## State and path rules

Two paths matter: where private state lives, and where the socket lives. Kiri keeps them apart.

The state directory is always under the user's home directory. It is never moved by `KIRI_SOCKET`:

```rust
pub fn state_dir() -> io::Result<PathBuf> {
    let home = std::env::var_os("HOME").map(PathBuf::from).ok_or_else(|| io::Error::other("HOME is not set"))?;
    Ok(home.join(crate::flavor::STATE.get()))
}
```
(`crates/kiri/src/daemon/mod.rs:65-68`)

`crate::flavor::STATE` is the name `.kiri`, or `.kiri-dev` for Kiri Dev (`crates/kiri/src/flavor.rs:93`). Kiri Dev is a second Kiri that runs beside the installed one, so the state directory, socket, logs, docker context and LaunchAgent all take Dev names: `~/.kiri-dev`, `kiri-dev` and `dev.kiri.daemon.dev` (`crates/kiri/src/flavor.rs:1-17`, `crates/kiri/src/flavor.rs:91-97`). The state directory holds the Certificate Authority (CA) key that signs the container-domain certificates, the proxy settings and Kiri's `daemon.json` (`crates/kiri/src/daemon/mod.rs:62-64`, `crates/kiri/src/daemon/mod.rs:349-352`).

The socket path has a fixed order of choice. `KIRI_SOCKET` wins. On Linux, the root user gets `/run/kiri/docker.sock`. Every other case uses `~/.kiri/run/docker.sock`:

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

`home_socket_path` builds the home default: home directory, flavor name and `run/docker.sock` (`crates/kiri/src/daemon/mod.rs:83-90`). The client mirrors this, with `SERVICE_SOCKET = "/run/kiri/docker.sock"` for the Linux system service (`crates/kiri/src/client.rs:135-141`).

The home default is for macOS. On Linux the daemon must run as root, so `socket_path_for` returns `/run/kiri/docker.sock`; a non-root process stops earlier with the message to run `sudo kiri host-access $USER` (`crates/kiri/src/daemon/mod.rs:122-131`, `crates/kiri/src/daemon/mod.rs:172-177`).

`BOUND_SOCKET` is a `OnceLock` (`crates/kiri/src/daemon/mod.rs:70`). The daemon stores the path it binds there (`crates/kiri/src/daemon/mod.rs:221`), so every later `socket_path()` call returns the same value.

On Linux with no `KIRI_SOCKET`, the daemon also computes the home socket (`crates/kiri/src/daemon/mod.rs:196-202`). If the primary socket answers, the daemon normally reports `engine already running` and returns. But when the primary root socket answers while the home socket does not, it moves `socket` to the home socket and continues (`crates/kiri/src/daemon/mod.rs:203-220`). When nothing answers, it binds the primary, and on Linux the home socket as a second listener when nothing answers there (`crates/kiri/src/daemon/mod.rs:256-262`).

## Startup sequence

`run` works in a fixed order. On Linux it fails fast unless the effective user identifier (UID) is zero, including inside a user namespace (`crates/kiri/src/daemon/mod.rs:122-131`, `crates/kiri/src/daemon/mod.rs:172-177`). `raise_open_files` then sets the soft limit to the hard limit; on macOS it caps the request at 10240, because macOS refuses more (`crates/kiri/src/daemon/mod.rs:106-120`). The reason: launchd starts the daemon with 256 file descriptors, each connection relayed for a published port holds four or five, and about 60 such connections killed the daemon with its VM (`crates/kiri/src/daemon/mod.rs:102-105`).

Before any thread starts, the daemon blocks `SIGINT` and `SIGTERM` (`crates/kiri/src/daemon/mod.rs:180-194`). Order matters here: a thread that started earlier could take the signal first, and the process would die without a shutdown, leaving the guest agent, its bridges and its nftables table behind (`crates/kiri/src/daemon/mod.rs:180-186`).

Then it checks for another daemon. If a connection to the chosen socket succeeds, the daemon logs `engine already running` and returns success, not an error, so launchd does not retry it (`crates/kiri/src/daemon/mod.rs:203-220`).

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

`bind_daemon_socket` creates the directory and sets the socket mode. Only `/run/kiri` is forced to mode `0o755`; a home socket's directory takes the process umask (`crates/kiri/src/daemon/mod.rs:742-747`). The socket gets mode `0o600` first, then a group grant. It also removes a stale socket file and the empty directory that a pre-0.2.3 bind mount left where the socket file is now:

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

The group choice follows Docker. With `KIRI_SOCKET_GROUP` set, Kiri chowns the socket to that group and sets mode `0o660` (`crates/kiri/src/daemon/mod.rs:822-825`, `crates/kiri/src/daemon/mod.rs:814-819`). Without it, a root Linux daemon also ends at `0o660`, with the `docker` group when present, else the `kiri` group, else root's group (`crates/kiri/src/daemon/mod.rs:760-793`). A non-root daemon keeps `0o600`. The mode is never world-writable, and the code falls back cleanly when the group is absent or not mapped, so the daemon still starts (`crates/kiri/src/daemon/mod.rs:784-792`).

On Linux the daemon also binds a socket for containers that mount the engine's socket. It sits beside the daemon's own as `docker.container.sock` (`crates/kiri/src/daemon/caller.rs:48-53`, `crates/kiri/src/daemon/mod.rs:250-255`). Each WSL distro gets its own socket under `/mnt/wsl/kiri/sockets/<NAME>/docker.sock`. `<NAME>` is the distro name, checked by `valid_distro_name`, so `../evil` is refused (`crates/kiri/src/daemon/mod.rs:930-938`), and it becomes `Caller::Wsl("<NAME>")` (`crates/kiri/src/daemon/mod.rs:862-867`). The directory is `0o750` and the socket is `0o660` (`crates/kiri/src/daemon/mod.rs:974-991`). The Windows path is in [17-windows-wsl.md](17-windows-wsl.md).

After the sockets come the engine. The daemon opens the image store root, calls `engine::Engine::boot(store)`, and logs `engine ready` with the version, the elapsed milliseconds and the socket (`crates/kiri/src/daemon/mod.rs:290-310`). If the data folder chosen in Settings → Storage is not there, because its volume is not mounted, the daemon does not make an empty store. It stays up and serves `storage::serve_unavailable`, so Settings → Storage can offer Retry or Reset to default; it does not exit, because launchd and systemd would only start it again (`crates/kiri/src/daemon/mod.rs:662-692`). Then the background work starts: restart recovery, the crash sender, the macOS container-files mount, the registry proxy source, `daemon_json::current` as the registry config source, a root-certificate preload so the first pull does not stall, the BuildKit idle watch, Kubernetes context sync and the container-domain routers (`crates/kiri/src/daemon/mod.rs:312-361`, `crates/kiri/src/daemon/mod.rs:326-332`).

## The accept loop and shutdown

Each listener gets its own accept thread. The main listener is served on the calling thread; the container and home listeners get named threads (`crates/kiri/src/daemon/mod.rs:415-426`). `accept` builds a closure that hands the stream to `api::serve` with the engine and the `Caller` (`crates/kiri/src/daemon/mod.rs:456-477`).

`serve_each_inner` is the loop. It takes one connection, takes a permit from the connection cap, captures the peer credentials on Linux before spawning, and starts a thread named `kiri-api`:

```rust
let spawned = std::thread::Builder::new().name("kiri-api".into()).spawn(move || {
    let _permit = permit;
    #[cfg(target_os = "linux")]
    let Ok(_seat) = admit_connection_for(&gate, &conn, pinned, &container_engine) else {
        return;
    };
    serve(conn);
});
```
(`crates/kiri/src/daemon/mod.rs:646-655`)

On Linux, `gate` checks group membership. `pinned` is the caller's credentials and cgroup, captured at `accept` before the thread starts, so a short-lived client or a reused process identifier (PID) cannot fool the check (`crates/kiri/src/daemon/mod.rs:632-640`, `crates/kiri/src/daemon/mod.rs:437-453`). `container_engine` exists only for the container listener, so the gate can ask whether the caller is one of the daemon's running containers. The check runs inside the new thread, so a slow user lookup holds up only that connection (`crates/kiri/src/daemon/mod.rs:648-651`).

The cap has two pools: `MAX_HOST_OPEN_CONNS = 512` shared by host and WSL callers, and `MAX_CONTAINER_OPEN_CONNS = 128` for containers (`crates/kiri/src/daemon/mod.rs:479-488`). A container that mounts the socket must never take the host's slots and starve the window's `/events`, `docker ps`, `exec` or `kiri stop` (`crates/kiri/src/daemon/mod.rs:479-488`). The pool comes from the caller: `Container` uses the container pool, `Host` and `Wsl` the host pool (`crates/kiri/src/daemon/mod.rs:563-568`). A full pool closes the new connection at once and logs a warning at most once every five seconds (`crates/kiri/src/daemon/mod.rs:627-631`, `crates/kiri/src/daemon/mod.rs:529-535`).

Shutdown is signal driven. The `kiri-signals` thread waits on the blocked set, unmounts Network File System (NFS) exports on macOS, removes the `/run/docker.sock` symlink when Kiri made it, removes every socket file, calls `engine.shutdown()`, sleeps 50 milliseconds before the VM is released, and exits with code 0 (`crates/kiri/src/daemon/mod.rs:388-413`).

```rust
std::thread::Builder::new().name("kiri-signals".into()).spawn(move || {
    let mut sig = 0;
    unsafe { libc::sigwait(&set, &mut sig) };
    diag::info!("engine shutting down", signal = sig);
    ...
    let _ = std::fs::remove_file(&sock);
    let _ = std::fs::remove_file(caller::container_socket(&sock));
    ...
    on_signal.shutdown();
    std::thread::sleep(std::time::Duration::from_millis(50));
    std::process::exit(0);
})?;
```
(`crates/kiri/src/daemon/mod.rs:390-413`)

On Linux, when Kiri owns the default socket and `KIRI_SOCKET` is unset, it best-effort links `/run/docker.sock` to `/run/kiri/docker.sock` if neither `/run/docker.sock` nor `/var/run/docker.sock` is occupied. On shutdown it removes that link only if it still points at Kiri's socket, so another engine's link is never removed (`crates/kiri/src/daemon/mod.rs:152-170`, `crates/kiri/src/daemon/mod.rs:363-372`, `crates/kiri/src/daemon/mod.rs:397-400`).

A stop differs from a process shutdown. `POST /kiri/stop` calls `engine.stop_all()` and returns `204` (`crates/kiri/src/daemon/api.rs:187-188`); the engine records the stop, so ordinary activity does not start the VM again. Only `POST /kiri/wake` clears it: `engine.unstop()`, then the VM starts, `204` (`crates/kiri/src/daemon/api.rs:183-186`). `POST /kiri/sleep` calls `engine.sleep_now()` and returns `204`; the process stays up and the VM sleeps (`crates/kiri/src/daemon/api.rs:189`).

```mermaid
stateDiagram-v2
    [*] --> Running
    Running --> Asleep: idle timeout
    Asleep --> Running: new request
    Running --> Stopped: stop_all
    Asleep --> Stopped: stop_all
    Stopped --> Running: wake unstop
    Running --> [*]: signal shutdown
```

The `stopped` marker file records a deliberate Stop across a quit. The window writes an empty file at `state_dir()/stopped` when it quits with the `stopOnQuit` setting on (`crates/kiri/src/ui/mod.rs:594-599`, `crates/kiri/src/ui/mod.rs:529-531`). It removes the marker before it starts or wakes a stopped engine (`crates/kiri/src/ui/mod.rs:1545-1557`). `kiri start` does the same on macOS: when no engine answers, it removes the marker and calls `update::start_engine`, then sends `/kiri/wake`:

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

`update::start_engine` starts the engine only if it is not running. On macOS it asks the LaunchAgent through `setup::start_agent` and polls `client::alive` 50 times at 50 milliseconds, then falls back to a direct spawn and polls 200 times, up to 10 seconds (`crates/kiri/src/update.rs:271-311`). The spawned daemon runs in its own session and writes `daemon.log` (`crates/kiri/src/update.rs:318-338`). `engine_start` tolerates a `404` from `/kiri/wake` because a Linux host engine has no VM to wake (`crates/kiri/src/main.rs:580-584`). The full update path is in [19-build-test-release.md](19-build-test-release.md).

## Caller: who is on the other end

A connection carries one piece of identity: where it arrived. That identity is a `Caller`:

```rust
pub enum Caller {
    Host,
    Container,
    Wsl(String),
}
```
(`crates/kiri/src/daemon/caller.rs:29-37`)

The identity never comes from what the other end says; it comes from the listener that accepted the connection (`crates/kiri/src/daemon/caller.rs:18-24`). The host listener makes `Host`, the container socket makes `Container`, a WSL socket makes `Wsl(name)`. On macOS a container reaches the daemon only through the VM's port relay, `ports::serve_engine_api` (`crates/kiri/src/daemon/caller.rs:20-24`).

Docker's API has nothing that changes the engine's own settings, but Kiri does, so a container given the socket must not reach them: "its settings, Stop, Sleep, ports, USB, the builder's limits" (`crates/kiri/src/daemon/caller.rs:1-9`). The rule is one short function:

```rust
const CONTAINER_MAY: &[(&str, &str)] = &[("POST", "/kiri/wake")];

fn container_may(method: &str, path: &str) -> bool {
    let kiri = path == "/kiri" || path.starts_with("/kiri/");
    !kiri || matches!(method, "GET" | "HEAD") || CONTAINER_MAY.contains(&(method, path))
}
```
(`crates/kiri/src/daemon/api.rs:139-145`)

A container may read Kiri's own state with `GET`. It may call exactly one changing endpoint, `POST /kiri/wake`, so `kiri start` works inside a container's shell. Every other non-read `/kiri/` request from a container is refused. This gates only Kiri's own `/kiri/` endpoints; a container keeps the full Docker Engine API, which is by design: mounting the engine socket is already a privileged act (`crates/kiri/src/daemon/caller.rs:11-16`):

```rust
if *caller == Caller::Container && !container_may(m, p) {
    http::error(w, 403, "this is changed in Kiri's window or with the kiri command on this machine, not from a container")?;
    return Ok(Next::Close);
}
```
(`crates/kiri/src/daemon/api.rs:157-162`)

The check is honest about its limit. A container with a writable host folder can still change Kiri's files, and a `--privileged` container or a host mount is as good as root (`crates/kiri/src/daemon/caller.rs:11-16`). The check stops quiet changes to Kiri's settings; it does not contain a hostile container.

## appwatch: the orphan engine

An engine can outlive its application. On the Mac the app carries the VM. If the app moves to the Trash, the engine still holds the buildx builder that "Build with Kiri" took for every docker context, and every later `docker build` fails on that orphan (`crates/kiri/src/appwatch.rs:1-8`). Kiri watches its own executable to catch that.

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

The watch looks every 30 seconds at `std::env::current_exe()`, the executable the process started from. It needs two misses in a row, so an update that swaps the app in between looks does not count as gone (`crates/kiri/src/appwatch.rs:19-28`). The path is the one the process started with, so a Linux package upgrade that replaces the file counts as still there.

The callback calls `buildwith::places().and_then(|p| p.give_back())`, putting back the builder choice that `take` saved, so the next start takes it again (`crates/kiri/src/buildwith.rs:230-240`, `crates/kiri/src/daemon/mod.rs:697-708`). Then it unmounts NFS, removes the sockets, shuts the engine down and exits with code 0 (`crates/kiri/src/daemon/mod.rs:708-724`), because launchd restarts on failure only and there is nothing left to restart. The window and `kiri-win`, the Windows front end, share the file, so Windows handles a renamed folder the same way (`crates/kiri/src/appwatch.rs:9-12`).

## Stale sockets and a stale `kiri`

Two different "stale" problems get two different answers.

The stale socket is handled at bind time. `bind_daemon_socket` removes a dead daemon's socket file and an old empty directory before it binds (`crates/kiri/src/daemon/mod.rs:748-750`). The live-daemon check runs first (`crates/kiri/src/daemon/mod.rs:203-220`), so a stale file is replaced and a live daemon is never disturbed.

The stale `kiri` is separate. A terminal may run an older copy from `~/.local/bin`, Homebrew or `/usr/local/bin`, so an update seems not to have happened. `stale_kiri` asks the login shell for the first `kiri` on the path:

```rust
pub fn stale_kiri() -> Option<PathBuf> {
    let ours = std::fs::canonicalize(our_kiri()?).ok()?;
    let shell = std::env::var("SHELL").ok().filter(|s| s.starts_with('/')).unwrap_or_else(|| "/bin/sh".into());
    let out = Command::new(&shell)
        .args(["-ilc", "command -v kiri"])
        ...
}
```
(`crates/kiri/src/stale.rs:11-19`)

`our_kiri` is this Kiri's own binary: the running executable on the Mac, or `/usr/bin/kiri` on Linux (`crates/kiri/src/stale.rs:34-41`). The `-ilc` flags run the shell as an interactive login shell and run one command, so the answer is the first `kiri` a terminal would run. When that binary's real path differs from `our_kiri`, the function returns the path. The window shows it as a notice with a remove command, and never deletes it (`crates/kiri/src/stale.rs:5-9`, `crates/kiri/src/ui/mod.rs:1164-1169`). The snap case is special-cased, because `/snap/bin/kiri` runs this snap's own binary (`crates/kiri/src/stale.rs:21-25`).

## Kiri's own daemon.json

Kiri has its own `daemon.json` in the state directory. It uses Docker's key names, so a copied setup works unchanged. Kiri reads the registry keys and keeps every other key; Docker Desktop's file is never read or written (`crates/kiri/src/daemon/daemon_json.rs:1-11`).

```rust
pub fn path() -> Option<PathBuf> {
    super::state_dir().ok().map(|d| d.join("daemon.json"))
}
```
(`crates/kiri/src/daemon/daemon_json.rs:37-39`)

The two keys are `insecure-registries` and `registry-mirrors` (`crates/kiri/src/daemon/daemon_json.rs:20-21`). The file is the daemon's, because pulls, pushes and logins happen there; Settings → Registries and `kiri registry` change it through `GET` and `POST /kiri/registries` (`crates/kiri/src/daemon/daemon_json.rs:7-9`).

A hand edit applies at the next pull, push or login, without a restart. Each time the daemon reads the settings, it takes one `stat`, and it re-reads the file only when its stamp changes: the modified time, the size and, where there is one, the inode, so an atomic rename counts as a new file (`crates/kiri/src/daemon/daemon_json.rs:41-52`, `crates/kiri/src/daemon/daemon_json.rs:99-117`). The limits are bounded: at most 16 mirrors, 256 insecure hosts, a 256 KiB file and 32 shown problems (`crates/kiri/src/daemon/daemon_json.rs:23-35`). A save writes a temporary file with mode `0o600` and renames it into place, so a reader never sees a half file and a private file stays private (`crates/kiri/src/daemon/daemon_json.rs:397-416`). It is private because Docker keys that Kiri does not read may hold a proxy credential (`crates/kiri/src/daemon/daemon_json.rs:396-399`).

It is separate from Docker's file for a concrete reason. Kiri has no dockerd; it runs its own registry client inside the daemon, and that client reads this file. Docker Desktop's `daemon.json` belongs to another program, so reading it would mix two engines' settings. Full registry behavior is in [11-images-and-registries.md](11-images-and-registries.md).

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

`connect_to` sets the read timeout on the socket, so the 120 seconds is how long a read may wait, not how long the connect may take (`crates/kiri/src/client.rs:174-179`). `op_header()` returns `X-Kiri-Op: <op>` when the request is part of a window action, and an empty string for a plain CLI call (`crates/kiri/src/diag/mod.rs:197-200`).

For `kiri start`, the client calls `request("POST", "/kiri/wake", None)`: empty body, no window action, so `op_header()` is empty. The bytes are, each line ending in carriage return and line feed:

```text
POST /kiri/wake HTTP/1.1
Host: kiri
Connection: close
Content-Type: application/json
Content-Length: 0
```

The daemon answers `204` with no body. Its `head` writes the server lines from the build:

```text
HTTP/1.1 204 No Content
Api-Version: <build>
Docker-Experimental: false
Ostype: linux
Server: Kiri/<version> (linux)
Connection: close
```
(`crates/kiri/src/daemon/http.rs:808-820`, `crates/kiri/src/daemon/api.rs:183-186`)

`alive()` is the cheapest probe. It sends `GET /_ping` with `X-Kiri-Background: 1` and returns true only for a 2xx answer (`crates/kiri/src/client.rs:469-471`). The background header marks a request as not use: the daemon calls `engine.touch()` only for a request without it, and touch delays the VM's idle sleep (`crates/kiri/src/daemon/api.rs:44-48`). `kiri_version` reads `KiriVersion`, or `Version` from an engine older than that field (`crates/kiri/src/client.rs:456-458`).

The not-running message is spoken for the platform:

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

Each process writes one JavaScript Object Notation (JSON) line per event to `<state>/logs/<part>.log`, where `<state>` is `~/.kiri` or `~/.kiri-dev`, and the part is `ui`, `daemon` or `cli`. The line carries time, level, part, message and named fields (`crates/kiri/src/diag/mod.rs:1-27`, `crates/kiri/src/diag/mod.rs:202-209`). The write is bounded and private:

```rust
pub fn append_to(path: &Path, line: &str, max: u64) -> io::Result<()> {
    static LOCK: std::sync::Mutex<()> = std::sync::Mutex::new(());
    let _held = LOCK.lock().unwrap_or_else(|e| e.into_inner());
    if std::fs::metadata(path).is_ok_and(|m| m.len() + line.len() as u64 + 1 > max) {
        ...
    }
    let open = || std::fs::OpenOptions::new().create(true).append(true).mode(0o600).open(path);
    ...
}
```
(`crates/kiri/src/diag/mod.rs:307-320`)

The log moves aside at 5 MiB and keeps `x.log.1` and `x.log.2` (`crates/kiri/src/diag/mod.rs:279-281`, `crates/kiri/src/diag/mod.rs:307-331`). The directory is `0o700` and the file `0o600`.

The engine also has a second file with a similar name. launchd opens `~/.kiri/daemon.log` write-only and hands it to the process as file descriptor 2, stderr. `capture_stderr` saves a copy of that descriptor, then replaces descriptor 2 with a pipe. The daemon reads the pipe, stamps each line, writes it to the JSON log, and echoes it to the saved descriptor, still the launchd file (`crates/kiri/src/diag/mod.rs:19-23`, `crates/kiri/src/diag/mod.rs:419-445`, `crates/kiri/src/diag/mod.rs:333-360`). So `~/.kiri/daemon.log` holds raw engine output and `~/.kiri/logs/daemon.log` holds the JSON events. launchd does not rotate the raw file, so the echo path trims it to its last 1 MiB once it passes 5 MiB (`crates/kiri/src/diag/mod.rs:343-360`, `crates/kiri/src/diag/mod.rs:362-385`).

`kiri diag logs --engine` reads the JSON log, not the raw one. The flag maps to `Part::Daemon`, whose name is `daemon` (`crates/kiri/src/diag/report.rs:192`, `crates/kiri/src/diag/mod.rs:58-64`). It reads `state/logs/daemon.log` and its `.1` file, keeps the last 50 lines by default, and filters to warnings and errors with `--errors` or to one action with `--op` (`crates/kiri/src/diag/report.rs:84-134`, `crates/kiri/src/diag/report.rs:181-214`). `kiri diag report` also attaches the raw `state/daemon.log` as "Engine output" (`crates/kiri/src/diag/report.rs:460-474`).

A panic in any part writes `~/.kiri/crashes/<unix time>-<part>.txt`. The daemon spawns a crash sender 30 seconds after start and every 6 hours (`crates/kiri/src/daemon/mod.rs:313-314`). Crash files go to Kiri Cloud only when the person turned on `crashReports` in `ui.json`, which is off by default (`crates/kiri/src/diag/report.rs:668-680`, `crates/kiri/src/diag/mod.rs:24-27`). The window and Diagnostics are in [14-native-window.md](14-native-window.md).

## Aha: the socket may move, private state may not

**Aha:** `KIRI_SOCKET` can point the socket anywhere, but `state_dir()` stays under `$HOME`. The comment: the socket "may point the socket anywhere, but it must not move private state into a directory another user can prepare" (`crates/kiri/src/daemon/mod.rs:62-64`). The paths are decoupled because their trust differs. A socket path is cheap and often set by a wrapper or test. The state directory holds the CA key that signs the container-domain certificates, the proxy settings and `daemon.json`, and the file is kept private because Docker keys Kiri does not read may hold a proxy credential (`crates/kiri/src/daemon/daemon_json.rs:396-399`).

The attack this stops: a local attacker creates `/tmp/kiri/` and owns it. The victim runs `sudo KIRI_SOCKET=/tmp/kiri/docker.sock kiri daemon`. Suppose `state_dir()` followed the socket's parent. The root daemon would create its CA key in a directory the attacker owns. The attacker reads the key and can impersonate the registry proxy or read intercepted Hypertext Transfer Protocol Secure (HTTPS) traffic. Or the attacker pre-plants a symlink at the expected CA-key name pointing at a sensitive file, and the root write follows it. Or the attacker pre-writes a `daemon.json` that lists `insecure-registries` pointing at the attacker's host, so every pull goes through the attacker.

Pinning state to `$HOME` defeats all three. Under `sudo` with its default environment, `$HOME` is root's home, which only root can prepare; the code trusts the `HOME` it is given, so the guarantee rests on the privileged launcher setting it to root's home, as `sudo` and the LaunchAgent do. The attacker may still choose the socket path, but a fresh bind creates a new file that the daemon sets to `0o600`, or `0o660` with a controlled group (`crates/kiri/src/daemon/mod.rs:750-756`). The attacker gains a path, not a directory of privileged files. That is also why the container and WSL sockets are created and chmodded by the daemon, never adopted from a pre-existing path (`crates/kiri/src/daemon/mod.rs:974-991`).

## Source map

| Path | What it holds | Key lines |
|------|---------------|-----------|
| `crates/kiri/src/daemon/mod.rs` | `run`, path rules, bind, accept, signal shutdown, WSL sockets | 62-100, 172-428, 456-660, 741-758 |
| `crates/kiri/src/daemon/caller.rs` | `Caller` and the container socket rule | 29-53 |
| `crates/kiri/src/appwatch.rs` | Executable watch, two misses at 30 seconds | 17-39 |
| `crates/kiri/src/stale.rs` | Older `kiri` on the login shell path | 11-41 |
| `crates/kiri/src/daemon/daemon_json.rs` | Kiri's registry settings file | 20-39, 95-117, 308-416 |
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
