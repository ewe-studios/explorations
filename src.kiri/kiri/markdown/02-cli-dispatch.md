---
title: Command Line Dispatch
---
# Command Line Dispatch

The `kiri` program is the command line of the Kiri container runtime. It is a thin dispatcher with two jobs. It runs Kiri's own subcommands, and forwards the Docker commands in its list to the Docker command line interface (CLI), which talks to the engine over a socket with the Docker Engine Application Programming Interface (API). The engine is Kiri's daemon. Names in capitals, such as `KIRI_DATA_DIR`, are environment variables. `Command::parse` builds one value from the argument vector, and a `match` in `main` runs it. Rust `#[cfg]` attributes select code per platform at compile time.

`main` initialises the flavor, collects the arguments, parses them, handles help or version, starts the log system, runs the dispatch match, and maps the result to an exit code. The flavor is the build variant: Kiri, Kiri Dev or a feature app. `flavor::init()` must run first, because Kiri Dev, a side-by-side build, sets the environment variable `KIRI_DATA_DIR` before any thread starts (`crates/kiri/src/flavor.rs:101`); it does nothing for the installed Kiri.

## Parsing: one value from the first word

`parse` takes the argument slice and returns an optional borrowed command. The scrutinee converts the first `Option<&String>` into `Option<&str>`, so string literals match.

```rust
// crates/kiri/src/main.rs:268
    fn parse(args: &'a [String]) -> Option<Command<'a>> {
        match args.first().map(String::as_str) {
            Some("-h" | "--help" | "help") => Some(Command::Help),
            Some("--version" | "-V" | "-v") if args.len() == 1 => Some(Command::Version),
            // … the other arms, ending with `_ => None,`
```

Every arm carries its platform gate; some guards also read `args[1..]`. Each variant keeps what its handler needs.

```rust
// crates/kiri/src/main.rs:201
#[derive(Debug, PartialEq, Eq)]
enum Command<'a> {
    Help,
    Version,
    Daemon(&'a [String]),
    #[cfg(target_os = "linux")]
    Bridge(&'a [String]),
    #[cfg(target_os = "linux")]
    HostRelay(&'a [String]),
    #[cfg(target_os = "linux")]
    HostAccess(&'a [String]),
    // … Share, Start, Update, Docker, Wsl, and every app command
}
```

Two-word commands keep the verb in the slice. `parse` matches the `raw` verbs `run`, `pull`, `images` and `rmi`. The `run` function of `diag` matches `logs` and `report`; of `share`, `login`, `logout`, `status`, `names`, `reserve`, `release` and a target; of `k8s`, `start`, `stop`, `status`, `delete` and `set`; of `machine`, `create`, `list`, `shell`, `start`, `stop`, `restart` and `delete`; of `usb`, `list`, `attach` and `detach`.

The `start` arms show the guard style:

```rust
// crates/kiri/src/main.rs:296
            // `kiri 3000`: share a port straight away.
            #[cfg(any(unix, windows))]
            Some(a) if share::is_shorthand(a) => Some(Command::Share(args)),
            // Bare (or `-h`/`--help`): the window's Start (`kiri start NAME` is docker's start).
            #[cfg(unix)]
            Some("start") if args[1..].iter().all(|a| matches!(a.as_str(), "-h" | "--help")) => Some(Command::Start(&args[1..])),
            #[cfg(windows)]
            Some("start") if args[1..].iter().all(|a| matches!(a.as_str(), "-h" | "--help")) => Some(Command::Start(args)),
```

The final arms are the passthroughs. The Docker list is `docker::COMMANDS`, not every Docker command. A name outside both lists gives `None`.

```rust
// crates/kiri/src/main.rs:327
            #[cfg(any(target_os = "macos", target_os = "linux"))]
            Some("update") if !docker::is_container_update(&args[1..]) => Some(Command::Update(&args[1..])),
            #[cfg(unix)]
            Some("diag") => Some(Command::Diag(&args[1..])),
            #[cfg(any(target_os = "macos", target_os = "linux"))]
            Some("ui") => Some(Command::Ui(args)),
            #[cfg(any(unix, windows))]
            Some(c) if docker::handles(c) => Some(Command::Docker(args)),
            // Windows: the engine's commands, by the `kiri` in WSL.
            #[cfg(windows)]
            Some(c) if wsl::COMMANDS.contains(&c) => Some(Command::Wsl(args)),
            _ => None,
        }
    }
```

```mermaid
flowchart TD
    A[first word] --> B{help or version flags}
    B -->|yes| C[print and exit 0]
    B -->|no| D{a name Kiri claims}
    D -->|yes| E[the matching Command variant]
    D -->|no| F{a name in docker or WSL list}
    F -->|yes| G[Command Docker or Command Wsl]
    F -->|no| H[no match]
    H --> I[app launch with no args]
    H --> J[usage and exit 1]
```

## The dispatch match

`main` matches `Option<Command>`; each arm returns `std::io::Result<()>`. These arms show four kinds: a module handler, a variant with logic, the passthroughs, and the two `None` paths.

```rust
// crates/kiri/src/main.rs:343
fn main() -> ExitCode {
    flavor::init();
    let args: Vec<String> = std::env::args().skip(1).collect();
    let parsed = Command::parse(&args);
    // … help and version print and return; diag::init starts the log part
    let result: std::io::Result<()> = match parsed {
        Some(Command::Help | Command::Version) => unreachable!(),
        #[cfg(unix)]
        Some(Command::RawRun(rest)) => run::run(rest),
```

```rust
// crates/kiri/src/main.rs:448
        Some(Command::Start(rest)) => {
            if !rest.is_empty() {
                println!("{START_USAGE}");
                Ok(())
            } else {
                engine_start()
            }
        }
        #[cfg(windows)]
        Some(Command::Start(all)) => wsl::run(all),
```

```rust
// crates/kiri/src/main.rs:504
        Some(Command::Docker(all)) => {
            engine_version_check();
            docker::run(all)
        }
        #[cfg(windows)]
        Some(Command::Wsl(all)) => wsl::run(all),
        // Opening Kiri.app: set up on first launch, then the window.
        #[cfg(target_os = "macos")]
        None if args.is_empty() && setup::launched_from_app() => {
            setup::first_launch();
            ui::run(true, None)
        }
        None => {
            eprintln!("{}", usage());
            return ExitCode::FAILURE;
        }
    };
```

The order of the two `None` arms is the precedence. On macOS, an empty argument list that came from the app bundle runs `first_launch` and then the window. Any other `None` prints the usage text to standard error and returns `ExitCode::FAILURE`, which is 1. A returned `io::Result` is handled after the match (see Exit codes).

## The collision rules, and the tests that prove them

Three names and one number need a rule. Each rule is a pure function of the arguments with a test.

**`kiri update`** is Kiri's update, unless an argument is not `--check`, `-h` or `--help`. Docker's `update` always changes a container, so any other word makes the command Docker's.

```rust
// crates/kiri/src/docker.rs:24
pub fn is_container_update(args: &[String]) -> bool {
    args.iter().any(|a| !matches!(a.as_str(), "--check" | "-h" | "--help"))
}

pub fn handles(command: &str) -> bool {
    COMMANDS.contains(&command)
}
```

```rust
// crates/kiri/src/docker.rs:85
    #[test]
    fn update_alone_is_kiris_and_with_a_container_is_dockers() {
        let a = |v: &[&str]| v.iter().map(|s| s.to_string()).collect::<Vec<_>>();
        assert!(!is_container_update(&a(&[])));
        assert!(!is_container_update(&a(&["--check"])));
        assert!(!is_container_update(&a(&["--help"])));
        assert!(is_container_update(&a(&["--memory", "256m", "web"])));
        assert!(is_container_update(&a(&["web"])));
        assert!(is_container_update(&a(&["--restart", "always", "web"])));
    }
```

So `kiri update --memory 256m web` falls through to `Command::Docker`, because `"update"` is in the Docker list. On Windows `Command::Update` does not exist, so `kiri update` and `kiri update --check` are Docker's there.

**`kiri start`** is Kiri's Start only when the other arguments are help flags. `all` is true for an empty slice, so bare `kiri start` and `kiri start -h` reach `Command::Start`; `kiri start web` becomes `Command::Docker`.

```rust
// crates/kiri/src/main.rs:741, in every_advertised_command_dispatches_in_main
        assert!(matches!(Command::parse(&["start".to_owned(), "--help".to_owned()]), Some(Command::Start(_))));
        assert!(matches!(Command::parse(&["start".to_owned(), "-h".to_owned()]), Some(Command::Start(_))));
        assert!(matches!(Command::parse(&["start".to_owned(), "web".to_owned(), "--help".to_owned()]), Some(Command::Docker(_))));
```

`kiri start -h` keeps `["-h"]`, so the arm prints `START_USAGE`; bare `kiri start` keeps an empty slice and reaches `engine_start`, which on macOS first removes the `stopped` marker and starts an engine that is not alive, then checks it and asks it to wake.

```rust
// crates/kiri/src/main.rs:571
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
    // 404: a Linux host's engine, which has no VM to wake and no Stop.
    if !r.ok() && r.status != 404 {
        return Err(std::io::Error::other(r.error()));
    }
    println!("Kiri is started");
    Ok(())
}
```

**`kiri 3000`** is the Share shorthand, because a bare number is not a Docker command. `share::is_shorthand` accepts a port above zero that fits `u16`, or a `host:port` pair (`crates/kiri/src/share.rs:869`). The arm passes the full vector, so `kiri 3000 myapp` keeps `myapp` as the name asked for in the share. The Share service is Kiri Cloud.

**`kiri version`** without a dash stays Docker's. The dash forms are Kiri's only when they are the sole argument; the plain word is in the Docker list and prints Docker's client and server versions (`crates/kiri/src/main.rs:738`).

## Docker passthrough

On Unix the passthrough replaces `kiri` with `exec`; `exec` returns only when the new program cannot start, and output, signals and the exit code belong to Docker. On Windows the code exits with the child's status.

```mermaid
sequenceDiagram
    participant U as User
    participant K as kiri
    participant S as Kiri socket
    participant D as docker CLI
    U->>K: kiri run -d nginx
    K->>K: Command parse gives Command Docker
    K->>S: check alive with ping
    K->>S: GET version for the engine version check
    S-->>K: version answer or none
    K->>D: exec docker run with DOCKER_HOST set
    D->>S: Docker Engine API over the unix socket
    S-->>D: response or stream
    D-->>U: output and exit code
```

This is the Unix path. On Windows, `client::check_alive` probes the named pipe, `engine_version_check` is an empty stub, and the final step is `std::process::exit`.

`client::alive` answers a boolean from `GET /_ping`. `client::check_alive` returns an error when the engine does not answer, with an operating-system-specific message.

```rust
// crates/kiri/src/client.rs:469
pub fn alive() -> bool {
    send("GET", "/_ping", None, "X-Kiri-Background: 1\r\n").is_ok_and(|r| r.ok())
}
```

```rust
// crates/kiri/src/client.rs:531
pub fn check_alive() -> io::Result<()> {
    check_alive_with(not_running_message())
}
```

The Docker names are a constant. Docker's `import` is left out, because `kiri import` is Kiri's own.

```rust
// crates/kiri/src/docker.rs:15
pub const COMMANDS: &[&str] = &[
    "attach", "build", "builder", "buildx", "commit", "compose", "container", "cp", "create", "diff", "events", "exec", "export", "history", "image", "images",
    // … 48 names in all, from attach to wait; "import" is not one
    "run", "save", "search", "start", "stats", "stop", "system", "tag", "top", "unpause", "update", "version", "volume", "wait",
];
```

On Unix, `docker::run` sets the environment variable `DOCKER_HOST` to Kiri's socket, removes `DOCKER_CONTEXT`, and checks that the engine answers. It also sets `BUILDX_BUILDER` to `builds::BUILDER.get()`, which is `"kiri-build"` for Kiri, when buildx knows that builder and the person has not chosen one.

```rust
// crates/kiri/src/docker.rs:36
pub fn run(args: &[String]) -> io::Result<()> {
    let docker = client::docker_cli().ok_or_else(|| io::Error::other("no docker CLI found; open Kiri once to set it up"))?;
    let socket = client::socket()?;
    client::check_alive()?;
    let mut cmd = std::process::Command::new(docker);
    cmd.args(args).env("DOCKER_HOST", format!("unix://{}", socket.display())).env_remove("DOCKER_CONTEXT");
    if std::env::var_os("BUILDX_BUILDER").is_none() && buildx_knows(crate::builds::BUILDER.get()) {
        cmd.env("BUILDX_BUILDER", crate::builds::BUILDER.get());
    }
    Err(cmd.exec())
}
```

```rust
// crates/kiri/src/docker.rs:56
#[cfg(windows)]
pub fn run(args: &[String]) -> io::Result<()> {
    crate::setup_win::heal_quietly();
    let beside = std::env::current_exe().ok().and_then(|e| Some(e.parent()?.join("docker.exe"))).filter(|d| d.is_file());
    let status = std::process::Command::new(beside.unwrap_or_else(|| "docker.exe".into()))
        .args(["--context", crate::flavor::CONTEXT.get()])
        .args(args)
        .env_remove("DOCKER_HOST")
        .env_remove("DOCKER_CONTEXT")
        .status()
        .map_err(|e| io::Error::other(format!("could not run docker.exe ({e}); open Kiri once to set it up")))?;
    std::process::exit(status.code().unwrap_or(1))
}
```

`flavor::CONTEXT` is `Name("kiri", "kiri-dev")`; `.get()` is `&'static str` and gives `"kiri"` for the installed Kiri, the value behind `--context kiri` (`crates/kiri/src/flavor.rs:95`). `builds::BUILDER` is `Name("kiri-build", "kiri-dev-build")` (`crates/kiri/src/builds.rs:18`). Both the `--context` array and the `BUILDX_BUILDER` `env` call take that `&str`.

On Unix, `client::docker_cli` looks on `PATH`, then in `../Resources/bin/docker`, then in Kiri Lite's folder; Kiri Lite is the download-only build (`crates/kiri/src/client.rs:693`). It keeps tools in `<data root>/cli`, such as `~/Library/Application Support/Kiri/cli` on macOS or `~/.local/share/kiri/cli` on Linux (`crates/kiri-image/src/store.rs:288`). Each tool is pinned:

| Tool | Version | Pinned by |
|---|---|---|
| Docker CLI | `29.9.2` | SHA-256 digest |
| Compose | `v5.8.0` | SHA-256 digest |
| buildx | `v0.38.1` | SHA-256 digest |

Four sets exist: Apple Silicon and Intel (`MacArch::HOST` picks one), Linux x86-64 and arm64, Windows x86-64, and Windows on Arm (`crates/kiri/src/cli_pins.rs:45`). `tools::ensure` downloads the missing files on first launch, checks each digest and installs it; a wrong digest deletes the file (`crates/kiri/src/tools.rs:72`, `:109`).

`engine_version_check` is Unix-only and called only from the Docker arm. It speaks only when the engine reports a different Kiri version, to standard error.

```rust
// crates/kiri/src/main.rs:596
fn engine_version_check() {
    let me = env!("CARGO_PKG_VERSION");
    if me == "0.0.0" || !client::alive() {
        return;
    }
    let Some(engine) = client::request("GET", "/version", None).ok().filter(|r| r.ok()).and_then(|r| client::kiri_version(&r.json()).map(str::to_owned)) else { return };
    if engine != me && engine != "0.0.0" {
        let exe = std::env::current_exe().map(|p| p.display().to_string()).unwrap_or_else(|_| "kiri".into());
        eprintln!("kiri: this kiri ({exe}) is {me}, but the engine runs {engine}. Restart the engine to use one version (Kiri → Restart engine), or remove the older kiri.");
    }
}
```

A checkout builds `0.0.0`, and an engine may too; both, and an engine that does not answer, stay quiet. On Windows the function is an empty stub, so a mismatch is never reported there (`crates/kiri/src/main.rs:590`).

## Every subcommand

`+` separates platforms in the table, and a trailing `error` means the command parses but fails there. "Unix" means Linux and macOS. "Windows via WSL" means Windows runs the Linux binary inside the Windows Subsystem for Linux (WSL). All paths are under `crates/kiri/src/`. Two commands, `hostrelay` and `host-access`, are not advertised. Grype is Anchore's vulnerability scanner; k3s is a small Kubernetes distribution.

| Command | Platform | What it does | Entry function | Source |
|---|---|---|---|---|
| `help`, `-h`, `--help` | all | Usage, exit 0 | parse arm, early in `main` | `main.rs:348` |
| `--version`, `-V`, `-v` | all | Version, exit 0 | parse arm, early in `main` | `main.rs:352` |
| `daemon` | Unix + Windows error | Runs the engine | `daemon::run` | `daemon/mod.rs:172` |
| `bridge` | Linux | WSL 2 relay end, `--socket PATH` | `bridge::run` | `bridge.rs:108` |
| `hostrelay` | Linux | Relay on stdin and stdout | `hostrelay::run` | `hostrelay.rs:1077` |
| `host-access` | Linux | Root onboarding, exit 10 | `hostaccess::run` | `hostaccess.rs:132` |
| `raw run` | Unix | One container, own guest | `run::run` | `run.rs:118` |
| `raw pull`, `raw images`, `raw rmi` | Unix | Image store, no daemon | `images::pull`, `list`, `remove` | `images.rs:17`, `:65`, `:92` |
| `bench` | macOS | Lifecycle benchmark | `bench::run` | `bench.rs:41` |
| `boot` | macOS | Boots the guest | `boot::run` | `boot.rs:10` |
| `setup` | macOS + Windows | Context, shell path, agent, domains | `setup::run`, `setup_win::run` | `setup.rs:175`, `setup_win.rs:55` |
| `share` | Unix + Windows | Tunnels a port or container | `share::run` | `share.rs:2045` |
| `start` | all | Wakes the engine | `engine_start`, `wsl::run` | `main.rs:571`, `wsl.rs:349` |
| `build-with` | Unix + Windows | Builder for `docker build` | `buildwith::cli` | `buildwith.rs:444` |
| `domains` | Unix + Windows via WSL | Router ports | `domains_cli::run` | `domains_cli.rs:79` |
| `doctor` | Unix + Windows | One line per check | `doctor::run` | `doctor.rs:67` |
| `storage` | Unix + Windows via WSL | Location, usage, reclaim | `storage_cli::run` | `storage_cli.rs:150` |
| `registry` | Unix + Windows via WSL | Registries and mirrors | `registry_cli::run` | `registry_cli.rs:39` |
| `scan` | Unix + Windows via WSL | Grype scan, `--json`, `--history` | `scan_cli::run` | `scan_cli.rs:288` |
| `k8s` | Unix + Windows via WSL | Kubernetes (k8s) from k3s | `k8s::run` | `k8s.rs:505` |
| `machine` | Unix + Windows via WSL | Linux machines | `machine::run` | `machine.rs:54` |
| `usb` | Unix + Windows via WSL | Universal Serial Bus (USB) devices | `usb::run` | `usb.rs:31` |
| `import` | macOS + Windows | OrbStack or Docker Desktop | `import::run` | `import.rs:1793` |
| `vm` | macOS | Virtual machine (VM) networking | `vm_cli::run` | `vm_cli.rs:127` |
| `update` | macOS + Linux | macOS installs, Linux prints the link | `update::run` | `update.rs:477` |
| `diag` | Unix + Windows via WSL | `logs` and `report` | `diag::run` | `diag/report.rs:70` |
| `ui` | macOS + Linux | `kiri ui` | `ui::run`, `window` | `main.rs:485`, `:543` |
| any Docker command | Unix + Windows | Replaces with the Docker CLI | `docker::run` | `docker.rs:36`, `:57` |
| engine command on Windows | Windows | Linux `kiri` in WSL | `wsl::run` | `wsl.rs:349` |

On Windows, `kiri daemon` parses to `Command::Daemon`, but prints `START_USAGE` for help and `WINDOWS_DAEMON_ERROR` otherwise (`crates/kiri/src/main.rs:165`, `:389`); the engine is in WSL. Windows also sends `diag`, `k8s`, `machine`, `usb`, `domains`, `registry`, `scan` and `storage` through `wsl.exe`, as listed in `wsl::COMMANDS` (`crates/kiri/src/wsl.rs:19`).

On Linux, `kiri ui` follows the build's `window` feature: with it, `ui::run` opens the window; without it, `main`'s `window` runs `/usr/lib/kiri/kiri-window`, or reports that the package has none (`crates/kiri/src/main.rs:538`, `:543`).

## `kiri raw`: the guest with no daemon

`kiri raw run` is the smallest complete path from an image name to a running process. It boots Kiri's guest, the Linux virtual machine, opens the image store, sends missing layers, runs one container, streams output, shuts the guest down, and exits with its code.

`o` is the parsed `Options`; `image` is a `kiri_image::Image`; `id` is a fresh 12-hex-digit identifier; `layers` holds the digests, top layer first; `argv` is the entrypoint plus the command; `env` is the image environment plus the `-e` values. `flags` is a `u32` from `kiri_proto::run_flags`: `REMOVE` is 1, `NET_NONE` is 2 (`crates/kiri-proto/src/lib.rs:483`).

```rust
// crates/kiri/src/run.rs:140
    let req = RunRequest {
        id: &id,
        layers: &layers,
        argv: &argv,
        env: &env,
        cwd: o.workdir.as_deref().unwrap_or(&image.config.working_dir),
        user: o.user.as_deref().unwrap_or(&image.config.user),
        hostname: &id,
        flags: run_flags::NET_NONE | if o.remove { run_flags::REMOVE } else { 0 },
    };
```

The network flag is always `NET_NONE`, so a raw container gets only loopback; the usage text says bridged networking comes later (`crates/kiri/src/run.rs:12`). The guest is booted with `BootOptions { data_disk: true, ..Default::default() }` (`crates/kiri/src/run.rs:131`). `ensure_layers` sends only the layers that `guest.has_layer` does not report (`crates/kiri/src/run.rs:84`). The process ends with `std::process::exit(r.code)` (`crates/kiri/src/run.rs:174`).

No Docker socket and no daemon take part; the only channel is Kiri's own link to the guest (see [06-guest-wire-protocol.md](06-guest-wire-protocol.md)). `images.rs` keeps the same split for images: it calls `kiri_image::Client::pull` directly and reads or removes images through `Store`. `raw pull` takes exactly one name and rejects anything else with its usage text (`crates/kiri/src/images.rs:17`); `raw images` sorts by name and prints a table; `raw rmi` removes each named image through `store.remove_image` (`crates/kiri/src/images.rs:65`, `:92`).

## `kiri doctor`: a list of checks and one exit code

`doctor` changes nothing. `checks()` builds a `Vec<Check>`, one per area, with a `name`, `status` and `detail`; the status is `ok`, `warn` or `fail` (`crates/kiri/src/doctor.rs:26`, `:107`). It accepts an empty list, `--json`, or a help word; anything else is an input error. A failed check calls `std::process::exit(1)`, so `main` cannot repeat the failure as a second `kiri:` line (`crates/kiri/src/doctor.rs:88`).

The text form is one line per check: the name padded to 13 columns, the status word padded to 5, then the detail. The JavaScript Object Notation (JSON) form is one object with an `ok` flag and a `checks` array of `name`, `status` and `detail`; the flag is false when any check fails (`crates/kiri/src/doctor.rs:737`).

On Unix the engine is asked four endpoints in order: `/_ping`, `/version`, `/info` and `/kiri/domains` (`crates/kiri/src/doctor.rs:104`). Nothing else is asked after `/_ping` fails. The requests carry `X-Kiri-Background: 1`, so they do not count as use; use is activity that counts in usage accounting and keeps an idle VM awake (`crates/kiri/src/client.rs:312`). The engine part gives the lines `engine`, `http`, `https` and `storage` (`crates/kiri/src/doctor.rs:777`); `checks()` then inserts `docker`, and macOS adds `names`. `http` and `https` are the Hypertext Transfer Protocol and HTTP Secure routers. On Windows the engine lines come from the `kiri` inside WSL, asked without `kiri-start`, the helper that starts the engine, so a stopped engine stays stopped; the `docker` line comes from the user's own `docker.exe` (`crates/kiri/src/doctor.rs:626`).

## `kiri diag logs` and `kiri diag report`

`diag` has two verbs: `logs` reads Kiri's files, and `report` builds one redacted file for the Kiri team. Each process appends one event to `~/.kiri/logs/<part>.log`; an event is one JSON object, and a line is one text line. The parts are `ui`, `daemon` and `cli` (`crates/kiri/src/diag/mod.rs:47`).

```json
{"time":"2026-10-28T09:41:07.123Z","level":"warn","part":"daemon","msg":"container exited","fields":{"id":"3f2a9c1e0b7d","exit_code":"137"}}
```

`time` is RFC 3339 in UTC with milliseconds, always the same width, so a text sort orders events. `level` is `error`, `warn`, `info` or `debug`; `fields` is present only when it has entries, and every value is a string (`crates/kiri/src/diag/mod.rs:264`).

`logs` takes `--ui` or `--window`, `--engine` or `--daemon`, and `--cli`; with no part flag it reads all three in the order `daemon`, `ui`, `cli` (`Part::ALL`). It keeps the last 50 events by default. `--errors` keeps only `error` and `warn`. `-n N` sets the count, and the joined form `-n50` also works. `-f` follows the files, polling every 400 milliseconds.

A read covers the current file and its moved-aside `.1` file, takes the last 512 kibibytes of each, sorts by the `time` text and keeps the last `n` events (`crates/kiri/src/diag/report.rs:121`). Rotation keeps `x.log.1` and `x.log.2`; `diag` never reads `.2`.

One log may reach 5 mebibytes (`crates/kiri/src/diag/mod.rs:279`). A line past that moves the file to `.1` and `.1` to `.2`; two moved-aside files are kept (`crates/kiri/src/diag/mod.rs:281`). One write per line under a process lock keeps two commands from interleaving (`crates/kiri/src/diag/mod.rs:307`).

Redaction happens on the way in. Every message and field passes through `redact::patterns`, which replaces each match with `[redacted]` (`crates/kiri/src/diag/redact.rs:53`).

| Rule | What it removes |
|---|---|
| Home | `$HOME`, written as `~`; Windows drives, doubled JSON, `/mnt/c/...` and WSL home forms |
| Known secret | the signed-in Kiri Cloud token, at least 8 characters, wherever it appears |
| Private key | a whole PEM block with `PRIVATE KEY` |
| URL user info | everything before `@` in `scheme://...@host` |
| Authorization | `Authorization` values and `Bearer` tokens |
| JSON values | values of keys that contain token, password, secret, api_key, access_key, private_key, credential, cookie, session or auth |
| Assignments | `KEY=value`, `key: value`, `key = value`, and `--flag value` |
| Tokens | JSON Web Tokens, email addresses, and 26 prefixes such as `ghp_`, `sk_live_`, `xoxb-`, `AKIA`, `AIza`, `npm_` and `pypi-` |

`Redactor::home_only()` applies the home rule and patterns to a printed path; `Redactor::for_user()` adds the signed-in token for a report (`crates/kiri/src/diag/redact.rs:30`).

`report` writes one file with mode `0600`, owner only, named `kiri-report-YYYYMMDD-HHMMSS.txt` on the Desktop or in the home folder (`crates/kiri/src/diag/report.rs:525`). `--out PATH` or `-o PATH` chooses another path; otherwise Kiri reveals the file on macOS. `--send` uploads the same text to Kiri Cloud and prints the identifier (`crates/kiri/src/diag/report.rs:566`). The report holds only the tail of each log: the last 300 events, at most 120 kibibytes per log, from a 512-kibibyte read (`crates/kiri/src/diag/report.rs:54`). The 1-mebibyte limit is a backstop: `body` cuts the text and appends `[… cut to fit 1 MB]`, so the cut is not silent (`crates/kiri/src/diag/report.rs:640`).

## Log start-up happens before dispatch, and after help

On Unix, `main` starts the log system after the early help and version exit and before the dispatch match. The part is `daemon` only for `kiri daemon` alone, `ui` for `kiri ui` and for an app launch, and `cli` otherwise. The `ui` arm exists only in a build with the window.

```rust
// crates/kiri/src/main.rs:361
        let asking_help = args.iter().any(|a| matches!(a.as_str(), "-h" | "--help"))
            || matches!(args.get(1).map(String::as_str), Some("help"));
        diag::init(match args.first().map(String::as_str) {
            Some("daemon") if !asking_help && args.len() == 1 => diag::Part::Daemon,
            #[cfg(any(target_os = "macos", all(target_os = "linux", feature = "window")))]
            Some("ui") if !asking_help => diag::Part::Ui,
            #[cfg(target_os = "macos")]
            None if setup::launched_from_app() => diag::Part::Ui,
            _ => diag::Part::Cli,
        });
```

```rust
// crates/kiri/src/diag/mod.rs:217
pub fn init(part: Part) {
    let _ = PART.set(part);
    if let Ok(op) = std::env::var("KIRI_OP")
        && valid_op(&op)
    {
        std::mem::forget(enter_op(op));
    }
    install_panic_hook();
    if part != Part::Cli {
        capture_stderr();
    }
}
```

An op identifies one window action. `new_op` builds `<kind>-<4 hex digits>`. `valid_op` accepts a non-empty op of at most 40 ASCII letters, digits and hyphens. `enter_op(String) -> OpScope` sets it for the thread; `OpScope` is a tuple struct over the previous value, and it puts that value back when dropped; `std::mem::forget` keeps this one for the whole process.

```rust
// crates/kiri/src/diag/mod.rs:172
pub fn valid_op(op: &str) -> bool {
    !op.is_empty() && op.len() <= 40 && op.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'-')
}
```

The part matters three times. It chooses the log file, `~/.kiri/logs/<part>.log`. It names the crash file, `~/.kiri/crashes/<unix seconds>-<part>.txt`. And it decides whether standard error becomes a log stream: `ui` and `daemon` send their standard error through a pipe, and `cli` does not, so a command's message reaches the terminal directly.

Help requests skip that treatment. Top-level help and version return before this block. For a subcommand, `asking_help` is true, so a help request is logged as `cli`, never as `daemon` or `ui`. This keeps a help message out of the engine's stderr pipe and out of the daemon log.

## Exit codes and error printing

Most handlers return `std::io::Result<()>`, and `main` maps the result after the dispatch match. Success is `ExitCode::SUCCESS`, which is 0. Failure is `ExitCode::FAILURE`, which is 1, and the error text goes to standard error with the `kiri: ` prefix.

```rust
// crates/kiri/src/main.rs:521
    match result {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            // The subcommand only: arguments can carry values.
            #[cfg(unix)]
            if !e.to_string().starts_with("usage:") {
                // Opened from Finder or the Dock there is none: "open" (#250).
                diag::warn!("command failed", command = args.first().map_or(Some("open"), |a| (a.len() <= 20 && a.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'-')).then_some(a.as_str())).unwrap_or(""), error = e);
            }
            eprintln!("kiri: {e}");
            ExitCode::FAILURE
        }
    }
}
```

The macro borrows `e` with `to_string(&e)`, so the next `eprintln!` can use it. A usage error is not logged again. The `command` field is the first argument only when it is at most 20 ASCII letters, digits or hyphens; a stranger token leaves it empty, and no argument gives `open`. The branch is Unix-only, so Windows logs nothing.

Some handlers take over the exit path. `host-access` returns `ExitCode::from(code)`, where code 10 means done but a new sign-in is needed (`crates/kiri/src/main.rs:417`, `crates/kiri/src/hostaccess.rs:29`). `doctor` exits 1 directly. `raw run` exits with the container's code. `wsl::run` exits with the code from `wsl.exe`. `docker::run` replaces the process, so the exit code is Docker's own.

## The Aha: the help text is a tested contract

The help text is the `USAGE_LINES` array (`crates/kiri/src/main.rs:112`), which `usage()` joins (`:160`). It and the dispatcher are separate artefacts; tests hold them in step. The test reads every advertised line, takes the first word after `kiri `, and requires a `Some` command that is not `Command::Docker`.

```rust
// crates/kiri/src/main.rs:618
    fn advertised_subcommands(help: &str) -> Vec<&str> {
        help.lines()
            .filter_map(|line| line.strip_prefix("usage: ").unwrap_or(line).trim_start().strip_prefix("kiri "))
            .filter_map(|rest| rest.split_whitespace().next())
            .collect()
    }

    // … (the other tests)

    #[test]
    fn every_advertised_command_dispatches_in_main() {
        let help = usage();
        let mut count = 0;
        // … for each subcommand: require Some and not Docker; then assert!(count > 0)
    }
```

The second condition is sharp: a command that is advertised but swallowed by the passthrough would look correct and behave like Docker. Three cases are special-cased: `COMMAND` to `Docker`, `PORT` to `Share`, and each `raw` verb. `count > 0` stops an empty help text from passing.

The companion test, `usage_lists_only_commands_for_this_os`, checks the names that must appear and must not appear. Every platform lists `start`, `doctor`, `domains`, `storage`, `registry`, `scan`, `diag`, `PORT`, `share`, `k8s`, `usb` and `machine`. Unix adds `daemon`, `ui`, `build-with`, `update` and `raw`. macOS adds `setup`, `update`, `vm`, `import`, `bench`, `boot` and excludes `bridge`. Linux lists `bridge` and `update`, wants the usage line `kiri update --check` and not `kiri update [--check]`, and excludes the macOS-only commands. Windows lists `setup`, `build-with`, `import` and none of the Unix-only names (`crates/kiri/src/main.rs:633` to `:685`).

**Aha:** these tests prove that every advertised command has a dispatch arm that is not the Docker passthrough, and that each platform advertises its required set and not the other platform's names. They do not prove that a hidden command exists: `hostrelay` and `host-access` are hidden by design and have no usage line. Adding an advertised subcommand means a usage line and an arm; a usage line without an arm fails the first test, which is why the help lines carry `#[cfg]` attributes.

## Source map

All paths are under `crates/kiri/src/`.

| File | Key lines |
|---|---|
| `main.rs` | 112, 268, 343, 375, 448, 504, 521, 618, 688; `engine_version_check` 505 call, 596 definition |
| `docker.rs` | 15, 24, 36, 57, 85 |
| `cli_pins.rs` | 7, 45 |
| `tools.rs` | 72, 109 |
| `client.rs` | 312, 469, 531, 693 |
| `flavor.rs` | 95, 101 |
| `builds.rs` | 18 |
| `run.rs` | 12, 84, 118, 140, 174 |
| `images.rs` | 17, 65, 92 |
| `doctor.rs` | 26, 67, 88, 104, 626, 737, 777 |
| `diag/mod.rs` | 47, 172, 217, 278, 281, 307 |
| `diag/report.rs` | 39, 54, 70, 121, 525, 566, 640 |
| `diag/redact.rs` | 30, 53 |
| `share.rs` | 869, 2045 |
| `hostaccess.rs` | 29, 132 |
| `wsl.rs` | 19, 349 |
| `update.rs` | 477 |
| `vm_cli.rs` | 127 |
| `storage_cli.rs` | 150 |
| `registry_cli.rs` | 39 |
| `scan_cli.rs` | 288 |
| `domains_cli.rs` | 79 |
| `setup_win.rs` | 55 |
| `buildwith.rs` | 444 |

## What to read next

- [01-architecture.md](01-architecture.md) places this binary among the crates.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md) follows `kiri daemon` and `kiri start` into the engine.
- [04-docker-engine-api.md](04-docker-engine-api.md) shows what the Docker CLI reaches over the socket.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) describes the guest link that `kiri raw` uses.
- [15-share.md](15-share.md) covers the tunnel behind `kiri share` and `kiri PORT`.
- [17-windows-wsl.md](17-windows-wsl.md) covers `kiri setup`, `kiri import` and `kiri diag` on Windows.
- [README.md](README.md) lists the whole set.
