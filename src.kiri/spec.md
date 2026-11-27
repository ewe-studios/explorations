# src.kiri -- Spec

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Rust/src.kiri/kiri`
- **Repository:** `https://github.com/libracoder/kiri`
- **Language:** Rust, edition 2024
- **License:** Apache-2.0 (the name and logo are not licensed)

## What This Project Is

Kiri is a small, fast container runtime for macOS, Windows and Linux. It
speaks the Docker Engine API, so the existing `docker` command line tool,
Compose and buildx work against it. On macOS it owns one Linux virtual
machine. On Linux it runs containers on the host kernel. On Windows the
engine runs in WSL 2.

## Explored Projects

| Project | Documentation |
|---------|---------------|
| `kiri` | [`kiri/markdown/README.md`](kiri/markdown/README.md) |

## Documentation Goal

One reader should be able to understand the whole runtime end to end: the
command line, the daemon, the Docker Engine API, the guest wire protocol, the
virtual machine, the guest PID 1, container start, networking, images,
storage, builds, the window, Share, Kubernetes, the Windows side, the
security model, and the build and test system.

A second goal is a clear answer to one question: can Kiri be used as a
library that a Rust program calls, and is it on crates.io?

## Build

```bash
cd /Volumes/Outside/Dev/explorations
python3 build.py src.kiri/kiri
```

## Resume Point

The work is complete. All 21 documents are written, reviewed and built. See
the completion record in [`kiri/spec.md`](kiri/spec.md) for the source
revision and the checks that were run.
