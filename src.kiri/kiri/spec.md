# Kiri -- Spec

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Rust/src.kiri/kiri`
- **Repository:** `git@github.com:libracoder/kiri.git`
- **Language:** Rust, edition 2024, Cargo resolver 3
- **Version:** a checkout builds `0.0.0`; a release takes its version from the tag `vX.Y.Z`
- **License:** Apache-2.0. The "Kiri" name and logo are not covered.
- **Size:** 199 Rust files, about 171,700 lines, 8 workspace members
- **Author:** the Kiri project (`libracoder`), open source under Apache-2.0

## What This Project Is

Kiri is a small container runtime written in Rust. It serves the Docker
Engine API on a local socket, so `docker`, Compose and buildx work without
change. On macOS the runtime owns one Linux virtual machine, booted with
Apple's Virtualization.framework and a custom 10 MB kernel. On Linux the
containers run on the host kernel. On Windows the engine runs inside WSL 2.
The guest has no `runc`, no shim and no `dockerd`. A ~900 KB Rust program is
PID 1 and starts each container with one `clone3` call.

## Documentation Goal

A reader should be able to explain and locate every part of the system:

1. The purpose, the measured numbers, and the claim behind each number
2. The crate split, and the reason for each boundary
3. The command line dispatcher and its per-platform differences
4. The daemon: state, socket, start, stop and cleanup
5. The Docker Engine API server and its protocol limits
6. The container model held in memory and on disk
7. The guest wire protocol, its framing and its version rules
8. The virtual machine boot path on macOS, and the process path on Linux
9. The guest PID 1 loop and every service it runs
10. Container start: namespaces, cgroup, root file system, seccomp
11. Networking: bridge, DNS, ports, local domains
12. Images: reference parsing, registry client, blob store, unpack
13. Storage, bind mounts, volumes and disk reclaim
14. Builds through BuildKit and the `docker build` choice
15. The native window on three platforms
16. Share: the tunnel protocol and the client
17. Kubernetes and Linux machines
18. The Windows side and WSL 2
19. The security model and its honest limits
20. Build, test, release and packaging
21. Library use: what is possible, what is not, and why
22. A plan for an embeddable library, with the scope, the reuse map and the risks

## Document Scope

| File | Covers | Main sources |
|------|--------|--------------|
| `00-overview.md` | What Kiri is, the problem, platforms, numbers | `README.md`, `docs/features.md`, `bench/results.json` |
| `01-architecture.md` | Workspace, crates, processes, layers | every `Cargo.toml`, `docs/development.md` |
| `02-cli-dispatch.md` | `kiri` command parsing and subcommands | `crates/kiri/src/main.rs`, `docker.rs`, `flavor.rs`, `run.rs`, `images.rs`, `doctor.rs`, `diag/`, `storage_cli.rs`, `registry_cli.rs`, `scan_cli.rs`, `domains_cli.rs`, `update.rs`, `vm_cli.rs`, `tools.rs`, `cli_pins.rs` |
| `03-daemon-lifecycle.md` | Daemon state, socket, stop and start | `daemon/mod.rs`, `caller.rs`, `appwatch.rs`, `stale.rs`, `boot.rs`, `flavor.rs`, `daemon/daemon_json.rs` |
| `04-docker-engine-api.md` | HTTP server, routing, streaming, events | `daemon/http.rs`, `daemon/api.rs`, `daemon/filters.rs`, `daemon/ops.rs`, `daemon/watch.rs`, `daemon/health.rs` |
| `05-engine-container-model.md` | Container records, lifecycle, memory | `daemon/engine.rs`, `daemon/top.rs`, `daemon/logfile.rs`, `daemon/storage.rs`, `daemon/names.rs`, `daemon/vmcpu.rs` |
| `06-guest-wire-protocol.md` | Framing, message set, versions, flow | `crates/kiri-proto/src/lib.rs`, `daemon/vmlink.rs`, `guest.rs`, `guest/disk.rs` |
| `07-vm-boot.md` | Virtualization.framework, vsock, Linux process mode | `crates/kiri-vmm/src/*.rs`, `boot.rs` |
| `08-guest-pid1.md` | PID 1 loop, boot, services | `crates/kiri-init/src/linux/mod.rs`, `pid1.rs`, `agent.rs`, `dns.rs`, `net.rs`, `netlink.rs`, `firewall.rs`, `relay.rs`, `usage.rs`, `swap.rs`, `localtime.rs`, `roots.rs`, `fsnotify.rs` |
| `09-container-start.md` | `clone3`, namespaces, cgroup, layers, exec | `crates/kiri-init/src/linux/container.rs`, `layers.rs`, `copy.rs`, `seccomp.rs`, `cgroup.rs`, `inroot.rs`, `fsview.rs`, `transport.rs`, `tarnum.rs`, `devices.rs`, `disk.rs`, `trim.rs`, `volmount.rs`, `hostopts.rs`, `usb.rs` |
| `10-networking-and-domains.md` | Bridge, ports, DNS, domains, NFS | `daemon/network.rs`, `ports.rs`, `dns.rs`, `domains.rs`, `tls.rs`, `vmnet.rs`, `nfs.rs`, `proxy.rs`, `hostetc.rs`, `binds.rs`, `bridge.rs`, `hostrelay.rs`, `hostaccess.rs` |
| `11-images-and-registries.md` | References, pulls, pushes, store | `crates/kiri-image/src/*.rs` |
| `12-storage-and-binds.md` | Volumes, binds, copy, reclaim | `daemon/storage.rs`, `daemon/volumes.rs`, `daemon/rofs.rs`, `daemon/treecopy.rs`, `daemon/localtime.rs`, `daemon/hostroots.rs`, `storage_cli.rs`, `usb/` |
| `13-builds-and-buildkit.md` | BuildKit endpoints and builder choice | `daemon/builder.rs`, `daemon/grpc.rs`, `daemon/mirror.rs`, `builds.rs`, `buildwith.rs`, `build_share_key.rs` |
| `14-native-window.md` | Web view windows and terminal | `ui/mod.rs`, `ui/mac.rs`, `ui/gtk.rs`, `ui/assemble.rs`, `ui/index.html`, `ui/xterm/`, `ui/term.rs`, `ui/termwire.rs`, `ui/sni.rs`, `ui/lang.rs`, `ui/compose.rs`, `ui/composetech.rs`, `ui/needs.rs`, `ui/usage.rs`, `ui/detail.rs`, `ui/k8s.rs`, `ui/sharing.rs`, `ui/logins.rs`, `ui/weblogin.rs`, `ui/brands.rs`, `ui/linux.rs`, `ui/macsetup.rs`, `ui/hub.rs`, `ui/recheck.rs`, `ui/lastlogs.rs`, `ui/k8s_items.rs` |
| `15-share.md` | Tunnel protocol, attestation, client | `crates/kiri-share-proto/src/*.rs`, `share.rs` |
| `16-kubernetes-and-machines.md` | k3s, kubeconfig, machines | `k8s.rs`, `kubeconfig.rs`, `machine.rs` |
| `17-windows-wsl.md` | Named pipe, bridge, WSL, MSI setup | `crates/kiri-win/src/*.rs`, `wsl.rs`, `setup_win.rs`, `crates/kiri-win/build.rs` |
| `18-security-model.md` | Boundaries, seccomp, trust, redaction | `daemon/access.rs`, `daemon/seccomp.rs`, `daemon/seccomp_names.rs`, `daemon/seccomp/*`, `diag/redact.rs`, `hostroots.rs`, `update.rs`, `crates/kiri-share-proto/src/attest.rs` |
| `19-build-test-release.md` | xtask, tests, CI, packaging | `xtask/src/*.rs`, `tests/`, `.github/workflows/`, `packaging/`, `installer/`, `scripts/` |
| `20-library-integration.md` | Crate-by-crate library answer | every `Cargo.toml`, every `lib.rs`, `main.rs` files |
| `21-library-design.md` | Plan for an embeddable container library | the library answer, the scope cut, the reuse map, the milestones |

## Tasks

| Phase | Task | Status |
|-------|------|--------|
| 1 | Create spec.md | DONE |
| 2 | Write 00-overview.md | DONE |
| 3 | Write 01-architecture.md | DONE |
| 4 | Write 02-cli-dispatch.md | DONE |
| 5 | Write 03-daemon-lifecycle.md | DONE |
| 6 | Write 04-docker-engine-api.md | DONE |
| 7 | Write 05-engine-container-model.md | DONE |
| 8 | Write 06-guest-wire-protocol.md | DONE |
| 9 | Write 07-vm-boot.md | DONE |
| 10 | Write 08-guest-pid1.md | DONE |
| 11 | Write 09-container-start.md | DONE |
| 12 | Write 10-networking-and-domains.md | DONE |
| 13 | Write 11-images-and-registries.md | DONE |
| 14 | Write 12-storage-and-binds.md | DONE |
| 15 | Write 13-builds-and-buildkit.md | DONE |
| 16 | Write 14-native-window.md | DONE |
| 17 | Write 15-share.md | DONE |
| 18 | Write 16-kubernetes-and-machines.md | DONE |
| 19 | Write 17-windows-wsl.md | DONE |
| 20 | Write 18-security-model.md | DONE |
| 21 | Write 19-build-test-release.md | DONE |
| 22 | Write 20-library-integration.md | DONE |
| 23 | Write 21-library-design.md | DONE |
| 24 | Write README.md | DONE |
| 25 | Grandfather review of every document | DONE |
| 26 | Fresh-reader review of every document, then fix every gap | DONE |
| 27 | Build HTML with `python3 build.py src.kiri/kiri`, and the parent index | DONE |

## Build System

```bash
cd /Volumes/Outside/Dev/explorations
python3 build.py src.kiri/kiri
```

The script uses only the Python 3.12 standard library. It reads
`markdown/*.md`, writes `html/*.html`, and adds the navigation bar, the
Mermaid loader and the theme toggle. It copies `styles.css` on the first run.

## Quality Requirements

The ten Iron Rules of
[`documentation_directive.md`](../../markdown_engineering/documentation_directive.md)
apply without exception:

1. Real source snippets and source path references
2. The thesis in the first paragraph of each section
3. ASD-STE100 Simplified Technical English, one idea per sentence
4. Two or more Mermaid diagrams per document, each true to the code
5. Visual assets that add information
6. HTML that builds with navigation and a theme toggle
7. Relative cross-references between documents
8. File and line references for implementation claims
9. At least one Aha moment
10. Index, breadcrumbs, previous and next buttons

Additional rules for this project:

- Spell out every abbreviation where it is first used in each document.
- Do not call a function, type or flag by a name the code does not use.
- Do not write a claim that the code does not support.
- Each document passes the grandfather review and the fresh-reader review.

## Expected Outcome

A reader who finishes all twenty-one documents can:

- Trace one `docker run` from the shell to a running process and back
- Explain each crate boundary and what would break if it moved
- Describe the security boundary of a container on each platform
- Decide whether Kiri fits a use case, including library use
- Find any source file in one step from the documentation

## Completion Record

The set is complete. The facts below record what was built and how it was
checked.

| Item | Value |
|------|-------|
| Source revision read | `7df2881e47f19d263e2b5442904fc19e8f1672d8` |
| Source position | `v0.2.2-247-g7df2881`, 247 commits after tag `v0.2.2` |
| Documents written | 22, plus the README index |
| Total words | about 121,100 |
| HTML pages | 23 (22 pages plus `index.html`) |
| Mermaid diagrams | at least 2 in every document, 2 in the README |
| Automated check | every `path:line` reference resolves, and every declaration line in a code block exists verbatim in the source |
| Fresh-reader gate | every document was read by a fresh agent with no source access; every gap it named was fixed by the document's writer or shown to be wrong from the source |
| Library answer | no crates.io publication; four crates usable from Git or path; the three program crates cannot be called as libraries |

## Resume Point

All tasks are DONE. To rebuild the HTML after an edit, run the build command
above. To re-check a document against the source, compare every name, number
and flow with the cited file and line. Do not mark a change complete on the
strength of a build alone.
