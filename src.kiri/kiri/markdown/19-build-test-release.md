---
title: Build, Test and Release
---
# Build, Test and Release

The release process is public and can be repeated from this repository, but the signing keys are not. A release is a signed tag, a checkout of that tag, and the scripts anyone can read and run. The private repository holds workflows and credentials.

## A release is a tag and a checkout

`RELEASES.md:17-37` gives four steps. A maintainer signs a tag `vX.Y.Z`. The private release repository checks out this repository at that tag with a read-only key. It runs `cargo xtask guest`, `cargo xtask release` and `cargo xtask dmg` on the Mac, `cargo xtask msi` on Windows, and `scripts/ci/linux-build.sh` then `packaging/linux/test-host.sh` on Linux. The version goes live, in the update feeds and website, when all three builds are up.

The Mac order works: `release` builds the app. `host` builds and signs the binary. `app` runs `host`, builds the bundle and signs it. `release` runs `app`, so it builds and signs the app, then makes the tarball and update feed. `pack` makes the tarball and feed from an app already built. `dmg` packs an app already built into a disk image and signs the image, not the app. The order is `guest`, `release`, `dmg`; `release` creates the app that `dmg` uses. Notarization runs inside `release` when `KIRI_NOTARY_PROFILE` is set; `dmg` never notarizes.

`RELEASES.md` says the maintainer signs the tag, but it does not say annotated or lightweight, or how the signature is checked. A signed Git tag is normally an annotated tag made with `git tag -s` and checked with `git tag -v`; treat that as the usual Git meaning, not a fact stated here. The read-only key is a repository checkout credential. The source does not say whether it is a deploy key or a token. It is separate from the signing, upload and notarization credentials.

The private repository makes one change to the checkout: it sets the version line in `Cargo.toml` from the tag (`RELEASES.md:20-23`).

## Build profiles

Three profiles in `Cargo.toml:20-40` cover development, fast feature builds and shipping builds.

```toml
[profile.release]
opt-level = 3
lto = "fat"
codegen-units = 1
panic = "abort"
# Debug info goes, function names stay: crash reports' backtraces
# (`crate::diag`) then name the functions instead of bare addresses.
strip = "debuginfo"
```

`lto = "fat"` gives one Link Time Optimization (LTO) pass over the whole program, and `codegen-units = 1` gives the optimizer one unit. `panic = "abort"` removes unwinding tables, and `strip = "debuginfo"` removes debug information but keeps the symbol table. Crash reports from the diagnostics module `crate::diag` need function names, not line tables (`Cargo.toml:25-27`).

```toml
[profile.fast]
inherits = "release"
lto = "off"
codegen-units = 16
incremental = true
```

The `Cargo.toml` comment says a fast rebuild takes seconds instead of a minute and a half, and the binary is bigger and a little slower (`Cargo.toml:29-37`). The `[profile.dev]` entry sets `panic = "abort"` only (`Cargo.toml:39-40`). No `[profile.test]` override exists. Cargo ignores the panic setting for the test profile, so `cargo test` still unwinds.

Prerequisites: Rust with edition 2024 support (Rust 1.85 or later); the `aarch64-unknown-linux-musl` and `x86_64-unknown-linux-musl` targets (musl is a small C library); Zig 0.17.0, installed by the build scripts; the Xcode command-line tools for `codesign`, `iconutil`, `sips`, `swift` and `xcrun`; Python 3; `dmgbuild` 1.6.7, installed by xtask; WiX 5 with the UI and Util extensions 5.0.2; and a Docker engine. The source pins no Rust, Xcode or Python version and gives no disk-space figure.

## xtask

`xtask` is a small Rust program in the workspace (`xtask/Cargo.toml:1-11`). `.cargo/config.toml` makes `cargo xtask <task>` run it. `CARGO_MANIFEST_DIR` is the `xtask` manifest directory; the code takes its parent as the repository root (`xtask/src/main.rs:155-159`).

| Task | Arguments | Effect and output |
| --- | --- | --- |
| `guest` | `--arch` | Builds `kiri-init` into `guest/out/initramfs.cpio`. |
| `kernel` | `--arch` | Builds `guest/out/Image` or the compressed x86 kernel `guest/out/x86_64/bzImage`. |
| `disk` | none | Makes the sparse (holes take no space) 64 GiB ext4 (fourth extended filesystem) template `guest/out/data.img`. |
| `host` | `--arch` | Builds `target/release/kiri`, or `target/<triple>/release/kiri`; signs it on macOS. |
| `all` | `--arch` | Runs `guest`, then `host`; it does not build the kernel or disk. |
| `app` | `--arch` | Builds and signs `target/Kiri.app` or `target/intel/Kiri.app`. |
| `app-lite` | `--arch` | Builds `target/lite/Kiri.app` or `target/intel/lite/Kiri.app`, with no Docker Command Line Interface (CLI). |
| `app-dev` | optional feature | Builds the fast app into `target/dev/Kiri Dev.app` or `target/dev/Kiri <Feature>.app`; always Arm64. |
| `dmg` | `--arch` | Packs the built app into `target/Kiri-<version>-arm64.dmg` or `target/Kiri-<version>-x86_64.dmg`, and signs the image. |
| `release` | `--arch` | Runs `app`, then makes `target/Kiri-<version>-arm64.tar.gz` and the update feed `target/latest-mac-arm64.json`; Intel uses `-x86_64`. |
| `sign` | `--arch` | Signs the app already built. |
| `pack` | `--arch` | Makes the tarball and feed from the app already built. |
| `linux` | `--arch amd64` | Builds into `target/linux/release` or `target/linux-x86_64/release`. |
| `linux-dev` | `--arch amd64` | The same with the fast profile, into `target/linux/fast` or `target/linux-x86_64/fast`. |
| `windows` | `--arch x86_64\|arm64` | Builds `target/kiri-windows-x86_64` or `target/kiri-windows-aarch64`; runs on the Windows host. |
| `windows-dev` | `--arch` | The same bundle with a debug `kiri-win.exe`. |
| `msi` | `--arch` | Runs `windows`, then builds `target/Kiri-<version>-x86_64.msi` or `target/Kiri-<version>-arm64.msi` and its feed. |
| `msi-pack` | `--arch` | Builds only the Microsoft Software Installer (MSI) from the existing bundle. |
| `docker-win-arm64` | none | Builds the arm64 `docker.exe` from source and checks its pin. |

With no `--arch`, `guest`, `kernel`, `host`, `app`, `app-lite`, `dmg`, `release`, `sign` and `pack` select Arm64, even on an Intel Mac; pass `--arch x86_64` there to build natively. `app-dev` uses Arm64 and ignores `--arch`. `linux` with no `--arch` builds Arm64; `--arch amd64` or `x86_64` builds x86-64. Windows with no `--arch` builds x86-64 (`xtask/src/main.rs:78-83`, `317-320`, `354-363`). On a Linux host, the Mac tasks still target macOS; `linux` builds Linux.

`arch.guest_out` maps Arm64 to `guest/out` and Intel to `guest/out/x86_64`. A Rust target triple names the CPU, vendor and operating system. `arch.host_bin` maps a native build to `target/<profile>/kiri` and a cross-build to `target/<triple>/<profile>/kiri`. `arch.app_dir` gives the four folders: Kiri, Lite, Intel and Intel Lite (`xtask/src/main.rs:107-145`). Arm64 is also `aarch64` or `arm64`; Intel is `x86_64`, `amd64` or `intel`. A feature name for `app-dev` must be lower-case letters and digits, not `dev` (`xtask/src/main.rs:180-185`).

## The guest kernel

The kernel task runs one container. `karch` is `KARCH=arm64` or `KARCH=x86_64`; `cache` is `kiri-kbuild:/build` or `kiri-kbuild-x86_64:/build`; `src` and `out` are the source and output paths (`xtask/src/main.rs:245-269`). Excerpt:

```rust
run(Command::new("docker").args([
    "run", "--rm",
    "-e", "DEBIAN_FRONTEND=noninteractive",
    "-e", karch,
    "-v", cache,
    "-v", &format!("{}:/src:ro", src.display()),
    "-v", &format!("{}:/out", out.display()),
    "debian:trixie", "sh", "/src/build.sh",
]))?;
```

A Docker-compatible engine is required. Kiri's own daemon can serve it, because it speaks the Docker API; `DOCKER_CONTEXT=kiri` points the build at it (`docs/development.md:7-8`). `guest/kernel` is read-only at `/src`, and the output folder is at `/out`.

`guest/kernel/build.sh` builds Linux 6.18.58 by default (`guest/kernel/build.sh:8`). When the cached tree is incomplete, it downloads `linux-6.18.58.tar.xz` from `cdn.kernel.org` over a secure connection (`guest/kernel/build.sh:19`). The script has no checksum or signature check for that tarball; `scripts/ci/kernel-source.sh` also downloads it without one.

Ten patches apply in numeric order. Their filenames are `0001-virtio-pci-poll-reset-with-hrtimer-sleep.patch`, `0002-virtio-net-big-tcp-as-gso.patch`, `0003-fuse-create-owner-readable.patch`, `0004-gro-frag-list-gso-size.patch`, `0005-binfmt-elf-hwcap3-only-when-set.patch`, `0006-fsnotify-events-from-the-host.patch`, `0007-arm64-vdso-both-hash-tables.patch`, `0008-virtiofs-caller-owner.patch`, `0009-virtiofs-chown-and-cache.patch` and `0010-overlayfs-no-btime.patch`. They cover virtio polling, packet segmentation, FUSE (Filesystem in Userspace), virtiofs (a shared filesystem over virtio), GRO (Generic Receive Offload), binfmt (binary format handlers), fsnotify (file-event notifications), arm64 tables and overlayfs (an overlay filesystem). The script reverse-applies the cached set first (`guest/kernel/build.sh:21-32`).

The configuration starts from `allnoconfig` with `kiri.config` as the answer file, so every option not listed is off (`guest/kernel/build.sh:39`). It then checks each listed `=y` option, and exits when one is missing (`guest/kernel/build.sh:41-44`). Excerpt:

```sh
for line in $(grep -E '^CONFIG_[A-Z0-9_]+=y' "$config"); do
  grep -qx "$line" .config || { echo "MISSING: $line"; missing=1; }
done
[ "$missing" = 0 ] || { echo "some options were not applied" >&2; exit 1; }
```

The `kiri.config` comment says each line must earn its place, because boot time is spent per enabled initcall, a kernel start-up call (`guest/kernel/kiri.config:1-2`). It is about 10 MB (`docs/development.md:106`). `CONFIG_RD_GZIP=n` is set because the initial RAM filesystem (initramfs) is uncompressed (`guest/kernel/kiri.config:48-50`). The guest loads no modules; all drivers are built in. Intel builds remove the Arm platform lines, add `kiri-x86_64.config`, and make a `bzImage` (`guest/kernel/build.sh:34-38`, `46-48`). `CONFIG_RELOCATABLE=y` is required, because Virtualization.framework refuses a non-relocatable `bzImage` (`guest/kernel/kiri-x86_64.config:8-11`).

## The guest initramfs

The guest task builds `kiri-init` for musl with the release profile (`xtask/src/main.rs:217-225`). Excerpt:

```rust
run(Command::new(env!("CARGO"))
    .current_dir(root)
    .env("CARGO_TARGET_X86_64_UNKNOWN_LINUX_MUSL_LINKER", "rust-lld")
    .args(["build", "--release", "-p", "kiri-init", "--target", target]))?;
```

The x86-64 linker variable is set here. Arm64 gets the same `rust-lld` from `[target.aarch64-unknown-linux-musl]` in `.cargo/config.toml`.

The task writes a copy in and out (cpio) archive in the `newc` format; its `init` entry becomes Process Identifier 1 (PID 1), and each call writes one directory, device or file entry (`xtask/src/main.rs:1082-1141`). Excerpt:

```rust
for dir in ["dev", "proc", "sys", "run", "tmp", "etc"] {
    cpio.dir(dir);
}
// The kernel opens /dev/console for PID 1 before any filesystem is mounted.
cpio.char_dev("dev/console", 0o600, 5, 1);
cpio.file("init", 0o755, &init);
```

`kiri-init` runs as PID 1 through the kernel command line (`crates/kiri/src/guest.rs:180`):

```rust
let mut cmdline = String::from("console=hvc0 rdinit=/init panic=-1 rcupdate.rcu_expedited=1 swiotlb=noforce");
```

The kernel unpacks the initramfs and runs `/init` as PID 1 before it mounts a root filesystem. That file is the static `kiri-init` binary.

## The macOS app

The `app` task builds the host binary, then assembles `Contents/MacOS/kiri`, the resources, the guest files and the CLI tools (`xtask/src/main.rs:760-862`). `Contents/Resources` holds `LICENSE`, `NOTICE`, `KERNEL_SOURCE_OFFER.md`, `guest/Image` or `bzImage`, `initramfs.cpio`, `data.img.tgz`, `bin/docker`, `bin/cli-plugins/` and `Kiri.icns`. `data.img.tgz` is a sparse tar of the 64 GiB `data.img`; the task makes it and Kiri unpacks it on first boot (`xtask/src/main.rs:785-788`).

Signing starts with the helper binaries, then the main binary and the app, with `crates/kiri/kiri.entitlements`:

```xml
<key>com.apple.security.virtualization</key>
<true/>
```

Virtualization.framework refuses to start a virtual machine without this entitlement (`xtask/src/main.rs:302-306`). The identity is a `Developer ID Application:` name from `security find-identity`, or `KIRI_SIGN_IDENTITY`. A real identity signs with the hardened runtime (`--options runtime`) and a timestamp. An ad hoc signature uses `-`, has neither, and runs only on the build Mac (`xtask/src/main.rs:925-949`).

Notarization needs a profile made with `xcrun notarytool store-credentials`, named by `KIRI_NOTARY_PROFILE` (`xtask/src/main.rs:985-987`). Here `arch` and `lite` are the build architecture and the Lite flag, `app` is the bundle path, `profile` is the profile name, and `dmg(...)` builds the image. Excerpt from `sign_app`:

```rust
let dmg = dmg(root, app, arch, lite)?;
run(Command::new("xcrun").args(["notarytool", "submit"]).arg(&dmg).args(["--keychain-profile", profile, "--wait"]))?;
run(Command::new("xcrun").args(["stapler", "staple"]).arg(&dmg))?;
run(Command::new("xcrun").args(["stapler", "staple"]).arg(app))?;
```

`dmgbuild` 1.6.7 builds the Disk Image (DMG) and writes the Finder settings from a throwaway virtual environment (`xtask/src/main.rs:991-1021`).

`app-dev` draws a banded icon and rewrites the Mach object (Mach-O) `LC_UUID`. macOS keeps the Local Network permission against the executable's Universally Unique Identifier (UUID). `restamp_uuid` changes only the 16 UUID bytes (`xtask/src/macho.rs:18-43`).

## The Linux packages

`packaging/linux/build.sh` takes a binary folder, an output folder, an architecture, an optional CLI folder and an optional window binary (`packaging/linux/build.sh:3-13`). It needs `dpkg-deb` for Debian Package (deb) files and `rpmbuild` for Red Hat Package Manager (rpm) files.

**Kiri** brings the Docker CLI, Compose (the multi-container tool) and buildx (Docker's build plugin), so `docker run` works after install; **Kiri Lite** is the engine alone (`packaging/README.md:15-19`).

| Package | Contents | Install paths |
| --- | --- | --- |
| `kiri-lite` deb and rpm | engine only | `/usr/bin/kiri`, `/usr/bin/kiri-init`, `/usr/lib/systemd/system/kiri.service`, `/usr/share/polkit-1/actions/dev.kiri.host-access.policy`, `/usr/lib/NetworkManager/conf.d/kiri.conf` |
| `kiri` deb and rpm | engine, Docker CLI, Compose, buildx | plus `/usr/libexec/kiri/bin/docker`, `/usr/libexec/kiri/docker`, `/usr/libexec/kiri/cli-plugins/` |
| `kiri` x86-64 full | the same, plus the window | plus `/usr/lib/kiri/kiri-window`, `/usr/share/applications/kiri.desktop`, icons, AppStream metadata |
| `kiri-ui` Arch Linux | the window only | `/usr/lib/kiri/kiri-window`, launcher and icons |

Per architecture: `kiri_<version>_amd64.deb`, `kiri-lite_<version>_amd64.deb`, `kiri-<version>-1.x86_64.rpm`, `kiri-lite-<version>-1.x86_64.rpm`; `kiri_<version>_arm64.deb`, `kiri-lite_<version>_arm64.deb`, `kiri-<version>-1.aarch64.rpm`, `kiri-lite-<version>-1.aarch64.rpm`. Eight files in all when both packaging tools are present. The window goes only into the full package for the build machine's architecture. Packaging ships it in the x86-64 full package; the arm64 full package has the engine and CLI, no window (`packaging/README.md:8-13`, `68-74`).

`postinst` creates the `kiri` group and reloads NetworkManager (`packaging/linux/deb/postinst:57-64`). It does not start the engine; the window's Allow access button, a PolicyKit (polkit) action, or `kiri host-access` with a user name, does. `host-access` grants that user access to the socket and enables the service; run `sudo kiri host-access "$USER"` from your own shell, where `$USER` is your name, or name the user from a root shell: `sudo kiri host-access alice` (`crates/kiri/src/hostaccess.rs:1-4`, `130`).

The full package offers its Docker CLI through `update-alternatives` (Debian's command-link manager) at priority 10, only when the slot is free (`packaging/linux/deb/postinst:10-14`, `79-90`). Compose and buildx follow the same rule, and a trigger rechecks the plugin folders. `prerm` stops the engine, the window and any open `kiri` command; `postrm` keeps data on remove and deletes it on purge (`packaging/linux/deb/prerm:8-27`, `postrm:5-24`).

The rpm spec mirrors this with `%pre`, `%post`, `%preun` and `%postun`; plugin linking lives in `%posttrans` and the file triggers (`packaging/linux/rpm/kiri.spec:104-229`).

Excerpt from the systemd unit (`packaging/linux/kiri.service:16-34`):

```ini
ExecStart=/usr/bin/kiri daemon
Environment=KIRI_SOCKET=/run/kiri/docker.sock
Environment=KIRI_SOCKET_GROUP=kiri
Environment=HOME=/var/lib/kiri-daemon
Delegate=yes
LimitNPROC=infinity
LimitCORE=infinity
TasksMax=infinity
KillMode=mixed
```

A post-start command links `/var/run/docker.sock` when nothing else owns it, and a post-stop command removes the link if it is still Kiri's (`packaging/linux/kiri.service:35-53`).

The NetworkManager file keeps Kiri's bridges and veths (virtual Ethernet links) unmanaged; `kv` and `kx` match veths, and `kiri*` matches the bridges (`packaging/linux/kiri-nm.conf:12-14`). Control-group delegation lets the daemon make its containers' cgroups (Linux control groups) (`kiri.service:20-21`). Members of the `kiri` group can run containers as root, through the socket's group ownership.

The Arch Linux `PKGBUILD` builds only the window, `kiri-ui`, with `--features window` (`packaging/arch/PKGBUILD:1-47`). `scripts/ci/linux-build.sh` builds both architectures with zig, fetches the pinned CLI tools, builds the window when `libwebkit2gtk-4.1-dev` is present, and writes up to eight packages, when both packaging tools are present, plus `SHA256SUMS-linux` (`scripts/ci/linux-build.sh:20-51`). `packaging/linux/test-host.sh` installs them on a systemd host and runs containers through them; a build that does not install and run is not released (`RELEASES.md:30-33`).

## Windows

`cargo xtask windows` runs on the Windows host, not inside the Windows Subsystem for Linux (WSL), and refuses other hosts (`xtask/src/main.rs:416-425`). It calls `wsl.exe` to run `scripts/windows-engine.sh` inside the default distribution; that script builds the Linux musl `kiri` and `kiri-init`, not Windows binaries. `scripts/kiri-linux.sh` also runs in WSL and builds the Alpine archive. `kiri-win.exe` and `bin/kiri.exe` are built by Cargo on the Windows host (`xtask/src/main.rs:432-495`).

The bundle at `target/kiri-windows-x86_64` holds `kiri`, `kiri-init`, `kiri-linux.tar.gz`, `bin/docker.exe`, `bin/kiri.exe`, `bin/cli-plugins/`, `install.sh`, `kiri.ps1`, `setup-tools.ps1`, `kiri-admin.ps1`, `LICENSE`, `NOTICE` and `kiri-win.exe`. `kiri` is the Linux engine for WSL, `bin/kiri.exe` is the Windows `kiri` command, and `kiri-win.exe` runs setup and updates. `kiri-win.exe` is built last, with a manifest of the Secure Hash Algorithm 256-bit (SHA-256) of every file that setup uses or runs.

`cargo xtask msi` builds the Microsoft Software Installer (MSI) with WiX 5 (Windows Installer XML), from `installer/windows/kiri.wxs` (`xtask/src/main.rs:603-696`). It is per-user, writes to `%LOCALAPPDATA%\Kiri`, and needs no administrator rights. WiX takes `$(Name)` and `$(Manufacturer)` from the source and `$(Version)` from the build.

Both MSIs share one `UpgradeCode`, so either replaces the other. The output is `target/Kiri-<version>-x86_64.msi` or `target/Kiri-<version>-arm64.msi`, with `target/latest-windows-x86_64.json` or `target/latest-windows-arm64.json`.

Kiri's setup installs WSL if needed, imports the engine into WSL, and puts the Docker CLI on the PATH per user. `kiri-linux.tar.gz` is the Alpine filesystem WSL imports, with the static binaries and `kiri-start`, the script that launches the daemon (`scripts/kiri-linux.sh:1-12`).

`RELEASES.md:54-55` says Authenticode, Microsoft's code-signing scheme, is being set up. Until it is in place the MSI is unsigned, so the Windows signing certificate is planned, not current. SmartScreen, Windows' warning screen, asks before the unsigned MSI runs.

## The test system

`tests/e2e.sh` drives a running `kiri daemon` through the real `docker` CLI, with context `kiri` by default (`tests/e2e.sh:1-20`). The manual describes it as about 350 checks (`docs/development.md:134`). Each check is one `t` or `code` call:

```sh
t NAME EXPECTED COMMAND...      # output contains EXPECTED
code NAME EXPECTED_EXIT CMD...  # exit status equals EXPECTED_EXIT
```

`t` runs the command under a 60-second alarm. A registry that answers Hypertext Transfer Protocol (HTTP) 429 gets at most two retries (`tests/e2e.sh:66-94`). A failure prints what was wanted and what came back, then calls `kiri_guard`.

`SOAK=600 tests/e2e.sh` runs every check, then 600 container runs while it watches for leaks (`docs/development.md:59`; `tests/e2e.sh`'s header shows 500 as another example). There is no default: unset or 0 skips it (`tests/e2e.sh:2628`). The soak measures daemon and guest resources before and after five kinds of start, with slack of 16 file descriptors and 32 MiB (`tests/e2e.sh:2628-2679`).

`K8S=1 tests/e2e.sh` adds the Kubernetes section: start k3s (a small Kubernetes distribution), deploy nginx (a web server), check service Domain Name System (DNS) and a LoadBalancer (a service with an external address), stop, resume and delete (`tests/e2e.sh:2526-2553`).

The helpers in `tests/lib/` cover images and regressions. `images.sh` fetches images without Docker Hub, from `public.ecr.aws/docker/library` with `mirror.gcr.io/library` as fallback, then retags them (`tests/lib/images.sh:30-44`, `77-120`). `regressions.sh` maps a check to its bug through `kiri_guard` (`tests/lib/regressions.sh:10-15`).

`check-regressions.py` checks the regression table, and `check-images.py` checks the image list. `tests/regressions.tsv` has 374 lines and 370 entries; the other four are comments. Each entry is a check name, a tab, an issue number such as `#621`, a tab, and what broke (`tests/regressions.tsv:1-5`). A failing listed check prints the issue and the old symptom; the scripts job checks that every name still exists. Other helpers are `pty-run.py` for terminals, `registry-certs.sh` for two test roots, and `tar-empty-numbers.py` for empty tar fields.

```mermaid
flowchart TD
  U[Unit tests in the Rust crates] --> I[Integration scripts per feature]
  I --> E[End to end suite through the docker CLI about 350 checks]
  E --> K[Soak mode SOAK n runs watch for leaks]
  E --> P[Platform tests]
  P --> L[Linux host test in a privileged container]
  P --> W[Windows bundle test and WSL shape test]
  P --> G[Upgrade test from one version to the next]
  P --> V[Version 6 conformance suite]
  P --> C[Client tests for container libraries and buildx]
```

## The platform tests

**`tests/linux-host.sh`** proves the Linux host mode, with the engine in a privileged container (`tests/linux-host.sh:1-20`).

**`tests/finder-mount.sh`** proves the `~/Kiri` mount never covers user files (`tests/finder-mount.sh:1-14`).

**`tests/stress.sh`** proves the #621 and #622 race fixes under concurrent starts (`tests/stress.sh:1-40`).

**`tests/kiri-start.sh`** proves the `kiri-start` launcher starts one daemon from four starts (`tests/kiri-start.sh:1-16`).

**`tests/upgrade.sh`** proves data survives an engine switch byte for byte (`tests/upgrade.sh:1-20`).

**`tests/usb.sh`** proves Universal Serial Bus (USB) passthrough through the daemon and guest stack (`tests/usb.sh:1-14`).

**`tests/wsl.sh`** proves the Windows bundle installs and starts in a WSL-like container (`tests/wsl.sh:1-16`).

**`tests/wsl-shape.sh`** proves the #624 DNS fixes with a WSL resolver shape (`tests/wsl-shape.sh:1-22`).

**`tests/ipv6-conformance.sh`** proves Internet Protocol version 6 (IPv6) behavior against Docker's documentation and moby's tests (`tests/ipv6-conformance.sh:1-25`).

**`tests/testcontainers-api.py`** proves the Application Programming Interface (API) choices Testcontainers (a test-container library) and buildx need (`tests/testcontainers-api.py:1-9`).

**`tests/disk-grow.py`** proves disk growth preserves data across a restart (`tests/disk-grow.py:1-9`).

**`tests/kill-during-start.py`** proves kill, stop and removal work during a start (`tests/kill-during-start.py:1-12`).

**`tests/lifecycle-status.py`** proves idempotent start and stop, and exit before a zero-timeout stop, a stop with timeout 0 (`tests/lifecycle-status.py:1-3`).

**`tests/start-stall.sh`** proves a slow volume fill does not stall the engine (`tests/start-stall.sh:1-31`).

**`tests/hardlink-image.py`** proves the loader keeps a hard link, for #302 (`tests/hardlink-image.py:1-4`).

**`tests/archive-directory-contents.py`** proves archive naming and long names follow Docker (`tests/archive-directory-contents.py:1-10`).

**`tests/layer-image.py`** proves the unpacker handles unusual layers (`tests/layer-image.py:1-20`).

**`tests/oci-image.py`** proves Open Container Initiative (OCI) layouts load or fail correctly (`tests/oci-image.py:1-3`).

## Continuous Integration (CI)

| Workflow | Trigger | What it runs |
| --- | --- | --- |
| `Tests` | Pull request opened, synchronized, reopened, labeled or unlabeled | Scoped jobs: unit, Windows build, Mac build, script checks, page scan, and end-to-end with the `run-tests` label |
| `UI tests` | Pull request, and push to `main` | Translation check and page tests in headless Chrome |
| `Speed` | Pull request | Builds `main` and the change, runs them side by side, compares speed |
| `Linux Benchmark` | Release published, or manual | Kiri against Docker Engine, report and JavaScript Object Notation (JSON) artifact |
| `CodeQL` (GitHub's scanner) | Pull request, push to `main`, weekly | CodeQL for Actions, JavaScript and TypeScript, Python and Rust |

`Tests` is scoped. A `scope` job reads the change with `scripts/ci/tests-scope.py` and says which jobs it starts (`tests.yml:71-111`). The script comes from `main`'s copy when `main` has it, so a pull request cannot decide that it needs no tests (`tests.yml:93-99`). The workflow uses `pull_request`, never `pull_request_target`, with a read-only token and no secrets (`tests.yml:46-49`).

The quick jobs are `unit`, `cargo test --workspace --exclude kiri-init --locked` then `kiri-init`'s tests as root (`tests.yml:112-138`); `windows-build`, `cargo check` for Windows (`tests.yml:140-150`); `mac-build`, unit tests and a virtual-machine report (`tests.yml:152-200`); `scripts`, shell and Python checks plus the CI scripts' tests (`tests.yml:202-250`); and `page-scan`, the scanner that reads added window-page lines for new addresses and network calls (`tests.yml:259-276`).

The long `e2e-linux` job runs only with the `run-tests` label (`tests.yml:278-312`). It builds a static engine with the fast profile, starts it as a Linux host does, then runs `tests/e2e.sh` with `KIRI_TEST_STRICT=1` and `tests/stress.sh`, both as root.

`UI tests` runs `scripts/i18n-check.py --since HEAD^1` and `scripts/ui-test.py` (`ui-tests.yml:10-41`). `Speed` builds both sides in containers and runs `scripts/perf-run.sh` with `scripts/perf.py`; speed limits come from `main`'s copy (`perf.yml:1-13`, `64-79`). `Linux Benchmark` runs `scripts/bench-linux-docker.py` against Docker Engine (`benchmark.yml:1-63`). `CodeQL` uses `build-mode: none`, so no fork code executes (`codeql.yml:17-52`).

## Aha: the build is public, the keys are private

The private repository has no source. It checks out a tag, changes the version line in `Cargo.toml`, and runs the scripts here. `RELEASES.md:24-33` says:

> It runs the scripts in this repository, the same ones anyone can read and run:
> - Mac: `cargo xtask guest`, `cargo xtask release` and `cargo xtask dmg` ... then Apple's notarization (`xcrun notarytool`)
> - Windows: `cargo xtask msi` ...
> - Linux: `scripts/ci/linux-build.sh` ... then `packaging/linux/test-host.sh`, which installs them on Ubuntu and Fedora and runs containers through them. A build that doesn't install and run isn't released.

The secret inputs are the Apple Developer ID, the Windows certificate once Authenticode is in place, the upload token and the notarization credentials. The read-only checkout key is a separate repository credential. Apple's credentials cannot live on public CI, which runs code from anyone who opens a pull request (`RELEASES.md:8-15`).

A build cannot hide a step in the source it builds: every compile, patch, package script and test command is a file here, visible at the tag. A person can check out the same tag, read what will run, and run it. `RELEASES.md:61-66` says:

> Everything that builds a release is in `xtask/`, `scripts/` and `packaging/`, so you can build the same tag yourself ... Builds aren't byte-for-byte reproducible yet, so your files won't match ours bit for bit. Making the Linux packages reproducible is planned.

That sentence names the main build directories, not every input. Kernel configs are in `guest/kernel`, the MSI source in `installer/windows`, profiles in `Cargo.toml`, and tests in `tests`. The Docker CLI, Compose and buildx are downloads pinned in `cli_pins.rs`; the kernel tarball comes from `cdn.kernel.org`.

The guarantee is not bit-for-bit equality; it is readable steps and signed artifacts. The Mac app is signed with the Developer ID and notarized by Apple. Every Linux release has `SHA256SUMS-linux`, and Kiri checks each update's SHA-256 against the feed (`RELEASES.md:47-59`). The MSI is unsigned until Authenticode is ready.

An attacker has three paths: change a public file, change the private workflow, or steal a signing key. A changed file changes the commit the tag signs, so it is visible. The private workflow has no source of its own and runs the public scripts, so a change there is a change to the release process itself. A stolen key can sign anything, so the signature is only as strong as the key's custody.

```mermaid
flowchart TD
  A[Maintainer signs tag vX.Y.Z] --> B[Private release repository checks out this repository at the tag]
  B --> C[The one change is the version line in Cargo.toml]
  C --> D[Mac build: cargo xtask guest, release and dmg]
  C --> E[Windows build: cargo xtask msi]
  C --> F[Linux build: scripts ci linux-build.sh]
  D --> G[Apple notarization with xcrun notarytool]
  G --> H[Upload to download.runkiri.com]
  E --> H
  F --> I[Install and run tests on Ubuntu and Fedora]
  I --> H
  H --> J[Publish all update feeds and update the website]
```

## Source map

| Area | Source |
| --- | --- |
| Profiles and task dispatch | `Cargo.toml:20-40`, `xtask/src/main.rs:42-207` |
| Guest, kernel and disk tasks | `xtask/src/main.rs:217-292`, `guest/kernel/build.sh:1-53` |
| MSI, app, release, DMG and notarization | `xtask/src/main.rs:642-1080` |
| End-to-end suite and helpers | `tests/e2e.sh:1-20`, `66-94`, `2526-2553`, `2628-2700`, `tests/lib/` |
| Regression list | `tests/regressions.tsv:1-374` |
| Linux packaging | `packaging/linux/build.sh`, `packaging/linux/deb/`, `packaging/linux/rpm/kiri.spec` |
| Windows bundle and MSI | `xtask/src/main.rs:411-696`, `installer/windows/kiri.wxs:1-274` |
| CI workflows | `.github/workflows/tests.yml`, `ui-tests.yml`, `perf.yml`, `benchmark.yml`, `codeql.yml` |

## What to read next

- [Overview](00-overview.md) puts the build outputs in the whole system.
- [Architecture](01-architecture.md) shows how the kernel, guest and host fit together.
- [Virtual Machine Boot](07-vm-boot.md) follows the kernel command line into the guest.
- [Guest Process Identifier 1](08-guest-pid1.md) explains what `kiri-init` does as PID 1.
- [Images and Registries](11-images-and-registries.md) covers the image formats.
- [Kubernetes and Machines](16-kubernetes-and-machines.md) covers the `K8S=1` checks.
- [Windows and WSL](17-windows-wsl.md) covers the Windows bundle.
- [Security Model](18-security-model.md) covers signing and trust.
- [Library Integration](20-library-integration.md) covers the Testcontainers checks.
