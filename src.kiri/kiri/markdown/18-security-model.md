---
title: Security Model
---

# Security Model

Kiri is a container runtime for a personal computer. It serves the Docker Engine Application Programming Interface (API) to the Docker Command Line Interface (CLI) and its own window, and it runs the containers. It has two security boundaries. The guest boundary keeps a container away from the host: on macOS the guest is a Linux Virtual Machine (VM), on Windows a Windows Subsystem for Linux (WSL) 2 VM, and on Linux there is no VM, so the boundary is the kernel's namespaces, control groups, capabilities and seccomp. The daemon boundary keeps a client away from Kiri's own settings. The daemon owns the VM, the Certificate Authority (CA) key that signs Transport Layer Security (TLS) certificates for local domains such as `*.kiri.local`, and the socket. A client that can change daemon settings can change everything. Neither boundary substitutes for the other: a strong guest boundary does not stop a container from rewriting Kiri's settings through a mounted socket, and a careful daemon boundary does not stop a guest kernel bug from reaching the host. `SECURITY.md` treats both as in scope, with the socket, the Hypertext Transfer Protocol (HTTP) and HTTP Secure (HTTPS) router, the Domain Name System (DNS) resolver and the CA, which is limited to `kiri.local` and `kiri.localhost` (`SECURITY.md:22-28`).

Kiri Share gives a local port a public HTTPS address through a remote server called the edge. Kiri Cloud is Kiri's account service, which issues Share's sign-in token. Kiri Dev is a second build with its own state directory, `~/.kiri-dev`.

## The guest boundary on macOS: a virtual machine, not a policy

On macOS every container runs inside a Linux VM, which is one process on the Mac. The Mac's kernel is never in the container's namespace: a container's system call reaches the guest kernel, and an exploit of that kernel gives code in the guest, not on the Mac.

The only host data the guest can see is what Kiri shares over virtiofs: a shared-folder device that lets a VM read selected host directories. Kiri shares named directories, not their parent — the host folders that a bind mount, a mount that puts a host directory at a container path, may name. The type states the rule:

```rust
/// The host directories shared with the guest, under one virtiofs tag.
///
/// Named directories rather than their parent: the guest is given the folders
/// a bind mount may name, not the disk they sit on, so a container that
/// reaches the share (a bind of its root, or `--cap-add SYS_ADMIN` and a
/// `mount -t virtiofs <tag>`) gets no more than those folders.
#[derive(Debug, Clone)]
pub struct Share {
    pub tag: String,
    pub dirs: Vec<ShareDir>,
}
```
(`crates/kiri-vmm/src/lib.rs:18-28`)

The guest mounts the tag `kiri-mac` at `/mnt/mac` (`crates/kiri-init/src/linux/mod.rs:676-679`), so the Mac's three entries appear as `/mnt/mac/Users`, `/mnt/mac/Volumes` and `/mnt/mac/private` (`crates/kiri/src/guest.rs:28-33`). `/tmp` and `/var/folders` are links into `/private`; the daemon resolves a bind source to its real path, so a bind of `/tmp` arrives as `/private/tmp` (`crates/kiri/src/guest.rs:20-27`).

The named share limits the tree a container can reach, not the files inside it. `$HOME` is `/Users/<name>`, and `~/.kiri` is inside it, so a container given a bind of `$HOME` can read Kiri's state, including the CA key. `--cap-add SYS_ADMIN` plus `mount -t virtiofs kiri-mac` also reaches all three trees. The caller module agrees: a writable host folder lets the container change the user's files, "Kiri's settings among them" (`crates/kiri/src/daemon/caller.rs:11-13`). The parent rule only stops the share becoming the whole disk (`crates/kiri/src/guest.rs:24-27`).

Compose files often bind `/etc/passwd` or `/etc/group`. On a Mac Kiri writes plain Linux files and shares those (`crates/kiri/src/daemon/hostetc.rs:1-16`): Linux's synthetic accounts plus one line for the person — name, uid, gid, home — with no password hash, and no `/etc/shadow` (`crates/kiri/src/daemon/hostetc.rs:97-134`).

## What every container keeps: the host-boundary filter

The guest boundary has an inner layer: a small filter the guest installs under every container. This document calls it the host-boundary filter.

A privileged or unconfined container loses the default seccomp profile. seccomp is Secure Computing Mode, the Linux kernel facility that runs a filter program on every system call. It does not lose the host-boundary filter: the guest installs that for every container, whatever its profile (`crates/kiri/src/daemon/seccomp.rs:9-10`).

```rust
/// The filter for `--privileged` and `seccomp=unconfined`: nothing of the
/// default profile, only the host boundary. io_uring goes too, since its
/// socket operation makes a socket without the syscall a filter sees.
fn boundary() -> Vec<Insn> {
    let mut p = head();
    for nr in [libc::SYS_io_uring_setup, libc::SYS_io_uring_enter, libc::SYS_io_uring_register] {
        deny(&mut p, nr);
    }
    deny_vsock(&mut p);
    p.push(stmt(RET_K, RET_ALLOW));
    p
}
```
(`crates/kiri-init/src/linux/seccomp.rs:246-257`)

`head`, `deny` and `stmt` build classic Berkeley Packet Filter (BPF) instructions. vsock is the virtio socket family that connects a guest to its host. `deny_vsock` refuses `socket(AF_VSOCK, ...)`, the vsock address family, for everyone, with `EAFNOSUPPORT` (`crates/kiri-init/src/linux/seccomp.rs:233-244`). vsock is not namespaced, so such a socket could reach the host's ports — the `host.docker.internal` relay, the Secure Shell (SSH) agent shared on request, and the channel the window uses to control the daemon — past `--network none` (`crates/kiri-init/src/linux/seccomp.rs:233-237`).

io_uring is Linux's asynchronous input/output interface. It can create a socket through its own setup, without the `socket` system call, so a filter watching that call would miss it; all three io_uring calls are refused (`crates/kiri-init/src/linux/seccomp.rs:246-257`).

`docs/features.md` states the same rule in one line: "Even privileged and unconfined containers keep the host boundary: no vsock sockets (the way to the Mac) and no io_uring" (`docs/features.md:20-22`).

| Mechanism | What it stops | What it does not stop |
|---|---|---|
| seccomp `boundary` filter, in the guest | A vsock socket to the host's relay or SSH agent; all io_uring calls | Ordinary Transmission Control Protocol (TCP) and User Datagram Protocol (UDP) through the container network; a mounted engine socket |
| Device isolation by the VM | The container's system calls reaching the Mac kernel | A writable bind of a host folder |
| The named virtiofs share | Reading the rest of the disk through the share | Reading `~/.kiri` through a bind of `$HOME` |

The filter does not make a privileged container safe: the caller module says such a container with `--privileged`, `--pid=host`, `SYS_ADMIN`, `--device`, or a host-root mount is "as good as root on this machine" (`crates/kiri/src/daemon/caller.rs:14-16`).

## Linux hosts have no virtual machine

Linux must not be mistaken for the macOS case. On a Linux host there is no VM. The daemon (`kiri daemon`) starts a second program, the agent `kiri-init`, as a root process beside it on the host's kernel (`crates/kiri-vmm/src/process.rs:1-4`, `docs/features.md:148-149`). So `kiri` is the command, `kiri daemon` is the daemon, and the agent is the separate `kiri-init` binary. The boundary is therefore the kernel's own features: namespaces for separate views, control groups for resources, capabilities for split root, and seccomp for system calls. They are Docker's mechanisms, but not a hardware boundary.

The consequence is exact: a kernel exploit inside a container is a host exploit, because there is no second kernel. On macOS and Windows a guest-kernel exploit lands in the VM; on Linux it lands on the machine. Membership of the `kiri` group is also "root-equivalent, exactly like the `docker` group" (`docs/features.md:148-153`).

## Capabilities

A Linux capability is one named part of root's power, such as `NET_ADMIN`. Kiri keeps Docker's default set, the one an image expects. `CAPS` has 41 names; the default set has 14:

```rust
/// Docker's default set: what a container keeps without `--cap-add`.
const DEFAULT_CAPS: [&str; 14] =
    ["CHOWN", "DAC_OVERRIDE", "FOWNER", "FSETID", "KILL", "SETGID", "SETUID", "SETPCAP", "NET_BIND_SERVICE", "NET_RAW", "SYS_CHROOT", "MKNOD", "AUDIT_WRITE", "SETFCAP"];
```
(`crates/kiri/src/daemon/api.rs:2614-2624`)

The set is one bit per capability. Zero means "the default set", so the guest maps zero to the 14 defaults. `CAPS` names them; the guest uses the kernel's numbers (`crates/kiri-init/src/linux/container.rs:26-42`).

```rust
pub(super) fn effective_caps(caps: u64) -> u64 {
    if caps != 0 {
        return caps;
    }
    DEFAULT_CAPS.iter().filter_map(|d| CAPS.iter().position(|c| c == d)).fold(0, |m, i| m | 1u64 << i)
}

/// The capabilities a profile's `includes`/`excludes` see: all of them for a
/// privileged container, as in moby.
pub(super) fn profile_caps(caps: u64, privileged: bool) -> u64 {
    if privileged { (1u64 << CAPS.len()) - 1 } else { effective_caps(caps) }
}
```
(`crates/kiri/src/daemon/api.rs:2628-2639`)

The comment's "moby" is the Docker engine project.

`--cap-add` and `--cap-drop` compute the mask in `caps_from`. Each name goes through `bit`, which checks for `ALL` before it looks in the 41-name table, so `ALL` means every bit even though `ALL` is not a capability name:

```rust
let bit = |name: &str| -> Result<u64, Error> {
    let n = name.trim().to_ascii_uppercase();
    let n = n.strip_prefix("CAP_").unwrap_or(&n);
    if n == "ALL" {
        return Ok((1u64 << CAPS.len()) - 1);
    }
    CAPS.iter().position(|c| *c == n).map(|i| 1u64 << i).ok_or_else(|| Error::BadRequest(format!("unknown capability: {name:?}")))
};
```
(`crates/kiri/src/daemon/api.rs:2648-2655`)

The result starts from the default set, removes every dropped name, then adds every named one. A drop of everything is stored as bit 63, so it cannot be confused with "default":

```rust
let mut mask = DEFAULT_CAPS.iter().map(|c| bit(c)).sum::<Result<u64, Error>>()?;
for d in &drop {
    mask &= !bit(d)?;
}
for a in &add {
    mask |= bit(a)?;
}
// Dropping everything still has to be told apart from "default".
Ok(if mask == 0 { 1u64 << 63 } else { mask })
```
(`crates/kiri/src/daemon/api.rs:2656-2660`)

An unknown capability name is a `BadRequest` error, not a silent skip (`crates/kiri/src/daemon/api.rs:2654`). `--privileged` sets `run_flags::PRIVILEGED` (`crates/kiri/src/daemon/engine.rs:4276-4278`). In the guest, a loop drops every capability outside the set from the bounding set — the set the process may ever gain — unless the container is privileged (`crates/kiri-init/src/linux/container.rs:2783-2790`).

## Seccomp
Seccomp has three inputs: the default profile, `--security-opt seccomp=unconfined`, and a custom profile. `choice` reads the last `seccomp=` or `seccomp:` entry. A bare path is refused, because the Docker CLI reads the file and sends the JavaScript Object Notation (JSON) contents:

```rust
pub fn choice(security_opt: &[String]) -> Result<Choice<'_>, String> {
    let Some(value) = security_opt.iter().rev().find_map(|o| o.strip_prefix("seccomp=").or_else(|| o.strip_prefix("seccomp:"))) else {
        return Ok(Choice::Default);
    };
    let v = value.trim();
    match v {
        "" | "builtin" => Ok(Choice::Default),
        "unconfined" => Ok(Choice::Unconfined),
        _ if v.starts_with('{') => Ok(Choice::Profile(v)),
        _ => Err(format!("invalid seccomp profile {v:?}: expected \"builtin\", \"unconfined\" or the profile's JSON (the docker CLI reads a profile file and sends its contents)")),
    }
}
```
(`crates/kiri/src/daemon/seccomp.rs:232-244`)

A custom profile is compiled on the host, because the guest agent has no JSON parser. The daemon applies each rule's `includes`/`excludes` from the container's capabilities and the kernel version, then builds a program for the guest's architecture, which is its own (`Arch::native`, `crates/kiri/src/daemon/seccomp.rs:185-187`).

`seccomp_program` is the entry point on a container specification. It returns an empty program for the default filter and for `unconfined`, because the guest supplies those itself:

```rust
pub fn seccomp_program(&self) -> Result<Vec<u8>, Error> {
    let super::seccomp::Choice::Profile(json) = super::seccomp::choice(&self.security_opt).map_err(Error::BadRequest)? else {
        return Ok(Vec::new());
    };
    super::seccomp::compile(json, super::api::profile_caps(self.caps, self.privileged)).map_err(Error::BadRequest)
}
```
(`crates/kiri/src/daemon/engine.rs:904-908`)

The compiler has three parts. `seccomp_names.rs` holds the generated syscall tables, 383 names for x86-64 and 325 for arm64 (`crates/kiri/src/daemon/seccomp_names.rs:1-11`). `tree.rs` ports libseccomp's rule tree line for line, so the same rules give the same order and refusals (`crates/kiri/src/daemon/seccomp/tree.rs:1-30`). `call.rs` writes each tree as tests, every jump forward so it cannot loop (`crates/kiri/src/daemon/seccomp/call.rs:1-23`). The program is classic Berkeley Packet Filter (BPF), run by the kernel on every system call. It starts with an architecture guard, `arch.audit()` being the number the kernel reports:

```rust
// The native architecture only, and on x86-64 no x32 numbers, which
// would slip past every rule.
let mut p = vec![stmt(LD_W_ABS, OFF_ARCH), jump(JEQ_K, arch.audit(), 1, 0), stmt(RET_K, RET_ERRNO | libc::EPERM as u32), stmt(LD_W_ABS, OFF_NR)];
if arch == Arch::X86_64 {
    p.push(jump(JGE_K, 0x4000_0000, 0, 1));
    p.push(stmt(RET_K, RET_ERRNO | libc::EPERM as u32));
}
```
(`crates/kiri/src/daemon/seccomp.rs:584-590`)

The x32 check refuses 32-bit numbers on x86-64. The program is at most 4096 instructions (`MAX_INSNS`, `crates/kiri/src/daemon/seccomp.rs:140`). An unsupported action such as `SCMP_ACT_NOTIFY` is an error, never a fallback (`crates/kiri/src/daemon/seccomp.rs:1-82`).

The guest checks their shape with `check`, then stacks filters with `set_filter` in `SECCOMP_SET_MODE_FILTER` mode (`crates/kiri-init/src/linux/seccomp.rs:341-349`). Filters stack and the most restrictive wins. Order still matters: the boundary goes in first, the profile second, so the profile's own `seccomp` call is the one call it does not filter; a profile that denies `seccomp` still starts (`crates/kiri-init/src/linux/seccomp.rs:315-325`).

```rust
/// Installs a profile the daemon compiled together with the host boundary:
/// filters stack and the most restrictive answer wins, so no profile can
/// open what the boundary closes.
pub fn install_profile(program: &[u8]) -> io::Result<()> {
    let program = decode(program)?;
    set_filter(&boundary())?;
    set_filter(&program)
}
```
(`crates/kiri-init/src/linux/seccomp.rs:315-325`)

The guest picks one of four cases by the run flags (`crates/kiri-init/src/linux/container.rs:2797-2811`): the default filter with the capability mask; the boundary alone for a privileged or unconfined container, which passes `None`; a profile installed now; or a profile installed late, when no-new-privileges is set. no-new-privileges stops a program from gaining rights through a set-user-Identifier binary. Installing a filter then needs no capability, so `install_late` waits until after the user switch and capability drop, right before `execve` (`crates/kiri-init/src/linux/seccomp.rs:327-339`, `crates/kiri-init/src/linux/container.rs:2857-2878`).

`security_flags` turns `unconfined` into `NO_SECCOMP`, `no-new-privileges` into its flag, and `--read-only` into `READONLY_ROOTFS` (`crates/kiri/src/daemon/engine.rs:921-935`).

The default filter is a deny list, not Docker's allow list: it names the calls to refuse, so the program stays short. The trade-off is exact: a system call newer than the list is allowed unless a later version adds it (`crates/kiri-init/src/linux/seccomp.rs:1-10`). Each denied call carries the capability that would make it legitimate, and `program` skips it when the container holds that capability:

```rust
fn program(caps: u64) -> Vec<Insn> {
    let has = |cap: u32| caps & (1u64 << cap) != 0;
    let mut p = head();
    for (nr, cap) in denied() {
        if cap.is_some_and(has) {
            continue;
        }
        deny(&mut p, nr);
    }
    deny_personality(&mut p);
    deny_vsock(&mut p);
    ...
}
```
(`crates/kiri-init/src/linux/seccomp.rs:259-283`)

`deny_personality` allows only Docker's personality values, so a program cannot turn off address randomisation or make readable memory executable (`crates/kiri-init/src/linux/seccomp.rs:217-231`). The list covers kernel keyrings, modules and `kexec`, the clock, swap and quotas, mounts and namespaces, `bpf`, `perf_event_open`, `userfaultfd`, io_uring, and the calls Docker also closes (`crates/kiri-init/src/linux/seccomp.rs:113-189`). `clock_adjtime` stays open because glibc reads the clock state through it, and the kernel refuses any change without `CAP_SYS_TIME` (`crates/kiri-init/src/linux/seccomp.rs:130-135`).

```mermaid
flowchart TD
    A[Docker client sends security opt] --> B[choice reads the last seccomp entry]
    B --> C[Default filter]
    B --> D[Unconfined]
    B --> E[Custom profile JSON]
    C --> F[Empty program from the daemon]
    D --> F
    E --> G[compile with profile caps]
    G --> H[applies includes and excludes by caps and kernel]
    H --> I[tree and call order the rule tests]
    I --> J[emit writes classic BPF]
    J --> K[Run specification carries the bytes to the guest]
    K --> L[install profile stacks the boundary first]
    L --> M[set filter installs both]
    F --> N[guest installs its own filter]
```

## The daemon boundary

The daemon boundary starts with where the connection arrived. `Caller` has three answers — this machine's programs, a container, and another distribution in WSL — and nothing the other end says can change it:

```rust
pub enum Caller {
    /// This machine's programs, on the daemon's own socket.
    Host,
    /// A container, through the VM's relay or its own socket.
    Container,
    /// Another WSL 2 distro, on `/mnt/wsl/kiri/sockets/<distro>/docker.sock`.
    Wsl(String),
}
```
(`crates/kiri/src/daemon/caller.rs:28-37`)

On a Mac a container reaches the daemon only through the VM's relay. On Linux and in WSL, a bind of the engine's socket is rewritten to a second socket file, `docker.container.sock`, which the daemon binds beside `docker.sock` (`crates/kiri/src/daemon/caller.rs:48-53`, `crates/kiri/src/daemon/mod.rs:249-255`, `crates/kiri/src/daemon/binds.rs:499-545`). The same API serves it with `Caller::Container` on a separate accept thread (`crates/kiri/src/daemon/mod.rs:419-423`). So the container mounts the second socket, not the daemon's own.

The HTTP router then applies one rule. A container may call any Docker API path, such as `/containers/create`; make a `GET` or `HEAD` on a Kiri path, meaning a path under `/kiri`; or make one state-changing Kiri call, `POST /kiri/wake`, which runs `engine.unstop()` then `engine.vm()` (`crates/kiri/src/daemon/api.rs:183-186`). `unstop` clears the Stop latch; `vm` returns the running VM, booting it if needed. A container exists only inside a running VM, so for a caller inside the guest the call only clears the latch. Every other state-changing Kiri call is refused:

```rust
const CONTAINER_MAY: &[(&str, &str)] = &[("POST", "/kiri/wake")];

fn container_may(method: &str, path: &str) -> bool {
    let kiri = path == "/kiri" || path.starts_with("/kiri/");
    !kiri || matches!(method, "GET" | "HEAD") || CONTAINER_MAY.contains(&(method, path))
}
```
(`crates/kiri/src/daemon/api.rs:135-145`)

When the rule says no, the router answers `403` and closes (`crates/kiri/src/daemon/api.rs:155-162`). The rule limits only `Caller::Container`; `Caller::Wsl` acts as a host here. That is deliberate: an integrated distribution is one the person enabled, so Kiri treats it as a host client. It protects Kiri's settings, Stop, Sleep, ports, Universal Serial Bus (USB) attach, the builder's limits, and the host root certificates (`crates/kiri/src/daemon/api.rs:133-139`). The root-certificate route is stricter: `Caller::Host` only, and only when the daemon is the engine in WSL (`crates/kiri/src/daemon/api.rs:1115-1126`). There, `Caller::Host` is Kiri on Windows (`kiri-win`) on the daemon's own socket; `Caller::Wsl` is another distribution on its own socket. Only the first reads the Windows certificate store; another distribution's members are not the Windows user, and a native Linux engine has its own store (`crates/kiri/src/daemon/hostroots.rs:35-40`).

```mermaid
flowchart TD
    A[Connection arrives] --> B[Which listener accepted it]
    B --> C[Daemon socket gives Caller Host]
    B --> D[container sock gives Caller Container]
    B --> E[WSL distro sock gives Caller Wsl]
    C --> F[Route the request]
    E --> F
    D --> G[Path under kiri]
    G -->|not a kiri path| F
    G -->|kiri path| H[Method is GET or HEAD]
    G -->|kiri path| I[Method and path are POST wake]
    G -->|kiri path| J[Any other method]
    H --> F
    I --> F
    J --> K[Answer 403 and close]
```

The socket file mode differs by owner because the two sockets serve different sets of people. `bind_daemon_socket` first sets `0600`. Then, only for a root-run Linux daemon, `default_socket_access` or `socket_group` changes it to `0660` and gives it a group:

```rust
let listener = UnixListener::bind(socket)?;
std::fs::set_permissions(socket, std::fs::Permissions::from_mode(0o600))?;
if let Some(group) = access_group {
    socket_group(socket, group)?;
} else {
    default_socket_access(socket)?;
}
```
(`crates/kiri/src/daemon/mod.rs:750-755`)

A home socket belongs to one user, so `0600` is enough. The root socket serves many users, so it uses the Docker group model: `0660` with `docker`, else `kiri`, else root's group, never world-writable (`crates/kiri/src/daemon/mod.rs:758-820`). The test pins it: mode `0660` and `mode & 0o007 == 0` (`crates/kiri/src/daemon/mod.rs:1097-1100`).

File mode alone is not enough, because a group change only applies to new sessions. Kiri adds a Portable Operating System Interface (POSIX) Access Control List (ACL) entry for each member — a per-file list in the extended attribute `system.posix_acl_access` — so a member just added can connect without signing in again (`crates/kiri/src/daemon/access.rs:1-20`, `crates/kiri/src/daemon/access.rs:1851-1858`). A `kiri-access` thread rechecks connected people every two seconds and closes anyone removed (`crates/kiri/src/daemon/access.rs:14-20`, `crates/kiri/src/daemon/access.rs:1833-1848`). Without ACL support, the `0660` group is the only path (`crates/kiri/src/daemon/access.rs:1889-1893`).

The ACL is a convenience, not the authority. `admit` reads the peer's User Identifier (UID) with `SO_PEERCRED`, a Linux socket option that reports the connecting process, and checks membership; the seat it returns — a small handle — removes the connection from the open list when dropped (`crates/kiri/src/daemon/access.rs:1591-1597`, `crates/kiri/src/daemon/access.rs:1188-1197`). On the container socket, `admit_container` also accepts a containerized client whose numeric UID has no host account, when a pinned peer holds the group's Group Identifier (GID) and sits in a live Kiri container control group (`crates/kiri/src/daemon/access.rs:1599-1682`).

## KIRI_SOCKET and private state

`KIRI_SOCKET` may move the socket anywhere. It may not move the state. The state directory is always under `$HOME`, and the reason is an attack:

```rust
/// `~/.kiri` (`~/.kiri-dev` for Kiri Dev): the daemon's state (the CA key, proxy settings). Always under
/// HOME: `KIRI_SOCKET` may point the socket anywhere, but it must not move
/// private state into a directory another user can prepare.
pub fn state_dir() -> io::Result<PathBuf> {
    let home = std::env::var_os("HOME").map(PathBuf::from).ok_or_else(|| io::Error::other("HOME is not set"))?;
    Ok(home.join(crate::flavor::STATE.get()))
}
```
(`crates/kiri/src/daemon/mod.rs:62-68`)

If `KIRI_SOCKET` chose the state directory too, another user could pre-create it, or a symlink at its path, and receive the CA key written there. The key signs TLS certificates for container domains, so a captured key lets an attacker sign for names Kiri vouches for.

The socket path is separate: `KIRI_SOCKET` wins; root on Linux gets `/run/kiri/docker.sock`; every other case gets `~/.kiri/run/docker.sock` (`crates/kiri/src/daemon/mod.rs:74-100`). The full rules are in [03-daemon-lifecycle.md](03-daemon-lifecycle.md).

## Root certificates

Kiri trusts the operating system's store and the Mozilla set it bundles (`crates/kiri-image/src/roots.rs:1-9`), merged by default. `KIRI_TLS_ROOTS=webpki` selects the bundled set alone (`crates/kiri-image/src/roots.rs:42-57`). `SSL_CERT_FILE` and `SSL_CERT_DIR` are honoured like OpenSSL, replacing the platform store; the bundled roots stay in (`crates/kiri-image/src/roots.rs:7-9`, `crates/kiri-image/src/roots.rs:437-452`).

A distrusted root stays out even though the bundled set has it. macOS reads "Never Trust" from the user and admin trust settings only. Those hold the few certificates a person changed; the system domain lists every root, so reading it would evaluate every root and ask about each (`crates/kiri-image/src/roots.rs:363-386`). Windows reads the current user's `Disallowed` store, plus any bundled root whose Server Authentication Extended Key Usage (EKU) — the field that says what a certificate may be used for — is disabled (`crates/kiri-image/src/roots.rs:389-414`).

`identity` reads a certificate's issuer, subject and public key from its encoded bytes. A distrusted self-issued root is matched by subject and public key, so a re-issued copy goes too. A distrusted cross-certificate — a root's name and key, issued by another root — is matched as itself only, so the self-signed root it shares a key with stays:

```rust
fn same_root(c: &CertificateDer<'_>, d: &CertificateDer<'_>) -> bool {
    match (identity(c), identity(d)) {
        (Some((_, subject, key)), Some((issuer, d_subject, d_key))) if issuer == d_subject => subject == d_subject && key == d_key,
        _ => c == d,
    }
}

pub fn without(
    mut roots: Vec<CertificateDer<'static>>,
    distrusted: &[CertificateDer<'static>],
) -> Vec<CertificateDer<'static>> {
    if !distrusted.is_empty() {
        roots.retain(|c| !distrusted.iter().any(|d| same_root(c, d)));
    }
    roots
}
```
(`crates/kiri-image/src/roots.rs:144-165`)

The distrust list applies to the merged set, bundled roots included (`crates/kiri-image/src/roots.rs:256-268`), so a Mozilla root removed from the system store does not return through the bundled copy.

Linux keeps no distrusted-root list Kiri can read, so `distrusted_by_system` returns nothing (`crates/kiri-image/src/roots.rs:417-421`). A Mozilla root removed from `/etc/ssl` is still trusted through the bundled set (`docs/features.md:198`).

On Windows the engine runs in WSL, away from the Windows store. Kiri on Windows sends the roots the bundled set lacks and the distrusted list; the daemon adds them and keeps them in `~/.kiri/host-roots.json` at mode `0600`, read with `O_NOFOLLOW` and `O_NONBLOCK`, capped at 8 MiB (`crates/kiri/src/daemon/hostroots.rs:16-18`, `crates/kiri/src/daemon/hostroots.rs:58-114`). A native Linux daemon ignores the file (`crates/kiri/src/daemon/hostroots.rs:35-40`).

## Share attestation

Kiri Share tells official builds from forks and scripts with a keyed Message Authentication Code (MAC). Each release compiles in a random 32-byte build key. The edge knows keys by id (`id:hex`) and sends a fresh 32-byte nonce, used once. The client answers with HMAC-SHA-256 — a Hash-based Message Authentication Code (HMAC) with the Secure Hash Algorithm 256-bit (SHA-256) — over `kiri-share attest v1`, the nonce, the SHA-256 digest of its Kiri Cloud sign-in token, and its device id from `Hello`, the client's first message (`crates/kiri-share-proto/src/attest.rs:1-13`, `crates/kiri-share-proto/src/attest.rs:19-28`).

```rust
fn mac(key: &[u8; KEY_LEN], nonce: &[u8; NONCE_LEN], token: &str, device: &str) -> Hmac<Sha256> {
    let mut m = <Hmac<Sha256> as KeyInit>::new_from_slice(key).expect("HMAC takes any key length");
    m.update(CONTEXT);
    m.update(nonce);
    m.update(&Sha256::digest(token.as_bytes()));
    m.update(&(device.len() as u32).to_le_bytes());
    m.update(device.as_bytes());
    m
}

pub fn verify(key: &[u8; KEY_LEN], nonce: &[u8; NONCE_LEN], token: &str, device: &str, answer: &[u8; MAC_LEN]) -> bool {
    mac(key, nonce, token, device).verify_slice(answer).is_ok()
}
```
(`crates/kiri-share-proto/src/attest.rs:30-49`)

The nonce makes each answer single-use, so an old answer cannot be replayed. The token binding ties an answer to one session, so it cannot be relayed into another. The device length is hashed before the device bytes, so two different field splits cannot produce the same input (`crates/kiri-share-proto/src/attest.rs:30-38`, `crates/kiri-share-proto/src/attest.rs:91-95`).

The edge verifies that a known build key signed this nonce, token and device. It cannot verify the person or prove the binary unmodified: a key in a binary can be extracted, as the module says; a leaked key is revoked by removing its id (`crates/kiri-share-proto/src/attest.rs:11-13`).

## Updates

On macOS, an update reads one JSON file with `version`, `url` and `sha256` (`crates/kiri/src/update.rs:3-5`, `crates/kiri/src/update.rs:48-56`). The download is hashed as it streams to disk, and the hash must match before anything is unpacked:

```rust
let sum: String = hash.finalize().iter().map(|b| format!("{b:02x}")).collect();
if !sum.eq_ignore_ascii_case(release.sha256.trim()) {
    return Err(io::Error::new(io::ErrorKind::InvalidData, format!("download does not match its SHA-256 (got {sum})")));
}
```
(`crates/kiri/src/update.rs:189-192`)

The hash alone is not enough, because the feed could supply both the file and its hash. Kiri then pins the update to the installed app's own signing identity:

```rust
let dr = Command::new("/usr/bin/codesign").args(["-d", "-r", "-"]).arg(app).output()?;
let requirement = String::from_utf8_lossy(&dr.stdout)
    .lines()
    .find_map(|l| l.strip_prefix("designated => ").map(str::to_owned))
    .filter(|r| !r.trim().is_empty());
let Some(requirement) = requirement else {
    return Err(io::Error::other("cannot read the installed app's signing identity to check the update against"));
};
let mut verify = Command::new("/usr/bin/codesign");
verify.args(["--verify", "--deep", "--strict"]).arg(format!("-R={requirement}"));
if !verify.arg(new_app).status()?.success() {
    return Err(io::Error::other("the update is not signed by Kiri's own signing identity"));
}
```
(`crates/kiri/src/update.rs:395-412`)

The designated requirement names the signing identity; `-R` applies it. `-r -` writes it to standard output, where the code reads it; standard error carries `Executable=`. `--verify` alone is not used: it passes any self-consistent signature, including an attacker's own Developer ID (`crates/kiri/src/update.rs:396-400`). Gatekeeper, the macOS launch check, must accept the app through `spctl -a -t exec`; notarization is Apple's ticket for a signed app (`crates/kiri/src/update.rs:414-416`). The bundle version must equal the promised one and be newer (`crates/kiri/src/update.rs:418-440`). The Central Processing Unit (CPU) slice is checked too, so an Intel feed cannot install on Apple silicon (`crates/kiri/src/update.rs:425-426`, `crates/kiri/src/update.rs:445-471`).

```mermaid
sequenceDiagram
    participant Feed as Release feed
    participant Upd as kiri update
    participant Codesign as codesign
    participant Spctl as spctl
    Upd->>Feed: fetch latest JSON
    Feed-->>Upd: version and sha256
    Upd->>Upd: download and hash in one pass
    Upd->>Upd: compare SHA-256
    Upd->>Codesign: read the installed designated requirement
    Upd->>Codesign: verify the staged app with that requirement
    Upd->>Spctl: check notarization
    Upd->>Upd: compare bundle version to promised and newer
```

An attacker must break a later link. Control of the feed, or a SHA-256 preimage, defeats only the hash, because the feed supplies it; the attacker must still sign with Kiri's identity and hold a valid notarization.

On Windows, Kiri checks the SHA-256, then reads the MSI and requires Kiri's UpgradeCode, this build's platform, and the promised newer version. The MSI is unsigned, so there is no signing-identity check; the feed is fetched over HTTPS and supplies the SHA-256 (`crates/kiri-win/src/update.rs:1-28`). On Linux, `kiri update --check` reads only the version; Kiri downloads and verifies nothing, and the person installs the `.deb` or `.rpm` from the site (`crates/kiri/src/update.rs:39-42`).

## Diagnostics

`kiri diag` builds one report from logs, crashes and system facts, and it redacts on the way in. Redaction is pattern-based, not parsing, so it runs over any text and errs towards taking out too much (`crates/kiri/src/diag/redact.rs:1-10`).

The redactor runs a fixed chain: private keys, URL user information, `Bearer` values, `Authorization` headers, sensitive JSON keys, `KEY=value`, `key: value`, `--flag value`, JSON Web Tokens (JWTs), email addresses, and finally the token prefixes (`crates/kiri/src/diag/redact.rs:53-67`). The token-prefix list has 26 entries and includes Kiri's `ks_`, GitHub's `ghp_`, Stripe's `sk_live_`, Slack's `xoxb-` and Anthropic's `sk-ant-` (`crates/kiri/src/diag/redact.rs:513-523`). A key counts as sensitive when it matches `auth`, `pass`, `pgpass`, ends in `_pass`, or contains `token`, `password`, `secret`, `cookie` or similar (`crates/kiri/src/diag/redact.rs:73-80`).

The home folder becomes `~` in four forms Windows writes it: `C:\\Users\\Ada` with doubled backslashes for JSON, `C:\Users\Ada` with backslashes, `C:/Users/Ada` with forward slashes, and `/mnt/c/Users/Ada` as WSL mounts it. A `/home/ada` form, the WSL home of the same name, is added too, and Windows forms match ignoring case (`crates/kiri/src/diag/redact.rs:82-107`). The known signed-in token is removed as an exact string, but only when it is at least 8 bytes: a shorter string is likely to appear in ordinary text, so removing it would damage the report (`crates/kiri/src/diag/redact.rs:24-27`).

The line limit is 16 KiB, for the guest console, not log lines. A line past the limit is replaced with a fixed text:

```rust
const MAX_LINE: u64 = 16 << 10;
...
} else if omitted {
    "[guest console line omitted: exceeds 16 KiB]".to_owned()
}
```
(`crates/kiri/src/diag/console.rs:10`, `crates/kiri/src/diag/console.rs:64-75`)

What a report may still contain is a real limit. A report is capped at 1 MiB, keeps 300 lines of each log, and reads 512 KiB from the end of a log (`crates/kiri/src/diag/report.rs:53-60`). Redaction can miss a secret whose shape the patterns do not know. A report can still carry file paths outside the home folder, network addresses, and image and container names. A crash upload leaves out image and container names and goes without the account; a normal report keeps them and carries it (`crates/kiri/src/diag/report.rs:20-25`). A sent report goes to the Kiri Share edge.

## The macOS entitlement

The app carries one entitlement:

```xml
<key>com.apple.security.virtualization</key>
<true/>
```
(`crates/kiri/kiri.entitlements:5-6`)

The entitlement is required by Apple's Virtualization.framework: without it, a signed process cannot create a VM. It grants the right to use that framework and nothing wider: not root, and no file-sandbox exception.

## Linux root access

On a Linux host some setup steps need root. Kiri groups them into one command, `kiri host-access USER`, so the system asks for a password once. The Kiri window, the desktop application, runs it through `pkexec`, the graphical privilege prompt, with the polkit action `dev.kiri.host-access`; polkit is the Linux authorization service. `sudo kiri host-access $USER` does the same (`crates/kiri/src/hostaccess.rs:1-18`).

```rust
// SAFETY: geteuid has no preconditions.
if unsafe { libc::geteuid() } != 0 {
    return Err(io::Error::other(format!("needs root: sudo kiri host-access {}{user}", if restart { "--restart " } else { "" })));
}
```
(`crates/kiri/src/hostaccess.rs:147-150`)

Four operations need root: creating the `kiri` group; adding the user to it (both write `/etc/group`); starting or restarting the engine (a systemd service); and writing the socket ACL (the socket is root-owned). It resolves tools only from fixed system directories, clears the environment, and passes `--` before the user name (`crates/kiri/src/hostaccess.rs:31-33`, `crates/kiri/src/hostaccess.rs:44-48`, `crates/kiri/src/hostaccess.rs:55-86`). If the system keeps no ACLs, it exits with status `10`: the work is done, but the user must sign in again once (`crates/kiri/src/hostaccess.rs:17-18`, `crates/kiri/src/hostaccess.rs:118-125`).

## USB

Connecting a USB device to the VM takes root on macOS. The first attach installs a root LaunchDaemon, a macOS background service that starts at boot; later attaches ask it (`crates/kiri/src/usb/helper.rs:1-16`). The helper is a root-owned copy in `/Library/PrivilegedHelperTools`, and the install command re-signs it ad hoc — a local signature not from Apple — because a helper that ran a binary inside the user's app bundle would run whatever replaced that binary, as root. The installing user's numeric id goes into the service definition, so the helper knows whom to answer (`crates/kiri/src/usb/helper.rs:69-115`).

The helper's socket is `0666`, so anyone may connect. Only the user who installed it, or root, is answered:

```rust
if peer_uid != uid && peer_uid != 0 {
    return Err(io::Error::other("not your USB helper"));
}
```
(`crates/kiri/src/usb/helper.rs:227-230`)

`kiri usb attach` or the window connects to its own daemon and gets a stream for the USB/IP traffic, then sends the helper `attach LOCATION` and passes that stream as a file descriptor (`crates/kiri/src/usb/helper.rs:1-13`, `crates/kiri/src/usb/helper.rs:171-184`, `crates/kiri/src/usb/helper.rs:295-317`). The helper answers only its installing user, checks the line and that the descriptor is a socket, then starts `kiri usb serve LOCATION --fd 3 --status 4` (`crates/kiri/src/usb/helper.rs:221-268`). `serve` captures the device at that location, carries USB/IP over the passed socket, and returns the device to macOS when either side lets go. The helper never opens a device path; `LOCATION` is macOS's identifier for the device. An administrator installs a root helper once; it hands that device to the guest through the VM's device model, not the Mac's kernel. The bind and device side is in [12-storage-and-binds.md](12-storage-and-binds.md).

## Aha: the guest boundary is the same for every container

**Aha:** on macOS, and on Windows where the engine runs in the WSL 2 VM, the guest boundary is the same for every container, privileged or not, because it is the VM and not a per-container policy. `--privileged` changes capabilities and drops the default seccomp filter. The container's system calls still run on the guest kernel inside the VM. The host-boundary filter is the only per-container layer, and it closes vsock and io_uring. The VM sits under every container.

On Linux this does not hold: there is no VM. The boundary is the host kernel's, and `--privileged` changes real limits — every capability, the host's devices, writable `/sys`, no default seccomp — so a kernel exploit in any container is a host exploit.

This changes a threat model. On macOS and Windows, a kernel exploit reaches the guest kernel inside the VM, not the host kernel unless the attacker also escapes the VM. On Linux it lands on the machine. The same command therefore has a different worst case on each platform. The daemon boundary uses the same rule on both, though the socket mode differs by owner: `0600` for a home socket, `0660` plus a group for the root socket. It is the one boundary Kiri enforces in software alone.

## Source map

This map is selective; the ranges are those cited above.

| Path | What it holds | Key lines |
|------|---------------|-----------|
| `SECURITY.md` | Reporting, supported versions, in-scope surface | 1-28 |
| `crates/kiri/kiri.entitlements` | The virtualization entitlement | 5-6 |
| `crates/kiri-vmm/src/lib.rs` | `Share` and `ShareDir` types | 10-28 |
| `crates/kiri-vmm/src/process.rs` | Linux agent process and sockets | 1-4, 65-151 |
| `crates/kiri/src/guest.rs` | Mac share tag and named directories | 17-38 |
| `crates/kiri/src/daemon/caller.rs` | `Caller`, `container_socket`, limits | 11-16, 28-53 |
| `crates/kiri/src/daemon/api.rs` | `CAPS`, `DEFAULT_CAPS`, `caps_from`, `CONTAINER_MAY` | 133-145, 183-186, 1115-1126, 2614-2660 |
| `crates/kiri/src/daemon/binds.rs` | Engine-socket bind rewritten to the container socket | 499-575 |
| `crates/kiri/src/daemon/engine.rs` | `seccomp_program`, `security_flags`, flags | 904-935, 4276-4278 |
| `crates/kiri/src/daemon/seccomp.rs` | Profile parse, compile, emit | 1-82, 232-244, 584-590 |
| `crates/kiri/src/daemon/seccomp/tree.rs` | libseccomp tree port | 1-30 |
| `crates/kiri/src/daemon/seccomp/call.rs` | Tree to tests | 1-49 |
| `crates/kiri/src/daemon/seccomp_names.rs` | Generated syscall tables | 1-11, 397 |
| `crates/kiri-init/src/linux/mod.rs` | Guest mounts tag `kiri-mac` at `/mnt/mac` | 676-679 |
| `crates/kiri-init/src/linux/seccomp.rs` | Default filter, host-boundary filter, install | 113-189, 246-283, 311-349 |
| `crates/kiri-init/src/linux/container.rs` | Install dispatch, capability drop | 26-42, 2783-2811, 2857-2878 |
| `crates/kiri/src/daemon/mod.rs` | State dir, socket path, modes | 62-100, 249-255, 741-823 |
| `crates/kiri/src/daemon/access.rs` | Gate, pinned peer, ACL | 829-947, 1160-1197, 1591-1682, 1851-1906 |
| `crates/kiri/src/daemon/hostroots.rs` | Windows roots kept privately | 16-128 |
| `crates/kiri/src/daemon/hostetc.rs` | Generated `/etc` files, synthetic accounts | 16-134 |
| `crates/kiri-image/src/roots.rs` | Merge, distrust, `same_root`, `without` | 61-165, 242-268, 337-452 |
| `crates/kiri-share-proto/src/attest.rs` | HMAC-SHA-256 proof and verify | 19-64 |
| `crates/kiri/src/update.rs` | SHA-256, signature, notarization | 165-206, 395-440 |
| `crates/kiri-win/src/update.rs` | Windows MSI update checks | 1-28, 161-215, 343-360 |
| `crates/kiri/src/diag/redact.rs` | Credential patterns and token prefixes | 1-107, 513-523 |
| `crates/kiri/src/diag/console.rs` | Guest console line limit | 10, 64-75 |
| `crates/kiri/src/hostaccess.rs` | Root setup and pkexec entry | 1-18, 132-165 |
| `crates/kiri/src/usb/helper.rs` | Root helper, peer check, attach flow | 1-16, 69-115, 171-268, 295-317 |
| `docs/features.md` | Stated security limits | 17-22, 148-153, 188-209 |

## What to read next

- [00-overview.md](00-overview.md): the problem, the three platforms and the measured numbers.
- [01-architecture.md](01-architecture.md): where the daemon, the VM and the guest agent sit.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md): the full path rules, the socket and the caller check.
- [04-docker-engine-api.md](04-docker-engine-api.md): the routes the caller rule guards.
- [07-vm-boot.md](07-vm-boot.md): how the VM that gives the guest boundary is configured and started.
- [08-guest-pid1.md](08-guest-pid1.md): the agent that installs the filters and starts containers.
- [09-container-start.md](09-container-start.md): the start path that applies capabilities and seccomp.
- [12-storage-and-binds.md](12-storage-and-binds.md): what a bind mount shares, and the USB device path.
- [15-share.md](15-share.md): the Share edge that uses the attestation proof.
- [19-build-test-release.md](19-build-test-release.md): how releases are signed and notarized.
