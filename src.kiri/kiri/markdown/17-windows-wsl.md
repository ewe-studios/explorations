---
title: Windows and WSL 2
---

# Windows and WSL 2

Windows has no Linux kernel. Kiri's engine is a Linux program. So the engine runs in a distribution of the Windows Subsystem for Linux 2 (WSL 2). `kiri-win.exe` is one native Windows process: it holds the window, the pipe server, the bridge manager, the relay, the Domain Name System (DNS) answerer, and the port forwarder. It serves the Docker Application Programming Interface (API) on the named pipe (pipe) `\\.\pipe\kiri`, and carries every connection into WSL over one long-lived child.

That child is `wsl.exe -u root -- kiri bridge`. `wsl.exe` launches WSL; `-u root` runs as root inside the distribution; `--` ends `wsl.exe`'s flags. `kiri` is the Linux binary. It is also the engine, or daemon (the words mean the same here), and it provides `bridge` and `hostrelay`. This document follows the pipe, the frames, both pumps, the relay, engine start, setup, updates, the window, and the Windows Installer (MSI).

## 1. Why a pipe and one bridge

The docker command line interface (CLI) talks to an engine over a pipe. Kiri serves `\\.\pipe\kiri`, and also `\\.\pipe\docker_engine` while no other engine holds it (`crates/kiri-win/src/serve.rs:189-212`). Other clients open that pipe directly, so no Docker context, a named endpoint in the docker configuration, is needed.

The alternative is a Transmission Control Protocol (TCP) port. In WSL 2 the loopback address (local address 127.0.0.1, reachable only inside one machine) of a distribution is not Windows'. Microsoft's localhost relay forwards a distribution's loopback port to Windows', but it carries TCP only. Kiri does not use it for the API (`crates/kiri/src/bridge.rs:1-5`):

> A half-close travels as a frame of its own: WSL's localhost relay drops TCP half-closes, which `docker run` and `attach` depend on, so the API is not served that way.

A half-close is one side saying "I have sent everything" while it still reads. `docker run` sends the request body, half-closes, then reads container output. `docker attach` does the same with standard input. A transport that drops a half-close closes both directions too early or never signals the end of input. The pipe and the bridge send it as its own frame.

## 2. The connection path

The docker CLI sends Hypertext Transfer Protocol (HTTP) requests over the pipe. `kiri-win` accepts a client, gives the connection a number, and sends `OPEN` over the one child. Connection 0 is reserved for control frames: the hello, an `ACK` the bridge sends first, plus `PING` and `NOTE`. `kiri bridge` connects to the daemon's Unix socket for that number. Bytes flow as `DATA`, a half-close as `EOF`, a full close as `CLOSE`.

```mermaid
sequenceDiagram
    participant CLI as docker CLI on Windows
    participant PIPE as Named pipe kiri
    participant WIN as kiri-win
    participant WSL as wsl.exe
    participant BR as kiri bridge
    participant D as daemon
    CLI->>PIPE: HTTP request
    PIPE->>WIN: accepted instance
    WIN->>WSL: OPEN frame with id
    WSL->>BR: frame on child stdin
    BR->>D: connect for id over Unix socket
    WIN->>WSL: DATA frame
    WSL->>BR: frame on child stdin
    BR->>D: write bytes
    D-->>BR: reply bytes
    BR-->>WSL: DATA on child stdout
    WSL-->>WIN: frame on stdout
    WIN-->>PIPE: write bytes
    PIPE-->>CLI: HTTP response
    CLI->>PIPE: half close
    PIPE->>WIN: empty message
    WIN->>WSL: EOF frame
    WSL->>BR: frame on child stdin
    BR->>D: shutdown write only
    D-->>BR: last reply
    BR-->>WSL: last reply
    WSL-->>WIN: last reply
```

The pipe is in message mode: each write is one message with visible boundaries. An empty message is the half-close, because the docker CLI's pipe client reads an empty message as end of file (EOF) and sends one for `CloseWrite` (`crates/kiri-win/src/pipe.rs:1-6`). Overlapped input and output lets a thread start a call and continue while an event signals completion, so one thread reads while another writes (`pipe.rs:38-42`).

## 3. `pipe.rs`: one instance per connection

`Pipe::create` sets message mode, rejects remote clients, uses 64 kibibyte buffers, and allows 255 instances, Windows' maximum (`crates/kiri-win/src/pipe.rs:47-64`):

```rust
let open = PIPE_ACCESS_DUPLEX | FILE_FLAG_OVERLAPPED | if first { FILE_FLAG_FIRST_PIPE_INSTANCE } else { 0 };
let mode = PIPE_TYPE_MESSAGE | PIPE_READMODE_MESSAGE | PIPE_WAIT | PIPE_REJECT_REMOTE_CLIENTS;
let h = unsafe { CreateNamedPipeW(wide.as_ptr(), open, mode, 255, 64 * 1024, 64 * 1024, 0, sa_ptr) };
```

The default descriptor lets `Everyone` open a read-only connection; Kiri's protected one grants full access only to this user, the system account and Administrators (`pipe.rs:285-299`). Here `SY` is the system account, `BA` Administrators, `{sid}` the user's security identifier, and `GA` full access:

```rust
format!("D:P(A;;GA;;;SY)(A;;GA;;;BA)(A;;GA;;;{sid})")
```

`D:P` means a protected list with only these entries. If the descriptor cannot be built, `create` returns an error instead of using the default (`pipe.rs:55-60`). The `first` flag sets `FILE_FLAG_FIRST_PIPE_INSTANCE`, and a name already served answers `ERROR_ACCESS_DENIED` or `ERROR_PIPE_BUSY` (`pipe.rs:65-74`).

The accept loop runs in `serve::start` (`crates/kiri-win/src/serve.rs:273-298`):

```rust
let mut pipe = first;
loop {
    if pipe.connect().is_ok() {
        let hub = hub.clone();
        thread::spawn(move || serve(&hub, pipe));
    }
    pipe = loop {
        match Pipe::create(&pipe_name, false) {
            Ok(p) => break p,
            Err(e) => { /* every instance busy: sleep 100 ms, retry */ }
        }
    };
}
```

`first` is the instance `serve::start` created, and `connect` waits until a client arrives (`pipe.rs:144-154`). `serve` handles that one client on the new thread, and a new instance is created at once; when every instance is busy, the loop sleeps and retries (`serve.rs:282-296`).

Reads are overlapped. A write of an empty slice sends an empty message, which the client reads as EOF (`pipe.rs:175-190`). `Drop` disconnects and closes the handle (`pipe.rs:225-237`). `abort()` cancels waiting input and output, so a handover to a new process does not wait on a stalled flush (`pipe.rs:107-123`).

## 4. `serve.rs`: multiplexing over one bridge

The frame is a nine-byte header, then the data: one byte of kind, four bytes of connection number in big-endian order, four bytes of length in big-endian order (`crates/kiri-win/src/serve.rs:16-34`, `crates/kiri/src/bridge.rs:43-61`):

```rust
const OPEN: u8 = 1; const DATA: u8 = 2; const EOF: u8 = 3; const CLOSE: u8 = 4;
const ACK: u8 = 5; const NOTE: u8 = 6; const PING: u8 = 7;
```

Flow control is per connection and per direction. Each side may have at most `WINDOW`, 4 mebibytes, unacknowledged. The other side returns credit in an `ACK`, saying how many bytes it handed on. `ACK_EVERY` is one quarter of the window (`serve.rs:36-43`).

| Value | Name | Sent by | Meaning |
|---|---|---|---|
| 1 | `OPEN` | `kiri-win` | New connection; data `1` asks for credit on this connection, not the hello |
| 2 | `DATA` | both | Bytes of one connection, at most 64 kibibytes per frame |
| 3 | `EOF` | both | No more data from this side; a half-close |
| 4 | `CLOSE` | both | Gone both ways; from the bridge the data is the reason |
| 5 | `ACK` | both | Credit in bytes; on connection 0 it is the hello |
| 6 | `NOTE` | bridge | A log line on connection 0 about reaching the engine |
| 7 | `PING` | both | On connection 0; the bridge answers at once |

`header` (`serve.rs:2167-2190`):

```rust
fn header(kind: u8, id: u32, len: usize) -> [u8; 9] {
    let mut h = [0u8; 9];
    h[0] = kind;
    h[1..5].copy_from_slice(&id.to_be_bytes());
    h[5..].copy_from_slice(&(len as u32).to_be_bytes());
    h
}
```

The reader refuses a length above `MAX_FRAME`, 1 mebibyte, before allocating (`serve.rs:2162-2186`).

`Bridge::start` runs System32's `wsl.exe` and passes `kiri bridge`. `cfg.kiri` is the Linux binary, default `/usr/local/bin/kiri`; `cfg.socket` is the daemon socket, default `/var/lib/kiri-daemon/.kiri/run/docker.sock` (`serve.rs:75-96`, `serve.rs:1560-1577`):

```rust
let mut child = cmd.args(["-u", "root", "--", &cfg.kiri, "bridge", "--socket", &cfg.socket])
    .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null())
    .creation_flags(CREATE_NO_WINDOW).spawn()?;
```

`win::tool` resolves `wsl.exe` to System32, so a planted one never runs (`crates/kiri-win/src/win.rs:48-67`).

One thread reads every reply frame and never blocks on a connection: each connection has a reply queue and a counter, and a writer thread drains it. A client that stops reading passes `LIMIT` and is closed, not stalling the others (`serve.rs:1606-1652`). A `NOTE` on connection 0 is logged, and an `ACK` there is the hello (`serve.rs:1613-1628`).

The input loop takes credit before each `DATA`, and `take` waits while a whole window is unacknowledged, returning false when the connection closed or the client has gone (`serve.rs:2004-2011`, `serve.rs:1376-1393`):

```rust
if window.as_ref().is_some_and(|w| !w.take(n, || pipe.alive())) { break CLOSE; }
if bridge.send(DATA, id, chunk).is_err() { break CLOSE; }
/* ... */
if let Some((id, _)) = credit && done >= ACK_EVERY {
    let _ = bridge.send(ACK, id, &(done as u32).to_be_bytes());
}
```

`credit` holds the connection number and its `Window`. Credit runs both ways: `kiri-win` for what it writes to the client, the bridge for what it writes to the daemon. An older bridge sends no hello, so `kiri-win` uses a bounded 16-mebibyte queue for that connection (`serve.rs:41-43`).

A dead or silent `wsl.exe` is handled on the connection path. A bridge silent for `HELLO_WAIT` (20 seconds) is ended. `QUIET` is 2 seconds: a bridge silent that long is sent a `PING`, and one that does not answer within `PING_WAIT` (10 seconds) is ended; `SILENT_MOST` (two silent bridges) in a row makes the client be told why (`serve.rs:44-70`). `linger` waits up to 2 seconds after both half-closes, so the client reads the final EOF, not a broken-pipe error (`serve.rs:2149-2160`).

## 5. The WSL end: `crates/kiri/src/bridge.rs`

`kiri bridge` reads frames from standard input. Its first act is the hello, an `ACK` on connection 0 with data `1`, which says it does flow control and answers `PING` (`crates/kiri/src/bridge.rs:162-179`):

```rust
send(out, ACK, 0, &[1])?;
while let Some((kind, id, data)) = read_frame(&mut input)? {
    if kind == OPEN {
        let credit = data.first() == Some(&1);
        let window = credit.then(|| Arc::new(Window::default()));
```

Each `OPEN` starts a writer thread, whose connect to the daemon lets one waiting connection hold up no other (`bridge.rs:166-178`). It copies input to the daemon's socket, acknowledging as it goes; `queued` counts unacknowledged bytes and `done` counts since the last `ACK` (`bridge.rs:238-281`):

```rust
for op in rx {
    match op {
        Op::Data(d) => { let _ = s.write_all(&d); queued.fetch_sub(d.len(), Ordering::SeqCst); if done >= ACK_EVERY { /* send ACK */ } }
        Op::Eof => { let _ = s.shutdown(Shutdown::Write); }
        Op::Close => break,
    }
}
```

`Op::Eof` is the half-close made real: it shuts down only the write side, so the daemon can still reply; `Op::Close` shuts down both (`bridge.rs:274-280`). A reader thread per connection copies replies to standard output; `first` marks the first bytes, which tell the `Starter` the engine answers, and `take(n)` waits for credit (`bridge.rs:286-307`):

```rust
Ok(0) => break EOF,
Ok(n) => { if std::mem::take(&mut first) { starter.answered(); } if window.is_some_and(|w| !w.take(n)) { return; } let _ = send(out, DATA, id, &buf[..n]); }
Err(_) => break CLOSE,
```

All threads share one `Out`, a mutex around the writer, so frames from different connections never interleave (`bridge.rs:104`, `bridge.rs:134`).

The `Starter` starts the engine when its socket is missing or refuses. It starts once for all the connections during the start, and a failed start backs off from 5 seconds to 300 (`bridge.rs:89-94`, `bridge.rs:323-455`). Kiri Linux has no systemd; Ubuntu does, and `/usr/local/bin/kiri-start` uses it when present (`bridge.rs:98-99`, `crates/kiri-win/src/engine.rs:468-519`).

## 6. The relay: Windows loopback seen from WSL

A WSL 2 distribution has its own `127.0.0.1`, and Windows' firewall keeps the WSL network away from Windows' ports, so a proxy on Windows' loopback was unreachable from containers (`crates/kiri/src/hostrelay.rs:1-13`). Kiri has a relay here and a forwarder for the other direction.

On Windows, `relay.rs` starts `wsl.exe -u root -- kiri hostrelay` (`crates/kiri-win/src/relay.rs:97-108`):

```rust
let mut child = cmd.args(["-u", "root", "--", &kiri, "hostrelay"])
    .stdin(Stdio::piped()).stdout(Stdio::piped())
```

`kiri hostrelay` listens on the distribution's `127.0.0.1` for each configured proxy port, and on `192.168.65.254` for `host.docker.internal` and `host.kiri.internal`, Kiri's alias for the Windows host (`hostrelay.rs:1-19`, `hostrelay.rs:56-57`). Traffic to `192.168.65.254` reaches it through an `nftables` rule that rewrites the destination (destination network address translation, or DNAT), and it recovers the original port with `SO_ORIGINAL_DST` (`hostrelay.rs:12-19`, `hostrelay.rs:520-530`). Kiri fixes `192.168.65.254` as the host-gateway address containers use. Each connection returns as the same frames, and Windows' end dials Windows' loopback (`127.0.0.1`, then `::1` if it refuses).

```mermaid
flowchart LR
    E[Container or engine] -->|host.docker.internal| N[nftables DNAT]
    E -->|proxy on distro 127.0.0.1| H[kiri hostrelay in WSL]
    N --> H
    H -->|frames on wsl.exe stdout| R[relay.rs on Windows]
    R -->|dial 127.0.0.1 then IPv6 loopback| W[Windows service or proxy]
```

`relay.rs` passes three callbacks to `dial_side_with_host`, which moves frames between the two ends: the allowed ports, the Windows port that answered, and the local port of the `192.168.65.254` catch-all (`relay.rs:130-164`, `hostrelay.rs:995-1030`). The result maps Windows port to distribution port, which the window sends to the daemon (`relay.rs:280-288`).

The opposite direction is `ports.rs`. The WSL localhost relay sends only TCP on the Windows loopback; it never forwards User Datagram Protocol (UDP), and never binds a non-loopback interface for a publish such as `-p 0.0.0.0:8080:80`, host address, host port and container port (`crates/kiri-win/src/ports.rs:1-14`). `ports.rs` pushes Windows interface addresses to the daemon with `POST /kiri/win-ports` and runs a forwarder, and `serve.rs` inspects each request's first chunk with `is_port_affecting_request`, so a port change syncs before and after (`serve.rs:1996-2001`, `ports.rs:172-206`).

A Name Resolution Policy Table (NRPT) rule sends lookups for one suffix to a chosen server. Kiri adds one for `.kiri.local`, pointing at a DNS server on `127.0.0.1:53` that answers `127.0.0.1`, where the daemon's router sorts by name (`crates/kiri-win/src/dns.rs:1-39`).

## 7. `engine.rs`: starting and stopping the engine

The engine module is the window's daemon client and owns the lifecycle (`crates/kiri-win/src/engine.rs:1-6`, `engine.rs:119-125`). The state machine is driven by `Cmd`: `Start`, `Launch`, `Stop`, `Refresh` and container actions (`engine.rs:52-70`). `Stop` sets a gate, mirrored in `%LOCALAPPDATA%\Kiri\stopped`, so nothing starts WSL until Start or `kiri start` (`engine.rs:226-246`, `serve.rs:104-134`).

```mermaid
flowchart TD
    S[stopped] -->|Start or wake| B[booting]
    B -->|daemon answers| R[running]
    B -->|start failed| E[stopped with error]
    R -->|Stop| T[stopping]
    T -->|kiri distro terminated| S
    R -->|bridge died WSL restarted| B
```

`bring_up` emits `booting`, calls `ensure_daemon`, wakes the engine only when it was not stopped, and refreshes (`engine.rs:380-425`). A launch wakes the engine only when the engine said it was not stopped; not knowing is no reason to wake it. `Stop` calls `POST /kiri/stop`, falls back to `/kiri/sleep`, stops the bridge and relay, and terminates the Kiri distribution. `vmmemWSL` is the Windows process that holds the WSL virtual machine's memory, and terminating the distribution releases it (`engine.rs:154-166`):

```rust
if let Some(d) = crate::refuse::terminate_target(distro().as_deref(), crate::setup::KIRI_DISTRO) {
    let mut cmd = crate::win::tool("wsl.exe");
    crate::update::output_within(cmd.args(["--terminate", d]), crate::update::WSL_LIMIT)
}
```

`start_daemon` copies this version's engine into WSL, runs `systemctl start kiri`, and falls back to `/usr/local/bin/kiri-start` (`engine.rs:468-519`):

```rust
let started = crate::update::output_within(cmd.args(["-u", "root", "--", "systemctl", "start", "kiri"]), crate::update::WSL_LIMIT);
if !started.is_ok_and(|o| o.status.success()) {
    if let Ok(out) = crate::update::output_within(cmd.args(["-u", "root", "--", "/usr/local/bin/kiri-start"]), crate::update::WSL_LIMIT)
        && !out.status.success() { fatal_exit = out.status.code() == Some(2); }
}
```

It then waits 10 seconds for the daemon to answer, or 200 milliseconds after a fatal exit. Exit code 2 is fatal because `kiri-start` uses it when the filesystem is read-only, which no wait fixes; the check reads `/proc/mounts` and names the Kiri Linux virtual hard disk file (`engine.rs:507-514`). The distro is the one named at start, the one setup saved, or `kiri` (`engine.rs:112-117`).

## 8. `wslsync.rs` and `wslconfig.rs`: putting the engine in

The guest files ship inside `kiri-win.exe`: the engine `kiri`, the init program `kiri-init` (the first Linux process in a container), `kiri-start`, and `wsl.conf`. `wslsync.rs` embeds the last two as text (`crates/kiri-win/src/wslsync.rs:9-11`) and builds a script that copies the bundled `kiri` and `kiri-init`, then, for Kiri Linux, writes the embedded `kiri-start` and `wsl.conf`; it copies only files that differ, each through its own temporary file (`wslsync.rs:13-48`):

```rust
let mut s = format!("put() {{ cmp -s \"$1\" \"$2\" && return 0; cp -f \"$1\" \"$2.new.$$\" && chmod \"$3\" \"$2.new.$$\" && mv -f \"$2.new.$$\" \"$2\" && c=1 || fail; }}; \
  put \"$(wslpath -a {})\" {bin}/kiri 755; put \"$(wslpath -a {})\" {bin}/kiri-init 755; ", win("kiri"), win("kiri-init"));
```

`wslpath -a` turns a Windows path into a Linux path; `c=1` records a change (`wslsync.rs:22-48`). For Kiri Linux it also writes `kiri-start` and replaces the `[boot] command` line of `/etc/wsl.conf` with `awk`, leaving the rest (`wslsync.rs:33-67`). The script travels as base64 because control characters in an argument are not defined across `wsl.exe` (`wslsync.rs:33-45`). It runs with `-e sh -c`, not `--`, because after `--` the login shell would expand `$1` before `sh` read the script (`wslsync.rs:124-131`):

```rust
pub fn wsl_sh<'a>(distro: &'a str, script: &'a str) -> [&'a str; 8] {
    ["-d", distro, "-u", "root", "-e", "sh", "-c", script]
}
```

The embedded `wsl.conf` sets `[boot] systemd = false` and `command = /usr/local/bin/kiri-start >>/var/log/kiri.log 2>&1 &`, so the engine starts in the background on each boot. It sets `[user] default = root` and `[interop] enabled = false` with `appendWindowsPath = false`, so root in this distribution cannot start a Windows program (`contrib/wsl/kiri-linux/wsl.conf`).

`wslconfig.rs` handles Settings → Resources. All WSL 2 distributions share one virtual machine, so `processors` and `memory` under `[wsl2]` in `%USERPROFILE%\.wslconfig` set Kiri's engine too (`crates/kiri-win/src/wslconfig.rs:1-5`). Saving writes only those two keys and keeps the rest; they apply at the next WSL restart, which stops every distribution (`wslconfig.rs:297-345`). Integration settings link a user distribution's `/var/run/docker.sock` into the Kiri tree, so `docker` works there too (`crates/kiri-win/src/wslsync.rs:319-391`).

## 9. First run: `setup.rs`, `setup.html`, protocol

On first run, or when Kiri's Linux distribution has gone, the window opens on setup (`crates/kiri-win/src/setup.rs:352-368`, `crates/kiri-win/src/main.rs:201-204`). Progress lives in `%LOCALAPPDATA%\Kiri\setup.json` (`setup.rs:1-6`). The steps are Welcome, WSL, Restart, Choose a Linux, the Linux install, the engine, the Docker tools, and Ready (`setup-protocol.md:33-59`).

The page is `setup.html`, one file with its own stylesheet and script. It sends JavaScript Object Notation (JSON) strings to `window.webkit.messageHandlers.kiri.postMessage`, and receives state through `window.kiri.on`, which the page defines; the host sends events by evaluating JavaScript (`crates/kiri-win/src/setup-protocol.md:1-9`). The host has no C++ layer: a script before the page supplies `window.webkit` over WebView2's message channel (`crates/kiri-win/src/app.rs:76-88`):

```rust
window.webkit = { messageHandlers: { kiri: { postMessage: m =>
  window.chrome.webview.postMessage(typeof m === "string" ? m : JSON.stringify(m)) } } };
```

The protocol is one event type, `setup`, sent whenever anything changes; it carries the step, the chosen Linux, download sizes, progress, tasks, log and error (`setup-protocol.md:29-59`). The page sends `setup-install-wsl`, `setup-choose` and `setup-retry` (`setup-protocol.md:9-28`). `handles` accepts a `setup-` command, and `on_message` dispatches it on a worker thread so the window keeps drawing (`setup.rs:1108-1180`).

The WSL step downloads WSL's installer, then turns on Windows' optional features, the Windows Subsystem for Linux and Virtual Machine Platform, in one elevated run that asks for User Account Control approval. Exit code 3010 means a restart, and setup reopens after it (`setup.rs:669-744`). The Linux step imports Kiri Linux, or installs Ubuntu (`setup.rs:747-790`):

```rust
wsl_ok(quiet("wsl.exe").args(["--import", KIRI_DISTRO]).arg(base.join(KIRI_DISTRO)).arg(&tar).args(["--version", "2"]))?;
wsl_ok(quiet("wsl.exe").args(["-d", KIRI_DISTRO, "-u", "root", "--", "/usr/local/bin/kiri-start"]))?;
```

Each bundle file is checked against a build-embedded Secure Hash Algorithm with 256 bits (SHA-256), so a swapped file is refused (`setup.rs:147-173`):

```rust
let Some(want) = BUNDLE_SHA256.and_then(|m| m.split(';').find_map(|e| e.strip_prefix(rel).and_then(|r| r.strip_prefix('=')))) else {
    if cfg!(debug_assertions) { return Ok(path); }
    return Err(io::Error::other(format!("this build carries no checksum for {rel}")));
};
let got = sha256(&path)?;
if got != want { return Err(io::Error::other(format!("{rel} does not match (SHA-256 {got})"))); }
```

The tools step runs `setup-tools.ps1` from a checked file, never script text in the binary: Windows Defender quarantined an early Kiri for that dropper pattern (`setup.rs:908-933`, `crates/kiri-win/src/win.rs:8-12`). It installs `docker 29.9.2`, `Compose v5.8.0` and `buildx v0.38.1` (`setup.rs:909-914`). "Make Kiri the default" writes the `kiri` context, host `npipe:////./pipe/kiri`, and sets `currentContext` (`crates/kiri/src/setup_win.rs:1-17`).

## 10. `update.rs`: check, verify, and swap

The feed is one JSON file, `{"version", "url", "sha256"}`, at `KIRI_UPDATE_URL`; the default is `https://download.runkiri.com/latest-windows-x86_64.json` or the arm64 file (`crates/kiri-win/src/update.rs:1-17`, `update.rs:44-46`). The download uses `curl.exe`, as `kiri-win` has no Hypertext Transfer Protocol Secure (HTTPS) client; the largest accepted download is 2 gibibytes (`update.rs:47-48`, `update.rs:112-122`).

The download must match the feed's SHA-256 (`update.rs:213-217`), and Windows Installer itself then reads the MSI's property table through `msi.dll`. The MSI must carry Kiri's `UpgradeCode`, `{7C2E4B9A-5D13-4F8E-9B6A-0E1D3C5A7F21}`, the right platform, and a version newer than this build and equal to the feed's (`update.rs:342-363`):

```rust
if !upgrade.trim().eq_ignore_ascii_case(UPGRADE_CODE) { return Err(/* not a Kiri installer */); }
if !platform_matches(&msi_template(msi)?, crate::win::BUILD_ARCH) { return Err(/* another platform */); }
if !newer(&version, CURRENT) { return Err(/* not newer */); }
```

The platform check stops a 64-bit MSI replacing an Arm Kiri, since both share one `UpgradeCode` (`update.rs:8-12`). Windows will not replace a running executable, so the installer is staged in `%LOCALAPPDATA%\Kiri\update` and a helper installs it after this process quits (`update.rs:9-17`, `update.rs:259-294`):

```rust
cmd.args(["-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File"]).arg(&script)
    .args(["-Update", "-Msi"]).arg(&msi).arg("-WaitFor").arg(std::process::id().to_string());
spawn(CREATE_NO_WINDOW | CREATE_BREAKAWAY_FROM_JOB).or_else(|_| spawn(CREATE_NO_WINDOW))?;
```

The helper is `kiri.ps1 -Update`, a checked script file; a job object can kill its children, and breaking away lets the helper outlive Kiri. The new Kiri copies the engine into WSL and restarts the daemon with `restart_engine`, which succeeds only when `/version` reports this build (`update.rs:296-340`).

## 11. The window modules

The window is the same Hypertext Markup Language page as on the Mac and Linux, in Microsoft Edge WebView2; see [14-native-window.md](14-native-window.md) for the shared page.

- `app.rs`: window, tray icon, WebView2 controller, and page messages queued as jobs on the window thread (`crates/kiri-win/src/app.rs:1-8`, `app.rs:453-493`).
- `win.rs`: resolves tools to System32 and pins the dynamic link library (DLL) search path there, so a planted executable or DLL never loads (`crates/kiri-win/src/win.rs:1-67`).
- `page.rs`: serves `https://kiri.invalid/` from memory; `.invalid` never resolves (`crates/kiri-win/src/page.rs:13-27`). `NavigateToString` has a 1.57-megabyte limit and serves only the error page (`page.rs:61-81`).
- `client.rs`: opens `\\.\pipe\kiri`, one short connection per request and long-lived ones for events and logs (`crates/kiri-win/src/client.rs:1-6`).
- `term.rs`: a shell per tab on its own Windows pseudo console (ConPTY) (`crates/kiri-win/src/term.rs:1-5`).
- `hub.rs`: Docker Hub suggestions, cached a day, and a direct registry query for names such as `ghcr.io` (`crates/kiri-win/src/hub.rs:1-12`).
- `detail.rs`: the container page, its files read through the daemon because the Mac's Network File System (NFS) mount has no Windows equivalent (`crates/kiri-win/src/detail.rs:1-6`).
- `scan.rs`: an image's layers and its Grype vulnerability scan, Grype being a scanner, both from the engine (`crates/kiri-win/src/scan.rs:1-5`).
- `storage.rs`: a custom distro location, refused while its drive is offline (`crates/kiri-win/src/storage.rs:1-11`).
- `k8s.rs`: the single-node `kiri-k8s` cluster, with `kubectl` inside its node container (`crates/kiri-win/src/k8s.rs:1-12`).
- `usb.rs`: a Universal Serial Bus (USB) device shared with `usbipd-win` (`crates/kiri-win/src/usb.rs:1-7`).
- `dns.rs`: the `127.0.0.1:53` answerer and the NRPT rule for `.kiri.local` (`crates/kiri-win/src/dns.rs:1-39`).
- `ports.rs`: published UDP and non-loopback TCP ports forwarded to WSL (`crates/kiri-win/src/ports.rs:1-14`).
- `watch.rs`: Windows file changes forwarded to `POST /kiri/fs-events` as Linux file events (`crates/kiri-win/src/watch.rs:1-14`).
- `diag.rs`: both logs and the report; a panic is a log line (`crates/kiri-win/src/diag.rs:1-6`).
- `refuse.rs`: the reason a docker client is told when the engine cannot answer (`crates/kiri-win/src/refuse.rs:1-12`).

## 12. The MSI: `build.rs`, WiX 5

`build.rs` writes the icon and the version into `kiri-win.exe`, because Windows Installer replaces a file by comparing versions, and a file without one it judges by dates and may keep (`crates/kiri-win/build.rs:1-6`, `build.rs:27-63`). The version `1.2.3` becomes the tuple `1,2,3,0` in `commas`:

```rust
let rc = format!(r#"1 ICON "{ico}"
1 VERSIONINFO
FILEVERSION {commas}
PRODUCTVERSION {commas}
"#);
```

The installer is built with WiX 5, the Windows Installer XML (WiX) toolset; WiX 5 is the tool version, and it reads the version 4 schema namespace, which WiX 4 and 5 use (`installer/windows/kiri.wxs:24-25`). It is a per-user MSI, needs no administrator, lays the bundle in `%LOCALAPPDATA%\Kiri`, adds a Start menu entry and an Apps & features row, and opens Kiri at the end (`kiri.wxs:1-12`). The `UpgradeCode` never changes, so both architectures share it and cannot fight over one folder (`kiri.wxs:44-55`).

The files go into three components, keyed on registry values under the current user registry key `HKCU\Software\Kiri` (`kiri.wxs:105-160`). They include the program, engine, `kiri-init`, `kiri-linux.tar.gz`, `install.sh`, `kiri.ps1`, `LICENSE`, `NOTICE`, the setup scripts, and the `bin` folder with `docker.exe`, `kiri.exe` and the compose and buildx plugins (`kiri.wxs:112-158`). Uninstall runs `kiri.ps1 -Uninstall -IfSetUp` and deletes the folder; `CloseApplication` closes a running Kiri first (`kiri.wxs:150-177`).

The pages use the stock WiX dialogs, with a ready page showing folder, size and per-user scope (`kiri.wxs:179-232`). The art is `wix-dialog.bmp` and `wix-banner.bmp`; the licence is `license.rtf` (`kiri.wxs:186-192`).

## 13. Shared code by `#[path]`

`kiri-win` reuses files from the `kiri` crate. The attribute `#[path = "..."]` tells Rust to compile a file from another directory as this module (`crates/kiri-win/src/main.rs:20-158`). The set includes `ui/assemble.rs`, `ui/lang.rs`, `hostrelay.rs`, `dockerctx.rs`, `builds.rs`, `buildwith.rs`, `appwatch.rs`, `daemon/time.rs`, `flavor.rs`, `share.rs`, `import.rs`, and `crates/kiri-image/src/roots.rs` as `roots`; `engine.rs` also paths the window's `brands`, `sharing`, `needs`, `compose`, `composetech`, `usage`, `logins` and `weblogin` (`crates/kiri-win/src/engine.rs:20-42`).

The cost is coupling: a shared file may use only names both crates provide. `share.rs` needs `roots`, supplied from `kiri-image`; `builds.rs` calls `crate::daemon::time`, so `main.rs` declares that file at the top level and re-exports it: a `#[path]` inside an inline `mod` resolves from that module's folder, and that folder does not exist here, while a top-level one resolves from `src/` (`main.rs:87-116`). [01-architecture.md](01-architecture.md) covers the crate split.

## 14. Aha: one `wsl.exe` process for the life of the engine

**Aha:** `kiri-win` starts exactly one `wsl.exe` child for the bridge and multiplexes every Docker connection over it. It could start one per request: one request needs one stream for the request and one for the reply, and a process has two streams. That would be simple, and wrong for three reasons.

First, cost. Each start enters WSL as root and runs a new `kiri bridge`, which may start the engine; `START_LIMIT` is 25 seconds (`crates/kiri/src/bridge.rs:78-83`).

Second, state. The `Starter` learns whether the engine answers and backs off after a failure; that must outlive one request, or an engine that exits as it boots is started on every request (`bridge.rs:310-322`, `bridge.rs:355-414`).

Third, flow control. One bridge per connection would need its own `wsl.exe` and its own credit plumbing in every process. A shared bridge keeps a credit window for each connection, on that connection's writer thread, so a paused `attach` holds up only itself (`bridge.rs:7-20`). It pays the start once, keeps the engine's state, and isolates each connection.

## Source map

| Path | Lines | What it holds |
|---|---|---|
| `crates/kiri-win/src/main.rs` | 1-277 | Module set, `#[path]` reuse, startup, staged update |
| `crates/kiri-win/src/pipe.rs` | 1-350 | Pipe create, descriptor, overlapped read and write, drop |
| `crates/kiri-win/src/serve.rs` | 16-70 | Frame kinds, window sizes, timeouts |
| `crates/kiri-win/src/serve.rs` | 251-300 | Pipe accept loop and a new instance per connection |
| `crates/kiri-win/src/serve.rs` | 1535-1674 | `Bridge`, its start, and the reply reader |
| `crates/kiri-win/src/serve.rs` | 1788-2160 | One client's connection, flow control, `linger` |
| `crates/kiri-win/src/serve.rs` | 2162-2190 | `MAX_FRAME`, `header`, `read_frame` |
| `crates/kiri-win/src/relay.rs` | 1-288 | Windows host relay over `kiri hostrelay` |
| `crates/kiri/src/hostrelay.rs` | 1-60, 995-1030 | WSL end, `192.168.65.254`, dial on Windows |
| `crates/kiri-win/src/engine.rs` | 119-519 | Engine thread, start, health, stop, terminate |
| `crates/kiri-win/src/wslsync.rs` | 1-160 | Engine copy script, `wsl_sh`, `wsl.conf` |
| `crates/kiri-win/src/setup.rs` | 147-173, 352-1034 | Checks, steps, tools, finish |
| `crates/kiri-win/src/update.rs` | 1-363 | Feed, SHA-256, MSI checks, staged install |
| `installer/windows/kiri.wxs` | 24-232 | WiX package, components, dialogs |

## What to read next

- [00-overview.md](00-overview.md) for where the Windows side sits in the whole system.
- [01-architecture.md](01-architecture.md) for the crate split and the shared `#[path]` files.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) for the frame protocol on the guest side.
- [10-networking-and-domains.md](10-networking-and-domains.md) for ports, proxies and local names.
- [14-native-window.md](14-native-window.md) for the shared page and its JavaScript bridge.
- [19-build-test-release.md](19-build-test-release.md) for the bundle, the MSI and the release path.
