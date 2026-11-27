---
title: Embeddable Library Design
---

# Embeddable Library Design

This document records the plan for an embeddable Rust library that runs Open
Container Initiative (OCI) containers and sets up their networking on Linux,
macOS and Windows. Kiri is the container runtime documented in this set. The
library has no external container runtime: no Docker, no containerd, no runc,
no shim and no Docker daemon. It reuses Kiri's Apache-2.0 source where Kiri
already solves a part, and writes new code only where the library needs a
different shape. This document describes existing Kiri code where it cites
files, and proposes new code where it shows the interface. Every signature in
the interface section is a sketch with placeholder bodies.

## The decision in one paragraph

Build the library around four parts: the container start, the image store, the
network, and the security policy. Do not build the Docker compatibility layer, the desktop window,
Share, Kubernetes, the build proxy or the Windows installer. Port or reuse
`kiri-init`, `kiri-image`, `kiri-vmm` and `kiri-proto`. Publish a small typed
interface: create a runtime, create and start a container, get a handle, read
logs, exec, stop, remove. Start on Linux. Add macOS and Windows after the Linux
path works.

## Scope

| In scope | Out of scope |
|----------|--------------|
| Run a container from an OCI image, by digest or tag | Docker Engine API and `docker` command line compatibility |
| Create, start, stop, kill, remove, wait, inspect state | Docker Compose compatibility |
| Exec, logs, attach, copy files in and out | buildx and BuildKit |
| Bridge networking, name resolution, published ports | Kubernetes and Linux machines |
| Image pull, local store, digest verification, registry authentication | Kiri Share and the hosted relay |
| Named volumes, bind mounts, temporary file systems, read-only roots | The native window and the menu bar item |
| Resource limits: memory, processor time, process count | Import, update, diagnostics, benchmark, USB |
| Security: namespaces, control groups, capabilities, seccomp profiles | A command line interface |

The table is a product decision. Each excluded part can be added later as a
separate crate above the library.

The first release is **Linux only**. macOS and Windows follow. That phasing is
part of the scope, not a detail of the schedule.

## What the reduction saves, and what remains

The line counts below are measured with `wc -l` from Kiri's source at revision
`7df2881e47f19d263e2b5442904fc19e8f1672d8`, unless a row says estimated.

| Part | Lines | Source | Use |
|------|------:|--------|-----|
| Container runtime | 26,928 | `crates/kiri-init` | Port the start, layer, control-group, seccomp and network code |
| Image store | 10,016 | `crates/kiri-image` | Depend on it or vendor it |
| Host networking | about 9,750 | seven files under `crates/kiri/src/daemon`: `network.rs`, `ports.rs`, `dns.rs`, `domains.rs`, `binds.rs`, `proxy.rs`, `tls.rs` | Port the needed part |
| Virtual machine launcher | 1,241 | `crates/kiri-vmm` | Port or fork, macOS only |
| Host-to-guest protocol | 2,287 | `crates/kiri-proto` | Depend on it, macOS and Windows only |
| Windows bridge | about 4,000 | part of `crates/kiri-win` | Estimated; port the pipe and bridge, drop the window |

The needed parts total 54,222 lines when every platform is included. Most of
that is ported or reused, not written from zero. The new interface and the
glue are estimated at 10,000 to 15,000 lines. So the library codebase is about
**64,000 to 70,000 lines**. An earlier draft of this document used a smaller
range and was wrong: the sum of the parts does not fit it.

The Linux-only first release leaves out the virtual machine, the protocol and
the Windows bridge. Its parts total 46,694 lines, so its codebase is about
**57,000 to 62,000 lines**, again mostly ported.

```mermaid
flowchart LR
    A[Guest runtime 26928] --> T[Library codebase]
    B[Image store 10016] --> T
    C[Host networking 9750] --> T
    D[VM and protocol 3528] --> T
    E[Windows bridge 4000] --> T
    F[New interface 10000 to 15000] --> T
    G[Excluded Docker API 28000] -.-> X[Not built]
    H[Excluded window 22327] -.-> X
    I[Excluded Windows UI and installer 15000] -.-> X
    J[Excluded Share Kubernetes machines 7000] -.-> X
```

Kiri's size comes from three places: Docker compatibility, the desktop
front ends, and the container runtime. The library removes the first two and
keeps the third, which is the reason it can be small enough to own.

## Dependency policy

"Zero dependencies" caused confusion earlier in this project, so this document
fixes the meaning.

| Meaning | Decision |
|---------|----------|
| No Docker, containerd, runc, shim or Docker daemon | **Required.** This is the reason for the project. |
| No Linux kernel or hypervisor | **Impossible.** Containers need a kernel. macOS needs a hypervisor. Windows needs Windows Subsystem for Linux 2 (WSL 2). |
| No third-party Rust crates | **Not a goal.** Use crates where they reduce risk. |
| No memory allocator | **Not a goal.** The library uses `std` and its allocator. |

Crates the library will use, with the reason:

| Crate | Reason |
|-------|--------|
| `libc` | Linux system calls, namespaces, control groups, signals |
| `serde`, `serde_json` | Image configuration and index files |
| `sha2` | Digest verification |
| `flate2`, `ruzstd` | gzip and zstd image layers |
| `tar` | Layer and archive handling |
| `ureq`, `rustls` | Registry access over Transport Layer Security (TLS) |
| `objc2` family | Virtualization.framework on macOS |
| `windows-sys` | Named pipes and Windows APIs |
| `kiri-image`, `kiri-proto`, `kiri-vmm` | Reuse from the Kiri source |

Threads are enough. The library has a blocking interface and no asynchronous
runtime. An asynchronous caller runs the blocking calls on its own blocking
thread pool. A thin asynchronous wrapper can come later without changing the
core.

## Architecture by platform

The library is one crate. A `cfg` selection chooses the back end at compile
time, and `Runtime::new` returns `Error::UnsupportedPlatform` when no back end
matches.

```mermaid
flowchart TD
    U[Caller program] --> L[Library public API]
    L --> S[Compile-time back end]
    S -->|Linux| P[In-process container runtime]
    S -->|macOS| V[Virtual machine launcher]
    V --> G[Guest agent]
    G --> C1[Container]
    S -->|Windows| W[WSL 2 bridge]
    W --> G2[Guest agent in the distribution]
    G2 --> C2[Container]
    P --> C3[Container]
```

**Linux.** The library starts each container in a forked child of the calling
process. It uses namespaces, a control group, an overlay root, a seccomp filter
and netlink messages. There is no protocol and no daemon. Each `Runtime` owns
its own fork server, so two runtimes can coexist without shared state.

**macOS.** The library cannot use the macOS kernel for Linux containers. Each
`Runtime` boots one Linux virtual machine through Virtualization.framework,
using the approach of `kiri-vmm`. A guest agent, ported from `kiri-init`, starts
the containers. The host library and the agent speak `kiri-proto`. Two runtimes
mean two virtual machines.

**Windows.** The practical path is WSL 2. The "engine" here is the guest agent
and container runtime inside a distribution, not Docker and not a compatible
Docker engine. The library starts or attaches to that agent and carries calls
over a local channel, reusing the pipe and bridge design from `kiri-win`,
without its window and without the Docker API.

## Proposed public interface

This is a sketch. The bodies are placeholders, and the types are the part that
matters. The interface is typed: a caller does not pass Docker command line
strings.

```rust
// Sketch. Every body is a placeholder.
use std::collections::BTreeMap;
use std::path::PathBuf;
use std::time::Duration;

pub struct Runtime { /* one back end */ }

#[non_exhaustive]
pub struct RuntimeConfig {
    pub data_dir: PathBuf,
    /// Default memory cap for each container, in bytes.
    pub default_memory_bytes: Option<u64>,
    /// Default processing allowance, in thousandths of one processor.
    pub default_cpu_millis: Option<u32>,
    /// Stop all containers when the Runtime is dropped.
    pub stop_on_drop: bool,
    /// Registry credentials for image pulls. Empty means anonymous.
    pub registry: RegistryConfig,
}

impl Default for RuntimeConfig {
    fn default() -> Self { todo!() }
}

#[derive(Default)]
pub struct RegistryConfig {
    pub username: Option<String>,
    pub password: Option<String>,
}

#[non_exhaustive]
pub struct ContainerSpec {
    pub image: String,
    pub platform: Option<Platform>,
    pub command: Vec<String>,
    pub entrypoint: Option<Vec<String>>,
    pub env: Vec<(String, String)>,
    pub user: Option<User>,
    pub workdir: Option<PathBuf>,
    pub hostname: Option<String>,
    pub tty: bool,
    pub stdin: bool,
    pub mounts: Vec<Mount>,
    pub limits: Limits,
    pub network: NetworkSpec,
    pub security: Security,
    pub labels: BTreeMap<String, String>,
}

impl ContainerSpec {
    pub fn new(image: impl Into<String>) -> Self { todo!() }
}

pub struct Platform { pub os: String, pub arch: String, pub variant: Option<String> }

pub enum User { Name(String), Id { uid: u32, gid: u32 } }

pub enum Mount {
    Volume { name: String, target: PathBuf, read_only: bool },
    Bind { source: PathBuf, target: PathBuf, read_only: bool },
    Tmpfs { target: PathBuf, size_bytes: Option<u64> },
}

pub struct Port { pub host: Option<u16>, pub container: u16, pub protocol: Protocol }
pub enum Protocol { Tcp, Udp }

pub struct Limits {
    pub memory_bytes: Option<u64>,
    pub cpu_millis: Option<u32>,
    pub pids: Option<u64>,
}

pub struct NetworkSpec {
    pub mode: NetworkMode,
    pub publish: Vec<Port>,
    pub dns: Vec<std::net::IpAddr>,
}
pub enum NetworkMode { Bridge, Host, None, Container(String) }

pub struct Security {
    pub privileged: bool,
    pub read_only_root: bool,
    pub no_new_privileges: bool,
    pub cap_add: Vec<String>,
    pub cap_drop: Vec<String>,
    pub seccomp: Seccomp,
}
pub enum Seccomp { Default, Unconfined, Profile(PathBuf) }

#[derive(Clone)]
pub struct ContainerHandle { /* id, state, event channel */ }

pub enum ExitStatus { Code(i32), Signal(i32) }

pub enum ContainerState {
    Created,
    Running,
    Paused,
    Exited(ExitStatus),
}

pub struct LogLine { pub stream: LogStream, pub time: std::time::SystemTime, pub text: String }
pub enum LogStream { Stdout, Stderr }

pub struct LogOptions {
    pub follow: bool,
    pub since: Option<std::time::SystemTime>,
    pub tail: Option<usize>,
    pub streams: Vec<LogStream>,
}

pub struct LogIterator { /* receiver and stop flag */ }
impl Iterator for LogIterator {
    type Item = Result<LogLine, Error>;
    fn next(&mut self) -> Option<Self::Item> { todo!() }
}

#[non_exhaustive]
pub struct ExecSpec {
    pub command: Vec<String>,
    pub env: Vec<(String, String)>,
    pub user: Option<User>,
    pub workdir: Option<PathBuf>,
    pub tty: bool,
    pub stdin: bool,
}

pub struct ExecHandle { /* process and channels */ }
impl ExecHandle {
    pub fn stdout(&mut self) -> Option<&mut dyn std::io::Read> { todo!() }
    pub fn stderr(&mut self) -> Option<&mut dyn std::io::Read> { todo!() }
    pub fn stdin(&mut self) -> Option<&mut dyn std::io::Write> { todo!() }
    pub fn wait(self) -> Result<ExitStatus, Error> { todo!() }
}

pub struct AttachHandle { /* same channel shape as ExecHandle */ }
impl AttachHandle {
    pub fn stdout(&mut self) -> Option<&mut dyn std::io::Read> { todo!() }
    pub fn stderr(&mut self) -> Option<&mut dyn std::io::Read> { todo!() }
    pub fn stdin(&mut self) -> Option<&mut dyn std::io::Write> { todo!() }
    pub fn detach(self) -> Result<(), Error> { todo!() }
}

pub struct ImageStore { /* store handle */ }
impl ImageStore {
    pub fn pull(&self, reference: &str, platform: Option<&Platform>) -> Result<ImageInfo, Error> { todo!() }
    pub fn list(&self) -> Result<Vec<ImageInfo>, Error> { todo!() }
    pub fn remove(&self, reference: &str) -> Result<(), Error> { todo!() }
}

pub struct ImageInfo {
    pub reference: String,
    pub digest: String,
    pub size_bytes: u64,
    pub platform: Platform,
}

impl Runtime {
    pub fn new(config: RuntimeConfig) -> Result<Self, Error> { todo!() }
    pub fn create(&self, spec: ContainerSpec) -> Result<ContainerHandle, Error> { todo!() }
    pub fn run(&self, spec: ContainerSpec) -> Result<ContainerHandle, Error> { todo!() }
    pub fn images(&self) -> ImageStore { todo!() }
}

impl ContainerHandle {
    pub fn id(&self) -> &str { todo!() }
    pub fn start(&self) -> Result<(), Error> { todo!() }
    pub fn state(&self) -> Result<ContainerState, Error> { todo!() }
    pub fn logs(&self, options: LogOptions) -> Result<LogIterator, Error> { todo!() }
    pub fn attach(&self, stdin: bool) -> Result<AttachHandle, Error> { todo!() }
    pub fn exec(&self, spec: ExecSpec) -> Result<ExecHandle, Error> { todo!() }
    pub fn copy_in(&self, source: &std::path::Path, target: &std::path::Path) -> Result<(), Error> { todo!() }
    pub fn copy_out(&self, source: &std::path::Path, target: &std::path::Path) -> Result<(), Error> { todo!() }
    pub fn wait(&self, timeout: Option<Duration>) -> Result<ExitStatus, Error> { todo!() }
    pub fn stop(&self, timeout: Duration) -> Result<(), Error> { todo!() }
    pub fn kill(&self) -> Result<(), Error> { todo!() }
    pub fn remove(self) -> Result<(), Error> { todo!() }
}

#[non_exhaustive]
pub enum Error {
    ImageNotFound(String),
    PlatformMismatch { wanted: String, available: Vec<String> },
    StartFailed(String),
    Timeout,
    ResourceExhausted,
    PortConflict(u16),
    NotRunning,
    InvalidSpec(String),
    RegistryAuth(String),
    PermissionDenied,
    UserNamespaceUnavailable,
    UnsupportedPlatform,
    Io(std::io::Error),
}
```

The design makes six rules:

1. **Typed fields, not flags.** A caller sets `Limits`, not `--memory 512m`.
2. **No global state.** Each `Runtime` owns its data directory, its containers
   and its virtual machine or fork server.
3. **No panic on caller input.** Invalid input returns `Error::InvalidSpec`.
   Internal invariants may panic only on a programming error.
4. **Thread safety is stated.** `Runtime` and `ContainerHandle` are `Send +
   Sync`; the auto traits follow from their fields. `ContainerHandle` derives
   `Clone`, and a clone is cheap.
5. **Drop is documented.** Dropping a handle leaves the container running.
   Dropping the `Runtime` stops every container and the virtual machine when
   `stop_on_drop` is true.
6. **Errors are typed and non-exhaustive.** New variants do not break callers.

## Reuse map

| Library part | Kiri source | Action |
|--------------|-------------|--------|
| Container start | `crates/kiri-init/src/linux/container.rs` | Port; remove the host-message dispatch |
| Layers and unpack | `crates/kiri-init/src/linux/layers.rs`, `copy.rs`, `tarnum.rs` | Port |
| Control groups | `crates/kiri-init/src/linux/cgroup.rs` | Port |
| Seccomp | `crates/kiri-init/src/linux/seccomp.rs` | Port |
| Guest netlink and firewall | `crates/kiri-init/src/linux/netlink.rs`, `firewall.rs` | Port |
| Name resolution | `crates/kiri-init/src/linux/dns.rs` | Port and remove alias bookkeeping not exposed by the API |
| Host bridge and forwarding | `crates/kiri/src/daemon/network.rs`, `ports.rs`, `dns.rs`, `domains.rs`, `binds.rs` | Extract the parts the API exposes |
| Image store | `crates/kiri-image` | Depend on it from a pinned Git revision, or vendor it |
| Protocol | `crates/kiri-proto` | Depend on it for macOS and Windows; not needed on Linux |
| Virtual machine | `crates/kiri-vmm` | Port, macOS only |
| Windows bridge | `crates/kiri-win/src/pipe.rs`, `serve.rs`, `relay.rs`, `engine.rs` | Port the transport; drop the window, tray and Docker API |

Kiri's license is Apache-2.0. A derivative must keep the copyright, patent,
trademark and attribution notices from the source, give recipients the
license, state which files changed, and include the contents of Kiri's
`NOTICE` file, which exists at the repository root. The `NOTICE` obligation
is separate from the notice-retention rule and does not replace it.
The Kiri name and logo are not licensed. The guest Linux kernel is GPL-2.0.
If the library distributes a virtual machine image that contains the kernel,
it must provide the kernel source or a written offer. Kiri's
`guest/kernel/SOURCE_OFFER.md` shows the form.

## Publication and dependency strategy

The library is not published at first. It uses `kiri-image`, `kiri-proto` and
`kiri-vmm` from a pinned Git revision. Cargo rejects Git dependencies for a
crate published on crates.io, and Kiri sets `publish = false` for every crate,
so a later public release needs one of two paths: vendor the reused code, or
publish the reused crates first through their own release process. This is an
open decision, recorded under open questions.

## Why the allocator is not a design constraint

`kiri-proto` is `no_std` plus `alloc`. It borrows strings from a frame and
allocates only for lists and decoded collections. Reusing it requires a global
allocator, which every `std` program has. Avoiding the allocator would mean
rewriting both the protocol and the guest for a bare-metal target, with no
benefit for an embeddable library. Plan for `std`.

## Do we need the protocol crates?

| Crate | Decision | Reason |
|-------|----------|--------|
| `kiri-proto` | Use it for macOS and Windows. Skip it for the Linux-only first release. | The virtual machine and WSL split need a host-to-guest channel. The crate is 2,287 lines with no crate dependencies. |
| `kiri-share-proto` | Do not use it. | Share is out of scope. The hosted relay is not in the Kiri repository. |

If the library designs its own channel later, the protocol can be replaced
without changing the public interface.

## Work plan and confidence

The time figures are judgement, not measurement. They assume one to two
engineers who know Linux system programming. The line counts above are
measured. "First milestone" below means M0.

| Milestone | Work | Estimate | Exit criterion |
|-----------|------|---------:|----------------|
| M0 | Spike: one container from a Rust program on Linux using a local root file system, with namespaces, a control group, an overlay root and a seccomp filter. Use `libc` and no Kiri code. | 2 weeks | The container runs, prints to the host, and exits with its code |
| M1 | Linux library: fork server, typed interface, create and start, logs, exec, stop, remove. Root file system from a local directory. | 2 to 4 months | A caller runs, logs, execs and removes a container |
| M2 | Images and networking: depend on `kiri-image`, add pull and digest checks, port the bridge, DNS and published ports | 2 to 3 months | A caller runs an image by reference with a published port |
| M3 | macOS: reuse `kiri-vmm`, port the guest agent, keep `kiri-proto`, add host port forwarding | 3 to 5 months | The M1 and M2 scenarios pass on macOS |
| M4 | Windows: WSL 2 bridge without the window or Docker API | 2 to 4 months | The M1 and M2 scenarios pass on Windows |
| M5 | Hardening: kernel differences, restart recovery, security review, test matrix | 3 to 6 months | Agreed test matrix passes; security review closed |

The milestones overlap in practice. The sequence matters more than the dates.
M0 exists to replace the time estimates with a measured slope.

## Risks

| Risk | Effect | Reduction |
|------|--------|-----------|
| Kernel differences across distributions | Start failures on some hosts | Test several kernels; follow Kiri's fallbacks |
| Control group version 1 versus 2 | Limits silently ignored | Detect the version; fail when a limit cannot apply |
| Security defect in privileged code | Host compromise | Port Kiri's seccomp and capability code; review each change; review before M5 as well as during it |
| Virtualization.framework change | macOS breakage | Keep the virtual machine code thin; test each macOS release |
| WSL 2 change | Windows breakage | Version the bridge protocol |
| Registry TLS and authentication | Pull failures | Use `kiri-image` and its tested paths |
| Image layer compression | Unpack failures | Use `flate2` and `ruzstd` |
| Code-signing and entitlements | macOS distribution blocked | Decide the entitlement before M3 |
| Panics in a caller process | Caller crash | Return `Result` on all input; forbid panics on untrusted data |

## Security position

The library runs privileged operations. State this to callers.

- On Linux, the process needs root or a user namespace. The library prefers a
  user namespace when the host allows it, and returns
  `Error::UserNamespaceUnavailable` when it does not.
- On macOS, the virtual machine is the boundary. A container cannot reach the
  host kernel. The macOS host-folder share names folders, not their parent.
  This is the virtiofs share, unrelated to Kiri Share.
- Every container gets a capability set and a seccomp filter. `Security`
  controls it: `privileged`, `cap_add` and `cap_drop` change the set, and
  `Seccomp::Unconfined` removes the filter. A caller must ask for each
  relaxation.
- Namespaces are internal policy. The library chooses the namespace set; a
  caller cannot pass arbitrary namespace flags. This keeps the security model
  in one place.
- The library opens no control socket. Published ports are listeners for the
  containers, not an interface to the library. A caller that wants remote
  control builds its own server.

## Aha: four parts matter, and one is security

The parts that matter are the container runtime, the image store, the network
and the security policy. Kiri's Docker router is 8,197 lines, and the
compatibility work around it is more. Removing that goal removes most of the
maintenance surface. Keep the parts that touch the kernel and the network,
reuse them under the license, and leave the rest out until a caller asks. Do
not defer security to the end: the capability drop and the seccomp filter are
part of the container start, not a later feature.

## Open questions

1. Rootless Linux: is a user namespace required for the first release, or is
   root accepted with a documented warning?
2. Windows without WSL 2: is a Hyper-V virtual machine worth a second back end?
3. Compose and builds: add them as separate crates later, or never?
4. Publication: vendor the reused crates, or publish them first?
5. Name and license for the new project, given the Kiri trademark limit.
6. Virtual machine image distribution: ship the kernel, or download it and
   carry the GPL offer?

## What to read next

- [09-container-start.md](09-container-start.md) for the container start to port.
- [11-images-and-registries.md](11-images-and-registries.md) for the image store to reuse.
- [07-vm-boot.md](07-vm-boot.md) for the macOS virtual machine.
- [10-networking-and-domains.md](10-networking-and-domains.md) for the networking to keep.
- [20-library-integration.md](20-library-integration.md) for what Kiri offers as a library today.
- [18-security-model.md](18-security-model.md) for the boundaries the library must preserve.
