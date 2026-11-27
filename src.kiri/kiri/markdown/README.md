---
title: Kiri Documentation
---

# Kiri Documentation

Kiri is a small, fast container runtime for macOS, Windows and Linux, written
in Rust. It serves the Docker Engine API, so the `docker` command line tool,
Compose and buildx work without change. This set of twenty-two documents
explains the whole system from the command line to the code inside the guest,
and records the plan for an embeddable library.

## The system at a glance

```mermaid
flowchart TD
    CLI["docker CLI or kiri command"] --> SOCK["Unix socket docker.sock"]
    SOCK --> DAEMON["kiri daemon"]
    DAEMON --> API["Docker Engine API handler"]
    API --> ENGINE["container engine state"]
    ENGINE --> LINK["guest link"]
    LINK --> GUEST["guest agent as PID 1"]
    GUEST --> CONT["container process"]
    DAEMON --> STORE["image store"]
```

On macOS the guest link is a socket pair over Apple Virtualization.framework.
On Linux it is a local socket to the agent process. On Windows a named pipe
and `wsl.exe` carry the same calls into WSL 2. Documents 03 to 09 follow this
path one stage at a time.

## Where to start

| You want to | Read |
|-------------|------|
| Know what Kiri is and what it costs | [00-overview.md](00-overview.md) |
| Understand the shape of the code | [01-architecture.md](01-architecture.md) |
| Follow one request from the shell to a process | [02-cli-dispatch.md](02-cli-dispatch.md), [04-docker-engine-api.md](04-docker-engine-api.md), [06-guest-wire-protocol.md](06-guest-wire-protocol.md), [09-container-start.md](09-container-start.md) |
| Use Kiri as a library, or decide not to | [20-library-integration.md](20-library-integration.md) |
| Plan an embeddable library that runs containers | [21-library-design.md](21-library-design.md) |
| Work on the guest or the kernel | [07-vm-boot.md](07-vm-boot.md), [08-guest-pid1.md](08-guest-pid1.md), [09-container-start.md](09-container-start.md) |
| Work on images or networking | [10-networking-and-domains.md](10-networking-and-domains.md), [11-images-and-registries.md](11-images-and-registries.md) |
| Audit the security boundary | [18-security-model.md](18-security-model.md) |

## The documents

| Document | The question it answers |
|----------|-------------------------|
| [00-overview.md](00-overview.md) | What is Kiri, which problem does it solve, and which numbers does it claim? |
| [01-architecture.md](01-architecture.md) | How are the eight workspace members split, and why? |
| [02-cli-dispatch.md](02-cli-dispatch.md) | How does one `kiri` command decide what to run? |
| [03-daemon-lifecycle.md](03-daemon-lifecycle.md) | How does the daemon start, own state, bind its socket and stop? |
| [04-docker-engine-api.md](04-docker-engine-api.md) | How is the Docker Engine API served over a Unix socket? |
| [05-engine-container-model.md](05-engine-container-model.md) | How does the engine track containers, persist them and wake waiters? |
| [06-guest-wire-protocol.md](06-guest-wire-protocol.md) | How do the host and the guest exchange messages, and how is the protocol versioned? |
| [07-vm-boot.md](07-vm-boot.md) | How is the Linux virtual machine started on macOS, and run as a process on Linux? |
| [08-guest-pid1.md](08-guest-pid1.md) | What does the guest PID 1 do, and how does its loop work? |
| [09-container-start.md](09-container-start.md) | How does one `clone3` call become a container? |
| [10-networking-and-domains.md](10-networking-and-domains.md) | How do the bridge, DNS, published ports and local domains work? |
| [11-images-and-registries.md](11-images-and-registries.md) | How is a reference turned into verified blobs in the store? |
| [12-storage-and-binds.md](12-storage-and-binds.md) | Where does container data live, and how does a host path enter the guest? |
| [13-builds-and-buildkit.md](13-builds-and-buildkit.md) | How does `docker build` reach BuildKit through Kiri? |
| [14-native-window.md](14-native-window.md) | How is the window built on three platforms with no user interface framework? |
| [15-share.md](15-share.md) | How does `kiri share 3000` carry a local port to the internet? |
| [16-kubernetes-and-machines.md](16-kubernetes-and-machines.md) | How does one command start Kubernetes, and what is a Linux machine? |
| [17-windows-wsl.md](17-windows-wsl.md) | How does the Windows side carry the API into WSL 2? |
| [18-security-model.md](18-security-model.md) | Which boundaries exist, and which are honestly absent? |
| [19-build-test-release.md](19-build-test-release.md) | How is the code built, tested, packaged and released? |
| [20-library-integration.md](20-library-integration.md) | Can Kiri be called as a library, and is it on crates.io? |
| [21-library-design.md](21-library-design.md) | How would we build an embeddable library that runs containers, and what do we reuse? |

## How the set is layered

```mermaid
flowchart LR
    A["Access layer 02 and 04"] --> B["Host layer 03 and 05"]
    B --> C["Link layer 06 and 07"]
    C --> D["Guest layer 08 and 09"]
    B --> E["Features 10 to 17"]
    A --> F["Cross-cutting 18 to 20"]
    D --> F
    E --> F
```

Read left to right to follow one request. Jump straight to a feature layer
when you need that feature only.

## The short answer on library use

Kiri is not on crates.io. Every workspace member sets `publish = false`, and
the `kiri` crate is a program with no `lib.rs`. Four other crates are real
libraries: `kiri-image`, `kiri-proto`, `kiri-share-proto` and `kiri-vmm`. A
Rust program can take them from the Git repository, pinned to a tag. To
control containers, a program runs `kiri daemon` and speaks the Docker Engine
API to its socket. Full detail and examples are in
[20-library-integration.md](20-library-integration.md).

## How to read one document

Each document has the same shape:

- A thesis in the first paragraph
- Source paths and line numbers for every implementation claim
- Real code, copied from the source
- At least two Mermaid diagrams
- An **Aha** paragraph that explains a non-obvious design decision
- A source map, and links to the next documents

## Rebuild the HTML

```bash
cd /Volumes/Outside/Dev/explorations
python3 build.py src.kiri/kiri
```

The script needs Python 3.12 or later and no other package. It writes
`src.kiri/kiri/html/` and copies `styles.css` on the first run. Open
`src.kiri/kiri/html/index.html` in a browser.

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Rust/src.kiri/kiri`
- **Repository:** `https://github.com/libracoder/kiri`
- **License:** Apache-2.0. The name and logo are not covered by the license.
- **Revision read:** commit `7df2881`, 27 November 2026
