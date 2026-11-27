---
title: Kiri Overview
---

# Kiri Overview

Kiri is a container runtime written in Rust. It serves the Docker Engine Application Programming Interface (API). That API is a Hypertext Transfer Protocol (HTTP) interface with JavaScript Object Notation (JSON) payloads and named endpoints, served on a local socket. The `docker` Command Line Interface (CLI), Docker Compose and buildx call it. buildx is the Docker CLI plugin for BuildKit, Docker's build engine. Kiri removes three processes from the container path: runc, the reference container runtime; the shim, the per-container helper; and dockerd, the Docker daemon. This overview gives the problem, the three platform paths, the request path, the kernel primitives, the numbers and their limits, and the document map.

## The problem and the name

Docker Engine is the daemon and API that run containers. Docker Desktop is Docker's desktop application around it. OrbStack is another macOS container runtime. Docker Desktop starts a Virtual Machine (VM), a daemon and a set of helper processes before the first container can run. Each container also keeps a shim. The shim connects the container to the daemon. This design has two costs: container start time and idle memory.

`bench/results.json` records one lifecycle: create from `alpine:latest`, run `true`, exit, remove. All engines used the same `docker` CLI 29.7.2 and the same API calls. The benchmark ran two independent paths on one Apple silicon Mac: direct API calls and the `docker` CLI. Each row is one path, not one inside the other. The columns are independent, so no ordering is implied; a CLI p99 can be lower than an API p99. Times are in milliseconds (ms); p50 is the 50th percentile and p99 the 99th.

| Engine | API p50 | API p99 | CLI p50 | CLI p99 |
|--------|--------:|--------:|--------:|--------:|
| Kiri | 2.55 ms | 4.72 ms | 14.2 ms | 17.4 ms |
| Docker Desktop | 213 ms | 774 ms | 243 ms | 351 ms |
| OrbStack | 380 ms | 829 ms | 442 ms | 2383 ms |

OrbStack had 86 containers and a Kubernetes cluster running, so its numbers are worse than a quiet machine would give. `--rm` removes the container when it exits. In the API path, Kiri reports the exit after it removes the container record, and it deletes the container files just after the report. With that deletion inside the timing, the API-path figure was about 3 ms. Most of the 14 ms is CLI start.

`bench/results.json` measures OrbStack at 216 megabytes (MB) resident for dockerd and containerd, and 7.9 MB for each container shim. containerd is the container daemon that Docker Engine uses. Separately, 143 shims used about 1133 MB. Kiri's 0 MB shim figure is a structural zero, not a measured cost: no shim exists. The comparable cost is the agent's 690 kB resident memory; it supervises every container. The daemon stays at about 15 MB while the VM sleeps (`README.md:101`, `README.md:227`).

The name comes from the Igbo word *ntakịrị*, which means "small" (`README.md:96-98`).

## Three platform paths

Kiri reaches a Linux kernel in three ways.

| Platform | Engine location | Container kernel |
|----------|-----------------|------------------|
| macOS 14 or later, Apple silicon or Intel | `kiri` daemon on the host, one Linux VM | Linux kernel inside the VM |
| Linux, x86-64 or arm64; benchmark host was a WSL 2 distro | `kiri` daemon on the host, no VM added | the host Linux kernel |
| Windows 10 and 11, x86-64 or Arm | `kiri-win.exe` on Windows, Linux engine in a Windows Subsystem for Linux (WSL) 2 distro | the WSL 2 Linux kernel |

On macOS, `crates/kiri-vmm` boots the VM with Apple's Virtualization.framework, through the objc2 Rust bindings (`docs/development.md:105`). The VM uses a 10 MB kernel and an agent under 1 MB. In the VM, the agent is Process Identifier (PID) 1. The daemon owns the VM, and the VM boots on first use (`docs/development.md:53`).

On Linux, the daemon starts `kiri-init` as a root process on the host kernel (`crates/kiri-vmm/src/process.rs:1-3,121-140`). Its vsock ports become Unix sockets in a private directory. It is not PID 1; the host init keeps that role. The systemd unit at `contrib/linux/kiri.service` sets `KIRI_SOCKET`, the environment variable that gives the daemon's socket path, to `/run/kiri/docker.sock`.

On Windows, `kiri-win.exe` serves the API on the named pipe `npipe:////./pipe/kiri`. It carries each request into WSL 2 over one `wsl.exe … kiri bridge` (`docs/features.md:154-162`). Kiri uses a named pipe and not Transmission Control Protocol (TCP) for a concrete reason. The WSL localhost relay drops half-closes, where one side ends its send direction, and `docker run` then loses its output. The Windows program is native, and the engine is Linux.

These terms describe the container path.

- **namespace**: a kernel view that gives a process its own process list, mounts, network and host name.
- **cgroup** (control group): a kernel group that limits and accounts processor time, memory and processes.
- **clone3**: the Linux system call that creates a child process from a set of flags.
- **CLONE_INTO_CGROUP**: the clone3 flag that places the new child in a chosen cgroup.
- **overlayfs**: a union filesystem that stacks read-only image layers under one writable layer.
- **pivot_root**: the system call that makes a new directory the root of the process mount tree.
- **capability**: a Linux permission bit for one privileged operation, such as a network change.
- **seccomp** (secure computing mode): a filter on the system calls a process may make.
- **rtnetlink**: the netlink message family that configures interfaces, addresses and routes.
- **nf_tables**: the kernel packet-filter framework that nftables rules compile to.
- **virtiofs**: a shared filesystem between host and guest over virtio, the virtual device standard.
- **vsock**: a socket family for host and guest communication over virtio.

The start sequence is [09-container-start.md](09-container-start.md) and the agent loop is [08-guest-pid1.md](08-guest-pid1.md).

```mermaid
flowchart TD
    CLI["docker CLI, Compose, buildx"] --> API["Docker Engine API"]
    API --> MAC["macOS"]
    API --> LIN["Linux"]
    API --> WIN["Windows"]
    MAC --> MACD["kiri daemon on the host"]
    MACD --> VS["vsock link"]
    VS --> GVM["guest agent as PID 1 in a Linux VM"]
    LIN --> LIND["kiri daemon on the host"]
    LIND --> GHOST["agent on the host kernel"]
    WIN --> PIPE["kiri-win.exe on a named pipe"]
    PIPE --> WB["wsl.exe kiri bridge"]
    WB --> WSL["Linux engine inside WSL 2"]
    WSL --> GWSL["agent on the WSL 2 kernel"]
```

## The request path

On macOS the client connects to `~/.kiri/run/docker.sock`. The daemon and the agent there share a vsock link. Its measured round trip is 31 microseconds (µs) p50 and 62 µs p99 (`bench/results.json`). On Linux the packaged service answers on `/run/kiri/docker.sock`. On Windows the client connects to `npipe:////./pipe/kiri`, and the bridge moves the stream into the WSL 2 distro.

The diagram shows the macOS path. Linux removes the vsock hop. Windows adds the named pipe and the bridge.

```mermaid
sequenceDiagram
    participant CLI as docker CLI
    participant S as unix socket
    participant D as kiri daemon
    participant K as vsock
    participant A as guest agent PID 1
    participant C as container
    CLI->>S: request on the Docker Engine API
    S->>D: connection
    D->>K: request
    K->>A: message
    A->>C: clone3 into namespaces and a cgroup
    C-->>A: exit status
    A-->>D: reply over vsock
    D-->>CLI: Docker Engine API response
```

In the VM, the agent is PID 1. It is also the container runtime. One `poll()` loop answers host requests, collects exited child processes and forwards container output. The same loop relays ports, and answers Domain Name System (DNS) and Dynamic Host Configuration Protocol (DHCP). The agent is the VM's init and its only network authority. It therefore answers DNS queries for container names at 127.0.0.11:53, and runs a DHCP client for the VM uplink (`crates/kiri-init/src/linux/dns.rs:1-12`, `crates/kiri-init/src/linux/net.rs:819-820,884-886`). Large operations such as `docker cp` run in forked children, so a large copy never blocks the loop (`docs/development.md:112-115`).

## The measured numbers

| Figure | Value | Machine and run count | Source |
|--------|-------|-----------------------|--------|
| Container start, API p50 | 2.55 ms | Apple silicon Mac, macOS 27.0.1, 30 runs after 5 warm-ups | `bench/results.json` |
| Container start, CLI p50 | 14.2 ms | same machine and run | `bench/results.json` |
| Container start, Docker Desktop | 213 ms p50 | same machine and run | `bench/results.json` |
| Container start, OrbStack | 380 ms p50 | same machine and run, under load | `bench/results.json` |
| VM cold boot to agent ready | 112 ms | Apple silicon Mac, median of 5 | `bench/results.json` |
| Guest kernel boot to PID 1 | 8 ms | Apple silicon Mac | `bench/results.json` |
| PID 1 to agent ready | 0.4 ms | Apple silicon Mac | `bench/results.json` |
| Wake from sleep | about 150 ms | Apple silicon Mac, measured separately | `README.md:225` |
| Daemon memory while the VM sleeps | about 15 MB | Apple silicon Mac | `README.md:227` |
| Guest kernel image | 10264 kB | Apple silicon Mac, measured | `README.md:305`, `bench/results.json` |
| Guest agent | 650 kB binary, 690 kB resident | measured | `README.md:232`, `bench/results.json` |
| Container start, Linux: Kiri versus Docker Engine | 188 ms versus 697 ms | 16-core x86-64, Ubuntu 24.04.4 as a WSL 2 distro, kernel 6.6.87, 32 GB, 30 runs | `bench/ubuntu-2026-10-26.md` |
| Container start from Windows: Kiri versus Docker Desktop | 78 ms versus 491 ms | Windows 11 Pro, 16-core x86-64, WSL 2.6.3, median of 20 | `bench/windows-2026-10-25.md` |

`README.md` rows do not state a run count. This page uses decimal MB and kB (1 MB = 1000 kB) and binary MiB. The source reports the kernel as 10264 kB, which the README rounds to 10 MB. It reports the agent as 650 kB binary and 0.69 MB resident, shown here as 690 kB. The README calls the agent under 1 MB.

`bench/results.json` records two boot series with different scopes. The 810, 175, 140 and 112 ms values are VM cold boot to agent ready, each on a different kernel build (`boot_journey` in the file). The 680, 40 and 8 ms values are kernel start to PID 1 on the corresponding builds. The series are not subtractable: they start and end at different points, and they come from different builds. Of the 112 ms total, about 95 ms is Apple's Virtualization.framework configure and start, 8 ms is the kernel boot to PID 1, and 0.4 ms is PID 1 to agent ready. The source does not break down every remaining millisecond.

On that Linux machine, the container to host copy was 209 MB per second against 56 MB per second for Docker Engine. A 1 gigabyte (GB) bind-mount write was 1467 MB per second against 819 MB per second, and a read was 3851 MB per second against 1307 MB per second. A three-layer build with no cache took 1113 ms against 1723 ms.

On Windows, `docker exec … true` took 57 ms against 89 ms. A 200 MB container to host copy ran at 255 MB per second against 40 MB per second.

The Linux and Windows figures use the `docker` CLI, so they include its start. On that Linux machine, the CLI alone took 185 to 190 ms in the WSL 2 distro. The macOS 2.55 ms uses the engine API and excludes the CLI. Linux also has an engine-only measurement: a lifecycle of four curl calls took 33 to 47 ms, of which the engine was about 10 ms and curl plus jq about 35 ms, and an exec took 17 ms, of which the engine was about 1 ms (`bench/ubuntu-2026-10-26.md`). Most of the 188 ms is therefore the CLI, not the engine. The source records no separate engine-only figure for Windows. Different harnesses measured the macOS and Linux API figures, so do not subtract them.

## What Kiri does not claim

Linux has a clear loss. Published-port throughput was 10.3 gigabit per second (Gbit/s) for Kiri and 100.7 Gbit/s for Docker Engine. Kiri relays published ports in user space. The difference is visible for a bulk transfer through a published port.

The published host-to-container figure is not valid. Before the fix, the agent held pending input in a 4 mebibyte (MiB) buffer and dropped the rest. In the Linux run, 1.2 MB of a 200 MB stream arrived. The source does not explain the 1.2 MB. In the Windows run, 2.9 MB of 200 MB arrived. The current source replaces the drop with a 4 MiB window: the guest buffers at most that much, and the host blocks the client instead (`crates/kiri-proto/src/lib.rs:37-40`). A fixed branch measured 200 MB per second with all bytes, but that result is not in the main table. Separately, `docker exec` took 187 ms against 224 ms for Docker Engine and 57 ms for nerdctl, a Docker-compatible CLI for containerd.

## The repository in brief

`Cargo.toml` defines a workspace with `members = ["crates/*", "xtask"]` and Rust edition 2024, across 8 members (`Cargo.toml:1-9`). The version in the manifest is `0.0.0`, because a release takes its version from its tag, not from the manifest (`Cargo.toml:5-8`).

| Member | One-line job |
|--------|--------------|
| `kiri` | the `kiri` binary: daemon, Docker API, CLI, desktop window and benchmark tool |
| `kiri-vmm` | boots the guest VM with Apple's Virtualization.framework |
| `kiri-init` | the guest PID 1, agent and container runtime |
| `kiri-proto` | host to guest wire protocol; encode writes into a caller-owned buffer and decode borrows, so steady-state traffic does not allocate (`crates/kiri-proto/src/lib.rs:3-5`) |
| `kiri-image` | Open Container Initiative (OCI) image references, registry client, blob store and archives |
| `kiri-share-proto` | wire protocol between `kiri share` and the Kiri Share edge, the remote service at `edge.runkiri.com` that terminates the tunnel |
| `kiri-win` | the Windows side: Docker API on a named pipe, carried into WSL 2, and the desktop window |
| `xtask` | the build tasks |

The release profile sets `lto = "fat"`, `codegen-units = 1`, `panic = "abort"` and `strip = "debuginfo"` (`Cargo.toml:20-27`). `01-architecture.md` gives the full structure and the ownership of each subsystem.

## The documentation set

22 documents: this overview and 21 below.

| Document | The question it answers |
|----------|-------------------------|
| [README.md](README.md) | What is this set? |
| [01-architecture.md](01-architecture.md) | How do the parts fit together? |
| [02-cli-dispatch.md](02-cli-dispatch.md) | How does `kiri` decide the path of a call? |
| [03-daemon-lifecycle.md](03-daemon-lifecycle.md) | How does the daemon manage the VM? |
| [04-docker-engine-api.md](04-docker-engine-api.md) | How does Kiri answer the Docker Engine API? |
| [05-engine-container-model.md](05-engine-container-model.md) | How does Kiri track containers and images? |
| [06-guest-wire-protocol.md](06-guest-wire-protocol.md) | What is the message format between host and guest? |
| [07-vm-boot.md](07-vm-boot.md) | How does the VM cold boot in 112 ms? |
| [08-guest-pid1.md](08-guest-pid1.md) | What does the agent do as PID 1? |
| [09-container-start.md](09-container-start.md) | How does one `clone3` become a running container? |
| [10-networking-and-domains.md](10-networking-and-domains.md) | How do networks and local names work? |
| [11-images-and-registries.md](11-images-and-registries.md) | How are images pulled, stored and pushed? |
| [12-storage-and-binds.md](12-storage-and-binds.md) | How does storage work? |
| [13-builds-and-buildkit.md](13-builds-and-buildkit.md) | How does `docker build` run through BuildKit? |
| [14-native-window.md](14-native-window.md) | What does the window show? |
| [15-share.md](15-share.md) | How does `kiri share` publish a port or a container? |
| [16-kubernetes-and-machines.md](16-kubernetes-and-machines.md) | How do Kubernetes and Linux machines work? |
| [17-windows-wsl.md](17-windows-wsl.md) | How does the Windows front end reach the engine in WSL 2? |
| [18-security-model.md](18-security-model.md) | What are the trust boundaries? |
| [19-build-test-release.md](19-build-test-release.md) | How is Kiri built, tested and released? |
| [20-library-integration.md](20-library-integration.md) | How can another program embed or drive the engine? |

**Aha:** The main decision is the absence of three processes. There is no runc, no shim and no dockerd (`README.md:305-308`). In the VM, the agent is PID 1, and it is the container runtime. It starts a container with one `clone3` call that enters the new namespaces and the container's control group (cgroup) together, with `CLONE_INTO_CGROUP` (`docs/development.md:116-120`). Overlayfs is mounted over the layers that are already unpacked on an ext4 data disk. The agent then calls `pivot_root`, sets capabilities and installs a secure computing mode (seccomp) filter. Networking uses hand-written rtnetlink and nf_tables messages. No separate runtime process, no shim process and no second daemon sit between the agent and the container.

```mermaid
flowchart TD
    REQ["daemon sends create and start"] --> CLONE["clone3 with CLONE_INTO_CGROUP"]
    CLONE --> NS["new namespaces and the container cgroup"]
    NS --> ROOT["pivot_root onto overlayfs layers"]
    ROOT --> SEC["capabilities and seccomp filter"]
    SEC --> RUN["exec the container entrypoint"]
```

This decision gives a 2.55 ms macOS start and a structural 0 MB shim; `bench/results.json` puts the OrbStack shim at 7.9 MB. Kiri must implement what runc and a shim would provide. The known-issues list records the parts that do not work (`docs/features.md:211-259`). `09-container-start.md` follows the full sequence.

## Source map

| Source path | What it gives |
|-------------|---------------|
| `README.md:94-107` | the problem, the name and the headline claims |
| `README.md:202-308` | the published benchmarks and the How Kiri Works section |
| `docs/features.md:1-171`, `:211-259` | platforms, feature list, known issues |
| `docs/development.md:50-123` | the architecture in brief and the crate layout |
| `bench/results.json` | macOS numbers, run counts, boot series and caveats |
| `bench/ubuntu-2026-10-26.md` | six-engine Linux comparison, engine-only table and the published-port loss |
| `bench/windows-2026-10-25.md` | Windows comparison and the host to container caveat |
| `crates/kiri-vmm/src/process.rs:1-3,121-140` | the Linux agent as a host process |
| `crates/kiri-proto/src/lib.rs:1-40` | frame format, no-allocation encode path and the input window |
| `crates/kiri-init/src/linux/dns.rs:1-12` | the embedded DNS server |
| `Cargo.toml` | workspace members, edition and release profile |

## What to read next

Read [01-architecture.md](01-architecture.md) for the parts and their ownership. [07-vm-boot.md](07-vm-boot.md) and [09-container-start.md](09-container-start.md) explain the 112 ms and 2.55 ms mechanisms. [08-guest-pid1.md](08-guest-pid1.md) covers the agent loop and its DNS and DHCP work. [03-daemon-lifecycle.md](03-daemon-lifecycle.md) and [06-guest-wire-protocol.md](06-guest-wire-protocol.md) give the request path in full. Read [18-security-model.md](18-security-model.md) before you run an untrusted image, and [19-build-test-release.md](19-build-test-release.md) before you build from source.
