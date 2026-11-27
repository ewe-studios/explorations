---
title: Build, Test and Release
---
# Build, Test and Release

The release process is public and can be repeated from this repository, but the signing keys are not. A release is a tag, a checkout of that tag, and the same scripts anyone can read and run. The private release repository holds only workflows and keys.

## A release is a tag and a checkout

`RELEASES.md:17-37` gives four steps. A maintainer signs a tag `vX.Y.Z`. The private release repository checks out this repository at that tag with a read-only key. It runs `cargo xtask guest`, `cargo xtask release` and `cargo xtask dmg` on the Mac, `cargo xtask msi` on Windows, and `scripts/ci/linux-build.sh` then `packaging/linux/test-host.sh` on Linux. The version goes live, in the update feeds and on the website, when all three builds are up.

The private repository makes one change to the checkout: it sets the version line in `Cargo.toml` from the tag (`RELEASES.md:20-23`).

The five public workflows in `.github/workflows/` receive no secret and run no release or signing job; they test pull requests and the native window's page, and run the speed, benchmark and CodeQL checks.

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

`lto = "fat"` gives one Link Time Optimization (LTO) pass over the whole program, and `codegen-units = 1` gives the optimizer one unit. `panic = "abort"` removes unwinding tables, and `strip = "debuginfo"` removes debug information but keeps the symbol table.

Crash reports, from the diagnostics module `crate::diag`, need function names, not line tables. That is why debug information goes and symbols stay (`Cargo.toml:25-27`).

The `fast` profile inherits the release profile, then trades code quality for rebuild speed (`Cargo.toml:29-37`):

```toml
[profile.fast]
inherits = "release"
lto = "off"
codegen-units = 16
incremental = true
```

The `Cargo.toml` comment states the trade: optimized, on every core, incremental, so a rebuild takes seconds instead of a minute and a half.

The `[profile.dev]` entry sets `panic = "abort"` only, so local panics abort too (`Cargo.toml:39-40`).

## xtask

`xtask` is a small Rust program in the workspace (`xtask/Cargo.toml:1-11`). `.cargo/config.toml` makes `cargo xtask <task>` run it. The program takes the task from the first argument and the repository root from `CARGO_MANIFEST_DIR` (`xtask/src/main.rs:155-159`):

```rust
fn main() -> ExitCode {
    let task = std::env::args().nth(1).unwrap_or_default();
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).parent().unwrap().to_path_buf();
    let arch = Arch::from_args();
```

`Arch::from_args` accepts `--arch x86_64`, `--arch amd64` or `--arch intel`; without one it selects Arm64 (`xtask/src/main.rs:78-83`). The Mac tasks use it. `linux` reads its own `--arch amd64` or `--arch x86_64` (`xtask/src/main.rs:317-320`). Windows uses `WinArch`, where `--arch arm64` selects Arm64 and no argument selects x86-64 (`xtask/src/main.rs:354-363`).

| Task | Arguments | Effect and output |
| --- | --- | --- |
| `guest` | `--arch` | Builds `kiri-init` into `guest/out/initramfs.cpio`. |
| `kernel` | `--arch` | Builds `guest/out/Image` or `guest/out/x86_64/bzImage`. |
| `disk` | none | Makes the sparse 64 GiB ext4 template `guest/out/data.img`. |
| `host` | `--arch` | Builds and signs `target/release/kiri`, or `target/<triple>/release/kiri`. |
| `all` | `--arch` | Runs `guest`, then `host`; it does not build the kernel or disk. |
| `app` | `--arch` | Builds `target/Kiri.app` or `target/intel/Kiri.app` after `host`. |
| `app-lite` | `--arch` | Builds `target/lite/Kiri.app` or `target/intel/lite/Kiri.app`, with no Docker Command Line Interface (CLI). |
| `app-dev` | optional feature | Builds the fast app into `target/dev/Kiri Dev.app` or `target/dev/Kiri <Feature>.app`. |
| `dmg` | `--arch` | Packs the built app into `target/Kiri-<version>-arm64.dmg` or `target/Kiri-<version>-x86_64.dmg`. |
| `release` | `--arch` | Makes `target/Kiri-<version>-arm64.tar.gz` and `target/latest-mac-arm64.json`, the update feed; Intel uses `-x86_64`. |
| `sign` | `--arch` | Signs the app already built. |
| `pack` | `--arch` | Makes the tarball and feed from the app already built. |
| `linux` | `--arch amd64` | Builds into `target/linux/release` or `target/linux-x86_64/release`. |
| `linux-dev` | `--arch amd64` | The same build with the fast profile, into `target/linux/fast` or `target/linux-x86_64/fast`. |
| `windows` | `--arch x86_64\|arm64` | Builds `target/kiri-windows-x86_64` or `target/kiri-windows-aarch64` on Windows in the Windows Subsystem for Linux (WSL). |
| `windows-dev` | `--arch` | The same bundle with a debug `kiri-win.exe`. |
| `msi` | `--arch` | Runs `windows`, then builds `target/Kiri-<version>-x86_64.msi` or `-arm64.msi` and its feed. |
| `msi-pack` | `--arch` | Builds only the Microsoft Software Installer (MSI) from the existing bundle. |
| `docker-win-arm64` | none | Builds the arm64 `docker.exe` from source and checks its pin. |

`arch.guest_out` maps Arm64 to `guest/out` and Intel to `guest/out/x86_64` (`xtask/src/main.rs:107-115`). `arch.host_bin` maps a native build to `target/<profile>/kiri` and a cross-build to `target/<triple>/<profile>/kiri` (`xtask/src/main.rs:120-123`). `arch.app_dir` gives the four app folders: Kiri, Lite, Intel and Intel Lite (`xtask/src/main.rs:138-145`). `host` signs only the binary; `sign` signs a built app. Arm64 is also named `aarch64` or `arm64`; Intel is `x86_64`, `amd64` or `intel`.

A feature name for `app-dev` must be lower-case letters and digits, not `dev` (`xtask/src/main.rs:180-185`). The copy gets `dev.kiri.app.<feature>`, its own engine and `~/.kiri-<feature>` (`xtask/src/main.rs:870-875`).

## The guest kernel

The kernel task runs one container (`xtask/src/main.rs:245-269`):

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

The cache volume is `kiri-kbuild:/build` on Arm64 and `kiri-kbuild-x86_64:/build` on Intel (`xtask/src/main.rs:248-251`). `karch` names the kernel architecture for the container. `guest/kernel` is read-only at `/src`, and the output folder is at `/out`. A Docker engine is required; Kiri itself works (`docs/development.md:7-8`).

`guest/kernel/build.sh` builds Linux 6.18.58 by default (`guest/kernel/build.sh:8`). It installs the C compiler, flex, bison, bc, OpenSSL headers, libelf, dwarves, curl, xz and python3 (`guest/kernel/build.sh:17`).

Ten patches apply in numeric order. The script reverse-applies the cached set first, so the tree stays clean (`guest/kernel/build.sh:21-32`). Their topics include virtio reset polling, packet segmentation, FUSE and virtiofs ownership, GRO fragments, binfmt, host fsnotify events, arm64 kernel tables and overlayfs time.

The configuration starts from `allnoconfig` with `kiri.config` as the answer file, so every option not listed is off (`guest/kernel/build.sh:39`). The script then checks that every listed `=y` option reached `.config`, and stops on a dependency error (`guest/kernel/build.sh:41-44`):

```sh
for line in $(grep -E '^CONFIG_[A-Z0-9_]+=y' "$config"); do
  grep -qx "$line" .config || { echo "MISSING: $line"; missing=1; }
done
```

Each line earns its place, because boot time is spent per enabled initcall (`guest/kernel/kiri.config:1-2`). The result is a kernel of about 10 MB (`docs/development.md:106`). `CONFIG_RD_GZIP=n` is set because the initramfs is uncompressed (`guest/kernel/kiri.config:48-50`). The guest loads no modules; all drivers are built in.

Intel builds remove the Arm platform lines, add `kiri-x86_64.config`, and make a `bzImage` (`guest/kernel/build.sh:34-38`, `46-48`). The Intel config sets `CONFIG_RELOCATABLE=y`, because Virtualization.framework refuses a non-relocatable `bzImage` (`guest/kernel/kiri-x86_64.config:8-11`).

`scripts/ci/guest-cache.sh` caches the kernel and disk by a Secure Hash Algorithm 256-bit (SHA-256) key (`scripts/ci/guest-cache.sh:20-28`).

## The guest initramfs

The guest task builds `kiri-init` for musl with the release profile (`xtask/src/main.rs:217-225`):

```rust
run(Command::new(env!("CARGO"))
    .current_dir(root)
    .env("CARGO_TARGET_X86_64_UNKNOWN_LINUX_MUSL_LINKER", "rust-lld")
    .args(["build", "--release", "-p", "kiri-init", "--target", target]))?;
```

The linker variable is set here, not in `.cargo/config.toml`, so the Linux and Windows builds keep their own linker (`xtask/src/main.rs:219-221`). The binary is static and small, about 900 KB (`docs/development.md:112-114`).

The task writes a copy in and out (cpio) archive in the `newc` format (`xtask/src/main.rs:1082-1141`). Each call writes one directory, device or file entry (`xtask/src/main.rs:228-237`):

```rust
for dir in ["dev", "proc", "sys", "run", "tmp", "etc"] {
    cpio.dir(dir);
}
// The kernel opens /dev/console for PID 1 before any filesystem is mounted.
cpio.char_dev("dev/console", 0o600, 5, 1);
cpio.file("init", 0o755, &init);
```

The archive is uncompressed on purpose: it is small, and the kernel skips decompression.

`kiri-init` becomes Process Identifier 1 (PID 1) through the kernel command line (`crates/kiri/src/guest.rs:180`):

```rust
let mut cmdline = String::from("console=hvc0 rdinit=/init panic=-1 rcupdate.rcu_expedited=1 swiotlb=noforce");
```

The kernel unpacks the initramfs and runs `/init` as PID 1 before it mounts any root filesystem. That file is the static `kiri-init` binary.

## The macOS app

The `app` task builds the host binary, then assembles `Contents/MacOS/kiri`, the resources, the guest files and the CLI tools (`xtask/src/main.rs:760-862`). `Contents/Resources` holds `LICENSE`, `NOTICE`, `KERNEL_SOURCE_OFFER.md`, `guest/Image` or `bzImage`, `initramfs.cpio`, `data.img.tgz`, `bin/docker`, `bin/cli-plugins/`, and `Kiri.icns`. The 64 GiB disk template is a sparse tarball (`xtask/src/main.rs:785-788`).

`Info.plist` sets the bundle identifier `dev.kiri.app` and the minimum system version `14.0` (`xtask/src/main.rs:832-855`).

Signing is inside out. The helper binaries are signed first, then the main binary and the app, with `crates/kiri/kiri.entitlements`. That file contains one key:

```xml
<key>com.apple.security.virtualization</key>
<true/>
```

Virtualization.framework refuses to start a virtual machine without this entitlement (`xtask/src/main.rs:302-306`). The `sign` helper adds the hardened runtime and a secure timestamp when the identity is a real Developer ID. An ad hoc signature, written `-`, gets neither (`xtask/src/main.rs:937-949`). The identity comes from `KIRI_SIGN_IDENTITY` or the keychain (`xtask/src/main.rs:925-935`). A fast build is always ad hoc: it is never notarized, and a timestamp asks Apple's server.

Notarization runs only when `KIRI_NOTARY_PROFILE` names a credential profile (`xtask/src/main.rs:985-987`):

```rust
let dmg = dmg(root, app, arch, lite)?;
run(Command::new("xcrun").args(["notarytool", "submit"]).arg(&dmg).args(["--keychain-profile", profile, "--wait"]))?;
run(Command::new("xcrun").args(["stapler", "staple"]).arg(&dmg))?;
run(Command::new("xcrun").args(["stapler", "staple"]).arg(app))?;
```

The Disk Image (DMG) is drag-to-install: Kiri on the left, an Applications shortcut on the right, an arrow between them. `dmgbuild` 1.6.7 writes the Finder settings directly, from a throwaway virtual environment (`xtask/src/main.rs:991-1021`).

`app-dev` draws a banded icon and rewrites the Mach object (Mach-O) `LC_UUID`. macOS keeps the Local Network permission against the executable's Universally Unique Identifier (UUID). `restamp_uuid` changes only the 16 UUID bytes (`xtask/src/macho.rs:18-43`).

## The Linux packages

`packaging/linux/build.sh` takes a binary folder, an output folder, an architecture, an optional CLI folder and an optional window binary (`packaging/linux/build.sh:3-13`). It needs `dpkg-deb` for Debian Package (deb) files and `rpmbuild` for Red Hat Package Manager (rpm) files (`packaging/linux/build.sh:203-214`).

Two flavours carry the same meaning everywhere. **Kiri** brings the Docker CLI, Compose and buildx, so `docker run` works after install; **Kiri Lite** is the engine alone (`packaging/README.md:15-19`).

| Package | Contents | Install paths |
| --- | --- | --- |
| `kiri-lite` deb and rpm | engine only | `/usr/bin/kiri`, `/usr/bin/kiri-init`, `/usr/lib/systemd/system/kiri.service`, `/usr/share/polkit-1/actions/dev.kiri.host-access.policy`, `/usr/lib/NetworkManager/conf.d/kiri.conf` |
| `kiri` deb and rpm | engine, Docker CLI, Compose, buildx | plus `/usr/libexec/kiri/bin/docker`, `/usr/libexec/kiri/docker`, `/usr/libexec/kiri/cli-plugins/` |
| `kiri` x86-64 full | the same, plus the window | plus `/usr/lib/kiri/kiri-window`, `/usr/share/applications/kiri.desktop`, `/usr/share/icons/hicolor/`, `/usr/share/metainfo/dev.kiri.Kiri.metainfo.xml` |
| `kiri-ui` Arch Linux | the window only | `/usr/lib/kiri/kiri-window`, `/usr/share/applications/kiri.desktop`, `/usr/share/icons/hicolor/` |

Names follow `kiri_<version>_<arch>.deb` and `kiri-<version>-1.<arch>.rpm`, with the same set for `kiri-lite` (`packaging/README.md:8-13`).

`postinst` creates the `kiri` group and reloads NetworkManager (`packaging/linux/deb/postinst:57-64`). It does not start the engine; the window's Allow access button or `sudo kiri host-access $USER` does (`packaging/linux/deb/postinst:65-67`). An upgrade restarts a running engine (`packaging/linux/deb/postinst:70-77`).

The full package offers its Docker CLI through `update-alternatives` at priority 10, only when the slot is free (`packaging/linux/deb/postinst:10-14`, `79-90`).

A real file, or a link another package made, stays. Compose and buildx follow the same rule, and a trigger rechecks the plugin folders (`packaging/linux/deb/postinst:32-42`). `prerm` stops the engine, the window and any open `kiri` command (`packaging/linux/deb/prerm:8-27`). `postrm` keeps data on remove and deletes it on purge, after unmounting anything under `/var/lib/kiri` (`packaging/linux/deb/postrm:5-24`).

The rpm spec mirrors this, with `%pre`, `%post`, `%preun` and `%postun` (`packaging/linux/rpm/kiri.spec:104-154`, `231-244`). Plugin linking lives in `%posttrans`, a package-manager hook, and the file triggers, so Docker's own plugins keep winning (`packaging/linux/rpm/kiri.spec:176-229`).

The systemd unit sets the socket, the group, the state folder and control-group delegation (`packaging/linux/kiri.service:16-22`):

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

It sets infinite process, core and task limits, because containers inherit them, and `KillMode=mixed` so nothing outlives the engine (`packaging/linux/kiri.service:22-34`). A post-start command links `/var/run/docker.sock` when nothing else owns it; a post-stop command removes the link if it is still Kiri's (`packaging/linux/kiri.service:35-42`). The unit is installed, not enabled (`packaging/linux/kiri.service:52-53`).

The NetworkManager file keeps Kiri's bridges and veths unmanaged (`packaging/linux/kiri-nm.conf:12-14`):

```ini
[device-kiri]
match-device=interface-name:kiri*,interface-name:kv?????????????,interface-name:kx??????????*
managed=0
```

Without it, container starts run dispatcher scripts that Fedora rejects (`packaging/linux/kiri-nm.conf:1-8`). The `kv` and `kx` patterns match veths, and `kiri*` matches the bridges. State is in `/var/lib/kiri-daemon` mode 0700, and images and containers are in `/var/lib/kiri` mode 0710 (`packaging/README.md:50-53`). Members of the `kiri` group can run containers as root, through the socket's group ownership.

The Arch Linux `PKGBUILD` builds only the window, `kiri-ui`, with `--features window` (`packaging/arch/PKGBUILD:1-47`).

`scripts/ci/linux-build.sh` builds both architectures with zig, fetches the pinned CLI tools, builds the window when `libwebkit2gtk-4.1-dev` is present, and writes eight packages, from two flavours, two formats and two architectures, plus `SHA256SUMS-linux` to `target/packages` (`scripts/ci/linux-build.sh:20-51`). On a Mac, `scripts/ci/linux-packages.sh` runs it in an arm64 Debian container (`scripts/ci/linux-packages.sh:13-22`). `packaging/linux/test-host.sh` installs the packages on a systemd host and runs containers through them; a build that does not install and run is not released (`RELEASES.md:30-33`).

## Windows

The Windows bundle is built on Windows, inside WSL. The task refuses other hosts (`xtask/src/main.rs:416-425`). It calls `scripts/windows-engine.sh` for the static musl engine and `scripts/kiri-linux.sh` for the Alpine Kiri Linux archive (`xtask/src/main.rs:432-434`).

The bundle at `target/kiri-windows-x86_64` holds `kiri`, `kiri-init`, `kiri-linux.tar.gz`, `bin/docker.exe`, `bin/kiri.exe`, `bin/cli-plugins/`, `install.sh`, `kiri.ps1`, `setup-tools.ps1`, `kiri-admin.ps1`, `LICENSE`, `NOTICE` and `kiri-win.exe`. `kiri` is the Linux engine for WSL, `bin/kiri.exe` is the Windows `kiri` command, and `kiri-win.exe` runs setup and updates. `kiri-win.exe` is built last, with a manifest of the SHA-256 of every file that setup uses or runs (`xtask/src/main.rs:436-495`).

On Arm, `docker.exe` is built from docker/cli's source, because Docker publishes no arm64 Windows build, and the result is checked against a pinned SHA-256 (`xtask/src/main.rs:516-590`).

`cargo xtask msi` builds the MSI with WiX 5 (Windows Installer XML), from `installer/windows/kiri.wxs` (`xtask/src/main.rs:603-696`). It is per-user, writes to `%LOCALAPPDATA%\Kiri`, and needs no administrator rights (`installer/windows/kiri.wxs:1-11`, `50-60`). WiX takes `$(Name)` and `$(Manufacturer)` from the source, and `$(Version)` from the build:

```xml
<Package Name="$(Name)"
         Manufacturer="$(Manufacturer)"
         Version="$(Version)"
         UpgradeCode="7C2E4B9A-5D13-4F8E-9B6A-0E1D3C5A7F21"
         Scope="perUser">
```

The x86-64 and arm64 MSIs share one `UpgradeCode`. Both install the same files into the same folder, so either replaces the other (`installer/windows/kiri.wxs:34-48`). Windows Installer accepts numbers only, so `xtask` drops a suffix: `0.1.8-dev.42` becomes `0.1.8` (`xtask/src/main.rs:675-676`). The output is `target/Kiri-<version>-x86_64.msi` or `-arm64.msi`, with `target/latest-windows-x86_64.json` or `-arm64.json` (`xtask/src/main.rs:642-694`).

Uninstall runs `kiri.ps1 -Uninstall -IfSetUp`, which undoes the WSL engine, PATH, Docker context and builder changes (`installer/windows/kiri.wxs:160-175`).

The WSL setup is part of first-run setup. Kiri's setup installs WSL if needed, imports the engine into WSL, and puts the Docker CLI on the PATH per user (`installer/windows/kiri.wxs:1-11`). `kiri-linux.tar.gz` is the Alpine filesystem WSL imports, with the static binaries and `kiri-start` to launch the daemon (`scripts/kiri-linux.sh:1-12`). `RELEASES.md:54-55` says Authenticode, Microsoft's code-signing scheme, is being set up, so the MSI is unsigned and SmartScreen, Windows' warning screen, asks before it runs.

## The test system

`tests/e2e.sh` drives a running `kiri daemon` through the real `docker` CLI, with context `kiri` by default (`tests/e2e.sh:1-20`). The manual describes it as about 350 checks (`docs/development.md:134`). Each check is one `t` or `code` call:

```sh
t NAME EXPECTED COMMAND...      # output contains EXPECTED
code NAME EXPECTED_EXIT CMD...  # exit status equals EXPECTED_EXIT
```

`t` runs the command under a 60-second alarm and compares the output. A registry that answers Hypertext Transfer Protocol (HTTP) 429 gets at most two retries (`tests/e2e.sh:66-94`). A failure prints what was wanted and what came back, then calls `kiri_guard`.

`SOAK=600 tests/e2e.sh` runs every check, then 600 container runs while it watches for leaks (`docs/development.md:59`; `tests/e2e.sh`'s header shows 500 as another example). There is no default: unset or 0 skips the soak (`tests/e2e.sh:2628`). The soak measures daemon and guest resources before and after five kinds of start (`tests/e2e.sh:2628-2679`). A leak of a few hundred containers would show as far more than the allowed 16 extra file descriptors or 32 MiB.

`K8S=1 tests/e2e.sh` adds the Kubernetes section: start the small distribution k3s, deploy nginx, check service DNS and a LoadBalancer, stop, resume and delete (`tests/e2e.sh:2526-2553`).

The helpers in `tests/lib/` cover images and regressions. `images.sh` fetches images without Docker Hub, from `public.ecr.aws/docker/library` with `mirror.gcr.io/library` as fallback, then retags them (`tests/lib/images.sh:30-44`, `77-120`). `regressions.sh` maps a check to its bug (`tests/lib/regressions.sh:10-15`):

```sh
kiri_guard() {
  [ -r "$KIRI_REGRESSIONS" ] || return 0
  awk -F '\t' -v n="$1" '$1 == n { printf "    guards: %s  %s\n", $2, $3 }' "$KIRI_REGRESSIONS"
}
```

`check-regressions.py` checks the regression table, and `check-images.py` checks the image list (`tests/lib/check-regressions.py:1-59`, `tests/lib/check-images.py:1-57`).

`tests/regressions.tsv` has 374 lines and 370 entries. The other four are comments. Each entry is a check name, a tab, an issue number such as `#621`, a tab, and what broke (`tests/regressions.tsv:1-5`). A failing listed check prints the issue and the old symptom; the scripts job checks that every name still exists.

Other helpers are `pty-run.py` for terminals, `registry-certs.sh` for two test roots, and `tar-empty-numbers.py` for empty tar fields (`tests/lib/tar-empty-numbers.py:1-9`).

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
  P --> C[Client tests for Testcontainers and buildx]
```

## The platform tests

**`tests/linux-host.sh`** runs the Linux engine in a privileged container and drives it with the Docker CLI (`tests/linux-host.sh:1-20`). It proves Linux host mode and registry trust.

**`tests/finder-mount.sh`** runs a daemon in a throwaway home and checks `~/Kiri` (`tests/finder-mount.sh:1-14`). The mount covers only an empty, missing or Finder-only folder, or its own old mount.

**`tests/stress.sh`** runs starts beside `docker system df` loops, `rm -f` delays, stops during starts and buildx loops (`tests/stress.sh:1-40`). It proves the #621 and #622 fixes.

**`tests/kiri-start.sh`** tests `kiri-start` against a Python stand-in daemon: one daemon from four starts, documented exit codes, and a restart that waits (`tests/kiri-start.sh:1-16`).

**`tests/upgrade.sh`** runs its `populate` subcommand, switches the engine on the same data, then runs `verify` (`tests/upgrade.sh:1-20`). It checks images, volumes, containers and a large file byte for byte.

**`tests/usb.sh`** attaches software Universal Serial Bus (USB) devices through the daemon's API to the guest's USB stack (`tests/usb.sh:1-14`). It covers enumeration, a 1 MiB echo and detach.

**`tests/wsl.sh`** runs the Windows bundle in an Ubuntu container that stands in for WSL 2, then drives it from a second container (`tests/wsl.sh:1-16`). It proves install and startup, not WSL 2's own kernel.

**`tests/wsl-shape.sh`** temporarily configures a Linux host like WSL 2 and runs the Domain Name System (DNS) checks (`tests/wsl-shape.sh:1-22`). It proves the #624 fixes that a normal Linux host would hide.

**`tests/ipv6-conformance.sh`** checks Internet Protocol version 6 (IPv6) against Docker's documentation and moby's tests, case by case (`tests/ipv6-conformance.sh:1-25`).

**`tests/testcontainers-api.py`** asks the Application Programming Interface (API) as Testcontainers and buildx ask: raw HTTP version 1.1 on one connection (`tests/testcontainers-api.py:1-9`).

**`tests/disk-grow.py`** grows a disposable macOS disk, restarts, and checks that data survives (`tests/disk-grow.py:1-9`).

**`tests/kill-during-start.py`** sends kill, stop and forced removal during starts: 10 rounds, four at once (`tests/kill-during-start.py:1-12`).

**`tests/lifecycle-status.py`** checks idempotent start and stop, and exit before a zero-timeout stop returns (`tests/lifecycle-status.py:1-3`).

**`tests/start-stall.sh`** fills a new volume over a big image folder and measures a second container and the starting container (`tests/start-stall.sh:1-31`). A slow fill must not stall the engine.

**`tests/hardlink-image.py`** writes a one-layer archive with a hard link, for #302 (`tests/hardlink-image.py:1-4`).

**`tests/archive-directory-contents.py`** checks directory-versus-contents archive naming, long names and a path `stat` request (`tests/archive-directory-contents.py:1-10`).

**`tests/layer-image.py`** writes layer stacks with directory times, many layers, hard links, special files, 4 MiB incompressible data, no layers, and changing path kinds (`tests/layer-image.py:1-20`).

**`tests/oci-image.py`** converts a saved image to an Open Container Initiative (OCI) layout in tagged, untagged, multi and tampered forms (`tests/oci-image.py:1-3`).

## Continuous Integration (CI)

| Workflow | Trigger | What it runs |
| --- | --- | --- |
| `Tests` | Pull request opened, synchronized, reopened, labeled or unlabeled | Scoped jobs: unit, Windows build, Mac build, script checks, page scan, and end-to-end when the `run-tests` label is present |
| `UI tests` | Pull request, and push to `main` | Translation check and page tests in headless Chrome |
| `Speed` | Pull request | Builds `main` and the change, runs them side by side, compares speed |
| `Linux Benchmark` | Release published, or manual | Kiri against Docker Engine, report and JavaScript Object Notation (JSON) artifact |
| `CodeQL` | Pull request, push to `main`, weekly | CodeQL for Actions, JavaScript and TypeScript, Python and Rust |

`Tests` is scoped. A `scope` job reads the change with `scripts/ci/tests-scope.py` and says which jobs it starts (`tests.yml:71-111`). The script comes from `main`'s copy when `main` has it, so a pull request cannot decide that it needs no tests (`tests.yml:93-99`). The workflow uses `pull_request`, never `pull_request_target`, with a read-only token and no secrets (`tests.yml:46-49`).

The quick jobs are `unit`, `cargo test --workspace --exclude kiri-init --locked` then `kiri-init`'s tests as root (`tests.yml:112-138`); `windows-build`, `cargo check` for Windows (`tests.yml:140-150`); `mac-build`, unit tests and a virtual-machine report (`tests.yml:152-200`); `scripts`, shell and Python checks plus the CI scripts' tests (`tests.yml:202-250`); and `page-scan`, the added page-line reader (`tests.yml:259-276`).

The long `e2e-linux` job runs only with the `run-tests` label (`tests.yml:278-312`). It builds a static engine with the fast profile, starts it as a Linux host does, then runs `tests/e2e.sh` with `KIRI_TEST_STRICT=1` and `tests/stress.sh`, both as root.

`UI tests` runs `scripts/i18n-check.py --since HEAD^1` and `scripts/ui-test.py` (`ui-tests.yml:10-41`). `Speed` builds both sides in containers and runs `scripts/perf-run.sh` with `scripts/perf.py`; speed limits come from `main`'s copy (`perf.yml:1-13`, `64-79`). `Linux Benchmark` runs `scripts/bench-linux-docker.py` against Docker Engine (`benchmark.yml:1-63`). `CodeQL` uses `build-mode: none`, so no fork code executes (`codeql.yml:17-52`).

## Aha: the build is public, the keys are private

The private release repository has no source. It checks out a tag, changes the version line in `Cargo.toml`, and runs the scripts here. `RELEASES.md:24-33` says:

> It runs the scripts in this repository, the same ones anyone can read and run:
> - Mac: `cargo xtask guest`, `cargo xtask release` and `cargo xtask dmg` ... then Apple's notarization (`xcrun notarytool`)
> - Windows: `cargo xtask msi` ...
> - Linux: `scripts/ci/linux-build.sh` ... then `packaging/linux/test-host.sh`, which installs them on Ubuntu and Fedora and runs containers through them. A build that doesn't install and run isn't released.

The only secret inputs are the signing keys, the upload credentials and the notarization credentials. Apple's Developer ID, the Windows signing certificate and the upload token cannot live on public CI, which runs code from anyone who opens a pull request (`RELEASES.md:8-15`).

A build cannot hide a step in the source it builds: every compile, patch, package script and test command is a file in this tree, visible at the tag. A person can check out the same tag, read what will run, and run it. `RELEASES.md:61-66` says what that gives and what it does not:

> Everything that builds a release is in `xtask/`, `scripts/` and `packaging/`, so you can build the same tag yourself ... Builds aren't byte-for-byte reproducible yet, so your files won't match ours bit for bit. Making the Linux packages reproducible is planned.

The guarantee is not bit-for-bit equality; it is readable steps and signed artifacts. The Mac app is signed with the Developer ID and notarized by Apple. Every Linux release has `SHA256SUMS-linux`, and Kiri checks each update's SHA-256 against the feed (`RELEASES.md:47-59`). The Windows MSI is unsigned until Authenticode is in place.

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
| Workspace, task dispatch and architecture | `Cargo.toml:5-40`, `xtask/src/main.rs:42-207` |
| Guest build and cpio writer | `xtask/src/main.rs:217-240`, `1082-1141` |
| Kernel, disk, host, Linux and Windows tasks | `xtask/src/main.rs:242-640` |
| MSI, app, release, DMG and notarization | `xtask/src/main.rs:642-1080` |
| Kernel build and configs | `guest/kernel/build.sh:1-53`, `guest/kernel/kiri.config`, `guest/kernel/kiri-x86_64.config` |
| End-to-end suite | `tests/e2e.sh:1-20`, `66-94`, `2526-2553`, `2628-2700` |
| Test helpers and regression list | `tests/lib/`, `tests/regressions.tsv` |
| Linux packaging and scripts | `packaging/linux/build.sh`, `packaging/linux/deb/`, `packaging/linux/rpm/kiri.spec` |
| Windows bundle and MSI | `xtask/src/main.rs:411-696`, `installer/windows/kiri.wxs:1-274` |
| CI workflows | `.github/workflows/tests.yml`, `ui-tests.yml`, `perf.yml`, `benchmark.yml`, `codeql.yml` |
| Release policy | `RELEASES.md:1-71` |

## What to read next

- [Overview](00-overview.md) puts the build outputs in the whole system.
- [Architecture](01-architecture.md) shows how the kernel, guest and host fit together.
- [Virtual Machine Boot](07-vm-boot.md) follows the kernel command line into the guest.
- [Guest Process Identifier 1](08-guest-pid1.md) explains what `kiri-init` does as PID 1.
- [Images and Registries](11-images-and-registries.md) covers the formats the layer and OCI tests check.
- [Kubernetes and Machines](16-kubernetes-and-machines.md) covers the `K8S=1` checks.
- [Windows and WSL](17-windows-wsl.md) covers the Windows bundle in depth.
- [Security Model](18-security-model.md) covers signing and trust.
- [Library Integration](20-library-integration.md) covers the Testcontainers API checks.
