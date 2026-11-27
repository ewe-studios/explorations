---
title: Windows and WSL 2
---

# Windows and WSL 2

Windows has no Linux kernel. Kiri's engine is a Linux program. So the engine runs in a distribution of the Windows Subsystem for Linux 2 (WSL 2). The file `kiri-win.exe` is one native Windows application. It holds the window, the pipe server, the bridge manager, the Windows end of the relay, the Domain Name System (DNS) answerer, and the port forwarder. It serves the Docker Application Programming Interface (API) on the named pipe (pipe) `\\.\pipe\kiri`, and it carries every connection into WSL over one long-lived child.

The names in this chapter are easy to mix. Here is each one.

| Name | What it is | Where it lives |
|---|---|---|
| Kiri | the product | — |
| `kiri-win.exe` | the Windows application | `%LOCALAPPDATA%\Kiri` |
| `kiri.exe` | the Windows shim that forwards `kiri <command>` into WSL | `bin\kiri.exe` |
| `kiri` | the Linux binary: it is the engine, also called the daemon, and it provides `bridge` and `hostrelay` | `/usr/local/bin/kiri` |
| `kiri-init` | the first Linux process in a container | `/usr/local/bin/kiri-init` |
| `kiri-start` | the shell script that starts the engine | `/usr/local/bin/kiri-start` |

The child is `wsl.exe -u root -- kiri bridge`. `wsl.exe` launches WSL; `-u root` runs as root inside the distribution; `--` ends `wsl.exe`'s flags. The bridge is the WSL end of the pipe, a program that turns frames from Windows into bytes on the daemon's Unix socket. The relay is a second pair: `kiri hostrelay` in WSL and `relay.rs` on Windows, which carry connections to Windows' loopback. The port forwarder is `ports.rs`, which carries published container ports the other way, from WSL to Windows.

## 1. Why a pipe and one bridge

The docker command line interface (CLI) talks to an engine over a pipe. Kiri serves `\\.\pipe\kiri`, and also `\\.\pipe\docker_engine` while no other engine holds it (`crates/kiri-win/src/serve.rs:189-212`). Other clients open that pipe directly, so no Docker context, a named endpoint in the docker configuration, is needed.

The alternative is a Transmission Control Protocol (TCP) port. In WSL 2 the loopback address (local address 127.0.0.1, reachable only inside one machine) of a distribution is not Windows'. Microsoft's localhost relay forwards a distribution's loopback port to Windows', but it carries TCP only. Kiri does not use it for the API (`crates/kiri/src/bridge.rs:1-5`):

> A half-close travels as a frame of its own: WSL's localhost relay drops TCP half-closes, which `docker run` and `attach` depend on, so the API is not served that way.

A half-close is one side saying "I have sent everything" while it still reads. `docker run` sends the request body, half-closes, then reads container output. `docker attach` does the same with standard input. Such a transport closes both directions too early or never signals the end of input. The pipe and the bridge send it as its own frame.

## 2. The connection path

The docker CLI sends Hypertext Transfer Protocol (HTTP) requests over the pipe. `kiri-win` accepts a client, numbers the connection, and sends `OPEN` over the one child. Connection 0 is reserved for control frames: the hello, `PING` and `NOTE`. `kiri bridge` connects to the daemon's Unix socket for that number. Bytes flow as `DATA`, a half-close as `EOF`, a full close as `CLOSE`.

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
    BR->>D: connect for id
    WIN->>WSL: DATA frame
    WSL->>BR: frame
    BR->>D: write bytes
    D-->>BR: reply bytes
    BR-->>WSL: DATA on child stdout
    WIN-->>PIPE: write bytes
    PIPE-->>CLI: HTTP response
    CLI->>PIPE: half close
    WIN->>WSL: EOF frame
    WSL->>BR: frame
    BR->>D: shutdown write only
    D-->>BR: last reply
    BR-->>WSL: last reply
```

The pipe is in message mode: each write is one message. An empty message is the half-close, because the docker CLI's pipe client reads an empty message as end of file (EOF) and sends one for `CloseWrite` (`crates/kiri-win/src/pipe.rs:1-6`). Overlapped input and output lets a thread start a call and continue, so one thread reads while another writes (`pipe.rs:38-42`).

## 3. `pipe.rs`: one instance per connection

`Pipe::create` sets message mode, rejects remote clients, uses 64 kibibyte buffers, and allows 255 instances, Windows' maximum (`crates/kiri-win/src/pipe.rs:47-64`). The security descriptor is not the default. The source comment says the default descriptor also lets `Everyone` open a read-only connection (`pipe.rs:51-53`). Kiri uses a protected one: full access only to this user, the system account and Administrators (`pipe.rs:285-299`). Here `SY` is the system account, `BA` Administrators, `{sid}` the user's security identifier, and `GA` full access. The descriptor string is `D:P(A;;GA;;;SY)(A;;GA;;;BA)(A;;GA;;;{sid})`, where `D:P` means a protected list with only these entries. If the descriptor cannot be built, `create` returns an error instead of using the default (`pipe.rs:55-60`). The `first` flag sets `FILE_FLAG_FIRST_PIPE_INSTANCE`, and a name already served answers `ERROR_ACCESS_DENIED` or `ERROR_PIPE_BUSY` (`pipe.rs:65-74`).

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

`first` is the instance `serve::start` created, and `connect` waits until a client arrives (`pipe.rs:144-154`). `serve` handles that one client, and a new instance is created at once; when every instance is busy, the loop sleeps and retries (`serve.rs:282-296`).

Reads and writes are overlapped. A write of an empty slice sends an empty message, which the client reads as EOF (`pipe.rs:175-190`). `Drop` disconnects and closes the handle (`pipe.rs:225-237`). `abort()` cancels waiting input and output, so a handover (a new `kiri-win` process taking the pipe name as the old one exits) does not wait on a stalled flush (`pipe.rs:107-123`).

## 4. `serve.rs`: multiplexing over one bridge

The frame is a nine-byte header, then the data: one byte of kind, four bytes of connection number in big-endian order, four bytes of length in big-endian order (`crates/kiri-win/src/serve.rs:16-34`, `crates/kiri/src/bridge.rs:43-61`):

```rust
const OPEN: u8 = 1; const DATA: u8 = 2; const EOF: u8 = 3; const CLOSE: u8 = 4;
const ACK: u8 = 5; const NOTE: u8 = 6; const PING: u8 = 7;
```

Flow control is per connection and per direction. Each side may have at most `WINDOW`, 4 mebibytes, unacknowledged. The other side returns credit in an `ACK`, saying how many bytes it handed on. `ACK_EVERY` is one quarter of the window (`serve.rs:36-43`). The two `1` flags are separate signals: the `1` in `OPEN` is a request for credit on that new data connection, and the `1` in a connection-0 `ACK` is the bridge's hello, which says it supports credit and answers `PING`.

| Value | Name | Sent by | Meaning |
|---|---|---|---|
| 1 | `OPEN` | `kiri-win` | New connection; data `1` asks for credit on this connection, not the hello |
| 2 | `DATA` | both | Bytes of one connection, at most 64 kibibytes per frame |
| 3 | `EOF` | both | No more data from this side; a half-close |
| 4 | `CLOSE` | both | Gone both ways; from the bridge the data is the reason |
| 5 | `ACK` | both | Credit in bytes; on connection 0 it is the hello |
| 6 | `NOTE` | bridge | A log line on connection 0 about reaching the engine |
| 7 | `PING` | both | On connection 0; the bridge answers at once |

The `header` and `read_frame` functions build and parse this layout (`serve.rs:2167-2190`). Senders write `DATA` in chunks of at most 64 kibibytes. The reader accepts any frame up to `MAX_FRAME`, 1 mebibyte, and rejects a larger length before it allocates; the larger bound is a safety cap, not a sending size (`serve.rs:2162-2186`).

`Bridge::start` runs System32's `wsl.exe` and passes `kiri bridge`. `cfg.kiri` is the Linux binary, default `/usr/local/bin/kiri`; `cfg.socket` is the daemon socket, default `/var/lib/kiri-daemon/.kiri/run/docker.sock` (`serve.rs:75-96`, `serve.rs:1560-1577`):

```rust
let mut child = cmd.args(["-u", "root", "--", &cfg.kiri, "bridge", "--socket", &cfg.socket])
    .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null())
    .creation_flags(CREATE_NO_WINDOW).spawn()?;
```

`win::tool` resolves `wsl.exe` to System32, so a planted one never runs (`crates/kiri-win/src/win.rs:48-67`).

One thread reads every reply frame and never blocks: each connection has a reply queue and a counter, and a writer thread drains it. A client that stops reading passes its limit and is closed, not stalling the others (`serve.rs:1606-1652`). `LIMIT` is 8 mebibytes (2 × `WINDOW`) for a connection with credit; `LIMIT_NO_CREDIT` is 16 mebibytes for an older bridge (`serve.rs:41-43`). When the unacknowledged queue for that one connection passes its limit, only that connection is closed.

The input loop takes credit before each `DATA`, on an `Option<Arc<Window>>`, and uses `as_ref` so the `Arc` is borrowed, not moved (`serve.rs:2004-2011`, `serve.rs:1376-1393`):

```rust
if window.as_ref().is_some_and(|w| !w.take(n, || pipe.alive())) { break CLOSE; }
if bridge.send(DATA, id, chunk).is_err() { break CLOSE; }
```

The Windows `Window` type takes the `alive` closure: `fn take(&self, n: usize, alive: impl Fn() -> bool) -> bool`. The WSL end has its own `Window` type with `fn take(&self, n: usize) -> bool`; they are different types in different crates, not one overloaded function (`serve.rs:1376-1393`, `crates/kiri/src/bridge.rs:570-584`).

A dead or silent `wsl.exe` is handled on the connection path. A bridge silent for `HELLO_WAIT` (20 seconds) is ended. `QUIET` is 2 seconds: a bridge silent that long is sent a `PING`, and one that does not answer within `PING_WAIT` (10 seconds) is ended (`serve.rs:44-70`). `SILENT_MOST` is 2: a connection counts the bridges that `kiri-win` ended for saying nothing, and when the count reaches 2 it sends the client an HTTP refusal that names the reason. `bridge.kill` ends that bridge and its child processes. `linger` waits up to 2 seconds after both half-closes, so the client reads the final EOF, not a broken-pipe error (`serve.rs:2149-2160`).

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
        Op::Data(d) => {
            let _ = s.write_all(&d);
            queued.fetch_sub(d.len(), Ordering::SeqCst);
            done += d.len();
            if done >= ACK_EVERY { /* send ACK and reset done */ }
        }
        Op::Eof => { let _ = s.shutdown(Shutdown::Write); }
        Op::Close => break,
    }
}
let _ = s.shutdown(Shutdown::Both);
```

`Op::Eof` shuts down only the write side, so the daemon can still reply. `Op::Close` breaks the loop, and the shutdown after the loop ends both sides (`bridge.rs:274-281`).

A reader thread per connection copies replies to standard output. Its `window` is `Option<&Window>`, which is `Copy`, so `is_some_and` may consume it on each loop turn (`bridge.rs:286-307`):

```rust
Ok(0) => break EOF,
Ok(n) => {
    if std::mem::take(&mut first) { starter.answered(); }
    if window.is_some_and(|w| !w.take(n)) { return; }
    let _ = send(out, DATA, id, &buf[..n]);
}
Err(_) => break CLOSE,
```

`first` marks the first bytes, which tell the `Starter` the engine answers, and `take(n)` waits for credit. All threads share one `Out`, a mutex, so frames never interleave (`bridge.rs:104`, `bridge.rs:134`).

The `Starter` starts the engine when its socket is missing or refuses. It starts once for all the connections during the start. A failed start backs off from 5 seconds to 300 seconds, doubling each time (`bridge.rs:89-94`, `bridge.rs:323-455`). `start_daemon` tries `systemctl start kiri` for any distribution. Kiri Linux has no systemd, so that command fails and it runs `/usr/local/bin/kiri-start`; Ubuntu and larger distributions use the `kiri` systemd service, so the first command succeeds (`bridge.rs:98-99`, `crates/kiri-win/src/engine.rs:468-519`).

## 6. The relay: Windows loopback seen from WSL

A WSL 2 distribution has its own `127.0.0.1`, and Windows' firewall keeps the WSL network away from Windows' ports, so a proxy on Windows' loopback was unreachable from containers (`crates/kiri/src/hostrelay.rs:1-13`).

On Windows, `relay.rs` starts `wsl.exe -u root -- kiri hostrelay` (`crates/kiri-win/src/relay.rs:97-108`). `kiri hostrelay` listens on the distribution's `127.0.0.1` for each configured proxy port. It also listens on `192.168.65.254`, the address to which `host.docker.internal` and `host.kiri.internal` (Kiri's alias for the Windows host) resolve, and Kiri fixes that address as the host gateway (`hostrelay.rs:1-19`, `hostrelay.rs:56-57`). Traffic there reaches it through an `nftables` rule, nftables being the Linux packet filter. The rule rewrites the destination (destination network address translation, or DNAT), and the process recovers the original port with `SO_ORIGINAL_DST`, a socket option that returns the address before the rewrite (`hostrelay.rs:12-19`, `hostrelay.rs:520-530`). Each connection returns as the same frames, and Windows' end dials Windows' loopback (`127.0.0.1`, then the Internet Protocol version 6 (IPv6) loopback `::1` if that refuses).

```mermaid
flowchart LR
    E[Container or engine] -->|host.docker.internal| N[nftables DNAT]
    E -->|proxy on distro 127.0.0.1| H[kiri hostrelay in WSL]
    N --> H
    H -->|frames on wsl.exe stdout| R[relay.rs on Windows]
    R -->|dial 127.0.0.1 then IPv6 loopback| W[Windows service or proxy]
```

`dial_side_with_host` takes the input stream, the output writer, and three closures: one decides whether a port is allowed, one records the distribution port for a Windows target, and one records the local port of the `192.168.65.254` catch-all (`relay.rs:130-164`, `hostrelay.rs:995-1030`). The result maps Windows port to distribution port, which the window sends to the daemon (`relay.rs:280-288`).

The opposite direction is `ports.rs`. The WSL localhost relay sends only TCP on the Windows loopback; it never forwards User Datagram Protocol (UDP), and never binds a non-loopback interface for a publish such as `-p 0.0.0.0:8080:80` (`crates/kiri-win/src/ports.rs:1-14`). `ports.rs` pushes Windows interface addresses to the daemon with `POST /kiri/win-ports` and runs a forwarder. `serve.rs` inspects a request's first chunk with `is_port_affecting_request`; `before_container_op` syncs if the last sync is over 2 seconds old, and `after_container_op` syncs before the reply (`serve.rs:1996-2001`, `ports.rs:172-206`, `ports.rs:778-812`).

A Name Resolution Policy Table (NRPT) rule sends lookups for one suffix to a chosen server. Kiri adds one for `.kiri.local`, pointing at a DNS server on `127.0.0.1:53` that answers `127.0.0.1`, where the daemon's router sorts by name (`crates/kiri-win/src/dns.rs:1-39`).

## 7. `engine.rs`: starting and stopping the engine

The engine module is the window's daemon client and owns the lifecycle (`crates/kiri-win/src/engine.rs:1-6`, `engine.rs:119-125`). The state machine is driven by `Cmd`: `Start`, `Launch`, `Stop`, `Refresh` and container actions (`engine.rs:52-70`). `Stop` sets a gate, mirrored in `%LOCALAPPDATA%\Kiri\stopped`, so nothing starts WSL until Start or `kiri start` (`engine.rs:226-246`, `serve.rs:104-134`).

```mermaid
flowchart TD
    S[stopped] -->|Start or wake| B[booting]
    B -->|daemon answers| R[running]
    B -->|start failed| E[stopped with error]
    E -->|Start| B
    R -->|Stop| T[stopping]
    T -->|kiri distro terminated| S
    R -->|WSL restarted or bridge died| B
```

A Start always wakes the engine. A launch (the hidden start at sign-in) wakes it only when `/info` answers and reports `KiriStopped` false; if `/info` does not answer, the launch does not wake it, so a saved Stop is not undone (`engine.rs:380-425`). `wake()` sends `POST /kiri/wake`. `Stop` sends `POST /kiri/stop`; on a 404 the older `POST /kiri/sleep` is used. `Stop` then stops the bridge and relay and terminates the Kiri distribution with `wsl.exe --terminate`, releasing `vmmemWSL`, the Windows process that holds the WSL virtual machine's memory (`engine.rs:226-246`, `engine.rs:154-166`).

`start_daemon` copies this version's engine into WSL, runs `systemctl start kiri`, and falls back to `/usr/local/bin/kiri-start` (`engine.rs:468-519`). It then waits 10 seconds for the daemon to answer, or 200 milliseconds after a fatal exit. Exit code 2 is fatal because `kiri-start` uses it when the filesystem is read-only, which no wait fixes. The read happens inside the distribution: `probe_wsl_readonly` runs `wsl.exe -u root -e cat /proc/mounts`, parses it on Windows, and the message names the Windows `ext4.vhdx` path from `storage::current_vhdx()` (`engine.rs:449-465`, `engine.rs:507-514`). The distro is named at start, saved by setup, or `kiri` (`engine.rs:112-117`).

## 8. `wslsync.rs` and `wslconfig.rs`: putting the engine in

The guest files ship inside `kiri-win.exe`: the engine `kiri`, the init program `kiri-init`, `kiri-start`, and `wsl.conf`. `wslsync.rs` embeds the last two as text (`crates/kiri-win/src/wslsync.rs:9-11`) and builds a script that copies the bundled `kiri` and `kiri-init`, then, for Kiri Linux, writes the embedded `kiri-start` and `wsl.conf`. It copies only files that differ, each through its own temporary file (`wslsync.rs:13-48`). This excerpt shows the error path and the final read of `c`:

```rust
"c=0; fail() { echo \"$1\" >&2; exit 1; };
 put() { cmp -s \"$1\" \"$2\" && return 0; cp -f \"$1\" \"$2.new.$$\" && chmod \"$3\" \"$2.new.$$\" && mv -f \"$2.new.$$\" \"$2\" && c=1 || fail \"could not put $2 into WSL\"; };
 put \"$(wslpath -a ...)\" .../kiri 755; ..."
...
s + "[ $c = 1 ] && echo copied; true"
```

`wslpath -a` turns a Windows path into a Linux path; `c=1` records a change, and the final line prints "copied" only then. For Kiri Linux it also replaces the `[boot] command` line of `/etc/wsl.conf` with `awk`, leaving the rest (`wslsync.rs:33-67`). The script travels as base64 because argument control characters are not defined across `wsl.exe` (`wslsync.rs:33-45`). It runs with `-e sh -c`, not `--`, because after `--` the login shell would expand `$1` before `sh` read the script (`wslsync.rs:124-131`). The embedded `wsl.conf` sets `[boot] systemd = false` and `command = /usr/local/bin/kiri-start >>/var/log/kiri.log 2>&1 &`, so the engine starts in the background on each boot. It sets `[user] default = root` and `[interop] enabled = false` with `appendWindowsPath = false`, so root in this distribution cannot start a Windows program (`contrib/wsl/kiri-linux/wsl.conf`).

`wslconfig.rs` handles Settings → Resources. All WSL 2 distributions share one virtual machine, so `processors` and `memory` under `[wsl2]` in `%USERPROFILE%\.wslconfig` set Kiri's engine too (`crates/kiri-win/src/wslconfig.rs:1-5`). Saving writes only those two keys and keeps the rest; they apply at the next WSL restart, which stops every distribution (`wslconfig.rs:297-345`).

## 9. First run: `setup.rs`, `setup.html`, protocol

On first run, or when Kiri's Linux distribution has gone, the window opens on setup (`crates/kiri-win/src/setup.rs:352-368`, `crates/kiri-win/src/main.rs:201-204`). Progress lives in `%LOCALAPPDATA%\Kiri\setup.json` (`setup.rs:1-6`). The steps are Welcome, WSL, Restart, Choose a Linux distribution, its install, the engine, the Docker tools, and Ready (`setup-protocol.md:33-59`).

The page is `setup.html`, one file with its own stylesheet and script. It sends JavaScript Object Notation (JSON) strings to `window.webkit.messageHandlers.kiri.postMessage`, and receives state through `window.kiri.on`, which the page defines; the host sends events by evaluating JavaScript (`crates/kiri-win/src/setup-protocol.md:1-9`). The host has no C++ layer: a script before the page supplies `window.webkit` over WebView2's message channel (`crates/kiri-win/src/app.rs:76-88`):

```rust
window.webkit = { messageHandlers: { kiri: { postMessage: m =>
  window.chrome.webview.postMessage(typeof m === "string" ? m : JSON.stringify(m)) } } };
```

The protocol is one event type, `setup`, sent on each change, with the step, progress, tasks, log and error (`setup-protocol.md:29-59`). The page sends `setup-install-wsl`, `setup-choose` and `setup-retry` (`setup-protocol.md:9-28`); `on_message` dispatches each on a worker thread (`setup.rs:1108-1180`).

The WSL step downloads WSL's installer, then turns on Windows' optional features, the Windows Subsystem for Linux and Virtual Machine Platform, in one elevated run that asks for User Account Control approval. Exit code 3010 means a restart, and setup reopens after it (`setup.rs:669-744`). The distribution step imports Kiri Linux with `wsl --import`, or installs Ubuntu, then runs `/usr/local/bin/kiri-start` inside it (`setup.rs:747-790`).

Each bundle file is checked against a build-embedded Secure Hash Algorithm with 256 bits (SHA-256), so a swapped file is refused (`setup.rs:147-173`). The tools step runs `setup-tools.ps1` from a checked file, never script text in the binary: Windows Defender quarantined an early Kiri for that pattern (`setup.rs:908-933`, `crates/kiri-win/src/win.rs:8-12`). It installs `docker 29.9.2`, `Compose v5.8.0` and `buildx v0.38.1` (`setup.rs:913`). "Make Kiri the default" writes the `kiri` context, host `npipe:////./pipe/kiri`, and sets `currentContext` (`crates/kiri/src/setup_win.rs:1-17`).

## 10. `update.rs`: check, verify, and swap

The feed is one JSON object, `{"version": "...", "url": "...", "sha256": "..."}`, at the environment variable `KIRI_UPDATE_URL`. When unset, the default is `https://download.runkiri.com/latest-windows-x86_64.json`, or `https://download.runkiri.com/latest-windows-arm64.json` on Arm (`crates/kiri-win/src/update.rs:44-46`, `update.rs:137-138`). The download uses `curl.exe`, as `kiri-win` has no Hypertext Transfer Protocol Secure (HTTPS) client; the largest accepted download is 2 gibibytes (`update.rs:47-48`, `update.rs:112-122`).

The download must match the feed's SHA-256 (`update.rs:213-217`), and Windows Installer reads the MSI's property table through `msi.dll`. The MSI must carry Kiri's `UpgradeCode`, `{7C2E4B9A-5D13-4F8E-9B6A-0E1D3C5A7F21}`, the right platform, and a version equal to the feed's and newer than this build. This is an excerpt; the last error string is shortened (`update.rs:342-363`):

```rust
if !upgrade.trim().eq_ignore_ascii_case(UPGRADE_CODE) {
    return Err(io::Error::new(io::ErrorKind::InvalidData, "the update is not a Kiri installer"));
}
if version != promised {
    return Err(io::Error::new(io::ErrorKind::InvalidData, format!("the update is Kiri {version}, but the feed promised {promised}")));
}
if !newer(version, CURRENT) { return Err(/* not newer: excerpt */); }
```

The platform check stops a 64-bit MSI replacing an Arm Kiri, since both share one `UpgradeCode` (`update.rs:8-12`). Windows will not replace a running executable, so the installer is staged in `%LOCALAPPDATA%\Kiri\update` and a helper installs it after this process quits (`update.rs:9-17`, `update.rs:259-294`). The helper is `kiri.ps1 -Update`, a checked script file; a job object can kill its children, and breaking away lets the helper outlive Kiri. The new Kiri copies the engine into WSL and restarts the daemon with `restart_engine`, which succeeds only when `/version` reports this build (`update.rs:296-340`).

## 11. The window modules

The window is the same Hypertext Markup Language page as on the Mac and Linux, in Microsoft Edge WebView2; see [14-native-window.md](14-native-window.md).

- `app.rs`: window, tray, WebView2 controller, page jobs (`app.rs:1-8`, `app.rs:453-493`).
- `win.rs`: tools and DLLs resolved to System32 (`win.rs:1-67`).
- `page.rs`: `https://kiri.invalid/` from memory; the small error page uses `NavigateToString` (`page.rs:13-27`, `page.rs:61-81`).
- `client.rs`: `\\.\pipe\kiri`, short and long connections (`client.rs:1-6`).
- `term.rs`: a shell per tab on the Windows pseudo console (ConPTY) (`term.rs:1-5`).
- `hub.rs`: Docker Hub image search suggestions, cached a day (`hub.rs:1-12`).
- `detail.rs`: the container page, files read through the daemon (the Mac uses a Network File System (NFS) mount) (`detail.rs:1-6`).
- `scan.rs`: image layers and Grype scans from the engine (`scan.rs:1-5`).
- `storage.rs`: a custom distro location, refused while its drive is offline (`storage.rs:1-11`).
- `k8s.rs`: the `kiri-k8s` Kubernetes cluster, `kubectl` in the node container (`k8s.rs:1-12`).
- `usb.rs`: a Universal Serial Bus (USB) device shared with `usbipd-win`, Microsoft's sharing tool (`usb.rs:1-7`).
- `dns.rs`: `127.0.0.1:53` and the NRPT rule for `.kiri.local` (`dns.rs:1-39`).
- `ports.rs`: published UDP and non-loopback TCP ports forwarded to WSL (`ports.rs:1-14`).
- `watch.rs`: Windows file changes sent to `POST /kiri/fs-events` (`watch.rs:1-14`).
- `diag.rs`: both logs and the diagnostics report (`diag.rs:1-6`).
- `refuse.rs`: the reason a client is told when the engine cannot answer (`refuse.rs:1-12`).

## 12. The MSI: `build.rs`, WiX 5

`build.rs` writes the icon and the version into `kiri-win.exe`, because Windows Installer replaces a file by version and may keep a file without one (`crates/kiri-win/build.rs:1-6`, `build.rs:27-63`). The version `1.2.3` becomes the tuple `1,2,3,0` in `commas`, which fills the resource's `FILEVERSION` and `PRODUCTVERSION` lines.

The installer is built with WiX 5, the Windows Installer XML (WiX) toolset; WiX 5 is the tool version, and it reads the version 4 schema namespace (`installer/windows/kiri.wxs:24-25`). It is a per-user MSI, needs no administrator, lays the bundle in `%LOCALAPPDATA%\Kiri`, adds a Start menu entry and an Apps & features row, and opens Kiri at the end (`kiri.wxs:1-12`). The `UpgradeCode` never changes, so both architectures share it and cannot fight over one folder (`kiri.wxs:44-55`).

The files go into three components, keyed on registry values under `HKEY_CURRENT_USER` (`HKCU\Software\Kiri`), as per-user components must be (`kiri.wxs:105-160`). They include the program (`kiri-win.exe`, which "the program" always means here), the engine, `kiri-init`, `kiri-linux.tar.gz`, `install.sh`, `kiri.ps1`, the licence and notice, the setup scripts, and the `bin` tools `docker.exe`, `kiri.exe`, compose and buildx (`kiri.wxs:112-158`). Uninstall runs `kiri.ps1 -Uninstall -IfSetUp` and deletes the folder; `CloseApplication` closes a running Kiri first (`kiri.wxs:150-177`).

The pages use stock WiX dialogs and a ready page showing folder, size and scope (`kiri.wxs:179-232`). The art is `wix-dialog.bmp` and `wix-banner.bmp`; the licence is `license.rtf` (`kiri.wxs:186-192`).

## 13. Shared code by `#[path]`

`kiri-win` reuses files from the `kiri` crate. The attribute `#[path = "..."]` tells Rust to compile a file from another directory as this module (`crates/kiri-win/src/main.rs:20-158`). The set includes `ui/assemble.rs`, `ui/lang.rs`, `hostrelay.rs`, `dockerctx.rs`, `builds.rs`, `buildwith.rs`, `appwatch.rs`, `daemon/time.rs`, `flavor.rs`, `share.rs`, `import.rs`, and `kiri-image/src/roots.rs` as `roots`; `engine.rs` also paths the window's `brands`, `sharing`, `needs`, `compose`, `composetech`, `usage`, `logins` and `weblogin` (`crates/kiri-win/src/engine.rs:20-42`).

The cost is coupling: a shared file may use only names both crates provide. `share.rs` needs `roots` from `kiri-image`. `builds.rs` calls `crate::daemon::time`, so `main.rs` declares the `daemon` module at the top level: a `#[path]` inside it would resolve under `src/daemon/`, which does not exist, while the top-level path resolves from `src/` (`main.rs:87-116`). [01-architecture.md](01-architecture.md) covers the crate split.

## 14. Aha: one `wsl.exe` process for the life of the engine

**Aha:** `kiri-win` starts exactly one `wsl.exe` child for the bridge and multiplexes every Docker connection over it. It could start one per request: one request needs standard input and standard output (standard error is separate), and one process can carry both directions. That is simple, and wrong for three reasons.

First, cost. Each start enters WSL as root and runs a new `kiri bridge`, which may start the engine. `START_LIMIT` is 25 seconds: the most one start may take, including the wait for the daemon's socket (`crates/kiri/src/bridge.rs:78-83`).

Second, state. The `Starter` learns whether the engine answers and backs off after a failure; that must outlive one request, or an engine that exits as it boots is started on every request (`bridge.rs:310-322`, `bridge.rs:355-414`).

Third, flow control. One bridge per connection would need its own `wsl.exe` and its own credit plumbing in every process. A shared bridge keeps a credit window for each connection, on that connection's writer thread, so a paused `attach` holds up only itself (`bridge.rs:7-20`). It pays the start once, keeps the engine's state, and isolates each connection.

## Source map

Line ranges are selected sections, not whole files.

| Path | Lines | What it holds |
|---|---|---|
| `crates/kiri-win/src/main.rs` | 1-277 | Module set, `#[path]` reuse, startup, staged update |
| `crates/kiri-win/src/pipe.rs` | 1-350 | Pipe create, descriptor, overlapped read and write, drop |
| `crates/kiri-win/src/serve.rs` | 16-347 | Frame kinds, sizes, timeouts, accept loop |
| `crates/kiri-win/src/serve.rs` | 1426-1674 | `Hub`, `Bridge`, its start, and the reply reader |
| `crates/kiri-win/src/serve.rs` | 1784-2190 | One client's connection, flow control, `linger`, frames |
| `crates/kiri-win/src/relay.rs` | 1-288 | Windows host relay over `kiri hostrelay` |
| `crates/kiri/src/hostrelay.rs` | 1-60, 995-1030 | WSL end, `192.168.65.254`, dial on Windows |
| `crates/kiri-win/src/engine.rs` | 119-519 | Engine thread, start, health, stop, terminate |
| `crates/kiri-win/src/wslsync.rs` | 1-391 | Engine copy script, `wsl_sh`, `wsl.conf` |
| `crates/kiri-win/src/setup.rs` | 147-1180 | Checks, steps, tools, finish |
| `crates/kiri-win/src/update.rs` | 1-363 | Feed, SHA-256, MSI checks, staged install |
| `installer/windows/kiri.wxs` | 24-232 | WiX package, components, dialogs |

## What to read next

- [00-overview.md](00-overview.md) for where the Windows side sits in the whole system.
- [01-architecture.md](01-architecture.md) for the crate split and the shared `#[path]` files.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) for the frame protocol on the guest side.
- [10-networking-and-domains.md](10-networking-and-domains.md) for ports, proxies and local names.
- [14-native-window.md](14-native-window.md) for the shared page and its JavaScript bridge.
- [19-build-test-release.md](19-build-test-release.md) for the bundle, the MSI and the release path.
