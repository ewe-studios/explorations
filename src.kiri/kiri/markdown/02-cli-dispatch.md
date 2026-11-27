---
title: Command Line Dispatch
---
# Command Line Dispatch

The `kiri` program is the command line of the Kiri container runtime. It is a thin dispatcher with two jobs. It runs Kiri's own subcommands, and it forwards the Docker commands in its list to the Docker command line interface (CLI), which talks to Kiri's engine over a socket with the Docker Engine Application Programming Interface (API). `Command::parse` builds one value from the argument vector, and one `match` in `main` runs it. Rust `#[cfg]` attributes select code per platform at compile time, and the same gates shape the help text.

## One file, two jobs

The help text is a constant. `usage()` joins its lines; some carry a platform gate.

```rust
// crates/kiri/src/main.rs:112
const USAGE_LINES: &[&str] = &[
    "usage: kiri COMMAND          docker's commands, on Kiri: kiri run, ps, exec,",
    "                             logs, stop, rm, images, pull, build, compose…",
    "       kiri start                 start Kiri after a Stop (the window's Start)",
    #[cfg(unix)]
    "       kiri daemon",
```

`main` then runs a fixed order: initialise the flavor, collect the arguments, parse them, handle help or version, start the log system, run the dispatch match, and turn the result into an exit code.

```rust
// crates/kiri/src/main.rs:343
fn main() -> ExitCode {
    flavor::init();
    let args: Vec<String> = std::env::args().skip(1).collect();
    let parsed = Command::parse(&args);
```

`flavor::init()` must run first, because Kiri Dev, a side-by-side development build, sets `KIRI_DATA_DIR` before any thread starts (`crates/kiri/src/flavor.rs:101`). It does nothing for the installed Kiri. The engine is Kiri's daemon, the process that owns the containers and serves the socket.

## Parsing is one match over the first word

`Command::parse` chooses the variant from `args.first()`, and every arm carries its platform gate. Some guards also read the remaining words. Each variant keeps the arguments its handler needs.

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
    // (the other variants follow: Share, Start, Update, Docker, Wsl, and the rest)
```

Two-word commands keep their verb in the slice. `parse` matches the `raw` verbs itself, and `diag`, `share`, `k8s` and `machine` match their own verb inside their `run` function. The name arms for `start` show the guard style:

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

The final arms are the passthroughs. A name outside both lists gives `None`, and `main` prints the usage text. On Windows the second list sends the engine's commands to the `kiri` inside the Windows Subsystem for Linux (WSL). The Docker list is a whitelist, not every Docker command.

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
```

```mermaid
flowchart TD
    A[arguments after the program name] --> B{first word}
    B --> C[help flags or version flags]
    C --> C1[print to stdout and exit 0 before logging starts]
    B --> D[Kiri subcommand or two-word verb]
    D --> D1[main match calls that module run function]
    B --> E[share or a bare port]
    E --> E1[Command Share]
    B --> F[start with nothing or only help flags]
    F --> F1[Command Start]
    B --> G[update unless is_container_update]
    G --> G1[Command Update]
    B --> H[update that names a container]
    H --> H1[Command Docker]
    B --> I[version without a dash or a name in docker COMMANDS]
    I --> I1[Command Docker]
    B --> J[a name in wsl COMMANDS on Windows]
    J --> J1[Command Wsl]
    B --> K[no arguments or no match]
    K --> K1[window when launched from the app, else usage and exit 1]
```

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
// crates/kiri/src/docker.rs:88
        assert!(!is_container_update(&a(&[])));
        assert!(!is_container_update(&a(&["--check"])));
        assert!(!is_container_update(&a(&["--help"])));
        assert!(is_container_update(&a(&["--memory", "256m", "web"])));
        assert!(is_container_update(&a(&["web"])));
```

So `kiri update --memory 256m web` falls through to `Command::Docker`, because `"update"` is in the Docker list. On Windows `Command::Update` does not exist, so `kiri update` and `kiri update --check` are Docker's there.

**`kiri start`** is Kiri's Start only when the other arguments are help flags. `all` is true for an empty slice, so bare `kiri start` and `kiri start -h` reach `Command::Start`; `kiri start web` becomes `Command::Docker`.

```rust
// crates/kiri/src/main.rs:741
        assert!(matches!(Command::parse(&["start".to_owned(), "--help".to_owned()]), Some(Command::Start(_))));
        assert!(matches!(Command::parse(&["start".to_owned(), "-h".to_owned()]), Some(Command::Start(_))));
        assert!(matches!(Command::parse(&["start".to_owned(), "web".to_owned(), "--help".to_owned()]), Some(Command::Docker(_))));
```

On Unix the arm keeps `&args[1..]`, so `kiri start -h` prints `START_USAGE` instead of waking the engine (`crates/kiri/src/main.rs:448`). On Windows it keeps all arguments and calls `wsl::run`, which wakes the engine over the pipe or runs the Linux `kiri start` in the distribution.

**`kiri 3000`** is the Share shorthand, because a bare number is not a Docker command. `share::is_shorthand` accepts a port above zero that fits `u16`, or a `host:port` pair (`crates/kiri/src/share.rs:869`).

The arm passes the full vector, so `kiri 3000 myapp` keeps `myapp` as the name asked for in the share.

**`kiri version`** without a dash stays Docker's. The dash forms are Kiri's only when they are the sole argument; the plain word is in the Docker list and prints Docker's client and server versions (`crates/kiri/src/main.rs:738`).

## Docker passthrough

The Unix passthrough points a Docker CLI at Kiri's socket and replaces the `kiri` process. `exec` replaces the process, so it returns only when the new program cannot start; output, signals and the exit code then belong to Docker.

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

The forwarded names are fixed. Docker's `import` is left out, because `kiri import` is Kiri's own import from OrbStack or Docker Desktop.

```rust
// crates/kiri/src/docker.rs:15
pub const COMMANDS: &[&str] = &[
    "attach", "build", "builder", "buildx", "commit", "compose", "container", "cp", "create", "diff", "events", "exec", "export", "history", "image", "images",
    "info", "inspect", "kill", "load", "login", "logout", "logs", "manifest", "network", "pause", "port", "ps", "pull", "push", "rename", "restart", "rm", "rmi",
    "run", "save", "search", "start", "stats", "stop", "system", "tag", "top", "unpause", "update", "version", "volume", "wait",
];
```

On Unix, `docker::run` sets `DOCKER_HOST` to Kiri's socket, removes `DOCKER_CONTEXT`, and checks that the engine answers. It also names Kiri's buildx builder, Docker's build plugin, when buildx knows it and the person has not chosen one.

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

`client::check_alive` fails early with an operating-system-specific message when the engine does not answer (`crates/kiri/src/client.rs:531`). On Windows the process is not replaced, because the engine is reached through the named pipe of Kiri's Windows engine, `kiri-win`. `docker::run` repairs the plugin and context entries in `%USERPROFILE%\.docker\config.json`, runs `docker.exe --context kiri`, and exits with the child's code.

```rust
// crates/kiri/src/docker.rs:58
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
```

On Unix, `client::docker_cli` looks on `PATH`, then in `../Resources/bin/docker` beside the executable, then in Kiri Lite's download folder; Kiri Lite is the download-only Kiri (`crates/kiri/src/client.rs:693`). Each tool is pinned with a Secure Hash Algorithm 256 (SHA-256) digest: Docker CLI `29.9.2`, Compose `v5.8.0`, buildx `v0.38.1` (`crates/kiri/src/cli_pins.rs:7`).

`tools::ensure` downloads the missing files into Kiri's data store under `cli` on first launch, checks each digest and installs it; a wrong digest deletes the file (`crates/kiri/src/tools.rs:72`, `:109`). The pins differ by architecture (`crates/kiri/src/cli_pins.rs:45`).

Before the Docker passthrough, `main` calls `engine_version_check` (`crates/kiri/src/main.rs:505`). It speaks only when the engine reports a different Kiri version, and writes to standard error so Docker's output stays clean.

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

A `0.0.0` checkout, a `0.0.0` engine and an engine that does not answer stay quiet. On Windows the function is an empty stub, so a mismatch is never reported there (`crates/kiri/src/main.rs:590`).

## Every subcommand

The table lists every parseable command. Paths are relative to `crates/kiri/src/`. Two commands, `hostrelay` and `host-access`, are not advertised.

| Command | Platform | What it does | Entry function | Source |
|---|---|---|---|---|
| `help`, `-h`, `--help` | all | Usage to stdout, exit 0 | parse arm, handled early in `main` | `main.rs:348` |
| `--version`, `-V`, `-v` | all | `kiri <version>`, exit 0 | parse arm, handled early in `main` | `main.rs:352` |
| `daemon` | Unix; errors on Windows | Runs the engine here | `daemon::run` | `daemon/mod.rs:172` |
| `bridge` | Linux | WSL 2 end of the `kiri-win` relay; `--socket PATH` | `bridge::run` | `bridge.rs:108` |
| `hostrelay` | Linux | The relay on standard input and output | `hostrelay::run` | `hostrelay.rs:1077` |
| `host-access` | Linux | Root onboarding; exit 10 asks for a new sign-in | `hostaccess::run` | `hostaccess.rs:132` |
| `raw run` | Unix | Boots its own guest, runs one container | `run::run` | `run.rs:118` |
| `raw pull`, `raw images`, `raw rmi` | Unix | Image store with no daemon | `images::pull`, `list`, `remove` | `images.rs:17`, `:65`, `:92` |
| `bench` | macOS | Lifecycle benchmark | `bench::run` | `bench.rs:41` |
| `boot` | macOS | Boots the guest, prints timings | `boot::run` | `boot.rs:10` |
| `setup` | macOS, Windows | Context, shell path, agent, domains; Windows `.docker` config | `setup::run`, `setup_win::run` | `setup.rs:175`, `setup_win.rs:55` |
| `share` | Unix, Windows | Tunnel for a port or container; login, status | `share::run` | `share.rs:2045` |
| `start` | all | Kiri's Start: wakes the engine | `engine_start`; `wsl::run` | `main.rs:571`, `wsl.rs:349` |
| `build-with` | Unix, Windows | Builder for plain `docker build` | `buildwith::cli` | `buildwith.rs:444` |
| `domains` | Unix; Windows via WSL | Router ports: show, set, reset | `domains_cli::run` | `domains_cli.rs:79` |
| `doctor` | Unix, Windows | One line per check, with the fix | `doctor::run` | `doctor.rs:67` |
| `storage` | Unix; Windows via WSL | Location, usage, reclaim | `storage_cli::run` | `storage_cli.rs:150` |
| `registry` | Unix; Windows via WSL | `daemon.json` registries and mirrors | `registry_cli::run` | `registry_cli.rs:39` |
| `scan` | Unix; Windows via WSL | Grype scan; `--json`, `--history` | `scan_cli::run` | `scan_cli.rs:288` |
| `k8s` | Unix; Windows via WSL | k3s cluster: start, stop, status, delete, set | `k8s::run` | `k8s.rs:505` |
| `machine` | Unix; Windows via WSL | Linux machines: create, list, shell, start, stop, restart, delete | `machine::run` | `machine.rs:54` |
| `usb` | Unix; Windows via WSL | Universal Serial Bus (USB): list, attach, detach | `usb::run` | `usb.rs:31` |
| `import` | macOS, Windows | Imports from OrbStack (macOS) or Docker Desktop | `import::run` | `import.rs:1793` |
| `vm` | macOS | Virtual machine (VM) networking: status, set `--shared-nat` | `vm_cli::run` | `vm_cli.rs:127` |
| `update` | macOS, Linux | macOS installs and restarts; Linux prints the link; `--check` reports only | `update::run` | `update.rs:477` |
| `diag` | Unix; Windows via WSL | `logs` and `report` | `diag::run` | `diag/report.rs:70` |
| `ui` | macOS; Linux | Opens the native window | `ui::run` | `ui/mac.rs:47`, `ui/gtk.rs:46` |
| any Docker command | Unix, Windows | Replaces this process with the Docker CLI | `docker::run` | `docker.rs:36`, `:57` |
| engine command on Windows | Windows | Runs the Linux `kiri` inside WSL | `wsl::run` | `wsl.rs:349` |

On Windows, `kiri daemon` parses to `Command::Daemon`, but the handler prints `START_USAGE` for help and returns `WINDOWS_DAEMON_ERROR` otherwise (`crates/kiri/src/main.rs:165`, `:389`); the engine runs in WSL. Windows also sends `diag`, `k8s`, `machine`, `usb`, `domains`, `registry`, `scan` and `storage` through `wsl.exe`, as listed in `wsl::COMMANDS` (`crates/kiri/src/wsl.rs:19`). On Linux without the `window` feature, `kiri ui` runs `/usr/lib/kiri/kiri-window`, or reports that the package has no window (`crates/kiri/src/main.rs:538`, `:543`).

## `kiri raw`: the guest with no daemon

`kiri raw run` is the smallest complete path from an image name to a running process. It boots Kiri's guest, the Linux virtual machine, opens the image store, sends the layers the guest lacks, runs one container, streams the output, shuts the guest down, and exits with the container's code.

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

`doctor` changes nothing. Each area becomes one `Check` with a `name`, `status` and `detail`; the status is `ok`, `warn` or `fail` (`crates/kiri/src/doctor.rs:26`). The argument match accepts an empty list, `--json`, or a help word that prints the usage text; anything else is an input error. A failed check calls `std::process::exit(1)`, so `main` cannot add a second `kiri:` line (`crates/kiri/src/doctor.rs:88`).

The text form is one line per check: the name padded to 13 columns, the status word padded to 5, then the detail. The JavaScript Object Notation (JSON) form is one object with an `ok` flag and a `checks` array of `name`, `status` and `detail`; the flag is false when any check fails (`crates/kiri/src/doctor.rs:737`).

On Unix the engine is asked four endpoints in order: `/_ping`, `/version`, `/info` and `/kiri/domains` (`crates/kiri/src/doctor.rs:104`). Nothing else is asked after `/_ping` fails. The requests use the `X-Kiri-Background: 1` header, so they neither wake the VM nor count as use (`crates/kiri/src/client.rs:312`). The engine part gives the lines `engine`, `http`, `https` and `storage` (`crates/kiri/src/doctor.rs:777`); `checks` then inserts `docker`, and macOS adds `names`. On Windows the engine lines come from the `kiri` inside WSL, asked without `kiri-start`, the helper that starts the engine, so a stopped engine stays stopped; the `docker` line comes from the user's own `docker.exe` (`crates/kiri/src/doctor.rs:626`).

## `kiri diag logs` and `kiri diag report`

`diag` has two verbs. `logs` reads Kiri's own files. `report` builds one redacted file to send to the Kiri team. Each process writes one JSON line per event to `~/.kiri/logs/<part>.log`. The parts are `ui`, `daemon` and `cli` (`crates/kiri/src/diag/mod.rs:47`). A line is `{"time","level","part","msg","fields"}`, with levels `error`, `warn`, `info` and `debug` (`crates/kiri/src/diag/mod.rs:264`).

`logs` takes `--ui` or `--window`, `--engine` or `--daemon`, and `--cli`; with no part flag it reads all three in the order `daemon`, `ui`, `cli` (`Part::ALL`). It keeps the last 50 lines by default. `--errors` keeps only `error` and `warn`. `-n N` sets the count, and the joined form `-n50` also works. `-f` follows the files, polling every 400 milliseconds.

A read covers the current file and its moved-aside `.1` file, takes the last 512 kibibytes of each, sorts by the `time` text and keeps the last `n` events (`crates/kiri/src/diag/report.rs:121`). Rotation keeps `x.log.1` and `x.log.2`; `diag` never reads `.2`.

One log may reach 5 mebibytes (`crates/kiri/src/diag/mod.rs:279`). A new line past that size moves the file to `.1`, and an existing `.1` to `.2`, and two moved-aside files are kept (`crates/kiri/src/diag/mod.rs:281`). The append is one write per line under a process lock, so two commands do not interleave lines (`crates/kiri/src/diag/mod.rs:307`).

Redaction happens on the way in: messages and fields pass through `redact::patterns` when the line is built (`crates/kiri/src/diag/mod.rs:256`). The report applies `Redactor::for_user` again because it leaves the machine, and printed paths use `Redactor::home_only` (`crates/kiri/src/diag/redact.rs:30`).

`report` writes one file with mode `0600`, owner only. The default name is `kiri-report-YYYYMMDD-HHMMSS.txt` on the Desktop, or the home folder when there is no Desktop (`crates/kiri/src/diag/report.rs:525`). `--out PATH` or `-o PATH` chooses another path; otherwise Kiri also reveals the file in the macOS file manager. `--send` uploads the same text to Kiri Cloud, the Share service, and prints the report identifier (`crates/kiri/src/diag/report.rs:566`). Upload bodies are cut to 1 mebibyte (`crates/kiri/src/diag/report.rs:54`).

## Log start-up happens before dispatch, and after help

On Unix, `main` starts the log system after the early help and version exit and before the dispatch match. It first decides which process this is:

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

The `None` arm covers a launch from the app bundle.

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

The part matters three times. It chooses the log file, because `append` writes `~/.kiri/logs/<part>.log`. It names the crash file, `~/.kiri/crashes/<unix seconds>-<part>.txt`. And it decides whether standard error becomes a log stream: `ui` and `daemon` send their standard error through a pipe, and `cli` does not, so a command's message reaches the terminal directly.

`KIRI_OP` identifies one window action. A command the window runs adopts it, and the guard is leaked so it lasts for the process; every line carries it, and `client` passes it to the engine in the `X-Kiri-Op` header (`crates/kiri/src/diag/mod.rs:198`).

Help requests skip that treatment. Top-level help and version return before this block. For a subcommand, `asking_help` is true, so a help request is logged as `cli`, never as `daemon` or `ui`. This keeps a help message out of the engine's stderr pipe and stops a help request from leaving a daemon-shaped entry in the log.

## Exit codes and error printing

Most handlers return `std::io::Result<()>`, and `main` turns the result into an exit code. Success is `ExitCode::SUCCESS`, which is 0. Failure is `ExitCode::FAILURE`, which is 1, and the error text goes to standard error with the `kiri: ` prefix:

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
```

A usage error already describes itself, so it is not logged again. The `command` field comes from the first argument only when it is at most 20 characters of ASCII letters, digits and hyphens; a stranger token leaves the field empty. With no argument the field says `open`. On Windows the warning branch does not exist, so nothing is logged for a failure.

Some handlers take over the exit path themselves. `host-access` returns `ExitCode::from(code)`, where code 10 means done but a new sign-in is needed (`crates/kiri/src/main.rs:417`, `crates/kiri/src/hostaccess.rs:29`). `doctor` exits 1 directly. `raw run` exits with the container's code. `wsl::run` exits with the code from `wsl.exe`. `docker::run` replaces the process, so the exit code is Docker's own.

## The Aha: the help text is a tested contract

The help text and the dispatcher are separate artefacts; tests hold them in step. A test reads every advertised line and proves that its command has a dispatch arm on that platform.

```rust
// crates/kiri/src/main.rs:618
    fn advertised_subcommands(help: &str) -> Vec<&str> {
        help.lines()
            .filter_map(|line| line.strip_prefix("usage: ").unwrap_or(line).trim_start().strip_prefix("kiri "))
            .filter_map(|rest| rest.split_whitespace().next())
            .collect()
    }

    #[test]
    fn every_advertised_command_dispatches_in_main() {
        let help = usage();
        let mut count = 0;
```

For each advertised word the test requires a `Some` result that is not `Command::Docker`. The second condition is sharp: a command that is advertised but swallowed by the passthrough would look correct and behave like Docker. Three cases are special-cased: `COMMAND` to `Docker`, `PORT` to `Share`, and each `raw` verb. The test also requires `count > 0`, so an empty help text fails.

The companion test, `usage_lists_only_commands_for_this_os`, checks the other direction. Every platform lists `start`, `doctor`, `domains`, `storage`, `registry`, `scan`, `diag`, `PORT`, `share`, `k8s`, `usb` and `machine`. Unix adds `daemon`, `ui`, `build-with`, `update` and `raw`. macOS adds `setup`, `update`, `vm`, `import`, `bench`, `boot` and excludes `bridge`. Linux lists `bridge` and `update`, wants the usage line `kiri update --check` and not `kiri update [--check]`, and excludes the macOS-only commands. Windows lists `setup`, `build-with`, `import` and none of the Unix-only names (`crates/kiri/src/main.rs:633` to `:685`).

**Aha:** the help text and the dispatcher cannot drift apart silently. A platform cannot advertise a command it cannot run, because every advertised word must parse to a non-Docker arm. It cannot quietly drop an advertised command, because the platform test names the commands that must appear. The tests do not prove a hidden command exists, and `hostrelay` and `host-access` are hidden by design. Adding a subcommand means adding a usage line and an arm; a half change fails. That is why the help text carries `#[cfg]` attributes.

## Source map

It lists the files cited here, all under `crates/kiri/src/`.

| File | What it owns | Key lines |
|---|---|---|
| `main.rs` | Usage, `Command`, parse, dispatch, exit codes, tests | 112, 201, 267, 343, 361, 521, 618 |
| `docker.rs`, `cli_pins.rs`, `tools.rs` | Docker names, passthrough, pinned CLI | 15, 36, 57, 7, 72, 109 |
| `client.rs`, `flavor.rs` | Socket, liveness, CLI lookup, Dev names | 35, 469, 693, 95, 101 |
| `run.rs`, `images.rs` | `kiri raw` | 84, 118, 140, 17 |
| `doctor.rs` | Check model, output, exit 1 | 26, 67, 88, 104, 626, 737 |
| `diag/mod.rs`, `diag/report.rs`, `diag/redact.rs` | Parts, rotation, logs, report, redaction | 47, 217, 278, 39, 566, 30 |
| `storage_cli.rs`, `registry_cli.rs`, `scan_cli.rs`, `domains_cli.rs` | Engine-backed commands | 150, 39, 288, 79 |
| `update.rs`, `vm_cli.rs`, `hostaccess.rs` | Update, VM networking, root onboarding | 477, 127, 132 |
| `setup_win.rs`, `buildwith.rs`, `wsl.rs`, `share.rs` | Windows setup, builder choice, WSL, Share | 55, 444, 19, 869 |

## What to read next

- [01-architecture.md](01-architecture.md) places this binary among the crates.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md) follows `kiri daemon` and `kiri start` into the engine.
- [04-docker-engine-api.md](04-docker-engine-api.md) shows what the Docker CLI reaches over the socket.
- [06-guest-wire-protocol.md](06-guest-wire-protocol.md) describes the guest link that `kiri raw` uses.
- [15-share.md](15-share.md) covers the tunnel behind `kiri share` and `kiri PORT`.
- [17-windows-wsl.md](17-windows-wsl.md) covers `kiri setup`, `kiri import` and `kiri diag` on Windows.
- [19-build-test-release.md](19-build-test-release.md) shows how the dispatch tests run.
- [README.md](README.md) lists the whole set.
