---
title: Storage and Binds
---

# Storage and Binds

The host keeps an image store keyed by the digest (content hash) of each layer, and on macOS one data disk image. A "host" is the computer that runs the Kiri daemon. On macOS every container path resolves on the guest data disk or on a named host share. On Linux and Windows Subsystem for Linux (WSL) it resolves on the host filesystem. A host path outside the store reaches a container only through a bind mount or the local driver's `o=bind` option. Named volumes are directories in the store; network and temporary file system volumes are mounts the guest makes. This document follows the data folder and the sparse disk image with its growth rule. It covers the named and anonymous volumes, and the bind path that becomes a virtiofs share (a file system the host shares with the virtual machine (VM)).

## Where the data lives

The data folder holds the image store, the container records (`containers.json`), the volume records (`volumes.json`) and, on macOS, the VM disk image. `Store::default_root` resolves the folder in one order: `KIRI_DATA_DIR`, the folder chosen in the Kiri Settings window, then the per-user default (`crates/kiri-image/src/store.rs:273-297`). On macOS the default is `~/Library/Application Support/Kiri`. On Linux it is the X Desktop Group (XDG) Base Directory variable `$XDG_DATA_HOME` plus `/kiri`, or `~/.local/share/kiri`.

The one settings file is `~/.kiri/storage.json`. It holds the chosen `path` and, after a move, the `previous` folder (`crates/kiri-image/src/storage.rs:27-36`). It is also the move's commit file: Kiri writes it whole through a temporary file and a rename, and that write is the commit (`crates/kiri-image/src/storage.rs:77-84`). A chosen folder counts only while it holds the `.kiri-storage` marker (`crates/kiri-image/src/storage.rs:18-23`). A disconnected drive is reported unavailable, never replaced by an empty store (`crates/kiri/src/daemon/storage.rs:958-1019`).

## The data disk image

The guest data disk is one sparse file, `<data>/vm/data.img`. It starts as a 64 gibibytes (GiB) template: the `data.img` that ships beside the guest kernel files, built by `cargo xtask disk` and shipped as a sparse `data.img.tgz`. On first use Kiri copies it to `<data>/vm/data.img` (`crates/kiri/src/guest.rs:424-444`). `~/.kiri/vm.json` is the resource settings file; its `disk_gb` sets the size. The size comes from three places, in order: `KIRI_DISK_GB`, then `vm.json`'s `disk_gb`, then 64 GiB. The result is never smaller than the current file.

```rust
// crates/kiri/src/guest/disk.rs:9, 66-73
pub const DEFAULT_GB: u64 = 64;

pub fn effective_gb(env_val: Option<&str>, configured_gb: Option<u64>, current_gb: u64) -> u64 {
    let min_gb = current_gb.max(DEFAULT_GB);
    let wanted = env_val
        .and_then(|v| parse_size_gb(v).ok())                    // disk.rs:32
        .or_else(|| configured_gb.filter(|&gb| size_bytes(gb).is_ok())) // disk.rs:23
        .unwrap_or(DEFAULT_GB);
    wanted.max(min_gb)
}
```

1024 GiB is the Settings maximum (`crates/kiri/src/guest/disk.rs:99-106`). Kiri grows the backing file before it opens it in the VM. `data_disk` copies the template on first use, then calls `disk::grow` (`crates/kiri/src/guest.rs:420-451`). `grow` extends the file with `set_len`; that allocates no blocks. Blocks are allocated when data is written.

```rust
// crates/kiri/src/guest/disk.rs:110-124
pub fn grow(path: &Path, requested: Option<u64>) -> io::Result<()> {
    let Some(bytes) = requested else { return Ok(()) };
    let file = OpenOptions::new().read(true).write(true).open(path)?;
    if file.metadata()?.len() < bytes {
        // Extending creates holes, not the requested capacity.
        file.set_len(bytes)?;
        file.sync_all()?;
    }
    Ok(())
}
```

Growth has two rules. It happens on the host before the VM opens the disk, and it is one-way. A smaller `KIRI_DISK_GB` or `disk_gb` changes the reported value only down to the current file size: `effective_gb` takes `wanted.max(min_gb)`, and `grow` returns early when the file is large enough. Settings also refuses a value below the minimum (`crates/kiri/src/daemon/api.rs:1235-1242`).

The guest agent, `kiri-init`, runs as Process Identifier 1 (PID 1) inside the VM. It later grows ext4, the Linux file system, after the mount.

```mermaid
flowchart TD
    ENV["KIRI_DISK_GB"] --> CHOOSE["resolve requested size"]
    JSON["vm.json disk_gb"] --> CHOOSE
    DEF["default 64 GiB"] --> CHOOSE
    CHOOSE --> GROW["grow data.img with set_len before open"]
    GROW --> VM["VM opens the disk"]
    VM --> MOUNT["guest mounts ext4 at /var/lib/kiri"]
    MOUNT --> RESIZE["guest agent grows ext4 online"]
    RESIZE --> CONT["containers start"]
```

## The guest disk

The guest mounts `data.img` as ext4 at `/var/lib/kiri` (`crates/kiri-init/src/linux/mod.rs:661-664`). Virtualization.framework attaches the file as a virtio block device (`VZVirtioBlockDeviceConfiguration`), and the guest kernel names its first virtio block device `/dev/vda` (`crates/kiri-vmm/src/apple.rs:499-513`). After the mount, the agent grows the filesystem to the backing device's capacity before containers start. It reads the ext4 superblock for the current block count and issues `EXT4_IOC_RESIZE_FS` for the device's block count (`crates/kiri-init/src/linux/disk.rs:34-71`).

```rust
// crates/kiri-init/src/linux/disk.rs:34-36, then inside grow_device at 62-70
pub fn grow() -> io::Result<()> {
    grow_device(Path::new("/dev/vda"), Path::new(super::DATA))
}

let blocks = bytes / block_size;
if blocks <= current {
    return Ok(());
}
super::sys::check(
    unsafe { libc::ioctl(fs.as_raw_fd(), EXT4_IOC_RESIZE_FS, &blocks) } as _,
    "grow ext4 data disk",
)?;
```

The agent also keeps a swap file on the same disk. The host names the size in mebibytes (MiB) on the kernel command line as `kiri.swap=<MiB>` (`crates/kiri/src/guest.rs:187-190`). The file is `/var/lib/kiri/swapfile`. Its freed pages use `SWAP_FLAG_DISCARD`, so the sparse host image gets the space back (`crates/kiri-init/src/linux/swap.rs:15-21`).

Linux and Windows Subsystem for Linux (WSL) do not use a disk image. The daemon runs containers on the host kernel, and the host filesystem is the store (`crates/kiri/src/daemon/storage.rs:700-712`). The guest side of the mount, the online resize and the swap file is in [Guest PID 1](08-guest-pid1.md).

## Volumes

A plain volume is a directory at `/var/lib/kiri/volumes/<name>/_data`, recorded in `<data>/volumes.json` (`crates/kiri/src/daemon/volumes.rs:1-3`). On macOS it is on the guest data disk; on Linux it is on the host filesystem. A volume with driver options, such as `type=nfs` (Network File System), is instead a mount point that the guest mounts at that path. An anonymous volume has a generated name. `docker run --rm` and `docker rm -v` delete an anonymous volume; `docker volume rm` deletes a volume by name; `docker volume prune` removes unused anonymous volumes.

The name rule is Docker's rule: `[a-zA-Z0-9][a-zA-Z0-9_.-]*`. `valid_name` permits one character. `ensure_with` creates a record when the name is absent and returns the existing record otherwise. For a new name it refuses a one-character name, as Docker's local driver does, with "volume name is too short" (`crates/kiri/src/daemon/volumes.rs:78-99`).

The volume commands map to Docker Engine Application Programming Interface (API) routes (`crates/kiri/src/daemon/api.rs:304-306, 393-397`):

| Command | Method and path | Behaviour |
|---------|-----------------|-----------|
| `docker volume create` | `POST /volumes/create` | creates it, 201 |
| `docker volume ls` | `GET /volumes` | filters by name, label, dangling (unused by a container) and driver |
| `docker volume inspect` | `GET /volumes/{name}` | 404 when absent |
| `docker volume rm` | `DELETE /volumes/{name}` | 204; 409 when in use |
| `docker volume prune` | `POST /volumes/prune` | anonymous and unused; `all=true` adds named |

Prune never removes a volume that has driver options (`crates/kiri/src/daemon/api.rs:2435-2442`).

Kiri accepts only the `local` driver. Docker calls the component that supplies a volume a driver. Inside `local` it accepts the `type`, `device` and `o` options, as Docker's local driver does (`crates/kiri/src/daemon/volumes.rs:115-144`). It refuses `size` with "quota size requested but no quota support", and it refuses `device` without `type`.

| Driver or `type` | Kiri answer | What the guest does |
|------------------|-------------|---------------------|
| `local`, no options | plain directory | bind `/var/lib/kiri/volumes/<name>/_data` |
| `local` with `type=none`, `o=bind` | accepted | binds the `device` host path into the volume |
| `local` with `type=nfs` | accepted | mounts the Network File System (NFS) export |
| `local` with `type=cifs` | accepted | mounts the Common Internet File System (CIFS) share |
| `local` with `type=tmpfs` | accepted | mounts a temporary file system |
| `local` with `type=virtiofs` | refused | would expose the VM share without a bind |
| any other driver name | refused | "Kiri supports only local volumes" |

The `type=none,o=bind` option names a host path, and it passes the same allowed-folder check as a bind mount. The options reach the guest as a tab-separated suffix: `\ttype\tdevice\tflags(hex)\tdata` (`crates/kiri/src/daemon/volumes.rs:198-228`). A tab, newline or NUL inside a target or an option is refused, because it would forge a field in that line (`crates/kiri/src/daemon/api.rs:1965-1982`).

## Bind mounts

A bind mount carries a host path into the guest. On macOS the path becomes a virtiofs share of named directories, not a disk root (the top of a disk).

```rust
// crates/kiri/src/guest.rs:28-33
pub fn mac_share_dirs() -> Vec<kiri_vmm::ShareDir> {
    ["Users", "Volumes", "private"]
        .iter()
        .map(|name| kiri_vmm::ShareDir { name: (*name).to_owned(), dir: PathBuf::from("/").join(name) })
        .collect()
}
```

`Share` is one virtiofs tag with a list of `ShareDir` entries (`crates/kiri-vmm/src/lib.rs:10-28`). `ShareDir.name` becomes a subpath of the mount point: `Users` is `/mnt/mac/Users` in the guest. The documented rule is "named directories rather than their parent" (`crates/kiri-vmm/src/lib.rs:18-23`).

The tag is `kiri-mac`, and the guest mounts it at `/mnt/mac` (`crates/kiri/src/guest.rs:17-38`). A host path is a Mac path only if it is under one of the allowed folders. The check is `mac_shared` against `MAC_SHARES` (`crates/kiri/src/daemon/api.rs:1778-1790`). `MAC_ROOT` is `/mnt/mac`. `mac_source` returns the real Mac path for a path under a shared folder, and `guest_bind_source` adds the prefix.

```rust
// crates/kiri/src/daemon/api.rs:1786-1789
const MAC_SHARES: &[&str] = &["/Users", "/Volumes", "/private", "/tmp", "/var/folders"];
fn mac_shared(src: &str) -> bool {
    // `s` is &&str; str::strip_prefix accepts it through the Pattern trait.
    MAC_SHARES.iter().any(|s| src.strip_prefix(s).is_some_and(|rest| rest.is_empty() || rest.starts_with('/')))
}
```

On macOS, `/tmp` and `/var` are symbolic links into `/private`, so `/var/folders` resolves under `/private/var/folders`, which is shared. A path outside the list stays a path inside the guest, as on Docker Desktop.

```rust
// crates/kiri/src/daemon/api.rs:1828-1833
fn guest_bind_source(src: &str) -> String {
    if !cfg!(target_os = "macos") {
        return src.to_owned();
    }
    mac_source(src).map_or_else(|| src.to_owned(), |real| format!("{MAC_ROOT}{real}"))
}
```

`guest_share_path` compares the lexically cleaned source with `/mnt/mac`, so `/mnt//mac`, `/mnt/./mac` and `/mnt/x/../mac` all count. A bind of it is refused (`crates/kiri/src/daemon/api.rs:1923-1929, 2122-2126`):

```rust
// crates/kiri/src/daemon/api.rs:2122-2126
if guest_share_path(src, MAC_ROOT) {
    return Err(Error::BadRequest(format!(
        "invalid mount source {src}: {MAC_ROOT} exists only inside the VM; name the Mac's own path, such as /Users/…"
    )));
}
```

A read-only bind adds `ro` to the mount flags. The inspect entry then says `"RW": false` (`crates/kiri/src/daemon/api.rs:2127-2133, 2171-2172`).

**Aha:** The guest is given the folders a bind may name, not the disk they sit on. The share has three named directories: `Users`, `Volumes` and `private`. Kiri refuses a bind whose source names `/mnt/mac`, and a volume bind whose device does the same (`crates/kiri/src/daemon/api.rs:2122-2126, 1950-1962`). A privileged container can still mount the `kiri-mac` tag itself with `--cap-add SYS_ADMIN` and `mount -t virtiofs kiri-mac`. Even then it sees only those three folders. It cannot read the rest of the Mac. A share of `/` would have put the whole disk behind the tag. The narrow list is the security boundary, enforced at the VM boundary.

## tmpfs and --mount

A `tmpfs` mount (a temporary file system kept in memory) is memory-backed and disappears with the container. Docker gives two syntax forms, and Kiri treats them differently from `-v`.

| Form | Source rule | Missing source |
|------|-------------|----------------|
| `-v /host/dir:/app` | source starts with `/`: a bind | made by the daemon on the Mac, or by the guest for a VM path |
| `-v name:/app` | source does not start with `/`: a volume | the volume is made |
| `--mount type=bind,source=...,target=...` | type is explicit | an error, not made |
| `--mount type=volume,...` | type is explicit | the volume is made |
| `--mount type=tmpfs,target=...` | no source | not applicable |
| `--tmpfs /scratch:size=64m` | no source | not applicable |

Every mount reaches the guest as one tab-separated line. Three fields are source, target and a comma-separated flag list (`ro`, `create`, `copyup`, `tmpfs`, and tmpfs options; later words win). Seven fields add a driver mount: type, device, the `mount(2)` flags in hexadecimal, and data. The guest agent's `parse_mounts` accepts exactly three or seven fields (`crates/kiri-init/src/linux/container.rs:1827-1860`). The hexadecimal field comes from `mount_options`, which maps each option word to its `mount(2)` bit (`crates/kiri/src/daemon/volumes.rs:146-196`).

The difference is in `add`: `-v` passes `create_missing` true and `--mount` passes false (`crates/kiri/src/daemon/api.rs:2112-2113, 2218, 2263`). `--mount` also carries typed options. A size and a mode become `size=` and `mode=` in octal, and Engine API version 1.46 option pairs become `key=value` (`crates/kiri/src/daemon/api.rs:2233-2249`).

Kiri adds Docker's tmpfs defaults, then the options given, so an explicit `exec` or `suid` wins. `mount_options` reads the words in order, so a later `exec` or `suid` clears the earlier default (`crates/kiri/src/daemon/volumes.rs:181-196`). The line is `tmpfs\t<dst>\t` followed by `tmpfs,noexec,nosuid,nodev,<extra>` (`crates/kiri/src/daemon/api.rs:2199-2204`).

`--volumes-from` takes every volume and bind of another container, except tmpfs (`crates/kiri/src/daemon/api.rs:2272-2293`).

## Read-only storage detection

The module name `rofs` is short for read-only file system, but its job is narrower than the name suggests. `crates/kiri/src/daemon/rofs.rs` does not build a container root file system. It detects when the storage filesystem itself is read-only, and it writes a repair message. This matters on Linux and WSL after an unclean shutdown. Linux can remount ext4 read-only with `emergency_ro`, while the mount table still says `rw` (`crates/kiri/src/daemon/rofs.rs:1-9`).

`detect_path_readonly` combines three sources: `statvfs`'s `ST_RDONLY` flag, `/proc/self/mountinfo`, and `/proc/mounts` (`crates/kiri/src/daemon/rofs.rs:208-229`). It picks the longest mount point that covers the path, and a later line wins a tie for a mount placed over the same path (an overmount). The repair text is platform-specific. On WSL it names `ext4.vhdx`, `wsl --shutdown`, `wsl --mount`, and `e2fsck -f -y -D` (`crates/kiri/src/daemon/rofs.rs:160-183`). The daemon reports that text in `docker info` and at startup (`crates/kiri/src/daemon/engine.rs:1957-1963`, `crates/kiri/src/daemon/mod.rs:228-233`).

The read-only container root file system is a different mechanism. It is the `READONLY_ROOTFS` run flag that `security_flags` sets when the request has `readonly_rootfs` (`crates/kiri/src/daemon/engine.rs:911-923`). [Container Start](09-container-start.md) shows its effect in the guest, and [Security Model](18-security-model.md) gives the trust boundary.

## Copying a tree

`treecopy.rs` moves the data folder to another disk, and it keeps the properties that a Linux host needs. The first is sparseness. `std::fs::copy` writes a sparse file out whole across file systems, so a 64 GiB `data.img` would take 64 GiB on the new drive. `copy_sparse` copies only data extents (`crates/kiri/src/daemon/treecopy.rs:1-10`).

`copy_extents` uses `SEEK_DATA` and `SEEK_HOLE` (system calls that locate data and holes) to find data runs. Where the system cannot report holes, `copy_range` reads every byte and leaves out runs of zeros in 64 kibibytes (KiB) blocks (`crates/kiri/src/daemon/treecopy.rs:88-149`).

The second property is identity. A hard-linked file is copied once and linked again by device and inode. A symlink is recreated. A device node or a named pipe is recreated with `mknod`; an overlay whiteout, a 0/0 device node that hides a lower-layer file, is one of them (`crates/kiri/src/daemon/treecopy.rs:187-217`).

```rust
// crates/kiri/src/daemon/treecopy.rs:196-215, inside Copier::entry
} else if kind.is_file() {
    if m.nlink() > 1 {
        if let Some(first) = self.links.get(&(m.dev(), m.ino())) {
            return fs::hard_link(first, dst);
        }
        self.links.insert((m.dev(), m.ino()), dst.to_owned());
    }
    copy_sparse(src, dst, self.progress)?;
} else if kind.is_symlink() {
    std::os::unix::fs::symlink(fs::read_link(src)?, dst)?;
} else if kind.is_socket() {
    return Ok(());
} else {
    // A FIFO or a device node: an overlay whiteout is a 0/0 one.
    let path = c_path(dst)?;
    if unsafe { libc::mknod(path.as_ptr(), m.mode() as libc::mode_t, m.rdev() as libc::dev_t) } != 0 {
        return Err(io::Error::last_os_error());
    }
}
```

The third property is metadata. When the copy runs as root, it sets the owner with `lchown`. It copies extended attributes except the SELinux (Security-Enhanced Linux) label. It sets the mode, then the access and modification times (`crates/kiri/src/daemon/treecopy.rs:222-241`).

`verify_tree` checks the copy: every file has the same size, small files have the same bytes, and each blob matches its Secure Hash Algorithm 256-bit (SHA-256) digest (`crates/kiri/src/daemon/treecopy.rs:300-339`). A blob is a file under `blobs/sha256` whose name is 64 hexadecimal digits. The move copies, verifies, moves the copy into place, then writes `~/.kiri/storage.json` (the same file) as the commit point; a failure before that undoes the copy (`crates/kiri/src/daemon/storage.rs:220-264`). The guest side of `docker cp` is in [Container Start](09-container-start.md).

## The host time zone

A container gets the host time zone through a bind of `/etc/localtime`. That bind goes wrong on a root file system without the time zone data. Before version 0.2.3, Kiri's WSL image lacked `tzdata`. Docker makes a missing bind source as a directory, so `-v /etc/localtime:...` made an empty directory at the source. `localtime.rs` repairs that source. `root` is the tree being repaired: `/` on the live system, or a guest root during setup. It removes only an empty directory, never a non-empty one (`crates/kiri/src/daemon/localtime.rs:1-9, 234-304`). A `/etc/localtime` symlink must resolve to a non-empty file under `<root>/usr/share/zoneinfo` or `<root>/etc`; a `TZ` name must resolve under `zoneinfo` (`crates/kiri/src/daemon/localtime.rs:69-83, 166-172`).

```rust
// crates/kiri/src/daemon/localtime.rs:287-303, Rust 2024 let-chain
if let Some(tz) = tz_env.filter(|tz| valid_tz_name(tz)) && zoneinfo_file_exists(root, tz) {
    atomic_symlink(&format!("/usr/share/zoneinfo/{tz}"), &localtime)?;
    write_timezone_if_missing(root, tz);
    return Ok(());
}
if zoneinfo_file_exists(root, "Etc/UTC") {
    atomic_symlink("/usr/share/zoneinfo/Etc/UTC", &localtime)?;
    write_timezone_if_missing(root, "Etc/UTC");
    return Ok(());
}
atomic_write_file(&localtime, &UTC_TZIF2)?;
write_timezone_if_missing(root, "UTC");
```

The best case is a symlink into `/usr/share/zoneinfo`. The fallback is a canonical 114-byte Time Zone Information Format (TZif) version 2 file for Coordinated Universal Time (UTC). This is the exact size of a version 2 file with one UTC type and no transitions (`crates/kiri/src/daemon/localtime.rs:17-48`). A `TZ` value is accepted only if it is a relative name, with no `..` component, no backslash and no NUL (`crates/kiri/src/daemon/localtime.rs:52-64`).

## Root certificates from the host

On Windows, the engine runs in WSL, away from the Windows certificate store. `kiri-win` sends the host roots that the bundled set lacks, and the roots that the administrator distrusted, when the engine starts and every minute. The request is `PUT /kiri/roots/host` (`crates/kiri/src/daemon/hostroots.rs:1-7`). The engine keeps them in `~/.kiri/host-roots.json`, so a `docker pull` that runs before `kiri-win` sends them still trusts the kept roots. `set` parses the lists, saves the file when the roots changed, and adds them to the process's trusted roots for Transport Layer Security (TLS) (`crates/kiri/src/daemon/hostroots.rs:44-56`).

Only the WSL engine takes these roots. `in_wsl` checks the WSL detection in `binds.rs`, and `load` returns early on a native Linux host (`crates/kiri/src/daemon/hostroots.rs:35-40, 118-128`). The file is written with mode `0600` whatever the umask, through a temporary file and a rename (`crates/kiri/src/daemon/hostroots.rs:58-88`).

## The storage commands

`kiri storage` has two forms: `status` and `reclaim` (`crates/kiri/src/storage_cli.rs:10-12`). `status` is the default. It reads `GET /kiri/storage` and prints the location and the tags: `KIRI_DATA_DIR`, `custom` or `default`, then the file system name (APFS, NTFS or ext4). On macOS it also prints the disk limit (`vm_disk_gb` in bytes), the bytes used in the VM, the bytes taken on the host and the reclaimable bytes. On Linux it prints the bytes used and free (`crates/kiri/src/storage_cli.rs:68-120`). `reclaim` sends `POST /kiri/storage/reclaim` and prints the before and after sizes (`crates/kiri/src/storage_cli.rs:150-172`).

`reclaim` runs an online `FITRIM` (the operation that tells the file system which blocks are free) on the guest ext4 filesystem and reports the host-allocated bytes before and after (`crates/kiri/src/daemon/storage.rs:647-698`). The VM sleeps when idle; this call wakes it, so the first reclaim after sleep includes boot time. It refuses a second concurrent run with a 409 conflict, "Disk reclaim is already running". It trims only free blocks, so it never removes live data. It cannot shrink the logical 64 GiB size, and it cannot free ext4 metadata that is already allocated.

On native Linux the call does no work. It returns `native: true` and the message "Native Linux uses the host filesystem directly — deleted images and volumes free space immediately." (`crates/kiri/src/daemon/storage.rs:700-712`).

## Disk usage and reclaimable space

`docker system df` is `GET /system/df`. The daemon asks the guest for a disk usage report with a 120 s timeout. The guest measures the real blocks on its own disk, so an unpacked layer counts at its size in use, not at its download size (`crates/kiri/src/daemon/ops.rs:471-483`).

`LayersSize` counts every layer once, plus layers that only stopped containers use. An image row gives `Size` and `SharedSize`. A container row gives `SizeRw` from the guest and `SizeRootFs` as the writable size plus the image. A volume row gives `UsageData.Size`; a volume with driver options reports `-1` because it is not on the guest data disk (`crates/kiri/src/daemon/ops.rs:493-556`).

Reclaimable space is a host-side number, not a guest `df` number. It is the host-allocated size of `data.img` minus the effective bytes in use inside the VM, and a difference of 64 MiB or less counts as zero (`crates/kiri/src/daemon/storage.rs:399-408`).

```rust
// crates/kiri/src/daemon/storage.rs:401-408
pub const RECLAIM_THRESHOLD: u64 = 64 << 20;
pub fn reclaimable_bytes(disk_host: Option<u64>, disk_in_use: Option<u64>) -> Option<u64> {
    let diff = disk_host?.saturating_sub(disk_in_use?);
    Some(if diff > RECLAIM_THRESHOLD { diff } else { 0 })
}
```

The effective in-use value adds ext4's non-trimmable metadata: the journal, the bitmaps and the initialized inode tables. `effective_vm_in_use` caps that overhead at one sixteenth of the guest ext4 capacity plus 512 MiB. The capacity is the guest's `statvfs` value (`f_blocks * f_frsize`), not the file's logical length. After the host grows `data.img`, the logical length exceeds that capacity until the guest resizes; the cap keeps that tail out of the overhead (`crates/kiri/src/daemon/storage.rs:423-498`). After the first reclaim, Kiri records the measured overhead in `<data>/vm/disk-overhead` (`crates/kiri/src/daemon/storage.rs:391-397, 671-675`).

## USB pass-through

USB support is beta (`docs/features.md:115`). On macOS the containers run in a VM with no USB controller, so a device must be passed through. `kiri usb attach` arranges the capture; the `kiri usb serve` process that the helper starts captures the device, and the daemon relays it to the VM. The device appears as `/dev/ttyUSB0`, `/dev/input/...` or `/dev/bus/usb/...` for `docker run --device` (`crates/kiri/src/usb.rs:1-12`). `kiri usb detach` gives it back to macOS. The attach wakes the engine first, so it does not wait on a boot (`crates/kiri/src/usb.rs:142-146`).

The command list is `kiri usb [list [--json]] | attach DEVICE | detach DEVICE | helper remove` (`crates/kiri/src/usb.rs:28-29`).

The capture needs root, so the first attach installs a small LaunchDaemon (a macOS system service that launchd starts at boot) with one administrator prompt (`crates/kiri/src/usb/helper.rs:1-16, 69-115`). The helper is a root-owned copy in `/Library/PrivilegedHelperTools`, listens on a socket in `/var/run`, and answers only the user who installed it, or root (`crates/kiri/src/usb/helper.rs:190-229`). It never opens a path that a user names: the caller makes the connection to its own daemon and passes it as a descriptor. The helper checks that the descriptor is a socket. It then starts `kiri usb serve` with the Universal Serial Bus over Internet Protocol (USB/IP) connection on one descriptor and a status line on a second. The status line is where the serving process writes `ok` or `error: ...` once it has captured the device (`crates/kiri/src/usb/helper.rs:171-184, 236-291`). The daemon opens a dedicated virtual socket (vsock) port, `kiri_proto::USB_PORT`, on the guest agent and asks it to attach the device (`crates/kiri/src/daemon/usb.rs:151-180`). It then upgrades the caller's Hypertext Transfer Protocol (HTTP) connection to a raw stream and relays bytes between that stream and the guest port (`crates/kiri/src/daemon/usb.rs:190-206`).

The serving process captures the device with Apple's IOUSBHost framework (the user-space USB host interface), which terminates every macOS driver on it. It then speaks USB/IP to `vhci_hcd`, the guest kernel's virtual host controller driver (`crates/kiri/src/usb/mac.rs:1-10, 604-606`). After attach, Kiri's server handles two USB/IP messages: `CMD_SUBMIT` carries one USB Request Block, and `CMD_UNLINK` cancels one by sequence number (`crates/kiri/src/usb/usbip.rs:1-20`).

`serve` runs one thread per endpoint, so each endpoint's requests stay in order (`crates/kiri/src/usb/usbip.rs:242-256, 296-318`). When the session ends, the serving process resets the device. A reset makes macOS enumerate it again and bind its own drivers. The device then returns to the Mac (`crates/kiri/src/usb/mac.rs:627-645`).

```mermaid
sequenceDiagram
    participant U as kiri usb attach
    participant H as root helper
    participant S as usb serve
    participant G as guest vhci
    U->>H: connect to the helper socket
    H->>H: check the peer uid
    U->>H: send attach line with the socket descriptor
    H->>S: start kiri usb serve with two descriptors
    S->>G: capture the device and speak USB IP
    G-->>S: transfers in both directions
    S-->>H: session ends
    S->>S: reset the device and give it back to macOS
```

Linux containers already see the host's devices, so `kiri usb attach` returns an error (`crates/kiri/src/usb.rs:203-213`). On Windows the engine runs in WSL, and the device enters through `usbipd`: `usbipd list`, then `usbipd attach --wsl --busid <BUSID>` (`crates/kiri/src/usb.rs:177-200`). `sysfs.rs` lists the nodes a `--device` can name, such as serial, input, raw Human Interface Device (HID) and the raw USB node (`crates/kiri/src/usb/sysfs.rs:17-30`). `fake.rs` provides software devices for tests (`crates/kiri/src/usb/fake.rs:1-15`).

## Aha: the sparse image

**Aha:** The disk is a sparse image that grows before the VM opens it, not a preallocated file. A preallocated file takes all 64 GiB when empty. `set_len` extends the file and allocates no blocks; blocks are allocated when data is written, so the empty disk costs almost nothing. A grown `data.img` takes less than 1 MiB (`crates/kiri/src/daemon/storage.rs:1332-1333`). A File Allocation Table (FAT) or Extended File Allocation Table (exFAT) drive is refused: it has no sparse files, owners or links, and FAT32 stops at 4 GiB (`crates/kiri/src/daemon/treecopy.rs:428-433`). This avoids a first boot that fills the host disk before any container runs.

## Source map

| Source path | What it gives |
|-------------|---------------|
| `crates/kiri-image/src/store.rs:273-297` | the data folder resolution order |
| `crates/kiri/src/guest/disk.rs:7-124` and `crates/kiri-init/src/linux/disk.rs:34-71` | the 64 GiB default, grow-before-open and online ext4 resize |
| `crates/kiri/src/daemon/volumes.rs:14-228` and `crates/kiri/src/daemon/api.rs:2094-2313` | volumes and the guest mount line |
| `crates/kiri/src/guest.rs:17-38` and `crates/kiri-vmm/src/lib.rs:10-28` | the virtiofs tag and the named share |
| `crates/kiri/src/daemon/rofs.rs:1-308` | read-only storage detection and repair |
| `crates/kiri/src/daemon/treecopy.rs:1-433` | the sparse tree copy, links, owners and check |
| `crates/kiri/src/daemon/localtime.rs:17-304` and `crates/kiri/src/daemon/hostroots.rs:1-128` | the time zone repair and the WSL host roots |
| `crates/kiri/src/storage_cli.rs:10-172`, `crates/kiri/src/daemon/storage.rs:220-712`, `crates/kiri/src/daemon/ops.rs:471-556` | the storage commands, move, reclaim and `docker system df` |
| `crates/kiri/src/usb.rs:1-213` and `crates/kiri/src/usb/*` | the USB command, helper, USB/IP server and capture |

## What to read next

Read [Guest PID 1](08-guest-pid1.md) for the guest mount, resize and swap. Read [Container Start](09-container-start.md) for a mount line and `docker cp`. Read [Images and Registries](11-images-and-registries.md) for the blob store. Read [Networking and Domains](10-networking-and-domains.md) for the Network File System (NFS) server, and [Security Model](18-security-model.md) for the virtiofs boundary. Read [Windows and WSL](17-windows-wsl.md) for the host roots and the WSL storage path.
