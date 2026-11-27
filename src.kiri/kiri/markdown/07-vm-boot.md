---
title: Virtual Machine Boot
---

# Virtual Machine Boot

Kiri starts its guest in two very different ways, and hides the difference inside one crate. On macOS the guest is a Virtual Machine (VM) that Apple's Virtualization.framework runs, with a kernel that Kiri builds and ships. On Linux there is no VM: the same guest agent, `kiri-init`, runs as a root process on the host's own kernel. `kiri-vmm` gives the daemon the same two things on both platforms: a guest that dials in over a virtio socket (vsock), a local link to the host that needs no network, and ports to connect to or listen on. Everything above the crate sees `Vm`, `Config`, `Event`, `VsockStream`, `Connector` and `Share`. This document follows one boot on each platform, then the stop protocol and the tools around the boot path.

The thesis comes from the crate comment itself:

```rust
// crates/kiri-vmm/src/lib.rs:1-4
//! Runs Kiri's Linux guest: in a VM with Apple's Virtualization.framework on
//! macOS, and as a plain root process beside the daemon on Linux, where the
//! host's own kernel runs the containers. Both give the daemon the same
//! types: a guest that dials in, and ports to connect to or listen on.
```

`kiri-vmm` is the Virtual Machine Monitor (VMM) layer: it runs a guest operating system on virtual devices. It does not implement a hypervisor. It drives the hypervisor that the operating system provides, or it skips the hypervisor when the host kernel is already the right kernel.

## One crate, two substrates

The crate is a thin platform switch. `lib.rs` chooses one module at compile time and re-exports its types under the same names.

```rust
// crates/kiri-vmm/src/lib.rs:30-39
#[cfg(target_os = "macos")]
mod apple;
#[cfg(target_os = "macos")]
pub use apple::*;

#[cfg(any(target_os = "linux", all(test, unix)))]
#[cfg_attr(not(target_os = "linux"), allow(dead_code))]
mod process;
#[cfg(target_os = "linux")]
pub use process::*;
```

The result is one Application Programming Interface (API) with two implementations. The caller writes `Vm::start(cfg)`, `vm.next_event(timeout)`, `vm.listen(port, handler)`, `vm.connect(port)`, `vm.force_stop()` and `vm.retire(graceful, forced)`, and the crate decides what those mean.

```mermaid
flowchart TD
    A[Daemon calls Guest boot] --> B[Build one Config struct]
    B --> C[Target operating system]
    C -->|macOS| D[kiri-vmm apple module]
    C -->|Linux| E[kiri-vmm process module]
    D --> F[Virtualization framework runs a VM]
    E --> G[kiri-init runs as a root process]
    F --> H[Guest dials port 1024 over vsock]
    G --> H2[Guest dials the host control socket]
    H --> I[Daemon gets GuestConnected with a stream]
    H2 --> I
    I --> J[Daemon listens and connects on numbered ports]
```

The important line in that diagram is the join at `GuestConnected`. The daemon never asks which substrate it has. It gets a stream, wraps it in a link, and talks the wire protocol that [06-guest-wire-protocol.md](06-guest-wire-protocol.md) describes.

The two `Config` structs do not carry the same meaning in every field. The macOS struct documents the real kernel, initial ramdisk (initramfs) and disk (`crates/kiri-vmm/src/apple.rs:28-49`). The Linux struct keeps the same field names so one caller builds one value, but says what actually happens:

```rust
// crates/kiri-vmm/src/process.rs:16-19
/// The same fields as on macOS, so callers build one `Config`. On Linux,
/// `initrd` names the agent binary (`kiri-init`); kernel, disk, shares,
/// memory and network fields do not apply: the host provides them.
```

Callers set the unused Linux fields to zero or empty. `guest.rs` shows this directly: `cpus: 0`, `memory_mib: 0`, `kernel: PathBuf::new()`, `cmdline: String::new()`, and `initrd: agent_binary()` (`crates/kiri/src/guest.rs:155-167`). The agent binary is `kiri-init` beside the running executable, or the path in `KIRI_AGENT` (`crates/kiri/src/guest.rs:410-415`).

## The shared types: `ShareDir` and `Share`

`ShareDir` is one host folder that the guest sees under a name. `Share` is a set of such folders under one virtiofs tag. Virtiofs is the virtio file system, and its tag is a name the guest uses to mount the shared directory set.

```rust
// crates/kiri-vmm/src/lib.rs:10-28
/// One host directory the guest sees over virtiofs, under `name`:
/// `/mnt/<tag>/<name>` in the guest.
#[derive(Debug, Clone)]
pub struct ShareDir {
    pub name: String,
    pub dir: PathBuf,
}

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

The comment is the security argument. The guest does not get `/`. The guest gets `/Users`, `/Volumes` and `/private`, each as a named entry. The producer is `mac_share_dirs`:

```rust
// crates/kiri/src/guest.rs:28-33
pub fn mac_share_dirs() -> Vec<kiri_vmm::ShareDir> {
    ["Users", "Volumes", "private"]
        .iter()
        .map(|name| kiri_vmm::ShareDir { name: (*name).to_owned(), dir: PathBuf::from("/").join(name) })
        .collect()
}
```

The tag is `kiri-mac` (`crates/kiri/src/guest.rs:18`), and the guest mounts it at `/mnt/mac` (`crates/kiri-init/src/linux/mod.rs:678-679`). So a container that bind-mounts `/mnt/mac/Users/alex` reads the Mac's home folder, and nothing else.

Why does the shape matter? Because a container is not always polite. A bind mount makes a host folder appear inside a container. If the guest shared `/`, then a container that mounts the tag, by a bind of its own root or by holding `SYS_ADMIN` (the capability that allows a mount) and running `mount -t virtiofs`, would see the whole Mac disk. That includes `~/.kiri`, the engine's state, and every file the user can read. With named directories, that container sees three folders, which is exactly the set the user chose to be bindable.

The daemon also decides which host paths a bind may name, in [12-storage-and-binds.md](12-storage-and-binds.md). The share is the transport for those paths, so it must not exceed that decision. The `name` field keeps paths stable: `/Users` appears as `Users` in the guest.

## The macOS path, step by step

`Vm::start` builds the VM on a private serial dispatch queue and returns when the framework reports the VM running.

```rust
// crates/kiri-vmm/src/apple.rs:150-171
pub fn start(cfg: Config) -> io::Result<Vm> {
    let queue = DispatchQueue::new("dev.kiri.vm", DispatchQueueAttr::SERIAL);
    let (tx, events) = mpsc::channel();
    let (started_tx, started_rx) = mpsc::sync_channel::<Result<(), String>>(1);

    let mut built: Option<io::Result<OnQueue<Inner>>> = None;
    let slot = OnQueue(&mut built);
    let q = queue.clone();
    queue.exec_sync(move || {
        let slot = slot;
        *slot.0 = Some(build(cfg, &q, tx).map(OnQueue));
        if let Some(Ok(inner)) = slot.0.as_ref() {
            let started_tx = started_tx.clone();
            let done = RcBlock::new(move |err: *mut NSError| {
                // SAFETY: the framework passes either null or a valid NSError.
                let res = unsafe { err.as_ref() }.map_or(Ok(()), |e| Err(describe(e)));
                let _ = started_tx.try_send(res);
            });
            // SAFETY: called on the VM's queue, as the framework requires.
            unsafe { inner.0.vm.startWithCompletionHandler(&done) };
        }
    });
```

The module comment states the rule: every Virtualization.framework object lives on that one queue and is touched only there (`crates/kiri-vmm/src/apple.rs:3-6`). A `DispatchQueue` is Apple's serial work queue. Objective-C objects are not safe to send between threads, and `Retained<T>` is an Objective-C object held with a reference count. The `OnQueue<T>` wrapper carries them across threads only inside closures that run on the owning queue (`crates/kiri-vmm/src/apple.rs:79-87`). The rest of Kiri sees plain Rust types and channel messages.

Construction order is fixed. Each step adds one device.

```mermaid
sequenceDiagram
    participant D as Daemon
    participant V as kiri-vmm
    participant F as Virtualization framework
    participant G as Guest agent
    D->>V: Vm start with Config
    V->>F: new VirtualMachineConfiguration
    V->>F: LinuxBootLoader with kernel URL
    V->>F: set initial ramdisk and command line
    V->>F: set generic platform configuration
    V->>F: set processor count and memory size
    V->>F: serial port to a file handle
    V->>F: socket device for vsock
    V->>F: virtio entropy device
    V->>F: traditional memory balloon device
    V->>F: block device with the data disk
    V->>F: virtiofs multiple directory share
    V->>F: Rosetta directory share on Apple silicon
    V->>F: virtio network device with address translation
    V->>F: validate the configuration
    V->>F: new VirtualMachine on the serial queue
    V->>F: start with completion handler
    F-->>V: running
    V-->>D: Vm returned
    G->>V: dial port 1024 over vsock
    V-->>D: Event GuestConnected
```

### Boot loader, platform, cores and memory

```rust
// crates/kiri-vmm/src/apple.rs:462-472
let kernel = url(&cfg.kernel)?;
let initrd = url(&cfg.initrd)?;
let boot = VZLinuxBootLoader::initWithKernelURL(VZLinuxBootLoader::alloc(), &kernel);
boot.setInitialRamdiskURL(Some(&initrd));
boot.setCommandLine(&NSString::from_str(&cfg.cmdline));

let conf = VZVirtualMachineConfiguration::new();
conf.setBootLoader(Some(&boot));
conf.setPlatform(&VZGenericPlatformConfiguration::new());
conf.setCPUCount(cfg.cpus);
conf.setMemorySize(cfg.memory_mib * 1024 * 1024);
```

`url()` fails early with `NotFound` when a path is missing, so a missing kernel is a clear error and not a framework error (`crates/kiri-vmm/src/apple.rs:450-455`). The command line comes from `Guest::vm_config`: `console=hvc0` sends the console to the virtio console, `rdinit=/init` makes `/init` the first program, `panic=-1` stops a panic from rebooting, and `swiotlb=noforce` skips an unused buffer, because the VM's virtio devices address all of memory (`crates/kiri/src/guest.rs:179-188`).

The default memory is 1024 MiB and the default number of Central Processing Unit (CPU) cores is 2, both overridable by `BootOptions` (`crates/kiri/src/guest.rs:192-193`).

### Serial console, entropy and balloon

```rust
// crates/kiri-vmm/src/apple.rs:474-497
let console = VZVirtioConsoleDeviceSerialPortConfiguration::new();
let sink = cfg.console.map(|fd| NSFileHandle::initWithFileDescriptor_closeOnDealloc(
        NSFileHandle::alloc(),
        fd.into_raw_fd(),
        true,
    ));
let attachment = VZFileHandleSerialPortAttachment::initWithFileHandleForReading_fileHandleForWriting(
    VZFileHandleSerialPortAttachment::alloc(),
    None,
    sink.as_deref(),
);
console.setAttachment(Some(&attachment));
conf.setSerialPorts(&NSArray::from_retained_slice(&[Retained::into_super(console)]));

conf.setSocketDevices(&NSArray::from_retained_slice(&[Retained::into_super(
    VZVirtioSocketDeviceConfiguration::new(),
)]));
conf.setEntropyDevices(&NSArray::from_retained_slice(&[Retained::into_super(
    VZVirtioEntropyDeviceConfiguration::new(),
)]));
// Lets the host take memory back from an idle guest.
conf.setMemoryBalloonDevices(&NSArray::from_retained_slice(&[Retained::into_super(
    VZVirtioTraditionalMemoryBalloonDeviceConfiguration::new(),
)]));
```

The serial port is write-only here: the host passes `None` for reading and a file handle for writing. The entropy device gives the guest kernel a random source. The daemon gives the console log, one file plus two rotations of at most 1 MiB each (`docs/development.md:146-151`). When `console` is `None`, the console goes nowhere and the kernel command line adds `quiet loglevel=0` (`crates/kiri/src/guest.rs:182-188`).

The balloon lets the daemon resize the guest at run time. `set_memory_target` finds the balloon device and sets a new target:

```rust
// crates/kiri-vmm/src/apple.rs:295-310
pub fn set_memory_target(&self, bytes: u64) -> Option<u64> {
    let inner = OnQueue(&self.inner.as_ref()?.0);
    let mut previous = None;
    let out = OnQueue(&mut previous);
    self.queue.exec_sync(move || {
        let (inner, out) = (inner, out);
        // SAFETY: on the VM's queue, as the framework requires.
        unsafe {
            let Some(dev) = inner.0.vm.memoryBalloonDevices().firstObject() else { return };
            let Ok(dev) = Retained::downcast::<VZVirtioTraditionalMemoryBalloonDevice>(dev) else { return };
            *out.0 = Some(dev.targetVirtualMachineMemorySize());
            dev.setTargetVirtualMachineMemorySize(bytes);
        }
    });
    previous
}
```

The method returns the previous target, so the caller can restore it. On Linux the same method returns `None`, because there is no balloon and the agent shares the host's memory as it is (`crates/kiri-vmm/src/process.rs:205-208`).

### The data disk

```rust
// crates/kiri-vmm/src/apple.rs:499-516
if let Some(disk) = &cfg.disk {
    let disk_url = url(disk)?;
    // Cached with fsync: Apple's "full" sync is much slower, and the
    // disk only holds data the host can always send again.
    let attachment = VZDiskImageStorageDeviceAttachment::initWithURL_readOnly_cachingMode_synchronizationMode_error(
        VZDiskImageStorageDeviceAttachment::alloc(),
        &disk_url,
        false,
        VZDiskImageCachingMode::Cached,
        VZDiskImageSynchronizationMode::Fsync,
    )
    .map_err(|e| io::Error::other(format!("data disk: {}", describe(&e))))?;
```

The disk is opened read-write, with cached reads and fsync synchronization. The comment states the trade: `VZDiskImageSynchronizationMode::Full` is much slower, and every byte on that disk came from the host, so the host can send it again. The guest sees it as `/dev/vda` (`crates/kiri-vmm/src/apple.rs:39`). The file is an Apple File System (APFS) copy-on-write clone of an empty ext4 template, so it costs nothing until written (`crates/kiri/src/guest.rs:417-420`).

### Directory sharing and Rosetta

```rust
// crates/kiri-vmm/src/apple.rs:518-535
let mut shares = Vec::new();
if let Some(s) = &cfg.share {
    // Named directories under one tag: the guest gets /Users,
    // /Volumes and /private, not the disk they sit on.
    let mut names: Vec<Retained<NSString>> = Vec::with_capacity(s.dirs.len());
    let mut dirs: Vec<Retained<VZSharedDirectory>> = Vec::with_capacity(s.dirs.len());
    for d in &s.dirs {
        let dir_url = url(&d.dir)?;
        names.push(NSString::from_str(&d.name));
        dirs.push(VZSharedDirectory::initWithURL_readOnly(VZSharedDirectory::alloc(), &dir_url, false));
    }
    let (keys, values): (Vec<&NSString>, Vec<&VZSharedDirectory>) = (names.iter().map(|n| &**n).collect(), dirs.iter().map(|d| &**d).collect());
    let directories = NSDictionary::from_slices(&keys, &values);
    let share = VZMultipleDirectoryShare::initWithDirectories(VZMultipleDirectoryShare::alloc(), &directories);
    let fs = VZVirtioFileSystemDeviceConfiguration::initWithTag(VZVirtioFileSystemDeviceConfiguration::alloc(), &NSString::from_str(&s.tag));
    fs.setShare(Some(&share));
    shares.push(Retained::into_super(fs));
}
```

A dictionary maps each name to a `VZSharedDirectory`, and `VZMultipleDirectoryShare` presents the set under one tag. The directories are read-write here (the `readOnly` argument is `false`).

Rosetta translates x86-64 instructions for Apple silicon. Rosetta for Linux exists only on Apple silicon. The code checks both the target architecture and the installed state:

```rust
// crates/kiri-vmm/src/apple.rs:536-547
// Rosetta for Linux exists only on Apple Silicon.
#[cfg(target_arch = "aarch64")]
if let Some(tag) = cfg.rosetta_tag.as_ref().filter(|_| rosetta_installed()) {
    match VZLinuxRosettaDirectoryShare::initWithError(VZLinuxRosettaDirectoryShare::alloc()) {
        Ok(rosetta) => {
            let fs = VZVirtioFileSystemDeviceConfiguration::initWithTag(VZVirtioFileSystemDeviceConfiguration::alloc(), &NSString::from_str(tag));
            fs.setShare(Some(&rosetta));
            shares.push(Retained::into_super(fs));
        }
        Err(e) => eprintln!("kiri-vmm: Rosetta unavailable: {}", describe(&e)),
    }
}
```

`rosetta_installed` asks `VZLinuxRosettaDirectoryShare::availability()` and compares with `VZLinuxRosettaAvailability::Installed` (`crates/kiri-vmm/src/apple.rs:436-441`). On an Intel Mac the function returns `false`, because the framework has no Rosetta for Linux there, and the guest is already x86-64 (`crates/kiri-vmm/src/apple.rs:443-448`). The daemon asks for the tag `rosetta` (`crates/kiri/src/guest.rs:204`), and the guest registers it with binfmt_misc, as `docs/development.md:105-111` says.

### The network card

```rust
// crates/kiri-vmm/src/apple.rs:552-559
if let Some(mac) = &cfg.nat_mac {
    let net = VZVirtioNetworkDeviceConfiguration::new();
    net.setAttachment(Some(&VZNATNetworkDeviceAttachment::new()));
    let parsed = VZMACAddress::initWithString(VZMACAddress::alloc(), &NSString::from_str(mac))
        .ok_or_else(|| io::Error::new(io::ErrorKind::InvalidInput, format!("bad MAC address {mac}")))?;
    net.setMACAddress(&parsed);
    conf.setNetworkDevices(&NSArray::from_retained_slice(&[Retained::into_super(net)]));
}
```

The card is attached only when `nat_mac` is set, and `Guest::vm_config` sets it only when the data disk is attached and shared Network Address Translation (NAT) is enabled (`crates/kiri/src/guest.rs:201`). The guest sees it as `eth0` (`crates/kiri-init/src/linux/net.rs:13`). `nat_mac` documents why a stable Media Access Control (MAC) address matters: it keeps the Dynamic Host Configuration Protocol (DHCP) lease stable (`crates/kiri-vmm/src/apple.rs:46-48`).

### Validate, create, listen, start

```rust
// crates/kiri-vmm/src/apple.rs:561-573
conf.validateWithError().map_err(|e| io::Error::other(format!("invalid VM config: {}", describe(&e))))?;

let vm = VZVirtualMachine::initWithConfiguration_queue(VZVirtualMachine::alloc(), &conf, queue);
let vm_delegate = VmDelegate::new(events.clone());
vm.setDelegate(Some(ProtocolObject::from_ref(&*vm_delegate)));

let listener = VZVirtioSocketListener::new();
let listener_delegate = ListenerDelegate::new(events);
listener.setDelegate(Some(ProtocolObject::from_ref(&*listener_delegate)));
let socket = vm.socketDevices().firstObject().ok_or_else(|| io::Error::other("VM has no vsock device"))?;
let socket: Retained<VZVirtioSocketDevice> = Retained::downcast(socket)
    .map_err(|_| io::Error::other("vsock device has an unexpected type"))?;
socket.setSocketListener_forPort(&listener, cfg.agent_port);
```

`validateWithError` runs before any object is created, so a bad configuration is an error from `build` and no VM starts. The delegates are held in `Inner`, because Objective-C delegates are weak references and would vanish otherwise (`crates/kiri-vmm/src/apple.rs:68-77`).

`Vm::start` then waits up to 30 seconds for the completion handler. If the framework reports an error, the error says why. If the wait expires, the error is `TimedOut` with the text "VM did not start within 30 s" (`crates/kiri-vmm/src/apple.rs:175-179`).

## Every `VZ` class, and its job

Every class name starts with `VZ`; the manifest names each framework feature flag that the bindings need.

```toml
# crates/kiri-vmm/Cargo.toml:18-35
objc2-virtualization = { version = "0.3.2", default-features = false, features = [
    "std", "block2", "dispatch2",
    "VZBootLoader", "VZLinuxBootLoader", "VZPlatformConfiguration", "VZGenericPlatformConfiguration",
    "VZVirtualMachine", "VZVirtualMachineConfiguration", "VZVirtualMachineDelegate",
    "VZSerialPortConfiguration", "VZVirtioConsoleDeviceSerialPortConfiguration",
    "VZSerialPortAttachment", "VZFileHandleSerialPortAttachment",
    "VZSocketDevice", "VZSocketDeviceConfiguration", "VZVirtioSocketDevice", "VZVirtioSocketDeviceConfiguration",
    "VZVirtioSocketListener", "VZVirtioSocketConnection",
    "VZEntropyDeviceConfiguration", "VZVirtioEntropyDeviceConfiguration",
    "VZMemoryBalloonDeviceConfiguration", "VZVirtioTraditionalMemoryBalloonDeviceConfiguration",
    "VZMemoryBalloonDevice", "VZVirtioTraditionalMemoryBalloonDevice",
    "VZStorageDeviceConfiguration", "VZVirtioBlockDeviceConfiguration",
    "VZStorageDeviceAttachment", "VZDiskImageStorageDeviceAttachment",
    "VZNetworkDeviceConfiguration", "VZVirtioNetworkDeviceConfiguration",
    "VZNetworkDeviceAttachment", "VZNATNetworkDeviceAttachment", "VZMACAddress",
    "VZDirectorySharingDeviceConfiguration", "VZVirtioFileSystemDeviceConfiguration",
    "VZDirectoryShare", "VZSingleDirectoryShare", "VZMultipleDirectoryShare", "VZSharedDirectory", "VZLinuxRosettaDirectoryShare",
] }
```

| Class | Job in `kiri-vmm` |
|-------|-------------------|
| `VZVirtualMachine` | The VM object. Holds the configuration, state, devices and delegate. |
| `VZVirtualMachineConfiguration` | The builder for every device, CPU and memory setting. |
| `VZVirtualMachineDelegate` | Receives `guestDidStopVirtualMachine:` and `virtualMachine:didStopWithError:`. |
| `VZBootLoader` | Base class for the boot method. |
| `VZLinuxBootLoader` | Boots a Linux kernel with an optional initial ramdisk and a command line. |
| `VZPlatformConfiguration` | Base class for the platform identity. |
| `VZGenericPlatformConfiguration` | The generic Linux platform description. |
| `VZSerialPortConfiguration` | Base class for serial ports. |
| `VZVirtioConsoleDeviceSerialPortConfiguration` | The virtio console serial port. |
| `VZSerialPortAttachment` | Base class for what the port is attached to. |
| `VZFileHandleSerialPortAttachment` | Writes the console to a file descriptor. |
| `VZSocketDeviceConfiguration` | Base class for socket devices. |
| `VZVirtioSocketDeviceConfiguration` | The virtio socket device that carries vsock. |
| `VZSocketDevice` | Base class for the device at run time. |
| `VZVirtioSocketDevice` | The running vsock device. Sets listeners and opens guest streams. |
| `VZVirtioSocketListener` | One listener bound to one port. |
| `VZVirtioSocketConnection` | One accepted or opened stream. Owns the file descriptor. |
| `VZEntropyDeviceConfiguration` | Base class for entropy. |
| `VZVirtioEntropyDeviceConfiguration` | The virtio random number device. |
| `VZMemoryBalloonDeviceConfiguration` | Base class for balloon devices. |
| `VZVirtioTraditionalMemoryBalloonDeviceConfiguration` | Declares the traditional balloon. |
| `VZMemoryBalloonDevice` | Base class for the running balloon. |
| `VZVirtioTraditionalMemoryBalloonDevice` | The running balloon. `setTargetVirtualMachineMemorySize` lives here. |
| `VZStorageDeviceConfiguration` | Base class for block devices. |
| `VZVirtioBlockDeviceConfiguration` | One virtio block device. |
| `VZStorageDeviceAttachment` | Base class for the backing store. |
| `VZDiskImageStorageDeviceAttachment` | A disk image file, with caching and synchronization modes. |
| `VZNetworkDeviceConfiguration` | Base class for network cards. |
| `VZVirtioNetworkDeviceConfiguration` | One virtio network card. |
| `VZNetworkDeviceAttachment` | Base class for what the card is attached to. |
| `VZNATNetworkDeviceAttachment` | Apple's shared NAT network. |
| `VZMACAddress` | Parses and holds the card's MAC address. |
| `VZDirectorySharingDeviceConfiguration` | Base class for directory sharing. |
| `VZVirtioFileSystemDeviceConfiguration` | One virtiofs device, identified by a tag. |
| `VZDirectoryShare` | Base class for a share. |
| `VZSharedDirectory` | One host directory, read-only or not. |
| `VZSingleDirectoryShare` | Imported single-folder share. The build uses the multiple form. |
| `VZMultipleDirectoryShare` | A dictionary of names to `VZSharedDirectory`. |
| `VZLinuxRosettaDirectoryShare` | Rosetta for Linux, shared over virtiofs. |

`VZDirectoryShare` and `VZSingleDirectoryShare` appear in the feature list, but `build` constructs `VZMultipleDirectoryShare` (`crates/kiri-vmm/src/apple.rs:531`). No code in the crate creates a `VZSingleDirectoryShare`.

## The vsock listener: the guest dials first

The control channel starts with the guest. `build` sets a `VZVirtioSocketListener` on `cfg.agent_port`, which the daemon always sets to `kiri_proto::HOST_PORT`. That constant is 1024, and the shared protocol crate defines it so both sides agree:

```rust
// crates/kiri-proto/src/lib.rs:18-19
/// vsock port the host listens on; the guest dials it once it is ready.
pub const HOST_PORT: u32 = 1024;
```

The crate ships in the guest agent too, so the guest does not need a copy of the number. It links the same constant.

When the guest connects, the framework calls the listener delegate.

```rust
// crates/kiri-vmm/src/apple.rs:687-708
impl ListenerDelegate {
    fn accept(&self, conn: &VZVirtioSocketConnection) -> bool {
        {
            let mut connections = self.ivars().connections.borrow_mut();
            // Once the control channel is up, anything else dialing this port
            // is a container that got hold of a vsock socket: refused, so the
            // framework closes it, rather than retained for the VM's lifetime.
            if !connections.is_empty() {
                return false;
            }
            // SAFETY: the connection owns a valid descriptor while it is alive;
            // the duplicate gives the caller its own independent reference.
            let fd = unsafe { libc::dup(conn.fileDescriptor()) };
            if fd < 0 {
                return false;
            }
            // SAFETY: `fd` is a fresh descriptor that nothing else owns.
            let owned = unsafe { OwnedFd::from_raw_fd(fd) };
            connections.push(conn.retain());
            self.ivars().events.send(Event::GuestConnected(owned)).is_ok()
        }
    }
```

First, a second connection to port 1024 is refused, because after the control channel exists another connection to that port can only come from a container that found a vsock socket. Second, the file descriptor is duplicated, so the caller owns a stream independent of the connection object. Third, the connection object is retained, because the framework closes the socket when that object is released (`crates/kiri-vmm/src/apple.rs:657-663`).

```mermaid
sequenceDiagram
    participant G as Guest agent
    participant F as vsock device
    participant L as ListenerDelegate
    participant D as Daemon
    participant C as Connector
    G->>F: dial port 1024
    F->>L: shouldAcceptNewConnection
    L->>L: dup the file descriptor
    L-->>D: GuestConnected event
    D->>F: listen on its registered ports
    D->>C: ask for a connector
    C->>F: connect to the guest relay ports
    F-->>C: VZVirtioSocketConnection
    C-->>D: VsockStream with a dup file descriptor
```

`Guest::start` waits 10 seconds for that event (`crates/kiri/src/guest.rs:216-223`). The boot needs no polling, because there is nothing to poll: the guest sends the event when it is ready.

`VmLink::new` takes the file descriptor and the VM, starts the frame channel on the stream, and keeps a `Connector` for later (`crates/kiri/src/daemon/vmlink.rs:553-579`). The link is the object that [06-guest-wire-protocol.md](06-guest-wire-protocol.md) describes.

The daemon also starts work. `Vm::listen` adds a listener for a port at run time:

```rust
// crates/kiri-vmm/src/apple.rs:314-339
pub fn listen(&self, port: u32, handler: Handler) -> io::Result<()> {
    if self.closing.load(Ordering::Acquire) {
        return Err(io::Error::new(io::ErrorKind::NotConnected, "the VM is retiring"));
    }
    let Some(inner) = self.inner.as_ref() else { return Err(io::Error::other("VM is gone")) };
    let inner = OnQueue(&inner.0);
    let handler = OnQueue(handler);
    let queue = self.queue.clone();
    let mut result = Err(io::Error::other("vsock device missing"));
    let out = OnQueue(&mut result);
    self.queue.exec_sync(move || {
        let (inner, handler, out) = (inner, handler, out);
        // SAFETY: on the VM's queue, as the framework requires.
        unsafe {
            let device = inner.0.vm.socketDevices().firstObject();
            let Some(device) = device.and_then(|d| Retained::downcast::<VZVirtioSocketDevice>(d).ok()) else { return };
            let listener = VZVirtioSocketListener::new();
            let delegate = PortDelegate::new(handler.0, queue);
            listener.setDelegate(Some(ProtocolObject::from_ref(&*delegate)));
            device.setSocketListener_forPort(&listener, port);
            inner.0.extra.borrow_mut().push((listener, delegate));
            *out.0 = Ok(());
        }
    });
    result
}
```

Each listener and its delegate go into `inner.extra`, so they live as long as the VM. The handler runs on the VM's queue, and its documentation says it should hand the stream to a thread and return (`crates/kiri-vmm/src/apple.rs:288-290`). A handler that blocks there would stop every framework callback.

The daemon registers up to five ports after boot (`crates/kiri/src/daemon/engine.rs:2136-2151`):

| Port | Constant | Purpose |
|------|----------|---------|
| 1026 | `ports::HOST_BOUND_PORT` | `host.docker.internal`: the guest dials back for each connection. |
| 1027 | `ports::SSH_AGENT_PORT` | Secure Shell agent forwarding. |
| 1036 | `ports::ENGINE_API_PORT` | The engine API for containers that mount the Docker socket. macOS only. |
| 1037 | `kiri_proto::DNS_RELAY_PORT` | Domain Name System lookups the guest cannot answer. macOS only. |
| 1038 | `kiri_proto::EGRESS_TCP_PORT` | Outbound Transmission Control Protocol (TCP) to Virtual Private Network (VPN) routes. |

The third shape is the host opening a stream to a port that the guest listens on. `Connector::connect` does that:

```rust
// crates/kiri-vmm/src/apple.rs:366-414
impl Connector {
    /// Opens a stream to a port the guest listens on.
    pub fn connect(&self, port: u32) -> io::Result<VsockStream> {
        if self.closing.load(Ordering::Acquire) {
            return Err(io::Error::new(io::ErrorKind::NotConnected, "the VM is retiring"));
        }
        let Some(owner) = self.owner.upgrade() else { return Err(io::Error::other("VM is gone")) };
        let vm = owner.vm.read().unwrap_or_else(|e| e.into_inner());
        if self.closing.load(Ordering::Acquire) {
            return Err(io::Error::new(io::ErrorKind::NotConnected, "the VM is retiring"));
        }
        let Some(vm) = vm.as_ref() else { return Err(io::Error::other("VM is gone")) };
        let vm = OnQueue(&vm.0);
        let (tx, rx) = mpsc::sync_channel::<Result<OnQueue<Retained<VZVirtioSocketConnection>>, String>>(1);
        owner.queue.exec_sync(move || {
            let vm = vm;
            // SAFETY: on the VM's queue, as the framework requires.
            unsafe {
                let device = vm.0.socketDevices().firstObject();
                let Some(device) = device.and_then(|d| Retained::downcast::<VZVirtioSocketDevice>(d).ok()) else {
                    let _ = tx.try_send(Err("VM has no vsock device".into()));
                    return;
                };
                let done = RcBlock::new(move |conn: *mut VZVirtioSocketConnection, err: *mut NSError| {
                    let result = match (conn.as_ref(), err.as_ref()) {
                        (Some(c), _) => Ok(OnQueue(c.retain())),
                        (None, Some(e)) => Err(describe(e)),
                        (None, None) => Err("vsock connect failed".into()),
                    };
                    let _ = tx.try_send(result);
                });
                device.connectToPort_completionHandler(port, &done);
            }
        });
        let conn = match rx.recv_timeout(Duration::from_secs(5)) {
            Ok(Ok(c)) => c,
            Ok(Err(e)) => return Err(io::Error::new(io::ErrorKind::ConnectionRefused, e)),
            Err(_) => return Err(io::Error::new(io::ErrorKind::TimedOut, "vsock connect timed out")),
        };
        // SAFETY: the connection owns a valid descriptor while it is alive;
        // the duplicate is ours and independent of it.
        let fd = unsafe { libc::dup(conn.0.fileDescriptor()) };
        if fd < 0 {
            return Err(io::Error::last_os_error());
        }
        // SAFETY: `fd` is a fresh descriptor that nothing else owns.
        let fd = unsafe { OwnedFd::from_raw_fd(fd) };
        Ok(VsockStream { fd, conn: Some(conn), queue: owner.queue.clone() })
    }
}
```

A connect waits for the guest. The `Connector` exists for that reason: it holds a weak reference to the VM owner, not the `Vm`, so many threads can connect at once. The comment on `connector()` states it: holding the `Vm` would make connects take turns (`crates/kiri-vmm/src/apple.rs:346-351`). The timeout is 5 seconds.

The relay ports belong to the guest. The agent listens on 1025 for TCP, 1029 for User Datagram Protocol (UDP), and 1030 for framed TCP (`crates/kiri-init/src/linux/relay.rs:12-23`). The host opens a stream to one of them and writes a six-byte header, four bytes of Internet Protocol (IP) address and two bytes of port (`crates/kiri/src/daemon/ports.rs:1402-1408`). The 1030 port exists because the framework drops a guest's vsock half-close, a shutdown of one stream direction, that follows data too closely. The framed port sends an explicit empty frame as the end marker instead (`crates/kiri-init/src/linux/relay.rs:18-23`).

## The Linux path: the same guest, no VM

`process.rs` starts the same agent as a root process. The module comment gives the whole contract:

```rust
// crates/kiri-vmm/src/process.rs:1-4
//! Linux: no VM. The guest agent (`kiri-init`) runs as a root process on the
//! host's kernel, and the vsock ports become unix sockets in a private
//! directory: the agent listens on `g<port>.sock`, the daemon on
//! `h<port>.sock`. Everything above this module is unchanged.
```

The start is short:

```rust
// crates/kiri-vmm/src/process.rs:116-149
pub fn start(cfg: Config) -> io::Result<Vm> {
    // The agent's sockets take root commands, so their folder must be
    // root's alone: /run, not an inherited XDG_RUNTIME_DIR (`sudo -E`
    // keeps the user's, where they could have put the folder first).
    let dir = runtime_directory(Path::new("/run"));
    // Made private in one step; an existing entry (a planted folder or
    // link) fails it rather than being used.
    std::os::unix::fs::DirBuilderExt::mode(&mut std::fs::DirBuilder::new(), 0o700).create(&dir)?;
    let (sender, events) = mpsc::channel();
    // The agent's first dial: the host's control connection.
    let control = UnixListener::bind(dir.join(format!("h{}.sock", cfg.agent_port)))?;
    let tx = sender.clone();
    std::thread::Builder::new().name("kiri-agent-accept".into()).spawn(move || {
        if let Ok((s, _)) = control.accept() {
            let _ = tx.send(Event::GuestConnected(OwnedFd::from(s)));
        }
    })?;
    let mut cmd = Command::new(&cfg.initrd);
    cmd.env("KIRI_AGENT_DIR", &dir).env_remove("KIRI_SOCKET");
    if let Some(data) = &cfg.disk {
        cmd.env("KIRI_AGENT_DATA", data);
    } else {
        cmd.env_remove("KIRI_AGENT_DATA");
    }
    if let Some(fd) = cfg.console {
        cmd.stderr(std::process::Stdio::from(fd.try_clone()?)).stdout(std::process::Stdio::from(fd));
    } else {
        cmd.stdout(std::process::Stdio::null());
    }
    let child = Arc::new(Mutex::new(cmd.spawn().map_err(|e| io::Error::new(e.kind(), format!("starting {}: {e}", cfg.initrd.display())))?));
    let stopped = Arc::new(Mutex::new(OnStop::default()));
    watch(child.clone(), sender, stopped.clone())?;
    Ok(Vm { dir, child, events, closing: Arc::new(AtomicBool::new(false)), retired: false, stopped })
}
```

The socket directory is under `/run`, not under the caller's runtime directory. The comment gives the attack: `sudo -E` keeps `XDG_RUNTIME_DIR`, and the user could have made the folder first. A folder that already exists makes `create` fail, so the daemon never adopts a planted folder or a symbolic link. The directory name includes the process identifier and a counter, so two generations never share one (`crates/kiri-vmm/src/process.rs:65-68`).

The host binds `h1024.sock` before it starts the agent, then accepts one connection in a thread. That is the same control channel as on macOS, with a different transport. The agent gets `KIRI_AGENT_DIR` for the socket folder and `KIRI_AGENT_DATA` for the data disk, and `KIRI_SOCKET` is removed from its environment.

After the agent is up, the guest can listen on `g<port>.sock`, and the host can listen on `h<port>.sock`. `Vm::listen` creates a unix listener and a thread per port:

```rust
// crates/kiri-vmm/src/process.rs:210-224
/// Accepts the agent's connections to `port`.
pub fn listen(&self, port: u32, handler: Handler) -> io::Result<()> {
    if self.closing.load(Ordering::Acquire) {
        return Err(io::Error::new(io::ErrorKind::NotConnected, "the VM is retiring"));
    }
    let path = self.dir.join(format!("h{port}.sock"));
    let _ = std::fs::remove_file(&path);
    let l = UnixListener::bind(&path)?;
    std::thread::Builder::new().name(format!("kiri-agent-{port}")).spawn(move || {
        for s in l.incoming().flatten() {
            handler(VsockStream { fd: OwnedFd::from(s) });
        }
    })?;
    Ok(())
}
```

`Connector::connect` waits for the agent's listener to appear. The agent creates its listeners just after it connects, so the loop retries `NotFound` and `ConnectionRefused` every 5 milliseconds for up to 2 seconds (`crates/kiri-vmm/src/process.rs:248-263`).

What the Linux path shares with macOS: the same `Config` field names, `Event` variants, `VsockStream`, `Handler`, and the same `listen`, `connect`, `connector`, `force_stop`, `retire`, `is_running` and `next_event`. Above `kiri-vmm`, nothing changes.

What it cannot do:

- No VM and no hypervisor: containers use the host kernel.
- No balloon: `set_memory_target` returns `None` (`crates/kiri-vmm/src/process.rs:205-208`).
- No vsock: the ports are unix sockets in a private directory.
- No Rosetta: `rosetta_installed` returns `false` (`crates/kiri-vmm/src/process.rs:79-82`).
- Root is required: `is_supported` checks `libc::geteuid() == 0`, because containers need namespaces, cgroups and netlink, the kernel interface for network setup (`crates/kiri-vmm/src/process.rs:110-114`).

One problem is unique to this path. The agent's control socket is inherited by its children. A child that hung before closing its copy keeps the socket open after the agent is gone, so the daemon never sees the end of the stream. The `on_stop` hook exists for that: when the process exits, the hook shuts the socket down. `VmLink::new` registers it under `cfg(target_os = "linux")` (`crates/kiri/src/daemon/vmlink.rs:555-570`).

## `stop.rs`: stop protocol, timeouts, forced stop

`stop.rs` is shared by both platforms. It has one function and one helper.

```rust
// crates/kiri-vmm/src/stop.rs:4-23
pub(crate) fn retire(
    mut stopped: impl FnMut() -> io::Result<bool>,
    mut force: impl FnMut(Duration) -> io::Result<()>,
    graceful: Duration,
    forced: Duration,
) -> io::Result<()> {
    if wait(&mut stopped, Instant::now() + graceful)? {
        return Ok(());
    }
    let deadline = Instant::now() + forced;
    force(deadline.saturating_duration_since(Instant::now()))?;
    if wait(&mut stopped, deadline)? {
        Ok(())
    } else {
        Err(io::Error::new(
            io::ErrorKind::TimedOut,
            "the previous VM did not stop",
        ))
    }
}
```

The protocol has four steps. Wait for a natural stop until the graceful deadline. If it happened, return `Ok`. If not, ask for a forced stop with the time that is left, then wait again. Return `Ok` only if the stop is confirmed, and `TimedOut` otherwise.

The helper polls with a 10 millisecond cap on each sleep:

```rust
// crates/kiri-vmm/src/stop.rs:25-36
fn wait(stopped: &mut impl FnMut() -> io::Result<bool>, deadline: Instant) -> io::Result<bool> {
    loop {
        if stopped()? {
            return Ok(true);
        }
        let left = deadline.saturating_duration_since(Instant::now());
        if left.is_zero() {
            return Ok(false);
        }
        std::thread::sleep(left.min(Duration::from_millis(10)));
    }
}
```

The tests state the safety rule: a force request does not prove the machine stopped. `a_force_request_does_not_prove_the_machine_stopped` asserts that `Ok` from the force closure still gives `TimedOut` when `stopped` stays false (`crates/kiri-vmm/src/stop.rs:43-57`). A status error is not a stop confirmation, and a force error is returned as it is (`crates/kiri-vmm/src/stop.rs:85-101`). The function fails closed.

The numbers come from the callers: `VmLink::retire` passes 10 seconds graceful and 10 seconds forced (`crates/kiri/src/daemon/vmlink.rs:972-975`). A replacement must not open the data disk until the previous VM stopped and released it (`docs/development.md:161-167`).

The macOS side supplies the two closures. `is_stopped` counts both `Stopped` and `Error` as stopped, because `Error` is where a VM ends up when its process dies, so it has let go of its disk (`crates/kiri-vmm/src/apple.rs:221-234`). `force_stop_checked` calls `stopWithCompletionHandler` only if `canStop` is true, returns `Ok` at once for a stopped or failed VM, and otherwise reports that the VM cannot be stopped (`crates/kiri-vmm/src/apple.rs:193-219`). The public `force_stop()` uses a 10 second timeout and ignores the result, for the drop path.

`Vm::retire` also retires the connection owner after the stop, using the total deadline:

```rust
// crates/kiri-vmm/src/apple.rs:237-249
pub fn retire(&mut self, graceful: Duration, forced: Duration) -> io::Result<()> {
    let deadline = Instant::now() + graceful + forced;
    self.closing.store(true, Ordering::Release);
    super::stop::retire(|| Ok(self.is_stopped()), |timeout| self.force_stop_checked(timeout), graceful, forced)?;
    if let Some(connection) = &self.connection {
        connection.retire(deadline)?;
    }
    self.connection.take();
    if let Some(inner) = self.inner.take() {
        self.queue.exec_sync(move || drop(inner));
    }
    Ok(())
}
```

`ConnectionOwner::retire` waits for every open connection to finish, then releases the VM on its queue. If the deadline passes first, it returns `TimedOut` with "VM connections did not finish retiring" (`crates/kiri-vmm/src/apple.rs:118-140`). The `closing` flag is set before anything else, so new `listen` and `connect` calls refuse at once with `NotConnected` and the message "the VM is retiring".

## `kiri boot`: measure the boot path

`kiri boot` boots the guest, times each stage, measures round-trip latency, powers the guest off, and prints the results. It starts with the usage line and two options:

```rust
// crates/kiri/src/boot.rs:8-9
const USAGE: &str = "usage: kiri boot [--console] [--pings N]";
```

`--console` sends the guest console to stdout. `--pings` sets the number of sequential round trips, and its default is 1000 (`crates/kiri/src/boot.rs:18`).

The body runs the stages in order and prints them:

```rust
// crates/kiri/src/boot.rs:33-58
let mut guest = Guest::boot(&opts)?;
let t = guest.timings;
let hello = guest.hello;
let latency = if pings > 0 { Some(guest.ping(pings)?) } else { None };
let stopped = guest.shutdown();

let ms = |d: Duration| d.as_secs_f64() * 1e3;
let us = |d: Duration| d.as_secs_f64() * 1e6;
println!("kiri boot");
println!("  VM configured + started     {:8.1} ms", ms(t.vm_started));
println!("  agent ready                 {:8.1} ms", ms(t.agent_ready));
println!("  guest: kernel -> PID 1      {:8.1} ms", ms(t.kernel));
println!("  guest: PID 1 -> ready       {:8.1} ms", ms(t.init));
println!(
    "  guest memory                {:8} MiB total, {} MiB available",
    hello.mem_total_kib / 1024,
    hello.mem_available_kib / 1024
);
if let Some(l) = latency {
    println!("  vsock round trip ({pings:>5})    p50 {:6.1} µs   p99 {:6.1} µs", us(l.p50), us(l.p99));
}
match stopped {
    Ok(d) => println!("  shutdown -> stopped         {:8.1} ms", ms(d)),
    Err(e) => println!("  shutdown                    {e}"),
}
```

`BootTimings` has four fields, and each has a stated point of measurement (`crates/kiri/src/guest.rs:40-51`):

| Field | Measured from | Measured to |
|-------|---------------|-------------|
| `vm_started` | Before `Vm::start` | `Vm::start` returned |
| `agent_ready` | Before `Vm::start` | The `Hello` message arrived |
| `kernel` | Kernel start, reported by the guest | Process Identifier 1 start |
| `init` | Process Identifier 1 start | Agent ready |

The first two are host-side, and the last two come from the guest's `Hello`, the agent's first message on the control stream, in nanoseconds (`crates/kiri/src/guest.rs:255-258`). The split shows how much of the boot is the hypervisor and how much is the guest.

`Guest::ping` sends `Ping(seq)`, waits for `Pong(seq)`, sorts the round trips, and takes the 50th and 99th percentiles by index (`crates/kiri/src/guest.rs:262-281`). The printout labels them p50 and p99 in microseconds.

`Guest::shutdown` sends `Msg::Shutdown`, then waits up to 10 seconds for `Event::Stopped`. If no event arrives, it calls `force_stop()` and returns `TimedOut` with "guest did not power off; forced" (`crates/kiri/src/guest.rs:352-366`). The command prints that error in place of a duration.

## `vmnet.rs`: the NAT network and its fallback

The Virtualization.framework NAT card is not configured by Kiri. macOS runs the shared NAT network, and the guest asks it for an address over DHCP. `vmnet.rs` exists for the case where DHCP does not answer. The module comment names the subject: network discovery and address selection for the VM uplink fallback (`crates/kiri/src/daemon/vmnet.rs:1-2`).

```rust
// crates/kiri/src/daemon/vmnet.rs:238-245
pub fn discover_uplink(store_root: &Path) -> Result<(Bridge, [u8; 4]), String> {
    let bridge = current_bridge().ok_or_else(|| "no macOS vmnet bridge interface (bridge100) found".to_owned())?;
    let vm_mac = std::fs::read_to_string(store_root.join("vm/mac")).ok().and_then(|s| parse_mac(&s));
    let leases = std::fs::read_to_string("/var/db/dhcpd_leases").map(|t| parse_dhcpd_leases(&t)).unwrap_or_default();
    let ip = pick_ip(bridge.gateway, bridge.prefix, vm_mac, &leases)
        .ok_or_else(|| format!("no free IPv4 address left on {} ({}/{})", bridge.name, Ipv4Addr::from(bridge.gateway), bridge.prefix))?;
    Ok((bridge, ip))
}
```

It returns a bridge and one free address.

Four functions feed it:

1. `parse_vmnet_plist` reads `Shared_Net_Address` and `Shared_Net_Mask` from `/Library/Preferences/SystemConfiguration/com.apple.vmnet.plist`, assumes a 24-bit prefix when the mask is missing, and rejects an unusable gateway such as `127.0.0.1` (`crates/kiri/src/daemon/vmnet.rs:42-59`).
2. `live_bridges` calls `getifaddrs` and keeps interfaces named `bridge*` that are up and have an IPv4 address (`crates/kiri/src/daemon/vmnet.rs:200-224`).
3. `pick_bridge` prefers a bridge on the plist subnet, then `bridge100`, then the lowest `bridge` number at or above 100 (`crates/kiri/src/daemon/vmnet.rs:123-140`).
4. `pick_ip` avoids the network, broadcast and gateway addresses and other MAC addresses' leases, and prefers the VM's own lease (`crates/kiri/src/daemon/vmnet.rs:144-161`).

The fallback runs after DHCP fails: the daemon calls `vm.uplink()` for 2 seconds, 100 milliseconds apart. On success the mode is `dhcp`. Otherwise `discover_uplink` finds a bridge and address, `vm.set_uplink` applies them, and the mode is `static-fallback`. If that fails, the mode is `fallback-failed`, and the warning names any process that holds UDP port 67, the DHCP server port, which `udp67_holder` reads from `netstat -anv -p udp` (`crates/kiri/src/daemon/engine.rs:1989-2032`, `crates/kiri/src/daemon/vmnet.rs:265-275`).

Why does the VM need a host network at all? The uplink is the guest's path outside the VM. Image pulls, container egress, published ports and the guest's own DHCP and Domain Name System setup all use `eth0`, which is configured by DHCP from Apple's NAT (`crates/kiri-init/src/linux/net.rs:1-2`). When shared NAT is off, the guest boots without a Network Interface Card (NIC) and the uplink address is 0 (`crates/kiri-init/src/linux/net.rs:862`).

Shared NAT is on by default. `shared_nat()` reads `KIRI_SHARED_NAT`, then `vm.json`'s `shared_nat`, then falls back to `true`. Its comment says that setting it to `false` avoids starting macOS `InternetSharing`, the shared NAT service (`crates/kiri/src/daemon/engine.rs:419-428`). The flag also controls whether the NAT card is attached at boot (`crates/kiri/src/guest.rs:201`). With the card off, the daemon skips the uplink and subnet registration.

## `vmcpu.rs`: CPU time, and where the CPU count is decided

The file measures how much Central Processing Unit (CPU) time the VM has used. It does not choose the CPU count, because the two jobs live in different modules.

On macOS the VM runs in Virtualization's own process, not in the daemon. `vmcpu.rs` finds that process and reads its usage:

```rust
// crates/kiri/src/daemon/vmcpu.rs:60-72
pub fn cpu_ns() -> Option<u64> {
    let mut pid = VM_PID.load(Ordering::Relaxed);
    if pid == 0 || !is_ours(pid) {
        pid = find()?;
        VM_PID.store(pid, Ordering::Relaxed);
    }
    let ticks = cpu_of(pid)?;
    // rusage times are in Mach time units: nanoseconds on Intel, not on Apple silicon.
    let mut tb = libc::mach_timebase_info { numer: 0, denom: 0 };
    // SAFETY: tb is the struct the call fills.
    unsafe { libc::mach_timebase_info(&mut tb) };
    Some(if tb.denom == 0 { ticks } else { (ticks as u128 * tb.numer as u128 / tb.denom as u128) as u64 })
}
```

`find` walks every process identifier with `proc_listallpids`, and `is_ours` keeps a process whose path contains `com.apple.Virtualization.VirtualMachine`. It also checks ownership: the process must be the engine, or whatever macOS holds responsible for it, since the window may have started the engine (`crates/kiri/src/daemon/vmcpu.rs:16-49`). The responsible-process lookup uses `dlsym`, so the private symbol is looked up, not linked (`crates/kiri/src/daemon/vmcpu.rs:11-26`). Usage comes from `proc_pid_rusage` with `RUSAGE_INFO_V2`, as user time plus system time (`crates/kiri/src/daemon/vmcpu.rs:51-56`). Those values need conversion with `mach_timebase_info` on Apple silicon.

On Linux the VM runs in the daemon's own process, so the reading comes from `/proc/self/stat`:

```rust
// crates/kiri/src/daemon/vmcpu.rs:78-86
pub fn cpu_ns() -> Option<u64> {
    let stat = std::fs::read_to_string("/proc/self/stat").ok()?;
    // Fields after the command, which is in parentheses and may hold spaces.
    let rest = &stat[stat.rfind(')')? + 2..];
    let f: Vec<u64> = rest.split_whitespace().skip(11).take(2).filter_map(|v| v.parse().ok()).collect();
    // SAFETY: sysconf takes no pointers.
    let hz = unsafe { libc::sysconf(libc::_SC_CLK_TCK) }.max(1) as u64;
    (f.len() == 2).then(|| (f[0] + f[1]) * 1_000_000_000 / hz)
}
```

The two skipped fields are user time and system time in clock ticks, converted to nanoseconds with `_SC_CLK_TCK`. The `rfind(')')` handles a process name with spaces or parentheses.

The daemon pairs this reading with a timestamp to compute a rate (`crates/kiri/src/daemon/engine.rs:3696`), which `docker info` and the window show ([05-engine-container-model.md](05-engine-container-model.md)).

The CPU count decision is in `engine.rs`, and it differs by platform:

```rust
// crates/kiri/src/daemon/engine.rs:361-367
pub fn vm_cpus() -> usize {
    let max = max_cpus();
    if cfg!(target_os = "linux") {
        return max;
    }
    std::env::var("KIRI_CPUS").ok().and_then(|v| v.parse().ok()).or_else(|| resources()["cpus"].as_u64().map(|c| c as usize)).unwrap_or(2).clamp(1, max)
}
```

On macOS the order is `KIRI_CPUS`, then `vm.json`'s `cpus`, then 2, clamped between 1 and `max_cpus()`. On Linux the answer is `max_cpus()`, because there is no VM to size. `max_cpus` counts the affinity mask with `sched_getaffinity` and `CPU_COUNT` on Linux, and uses `std::thread::available_parallelism()` elsewhere, or 2 if that call fails (`crates/kiri/src/daemon/engine.rs:369-387`). The comment states the Linux intent: the count is what `docker info` reports as NCPU, from the affinity mask and not from a cgroup quota. The chosen number reaches the hypervisor through `Config::cpus` and `conf.setCPUCount(cfg.cpus)` (`crates/kiri-vmm/src/apple.rs:471`). The boot-test default is 2 (`crates/kiri/src/guest.rs:193`), and the Linux `Config` passes 0 because the field does not apply (`crates/kiri/src/guest.rs:155-157`).

## The Aha: the guest dials the host

**Aha:** The host opens the listener, and the guest makes the first call. On macOS the host binds `VZVirtioSocketListener` to port 1024, and the guest dials it when its agent is ready. On Linux the host binds `h1024.sock`, and the agent dials it after it starts. This direction makes both substrates behave the same, and it removes polling and any need for a guest address.

Why is this direction simpler? Because the host does not need to know anything about the guest before the channel exists. The guest's IP address is not assigned yet: DHCP may not have answered, and `vmnet.rs` exists exactly because that can fail. A host-initiated connect would have to wait for the network and find the guest's address. A guest-initiated dial over vsock or a unix socket needs no network at all. The transport is a local channel, not an IP connection. The guest says "I am ready" by connecting, so readiness is an event, not a poll. `Vm::start` returns when the framework says running, and `Guest::start` waits for `Event::GuestConnected` with a 10 second timeout. There is no sleep loop anywhere in the boot path.

Why is it safer? Three reasons.

First, the host holds the listener. The guest cannot make the host connect to an address that the guest chose. The host accepts on one port and keeps one connection; the second is refused and closed by the framework (`crates/kiri-vmm/src/apple.rs:688-696`). The comment names the threat: a container that found a vsock socket.

Second, the host decides which ports exist. The control port is fixed at 1024 in `kiri-proto`, and every other host-side port is registered by the daemon after boot with a handler that the daemon chooses. A port with no listener is not reachable, and the guest cannot ask for a new one.

Third, a fixed number removes negotiation. There is no handshake to agree a port and no state before the first byte. The constant is compiled into both binaries, so a mismatch is a build error. The version check still runs on `Hello`, the agent's first message, and refuses an agent from another build (`crates/kiri/src/guest.rs:237-246`).

The cost is that the guest must know when it is ready. That is the guest's own business: the agent connects after it sets up its listeners, which is why `Connector::connect` on Linux may retry for 2 seconds (`crates/kiri-vmm/src/process.rs:245-263`). The gain is one event, no polling, and the same shape on two substrates that share almost no code.

## Source map

| Topic | File | Lines |
|-------|------|-------|
| Crate thesis and platform switch | `crates/kiri-vmm/src/lib.rs` | 1-39 |
| `ShareDir` and `Share` | `crates/kiri-vmm/src/lib.rs` | 10-28 |
| Framework feature flags | `crates/kiri-vmm/Cargo.toml` | 12-35 |
| macOS `Config` and `Event` | `crates/kiri-vmm/src/apple.rs` | 28-57 |
| Queue, `OnQueue`, `ConnectionOwner` | `crates/kiri-vmm/src/apple.rs` | 59-140 |
| `Vm::start` | `crates/kiri-vmm/src/apple.rs` | 142-180 |
| `force_stop`, `is_stopped`, `retire` | `crates/kiri-vmm/src/apple.rs` | 187-249 |
| `set_memory_target`, `listen`, `connector` | `crates/kiri-vmm/src/apple.rs` | 292-352 |
| `Connector::connect` | `crates/kiri-vmm/src/apple.rs` | 366-414 |
| `build`: every device | `crates/kiri-vmm/src/apple.rs` | 457-577 |
| `ListenerDelegate::accept` | `crates/kiri-vmm/src/apple.rs` | 657-715 |
| Linux `Config`, start, listen, connect | `crates/kiri-vmm/src/process.rs` | 16-264 |
| Stop protocol | `crates/kiri-vmm/src/stop.rs` | 1-36 |
| `kiri boot` | `crates/kiri/src/boot.rs` | 1-59 |
| `BootOptions`, `BootTimings`, `Guest::boot` | `crates/kiri/src/guest.rs` | 40-260 |
| NAT discovery and fallback | `crates/kiri/src/daemon/vmnet.rs` | 1-275 |
| Uplink fallback use | `crates/kiri/src/daemon/engine.rs` | 1989-2032 |
| Port registration after boot | `crates/kiri/src/daemon/engine.rs` | 2136-2151 |
| CPU count | `crates/kiri/src/daemon/engine.rs` | 361-387 |
| CPU time | `crates/kiri/src/daemon/vmcpu.rs` | 1-89 |
| Retire timeouts | `crates/kiri/src/daemon/vmlink.rs` | 972-975 |
| Relay ports, guest side | `crates/kiri-init/src/linux/relay.rs` | 12-23 |
| VM paragraph in the developer notes | `docs/development.md` | 100-111 |
| Guest kernel build | `guest/kernel/build.sh` | 1-40 |

## The guest kernel in this path

The macOS path boots a kernel that Kiri builds from `guest/kernel`. It has no README: one build script, two configuration files, ten patches, and a source offer. `allnoconfig` is the kernel target that turns every option off before `kiri.config` adds the few Kiri needs.

| Item | What it is |
|------|------------|
| `build.sh` | Builds the kernel from `allnoconfig` plus `kiri.config`, with no modules. `KVER` defaults to `6.18.58`. |
| `kiri.config` | The arm64 base configuration. |
| `kiri-x86_64.config` | Added after the Arm platform lines are removed, for an Intel Mac. |
| `patches/0001` to `0010` | Ten patches, from virtio-pci reset timing to overlayfs. |
| `SOURCE_OFFER.md` | The license and source offer for the bundled kernel. |

The build script writes `/out/Image` for arm64 and `/out/bzImage` for x86-64 (`guest/kernel/build.sh:1-9`). The host selects the same two names: `KERNEL` is `bzImage` on x86-64 and `Image` otherwise (`crates/kiri/src/guest.rs:475-481`). The developer notes give the size and four of the changes: a 10 MB kernel built from `allnoconfig`, one patch that cuts virtio-pci reset waits from a scheduler tick to microseconds, one that hands big TCP to the host as Generic Segmentation Offload (GSO), a way to pass large packets in one piece, one that keeps new File System in Userspace (FUSE) files owner-readable, and an upstream fix that keeps forwarded packets segmentable (`docs/development.md:105-111`). [19-build-test-release.md](19-build-test-release.md) covers how the kernel is built and shipped.

## What to read next

- [06-guest-wire-protocol.md](06-guest-wire-protocol.md): the frames that travel on the stream this document creates.
- [08-guest-pid1.md](08-guest-pid1.md): what the guest agent does after it dials port 1024.
- [10-networking-and-domains.md](10-networking-and-domains.md): the NAT network, published ports and the relay ports in full.
- [05-engine-container-model.md](05-engine-container-model.md): how the engine uses the CPU readings from `vmcpu.rs`.
- [03-daemon-lifecycle.md](03-daemon-lifecycle.md): where boot, retire and VM recovery fit in the daemon.
- [12-storage-and-binds.md](12-storage-and-binds.md): which host paths a bind may name, and why the share holds only three folders.
- [17-windows-wsl.md](17-windows-wsl.md): the third substrate, where the engine runs inside Windows Subsystem for Linux.
- [01-architecture.md](01-architecture.md): the crate map that puts `kiri-vmm` beside the protocol and guest crates.
