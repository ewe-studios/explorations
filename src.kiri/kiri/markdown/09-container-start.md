---
title: Container Start
---

# Container Start

Kiri has two sides. The **daemon** is the host process that serves the Docker Engine API. The **agent** is one Rust program on the Linux side. On macOS the Linux side is a small virtual machine (VM), and the agent is its Process Identifier (PID) 1. On Linux the agent is a separate process beside the daemon, with root rights in whatever user namespace the engine has. The two sides talk over a virtual socket (vsock) in the VM, or over unix sockets in `KIRI_AGENT_DIR` on a Linux host. This document calls the Linux side and its agent the guest.

A container start is one `clone3` system call from that agent straight into fresh Linux namespaces and the container's Control Group (cgroup). There is no `runc` and no container shim. `runc` is the reference program Docker normally uses to make a container, and a shim is a helper that supervises one. Kiri removes both. The cloned child is a direct child of the agent. It mounts its own root file system, drops capabilities, installs its secure computing mode (seccomp) filter and calls `execve`. Every process the agent starts, container or `docker exec`, stays its direct child, so one `waitpid` loop, the system call that collects a finished child and its status, sees every exit.

The source for this chapter is `crates/kiri-init/src/linux/container.rs` with its helpers `layers.rs`, `cgroup.rs`, `seccomp.rs`, `copy.rs`, `inroot.rs`, `fsview.rs`, `tarnum.rs`, `volmount.rs`, `transport.rs`, `devices.rs`, `disk.rs`, `trim.rs`, `usb.rs`, `roots.rs`, `sys.rs`, `agent.rs` and `hostopts.rs`. The wire types live in `crates/kiri-proto/src/lib.rs`. Two host-side files appear for the stop timeout and the layer push: `crates/kiri/src/daemon/vmlink.rs` and `crates/kiri/src/daemon/engine.rs`.

## The Run Request and RunSpec

The daemon sends one `Msg::Run(RunSpec)` for each container start (`crates/kiri-proto/src/lib.rs:92`). `RunSpec` is the complete start request: a flat, borrowed structure, with no Docker Engine Application Programming Interface (API) object and no command line. `StrList` is a borrowed string list: a count and a byte slice, read in place. Every string in `RunSpec` points into the received frame, so decoding copies nothing.

```rust
// crates/kiri-proto/src/lib.rs:582
pub struct RunSpec<'a> {
    pub id: &'a str,
    /// Layer digests from the top layer down to the base.
    pub layers: StrList<'a>,
    pub argv: StrList<'a>,
    pub env: StrList<'a>,
    pub cwd: &'a str,
    /// `user`, `uid`, `user:group` or `uid:gid`; empty means root.
    pub user: &'a str,
    pub hostname: &'a str,
    pub flags: u32,
    pub net: NetSpec<'a>,
    /// Bind mounts, each `source\ttarget\tflags`: `source` is a path in the
    /// guest; `flags` is a comma list (`ro`).
    pub mounts: StrList<'a>,
    pub limits: Limits,
    /// Capabilities to keep, one bit each; 0 means Docker's default set.
    pub caps: u64,
    /// HostConfig settings applied at start, one per line, tab-separated:
    /// `rlimit res soft hard`, `sysctl ns path value`, `device host
    /// container perms`, `devrule type major minor perms`, `group name`,
    /// `masked path…`, `readonly path…`, `cgroupns host`.
    /// Empty from an older daemon.
    pub opts: StrList<'a>,
    /// The container's own seccomp profile, compiled by the daemon to a
    /// classic-BPF program for the guest's architecture: instructions of
    /// eight bytes each (code u16, jt u8, jf u8, k u32; little-endian). Empty
    /// for the guest's built-in default. Execs run under the same program;
    /// the guest keeps it with the container.
    pub seccomp: &'a [u8],
}
```

| Field | What it carries | How the guest uses it |
|-------|-----------------|-----------------------|
| `id` | Container identifier | Names the cgroup, the writable layer and the runtime files |
| `layers` | Layer digests, top layer first | Lower directories of the overlay mount (`container.rs:1064`) |
| `argv` | Command and arguments | `execve` target and arguments |
| `env` | Environment strings | `envp`, plus defaults for `PATH`, `HOSTNAME`, `TERM` and `HOME` |
| `cwd` | Working directory | Created before the user switch, then `chdir` |
| `user` | User or user and group | Resolved against `/etc/passwd` and `/etc/group` |
| `hostname` | Container hostname | `sethostname` in its UTS namespace |
| `flags` | Start flags | Read by `prepare`, the helper that fills `Prepared` (`container.rs:1486`) |
| `net` | Bridge, address, gateway, hosts, DNS names, options | Network setup and `/etc` files |
| `mounts` | Bind mounts and volumes, tab separated. The common form has three fields; a volume entry can add four | Applied before `pivot_root` |
| `limits` | Memory, CPU, pids, shared memory, swap | Written into the cgroup |
| `caps` | Capability mask, 0 means Docker's default | Bounding set and seccomp relaxation; the bounding set is the maximum the process may later gain |
| `opts` | Ulimits, sysctls, devices, groups, masked paths | Parsed by `hostopts::parse` into ulimits, kernel settings, device nodes and groups |
| `seccomp` | Compiled classic Berkeley Packet Filter (BPF) program, or empty | Installed before or after the user switch |

| Type | What it is | Source |
|------|------------|--------|
| `NetSpec` | Network part of `RunSpec` | `lib.rs:516` |
| `Paths` | Data directories and the cgroup root | `container.rs:63` |
| `NetCtx` | Mutable network state given to `spawn` | `container.rs:50` |
| `Prepared` | Everything the child needs, built before the clone | `container.rs:293` |
| `Process` | A started container or exec, as the agent tracks it | `container.rs:74` |
| `Teardown` | What to undo when the container exits | `container.rs:284` |

Two things never reach the guest. There is no root file system path, because the guest builds the root from `layers`. Docker labels stay on the daemon, because no guest decision depends on them.

The flags are a bit set (`crates/kiri-proto/src/lib.rs:481` to `:513`). `NET_HOST` removes the network namespace and `PID_HOST` removes the PID namespace. `TTY` gives the container a pseudo-terminal. `STDIN` keeps its input open; without it, the child opens `/dev/null` as file descriptor 0. `PRIVILEGED` and `NO_SECCOMP` remove the default seccomp profile but keep the host boundary, the part of the filter that protects the host. `READONLY_ROOTFS`, `REMOVE`, `INIT`, `NET_NONE` and `DNS_GATEWAY` set the behaviour their names describe.

Limits have their own structure (`crates/kiri-proto/src/lib.rs:617`).

```rust
// crates/kiri-proto/src/lib.rs:617
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Limits {
    pub memory_max: u64,
    /// CPU time allowed per `cpu_period` microseconds (`--cpus 1.5` is 150000/100000).
    pub cpu_quota: u64,
    pub cpu_period: u32,
    /// cgroup v2 `cpu.weight`, 1–10000 (Docker's shares, converted).
    pub cpu_weight: u32,
    pub pids_max: u32,
    /// `--shm-size` in bytes; 0 means 64 MiB.
    pub shm_size: u64,
    /// cgroup v2 `memory.swap.max` in bytes, [`NO_LIMIT`] for `max`.
    pub swap_max: u64,
}
```

The daemon has already done the Docker translation. For example, `--cpus 1.5` becomes `cpu_quota = 150000` and `cpu_period = 100000`. `--cpu-shares` is a relative weight, and the daemon converts it to `cpu_weight`. `NO_LIMIT` is `u64::MAX` (`crates/kiri-proto/src/lib.rs:633`). The guest only writes the numbers. Each zero has its own meaning: `memory_max` 0 becomes `max`, `pids_max` 0 becomes `max`, `cpu_quota` 0 becomes `max` with `cpu_period` 0 taken as 100000, `cpu_weight` 0 becomes 100, `shm_size` 0 leaves the 64 MiB default, and `swap_max` 0 means no swap while `NO_LIMIT` means `max`.

## The Start Sequence

`container::spawn` is the entry point (`container.rs:543`), and it runs on the agent's single thread.

```mermaid
sequenceDiagram
    participant D as Daemon
    participant A as Agent
    participant K as Linux Kernel
    participant C as Container Child
    D->>A: Msg Run with RunSpec
    A->>A: validate argv
    A->>A: acquire overlay root
    A->>K: create cgroup and write limits
    A->>K: attach device filter
    A->>A: prepare argv env user caps
    A->>A: open ready pipes
    A->>K: clone3 with namespaces and cgroup fd
    K-->>C: new process in new namespaces and cgroup
    par Parent setup
        A->>K: move child into cgroup only on clone fallback
        A->>A: wait up to 20 ms for child root
        A->>K: attach veth and write kernel settings
        A->>K: read pty master when TTY is set
        A-->>D: Msg Started with pid and starting flag
    and Child setup
        C->>C: mount root and pivot_root
        C->>C: drop capabilities and install seccomp
        C->>C: execve the program
    end
    alt starting is true
        D->>A: Msg AwaitStart
        A-->>D: Msg Started with starting false
    end
```

The first check refuses an empty command. The next call *acquires* the root: it mounts the overlay on first use and reuses it when it exists. The agent mounts only this overlay. The child later mounts `/proc`, `/sys`, `/dev` and the bind mounts inside it.

`prepare` fills a `Prepared` structure with everything the child needs, so the child allocates nothing between clone and exec (`container.rs:1486`). A `Teardown` value records what a failure must undo: the container directory, its cgroup and any loop-mounted volume.

```rust
// crates/kiri-init/src/linux/container.rs:543
pub fn spawn(spec: &RunSpec<'_>, paths: &Paths, net: NetCtx<'_>) -> io::Result<Process> {
    if spec.argv.is_empty() {
        return Err(io::Error::new(io::ErrorKind::InvalidInput, "no command to run"));
    }
    let layers: Vec<&str> = spec.layers.iter().collect();
    let writable_rootfs = spec.flags & run_flags::READONLY_ROOTFS == 0;
    let rootfs = super::roots::acquire(paths, spec.id, &layers, writable_rootfs)?;
    let base = paths.containers.join(spec.id);

    let cgroup = paths.cgroup.join(spec.id);
    let remove = spec.flags & run_flags::REMOVE != 0;
    let undo = Teardown { base: base.clone(), cgroup: cgroup.clone(), remove, loop_mounts: Vec::new() };
```

The cgroup is made next. Kubernetes and Docker in Docker leave sub-cgroups, so the agent removes the old tree first (`container.rs:562`). It creates the directory, writes the limits and opens a descriptor on it.

```rust
// crates/kiri-init/src/linux/container.rs:562
    remove_cgroup(&cgroup);
    if !paths.cgroup.is_dir() {
        super::containers_cgroup(&paths.cgroup);
    }
    let _ = fs::create_dir(&cgroup);
    if spec.limits != kiri_proto::Limits::default() {
        super::cgroup::apply_limits(&cgroup, &spec.limits).map_err(cleanup)?;
    }
    let cgroup_fd = fs::File::open(&cgroup).map_err(cleanup)?;
```

Then the device filter is attached to that cgroup (`container.rs:579`). If the kernel refuses, the agent drops `CAP_MKNOD` and makes the root `nodev` instead.

Three pipes carry the handshake. `net_ready` lets the child wait until the agent has built its network. `root_ready` works the other way: the child writes `FILLING` (`f`) before it fills a volume, and `READY` (`r`) when its root, mounts and namespaces are in place. A closed pipe means it ended first (`root_word`, `container.rs:395`). `cgroup_go` exists only on the clone fallback, so the child waits until the parent has written its PID into `cgroup.procs` (`container.rs:660`).

The network step attaches a virtual Ethernet pair (veth): one end becomes `eth0`, the other lives on the bridge. It also writes kernel settings (sysctls) such as `net/ipv4/ip_forward` and `net/ipv4/ping_group_range` into the container's network namespace.

The start ends with `Msg::Started { id, pid, starting: !run.entered() }` (`agent.rs:531`).

### Started, AwaitStart and the volume problem

Docker fills a new named volume from the image's folder at the mount point, the first time the volume is used. Kiri does the same in `apply_mount` (`container.rs:2227`). A large folder can take seconds to copy, and the agent serves every other container's exec, output, Domain Name System (DNS) lookup and published port from the same single thread. Waiting would hold all of them up.

The start therefore waits only `ROOT_READY_WAIT`, which is 20 milliseconds (`container.rs:377`).

```rust
// crates/kiri-init/src/linux/container.rs:804
    let mut began_fill = false;
    let word = root_word(root_ready.as_raw_fd(), Some(ROOT_READY_WAIT), &mut began_fill);
    filling.set(began_fill);
    match word {
        Ok(RootWord::Ready) => {}
        Ok(RootWord::Ended) => return Err(kill_child(io::Error::other(NOT_READY))),
        Ok(RootWord::NotYet) if prepared.tty => {
```

`RootWord` is what the pipe reports: `Ready`, `Ended` or `NotYet` (`container.rs:386`). `Root` is the container's public standing: `Ready`, `Starting` or `Ended` (`container.rs:128`). `Root::Ended` is set when `RootWord::Ended` arrives or the child reports a failure.

Past that wait, the daemon gets `Started` with `starting: true`. It asks again with `Msg::AwaitStart { id }`, which the agent answers from `await_start` (`agent.rs:1129`). An unentered process accepts no exec or copy, and its output is not read.

Two more rules protect the fill. `Process::wait_root` both answers and, for one case, blocks (`container.rs:157`). It first polls with a zero timeout through `Process::root`. If the child is still starting and has said it is filling a volume, it waits with no timeout until the fill ends. The `Kill` handler uses it as a predicate, `p.run.wait_root() != Root::Ended` (`agent.rs:593`). A normal process answers at once; a filling child stalls the single-threaded loop until the fill is done, and that stall is accepted so the fill is never cut short. The volume's record is its own directory: `apply_mount` calls `copy_tree` only when `fs::read_dir(src_path).next().is_none()` (`container.rs:2256`). A fill that stopped half-way leaves files there, so the check refuses a second fill. `CancelStart` calls `Process::cancel` (`container.rs:170`). That function stops every process in the cgroup by writing `cgroup.freeze`, kills a child that has not begun a fill at once, and only sets the `cancelled` flag on a filling child. `settle_roots` then kills that child when the fill is done (`agent.rs:1085`).

## clone3 and CLONE_INTO_CGROUP

The clone call is short, but every flag matters (`container.rs:679`).

```rust
// crates/kiri-init/src/linux/container.rs:679
    let mut flags = (libc::CLONE_NEWNS | libc::CLONE_NEWUTS | libc::CLONE_NEWIPC) as u64 | CLONE_INTO_CGROUP;
    if !prepared.cgroupns_host {
        flags |= libc::CLONE_NEWCGROUP as u64;
    }
    if spec.flags & run_flags::NET_HOST == 0 && prepared.net_join.is_none() {
        flags |= libc::CLONE_NEWNET as u64;
    }
    // `--pid host` keeps the agent's PID namespace, `--pid container:` takes
    // the other container's; otherwise the container gets its own.
    if spec.flags & run_flags::PID_HOST == 0 && pid_join.is_none() {
        flags |= libc::CLONE_NEWPID as u64;
    }
    let args = CloneArgs { flags, exit_signal: libc::SIGCHLD as u64, cgroup: cgroup_fd.as_raw_fd() as u64, ..Default::default() };
```

The argument structure is a direct copy of the kernel's `struct clone_args`.

```rust
// crates/kiri-init/src/linux/sys.rs:500
#[repr(C)]
#[derive(Default)]
pub struct CloneArgs {
    pub flags: u64,
    pub pidfd: u64,
    pub child_tid: u64,
    pub parent_tid: u64,
    pub exit_signal: u64,
    pub stack: u64,
    pub stack_size: u64,
    pub tls: u64,
    pub set_tid: u64,
    pub set_tid_size: u64,
    pub cgroup: u64,
}
```

`#[repr(C)]` keeps the field order and `u64` width that the kernel reads. `clone3` passes `size_of::<CloneArgs>()` as the size, so the kernel reads exactly these fields.

`CLONE_INTO_CGROUP` is the value `0x2_0000_0000` (`sys.rs:516`). The `cgroup` field of `clone_args` holds a descriptor on the container's cgroup directory. The kernel places the new process in that cgroup before the child runs one instruction. `prepared.cgroupns_host` says `--cgroupns host`. `prepared.net_join` holds the network namespace descriptor to join, and `pid_join` holds the PID namespace descriptor to join; both are empty when the container gets its own.

```rust
// crates/kiri-init/src/linux/sys.rs:566
pub unsafe fn clone3(args: &CloneArgs) -> io::Result<Cloned> {
    // SAFETY: `args` is a valid clone_args of the size passed; the caller
    // upholds the single-thread requirement.
    let ret = unsafe { libc::syscall(libc::SYS_clone3, args as *const CloneArgs, std::mem::size_of::<CloneArgs>()) };
    if ret >= 0 {
        if ret > 0 {
            CLONE3_STATE.store(1, std::sync::atomic::Ordering::Relaxed);
        }
        return Ok(Cloned { pid: ret as libc::pid_t, into_cgroup: true });
    }
```

The parent and child paths are different from the same call. The parent receives the child's Process Identifier (PID) and continues with network setup. The child calls `container_child` and never returns (`container.rs:707`).

```rust
// crates/kiri-init/src/linux/container.rs:706
    // SAFETY: the agent is single-threaded, as clone3 without CLONE_VM needs.
    let cloned = unsafe { sys::clone3(&args) };
    if let Ok(c) = &cloned
        && c.pid == 0
    {
        container_child(&prepared, &rootfs_c, &child_io, &close_first, !c.into_cgroup);
    }
```

A kernel without `clone3`, or a seccomp filter on the agent that answers `ENOSYS` or `EPERM`, makes the wrapper fall back to `clone(2)` (`sys.rs:529`). The wrapper drops the flags that `clone(2)` cannot take, moves the exit signal into the low byte of the flags, and removes `CLONE_NEWCGROUP` (`sys.rs:541`).

```rust
// crates/kiri-init/src/linux/sys.rs:576
    let e = io::Error::last_os_error();
    if !clone3_unavailable(e.raw_os_error()) {
        return Err(io::Error::new(e.kind(), format!("clone3: {e}")));
    }
    CLONE3_STATE.store(2, std::sync::atomic::Ordering::Relaxed);
    // SAFETY: as above. clone(2) has no cgroup, pidfd, set_tid, stack or tls
    // arguments here: the child runs on a copy of this thread's stack, like
    // fork(). Passing 0 for the four arguments after `flags` is identical on
    // x86_64 and aarch64 (CONFIG_CLONE_BACKWARDS). The caller upholds
    // single-threadedness, which that requires.
    let ret = unsafe {
        libc::syscall(libc::SYS_clone, clone_flags(args), 0 as libc::c_ulong, 0 as libc::c_ulong, 0 as libc::c_ulong, 0 as libc::c_ulong)
    };
```

`CLONE3_STATE` caches the answer for the whole process: 1 means `clone3` works, 2 means it does not. Later starts read it through `clone3_works()` and skip the fallback pipe (`sys.rs:562`).

`clone(2)` cannot place the child in a cgroup before the child runs, so a cgroup namespace made at the clone would be rooted at the agent's cgroup. The wrapper therefore removes `CLONE_NEWCGROUP` (`sys.rs:536`). The parent writes the child's PID into `cgroup.procs`, signals the pipe, and the child then calls `unshare(CLONE_NEWCGROUP)`.

```rust
// crates/kiri-init/src/linux/container.rs:779
    if !cloned.into_cgroup {
        // clone(2) cannot put the child in its cgroup: do it now, before it
        // mounts anything and its limits have to apply. The child waits on
        // the pipe until this write is done.
        fs::write(cgroup.join("cgroup.procs"), pid.to_string())
            .map_err(|e| kill_child(io::Error::new(e.kind(), format!("cgroup: {e}"))))?;
        if let Some(go_fd) = &cgroup_go {
            // SAFETY: one byte to a pipe we own: "you are in your cgroup".
            if unsafe { libc::write(go_fd.as_raw_fd(), b"g".as_ptr().cast(), 1) } != 1 {
                return Err(kill_child(io::Error::last_os_error()));
            }
        }
    }
```

```mermaid
flowchart TD
    A[Agent calls clone3] --> B{clone3 accepted}
    B -->|yes| C[Child in cgroup and namespaces]
    B -->|no ENOSYS or EPERM| D[Parent uses clone syscall]
    D --> E[Parent writes pid to cgroup.procs]
    E --> F[Parent writes one byte to cgroup pipe]
    F --> G[Child unshares cgroup namespace]
    C --> H[Child closes inherited descriptors]
    G --> H
    H --> I[Child mounts root and pivots]
    I --> J[Child drops capabilities and seccomp]
    J --> K[Child execs the program]
```

## Namespaces

A container gets a Linux Namespace (namespace) for every kernel resource that Docker isolates, unless a flag or an option says otherwise.

| Namespace | Clone flag | Shared when | Source |
|-----------|------------|-------------|--------|
| Mount | `CLONE_NEWNS` | Never | `container.rs:679` |
| Unix Time-sharing System | `CLONE_NEWUTS` | Never | `container.rs:679` |
| Interprocess Communication | `CLONE_NEWIPC` | Never | `container.rs:679` |
| cgroup | `CLONE_NEWCGROUP` | `--cgroupns host` | `container.rs:680` |
| Network | `CLONE_NEWNET` | `--network host` or `--network container:` | `container.rs:683` |
| PID | `CLONE_NEWPID` | `--pid host` or `--pid container:` | `container.rs:688` |

The network namespace has two escapes. `--network host` shares the virtual machine (VM) namespace, and `--network container:<name>` joins another running container's namespace.

```rust
// crates/kiri-init/src/linux/container.rs:606
    if let Some(target) = net_opts::values(spec.net.opts, net_opts::NETNS).next() {
        let pid = net.join_pid.ok_or_else(|| cleanup(io::Error::other(format!("cannot join network of a non running container: {target}"))))?;
        let joined = fs::File::open(format!("/proc/{pid}/ns/net")).map_err(cleanup)?;
        netns = netns_inode(&joined);
        prepared.net_join = Some(joined);
    }
```

The agent loop looks up the target by id with `netns_pid` and passes its PID in `NetCtx.join_pid` before it calls `spawn` (`agent.rs:1064`). The child calls `setns` on the opened `/proc/<pid>/ns/net` after the clone (`container.rs:2601`). For `/etc/hosts`, `/etc/resolv.conf` and `/etc/hostname`, the guest does not copy the target's files. `write_etc_files` returns each target's generated source, `/run/kiri/<target>/{hosts,resolv.conf,hostname}`, and the destination `etc/<name>` (`container.rs:1539`). The child bind-mounts each source over that file in its root (`bind_file`, `container.rs:2468`). The target's own `/etc/hosts` is a bind of the same source, so both containers see one file.

Before teardown, the agent checks whether the namespace outlives this container by comparing the `netns` inode with every live process: `p.run.netns != 0 && procs.values().any(|o| o.exited.is_none() && o.run.netns == p.run.netns)` (`agent.rs:1376`). The decision has two branches.

```rust
// crates/kiri-init/src/linux/container.rs:1296
pub fn teardown(p: &Process, netns_shared: bool) {
    if netns_shared {
        for (_, v) in &p.veths {
            let _ = net::detach(v);
        }
    } else {
        let host_veths: Vec<String> = p.veths.iter().map(|(_, v)| v.clone()).collect();
        net::retire(&host_veths);
    }
```

`netns_shared` is true when another live process still uses this network namespace. Then the veths are detached now, because that namespace would otherwise keep their addresses alive. When no one shares it, they are retired: the next container plugged into that bridge deletes them.

`--pid container:<name>` is different. A `setns` on a PID namespace changes only where the caller's next children go. The agent enters the target namespace just around the clone, then restores its own (`container.rs:696`).

```rust
// crates/kiri-init/src/linux/container.rs:693
    // setns(CLONE_NEWPID) only changes where the agent's children go, so the
    // child is cloned straight into the other container's PID namespace, as
    // an exec is, and the agent's own is put back right after.
    let own_pid_ns = match &pid_join {
        Some(ns) => {
            let own = fs::File::open("/proc/self/ns/pid").map_err(cleanup)?;
            sys::setns(ns.as_raw_fd(), libc::CLONE_NEWPID).map_err(cleanup)?;
            Some(own)
        }
        None => None,
    };
```

Kiri does not create a user namespace. The clone flags have no `CLONE_NEWUSER`, and the default filter denies `CLONE_NEWUSER` to a container without `CAP_SYS_ADMIN` (`seccomp.rs:67`, `seccomp.rs:271`). The agent still works when the engine runs inside one on a Linux host: `mknod` can fail with `EPERM`, and the code then bind-mounts the host device node (`container.rs:3046`). The default `nofile` limit is capped to the engine's hard limit (`container.rs:3017`).

### Order of setup inside the child

The child does the mount work, not the parent (`container.rs:2568`).

```rust
// crates/kiri-init/src/linux/container.rs:2579
    sys::close_now(close_first);
    let err = report_fd(io);
    let fail = |what: &str, e: io::Error| -> ! { child_fail(err, what, e) };

    if fallback {
        // The agent moves us into the container's cgroup, then unshares a
        // cgroup namespace rooted there, as clone3 with CLONE_INTO_CGROUP
        // would have done before we ran anything.
        if let Some(ready) = &p.cgroup_ready {
            let mut b = [0u8; 1];
            // SAFETY: reading one byte into a local buffer from a pipe we own.
            if unsafe { libc::read(ready.as_raw_fd(), b.as_mut_ptr().cast(), 1) } != 1 {
                fail("cgroup", io::Error::other("the agent could not move this container into its cgroup"));
            }
        }
        if !p.cgroupns_host {
            sys::unshare(libc::CLONE_NEWCGROUP).unwrap_or_else(|e| fail("cgroup namespace", e));
        }
    }
```

`child_fds` names every field of `Prepared` and lists the descriptors the child keeps: its standard streams, the network namespace to join, and the three pipes (`container.rs:2518`). A field added to `Prepared` makes the compiler ask about it there. `sys::close_ranges` turns that keep list into ranges, and `close_first` holds them. `report_fd` names where the child reports a failure: its standard error, or the terminal socket. `child_fail` writes `kiri: cannot start container: <reason>` there and exits 127. `p.host` is a `HostApplied` value that holds the ulimits, supplementary groups, device nodes and masked paths parsed from `opts`. The agent's lock on the data directory is `agent.lock`, an `flock` taken at boot by `take_over` (`mod.rs:341`). A cloned child inherits the locked descriptor, so the lock stays held until the child execs or dies.

The close comes first. The child inherited every agent descriptor: a held DNS socket keeps an address bound after its network is removed, other containers' stdin never ends, and the data-directory lock stays taken. So it keeps only its standard streams and pipes.

Then it makes mount events private, joins the target network namespace if given, enters the root directory and opens it for confined lookups.

```rust
// crates/kiri-init/src/linux/container.rs:2599
    // Mount events must not leak back into the agent's namespace.
    sys::remount(c"/", libc::MS_REC | libc::MS_PRIVATE).unwrap_or_else(|e| fail("make mounts private", e));
    if let Some(ns) = &p.net_join {
        sys::setns(ns.as_raw_fd(), libc::CLONE_NEWNET).unwrap_or_else(|e| fail("join network container", e));
    }
    // SAFETY: `rootfs` is a valid NUL-terminated path.
    if unsafe { libc::chdir(rootfs.as_ptr()) } != 0 {
        fail("enter rootfs", io::Error::last_os_error());
    }
    let root = inroot::open_root(Path::new(".")).unwrap_or_else(|e| fail("enter rootfs", e));
    let root = root.as_fd();
    mount_container_filesystems(p.privileged, p.shm_size, &p.host).unwrap_or_else(|e| fail("mount", e));
```

`mount_container_filesystems` mounts `/proc`, `/sys`, `/dev`, `/dev/pts`, `/dev/shm`, `/dev/mqueue` and a read-only cgroup view (`container.rs:2908`). It makes the standard device nodes and the `/dev/fd`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr` and `/dev/ptmx` links. A privileged container gets copies of the VM's devices. `/dev` is always a new temporary file system (tmpfs), never `devtmpfs`: the kernel has one `devtmpfs`, so mounting it again would hand the container the host's `/dev`.

## Root File System

The container root is an overlayfs mount over the unpacked image layers, with the container's own writable layer on top. `roots::acquire` allows one mount per container, because two overlay mounts of one writable layer are undefined behaviour to the kernel (`roots.rs:1`).

```rust
// crates/kiri-init/src/linux/container.rs:1039
pub(super) fn mount_rootfs(paths: &Paths, id: &str, image_layers: &[&str], writable: bool) -> io::Result<PathBuf> {
    valid_id(id)?;
    let base = paths.containers.join(id);
    let fresh_base = !base.exists();
    if !fresh_base
        && writable
        && let Some(kind) = sys::detect_readonly_fs(&base)
    {
        return Err(sys::readonly_storage_error(kind));
    }
    let (upper, work, rootfs) = (base.join("upper"), base.join("work"), base.join("rootfs"));
```

The directories are `upper`, `work` and `rootfs` under `<containers>/<id>`. The lowers are layer directories, relative to the agent's working directory so the option string stays short (`container.rs:1062`). A repeated layer is used once, because overlayfs refuses it with `ELOOP` (`container.rs:1074`). An image with no layers gets an empty folder as its lower, so it fails at exec as Docker's does (`container.rs:1083`).

```rust
// crates/kiri-init/src/linux/container.rs:1008
fn overlay_features(plain: bool) -> &'static str {
    if plain { "index=off,redirect_dir=nofollow,metacopy=off" } else { "index=off" }
}
```

`plain` is a property of the container's writable layer, the `upper` directory. It is not an image layer. The marker is an empty file named `upper-plain` in `<containers>/<id>/`, beside `upper`, `work` and `rootfs`. A fresh base writes it at creation (`container.rs:1090`); an existing base gets it from `plain_upper`, which returns true when `marker.exists()` or writes it while `upper` is empty (`container.rs:970`). The marker means the upper directory holds whole files and whole renamed directories. A writable layer with redirects or metadata-only copies cannot be read that way by `docker diff` and `docker commit`, so it keeps the kernel's defaults.

`index=off` is always set. With `index` on, a second mount of an upper directory still in use fails with `EBUSY`, and a copy into a created container mounts it while the last mount is being let go.

```rust
// crates/kiri-init/src/linux/container.rs:1099
    let rest = format!(",upperdir={},workdir={},{}", upper.display(), work.display(), overlay_features(plain));
    sys::mount_overlay(&rootfs, &lower, &rest, 0).map_err(|e| map_rofs_error(&base, writable, e))?;
```

`sys::mount_overlay` handles a long lower list. The kernel copies mount options into one page and cuts the rest, so an overlay of many layers would lose the lowest ones (`sys.rs:38`). When the options do not fit, the function names the lowers by short links in a folder beside the target. It then forks a helper process, not the container child, that changes to that folder and makes the mount (`sys.rs:50`).

Writable containers get an extra check. Linux overlayfs can fall back to a read-only mount and still return success when its work directory fails (`container.rs:1012`). Kiri checks the backing directory and the mounted root for `ST_RDONLY` or `emergency_ro`, and calls `is_statvfs_readonly` on a fresh base. A read-only result unmounts the root and fails the start (`container.rs:1101`).

After the mounts, the child switches its root.

```rust
// crates/kiri-init/src/linux/container.rs:2641
    // pivot_root(".", ".") stacks the old root under the new one; detaching
    // it leaves only the container's filesystem visible.
    // SAFETY: both arguments are valid NUL-terminated strings.
    if unsafe { libc::syscall(libc::SYS_pivot_root, c".".as_ptr(), c".".as_ptr()) } != 0 {
        fail("pivot_root", io::Error::last_os_error());
    }
    // SAFETY: valid NUL-terminated path.
    unsafe {
        libc::umount2(c".".as_ptr(), libc::MNT_DETACH);
        libc::chdir(c"/".as_ptr());
    }
```

`pivot_root(".", ".")` is the same trick runc uses. The old root is stacked under the new one, then detached with `MNT_DETACH`, so the agent's root is no longer reachable. A later step remounts `/` with `root_remount_flags`: `MS_BIND | MS_REMOUNT`, plus `MS_RDONLY` for `--read-only` and `MS_NODEV` when the device filter was unavailable (`container.rs:2658`).

Whiteouts make deletion work across layers. An Open Container Initiative (OCI) layer stores a deleted file as `.wh.<name>`. The guest turns that entry into a 0:0 character device, which overlayfs reads as a whiteout. A `.wh..wh..opq` entry sets the `trusted.overlay.opaque` extended attribute on its directory (`layers.rs:250`).

```rust
// crates/kiri-init/src/linux/layers.rs:250
        if let Some(hidden) = name.strip_prefix(b".wh.") {
            // `.wh.`, `.wh..` and `.wh...` would hide the directory itself or its parent.
            if matches!(hidden, b"" | b"." | b"..") {
                return Err(escapes());
            }
            let parent = whiteout_dir(dest, path.parent().unwrap_or(Path::new("")))?;
            if hidden == b".wh..opq" {
                let p = sys::cstr(&parent)?;
                // SAFETY: valid NUL-terminated path, name and a 1-byte value.
                let ret = unsafe {
                    libc::setxattr(p.as_ptr(), c"trusted.overlay.opaque".as_ptr(), b"y".as_ptr().cast(), 1, 0)
                };
                sys::check(ret as _, "mark opaque")?;
            } else {
                let target = parent.join(std::ffi::OsStr::from_bytes(hidden));
                let _ = fs::remove_file(&target);
                let _ = fs::remove_dir_all(&target);
                sys::mknod(&sys::cstr(&target)?, libc::S_IFCHR, 0, 0)?;
            }
            continue;
        }
```

## Layers

A layer arrives over the virtual socket (vsock) as a frame followed by raw bytes. Every frame is `length u32 | kind u16 | payload`, all little-endian, and the blob follows outside any frame so bulk data is never copied (`crates/kiri-proto/src/lib.rs:1`). `LayerBegin` carries `digest`, `media_type` and `size` (`crates/kiri-proto/src/lib.rs:469`). `LayerStored` answers with `unpacked_bytes` and `elapsed_ns` (`crates/kiri-proto/src/lib.rs:476`). The host asks `Msg::LayerQuery(digest)` first and the guest answers `Msg::LayerStatus(bool)` (`agent.rs:499`). The host sends the blob only when the answer is false.

```rust
// crates/kiri-init/src/linux/layers.rs:42
pub fn receive(stream: &mut impl Read, begin: &LayerBegin<'_>, root: &Path) -> io::Result<LayerStored> {
    let started = Instant::now();
    let final_dir = dir(root, begin.digest)?;
    let tmp = root.join(format!(".tmp-{}", hex(begin.digest)?));
    let _ = fs::remove_dir_all(&tmp);
    fs::create_dir_all(&tmp)?;

    let mut limited = stream.take(begin.size);
    let result = unpack(&mut limited, begin.media_type, &tmp, begin.size);
    // Whatever happened, consume the rest of the blob so the next frame lines up.
    io::copy(&mut limited, &mut io::sink())?;
```

The guest reads exactly `begin.size` bytes, and consumes the rest even after a failure so the stream stays in sync. Unpacking goes into `.tmp-<hex>`. The finished tree is flushed, renamed into place, and marked with `<hex>.done`.

```rust
// crates/kiri-init/src/linux/layers.rs:65
fn install(root: &Path, digest: &str, tmp: &Path, final_dir: &Path) -> io::Result<()> {
    if present(root, digest) {
        let _ = fs::remove_dir_all(tmp);
        return Ok(());
    }
    sync_fs(tmp)?;
    if final_dir.exists() {
        // A copy without a marker was cut short and may hold empty files.
        // Moved aside rather than deleted here, which can take a while;
        // the next RetainLayers clears it.
        let nanos = std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map_or(0, |d| d.as_nanos());
        fs::rename(final_dir, root.join(format!(".stale-{}-{nanos}", hex(digest)?)))?;
    }
    fs::rename(tmp, final_dir)?;
    fs::File::create(marker(root, digest)?)?.sync_all()?;
    fs::File::open(root)?.sync_all()
}
```

A layer counts as present only when its directory exists and its `.done` marker is a file (`layers.rs:36`). This rule survives a VM stop: a VM that stops before the guest flushes can keep a layer's names and lose its contents, which would leave every file empty. `sync_fs` calls the `syncfs` system call to flush the temporary tree, and the marker's own `sync_all` flushes the marker. The marker is removed first when a layer is deleted.

```rust
// crates/kiri-init/src/linux/layers.rs:208
fn unpack(blob: &mut impl Read, media_type: &str, dest: &Path, compressed: u64) -> io::Result<u64> {
    let buffered = BufReader::with_capacity(256 * 1024, blob);
    let left = expansion_cap(compressed);
    if media_type.ends_with("gzip") {
        untar(Capped { inner: flate2::read::MultiGzDecoder::new(buffered), left }, dest)
    } else if media_type.ends_with("zstd") {
        let decoder = ruzstd::decoding::StreamingDecoder::new(buffered)
            .map_err(|e| io::Error::new(io::ErrorKind::InvalidData, format!("zstd: {e}")))?;
        untar(Capped { inner: decoder, left }, dest)
    } else {
        untar(Capped { inner: buffered, left }, dest)
    }
}
```

`flate2` decodes gzip, and `ruzstd` decodes zstd; anything else is an uncompressed tar. The `Capped` reader stops a decompression bomb: a layer may expand to 256 times its compressed size, never below 1 GiB or above 64 GiB (`layers.rs:187`). The digest covers only compressed bytes, so without this cap a tiny valid layer could fill the disk.

The tar walk is careful. `tarnum::GoNumbers` rewrites empty numeric header fields as zero, as Go's `archive/tar` reads them (`tarnum.rs:1`). Hard links go through confined parent descriptors, never a path that could leave the layer directory (`layers.rs:272`). Device nodes use `mknod`. When the guest itself runs inside a user namespace, as a rootless or CI engine on a Linux host does, the kernel refuses that call; Kiri then leaves the device entry out as Docker does, and still makes a first-in first-out (FIFO) pipe (`layers.rs:289`).

The layer cache is the directory itself. The host's `send_layer` records the digest after `LayerStored` (`vmlink.rs:627`). `RetainLayers` deletes every layer no image or running container references, plus any half-written directory (`layers.rs:98`).

## The Cgroup

A cgroup is a Control Group in the cgroup version 2 hierarchy. The container's directory is `<cgroup root>/<id>`, and the limits are written before the clone, so they apply from the first instruction.

```rust
// crates/kiri-init/src/linux/cgroup.rs:19
fn write_control(dir: &Path, file: &str, value: &str, requested: bool) -> io::Result<()> {
    match OpenOptions::new().write(true).truncate(true).open(dir.join(file)) {
        Ok(mut f) => f.write_all(value.as_bytes()).map_err(|e| io::Error::new(e.kind(), format!("{file}: {e}"))),
        Err(e) if e.kind() == io::ErrorKind::NotFound => {
            if requested {
                eprintln!("kiri-init: {file} unavailable in this cgroup v2 hierarchy (controller held by cgroup v1 or not delegated); skipping limit");
            }
            Ok(())
        }
        Err(e) => Err(io::Error::new(e.kind(), format!("{file}: {e}"))),
    }
}
```

The open has no `O_CREAT`. On kernfs, `O_CREAT` against a missing control file fails with `EACCES`, not `ENOENT` (`cgroup.rs:13`). A controller held by cgroup version 1, as on a stock Windows Subsystem for Linux 2 (WSL 2) tree, has no such file. The agent skips it, and warns only when the user asked for that limit.

```rust
// crates/kiri-init/src/linux/cgroup.rs:33
pub fn apply_limits(dir: &Path, l: &Limits) -> io::Result<()> {
    if !dir.is_dir() {
        return Err(io::Error::new(io::ErrorKind::NotFound, format!("{}: cgroup directory not found", dir.display())));
    }
    let mem = if l.memory_max == 0 { "max".into() } else { l.memory_max.to_string() };
    write_control(dir, "memory.max", &mem, l.memory_max != 0)?;
    // Docker's `--memory-swap`, worked out by the daemon. The VM has no swap,
    // so it matters on a Linux host, which may. A kernel without swap or a
    // hybrid cgroup tree without the memory controller has no such file; open
    // without `O_CREAT` so we never create fake files or hit kernfs `EACCES`.
    if let Ok(mut f) = OpenOptions::new().write(true).truncate(true).open(dir.join("memory.swap.max")) {
        let swap = if l.swap_max == kiri_proto::NO_LIMIT { "max".into() } else { l.swap_max.to_string() };
        let _ = f.write_all(swap.as_bytes());
    }
    let period = if l.cpu_period == 0 { 100_000 } else { l.cpu_period };
    let cpu_max = if l.cpu_quota == 0 { format!("max {period}") } else { format!("{} {period}", l.cpu_quota) };
    write_control(dir, "cpu.max", &cpu_max, l.cpu_quota != 0)?;
    let cpu_weight = if l.cpu_weight == 0 { "100".into() } else { l.cpu_weight.clamp(1, 10_000).to_string() };
    write_control(dir, "cpu.weight", &cpu_weight, l.cpu_weight != 0)?;
    let pids = if l.pids_max == 0 { "max".into() } else { l.pids_max.to_string() };
    write_control(dir, "pids.max", &pids, l.pids_max != 0)?;
    Ok(())
}
```

`--memory` becomes `memory.max`. `--memory-swap` becomes `memory.swap.max`, where the protocol's `NO_LIMIT` becomes `max`. `--cpus` becomes the quota and period in `cpu.max`. `--cpu-shares` becomes `cpu.weight`, clamped to 1 through 10000, with 100 as the default. `--pids-limit` becomes `pids.max`. Zero follows the per-field rules given with `Limits`: `memory_max`, `cpu_quota` and `pids_max` mean no limit, `cpu_period`, `cpu_weight` and `shm_size` fall back to a default, and `swap_max` 0 means no swap.

`docker update` reaches the same function (`agent.rs:739`). `docker pause` uses `cgroup::freeze`, which writes `cgroup.freeze` and waits for `cgroup.events` to report `frozen 1` (`cgroup.rs:58`).

## Capabilities and Seccomp

`KEEP_CAPS` holds Docker's fourteen default capabilities (`container.rs:26`), and `default_caps` turns the list into a mask.

```rust
// crates/kiri-init/src/linux/container.rs:26
const KEEP_CAPS: [u32; 14] = [
    0,  // CHOWN
    1,  // DAC_OVERRIDE
    3,  // FOWNER
    4,  // FSETID
    5,  // KILL
    6,  // SETGID
    7,  // SETUID
    8,  // SETPCAP
    10, // NET_BIND_SERVICE
    13, // NET_RAW
    18, // SYS_CHROOT
    27, // MKNOD
    29, // AUDIT_WRITE
    31, // SETFCAP
];
const LAST_CAP: u32 = 40;
```

The daemon converts `--cap-add` and `--cap-drop` into the `caps` mask before sending `RunSpec`. `prepare` expands a zero mask with `caps: if caps == 0 { default_caps() } else { caps }` (`container.rs:1519`). `--privileged` skips the drop and keeps every capability.

The child drops every capability not in its mask from the bounding set while it is still root.

```rust
// crates/kiri-init/src/linux/container.rs:2783
    for cap in 0..=LAST_CAP {
        if !p.privileged && p.caps & (1 << cap) == 0 {
            // SAFETY: PR_CAPBSET_DROP takes a capability number; EINVAL for
            // capabilities this kernel does not know is fine to ignore.
            unsafe { libc::prctl(libc::PR_CAPBSET_DROP, cap as libc::c_ulong, 0, 0, 0) };
        }
    }

    if p.no_new_privs {
        // SAFETY: a plain prctl.
        if unsafe { libc::prctl(libc::PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) } != 0 {
            fail("no-new-privileges", io::Error::last_os_error());
        }
    }
```

The code drops only the bounding set. It never calls `capset`, and the inheritable and ambient sets start empty and stay empty. Until `execve` the child still holds the agent's full set, but it runs only Kiri's own code. Linux computes the sets again at `execve`: for a root container the file's permitted set counts as all ones, so the new permitted and effective sets become the kept mask. A non-root user switch clears permitted, effective and ambient. A default root container therefore holds the fourteen Docker capabilities and no others; a non-root container holds none.

The seccomp choice has three branches.

```rust
// crates/kiri-init/src/linux/container.rs:2803
    let late_profile = p.no_new_privs && !p.profile.is_empty();
    if p.profile.is_empty() {
        super::seccomp::install(p.seccomp.then_some(p.caps))
    } else if late_profile {
        super::seccomp::install_boundary()
    } else {
        super::seccomp::install_profile(&p.profile)
    }
    .unwrap_or_else(|e| fail("seccomp", e));
```

`Prepared` keeps two things apart. The two `seccomp` fields share a name but not a type: `RunSpec.seccomp` carries the program's bytes; `Prepared.seccomp` is a boolean that `prepare` derives from the flags (`container.rs:1520`), and it means apply the built-in default filter. `p.profile` holds a custom program's bytes and is empty when there is none. An empty profile means `p.seccomp` decides between the built-in default and only the boundary. `install` builds a deny list from `denied()` (`seccomp.rs:113`). A denied call is allowed again when the container holds the capability that makes it legitimate; `mount` needs `CAP_SYS_ADMIN`. `install` with `None` installs only the boundary, as for `--privileged`.

A custom profile is a program the daemon compiled for the guest. `install_profile` decodes it and stacks it on the boundary.

```rust
// crates/kiri-init/src/linux/seccomp.rs:321
pub fn install_profile(program: &[u8]) -> io::Result<()> {
    let program = decode(program)?;
    set_filter(&boundary())?;
    set_filter(&program)
}
```

Filters stack, and the most restrictive answer wins. The boundary goes first and the profile last, so a profile that denies `seccomp` still starts. `no-new-privileges` moves the profile to just before `execve`; the boundary stays early.

The boundary always refuses vsock sockets with `EAFNOSUPPORT` (`seccomp.rs:238`), because vsock is not namespaced and a socket would reach the host's relay ports past `--network none`. The default program also answers `ENOSYS` to `clone3` for a container without `CAP_SYS_ADMIN` (`seccomp.rs:271`). That filter runs in the container, after the clone that made it, so a program inside that calls `clone3` through libc gets `clone(2)`, whose flags a filter can read. The install passes `SECCOMP_FILTER_FLAG_SPEC_ALLOW`. The source comment gives the reason: without it the kernel turns on the Speculative Store Bypass mitigation for every filtered task, which is a firmware call on each context switch in a VM, and that mitigation guards a process against itself rather than containers against each other (`seccomp.rs:31`).

The policy itself, its honest limits and the trust boundaries are in [18-security-model.md](18-security-model.md).

## Terminals

A pseudo-terminal (pty) is allocated inside the container, not by the agent, so `tty`, job control and `/dev/console` see a terminal in the container's own `/dev/pts` mount. (`libc::Ioctl` is libc's integer type for an `ioctl` request number.)

When the TTY flag is set, `stdio` makes a socket pair and no pipes (`container.rs:458`). The child opens the pty after its mount work in `finish_child` and sends the master descriptor back over the socket. `console` is true for a container start and false for an exec. `bind_console` bind-mounts the pty slave over `/dev/console`, so what an init program writes there reaches the terminal.

```rust
// crates/kiri-init/src/linux/container.rs:2729
    match io {
        ChildStdio::Tty { sock } => {
            // The pty comes from the container's own /dev/pts, so `tty` and
            // job control see a terminal that exists inside the container.
            let (master, slave) = sys::open_pty().unwrap_or_else(|e| fail("terminal", e));
            sys::send_fd(sock.as_raw_fd(), master.as_raw_fd()).unwrap_or_else(|e| fail("terminal", e));
            drop(master);
            // As runc does: /dev/console is this terminal, not the VM's
            // console, so what an init such as systemd writes there reaches
            // `docker logs` (kind waits for its "Reached target" line).
            if console {
                bind_console(&slave);
            }
            // SAFETY: new session with the pty as its controlling terminal,
            // then the pty as all three standard streams.
            unsafe {
                libc::setsid();
                if libc::ioctl(slave.as_raw_fd(), libc::TIOCSCTTY as libc::Ioctl, 0) != 0
                    || libc::dup2(slave.as_raw_fd(), 0) < 0
                    || libc::dup2(slave.as_raw_fd(), 1) < 0
                    || libc::dup2(slave.as_raw_fd(), 2) < 0
                {
                    fail("terminal", io::Error::last_os_error());
                }
            }
        }
```

The parent waits for the master with `finish_stdio`, bounded by `TTY_READY_WAIT`, which is 10 seconds (`container.rs:482`). A child cloned into a frozen cgroup, or one wedged before `open_pty`, would otherwise block the single-threaded agent for ever. A timeout kills the child and fails the start.

The master is non-blocking and cloned: one descriptor is the agent's `stdin` write end, the other is `stdout`. There is no `stderr`, because a terminal merges both streams (`container.rs:530`).

| Message | Guest action | Source |
|---------|--------------|--------|
| `Msg::Input { id, data }` | Buffer bytes, then `write` to the pty master, or to the stdin pipe | `agent.rs:556` |
| `Msg::CloseStdin { id }` | Close a pipe after its buffered input drains; a terminal stays open | `agent.rs:574` |
| `Msg::Resize { id, rows, cols }` | `sys::resize_pty` on the master with `TIOCSWINSZ` | `agent.rs:587` |
| `Msg::Output` | The agent reads the master and sends `Output` with the `Stdout` stream | `agent.rs:411` |

`Msg::InputConsumed` exists only for pipes. It tells the host how many bytes the process took, so the host may send that much more within the `INPUT_WINDOW` of 4 MiB (`crates/kiri-proto/src/lib.rs:40`). A terminal uses the kernel's tty buffer.

## Exec

`docker exec` sends `Msg::Exec(ExecSpec)` (`crates/kiri-proto/src/lib.rs:412`). The agent finds the container's running init PID with `running_pid` (`agent.rs:1020`) and takes the container's seccomp program from that process. It then calls `container::exec` (`agent.rs:540`). The exec request names its container in `container_id`; its own identity is `exec_id`.

An exec joins the container's namespaces and cgroup and creates none.

```rust
// crates/kiri-init/src/linux/container.rs:1127
    let ns = |name: &str| fs::File::open(format!("/proc/{target_pid}/ns/{name}"));
    let target_pid_ns = ns("pid")?;
    let namespaces = [
        (ns("net")?, libc::CLONE_NEWNET),
        (ns("uts")?, libc::CLONE_NEWUTS),
        (ns("ipc")?, libc::CLONE_NEWIPC),
        (ns("cgroup")?, libc::CLONE_NEWCGROUP),
        // Last: entering the mount namespace also moves the root.
        (ns("mnt")?, libc::CLONE_NEWNS),
    ];
    let own_pid_ns = fs::File::open("/proc/self/ns/pid")?;
    let cgroup_fd = fs::File::open(paths.cgroup.join(spec.container_id))?;
```

The mount namespace is last in the array, because entering it also moves the process root. The PID namespace is entered before the clone, in the same way as `--pid container:`. The clone call carries only `CLONE_INTO_CGROUP`.

```rust
// crates/kiri-init/src/linux/container.rs:1156
    let args = CloneArgs {
        flags: CLONE_INTO_CGROUP,
        exit_signal: libc::SIGCHLD as u64,
        cgroup: cgroup_fd.as_raw_fd() as u64,
        ..Default::default()
    };

    // setns(CLONE_NEWPID) only changes where the agent's *children* go, so
    // the exec is cloned straight into the container's PID namespace and
    // stays the agent's direct child. The agent's own namespace is put back
    // right after.
    sys::setns(target_pid_ns.as_raw_fd(), libc::CLONE_NEWPID)?;
    // SAFETY: the agent is single-threaded, as clone3 without CLONE_VM needs.
    let mut cloned = unsafe { sys::clone3(&args) };
```

A container that manages its own cgroups, such as Docker in Docker or BuildKit, moves its processes into sub-cgroups. Its own cgroup then takes no processes, and the clone fails with `EBUSY`, which Rust reports as `io::ErrorKind::ResourceBusy`. The agent retries with the cgroup where the init lives, as runc does (`container.rs:1174`). `proc_cgroup` finds it: it reads `/proc/<pid>/cgroup`, takes the `0::` line and joins the relative path to the cgroup root (`container.rs:1252`).

The child calls `exec_child`, which joins the remaining namespaces, changes to `/`, and then runs the same `finish_child` path as a container start, without a console (`container.rs:2692`). The container's ulimits and supplementary groups apply to an exec too.

Exit codes come back as `Msg::Exited`. There is no `ExecDone` message in this protocol. The exec's `Process.id` is `spec.exec_id` (`container.rs:1229`). `reap` records the code under that pid, and `finish` sends `Exited` with that id, so the daemon matches the reply to the exec.

## Signals, Stop and Kill

A signal from the host is one `Msg::Kill { id, signal }` frame. The agent finds the running process and calls `kill` on its PID (`agent.rs:593`).

```rust
// crates/kiri-init/src/linux/agent.rs:593
                Ok(Msg::Kill { id, signal }) => {
                    if let Some(p) = procs.values_mut().find(|p| p.run.id == id && p.exited.is_none()) {
                        // A child still filling a new volume finishes first
                        // (see `Process::wait_root`); one that ended before
                        // its root was ready has failed its start, and is
                        // torn down by `settle_roots`, not signalled.
                        if p.run.wait_root() != Root::Ended {
                            // SAFETY: signalling a child we started and have not
                            // reaped, so its pid can't belong to another process.
                            unsafe { libc::kill(p.run.pid, signal as libc::c_int) };
                        }
                    }
                    continue; // no reply: the exit, if any, is reported as Exited
                }
```

The signal reaches the container's first process. In its own PID namespace that process is PID 1. With `--pid host` it holds a PID in the agent's namespace, and with `--pid container:` a PID in the other container's namespace; it is still the process the agent cloned for this container.

With `--init`, the program is not exec'd directly. In `finish_child`, `console && p.init` calls `super::pid1::run` in place of `execve` (`container.rs:2862`). `pid1::run` forks: the child execs the program, and the cloned process stays as PID 1, blocks the forwardable signals, takes them with `sigtimedwait`, forwards them to the program, reaps orphans and exits with the program's status (`pid1.rs:15`). Without `--init`, the program itself is the first process, and the kernel discards a signal it has no handler for. `settle_roots` runs once per agent loop: it checks starting roots, tears down a start that failed, and kills a cancelled fill (`agent.rs:1085`).

The wait and the escalation live in the daemon, not the guest. Docker's stop sends the image's `STOPSIGNAL`, or `SIGTERM` when the image has none (`engine.rs:5738`). It waits for the container's `stop_timeout`, or `DEFAULT_STOP_TIMEOUT`, which is 10 seconds (`engine.rs:1615`). It then sends `SIGKILL` and waits up to 10 more seconds for the exit to be recorded (`engine.rs:5753`).

Zombie reaping is one loop. `reap` calls `waitpid(-1, WNOHANG)` (`agent.rs:1434`).

```rust
// crates/kiri-init/src/linux/agent.rs:1434
fn reap(procs: &mut HashMap<libc::pid_t, Proc>) {
    loop {
        let mut status = 0;
        // SAFETY: plain waitpid on any child.
        let pid = unsafe { libc::waitpid(-1, &mut status, libc::WNOHANG) };
        if pid <= 0 {
            return;
        }
        let code = if libc::WIFEXITED(status) {
            libc::WEXITSTATUS(status)
        } else if libc::WIFSIGNALED(status) {
            128 + libc::WTERMSIG(status)
        } else {
            continue;
        };
        super::copy::exited(pid);
        if let Some(p) = procs.get_mut(&pid) {
            p.exited = Some((code, sys::boottime_ns()));
            // Nobody will read input any more.
            p.input.clear();
            p.run.stdin = None;
        }
    }
}
```

Every process the agent creates, including copy and trim children, is its direct child, so one loop reaps all of them. After reaping, `finish` sends `Msg::Exited` with the code and timings, unregisters DNS names, drops the container's DNS listener and tears the container down (`agent.rs:1361`). A process killed by a signal reports `128 + signal`, which is Docker's convention.

## File Copy Without a Shell

`docker cp` reads and writes a container's files over a separate vsock port, `COPY_PORT`, which is 1028 (`crates/kiri-proto/src/lib.rs:268`). No shell and no program run inside the container. The host sends `CopySpec` and then a tar stream, or receives a tar stream.

```rust
// crates/kiri-proto/src/lib.rs:331
pub struct CopySpec<'a> {
    pub op: u8,
    pub id: &'a str,
    pub path: &'a str,
    pub flags: u32,
    pub layers: StrList<'a>,
    /// The container's mounts (`source\ttarget\tflags[\t…]`, as in
    /// [`RunSpec::mounts`]). Empty from an older daemon, and empty for
    /// `EXPORT`, `DIFF`, `COMMIT` and `UPPER`.
    pub mounts: StrList<'a>,
}
```

`CopySpec.op` selects the work (`crates/kiri-proto/src/lib.rs:284`): `IN` (1) unpacks an archive, `OUT` (2) sends one out, `STAT` (3) sends metadata, `DIFF` (4) lists changes, `EXPORT` (5) sends the whole filesystem, `COMMIT` (6) sends the writable layer as an OCI tar, and `UPPER` (7) installs a writable layer from another engine.

The agent forks a child for each connection, so a large archive never stalls the event loop (`copy.rs:45`). The fork is safe because the agent is single-threaded, so the child gets a consistent copy of memory; the trim note below forbids a thread, not a process. The child does not mount an overlay. It asks the agent over a private socket pair (`copy.rs:103`). `m` means mount from the given layers or share an existing mount; `h` means hold a running container's mount. `acquire` mounts for the first user; `hold` fails when nothing is mounted.

```rust
// crates/kiri-init/src/linux/copy.rs:285
        Some((_, pid)) => {
            let _ = ask(chan, 'h', spec);
            let mut access = parse_mount_access(spec.mounts)?;
            chroot_into(&PathBuf::from(format!("/proc/{pid}/root")))?;
            resolve_mount_targets(&mut access);
            Ok(access)
        }
        None => {
            if spec.layers.is_empty() {
                return Err(io::Error::new(io::ErrorKind::NotFound, "no such container"));
            }
            ask(chan, 'm', spec)?;
            let rootfs = paths.containers.join(spec.id).join("rootfs");
```

A running container's root is `/proc/<pid>/root`, which shows its live mounts, including tmpfs and volumes. A stopped container has none, so the child unshares a private mount namespace, applies the non-tmpfs mounts itself, and chroots into the overlay (`copy.rs:302`). Nothing leaks into the agent's namespace.

Path escape gets three defences.

1. The child calls `chroot` and `chdir("/")` before it touches an archive entry (`copy.rs:341`).
2. `resolve_entry_target` canonicalizes each parent component inside the chroot and leaves the final component unfollowed, because unpacking replaces a final symlink instead of writing through it (`copy.rs:395`).
3. `check_writable` refuses a write when the innermost mount is read-only, or when the path is outside every mount and the container is `--read-only` (`copy.rs:378`).

A final symlink that points outside is therefore replaced, not followed, and an absolute link in a parent component is resolved inside the chroot.

The file browser in Kiri's desktop window uses `fsview`, which opens every path with `openat2` and `RESOLVE_IN_ROOT | RESOLVE_NO_MAGICLINKS` (`fsview.rs:39`), so the container's root is `/` even for its symlinks. It hides the kernel's filesystems, such as `/proc` and `/sys`, and reads only regular files, because opening a FIFO or a device could block the agent.

`tarnum` is the fourth helper of this section, after `copy`, `inroot` and `fsview`. Some archives leave number fields empty. `GoNumbers` writes them as zero and recomputes the checksum, only for a header whose checksum is already right (`tarnum.rs:22`).

## Volumes and Mounts at Start

Mounts are parsed before the clone and applied by the child before `pivot_root` (`container.rs:1836`). Entries are sorted parents first, so `/app` never hides `/app/node_modules` (`container.rs:1935`). A target with `..` is refused. An entry has three fields (source, target, flags) or seven, which add the volume's filesystem type, device, flag word and data.

`volmount::ensure` mounts a volume with its driver options (`volmount.rs:390`). It refuses any path outside `/var/lib/kiri/volumes/` or with `..`, so a volume option can never mount over the VM's root. A read-only bind is a bind and then a read-only remount. A Network File System (NFS) address the daemon could not resolve is reported at start, as Docker does.

A new volume is filled from the image at the mount point. `apply_mount` finds the image's folder through a detached copy of the root made with `open_tree`, so the copy comes from the image and not from a bind over it (`container.rs:2227`). `copy_tree` uses descriptors only: `mkdirat`, `openat` with `O_EXCL | O_NOFOLLOW`, `symlinkat`, `fchown` and `fchmod` (`container.rs:2333`). What is already in the volume wins.

`transport` chooses the channel. In the VM it is vsock; on a Linux host the same ports are unix sockets in `KIRI_AGENT_DIR` (`transport.rs:41`, `transport.rs:67`). The agent listens for the host on `g<port>.sock`, with `g` for guest side. It dials the daemon on `h<port>.sock`, with `h` for host side.

`devices` attaches a cgroup device filter before the clone (`devices.rs:177`). It is an extended Berkeley Packet Filter (eBPF) program of type `BPF_PROG_TYPE_CGROUP_DEVICE`. Its rules allow making any node and using the standard character devices, but deny block device reads and writes, which would otherwise expose the host's disks. If the kernel cannot attach it, the agent drops `CAP_MKNOD` and remounts the root `nodev`.

`disk` grows the ext4 file system on the data disk to its backing device's size. It reads the superblock, compares the block count with the device size, and calls `EXT4_IOC_RESIZE_FS` when there is more space (`disk.rs:38`).

`trim` returns unused ext4 blocks to the Mac's sparse VM disk. It runs `FITRIM` in a forked child, first after 15 seconds and then hourly (`trim.rs:9`, `trim.rs:30`). It is a child, not a thread, because the agent must stay single-threaded: container children are made with `clone3` without `CLONE_VM`, and a copied agent that still counts a thread fails or hangs in `setuid` (`trim.rs:26`). A fork adds no thread.

`usb` makes a Universal Serial Bus (USB) device captured on the Mac appear in the VM. The Mac speaks USB over Internet Protocol (USB/IP) on one vsock connection. The agent picks a free `vhci_hcd` port, answers with its number, and hands the socket to the kernel through vhci's `attach` file (`usb.rs:52`).

## Aha: The Blob Crosses Once and the Process Is Born Accounted

**Aha:** The layer blob arrives at the guest once and is unpacked there. The host never needs a Linux file system view: it does not mount an ext4 image, make device nodes, set ownership or extended attributes, or translate whiteouts. It reads bytes from its blob store and writes them to a socket. All file system semantics happen on the Linux side, where the kernel already understands them.

On macOS the benefit is large: a host that unpacked layers itself would need a Linux file system implementation on the Mac, or a shared folder that loses ownership and extended attributes. Kiri avoids both. The cost is guest CPU and disk during unpack, bounded four ways: `LayerQuery` makes each layer cross once, a temporary directory and a rename keep a half-written layer from looking complete, `sync_fs`, which calls `syncfs`, and a `.done` marker make it durable, and the expansion cap stops a decompression bomb.

**Aha:** `clone3` with `CLONE_INTO_CGROUP` puts the process in its cgroup before it executes a single instruction. A separate write to `cgroup.procs` after a fork leaves a window: the process has no memory limit, no PID limit and no device filter, and another process could move it. The atomic clone removes that window: the filter is in force for the first instruction, and the limits apply from the start. The fallback pays for the window with a pipe and a wait.

## Source Map

| Topic | Source | Key lines |
|-------|--------|-----------|
| Start entry and cleanup | `crates/kiri-init/src/linux/container.rs` | 543, 552, 562, 579 |
| clone3 flags and arguments | `crates/kiri-init/src/linux/container.rs` | 679 to 711 |
| clone3 wrapper and fallback | `crates/kiri-init/src/linux/sys.rs` | 502 to 594 |
| Child setup and finish | `crates/kiri-init/src/linux/container.rs` | 2568 to 2686, 2725 to 2881 |
| Capability drop and seccomp choice | `crates/kiri-init/src/linux/container.rs` | 2783 to 2811 |
| Root overlay and pivot | `crates/kiri-init/src/linux/container.rs` | 1008, 1039 to 1118, 2641 |
| Layers: receive, decoders, whiteouts | `crates/kiri-init/src/linux/layers.rs` | 36 to 269 |
| Cgroup limits | `crates/kiri-init/src/linux/cgroup.rs` | 19 to 55 |
| Seccomp deny list and install | `crates/kiri-init/src/linux/seccomp.rs` | 113 to 189, 311 to 349 |
| Exec | `crates/kiri-init/src/linux/container.rs` | 1122 to 1248 |
| Start, await and cancel in the agent | `crates/kiri-init/src/linux/agent.rs` | 528 to 615, 1085, 1129 |
| Exit reporting and reaping | `crates/kiri-init/src/linux/agent.rs` | 1361, 1434 |
| File copy | `crates/kiri-init/src/linux/copy.rs` | 45, 103, 267, 355, 395, 492 |
| Confined path lookup | `crates/kiri-init/src/linux/inroot.rs` | 63 to 114 |
| Browser path lookup | `fsview.rs` | 39 |
| Tar number repair | `crates/kiri-init/src/linux/tarnum.rs` | 1 to 29 |
| Volume, device and transport helpers | `volmount.rs`, `devices.rs`, `transport.rs` | `volmount.rs` 390, `devices.rs` 177, `transport.rs` 41 |
| Disk, trim and USB helpers | `disk.rs`, `trim.rs`, `usb.rs` | `disk.rs` 34, `trim.rs` 30, `usb.rs` 52 |

## What to read next

The guest loop that calls this is in [08-guest-pid1.md](08-guest-pid1.md). The frames and version rules are in [06-guest-wire-protocol.md](06-guest-wire-protocol.md). The Docker objects behind `RunSpec` are in [05-engine-container-model.md](05-engine-container-model.md) and [04-docker-engine-api.md](04-docker-engine-api.md).

For the network side, read [10-networking-and-domains.md](10-networking-and-domains.md). For images and unpack policy, read [11-images-and-registries.md](11-images-and-registries.md). For volumes and reclaim, read [12-storage-and-binds.md](12-storage-and-binds.md). For seccomp and capability policy, read [18-security-model.md](18-security-model.md). For the agent build, read [19-build-test-release.md](19-build-test-release.md).
