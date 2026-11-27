---
title: Guest PID 1
---

# Guest PID 1

A single static Rust program of about 900 kibibytes is Process Identifier 1 (PID 1) inside every Kiri Virtual Machine (VM). It mounts the kernel filesystems, creates the data directories, dials the host over a virtual socket (vsock), sends its boot timings, brings up the network, and then serves requests with one `poll()` loop. It serves the host, reaps children, forwards container output, relays published ports, answers Domain Name System (DNS) queries, and runs the Dynamic Host Configuration Protocol (DHCP) client. No second daemon runs in the guest.

Kiri is a container engine. Its daemon runs on the host, which is macOS in the main case, and the VM uses Apple's Virtualization.framework. The same agent binary also runs directly on a Linux host, with no VM, when the `KIRI_AGENT_DIR` environment variable is set. This document covers both modes and marks the steps that belong to the guest only.

## Boot, step by step

`run` divides into two paths. When `transport::is_host_process()` is true, the agent runs as an ordinary root process on a Linux host, beside the daemon, and there is no VM. Otherwise the agent is the guest's PID 1 and it boots the guest. Steps 1 to 6 run before `serve`; steps 8 and 9 run on the first turn of `serve_loop`, before the first `poll`. The VM path is short and ordered (`crates/kiri-init/src/linux/mod.rs:124`):

```rust
    let paths = if transport::is_host_process() {
        // On a Linux host: the host's kernel filesystems, network and clock.
        host_dirs()?
    } else {
        leave_initramfs()?;
        mount_kernel_filesystems()?;
        sys::sethostname(b"kiri")?;
        // Containers may bind the VM's /etc/hostname, as on a Linux host.
        let _ = std::fs::write("/etc/hostname", "kiri\n");
        sys::loopback_up()?;
        data_dirs()?
    };
```

1. **Leave the initramfs.** The kernel starts `/init` from an initial RAM filesystem (initramfs). `leave_initramfs` makes a tmpfs at `/root`, moves the root there, and calls `chroot` (`crates/kiri-init/src/linux/mod.rs:170`). The kernel refuses `pivot_root` while the root is the initramfs, so this is what `switch_root` does. Containers need `pivot_root` because `chroot` can be escaped by a process that holds a directory outside the new root.
2. **Mount the kernel filesystems.** `mount_kernel_filesystems` mounts `proc`, `sysfs`, `devtmpfs`, `devpts`, a shared-memory tmpfs, the control group version 2 hierarchy, `/run` and `/tmp` (`crates/kiri-init/src/linux/mod.rs:192`).
3. **Set the host name.** `sethostname` sets `kiri`, and `/etc/hostname` gets the same text (`crates/kiri-init/src/linux/mod.rs:130`).
4. **Bring up loopback.** `sys::loopback_up()` makes `lo` usable (`crates/kiri-init/src/linux/mod.rs:133`).
5. **Mount the data disk and the layer store.** `data_dirs` mounts `/dev/vda` as `ext4` at `/var/lib/kiri`, the `DATA` constant (`crates/kiri-init/src/linux/mod.rs:664`). It grows the disk, mounts the Mac file share over `virtiofs`, creates `layers` and `containers`, and changes to `layers`, because overlay lower directories are relative to the layer store (`crates/kiri-init/src/linux/mod.rs:709`).
6. **Start swap and trim, on the data disk only.** `swap::start()` and `trim::start(DATA)` run only when the disk mount worked (`crates/kiri-init/src/linux/mod.rs:710`).
7. **Dial the host and say hello.** `serve` opens the host connection, reads memory values, encodes `Hello`, and enters the agent (`crates/kiri-init/src/linux/mod.rs:157`).

`dial_host` retries for up to 200 attempts, one millisecond apart, because the vsock device can still be in probe (`crates/kiri-init/src/linux/mod.rs:752`). The guest reaches the host at vsock context identifier 2, on `HOST_PORT = 1024` (`crates/kiri-proto/src/lib.rs:19`). `Hello` carries the protocol number, the boot and ready times, and the memory totals (`crates/kiri-proto/src/lib.rs:457`).

8. **Set up the network and start DHCP.** Inside `serve_loop`, `net::uplink()` writes the forwarding sysctls, raises the connection tracking limit, brings `eth0` up, installs the Network Address Translation (NAT) rules, and starts the DHCP client (`crates/kiri-init/src/linux/agent.rs:129`, `crates/kiri-init/src/linux/net.rs:823`). The loop does not wait for a lease; a container start runs `wait_for_lease`, which polls only the DHCP socket for at most three seconds before the start goes on (`crates/kiri-init/src/linux/agent.rs:511`, `crates/kiri-init/src/linux/agent.rs:987`).
9. **Create the DNS server object.** `Dns::default()` exists from the first turn of the loop; its sockets open when a network attaches a container, inside that namespace or on its gateway (`crates/kiri-init/src/linux/agent.rs:146`, `crates/kiri-init/src/linux/dns.rs:291`).

```mermaid
sequenceDiagram
    participant K as Kernel
    participant I as kiri-init PID 1
    participant D as Data disk
    participant N as Network
    participant H as Host daemon
    K->>I: start init from initramfs
    I->>I: leave initramfs and chroot
    I->>I: mount proc sys dev devtmpfs
    I->>N: raise loopback
    I->>I: set host name
    I->>D: mount data disk as ext4
    I->>D: create layer store and containers
    I->>D: start swap and trim
    I->>H: dial vsock port 1024
    I->>H: send Hello with boot times
    I->>N: start DHCP client on eth0
    I->>N: install NAT rules
    H->>I: Run Stats Publish and other messages
    I->>H: Started Output Exited and other replies
```

## What PID 1 does that other processes do not

PID 1 must not exit: the kernel panics when it exits. `power_off` syncs, calls `reboot` with `LINUX_REBOOT_CMD_POWER_OFF`, and then loops on `pause()` if `reboot` returns (`crates/kiri-init/src/linux/mod.rs:821`):

```rust
fn power_off() -> ! {
    // SAFETY: sync and reboot take no pointers.
    unsafe {
        libc::sync();
        libc::reboot(libc::LINUX_REBOOT_CMD_POWER_OFF);
    }
    // reboot only returns on failure; PID 1 must never exit.
    loop {
        // SAFETY: pause takes no arguments.
        unsafe { libc::pause() };
    }
}
```

Orphans re-parent to PID 1; inside a container's own PID namespace, that namespace's init is PID 1, and its orphans go there. The agent blocks `SIGCHLD`, the child-exit signal, and reads it from a signal file descriptor (signalfd) that the loop polls (`crates/kiri-init/src/linux/agent.rs:1277`):

```rust
fn child_signals() -> io::Result<OwnedFd> {
    // SAFETY: sigset manipulation on a local set, then plain syscalls.
    unsafe {
        let mut set: libc::sigset_t = std::mem::zeroed();
        libc::sigemptyset(&mut set);
        libc::sigaddset(&mut set, libc::SIGCHLD);
        sys::check(libc::sigprocmask(libc::SIG_BLOCK, &set, std::ptr::null_mut()) as _, "sigprocmask")?;
        let fd = sys::check(libc::signalfd(-1, &set, libc::SFD_CLOEXEC | libc::SFD_NONBLOCK) as _, "signalfd")?;
        Ok(OwnedFd::from_raw_fd(fd as RawFd))
    }
}
```

`reap` uses `waitpid` with `WNOHANG` and records each exit against its entry (`crates/kiri-init/src/linux/agent.rs:1434`).

On a Linux host, the agent also handles `SIGTERM` and `SIGINT`. A blocked signal mask would be inherited by every container process, so `term_signals` uses a real handler that writes one byte to a pipe; a caught handler is reset by `exec`, so the containers do not inherit it (`crates/kiri-init/src/linux/agent.rs:1318`):

```rust
extern "C" fn on_term(_: libc::c_int) {
    // A container's process, between its clone and its exec, still has
    // this handler (and the pipe): a signal meant for it must not stop the
    // agent.
    // SAFETY: getpid and write(2) are async-signal-safe.
    unsafe {
        if libc::getpid() == AGENT_PID.load(std::sync::atomic::Ordering::SeqCst) {
            libc::write(TERM_PIPE.load(std::sync::atomic::Ordering::SeqCst), b"t".as_ptr().cast(), 1);
        }
    }
}
```

The loop sees the pipe and calls `stop_containers` (`crates/kiri-init/src/linux/agent.rs:285`). `TERM_PIPE` holds the pipe's write end and `AGENT_PID` the agent's own Process Identifier. In the VM the host sends `Shutdown` or closes the connection instead.

The file `pid1.rs` is a different, smaller init: the optional `--init` of a container, not the guest's PID 1. It keeps the container's PID 1 as the process Kiri started and runs the program as its child, as Docker's small `tini` init does (`crates/kiri-init/src/linux/pid1.rs:1`). It blocks every forwardable signal except its own fault signals and terminal job-control ones, forks, forwards the rest to the child, and exits with the child's status, which its own `reap` reports as a shell does: the exit code, or 128 plus the signal (`crates/kiri-init/src/linux/pid1.rs:22`, `crates/kiri-init/src/linux/pid1.rs:74`, `crates/kiri-init/src/linux/pid1.rs:89`).

## The main loop

`serve_loop` builds one array of `pollfd` structures each turn; a descriptor of `-1` is ignored, so an absent listener costs no special case (`crates/kiri-init/src/linux/agent.rs:188`):

```rust
        fds.clear();
        fds.push(libc::pollfd { fd: conn.as_raw_fd(), events: libc::POLLIN, revents: 0 });
        fds.push(libc::pollfd { fd: sigfd.as_raw_fd(), events: libc::POLLIN, revents: 0 });
        // Always present (fd -1 is ignored by poll), so process fds start at 3.
        fds.push(libc::pollfd { fd: dhcp.as_ref().map_or(-1, Dhcp::fd), events: libc::POLLIN, revents: 0 });
        dns.interest(&mut fds);
        fds.push(libc::pollfd { fd: forward.as_raw_fd(), events: libc::POLLIN, revents: 0 });
        fds.push(libc::pollfd { fd: framed.as_raw_fd(), events: libc::POLLIN, revents: 0 });
```

The loop then adds each relay, each copy job, and each process's pipes. One timeout is the smallest of the DHCP retransmission timer, the DNS timer, and the terminal hang-up wait; pending file-change events force a zero timeout (`crates/kiri-init/src/linux/agent.rs:236`).

| File descriptor | Event | Handler |
|---|---|---|
| Host connection, protocol port 1024 | readable | `read_frame`, then `kiri_proto::decode` and the message match |
| Child signal signalfd | readable | `drain_signals`, then `reap` |
| DHCP socket | readable or timeout | `Dhcp::on_readable`, `Dhcp::on_timer` |
| DNS listeners and in-flight queries | readable or timeout | `Dns::on_readable`, `Dns::on_timer` |
| Relay listener 1025 | readable | `relay::accept` |
| Framed relay listener 1030 | readable | `relay::accept_framed` |
| User Datagram Protocol (UDP) relay listener 1029 | readable | `relay::accept_udp` |
| Copy listener | readable | `copy::accept` |
| Memory pressure file `/proc/pressure/memory` | priority | `Msg::MemoryPressure` message |
| Termination pipe on a Linux host | readable | `stop_containers`, then return |
| Usage measurement pipe | readable | `usage::Job::read`, then `Msg::Usage` |
| Process start pipe, stdout, stderr | readable | state check or `Msg::Output` |
| Process stdin | writable | `flush_input`, then `Msg::InputConsumed` |

Conditional rows appear only while their listener exists. Ports 1025, 1029 and 1030 are the relays of the next section. Port 1026 carries host-bound traffic, 1027 the Secure Shell agent, 1036 the engine Application Programming Interface (API), and 1038 egress; the copy listener is a unix socket for `docker cp` (`crates/kiri-init/src/linux/agent.rs:148`).

The loop body has a fixed order. Output and input go first, so a process's last words leave before its exit is reported. Then relays, the DNS timer, signals and finished processes are handled; only then is a host frame read (`crates/kiri-init/src/linux/agent.rs:280`, `crates/kiri-init/src/linux/agent.rs:426`, `crates/kiri-init/src/linux/agent.rs:449`).

## The message dispatcher

Every host request arrives as one length-prefixed frame. `read_frame` reads a four-byte length, then the body, and returns `false` on a clean end of stream (`crates/kiri-init/src/linux/agent.rs:1252`). A clean end of stream is the orphan rule in action: in the VM the host went away, so the agent returns, `main` calls `power_off`, and the VM stops (`crates/kiri-init/src/linux/agent.rs:450`).

Most messages run on the main thread and write one reply, including `Run`, `Exec`, `Publish` and the query calls. `Run` calls `container::spawn`, which performs one `clone3` in this same process and returns a `Process` (`crates/kiri-init/src/linux/agent.rs:505`, `crates/kiri-init/src/linux/container.rs:543`).

Two families run off the main thread because they can take seconds. `docker cp` runs in a forked child, one process per copy. The module comment states why (`crates/kiri-init/src/linux/copy.rs:1`):

> `docker cp`: files into and out of containers, one vsock connection per copy. Each copy runs in a forked child, so a large archive never stalls the event loop.

A `usage` query, used by `docker system df`, also runs in a forked child. The dispatcher starts the job and does not reply at once (`crates/kiri-init/src/linux/agent.rs:654`):

```rust
                Ok(Msg::UsageQuery) => {
                    // No reply here: replies go in order, and this can take
                    // seconds. The lines follow as a `Usage` message.
                    // One at a time: a query while one runs gets its answer.
                    if measuring.is_none() {
                        match super::usage::Job::start(&paths.layers, &paths.containers, Path::new(container::VOLUMES)) {
                            Ok(job) => measuring = Some(job),
                            Err(e) => {
                                // Answered at once, unmeasured, rather than
                                // left to the daemon's wait.
                                eprintln!("kiri-init: system df: {e}");
                                kiri_proto::encode_usage(&mut out, &[] as &[String]);
                                conn.write_all(&out)?;
                            }
                        }
                    }
                    continue;
                }
```

A second query while a job runs is not started; its lines answer it (`crates/kiri-init/src/linux/agent.rs:654`).

Before a start, the child mounts its layers and may copy the contents of a new volume; it writes one byte to a pipe when its root is ready. Until then the agent calls it "still making its root", and `settle_roots` reads that pipe without blocking (`crates/kiri-init/src/linux/container.rs:663`, `crates/kiri-init/src/linux/agent.rs:1085`).

A copy message is even more direct. The listener is polled, and each accepted connection becomes a child. Before accepting, `settle_roots` runs again, because nothing may enter a container before its root is in place (`crates/kiri-init/src/linux/agent.rs:345`).

The agent must stay single-threaded. `usage.rs` records what a thread once did (`crates/kiri-init/src/linux/usage.rs:7`):

> A thread that held the allocator's lock at that moment left the child with the lock taken and nobody to release it: the child hung on its first allocation, before its root was in place, and the start never finished.

So a long job becomes a child process, never a thread: no other thread can hold a lock at the moment of the fork.

`Shutdown` is handled in the same match. In the VM it waits for every child that is still filling a new volume, then kills the rest, and returns (`crates/kiri-init/src/linux/agent.rs:465`). On a Linux host it calls `stop_containers`, which kills, reaps, tears down mounts and control groups, and removes the containers' state (`crates/kiri-init/src/linux/agent.rs:1293`).

## DNS

The embedded DNS server gives containers Docker's name rules. The agent creates one Linux bridge for each Docker network, and the bridge's gateway address is that network's gateway. Container names and aliases on a user network answer with `A` records, the IPv4 address records, and with `AAAA`, the address records of Internet Protocol version 6 (IPv6), on an IPv6 network; every other name goes upstream. The server listens on each gateway at port 53, and at `127.0.0.11` in each container namespace (`crates/kiri-init/src/linux/dns.rs:1`).

The `127.0.0.11` socket does not take port 53 directly. `embedded_socket` binds a free high port and adds a netfilter redirect from `127.0.0.11:53` to it, so a container can run its own DNS server on `0.0.0.0:53` (`crates/kiri-init/src/linux/dns.rs:1407`):

```rust
fn embedded_socket() -> io::Result<(OwnedFd, Option<OwnedFd>)> {
    let sock = bound(EMBEDDED, 0)?;
    let (tcp, tcp_port) = match tcp_bound(EMBEDDED, 0).and_then(|t| local_port(&t).map(|p| (t, p))) {
        Ok((t, p)) => (Some(t), Some(p)),
        Err(_) => (None, None),
    };
    let redirected = local_port(&sock).and_then(|up| super::netlink::redirect_embedded_dns(EMBEDDED, up, tcp_port));
```

`EMBEDDED` is `[127, 0, 0, 11]` (`crates/kiri-init/src/linux/dns.rs:85`). When a network attaches a container, `serve_in` enters the namespace with `setns` and opens these sockets there, so no process runs in the container (`crates/kiri-init/src/linux/dns.rs:291`).

Names are stored per bridge, in lower case, as a list of addresses, and a repeated address is not added twice (`crates/kiri-init/src/linux/dns.rs:336`).

`answer_with_host_fn` parses the question and searches the server's networks. If two networks hold the name, the first by Docker network name answers, not the first network joined (`crates/kiri-init/src/linux/dns.rs:615`):

```rust
        let known = |n: &str| {
            HOST_NAMES.contains(&n)
                || self.servers[server].bridges.iter().any(|b| self.names.get(b).is_some_and(|t| t.contains_key(n)) || self.names6.get(b).is_some_and(|t| t.contains_key(n)))
        };
        let service = if known(&name) { None } else { service_base(&name, known) };
        let lookup = service.unwrap_or(&name);
```

A known container name with no record of the asked type gets a success reply with no records, not a forwarded query. Synthesized records use a Time To Live (TTL) of 600 seconds (`crates/kiri-init/src/linux/dns.rs:34`). The names `host.docker.internal`, `host.kiri.internal` and `gateway.docker.internal` answer with the host address (`crates/kiri-init/src/linux/dns.rs:45`).

A name that is not local is forwarded. The upstream list is the DHCP lease's DNS servers, or the container's own `--dns` servers, which replace that list for its queries. In the VM, a query first goes to the VM's resolver at the NAT gateway. If that resolver refuses it, cannot be reached, or leaves it unanswered for one second, the query goes through the host daemon over vsock (`crates/kiri-init/src/linux/dns.rs:563`). A container's own servers are tried in order, at most three, each with four seconds and a total of twelve seconds (`crates/kiri-init/src/linux/dns.rs:66`).

The cache in this path is not an answer cache; only queries in flight in `pending`. `agent.rs` caches the host's resolver list keyed by the metadata of `/etc/resolv.conf` and `/run/systemd/resolve/resolv.conf`, re-read at most every 250 milliseconds (`crates/kiri-init/src/linux/agent.rs:55`).

```mermaid
sequenceDiagram
    participant C as Container
    participant R as Embedded DNS
    participant U as Upstream resolver
    participant H as Host daemon
    C->>R: query a name and record type
    R->>R: search names on its bridges
    alt name is local
        R->>C: answer with the address
    else name is external
        R->>U: forward with a new identifier
        U->>R: answer
        R->>C: relay the answer
    else upstream fails
        R->>H: relay the query over vsock
        H->>R: answer from the Mac resolvers
        R->>C: relay the answer
    end
```

## Networking boot

The guest network uses hand-written route netlink and nf_tables messages, not the `ip` or `nft` programs (`crates/kiri-init/src/linux/netlink.rs:1`). `Netlink::request` sends a batch and turns a non-zero error into an `io::Error` (`crates/kiri-init/src/linux/netlink.rs:133`).

A virtual Ethernet pair (veth) is one message. The host end goes to the bridge and gets a name, and the peer end goes into the container's network namespace through its file descriptor (`crates/kiri-init/src/linux/netlink.rs:293`):

```rust
pub fn create_veth(nl: &mut Netlink, host: &str, bridge_index: i32, netns: &std::fs::File, mtu: u32, peer: &str, peer_mac: Option<[u8; 6]>) -> io::Result<()> {
    let mut m = Msg::new(RTM_NEWLINK, NLM_F_ACK | NLM_F_CREATE | NLM_F_EXCL);
    m.raw(&ifinfo(0, libc::IFF_UP as u32, libc::IFF_UP as u32)).attr_str(IFLA_IFNAME, host).attr_u32(IFLA_MASTER, bridge_index as u32);
    m.attr_u32(IFLA_MTU, mtu);
    m.nest(IFLA_LINKINFO).attr_str(IFLA_INFO_KIND, "veth");
    m.nest(IFLA_INFO_DATA).nest(VETH_INFO_PEER);
    m.raw(&ifinfo(0, 0, 0)).attr_str(IFLA_IFNAME, peer).attr_u32(IFLA_NET_NS_FD, netns.as_raw_fd() as u32).attr_u32(IFLA_MTU, mtu);
```

`net::uplink` also turns off bridge netfilter for same-bridge container traffic and raises `nf_conntrack_max` to at least 262144 (`crates/kiri-init/src/linux/net.rs:832`). It installs one masquerade rule set for the guest, and a table named `kiri` for address translation and redirects (`crates/kiri-init/src/linux/net.rs:642`). Masquerade rewrites container source addresses to the uplink address, so replies return; same-bridge traffic skips netfilter because both ends are already local.

The guest kernel forwards published Transmission Control Protocol (TCP) ports, not a user-space proxy; published User Datagram Protocol (UDP) ports use the 1029 relay. A `Dnat` entry names one translation: the flag `udp`, the host side `host_ip` and `host_port`, and the container side `to_ip` and `to_port` (`crates/kiri-init/src/linux/netlink.rs:726`). `publish_vm` rebuilds the whole table with the new list, so the redirects for `host.docker.internal` and egress stay in place (`crates/kiri-init/src/linux/net.rs:870`). The 1026 relay also carries traffic to `host.docker.internal`, and the 1038 relay carries egress traffic out through the host. The guest kernel forwards published ports because the container address is behind a bridge; the host only sees the uplink address.

On a Linux host, `firewall.rs` solves a different problem. The host may already have a forward chain that drops unknown traffic. Kiri adds rules to Docker's `DOCKER-USER` chain, or to the top of `FORWARD`, creates a `kiri` zone for firewalld, and never changes another program's nftables chain. It rechecks after each nf_tables change, so a firewall reloaded after the engine is still covered (`crates/kiri-init/src/linux/firewall.rs:1`, `crates/kiri-init/src/linux/firewall.rs:315`).

## Port relay

Three vsock ports carry forwarded traffic (`crates/kiri-init/src/linux/relay.rs:11`):

- `PORT = 1025`: Transmission Control Protocol (TCP) relay.
- `UDP_PORT = 1029`: UDP relay.
- `FRAMED_PORT = 1030`: TCP relay with framed replies.

On every accepted stream the host sends six bytes: a four-byte Internet Protocol version 4 (IPv4) address and a two-byte port. The agent connects there and moves bytes both ways with 64-kibibyte buffers (`crates/kiri-init/src/linux/relay.rs:82`). A relay holds the host socket, the target socket and two one-way pipes (`crates/kiri-init/src/linux/relay.rs:50`). `Relay::interest` gives the loop its readable and writable sides; `Relay::step` makes progress and marks the relay dead when nothing is left (`crates/kiri-init/src/linux/relay.rs:148`):

```rust
    pub fn step(&mut self) {
        if let Err(e) = self.try_step() {
            if !would_block(&e) {
                self.dead = true;
            }
        }
        if self.up.shut && self.down.shut {
            self.dead = true;
        }
    }
```

The framed port exists because Virtualization.framework sometimes drops a guest's vsock half-close that follows data too closely, and the Mac then waits for an end that never comes. Port 1030 carries the same bytes as `u32 len | bytes` frames, and an empty frame is the end (`crates/kiri-init/src/linux/relay.rs:16`). `read_frame_into` writes the length of the bytes it has read before each frame (`crates/kiri-init/src/linux/relay.rs:112`). The plain relay uses `shutdown(SHUT_WR)` after the last byte (`crates/kiri-init/src/linux/relay.rs:262`).

UDP has no half-close. The host sends datagrams as `u16 len | bytes`; a full socket buffer drops them, which is correct for UDP (`crates/kiri-init/src/linux/relay.rs:272`). The agent keeps no idle timer: the host closes the stream when it is idle, and both directions shut (`crates/kiri-init/src/linux/relay.rs:290`).

## Resource reporting

`StatsRequest` reads `/proc/meminfo` and returns one `Stats` message with the memory totals, the agent's resident memory, memory held by containers, stall time, out-of-memory kills, and balloon and committed values when the kernel reports them (`crates/kiri-init/src/linux/agent.rs:482`). Balloon is memory taken back by the host; committed is reserved virtual memory. `held_kib` uses the root control group when the process is PID 1, because then it is the whole guest; on a Linux host it sums the containers' control group and the agent's own resident memory (`crates/kiri-init/src/linux/agent.rs:1207`).

Memory pressure is a kernel notification. The loop opens `/proc/pressure/memory` and writes a pressure stall information (PSI) trigger: a stall of 50 milliseconds within any 500-millisecond window, written as `some 50000 500000` (`crates/kiri-init/src/linux/agent.rs:1012`).

When the file reports a priority event, the agent sends at most ten `MemoryPressure` messages a second, each with `MemAvailable` and the stall value; a 100-millisecond gate limits them (`crates/kiri-init/src/linux/agent.rs:323`).

Swap is a file on the data disk. The host names its size in mebibytes on the kernel command line as `kiri.swap=<MiB>`; the last such argument wins (`crates/kiri-init/src/linux/swap.rs:28`). The file is `/var/lib/kiri/swapfile`, owned by root with mode `0600`, because swapped pages are any container's memory (`crates/kiri-init/src/linux/swap.rs:17`). It must hold at least ten pages, the kernel minimum; an oversized value is an error (`crates/kiri-init/src/linux/swap.rs:75`).

The file is allocated with `fallocate`, not left sparse, because the kernel refuses holes. It gets the version 1 header that the Linux `mkswap` tool writes (`crates/kiri-init/src/linux/swap.rs:100`). A file that already has the requested size, mode and header is kept (`crates/kiri-init/src/linux/swap.rs:68`); zero removes the file. `swapon` uses the discard flag, so freed pages return space to the Mac's sparse image (`crates/kiri-init/src/linux/swap.rs:21`). After a successful start the agent enables the shrinker of zswap, which keeps swapped pages compressed in memory, or cold pages never reach the file (`crates/kiri-init/src/linux/swap.rs:55`).

`TrimDisk` calls `trim::trim(DATA)` and replies with the trimmed bytes, used bytes and capacity (`crates/kiri-init/src/linux/agent.rs:878`). `usage.rs` measures what `docker system df` shows: allocated blocks, a hard link once, and never across into another filesystem (`crates/kiri-init/src/linux/usage.rs:146`).

## Clocks, roots, file events, syscalls and host options

**Clock and time zone.** `SetTime` carries the host's Unix time in nanoseconds. In the VM only, the agent compares it with its own clock. A difference of 250 milliseconds or less is ignored. A difference up to one second is slewed with `adjtimex` and `ADJ_OFFSET_SINGLESHOT`. A larger difference sets the clock directly (`crates/kiri-init/src/linux/agent.rs:713`, `crates/kiri-init/src/linux/agent.rs:1240`). On the Windows Subsystem for Linux (WSL) 2, `localtime::ensure_localtime` repairs a missing or empty `/etc/localtime` and writes a small time zone file when none exists (`crates/kiri-init/src/linux/localtime.rs:203`).

**Roots.** `roots.rs` keeps one overlay mount per container, shared by the container, `docker cp` and export. Two overlay mounts of one writable layer at the same time are undefined behavior to the kernel, which does not coordinate their copy-up, so only the agent mounts roots and a copy child asks it for one over a socket pair (`crates/kiri-init/src/linux/roots.rs:1`). The first user mounts, and the last one unmounts and deletes the container directory if it was removed (`crates/kiri-init/src/linux/roots.rs:113`, `crates/kiri-init/src/linux/roots.rs:148`). A layer in use as a lower directory of a live mount also stays when the daemon sends `RetainLayers`, its list of layers to keep (`crates/kiri-init/src/linux/agent.rs:706`).

**File change events.** Apple's virtiofs server does not tell the guest when a Mac file changes. The daemon watches the Mac and sends `OP<TAB>PATH` lines, which the agent writes to `/proc/kiri-fsnotify`, a file that Kiri's patched guest kernel adds; the kernel raises inotify events from there (`crates/kiri-init/src/linux/fsnotify.rs:1`).

**System call helpers.** `sys.rs` holds every unsafe call the guest uses: mounts, `clone3`, `setns`, `pipe2`, descriptor passing, pseudo-terminals and `close_range` (`crates/kiri-init/src/linux/sys.rs:1`, `crates/kiri-init/src/linux/sys.rs:800`). `clone3` tries the direct system call first, then falls back to `clone` (`crates/kiri-init/src/linux/sys.rs:566`).

**Host options.** `Run` and `Exec` carry `HostConfig` settings as tab-separated lines. `hostopts::parse` accepts resource limits, sysctls, devices, device rules, supplementary groups, masked and read-only paths, and `--cgroupns host` (`crates/kiri-init/src/linux/hostopts.rs:78`). Each sysctl is limited to the namespace that may hold it (`crates/kiri-init/src/linux/hostopts.rs:98`). The limits that every container and build step inherits are set once at PID 1 start (`crates/kiri-init/src/linux/mod.rs:149`).

## Shutdown and the orphan rule

The module comment at the top of `main.rs` states the rule (`crates/kiri-init/src/main.rs:1`):

> It mounts the kernel filesystems, dials the host over vsock, reports how long boot took, then serves requests until told to power off. If the host goes away the VM powers itself off, so a crashed host never leaves an orphan VM holding memory.

In the VM, `Shutdown` waits for any child still filling a new volume, then sends `SIGKILL` to the rest; on a Linux host the daemon has already stopped the containers, so the agent kills and tears down what is left (`crates/kiri-init/src/linux/agent.rs:465`).

If the host never sends `Shutdown`, the host connection reaches end of stream. The VM branch returns `Ok(())`, `run` skips the Linux-host sweep, and `main` calls `power_off` (`crates/kiri-init/src/linux/agent.rs:450`, `crates/kiri-init/src/linux/mod.rs:53`). On a Linux host the same end of stream means the daemon died, so the agent stops every container first, because there is no live restore (`crates/kiri-init/src/linux/agent.rs:452`).

## Aha: PID 1 is also the container runtime

**Aha:** The guest agent is both PID 1 and the container runtime. There is no second daemon, no `runc`, and no shim. A container start is one `clone3` call in the same process that talks to the host (`crates/kiri-init/src/linux/agent.rs:523`, `crates/kiri-init/src/linux/container.rs:707`):

```rust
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

This design removes steps from the latency path. There is no message to a second service, no runtime process to load, and no shim that copies standard input and output. There is no state file and no lock between two daemons. The namespaces come from the same `clone3`; `CLONE_INTO_CGROUP` joins a control group and `CLONE_NEWCGROUP` makes its namespace. Output pipes are polled by the loop that owns the host connection. The start path has one process boundary, and the boundary is the container itself.

The design also keeps the agent single-threaded: a `clone3` child copies only the calling thread, so a lock held by another thread would stay taken. Disk measurement runs in a forked child, and the DHCP client and DNS server are state machines in `poll` (`crates/kiri-init/src/linux/usage.rs:5`, `crates/kiri-init/src/linux/net.rs:884`).

## Source map

| File | Role |
|---|---|
| `crates/kiri-init/src/main.rs` | Entry point and the orphan rule |
| `crates/kiri-init/src/linux/mod.rs` | Boot, data disk, host dial, power off |
| `crates/kiri-init/src/linux/agent.rs` | The `poll` loop and message dispatcher |
| `crates/kiri-init/src/linux/pid1.rs` | Optional container `--init` |
| `crates/kiri-init/src/linux/dns.rs` | Embedded DNS server and forwarding |
| `crates/kiri-init/src/linux/net.rs` | Uplink, DHCP client, NAT install |
| `crates/kiri-init/src/linux/netlink.rs` | Route netlink and nf_tables messages |
| `crates/kiri-init/src/linux/firewall.rs` | Host firewall cooperation |
| `crates/kiri-init/src/linux/relay.rs` | TCP, UDP and framed port relay |
| `crates/kiri-init/src/linux/usage.rs` | Disk usage measurement in a child |
| `crates/kiri-init/src/linux/swap.rs` | Swap file creation and resize |
| `crates/kiri-init/src/linux/localtime.rs` | Time zone repair |
| `crates/kiri-init/src/linux/roots.rs` | Shared overlay mounts |
| `crates/kiri-init/src/linux/fsnotify.rs` | Host file events as inotify |
| `crates/kiri-init/src/linux/sys.rs` | System call wrappers |
| `crates/kiri-init/src/linux/hostopts.rs` | HostConfig options |
| `crates/kiri-init/Cargo.toml` | Dependencies, including compression and tar readers |

## What to read next

- [Guest wire protocol](06-guest-wire-protocol.md): the frames and message types that the dispatcher decodes.
- [VM boot](07-vm-boot.md): how the host starts the VM and binds the vsock listener that PID 1 dials.
- [Container start](09-container-start.md): the `clone3` path, namespaces, `pivot_root` and the first exec.
- [Networking and domains](10-networking-and-domains.md): bridges, veth pairs, published ports and local names from the host side.
