---
title: Virtual Machine Boot
---

# Virtual Machine Boot

Kiri starts its guest in two ways, and hides the difference inside one crate. On macOS the guest is a Virtual Machine (VM) that Apple's Virtualization.framework runs, with a kernel that Kiri builds and ships. On Linux there is no VM: the same guest agent, `kiri-init`, runs as a root process on the host's own kernel. The substrate is a hypervisor on macOS and the host kernel on Linux. `kiri-vmm` gives the daemon, the long-running Kiri process, the same two things on both platforms: a guest that dials in over a virtio socket (vsock), a local channel built on virtio, the standard for paravirtual devices, and ports to connect to or listen on. `kiri-vmm` is the Virtual Machine Monitor (VMM) layer: it runs a guest operating system on virtual devices. It does not implement a hypervisor. It drives the hypervisor that the operating system provides, or it skips the hypervisor when the host kernel is already the right kernel.

```rust
// crates/kiri-vmm/src/lib.rs:1-4
//! Runs Kiri's Linux guest: in a VM with Apple's Virtualization.framework on
//! macOS, and as a plain root process beside the daemon on Linux, where the
//! host's own kernel runs the containers. Both give the daemon the same
//! types: a guest that dials in, and ports to connect to or listen on.
```

## One crate, two substrates

`lib.rs` chooses one module at compile time and re-exports its types under the same names.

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

The result is one Application Programming Interface (API) with two implementations: `Vm::start`, `next_event`, `listen`, `connect`, `force_stop` and `retire`. The crate decides what they mean.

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

The daemon gets a stream from either substrate, wraps it in a link, and talks the wire protocol in [06-guest-wire-protocol.md](06-guest-wire-protocol.md).

The two `Config` structs share field names, but they do not share meaning. The macOS struct documents the kernel, initial ramdisk and disk (`crates/kiri-vmm/src/apple.rs:28-49`). The Linux struct keeps the names so one caller builds one value, but only four fields do anything:

```rust
// crates/kiri-vmm/src/process.rs:19-32
#[derive(Debug)]
pub struct Config {
    pub cpus: usize,
    pub memory_mib: u64,
    pub kernel: PathBuf,
    pub initrd: PathBuf,
    pub cmdline: String,
    pub console: Option<OwnedFd>,
    pub agent_port: u32,
    pub disk: Option<PathBuf>,
    pub share: Option<crate::Share>,
    pub rosetta_tag: Option<String>,
    pub nat_mac: Option<String>,
}
```

Its comment says `initrd` names the agent binary and the other fields do not apply (`crates/kiri-vmm/src/process.rs:16-18`), but that is not exact about `disk`: the code passes it to the agent as `KIRI_AGENT_DATA` (`crates/kiri-vmm/src/process.rs:135-139`), and `Guest::boot` fills it when the data disk is asked for (`crates/kiri/src/guest.rs:164`). The table states what each field does.

| Field | Type | macOS | Linux |
|-------|------|-------|-------|
| `cpus` | `usize` | `setCPUCount` | ignored; 0 is passed |
| `memory_mib` | `u64` | `setMemorySize` | ignored; 0 is passed |
| `kernel` | `PathBuf` | the Linux kernel file | ignored; empty |
| `initrd` | `PathBuf` | the initial ramdisk file | the `kiri-init` binary to run |
| `cmdline` | `String` | the kernel command line | ignored; empty |
| `console` | `Option<OwnedFd>` | serial port sink | the agent's stdout and stderr |
| `agent_port` | `u32` | vsock port for the control listener | the `h<port>.sock` control socket |
| `disk` | `Option<PathBuf>` | the raw data disk | `KIRI_AGENT_DATA` for the agent |
| `share` | `Option<Share>` | shared host directories | ignored |
| `rosetta_tag` | `Option<String>` | Rosetta tag | ignored |
| `nat_mac` | `Option<String>` | the network card hardware address | ignored |

The shared types have different private shapes on the two platforms. The public parts are the same.

| Type | macOS | Linux |
|------|-------|-------|
| `Event` | `GuestConnected(OwnedFd)`, `Stopped(Option<String>)` | the same two variants |
| `VsockStream` | `pub fd: OwnedFd`, plus the retained connection and queue | `pub fd: OwnedFd` only |
| `Handler` | `Box<dyn Fn(VsockStream) + Send + Sync>` | the same type |
| `Vm` | queue, inner, events, closing flag, connection owner | directory, child, events, closing flag, retired flag, stop hook |
| `Connector` | a weak owner and the closing flag | the socket directory and the closing flag |

```rust
// crates/kiri-vmm/src/apple.rs:59-66
#[derive(Debug)]
pub struct Vm {
    queue: DispatchRetained<DispatchQueue>,
    inner: Option<OnQueue<Inner>>,
    events: Receiver<Event>,
    closing: Arc<AtomicBool>,
    connection: Option<Arc<ConnectionOwner>>,
}
```

## The share: fixed folders, two path names

`Share` is a set of host folders under one virtiofs tag, a virtio file system tag. `ShareDir` is one folder with the name the guest sees.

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

The crate comment gives a general formula, `/mnt/<tag>/<name>`. Kiri's guest does not use the tag as the directory name. The tag is `kiri-mac` (`crates/kiri/src/guest.rs:18`), the guest mounts it at `/mnt/mac` (`crates/kiri-init/src/linux/mod.rs:678-679`), so a host path `/Users/alex` becomes `/mnt/mac/Users/alex` (`crates/kiri/src/daemon/volumes.rs:278-281`). The real formula is `/mnt/mac/<name>`, and this document uses it.

The three names are fixed in code, not chosen by the user:

```rust
// crates/kiri/src/guest.rs:28-33
pub fn mac_share_dirs() -> Vec<kiri_vmm::ShareDir> {
    ["Users", "Volumes", "private"]
        .iter()
        .map(|name| kiri_vmm::ShareDir { name: (*name).to_owned(), dir: PathBuf::from("/").join(name) })
        .collect()
}
```

The share exposes `/Users`, `/Volumes` and `/private`. A bind mount makes a host folder appear in a container. A container that binds `/Users/alex` reads that user's folder. A container that binds nothing from the share cannot reach it, unless it holds `SYS_ADMIN` (the capability that allows a mount) and mounts the `kiri-mac` tag itself; then it sees all three trees.

What stops a container from reading another user's folder? Nothing in `kiri-vmm` or the guest filters by user. Access is limited by host file permissions, as the virtiofs server applies them, and the container's own user. A container that mounts the tag as root can read every file the host process can read.

The share is read-write: `VZSharedDirectory::initWithURL_readOnly(..., false)` (`crates/kiri-vmm/src/apple.rs:527`). A container that binds a Mac folder can change or delete files there, subject to the same host permissions. Two guards limit it. The daemon refuses a bind whose source is under `/mnt/mac`, the guest's own name for the share, and refuses a volume of `type=virtiofs`, so the user must name a Mac path (`crates/kiri/src/daemon/api.rs:1946-1960`). And the share stops at the three fixed folders.

## The macOS path, step by step

`Vm::start` builds the VM on a private serial dispatch queue and returns when the framework reports the VM running. A `DispatchQueue` is Apple's serial work queue.

```rust
// crates/kiri-vmm/src/apple.rs:150-180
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
    let inner = built.expect("build ran synchronously")?;
    let connection = Arc::new(ConnectionOwner { queue: queue.clone(), vm: RwLock::new(Some(OnQueue(inner.0.vm.clone()))) });
    let vm = Vm { queue, inner: Some(inner), events, closing: Arc::new(AtomicBool::new(false)), connection: Some(connection) };
    match started_rx.recv_timeout(Duration::from_secs(30)) {
        Ok(Ok(())) => Ok(vm),
        Ok(Err(e)) => Err(io::Error::other(format!("VM failed to start: {e}"))),
        Err(_) => Err(io::Error::new(io::ErrorKind::TimedOut, "VM did not start within 30 s")),
    }
}
```

Every Virtualization.framework object is sent messages only on that queue (`crates/kiri-vmm/src/apple.rs:3-6`). One exception is visible in `Vm::start`: `inner.0.vm.clone()` runs on the caller thread, outside `exec_sync`. That clone increments the retain count, and a retain is thread-safe; no message is sent. `OnQueue<T>` carries objects across threads only inside closures that run on the owning queue (`crates/kiri-vmm/src/apple.rs:79-87`). The rest of Kiri sees plain Rust types and channel messages.

`build` adds the devices in a fixed order.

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

### Boot loader and command line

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

`url()` fails early with `NotFound` when a path is missing (`crates/kiri-vmm/src/apple.rs:450-455`). The command line comes from `Guest::vm_config`: `console=hvc0` sends the console to the virtio console, `rdinit=/init` makes `/init` the first program, `panic=-1` stops a panic from rebooting, and `swiotlb=noforce` skips an unused buffer, because the VM's virtio devices address all of memory (`crates/kiri/src/guest.rs:179-188`). The default memory is 1024 MiB and the default number of Central Processing Unit (CPU) cores is 2, both overridable by `BootOptions` (`crates/kiri/src/guest.rs:192-193`).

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

The serial port is write-only: the host passes `None` for reading and a file handle for writing. The entropy device gives the guest kernel a random source. When `console` is `None`, the console goes nowhere and the command line adds `quiet loglevel=0` (`crates/kiri/src/guest.rs:182-188`).

`set_memory_target` finds the balloon device and sets a new target. It returns the previous target, so the caller can restore it. On Linux the same method returns `None` (`crates/kiri-vmm/src/process.rs:205-208`).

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
    let block = VZVirtioBlockDeviceConfiguration::initWithAttachment(
        VZVirtioBlockDeviceConfiguration::alloc(),
        &attachment,
    );
    conf.setStorageDevices(&NSArray::from_retained_slice(&[Retained::into_super(block)]));
}
```

The attachment alone does nothing. The block device wraps it, and `setStorageDevices` adds it to the configuration. The `readOnly` argument is `false`, so the guest can write. `VZDiskImageCachingMode::Cached` asks the framework to cache the image in host memory.

The comment above the attachment gives its reason for `Fsync` over `Full` sync: the disk "only holds data the host can always send again". That is not true for a writable guest disk. The guest writes ext4 metadata, container layers and volumes, and the host cannot resend those. The real choice is a trade: `Fsync` is much faster than `Full`, and it accepts that a host power loss can lose or corrupt writes the guest did not flush. The code does not add a repair step, so treat the disk as recoverable only for data that can be re-pulled or rebuilt.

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

`NSArray::from_retained_slice`, `NSDictionary::from_slices` and `Retained::into_super` are objc2 wrappers; their signatures come from the bindings crate, not from this repository. The repository code passes a slice of retained objects to the array wrapper and two slices of references to the dictionary wrapper, as shown above.

Rosetta translates x86-64 instructions for Apple silicon. The code checks both the target architecture and the installed state (`crates/kiri-vmm/src/apple.rs:536-547`). `rosetta_installed` asks the framework for availability and is `false` on an Intel Mac (`crates/kiri-vmm/src/apple.rs:436-448`). The daemon asks for the tag `rosetta` (`crates/kiri/src/guest.rs:204`). The guest mounts it at `/run/rosetta` and registers the interpreter with binfmt_misc, the Linux kernel feature that registers an interpreter for a binary format (`crates/kiri-init/src/linux/mod.rs:735-748`).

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

The card is attached only when `nat_mac` is set. `Guest::vm_config` sets it only when the data disk is attached and shared Network Address Translation (NAT) is enabled: `nat_mac: if opts.data_disk && shared_nat { Some(mac_address()?) } else { None }` (`crates/kiri/src/guest.rs:201`). The source gives no reason for that gate; its effect is that a diskless test boot, which keeps images in memory, never asks for a card address or starts macOS `InternetSharing` (`crates/kiri/src/guest.rs:65-67`). With shared NAT off the guest has no `eth0` and no uplink address, so anything that needs the host network fails. The guest sees it as `eth0` (`crates/kiri-init/src/linux/net.rs:13`). A stable Media Access Control (MAC) address keeps the Dynamic Host Configuration Protocol (DHCP) lease stable (`crates/kiri-vmm/src/apple.rs:46-48`).

### Validate, create, listen, start

```rust
// crates/kiri-vmm/src/apple.rs:561-575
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

Ok(Inner { vm, _vm_delegate: vm_delegate, _listener: listener, _listener_delegate: listener_delegate, extra: RefCell::new(Vec::new()) })
```

`vm_delegate` and `listener_delegate` are locals here, and the last line moves them into `Inner`. That move is necessary: Objective-C delegates are weak references, and the objects would be freed at the end of `build` otherwise (`crates/kiri-vmm/src/apple.rs:68-77`). `queue` is a `DispatchRetained<DispatchQueue>` created in `Vm::start`; `initWithConfiguration_queue` receives it, and `Vm` keeps it so later closures can re-enter the same queue.

`validateWithError` runs before any VM object exists, so a bad configuration is an error from `build` and no VM starts.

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

`build` sets a `VZVirtioSocketListener` on `cfg.agent_port`, which the daemon sets to `kiri_proto::HOST_PORT`. That constant is 1024, in the protocol crate that both sides link:

```rust
// crates/kiri-proto/src/lib.rs:18-19
/// vsock port the host listens on; the guest dials it once it is ready.
pub const HOST_PORT: u32 = 1024;
```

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

`Guest::start` waits 10 seconds for that event (`crates/kiri/src/guest.rs:216-223`). The boot needs no polling: the guest sends the event when it is ready.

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

Each listener and its delegate go into `inner.extra`, so they live as long as the VM. The handler runs on the VM's queue and must hand the stream to a thread and return (`crates/kiri-vmm/src/apple.rs:288-290`). A handler that blocks there would stop every framework callback.

The daemon, whose engine holds container state, registers up to five ports after boot (`crates/kiri/src/daemon/engine.rs:2136-2151`):

| Port | Constant | Purpose |
|------|----------|---------|
| 1026 | `ports::HOST_BOUND_PORT` | `host.docker.internal`: the guest dials back for each connection. |
| 1027 | `ports::SSH_AGENT_PORT` | Secure Shell agent forwarding. |
| 1036 | `ports::ENGINE_API_PORT` | The engine API for containers that mount the Docker socket. macOS only. |
| 1037 | `kiri_proto::DNS_RELAY_PORT` | Domain Name System lookups the guest cannot answer. macOS only. |
| 1038 | `kiri_proto::EGRESS_TCP_PORT` | Outbound Transmission Control Protocol (TCP) to Virtual Private Network (VPN) routes. |

The other direction is a host stream to a guest port. `Vm::connect` is a thin call, and `Connector::connect` is the work:

```rust
// crates/kiri-vmm/src/apple.rs:341-344
/// Opens a stream to a port the guest listens on.
pub fn connect(&self, port: u32) -> io::Result<VsockStream> {
    self.connector().connect(port)
}
```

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

A connect waits for the guest. The `Connector` holds a weak reference to the VM owner, not the `Vm`, so connects from many threads do not take turns (`crates/kiri-vmm/src/apple.rs:346-351`). The timeout is 5 seconds.

The relay ports are the guest's. The agent listens on 1025 for TCP, 1029 for User Datagram Protocol (UDP), and 1030 for framed TCP (`crates/kiri-init/src/linux/relay.rs:12-23`). The host opens a stream to one of them and writes a six-byte header, four bytes of Internet Protocol (IP) address and two bytes of port (`crates/kiri/src/daemon/ports.rs:1402-1408`). The 1030 port exists because the framework drops a guest's vsock half-close, a shutdown of one stream direction, that follows data too closely. The framed port sends an explicit empty frame as the end marker instead (`crates/kiri-init/src/linux/relay.rs:18-23`).

## The Linux path: the same guest, no VM

`process.rs` starts the same agent as a root process. The module comment gives the contract:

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

The socket directory is under `/run`, not the caller's runtime directory. The comment gives the attack: `sudo -E` keeps `XDG_RUNTIME_DIR`, and the user could have made the folder first. An existing entry makes `create` fail, so the daemon never adopts a planted folder or a symbolic link. The name includes the process identifier and a counter, so two generations never share one (`crates/kiri-vmm/src/process.rs:65-68`).

The host binds `h1024.sock` before it starts the agent, then accepts one connection in a thread. That is the same control channel as on macOS. The agent gets `KIRI_AGENT_DIR` and `KIRI_AGENT_DATA`, and `KIRI_SOCKET` is removed from its environment.

After the agent is up, the guest can listen on `g<port>.sock`, and the host can listen on `h<port>.sock`:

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

The Linux threading rule differs from macOS: the handler runs on a new thread named `kiri-agent-<port>`, which calls it again for each connection, so it may block. On macOS the same handler runs on the VM's queue and must not block.

`Connector::connect` waits for the agent's listener to appear. The agent creates its listeners just after it connects, so the loop retries `NotFound` and `ConnectionRefused` every 5 milliseconds for up to 2 seconds (`crates/kiri-vmm/src/process.rs:248-263`).

The Linux path shares the `Config` names, `Event`, `VsockStream`, `Handler` and every method with macOS. What it cannot do: no VM, so containers use the host kernel; no balloon, so `set_memory_target` returns `None`; no vsock, so the ports are unix sockets; no Rosetta; and root is required, because `is_supported` checks `libc::geteuid() == 0` and containers need namespaces, cgroups and netlink, the kernel interface for network setup (`crates/kiri-vmm/src/process.rs:79-114`).

One problem is unique to this path. The agent's control socket is inherited by its children, and a child that hung before closing its copy keeps it open after the agent is gone, so the daemon never sees the end of the stream. The `on_stop` hook shuts the socket down when the process exits; `VmLink::new` registers it under `cfg(target_os = "linux")` (`crates/kiri/src/daemon/vmlink.rs:555-570`).

## `stop.rs`: stop protocol, timeouts, forced stop

`stop.rs` is shared by both platforms and has one function and one helper.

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

The protocol waits for a natural stop until the graceful deadline. If the stop happened, it returns `Ok`. If not, it asks for a forced stop with the time that is left, then waits again, and returns `Ok` only for a confirmed stop. The helper polls every 10 milliseconds at most (`crates/kiri-vmm/src/stop.rs:25-36`).

The tests state the safety rule: a force request does not prove the machine stopped. `a_force_request_does_not_prove_the_machine_stopped` asserts that `Ok` from the force closure still gives `TimedOut` when `stopped` stays false; a status error is not a confirmation either (`crates/kiri-vmm/src/stop.rs:43-57`, `crates/kiri-vmm/src/stop.rs:85-101`). The function fails closed.

The numbers come from the callers: `VmLink::retire` passes 10 seconds graceful and 10 seconds forced, because a replacement must not open the data disk until the previous VM released it (`crates/kiri/src/daemon/vmlink.rs:972-975`, `docs/development.md:161-167`).

`Vm::retire` runs the stop first and frees the rest only if the stop succeeds:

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

The order matters. The `?` after `stop::retire` returns early on an error or a timeout, and then the connection owner is not retired, the connection handle is not dropped, and the framework objects are not released. The VM stays owned, which blocks a successor. The same early return applies to `connection.retire(deadline)?`: if connections do not finish retiring in time, the `inner` is not dropped either. `closing` was already set to true and stays true, so every later `listen` and `connect` on that VM returns `NotConnected` with "the VM is retiring". The crate offers no retry past this point; the daemon's VM recovery retries a replacement with backoff (`docs/development.md:152-160`). `ConnectionOwner::retire` waits until it can take the lock and releases the VM on its queue; past the deadline it returns `TimedOut` with "VM connections did not finish retiring" (`crates/kiri-vmm/src/apple.rs:118-140`).

`is_stopped` counts both `Stopped` and `Error` as stopped:

```rust
// crates/kiri-vmm/src/apple.rs:221-234
fn is_stopped(&self) -> bool {
    let Some(inner) = self.inner.as_ref() else { return true };
    let inner = OnQueue(&inner.0);
    let mut stopped = false;
    let out = OnQueue(&mut stopped);
    self.queue.exec_sync(move || {
        let (inner, out) = (inner, out);
        // SAFETY: on the VM's queue, as the framework requires.
        // Error is where a VM ends up when its process dies: it is not
        // running and never will again, so it has let go of its disk.
        *out.0 = matches!(unsafe { inner.0.vm.state() }, VZVirtualMachineState::Stopped | VZVirtualMachineState::Error);
    });
    stopped
}
```

The comment claims that `Error` means the process died and released the disk. The code does not verify that. `Stopped` is a confirmed stop. `Error` is a terminal framework state, but the crate never checks that the Virtualization process exited or that the disk file is closed. The safety rule is therefore "trust the framework's terminal state", not "verify the release". If `Error` were reported while the process still held the file, the successor could open the same disk while the old writer lived. `Vm::retire` narrows this window by refusing to drop `inner` until `stop::retire` returns success, and a timeout keeps the previous VM owned.

`force_stop_checked` calls `stopWithCompletionHandler` only if `canStop` is true, returns `Ok` at once for a stopped or failed VM, and otherwise reports that the VM cannot be stopped (`crates/kiri-vmm/src/apple.rs:193-219`). The public `force_stop()` uses a 10 second timeout and ignores the result, for the drop path.

## `kiri boot`: measure the boot path

`kiri boot` boots the guest, times each stage, measures round-trip latency, powers the guest off, and prints the results. `BootOptions` is filled from two options, and the usage line fixes them:

```rust
// crates/kiri/src/boot.rs:8-9
const USAGE: &str = "usage: kiri boot [--console] [--pings N]";
```

`--console` sends the guest console to stdout. `--pings` sets the sequential round trips, default 1000 (`crates/kiri/src/boot.rs:18`).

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

`BootTimings` has four fields and derives `Debug, Clone, Copy`, so `let t = guest.timings` copies it and `guest` stays usable (`crates/kiri/src/guest.rs:40-51`). The first two fields are host-side, and the last two come from `Hello`, the agent's first message, in nanoseconds (`crates/kiri/src/guest.rs:255-258`). `Hello` carries `protocol: u16`, `init_start_ns`, `ready_ns`, `mem_total_kib` and `mem_available_kib` (`crates/kiri-proto/src/lib.rs:457-466`).

`Guest::ping` sends `Ping(seq)`, waits for `Pong(seq)`, sorts the samples, and takes the percentile at index `(len * p / 100).min(len - 1)` for p50 and p99 (`crates/kiri/src/guest.rs:262-281`). `Guest::shutdown` sends `Msg::Shutdown`, waits up to 10 seconds for `Event::Stopped`, and otherwise force-stops and returns `TimedOut` (`crates/kiri/src/guest.rs:352-366`).

## `vmnet.rs`: the NAT network and its fallback

Kiri does not configure the NAT card. macOS runs the shared NAT network, and the guest asks it for an address over DHCP. `vmnet.rs` exists for the case where DHCP does not answer (`crates/kiri/src/daemon/vmnet.rs:1-2`). The order is fixed: `current_bridge` reads the plist, lists live interfaces and picks a bridge; `discover_uplink` then reads the VM's MAC and the lease file and picks an address.

```rust
// crates/kiri/src/daemon/vmnet.rs:47-59
pub fn parse_vmnet_plist(xml: &str) -> Option<([u8; 4], u8)> {
    let val = |k: &str| {
        let after = xml.split_once(&format!("<key>{k}</key>"))?.1.trim_start();
        after.strip_prefix("<string>")?.split_once("</string>").map(|(v, _)| v.trim()).filter(|v| !v.is_empty())
    };
    let addr = parse_ipv4(val("Shared_Net_Address")?).filter(|&a| usable_gateway(a))?;
    let prefix = match val("Shared_Net_Mask") {
        Some(m) => mask_to_prefix(parse_ipv4(m)?)?,
        None => 24,
    };
    let (mask, raw) = (mask_from_prefix(prefix), u32::from_be_bytes(addr));
    Some((if raw & !mask == 0 { (raw | 1).to_be_bytes() } else { addr }, prefix))
}
```

Addresses are four bytes in network order. Arithmetic converts with `u32::from_be_bytes` and returns with `to_be_bytes`. A shared network address that ends in 0 is rewritten to `.1`, so the result is a usable gateway. `usable_gateway` accepts an address unless it is `0.0.0.0`, in `127/8`, or in `169.254/16` (`crates/kiri/src/daemon/vmnet.rs:42-44`).

`live_bridges` calls `getifaddrs` and keeps interfaces named `bridge*` that are up with an IPv4 address (`crates/kiri/src/daemon/vmnet.rs:200-224`). `pick_bridge` prefers a bridge on the plist subnet, then `bridge100`, then the lowest `bridge` number at or above 100 (`crates/kiri/src/daemon/vmnet.rs:123-140`). `discover_uplink` reads the VM's MAC from `vm/mac` and the leases from `/var/db/dhcpd_leases`, then calls `pick_ip`:

```rust
// crates/kiri/src/daemon/vmnet.rs:144-161
pub fn pick_ip(gateway: [u8; 4], prefix: u8, our_mac: Option<[u8; 6]>, leases: &[([u8; 4], Option<[u8; 6]>)]) -> Option<[u8; 4]> {
    if !(1..=30).contains(&prefix) || !usable_gateway(gateway) {
        return None;
    }
    let (mask, gw) = (mask_from_prefix(prefix), u32::from_be_bytes(gateway));
    let (net, bcast) = (gw & mask, (gw & mask) | !mask);
    let in_sub = |ip: [u8; 4]| {
        let v = u32::from_be_bytes(ip);
        v > net && v < bcast && v != gw
    };
    let other: HashSet<[u8; 4]> = leases.iter().filter(|&&(ip, mac)| in_sub(ip) && (our_mac.is_none() || mac != our_mac)).map(|&(ip, _)| ip).collect();
    if let Some(m) = our_mac
        && let Some(&(ip, _)) = leases.iter().find(|&&(ip, mac)| mac == Some(m) && in_sub(ip) && !other.contains(&ip))
    {
        return Some(ip);
    }
    ((net + 1)..bcast).filter(|&h| h != gw).map(u32::to_be_bytes).find(|ip| !other.contains(ip))
}
```

`pick_ip` keeps the VM's own lease when the lease is free. Otherwise it walks from the first host address upward and skips the gateway and every address leased to another MAC address.

The engine runs the fallback after DHCP fails: it calls `vm.uplink()` for 2 seconds, 100 milliseconds apart. On success the mode is `dhcp`. Otherwise `discover_uplink` and `vm.set_uplink` set the address, and the mode is `static-fallback`. On failure the mode is `fallback-failed`, and the warning names any process that holds UDP port 67, the DHCP server port (`crates/kiri/src/daemon/engine.rs:1989-2032`, `crates/kiri/src/daemon/vmnet.rs:265-275`).

Why does the VM need a host network? The uplink is the guest's path outside it. Image pulls, container egress and the guest's own DHCP and Domain Name System setup all use `eth0` (`crates/kiri-init/src/linux/net.rs:1-2`). When shared NAT is off, the guest boots without a Network Interface Card (NIC) and the uplink address is 0 (`crates/kiri-init/src/linux/net.rs:862`). Shared NAT is on by default. `shared_nat()` reads `KIRI_SHARED_NAT`, then the `shared_nat` field in `vm.json`, then uses `true` (`crates/kiri/src/daemon/engine.rs:419-428`). `vm.json` is the settings file written by the window, the native interface.

## `vmcpu.rs`: CPU time, and where the CPU count is decided

The file measures Central Processing Unit (CPU) time. It does not choose the CPU count, because the two jobs live in different modules. On macOS the VM runs in Virtualization's own process, so the crate finds that process and reads its usage:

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

`find` walks every process identifier with `proc_listallpids`, and `is_ours` keeps a process whose path contains `com.apple.Virtualization.VirtualMachine`. It also checks ownership: the process must be the engine, or whatever macOS holds responsible for it, since the window may have started the engine (`crates/kiri/src/daemon/vmcpu.rs:16-49`). The lookup uses `dlsym`, so a private symbol is read without linking it (`crates/kiri/src/daemon/vmcpu.rs:11-26`). Usage comes from `proc_pid_rusage` with `RUSAGE_INFO_V2` (`crates/kiri/src/daemon/vmcpu.rs:51-56`). The values are in Mach time units, the macOS kernel's clock; `mach_timebase_info` converts them on Apple silicon.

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

The guard is `rfind(')')?`: a file with no `)` gives `None` and no panic. A file whose `)` is the last byte is not guarded. The index is then `len - 1 + 2`, past the end, and the slice panics. `/proc/self/stat` always has fields after the command in practice, but the code does not check it. The two fields are user and system time in clock ticks, converted with `_SC_CLK_TCK`.

The daemon pairs this reading with a timestamp to compute a rate (`crates/kiri/src/daemon/engine.rs:3696`), which `docker info` and the window show ([05-engine-container-model.md](05-engine-container-model.md)).

The CPU count decision is in `engine.rs`:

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

On macOS the order is `KIRI_CPUS`, then `vm.json`'s `cpus`, then 2, clamped between 1 and `max_cpus()`. On Linux the answer is `max_cpus()`, because there is no VM to size. `max_cpus` counts the affinity mask with `sched_getaffinity` and `CPU_COUNT` on Linux, and uses `std::thread::available_parallelism()` elsewhere, or 2 if that call fails (`crates/kiri/src/daemon/engine.rs:369-387`). The chosen number reaches the hypervisor through `Config::cpus` and `conf.setCPUCount(cfg.cpus)` (`crates/kiri-vmm/src/apple.rs:471`). The boot-test default is 2 (`crates/kiri/src/guest.rs:193`), and the Linux `Config` passes 0 (`crates/kiri/src/guest.rs:155-157`).

## The Aha: the guest dials the host

**Aha:** The host opens the listener, and the guest makes the first call. On macOS the host binds `VZVirtioSocketListener` to 1024; on Linux it binds `h1024.sock`. The guest dials when its agent is ready. This direction makes both substrates behave the same, and removes polling and any need for a guest address.

Why is it simpler? The host does not need to know anything about the guest before the channel exists. The guest's IP address is not assigned yet: DHCP may not have answered, and `vmnet.rs` exists because that can fail. A host connect would have to wait for the network and find the guest's address. A guest dial over vsock or a unix socket needs no network. Readiness is an event, not a poll: `Vm::start` returns when the framework says running, and `Guest::start` waits for `Event::GuestConnected` with a 10 second timeout.

Why is it safer? Three reasons.

First, the host holds the listener. The guest cannot make the host connect to an address that the guest chose. The host accepts on one port and keeps one connection; the second is refused and closed by the framework (`crates/kiri-vmm/src/apple.rs:688-696`). The comment names the threat: a container that found a vsock socket.

Second, the host decides which ports exist. The control port is fixed at 1024 in `kiri-proto`, and every other host-side port is registered by the daemon after boot with a handler that the daemon chooses. A port with no listener is not reachable.

Third, a fixed number removes negotiation: no handshake to agree a port, and no state before the first byte. Both binaries link the same constant at build time. A separately built agent could still carry another port value; then it dials a port where the host has no listener, no connection forms, and `Guest::start` fails after 10 seconds with "guest did not connect within 10 s" (`crates/kiri/src/guest.rs:216-223`). Once a connection exists, the version check on `Hello` is the separate guard: a different `PROTOCOL`, currently 11, is refused (`crates/kiri-proto/src/lib.rs:61`, `crates/kiri/src/guest.rs:237-246`). Neither check covers the other.

The cost is that the guest must know when it is ready; it connects after it sets up its listeners, which is why `Connector::connect` on Linux may retry for 2 seconds (`crates/kiri-vmm/src/process.rs:245-263`). The gain is one event, no polling, and one shape on two substrates.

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
| `Connector::connect` | `crates/kiri-vmm/src/apple.rs` | 366-414 |
| `build`: every device | `crates/kiri-vmm/src/apple.rs` | 457-577 |
| `ListenerDelegate::accept` | `crates/kiri-vmm/src/apple.rs` | 657-715 |
| Linux `Config`, start, listen, connect | `crates/kiri-vmm/src/process.rs` | 16-264 |
| Stop protocol | `crates/kiri-vmm/src/stop.rs` | 1-36 |
| `kiri boot` | `crates/kiri/src/boot.rs` | 1-59 |
| `BootOptions`, `BootTimings`, `Guest::boot` | `crates/kiri/src/guest.rs` | 40-260 |
| Share producer and tag | `crates/kiri/src/guest.rs` | 17-38 |
| Host paths to guest paths | `crates/kiri/src/daemon/volumes.rs` | 278-281 |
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

The macOS path boots a kernel that Kiri builds from `guest/kernel`; it has no README: one build script, two configuration files, ten patches, and a source offer. `allnoconfig` is the kernel target that turns every option off before `kiri.config` adds the few Kiri needs.

| Item | What it is |
|------|------------|
| `build.sh` | Builds the kernel from `allnoconfig` plus `kiri.config`, with no modules. `KVER` defaults to `6.18.58`. |
| `kiri.config` | The arm64 base configuration. |
| `kiri-x86_64.config` | Added after the Arm platform lines are removed, for an Intel Mac. |
| `patches/0001` to `0010` | Ten patches, from virtio-pci reset timing to overlayfs. |
| `SOURCE_OFFER.md` | The license and source offer for the bundled kernel. |

The build script writes `/out/Image` for arm64 and `/out/bzImage` for x86-64 (`guest/kernel/build.sh:1-9`). The host selects the same two names: `KERNEL` is `bzImage` on x86-64 and `Image` otherwise (`crates/kiri/src/guest.rs:475-481`). The developer notes describe a 10 MB build from `allnoconfig` and four changes: a patch for virtio-pci reset waits, one that hands big TCP to the host, one that keeps newly created files owner-readable, and an upstream fix for forwarded packets (`docs/development.md:105-111`). [19-build-test-release.md](19-build-test-release.md) covers the build and release.

## What to read next

- [06-guest-wire-protocol.md](06-guest-wire-protocol.md): the frames that travel on the stream this document creates, including the `PROTOCOL` version rule.
- [10-networking-and-domains.md](10-networking-and-domains.md): the NAT network, published ports and the relay ports in full.
- [18-security-model.md](18-security-model.md): the share, `SYS_ADMIN` and the limits of host file permissions.
- [17-windows-wsl.md](17-windows-wsl.md): the third substrate, where the engine runs inside Windows Subsystem for Linux.
- [01-architecture.md](01-architecture.md): the crate map that puts `kiri-vmm` beside the protocol and guest crates.
