---
title: Guest PID 1
---

# Guest PID 1

A single static Rust program of about 900 kibibytes is Process Identifier 1 (PID 1) inside every Kiri Virtual Machine (VM). It mounts the kernel filesystems, creates the data directories, dials the host over a virtual socket (vsock), sends its boot timings, brings up the network, and then serves requests with one `poll()` loop. It serves the host, reaps children, forwards container output, relays published ports, answers Domain Name System (DNS) queries, and runs the Dynamic Host Configuration Protocol (DHCP) client.

Kiri is a container engine. Its daemon runs on the host and the VM uses Virtualization.framework. The same binary runs directly on a Linux host when `KIRI_AGENT_DIR` is set: `transport::is_host_process()` checks it, and it names the unix-socket directory (`g<port>.sock` for the agent, `h<port>.sock` for the daemon) (`crates/kiri-init/src/linux/transport.rs:16`).

## Boot, step by step

`run` calls `leave_initramfs`, `mount_kernel_filesystems`, `sethostname`, `loopback_up` and `data_dirs` in that order (`crates/kiri-init/src/linux/mod.rs:124`). When `transport::is_host_process()` is true, the agent is an ordinary root process on a Linux host, beside the daemon, and there is no VM. Steps 1 to 5 are guest-only; on a Linux host `host_dirs()` replaces them, prepares the host data directory and claims the network namespace (`crates/kiri-init/src/linux/mod.rs:222`). Step 6 dials the host, by vsock or unix socket. Steps 7 and 8 run on the first turn of `serve_loop`, before the first `poll`.

1. **Leave the initramfs.** The kernel starts `/init` from an initial RAM filesystem (initramfs). `leave_initramfs` mounts a tmpfs on `/root`, moves it onto `/`, and chroots into it (`crates/kiri-init/src/linux/mod.rs:170`). The kernel refuses `pivot_root` while the root is the initramfs (`crates/kiri-init/src/linux/mod.rs:181`):

```rust
        check(libc::chdir(c"/root".as_ptr()) as _, "chdir /root")?;
        check(libc::mount(c".".as_ptr(), c"/".as_ptr(), std::ptr::null(), libc::MS_MOVE, std::ptr::null()) as _, "move root")?;
        check(libc::chroot(c".".as_ptr()) as _, "chroot")?;
        check(libc::chdir(c"/".as_ptr()) as _, "chdir /")?;
```

The guest may `chroot` at boot because only trusted PID 1 exists then; a container runs untrusted code that can keep a descriptor to the old root, so it needs `pivot_root`.
2. **Mount the kernel filesystems.** `mount_kernel_filesystems` mounts `proc`, `sysfs`, `devtmpfs`, `devpts`, a shared-memory tmpfs, the control group version 2 hierarchy, `/run` and `/tmp` (`crates/kiri-init/src/linux/mod.rs:192`).
3. **Set the host name and bring up loopback.** `sethostname` sets `kiri`, `/etc/hostname` gets the same text, and `sys::loopback_up()` makes `lo` usable (`crates/kiri-init/src/linux/mod.rs:130`, `crates/kiri-init/src/linux/mod.rs:133`).
4. **Mount the data disk and the layer store.** `data_dirs` mounts `/dev/vda` as `ext4` on `/var/lib/kiri`, the `DATA` constant, grows it, mounts the Mac share over `virtiofs`, and creates `layers` and `containers` (`crates/kiri-init/src/linux/mod.rs:664`). `layers` is the layer store of unpacked image layers that overlay mounts use as read-only lower directories; the agent changes to it because lower directories are relative to it (`crates/kiri-init/src/linux/mod.rs:709`).
5. **Start swap and trim, on the data disk only.** `swap::start()` and `trim::start(DATA)` run only when the disk mount worked (`crates/kiri-init/src/linux/mod.rs:710`). Trim returns freed blocks to the data disk image.
6. **Dial the host and say hello.** `serve` opens the host connection, reads memory values, encodes `Hello`, and enters the agent (`crates/kiri-init/src/linux/mod.rs:157`).

`dial_host` retries for up to 200 attempts, one millisecond apart, because the vsock device can still be in probe (`crates/kiri-init/src/linux/mod.rs:752`). The guest reaches the host at vsock identifier 2, on `HOST_PORT = 1024` (`crates/kiri-proto/src/lib.rs:19`). `Hello` carries the protocol number, the boot and ready times, and the memory totals (`crates/kiri-proto/src/lib.rs:457`).

7. **Set up the network and start DHCP.** The `eth0` uplink and the DHCP client are guest-only. `net::uplink()` enables Internet Protocol version 4 forwarding, raises the connection tracking limit, brings `eth0` up, installs the Network Address Translation (NAT) rules, and starts DHCP (`crates/kiri-init/src/linux/agent.rs:129`, `crates/kiri-init/src/linux/net.rs:823`). A Linux host runs `net::host_uplink()` instead, which claims the namespace and installs NAT, with no DHCP (`crates/kiri-init/src/linux/net.rs:469`). A container start runs `wait_for_lease`, which polls the DHCP socket for at most three seconds (`crates/kiri-init/src/linux/agent.rs:511`, `crates/kiri-init/src/linux/agent.rs:987`).
8. **Create the DNS server object.** `Dns::default()` exists from the first turn of the loop; its sockets open when a network attaches a container, inside that namespace or on its gateway (`crates/kiri-init/src/linux/agent.rs:146`, `crates/kiri-init/src/linux/dns.rs:291`).

```mermaid
sequenceDiagram
    participant K as Kernel
    participant I as kiri-init PID 1
    participant D as Data disk
    participant N as Network
    participant H as Host daemon
    K->>I: start init from initramfs
    Note over I: guest path only
    I->>I: leave initramfs and chroot
    I->>I: mount proc sys dev devtmpfs
    I->>I: set host name
    I->>N: raise loopback
    I->>D: mount data disk as ext4
    I->>D: create layer store and containers
    I->>D: start swap and trim
    I->>H: dial vsock port 1024
    I->>H: send Hello with boot times
    I->>N: start DHCP client on eth0
    I->>N: install NAT rules
    I->>I: create DNS server object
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

`reap` uses `waitpid` with `WNOHANG` and records each exit against its entry (`crates/kiri-init/src/linux/agent.rs:1434`). The agent's `SIGCHLD` block is safe to inherit because every container process clears its signal mask before `exec` (`crates/kiri-init/src/linux/container.rs:2876`), and `pid1.rs` sets its own mask.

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

On a container's own start, where `console` is true, with `--init`, the child calls `pid1.rs` in place of its `exec` (`crates/kiri-init/src/linux/container.rs:2862`):

```rust
    if console && p.init {
        install_late();
        super::pid1::run(&exe, argv.as_ptr(), envp.as_ptr(), p.tty);
    }
```

## The main loop

`serve_loop` rebuilds the `pollfd` array each turn; `-1` is ignored, so an absent listener needs no special case (`crates/kiri-init/src/linux/agent.rs:188`):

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

The timeout is the smallest of the DHCP timer, the DNS timer and the terminal hang-up wait, the delay before a closed terminal is polled again; pending file-change events force zero (`crates/kiri-init/src/linux/agent.rs:236`).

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

The array starts with three fixed entries: 0 the host connection, 1 the signal descriptor, 2 the DHCP socket or -1. From index 3 the loop scans every descriptor and dispatches by its number; DNS, relay and per-process pipes are appended after the fixed entries. The source comment "process fds start at 3" marks that generic scan, not the position of the process pipes (`crates/kiri-init/src/linux/agent.rs:192`).

## The message dispatcher

Every host request arrives as one length-prefixed frame. `read_frame` reads a four-byte length, then the body, and returns `false` on a clean end of stream, which means the host went away (`crates/kiri-init/src/linux/agent.rs:1252`).

Most messages run on the main thread and write one reply, including `Run`, `Exec`, `Publish` and the query calls. `Run` calls `container::spawn`, which performs one `clone3` in this same process and returns a `Process` (`crates/kiri-init/src/linux/agent.rs:523`, `crates/kiri-init/src/linux/container.rs:543`, `crates/kiri-init/src/linux/container.rs:707`). `Process` holds id, pid, stdio, namespace and teardown state (`crates/kiri-init/src/linux/container.rs:74`); `Prepared` holds what is worked out before the clone: arguments, mounts, namespace joins, capabilities and seccomp (`crates/kiri-init/src/linux/container.rs:293`).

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

A second query during a job is skipped. `Usage` carries no identifier: the daemon counts `Usage` messages, and each waiter waits for that count to pass the value it saw before it asked, so one message answers both queries (`crates/kiri/src/daemon/vmlink.rs:602`).

Before a start, the child mounts its layers and may copy the contents of a new volume; it writes one byte to a pipe when its root is ready. Until then the agent calls it "still making its root", and `settle_roots` reads that pipe without blocking (`crates/kiri-init/src/linux/container.rs:663`, `crates/kiri-init/src/linux/agent.rs:1085`).

A copy listener accepts each connection and forks a child; `settle_roots` runs first, because nothing may enter a container before its root is in place (`crates/kiri-init/src/linux/agent.rs:345`).

The agent must stay single-threaded: a thread that held the allocator's lock at a fork left the child stuck on its first allocation, before its root was in place (`crates/kiri-init/src/linux/usage.rs:7`).

## DNS

The embedded DNS server gives containers Docker's name rules. Each Docker network is a Linux bridge; its address is the network's gateway. Container names and aliases on a user network answer with `A` records, the Internet Protocol version 4 (IPv4) address records, and with `AAAA`, the address records of Internet Protocol version 6 (IPv6), on an IPv6 network; every other name goes upstream. The server listens on each gateway at port 53, and at `127.0.0.11` in each container namespace (`crates/kiri-init/src/linux/dns.rs:1`).

The `127.0.0.11` socket avoids port 53. `embedded_socket` binds a free high port and adds a netfilter redirect from `127.0.0.11:53` to it, so a container can run its own DNS server on `0.0.0.0:53` (`crates/kiri-init/src/linux/dns.rs:1407`):

```rust
fn embedded_socket() -> io::Result<(OwnedFd, Option<OwnedFd>)> {
    let sock = bound(EMBEDDED, 0)?;
    let (tcp, tcp_port) = match tcp_bound(EMBEDDED, 0).and_then(|t| local_port(&t).map(|p| (t, p))) {
        Ok((t, p)) => (Some(t), Some(p)),
        Err(_) => (None, None),
    };
    let redirected = local_port(&sock).and_then(|up| super::netlink::redirect_embedded_dns(EMBEDDED, up, tcp_port));
    match redirected {
        Ok(()) => Ok((sock, tcp)),
        Err(e) => {
            static SAID: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(false);
            if !SAID.swap(true, std::sync::atomic::Ordering::Relaxed) {
                eprintln!("kiri-init: dns: no redirect to the embedded DNS ({e}); it takes port 53 in each container");
            }
            drop((sock, tcp));
            let udp53 = bound(EMBEDDED, 53)?;
            Ok((udp53, tcp_bound(EMBEDDED, 53).ok()))
        }
    }
}
```

On success it returns the high-port sockets; on failure it drops them, says so once, and binds port 53 (`crates/kiri-init/src/linux/dns.rs:1414`).

`EMBEDDED` is `[127, 0, 0, 11]` (`crates/kiri-init/src/linux/dns.rs:85`). When a network attaches a container, `serve_in` enters the namespace with `setns` and opens these sockets there, so no process runs in the container (`crates/kiri-init/src/linux/dns.rs:291`).

`answer_with_host_fn` parses the question and searches the server's networks. If two networks hold the name, the first by Docker network name answers, not the first network joined (`crates/kiri-init/src/linux/dns.rs:615`):

```rust
        let known = |n: &str| {
            HOST_NAMES.contains(&n)
                || self.servers[server].bridges.iter().any(|b| self.names.get(b).is_some_and(|t| t.contains_key(n)) || self.names6.get(b).is_some_and(|t| t.contains_key(n)))
        };
        let service = if known(&name) { None } else { service_base(&name, known) };
        let lookup = service.unwrap_or(&name);
```

A known name with no record of the asked type gets a success reply with no records, not a forwarded query. Synthesized records use a Time To Live (TTL) of 600 seconds (`crates/kiri-init/src/linux/dns.rs:34`). The names `host.docker.internal`, `host.kiri.internal` and `gateway.docker.internal` answer with the host address (`crates/kiri-init/src/linux/dns.rs:45`).

A name that is not local is forwarded. A container's own `--dns` servers win; when it has none, the DHCP lease's DNS servers are tried, and on a Linux host the cached host resolver list takes the lease's place. In the VM the lease server is the resolver at the NAT gateway. If that resolver refuses the query, cannot be reached, or leaves it unanswered for one second, the query goes through the host daemon over vsock (`crates/kiri-init/src/linux/dns.rs:563`). A container's own servers are tried in order, at most three, each with four seconds and a total of twelve seconds (`crates/kiri-init/src/linux/dns.rs:66`). When neither list can answer, the client gets a failure reply.

There is no answer cache, only in-flight queries in `pending`; `agent.rs` caches the host resolver list by the metadata of `/etc/resolv.conf` and `/run/systemd/resolve/resolv.conf`, re-read at most every 250 milliseconds (`crates/kiri-init/src/linux/agent.rs:55`).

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
    else name is not local
        R->>U: forward
        alt upstream answers
            U->>R: answer
            R->>C: relay the answer
        else upstream refuses or times out
            R->>H: relay over vsock
            H->>R: answer
            R->>C: relay the answer
        end
    end
```

## Networking boot

The guest network uses hand-written route netlink and nf_tables messages, not the `ip` or `nft` programs (`crates/kiri-init/src/linux/netlink.rs:1`). `Netlink::request` sends a batch and turns a non-zero error into an `io::Error` (`crates/kiri-init/src/linux/netlink.rs:133`).

A virtual Ethernet pair (veth) is one message: the host end joins the bridge, and the peer end goes into the container's namespace through its file descriptor (`crates/kiri-init/src/linux/netlink.rs:293`):

```rust
pub fn create_veth(nl: &mut Netlink, host: &str, bridge_index: i32, netns: &std::fs::File, mtu: u32, peer: &str, peer_mac: Option<[u8; 6]>) -> io::Result<()> {
    let mut m = Msg::new(RTM_NEWLINK, NLM_F_ACK | NLM_F_CREATE | NLM_F_EXCL);
    m.raw(&ifinfo(0, libc::IFF_UP as u32, libc::IFF_UP as u32)).attr_str(IFLA_IFNAME, host).attr_u32(IFLA_MASTER, bridge_index as u32);
    m.attr_u32(IFLA_MTU, mtu);
    m.nest(IFLA_LINKINFO).attr_str(IFLA_INFO_KIND, "veth");
    m.nest(IFLA_INFO_DATA).nest(VETH_INFO_PEER);
    m.raw(&ifinfo(0, 0, 0)).attr_str(IFLA_IFNAME, peer).attr_u32(IFLA_NET_NS_FD, netns.as_raw_fd() as u32).attr_u32(IFLA_MTU, mtu);
    if let Some(mac) = peer_mac {
        m.attr(IFLA_ADDRESS, &mac);
    }
    m.end().end().end();
    nl.request(&mut [m])
}
```

`net::uplink` also turns off bridge netfilter for same-bridge container traffic and raises `nf_conntrack_max` to at least 262144 (`crates/kiri-init/src/linux/net.rs:832`). It installs one masquerade rule set for the guest, and a table named `kiri` for address translation and redirects (`crates/kiri-init/src/linux/net.rs:642`). Masquerade rewrites container source addresses to the uplink address, so replies return.

Published Transmission Control Protocol (TCP) ports have two paths: the guest kernel's DNAT for connections from the Mac's NAT address, and the 1025 or 1030 relay for connections the host forwards over vsock. Published User Datagram Protocol (UDP) ports use the 1029 relay in the VM. A `Dnat` entry names one translation: the flag `udp`, the host side `host_ip` and `host_port`, and the container side `to_ip` and `to_port` (`crates/kiri-init/src/linux/netlink.rs:726`). `publish_vm` rebuilds the whole table with the new list, so the redirects for `host.docker.internal` and egress stay in place (`crates/kiri-init/src/linux/net.rs:870`). The 1026 relay also carries traffic to `host.docker.internal`, and the 1038 relay carries egress traffic out through the host. The guest kernel forwards published ports because the container address is behind a bridge; the host only sees the uplink address.

On a Linux host, `firewall.rs` adds rules to Docker's `DOCKER-USER` chain or `FORWARD` and creates a firewalld zone, without changing another program's nftables chain; it rechecks after each change (`crates/kiri-init/src/linux/firewall.rs:1`, `crates/kiri-init/src/linux/firewall.rs:315`).

## Port relay

Each service has a numbered port; on a Linux host it is a unix socket `g<port>.sock` (`crates/kiri-init/src/linux/relay.rs:11`).

| Port | Path | Traffic |
|---|---|---|
| 1024 | agent to host | control protocol |
| 1025 | host to agent | TCP port forwarding |
| 1026 | container to agent, agent to host | host-bound TCP, `host.docker.internal`, published loopback ports, VM only |
| 1027 | container to agent, agent to host | Secure Shell agent |
| 1029 | host to agent | UDP port forwarding |
| 1030 | host to agent | framed TCP port forwarding |
| 1036 | container to agent, agent to host | engine socket, VM only |
| 1038 | container to agent, agent to host | egress TCP, VM only |

Ports 1025, 1029 and 1030 carry host-initiated port forwarding. Kernel Network Address Translation is a second path for published TCP ports that arrive on the guest uplink (`crates/kiri-init/src/linux/net.rs:870`).

On every accepted stream on 1025, 1029 or 1030, the host sends six bytes, an IPv4 address and a port; the agent connects and moves bytes both ways in 64-kibibyte buffers (`crates/kiri-init/src/linux/relay.rs:82`). On 1026 and 1038 the agent writes that six-byte header toward the host. A relay holds the host socket, the target socket and two one-way pipes, one for each direction. Each pipe has its own buffer and end-of-stream flag, so either side can half-close alone (`crates/kiri-init/src/linux/relay.rs:50`). `Relay::interest` gives the loop its readable and writable sides; `Relay::step` makes progress and marks the relay dead when nothing is left (`crates/kiri-init/src/linux/relay.rs:148`):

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

The framed port exists because Virtualization.framework sometimes drops a guest's vsock half-close that follows data too closely, and the Mac then waits for an end that never comes. A framed relay sends the container's bytes as `u32 len | bytes` frames; an empty frame is the end (`crates/kiri-init/src/linux/relay.rs:16`). `read_frame_into` reserves four bytes before the payload, reads the payload, then writes its length into those four; the length precedes the bytes (`crates/kiri-init/src/linux/relay.rs:112`). The plain relay uses `shutdown(SHUT_WR)` after the last byte (`crates/kiri-init/src/linux/relay.rs:262`).

UDP has no half-close. Datagrams travel as `u16 len | bytes`; a full socket buffer drops them (`crates/kiri-init/src/linux/relay.rs:272`). There is no idle timer: the host closes an idle stream (`crates/kiri-init/src/linux/relay.rs:290`).

## Resource reporting

`StatsRequest` reads `/proc/meminfo` and returns one `Stats` message with the memory totals, the agent's resident memory, memory used by the guest or by the containers on a Linux host, stall time, out-of-memory kills, and balloon and committed values when the kernel reports them (`crates/kiri-init/src/linux/agent.rs:482`). `held_kib` uses the root control group when the process is PID 1, so the value includes the agent; on a Linux host it sums the containers' control group and the agent's own resident memory (`crates/kiri-init/src/linux/agent.rs:1207`).

Memory pressure is a kernel notification. The loop opens `/proc/pressure/memory`, the pressure stall information (PSI) interface, and writes a trigger: a stall of 50 milliseconds within any 500-millisecond window, written as `some 50000 500000` (`crates/kiri-init/src/linux/agent.rs:1012`).

When the file reports a priority event, the agent sends at most ten `MemoryPressure` messages a second, each with `MemAvailable` and the stall value; a 100-millisecond gate limits them (`crates/kiri-init/src/linux/agent.rs:323`).

Swap is a data-disk file. The host names its size in mebibytes on the kernel command line as `kiri.swap=<MiB>`; the last wins (`crates/kiri-init/src/linux/swap.rs:28`). The file `/var/lib/kiri/swapfile` is root-owned, mode `0600`, because swapped pages are any container's memory (`crates/kiri-init/src/linux/swap.rs:17`). It must hold at least ten pages; a size that does not fit `off_t` is an error, and one beyond free space fails in `fallocate` (`crates/kiri-init/src/linux/swap.rs:75`).

The agent creates the file `0600`, calls `fallocate`, writes the version 1 header that `mkswap` writes, then syncs (`crates/kiri-init/src/linux/swap.rs:100`); it is not sparse, because the kernel refuses holes. A file with the requested size, mode and header is kept (`crates/kiri-init/src/linux/swap.rs:68`); zero removes it. `swapon` uses discard, returning freed space to the Mac's sparse image (`crates/kiri-init/src/linux/swap.rs:21`). The agent then enables zswap's shrinker: zswap compresses swapped pages in memory and the shrinker writes cold pages to the file; without it the file stays unused and a container over its limit is killed (`crates/kiri-init/src/linux/swap.rs:55`).

`TrimDisk` calls `trim::trim(DATA)`, which returns the bytes it freed, and replies with them, the bytes in use and the capacity (`crates/kiri-init/src/linux/agent.rs:878`, `crates/kiri-init/src/linux/trim.rs:64`). `usage.rs` counts allocated 512-byte blocks, counts each hard-linked file once, and does not descend into a different filesystem (`crates/kiri-init/src/linux/usage.rs:146`).

## Clocks, roots, file events, syscalls and host options

**Clock and time zone.** `SetTime` carries the host's Unix time in nanoseconds. The VM ignores a difference of 250 milliseconds or less, slews up to one second with `adjtimex`, and steps larger jumps (`crates/kiri-init/src/linux/agent.rs:713`, `crates/kiri-init/src/linux/agent.rs:1240`). On the Windows Subsystem for Linux (WSL) 2, Kiri detects the environment from `/proc/sys/kernel/osrelease` or the `WSLInterop` binary-format entry (`crates/kiri-init/src/linux/sys.rs:398`); WSL 2 is already a VM, so the agent runs there as a host process. `localtime::ensure_localtime` repairs a missing or empty `/etc/localtime` (`crates/kiri-init/src/linux/localtime.rs:203`).

**Roots.** `roots.rs` keeps one overlay mount per container, shared by the container, `docker cp` and export. Two overlay mounts of one writable layer are undefined behavior, so only the agent mounts roots and a copy child asks over a socket pair (`crates/kiri-init/src/linux/roots.rs:1`). The first user mounts; the last unmounts and deletes the container directory if it was removed (`crates/kiri-init/src/linux/roots.rs:113`, `crates/kiri-init/src/linux/roots.rs:148`).

**File change events.** virtiofs does not report Mac file changes. The daemon sends `OP<TAB>PATH` lines; the agent writes them to `/proc/kiri-fsnotify`, a file in Kiri's patched kernel, and the kernel raises inotify events, the Linux file-change notifications. Kiri calls this forwarding fsnotify (`crates/kiri-init/src/linux/fsnotify.rs:1`).

**System call helpers.** `sys.rs` holds every unsafe call the guest uses, including mounts, `clone3`, `setns` and `close_range` (`crates/kiri-init/src/linux/sys.rs:1`). `clone3` falls back to `clone` when the kernel lacks it (`crates/kiri-init/src/linux/sys.rs:566`).

**Host options.** `Run` and `Exec` carry `HostConfig` lines. `hostopts::parse` accepts limits, sysctls, devices, groups, masked and read-only paths, and `--cgroupns host` (`crates/kiri-init/src/linux/hostopts.rs:78`); each sysctl is limited to its namespace (`crates/kiri-init/src/linux/hostopts.rs:98`). PID 1 sets the inherited limits once (`crates/kiri-init/src/linux/mod.rs:149`).

## Shutdown and the orphan rule

The module comment states the rule (`crates/kiri-init/src/main.rs:1`):

> It mounts the kernel filesystems, dials the host over vsock, reports how long boot took, then serves requests until told to power off. If the host goes away the VM powers itself off, so a crashed host never leaves an orphan VM holding memory.

In the VM, `Shutdown` waits for any child still filling a new volume, then sends `SIGKILL` to the rest; on a Linux host the agent kills and tears down what the daemon left (`crates/kiri-init/src/linux/agent.rs:465`).

If the host never sends `Shutdown`, end of stream means it went away. The VM returns `Ok(())`, skips the sweep, and `main` calls `power_off` (`crates/kiri-init/src/linux/agent.rs:450`, `crates/kiri-init/src/linux/mod.rs:53`). On a Linux host it means the daemon died, so the agent stops every container first (`crates/kiri-init/src/linux/agent.rs:452`). The Linux-host sweep is `run`'s `container::sweep` call after the loop, which stops containers left by an earlier agent (`crates/kiri-init/src/linux/mod.rs:137`). Kiri has no live restore: a container never outlives its daemon.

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

This removes steps: no message to a second service, no runtime to load, no shim copying input and output, no state file or lock between daemons. The namespaces come from the same `clone3`; `CLONE_INTO_CGROUP` joins a control group and `CLONE_NEWCGROUP` makes its namespace. Output pipes are polled by the loop that owns the host connection. One process boundary remains: the container.

The agent stays single-threaded: a `clone3` child copies only the calling thread, so another thread's lock would stay taken. Disk measurement runs in a child; DHCP and DNS are `poll` state machines (`crates/kiri-init/src/linux/usage.rs:5`, `crates/kiri-init/src/linux/net.rs:884`).

## Source map

All paths are under `crates/kiri-init/src/`.

| File | Role |
|---|---|
| `main.rs` | Entry point and the orphan rule |
| `linux/mod.rs` | Boot, data disk, host dial, power off |
| `linux/agent.rs` | The `poll` loop and message dispatcher |
| `linux/pid1.rs` | Optional container `--init` |
| `linux/dns.rs` | Embedded DNS server and forwarding |
| `linux/net.rs` | Uplink, DHCP client, NAT install |
| `linux/netlink.rs` | Route netlink and nf_tables messages |
| `linux/firewall.rs` | Host firewall cooperation |
| `linux/relay.rs` | TCP, UDP and framed port relay |
| `linux/usage.rs` | Disk usage measurement in a child |
| `linux/swap.rs` | Swap file creation and resize |
| `linux/localtime.rs` | Time zone repair |
| `linux/roots.rs` | Shared overlay mounts |
| `linux/fsnotify.rs` | Host file events as inotify |
| `linux/sys.rs` | System call wrappers |
| `linux/hostopts.rs` | HostConfig options |

## What to read next

- [Guest wire protocol](06-guest-wire-protocol.md): the frames and message types that the dispatcher decodes.
- [Container start](09-container-start.md): the `clone3` path, namespaces, `pivot_root` and the first exec.
