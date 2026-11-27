---
title: Networking and Local Domains
---

# Networking and Local Domains

The daemon owns the host side of every connection. The guest kernel forwards packets, and the daemon listens, relays or proxies only where it must. A published port is a host listener that the guest kernel forwards to a container. A local domain is a daemon router that reads the Hypertext Transfer Protocol (HTTP) `Host` header and opens a relay into the guest. This document follows each path from the host edge to the container.

## 1. The thesis: the host owns the edge, the guest kernel forwards

The daemon is Kiri's long-running process. It serves the Docker Engine Application Programming Interface (API) on a Unix socket and owns host networking. On macOS it starts one Linux Virtual Machine (VM). Inside that VM the guest agent runs as process 1, starts containers, and writes the kernel's packet-filter rules. On a Linux host there is no VM: the daemon and the containers share one kernel. In the Windows Subsystem for Linux (WSL) the daemon runs inside the WSL distribution, and a Windows program, `kiri-win`, carries the Windows Docker client's traffic to it.

A container gets an interface on a Linux bridge, a virtual switch in the kernel. On macOS the VM also has a Network Address Translation (NAT) interface that leads to the Mac. A published port therefore runs: Mac socket, VM NAT address, kernel destination forwarding, bridge, container.

Three verbs matter. To forward is to move a packet by kernel rules, with no user process in the path. To relay is to copy bytes in a user process between two sockets. To proxy is to understand a protocol, as the domain router reads the `Host` header. The daemon prefers forwarding, relays only when the kernel cannot, and proxies only for local domains. The destination-rewrite form of NAT is Destination Network Address Translation (DNAT). A virtual socket, or vsock, is a host-to-guest socket that does not use the network stack. A half-close is one side ending its sending direction while it still reads; Transmission Control Protocol (TCP) supports it, and some transports lose it.

```mermaid
flowchart TD
    A[Host client] --> B[Daemon listener or router]
    B --> C[macOS VM or Linux host]
    C -->|macOS| D[VM NAT interface]
    D --> E[Guest kernel DNAT]
    E --> F[Linux bridge]
    F --> G[Container]
    C -->|Linux host| H[Host kernel DNAT]
    H --> F
    B -->|loopback on Linux| I[splice relay]
    I --> F
    J[Guest agent] -.->|writes the rules| E
```

## 2. The network model

A network is a record with an address plan: a subnet, a gateway, and a range of usable addresses. The notation `172.17.0.0/16` is Classless Inter-Domain Routing (CIDR) form: the address, then the prefix length, the number of leading bits the subnet fixes. The two families are Internet Protocol version 4 (IPv4) and Internet Protocol version 6 (IPv6). `Network` holds the plan; the bridge appears only when the first container joins (`crates/kiri/src/daemon/network.rs:26`):

```rust
pub struct Network {
    pub id: String,
    pub name: String,
    /// `bridge`, `host` or `null`.
    pub driver: String,
    /// The bridge device in the guest (empty for host and none).
    pub bridge: String,
    pub subnet: [u8; 4],
    pub prefix: u8,
    pub gateway: [u8; 4],
    pub created_ns: u64,
    #[serde(default)]
    pub labels: serde_json::Value,
    #[serde(default)]
    pub internal: bool,
    /// The subnet came from `IPAM.Config`: only then may a container ask
    /// for an address of its own, as with Docker.
    #[serde(default)]
    pub user_subnet: bool,
    /// `--ip-range`: automatic addresses come from here only.
    #[serde(default)]
    pub ip_range: Option<([u8; 4], u8)>,
    /// `--aux-address name=ip`: never handed out.
    #[serde(default)]
    pub aux: BTreeMap<String, [u8; 4]>,
    /// `--opt` and `--ipam-opt`, kept for inspect.
    #[serde(default)]
    pub options: serde_json::Value,
    #[serde(default)]
    pub ipam_options: serde_json::Value,
    #[serde(default)]
    pub attachable: bool,
    #[serde(default)]
    pub no_ipv4: bool,
    #[serde(default)]
    pub v6: Option<V6>,
    #[serde(skip)]
    used: BTreeSet<u32>,
}
```

The driver modes differ. `bridge` gives a container an interface on a virtual switch; `host` shares the host's network; `null` gives none. Three networks always exist: `bridge` on device `kiri0` at `172.17.0.0/16`, `host` with no bridge, and `none` with driver `null` (`crates/kiri/src/daemon/network.rs:653`). User-created networks must use the bridge driver; `host` and `none` are built-in and cannot be created (`crates/kiri/src/daemon/api.rs:3675`). User networks get devices `kiri1`, `kiri2`, and so on (`crates/kiri/src/daemon/network.rs:779`). The `Networks` type owns the list, the save path (a JavaScript Object Notation (JSON) file, `networks.json`), and the Unique Local Address (ULA) prefix for IPv6.

The Docker Engine API routes map onto these methods:

| HTTP request | Method | Source |
|---|---|---|
| `GET /networks` | list with filters | `crates/kiri/src/daemon/api.rs:301` |
| `POST /networks/create` | `Networks::create` | `crates/kiri/src/daemon/api.rs:302` |
| `POST /networks/prune` | remove unused networks | `crates/kiri/src/daemon/api.rs:303` |
| `GET /networks/{id}` | inspect with attached containers | `crates/kiri/src/daemon/api.rs:403` |
| `DELETE /networks/{id}` | `Networks::remove` | `crates/kiri/src/daemon/api.rs:404` |
| `POST /networks/{id}/connect` | attach a container; `Engine::connect` | `crates/kiri/src/daemon/ops.rs:59` |
| `POST /networks/{id}/disconnect` | detach a container; `Engine::disconnect` | `crates/kiri/src/daemon/ops.rs:60` |

Lookup accepts a name or an id prefix of at least six characters; `default` and empty mean `bridge` (`crates/kiri/src/daemon/network.rs:708`). A built-in network, or one with attached containers, cannot be removed (`crates/kiri/src/daemon/network.rs:806`). Connect accepts only bridge networks and checks a requested address first (`crates/kiri/src/daemon/engine.rs:5208`).

Kiri refuses `com.docker.network.bridge.name`, because its nftables rules, the Linux packet-filter rules the agent writes, recognise bridges by the `kiri` prefix, and another name would not match (`crates/kiri/src/daemon/network.rs:372`).

| Flag | Kiri support | Source |
|---|---|---|
| `--driver bridge` | User-created networks: only bridge is accepted | `crates/kiri/src/daemon/api.rs:3675` |
| `--subnet` IPv4 | Prefix from `/8` to `/30` | `crates/kiri/src/daemon/network.rs:571` |
| `--subnet` IPv6 | Prefix from `/1` to `/126` | `crates/kiri/src/daemon/network.rs:501` |
| `--gateway` | Must be inside the subnet | `crates/kiri/src/daemon/network.rs:592` |
| `--ip-range` | Must sit inside the subnet | `crates/kiri/src/daemon/network.rs:575` |
| `--aux-address` | Inside the subnet, never handed out | `crates/kiri/src/daemon/network.rs:597` |
| `--ipv6` | Adds an IPv6 subnet, user given or from the pool | `crates/kiri/src/daemon/network.rs:751` |
| `--ipv4=false` | IPv6-only network | `crates/kiri/src/daemon/network.rs:727` |
| `--internal` | Stored and passed to the guest | `crates/kiri/src/daemon/engine.rs:4211` |
| `--attachable` | Stored for inspect | `crates/kiri/src/daemon/network.rs:796` |
| `--label` | Stored and filterable | `crates/kiri/src/daemon/api.rs:3642` |
| `--opt` | Stored, bridge name refused | `crates/kiri/src/daemon/network.rs:376` |
| `--ipam-opt` | Stored for inspect | `crates/kiri/src/daemon/network.rs:795` |
| `--ip` (container) | Needs a user-defined subnet | `crates/kiri/src/daemon/network.rs:235` |
| `--ip6` (container) | Needs an IPv6 network | `crates/kiri/src/daemon/network.rs:255` |
| `--mac-address` | Sent as the Media Access Control (MAC) address option | `crates/kiri/src/daemon/engine.rs:6358` |

## 3. Address management without collisions

An address has a subnet prefix, fixed by the network, and a host part, the variable part. The allocator hands out one host part at a time and records it in a sorted set, a Rust `BTreeSet`, so a second request cannot take it. It skips the network address, the all-zero host part; the broadcast address, the all-ones host part; the gateway; every auxiliary address; and an `avoid` list of fixed addresses that other containers will ask for (`crates/kiri/src/daemon/network.rs:205`):

```rust
fn allocate_avoiding(&mut self, avoid: &[[u8; 4]]) -> Option<[u8; 4]> {
    let base = u32::from_be_bytes(self.subnet) as u64;
    let size = 1u64 << (32 - self.prefix.min(32) as u32);
    let max_host = size.saturating_sub(2).min((u32::MAX as u64).saturating_sub(base));
    let (first, last) = match self.ip_range {
        Some((r, p)) => {
            let start = (u32::from_be_bytes(r).wrapping_sub(base as u32)) as u64;
            (start.max(1), (start + (1u64 << (32 - p.min(32) as u32)) - 1).min(max_host))
        }
        None => (1, max_host),
    };
    let host = (first..=last).find(|h| {
        let Ok(ip) = u32::try_from(base + h).map(|a| a.to_be_bytes()) else { return false };
        !self.used.contains(&(*h as u32)) && !self.reserved(ip) && !avoid.contains(&ip)
    })?;
    let host = u32::try_from(host).ok()?;
    self.used.insert(host);
    u32::try_from(base + host as u64).ok().map(|a| a.to_be_bytes())
}
```

`size` is the number of addresses; `max_host` stops two short, for network and broadcast, clamped against overflow. `first` and `last` come from `--ip-range`, else `1` through `max_host`. The arithmetic is 64-bit because a saved file may hold a prefix past `/32`, and a bad value must not panic a shift (`crates/kiri/src/daemon/network.rs:206`).

A container may ask for a fixed address only on a non-built-in network from `IPAM.Config`, the Internet Protocol Address Management settings; otherwise the daemon returns Docker's user-configured-subnet error (`crates/kiri/src/daemon/network.rs:243`). Docker 29 also accepts a fixed `--ip6` on an automatic IPv6 subnet (`crates/kiri/src/daemon/network.rs:265`).

Automatic subnets come from a fixed pool: the default bridge may use `172.17.0.0/16`; other networks start at `172.18.0.0/16` through `172.31.0.0/16`, then `10.89.N.0/24` (`crates/kiri/src/daemon/network.rs:882`):

```rust
fn free_subnet_with(taken: &[([u8; 4], u8)], default_bridge: bool, host: &[HostNet]) -> Option<([u8; 4], u8)> {
    let first = if default_bridge { 17 } else { 18 };
    (first..=31u8)
        .map(|b| ([172, b, 0, 0], 16u8))
        .chain((0..=255u8).map(|c| ([10, 89, c, 0], 24u8)))
        .find(|(s, p)| !taken.iter().any(|t| overlaps(*t, (*s, *p))) && !host.iter().any(|h| h.overlaps(*s, *p)))
}
```

`overlaps(a, b)` is `in_subnet(a.0, b.0, b.1) || in_subnet(b.0, a.0, a.1)`: true when either subnet contains the other's base address (`crates/kiri/src/daemon/network.rs:450`). A `HostNet` is one network already on the host: `net: u32`, `mask: u32`, `addr: [u8; 4]`, `dev: String`, and `saved: bool` for one Docker will restore (`crates/kiri/src/daemon/network.rs:893`). On a Linux host, `host_networks` reads `/proc/net/route`, the interface addresses, and Docker's saved bridge store. A new subnet keeps clear of all three (`crates/kiri/src/daemon/network.rs:996`).

`used` is `#[serde(skip)]` and is not saved. It starts empty, and every address is recorded as a container starts; the daemon's containers do not outlive it, because the Linux unit uses `KillMode=mixed` and the macOS VM dies with the daemon. Fixed addresses of stopped containers are collected by `wanted_addresses` and passed as `avoid`, so a restart cannot hand one out to an automatic request.

IPv6 networks get a ULA. `ula_prefix` hashes the daemon's state directory with SHA-256 and takes `[0xfd, h[0], h[1], h[2], h[3], h[4]]`, six bytes under `fd00::/8`, one `/48` per engine (`crates/kiri/src/daemon/network.rs:311`). `free_subnet6` hashes the network name, uses the first two bytes as a 16-bit subnet id, and builds a `/64` as the `/48` plus that id in bytes 6..8. It tries ids `start.wrapping_add(i)` for `i` in `0..=u16::MAX` until one overlaps neither a used network nor a host IPv6 route; if none is free, creation fails (`crates/kiri/src/daemon/network.rs:320`). The exact addresses depend on the state-directory path, so they are stable for one engine and differ across machines.

```mermaid
flowchart TD
    A[POST network create] --> B[Subnet given]
    B -->|yes| C[Check overlap with every used subnet]
    B -->|no| D[Take first free subnet from the pool]
    C --> E[Use the given gateway or subnet address plus one]
    D --> E
    E --> F[Pick bridge name kiriN]
    F --> G[Save networks json]
```

`--mac-address` fits the same plan. A MAC address is the layer-2 hardware address of an interface. `parse_mac` accepts exactly six colon-separated octets (`crates/kiri/src/daemon/network.rs:459`), and the value travels as a `mac=` line in the start message.

## 4. Container DNS

Kiri answers `*.kiri.local` on host loopback. It also gives containers a resolver, but the address differs by network, and the shared `/etc/resolv.conf` in section 10 is a separate file.

The host server binds `127.0.0.1:53535`, needs no root, and answers from a 512-byte buffer, the classic Domain Name System (DNS) limit over User Datagram Protocol (UDP) (`crates/kiri/src/daemon/dns.rs:23`):

```rust
pub const PORT: u16 = 53535;
pub const RESOLVER: &str = "/etc/resolver/kiri.local";
pub const SUFFIX: &str = "kiri.local";

pub fn start() -> io::Result<()> {
    let sock = UdpSocket::bind(("127.0.0.1", PORT))?;
    std::thread::Builder::new().name("kiri-dns".into()).spawn(move || {
        let mut buf = [0u8; 512];
        loop {
            let Ok((n, from)) = sock.recv_from(&mut buf) else { continue };
            if let Some(reply) = answer(&buf[..n]) {
                let _ = sock.send_to(&reply, from);
            }
        }
    })?;
    Ok(())
}
```

`answer` gives an A record, the IPv4 record, with `127.0.0.1` and a Time To Live (TTL) of 60 seconds; an AAAA record is the IPv6 counterpart. For another type under `kiri.local` it returns an empty success, so an AAAA lookup uses the A record. For any other name it returns REFUSED, the code for a server that will not answer (`crates/kiri/src/daemon/dns.rs:44`). macOS sends lookups here because `kiri setup` writes `/etc/resolver/kiri.local` with `nameserver 127.0.0.1` and `port 53535` (`crates/kiri/src/setup.rs:257`); a file in `/etc/resolver` scopes a suffix to one server.

Inside the VM, the agent serves the resolver. On a user-defined network, the container's `/etc/resolv.conf` names `127.0.0.11`, Docker's embedded DNS, and the agent listens there inside the container's network namespace. On the default bridge in the VM, it names the bridge gateway, such as `172.17.0.1`, where the agent also listens. If neither listener can be made, the resolver falls back to the VM's upstream servers (`crates/kiri-init/src/linux/container.rs:1694`). Section 10's `nameserver 198.19.248.254` is the shared file for bind mounts, not the live resolver.

The agent relays only what its own upstreams fail to answer. Its timer waits one second before trying the next `--dns` server, then hands the query to the daemon's `DNS_RELAY_PORT` 1037 (`crates/kiri-proto/src/lib.rs:273`); a query a container's own server left unanswered waits four seconds before the next server (`crates/kiri-init/src/linux/dns.rs:64`). A connect fails after 250 milliseconds and marks the relay down for five seconds (`crates/kiri-init/src/linux/dns.rs:56`). The daemon reads `u16 len | query`, checks that it is one standard query, and asks the Mac's resolvers: the `/etc/resolver/<domain>` file with the longest match, else `/etc/resolv.conf` (`crates/kiri/src/daemon/dns.rs:290`). Up to 256 relays run at once; each resolver gets 1,500 milliseconds, and all share 3,500 (`crates/kiri/src/daemon/dns.rs:85`). A reply counts only when its two-byte transaction id matches; the agent also checks the question before it forwards the reply. A truncated UDP reply (`TC=1`) is retried over TCP; if none answers, the daemon sends SERVFAIL, the temporary-failure code (`crates/kiri/src/daemon/dns.rs:193`).

A guard prevents a loop. If a container publishes host port 53, then `127.0.0.1:53` on the Mac points back into that container. The relay drops loopback port-53 servers while that binding exists and warns once (`crates/kiri/src/daemon/dns.rs:323`). The workspace uses Rust edition 2024, which the `if let ... && ...` let chains below need:

```rust
if skip_loopback_53 {
    let before = servers.len();
    servers.retain(|s| !(s.port() == 53 && s.ip().to_canonical().is_loopback()));
    if servers.len() < before
        && let Some(said) = warn_once
        && !said.swap(true, Ordering::Relaxed)
    {
        crate::diag::warn!(
            "skipping Mac loopback DNS (127.0.0.1:53 / [::1]:53) while a container publishes host port 53 to prevent a DNS relay loop; pass an explicit --dns (or DoH/DoT) on the DNS container"
        );
    }
}
```

The warning mentions `DoH` and `DoT`: DNS over HTTPS (HTTP Secure) and DNS over TLS (Transport Layer Security). These do not use port 53.

Container names follow Docker's rules. On a user-defined network, the first network registers the container name, then its aliases, then its hostname (`crates/kiri/src/daemon/engine.rs:4230`). "Registers" means the guest resolver is told the names and the address. An additional network registers the name, the short id, then that network's aliases (`crates/kiri/src/daemon/engine.rs:5684`). The default bridge has no embedded resolver and registers nothing (`crates/kiri/src/daemon/engine.rs:4233`).

A rename must reach the guest, or the old name keeps answering. `Engine::rename` computes one name set per attached user network and sends a `DnsRename` for each (`crates/kiri/src/daemon/engine.rs:5644`). The message carries at most 256 lowercased names, deduplicated, with the container name first (`crates/kiri/src/daemon/engine.rs:1629`):

```rust
fn rename_names(names: Vec<String>) -> Vec<String> {
    let mut seen = std::collections::HashSet::new();
    names.into_iter().filter(|n| !n.is_empty() && seen.insert(n.to_ascii_lowercase())).take(kiri_proto::MAX_DNS_NAMES).collect()
}
```

`--dns` becomes `nameserver=`, but the embedded resolver asks only the first three IPv4 and first three IPv6 servers, as Docker does (`crates/kiri/src/daemon/engine.rs:6361`). `--dns-search` becomes `search=`, `--dns-option` becomes `option=`, and `--domainname` becomes `domainname=` (`crates/kiri/src/daemon/engine.rs:6380`).

## 5. Published ports

A published port is one host listener per binding. `-p` arrives as `HostConfig.PortBindings`. `-P` (`PublishAllPorts`) adds every port the image declares with an EXPOSE line or `--expose` adds, each on a free host port (`crates/kiri/src/daemon/api.rs:1621`). EXPOSE is metadata until something publishes it. A `Binding` holds the container port, protocol, host address and host port; a host port of 0 asks for any free port (`crates/kiri/src/daemon/ports.rs:245`).

The vsock ports are fixed constants (`crates/kiri/src/daemon/ports.rs:32`):

```rust
/// The guest agent's vsock port for forwarded connections.
const RELAY_PORT: u32 = 1025;
/// …and for forwarded UDP, one stream per client address.
const UDP_RELAY_PORT: u32 = 1029;
/// Forwarded connections whose replies come back framed, so their end is
/// a frame and not the stream's half-close, which Virtualization.framework
/// sometimes drops; agents before it have only `RELAY_PORT`.
const RELAY_FRAMED_PORT: u32 = 1030;
```

A port requested on loopback stays localhost-only. On macOS an unprivileged process cannot bind `127.0.0.1:<port>` below 1024, but it can bind the wildcard address; this XNU rule refuses the specific address but allows the wildcard. The daemon therefore binds the wildcard for a low loopback request and sets a filter that accepts only loopback peers, so the port stays localhost-only (`crates/kiri/src/daemon/ports.rs:856`). A port requested on the wildcard, low or high, binds `0.0.0.0` and `[::]` and is reachable from the local network, subject to the host firewall; a high port requested on `127.0.0.1` is loopback-only by the bind.

UDP has no connection, so the daemon keeps one session and one vsock stream per client address. It writes the target as a six-byte header, four bytes of IPv4 address then two bytes of port, both in network byte order (big-endian), and frames each datagram as `u16 len | bytes` in both directions. A quiet session closes after 60 seconds, or 10 for port 53 (`crates/kiri/src/daemon/ports.rs:41`).

On macOS there are two TCP paths, and the first is preferred. The VM's uplink is its interface on the shared NAT network, `eth0` in the guest. The NAT path asks the guest kernel to forward a guest port to the container. The daemon reserves a port above Linux's ephemeral range, 61000 to 65535, so the guest never picks it itself (`crates/kiri/src/daemon/ports.rs:68`). It sends a `Publish` message and treats the guest address and that port as the target (`crates/kiri/src/daemon/ports.rs:1196`). `vm.uplink()` returns the VM's uplink address and its gateway; `set_vm_subnet` records that subnet so the egress dialer avoids it. `nat_port()` reserves the lowest free guest port from `NAT_PORTS`, and `NatPort` releases it when dropped:

```rust
struct NatPort(u16);

impl Drop for NatPort {
    fn drop(&mut self) {
        NAT_IN_USE.lock().unwrap_or_else(|e| e.into_inner()).remove(&self.0);
    }
}

fn nat_port() -> Option<NatPort> {
    let mut used = NAT_IN_USE.lock().unwrap_or_else(|e| e.into_inner());
    let port = NAT_PORTS.clone().find(|p| !used.contains(p))?;
    used.insert(port);
    Some(NatPort(port))
}

fn publish_nat(vm: &VmLink, id: &str, container_ports: &[u16], target_ip: [u8; 4]) -> io::Result<(Vec<SocketAddr>, Vec<NatPort>)> {
    let (guest_ip, gateway) = vm.uplink()?;
    set_vm_subnet(gateway, VM_UPLINK_PREFIX);
    let mut addrs = Vec::with_capacity(container_ports.len());
    let mut ports = Vec::with_capacity(container_ports.len());
    for &to_port in container_ports {
        let Some(p) = nat_port() else {
            let _ = vm.unpublish(id);
            return Err(io::Error::other("no free guest port"));
        };
        let publish = kiri_proto::Publish { id, udp: false, host_ip: guest_ip, host_port: p.0, to_ip: target_ip, to_port };
        if let Err(e) = vm.publish(publish) {
            let _ = vm.unpublish(id);
            return Err(e);
        }
        addrs.push(SocketAddr::from((guest_ip, p.0)));
        ports.push(p);
    }
    Ok((addrs, ports))
}
```

The daemon learns the target address from the engine: `Engine` calls `port_forward_target`, which returns the container's `ip` for a bridged container, `127.0.0.1` for a host-network container on macOS, and nothing for `none`, then passes the result as `target_ip` to `ports::start` (`crates/kiri/src/daemon/engine.rs:4411`). `id` is the container id, `&str`; `guest_ip` is `[u8; 4]` from `vm.uplink()`.

At accept time the daemon connects to that guest address with a 300-millisecond limit, longer than a local connect and shorter than TCP's one-second retry, so a lost packet does not stall the client. If no route exists, or two connects time out in a row, it marks NAT down for 30 seconds and uses vsock (`crates/kiri/src/daemon/ports.rs:74`). A refusal means the container is not listening, so it still goes over NAT to report it (`crates/kiri/src/daemon/ports.rs:1446`).

The fallback opens a vsock stream, writes the same six-byte target header, then copies both ways. There is no length field, because TCP carries the stream itself; the header is fixed at six bytes. It uses `RELAY_FRAMED_PORT` when the agent has it, because Virtualization.framework sometimes drops a half-close. That relay frames the reply as `u32 len | bytes` and ends it with a zero-length frame (`crates/kiri/src/daemon/ports.rs:1584`).

Aha: the NAT path is preferred because the guest copies nothing. The connection leaves the daemon as an ordinary socket write into the guest NAT network, and the guest kernel forwards it. The vsock path makes the guest agent relay every byte. The module comment states it (`crates/kiri/src/daemon/ports.rs:1`):

```text
//! Published ports, host side: a listener per `-p` binding on the Mac. Each
//! client connection is passed on over the VM's NAT network to a port the
//! guest kernel forwards (DNAT) to the container, so the guest copies
//! nothing; vsock is several times slower in Virtualization.framework. Where
//! that network is unreachable (a VPN that takes over its routes, an older
//! agent), the connection gets its own vsock stream into the VM instead,
//! whose agent connects to the container and relays. No root either way.
```

The connection limits have separate scopes. `MAX_TCP_SESSIONS` 1,024 counts every relayed TCP session in the daemon, across all published ports. `MAX_PEER_SESSIONS` 64 is the cap for one non-loopback peer address. `MAX_REMOTE_SESSIONS` 512 is the cap for all non-loopback peers together. A loopback client is exempt from the peer rules (`crates/kiri/src/daemon/ports.rs:55`). The NAT path's token bucket holds 512 tokens, adds 32 a second, and sends the rest to vsock (`crates/kiri/src/daemon/ports.rs:147`).

When a container publishes a domain router's port, the router stops its listeners and retries every three seconds until the port is free (`crates/kiri/src/daemon/ports.rs:1000`).

## 6. Linux host ports

On a Linux host the daemon shares the kernel with the containers. There is no VM. The daemon still asks for forwarding: for every non-loopback IPv4 binding it sends a `Publish` to the agent, the agent rebuilds `table ip kiri` with a DNAT rule, and the kernel then forwards the packets without the daemon (`crates/kiri/src/daemon/ports.rs:912`). The daemon keeps a socket bound to reserve each such port, so a second bind sees it as taken.

The daemon relays what the kernel leaves alone: loopback, IPv6, and the `127.0.0.1` share of a wildcard binding (`crates/kiri/src/daemon/ports.rs:603`). The relay uses `splice(2)`. Bytes move through a pipe, never into user space, one thread per direction (`crates/kiri/src/daemon/ports.rs:1533`):

```rust
fn splice_all(from: &TcpStream, to: &TcpStream) -> io::Result<()> {
    let mut fds = [0; 2];
    // SAFETY: `fds` has room for the two descriptors pipe2 writes.
    if unsafe { libc::pipe2(fds.as_mut_ptr(), libc::O_CLOEXEC) } != 0 {
        return Err(io::Error::last_os_error());
    }
    // SAFETY: pipe2 succeeded, so both are fresh and ours.
    let (r, w) = unsafe { (OwnedFd::from_raw_fd(fds[0]), OwnedFd::from_raw_fd(fds[1])) };
    let size = match unsafe { libc::fcntl(w.as_raw_fd(), libc::F_SETPIPE_SZ, SPLICE_PIPE) } {
        n if n > 0 => n as usize,
        _ => 64 * 1024,
    };
    let splice = |from: i32, to: i32, len: usize| loop {
        // SAFETY: splice between descriptors we own, no offsets.
        let n = unsafe { libc::splice(from, std::ptr::null_mut(), to, std::ptr::null_mut(), len, libc::SPLICE_F_MOVE) };
        if n >= 0 {
            return Ok(n as usize);
        }
        let e = io::Error::last_os_error();
        if e.kind() != io::ErrorKind::Interrupted {
            return Err(e);
        }
    };
    loop {
        let n = splice(from.as_raw_fd(), w.as_raw_fd(), size)?;
        if n == 0 {
            return Ok(());
        }
        let mut left = n;
        while left > 0 {
            left -= splice(r.as_raw_fd(), to.as_raw_fd(), left)?;
        }
    }
}
```

The gain comes from splitting one stream across two flows and two Central Processing Units (CPUs). Each direction of a TCP connection is independent, so both can run at once. A user-space relay ends the client's connection on the loopback interface and opens a second to the container, so each half runs on its own CPU. With the bridge alone, one CPU carried the whole stream; the module comment records that the port ran at about half of Docker's speed on `127.0.0.1` (`crates/kiri/src/daemon/ports.rs:12`).

If the host firewall blocks kernel forwarding (issue #649), publishing falls back to user-space relay and accepts on the input chain (`crates/kiri/src/daemon/ports.rs:912`).

## 7. Local domains

A container answers at `<name>.kiri.local`, a Compose service at `<service>.<project>.kiri.local`, and a name also works as `<name>.kiri.localhost`. macOS's resolver treats any name under `.localhost` as loopback without asking DNS, so that form needs no setup (`crates/kiri/src/daemon/domains.rs:1`).

The router listens on port 80 for HTTP and 443 for HTTPS. `KIRI_HTTP_PORT`, `KIRI_HTTPS_PORT`, or `~/.kiri/domains.json` can change them (`crates/kiri/src/daemon/domains.rs:229`). `kiri domains` shows the ports and state; `kiri domains set --http N --https N` moves them without a restart; `kiri domains reset` returns to the startup defaults (`crates/kiri/src/domains_cli.rs:11`). On Linux the systemd unit sets no `User=`, so the daemon runs as root and may bind 80 and 443; the WSL start script also runs it as root. On macOS an unprivileged process may bind the wildcard for port 80.

On macOS the socket is on the wildcard address; on Linux and WSL it binds loopback only (`crates/kiri/src/daemon/domains.rs:27`):

```rust
fn router_addrs(port: u16) -> [String; 2] {
    if cfg!(target_os = "macos") {
        [format!("0.0.0.0:{port}"), format!("[::]:{port}")]
    } else {
        [format!("127.0.0.1:{port}"), format!("[::1]:{port}")]
    }
}
```

The peer rule is loopback only, and the code has no exception for the VM. `serve` and `serve_tls` both return early when the peer address is not loopback (`crates/kiri/src/daemon/domains.rs:378`). The Mac's own browser is the client: the resolver answers `127.0.0.1`, so the browser connects on loopback. A container reaches the Mac only through the host-bound relay, and that relay refuses the router's ports, so a container cannot use the router to reach another container (`crates/kiri/src/daemon/ports.rs:1728`). The module comment says the VM reaches the router over its own network, but the accept check serves a peer only when that peer is loopback.

HTTPS is terminated, not tunnelled. `serve_tls` builds a rustls `ServerConnection` and reads the ClientHello name through `Certs::resolve` (`Server Name Indication`, SNI). The resolver picks or mints a leaf for `*.kiri.local` or `*.kiri.localhost`. The ALPN list is `http/1.1` only (`crates/kiri/src/daemon/tls.rs:261`). After the handshake, `route` reads the decrypted request head, writes it unchanged to the container relay, and a poll loop copies decrypted bytes to the container and raw bytes back. Plain HTTP on port 80 does the same without TLS. Neither path parses the body: after the head, both are byte tunnels, so chunked bodies and WebSocket frames pass through. A WebSocket handshake is an `Upgrade` request and a `101` response, both forwarded as bytes, and the tunnel then carries the frames. HTTP/2 is not negotiated; a cleartext h2c request carries `:authority` and no `Host`, so `route` finds no Host and answers 400 or 404.

A `Host` with a port is handled by `parse_host_name`: it lowercases the name, strips one trailing dot, rejects a bad port, and returns the bare name (`crates/kiri/src/daemon/domains.rs:639`). The router then requires exactly one Host header.

A name picks a container in three ways. The `dev.kiri.domain` label names its own domains. It is split on commas, each entry is trimmed, any `.kiri.local` or `.kiri.localhost` suffix is stripped, and the result is compared case-insensitively. There is no other validation, and the label affects only the router, not guest DNS. Without it, `com.docker.compose.service` and `com.docker.compose.project` give `<service>.<project>`. Last, the container name or an id prefix of at least 12 characters matches (`crates/kiri/src/daemon/engine.rs:4826`). There is no ranked precedence: `route` returns the first running container, in the map's iteration order, that matches any criterion.

The router chooses a web port. A `dev.kiri.http.port` label is certain. Otherwise published ports come first: `c.spec.ports` with a proto other than `udp`. Declared ports are next: the image's EXPOSE entries or `--expose`, taken from `c.exposed` keys that end in `/tcp`. Within each group, common web ports come first, in the order `80, 8080, 3000, 8000, 5000, 5173, 4200, 8888, 9000, 8081, 4000, 3001, 15672, 8443`; database and queue ports are last (`crates/kiri/src/daemon/domains.rs:480`). The answer is certain when exactly one port is published. If unsure, the daemon asks the agent for the container's listening ports and caches the answer for ten seconds (`crates/kiri/src/daemon/domains.rs:514`).

`route` reads the request head, the request line and headers up to the blank line, and opens a relay to the container (`crates/kiri/src/daemon/domains.rs:403`):

```rust
let text = String::from_utf8_lossy(&head[..end]);
let mut hosts = text
    .lines()
    .skip(1)
    .filter_map(|l| l.split_once(':').filter(|(k, _)| k.eq_ignore_ascii_case("host")).map(|(_, v)| v.trim().to_owned()));
let host = hosts.next().unwrap_or_default();
if hosts.next().is_some() {
    respond(client, 400, "Bad Request", "")?;
    return Ok(None);
}
let Some(target) = engine.route(&host) else {
    let running = if local_host(&host) {
        let list: String = engine.domains().iter().map(|d| { let d = escape(d); format!("<li><a href=\"{scheme}://{d}\">{d}</a></li>") }).collect();
        format!("<p>Running containers:</p><ul>{}</ul>", if list.is_empty() { "<li>none</li>".to_owned() } else { list })
    } else {
        String::new()
    };
    let body = format!(
        "<!doctype html><meta charset=utf-8><title>Kiri</title><body style=\"font:15px -apple-system,sans-serif;margin:40px\">\
         <h1>No running container for {}</h1>{running}",
        escape(&host),
    );
    respond(client, 404, "Not Found", &body)?;
    return Ok(None);
};
let port = web_port(engine, &target);
match engine.relay_to(target.ip, port) {
    Ok(g) => Ok(Some((head, g))),
    Err(e) => {
        respond(client, 502, "Bad Gateway", &format!("Kiri could not reach the container: {}", escape(&e.to_string())))?;
        Ok(None)
    }
}
```

A 404 page lists running containers only when the Host is one of this machine's names. A page reached through DNS rebinding, where an attacker domain later resolves to `127.0.0.1`, sends its own domain as Host and must not read that list (`crates/kiri/src/daemon/domains.rs:430`).

```mermaid
sequenceDiagram
    participant B as Browser
    participant D as DNS server on loopback
    participant R as Domain router
    participant V as Guest relay
    participant C as Container
    B->>D: Ask for web.kiri.local
    D-->>B: Answer 127.0.0.1
    B->>R: HTTPS with Host header
    R->>R: Pick certificate for the name
    R->>V: Open relay to container address
    V->>C: Connect inside the guest
    C-->>B: Response
```

## 8. TLS for local domains

HTTPS needs a certificate browsers accept, and Transport Layer Security (TLS) hides the rest. Kiri keeps its own Certificate Authority (CA) in `~/.kiri/tls`. The name is `Kiri Local Certificate Authority`, and the permitted subtrees are `kiri.local` and `kiri.localhost`. Every IP address is excluded. Without that, an IP subject alternative name (SAN), an extra name a certificate may carry, would be unconstrained, and a leaked key could vouch for `https://<any IP>` (`crates/kiri/src/daemon/tls.rs:44`). The code uses `rcgen`, a Rust X.509 library; `BasicConstraints::Constrained(0)` sets path length zero, so the CA signs end certificates but not another CA:

```rust
use rcgen::{BasicConstraints, CertificateParams, CidrSubnet, DnType, GeneralSubtree, IsCa, KeyUsagePurpose, NameConstraints};

pub const CA_NAME: &str = "Kiri Local Certificate Authority";
const SUFFIXES: [&str; 2] = ["kiri.local", "kiri.localhost"];

fn ca_params() -> Result<CertificateParams, rcgen::Error> {
    let mut p = CertificateParams::new(Vec::<String>::new())?;
    p.is_ca = IsCa::Ca(BasicConstraints::Constrained(0));
    p.distinguished_name.push(DnType::CommonName, CA_NAME);
    p.distinguished_name.push(DnType::OrganizationName, "Kiri");
    p.name_constraints = Some(NameConstraints {
        permitted_subtrees: SUFFIXES.iter().map(|s| GeneralSubtree::DnsName((*s).to_owned())).collect(),
        excluded_subtrees: vec![
            GeneralSubtree::IpAddress(CidrSubnet::V4([0; 4], [0; 4])),
            GeneralSubtree::IpAddress(CidrSubnet::V6([0; 16], [0; 16])),
        ],
    });
    p.key_usages = vec![KeyUsagePurpose::KeyCertSign, KeyUsagePurpose::CrlSign, KeyUsagePurpose::DigitalSignature];
    p.not_before = rcgen::date_time_ymd(2026, 1, 1);
    p.not_after = rcgen::date_time_ymd(2046, 1, 1);
    Ok(p)
}
```

The window is 2026-01-01 to 2046-01-01. The directory holds `ca.pem`, `ca-key.pem`, and `ca.version`; the version is `"2"`, which added the IP exclusion, and a mismatch discards the pair and makes a new one, which the user trusts once (`crates/kiri/src/daemon/tls.rs:98`). The key is mode 0600 and the directory 0700 (`crates/kiri/src/daemon/tls.rs:79`).

Leaves are made on first use. The TLS stack reads the SNI name, and only names Kiri may vouch for are served (`crates/kiri/src/daemon/tls.rs:159`):

```rust
pub fn ours(host: &str) -> bool {
    let h = host.strip_suffix('.').unwrap_or(host);
    if h.is_empty() || h.len() > 253 {
        return false;
    }
    let h = h.to_ascii_lowercase();
    SUFFIXES.iter().any(|s| h.ends_with(&format!(".{s}")))
        && h.split('.').all(|l| {
            !l.is_empty()
                && l.len() <= 63
                && !l.starts_with('-')
                && !l.ends_with('-')
                && l.bytes().all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'-')
        })
}
```

The apex `kiri.local` itself is rejected, because the check needs a name under a suffix; only subdomains such as `web.kiri.local` are served. A leaf is valid from one day before today to 390 days after today; the source comment says macOS refuses a server certificate valid for more than 825 days, so 390 leaves ample room to renew. It is reissued within 30 days of expiry, and the cache clears at 512 names (`crates/kiri/src/daemon/tls.rs:212`).

The trust step is macOS only. The daemon sets the user trust setting through the Security framework, macOS's trust API, not the `security add-trusted-cert` command, so the password prompt names Kiri; it also adds the certificate to the login keychain (`crates/kiri/src/daemon/tls.rs:321`). `trusted()` compares the certificate's bytes with the trust settings macOS holds for that exact certificate, not its name, because a replaced authority keeps the old name (`crates/kiri/src/daemon/tls.rs:273`).

## 9. `proxy.rs`: outbound proxy settings, not the domain router

`proxy.rs` does not serve local domains. It configures how image pulls, pushes, searches and logins reach the Internet, and optionally passes that proxy into containers. The local-domain path with Host-header handling is in `domains.rs` (section 7), and the two modules are easy to confuse.

`Effective` holds an HTTP proxy Uniform Resource Locator (URL), an HTTPS proxy URL, a no-proxy list, and a flag for a Proxy Auto-Configuration (PAC) file, a script a browser runs to choose a proxy; Kiri records the flag but does not run it (`crates/kiri/src/daemon/proxy.rs:17`). The mode is `system`, `custom`, or `none`, stored in `~/.kiri/proxy.json` (`crates/kiri/src/daemon/proxy.rs:30`). On macOS `system` reads `scutil --proxy`; on Linux it reads the proxy environment variables; in WSL it uses settings `kiri-win` sends (`crates/kiri/src/daemon/proxy.rs:85`).

With "pass to containers" on, a container gets `HTTP_PROXY`, `HTTPS_PROXY`, `NO_PROXY`, and lowercase forms. A proxy on the Mac's loopback becomes `host.docker.internal` from inside; the rewrite covers `://127.0.0.1` and `://localhost`, and an IPv6 loopback URL is left as given (`crates/kiri/src/daemon/proxy.rs:172`):

```rust
pub fn container_env() -> Vec<String> {
    if settings()["containers"] != true {
        return Vec::new();
    }
    let e = effective();
    let inside = |u: &str| u.replace("://127.0.0.1", "://host.docker.internal").replace("://localhost", "://host.docker.internal");
    let mut env = Vec::new();
    for (k, v) in [("HTTP_PROXY", e.http.as_deref()), ("HTTPS_PROXY", e.https.as_deref().or(e.http.as_deref()))] {
        if let Some(v) = v {
            env.push(format!("{k}={}", inside(v)));
            env.push(format!("{}={}", k.to_ascii_lowercase(), inside(v)));
        }
    }
    if !env.is_empty() {
        let mut skip = e.no_proxy.clone();
        skip.extend(["localhost", "127.0.0.1", ".kiri.local", ".kiri.localhost", "host.docker.internal"].map(str::to_owned));
        let skip = skip.join(",");
        env.push(format!("NO_PROXY={skip}"));
        env.push(format!("no_proxy={skip}"));
    }
    env
}
```

The no-proxy list always holds Kiri's own domains, so a request for a container never leaves through a proxy.

## 10. `hostetc.rs`: the Linux `/etc` files

A container's own `/etc/hosts` is written by the guest agent, not by `hostetc.rs`. `write_etc_files` writes the container's `/etc/hosts`, `/etc/resolv.conf` and `/etc/hostname`, including `--add-host` lines and the `host.docker.internal` entry (`crates/kiri-init/src/linux/container.rs:1534`). `hostetc.rs` writes a shared directory of Linux `/etc` files that a bind mount gets when it asks for those paths. `api::mac_source` is used only when a bind mount source is a Mac path: it maps `/etc/hosts` to `/private/etc/hosts` under `/mnt/mac`, so `-v /etc/hosts:/etc/hosts` mounts the Mac's file over the container's (`crates/kiri/src/daemon/api.rs:1808`).

`hostetc.rs` keeps `passwd`, `group`, `resolv.conf`, `os-release`, `machine-id`, `timezone`, and `hostname` in one directory, the store's `etc` folder (`crates/kiri/src/daemon/hostetc.rs:16`). All containers that mount one of these paths share the same file, not a per-container copy. A file is rewritten only when its text would change (`crates/kiri/src/daemon/hostetc.rs:75`). The `machine-id` is made once and kept, because software uses it to recognise the same machine across boots (`crates/kiri/src/daemon/hostetc.rs:62`). The person's `passwd` and `group` lines are recomputed from `Who::current()` on each call, so they survive a restart while the rest of the file stays stable.

`passwd` and `group` hold the standard Linux accounts with Debian's numbers, for example `root` 0, `www-data` 33, and `nobody` 65534, then one line for the person running Kiri. That line makes `--user $(id -u):$(id -g)` with a mounted `/etc/passwd` work; `uid` is the user identifier and `gid` the group identifier (`crates/kiri/src/daemon/hostetc.rs:97`). The generated `resolv.conf` is the bind-mount file, not the live resolver of section 4; it points at the Mac's host address (`crates/kiri/src/daemon/hostetc.rs:127`):

```rust
// The Mac, which answers DNS for every container network.
"resolv.conf" => format!("nameserver {}\n", super::ports::HOST_ADDR),
"os-release" => {
    let v = env!("CARGO_PKG_VERSION");
    format!("NAME=\"Kiri\"\nID=kiri\nID_LIKE=linux\nVERSION_ID=\"{v}\"\nPRETTY_NAME=\"Kiri {v}\"\n")
}
```

`HOST_ADDR` is `198.19.248.254`, the synthetic host address Kiri reserves; containers know it as `host.docker.internal` (`crates/kiri/src/daemon/ports.rs:1678`).

## 11. `binds.rs`: resolving a host path

A bind mount source arrives in the client's spelling, and `binds.rs` makes it a path this daemon can mount. A bind mount is a host folder or file made to appear inside a container. On Windows, through `kiri-win`'s pipe into WSL, a client sends `C:\src:/app`. Testcontainers and CI runners mount the engine socket, the Unix socket on which the daemon serves the Docker API, into a helper container.

`split_for` splits one `-v` spec into source, target and options. A drive letter's colon belongs to the source, so `C:\src:/app:ro` splits after the drive (`crates/kiri/src/daemon/binds.rs:212`). `drive_prefix` returns the length of `C:` or `\\?\C:`, and `has_drive` also requires an absolute target after the colon, so a Windows path is not taken for a volume name:

```rust
pub fn split_for(spec: &str, wsl: Option<&Wsl>, wsl_distro: Option<&str>) -> Result<(String, String, String), Error> {
    let bad = || Error::BadRequest(format!("invalid volume specification: {spec}"));
    let has_drive = (wsl.is_some() || wsl_distro.is_some())
        && spec[drive_prefix(spec)..].split(':').nth(1).is_some_and(|d| d.starts_with('/'));
    let skip = if has_drive { drive_prefix(spec) } else { 0 };
    let Some(i) = spec[skip..].find(':').map(|i| skip + i) else { return Err(bad()) };
    let (src, rest) = (&spec[..i], &spec[i + 1..]);
    let (dst, opts) = match rest.split(':').collect::<Vec<_>>().as_slice() {
        [d] => (*d, ""),
        [d, o] => (*d, *o),
        _ => return Err(bad()),
    };
    let src = match (wsl, wsl_distro) {
        (_, Some(d)) if src.starts_with('/') || looks_windows(src) => distro_source(src, d, wsl)?,
        (Some(w), None) if looks_windows(src) => source(src, w)?,
        _ => src.to_owned(),
    };
    Ok((src, dst.to_owned(), opts.to_owned()))
}
```

`C:\src` becomes `/mnt/c/src`, and `\\wsl$\<distro>\home\me` becomes `/home/me` (`crates/kiri/src/daemon/binds.rs:364`). An integrated distro is a WSL distribution whose files Kiri exposes under `/mnt/wsl/kiri/roots`; its own path becomes `/mnt/wsl/kiri/roots/<distro>/…`, with `..` clamped at the distro root (`crates/kiri/src/daemon/binds.rs:240`). A disk check follows every existing symlink and refuses a target outside the distro (`crates/kiri/src/daemon/binds.rs:70`):

```rust
fn verify_on_disk_confinement(src: &str, distro: &str, distro_root: &Path, target: &Path) -> Result<(), Error> {
    if !distro_root.exists() {
        return Ok(());
    }
    let Ok(canon_root) = std::fs::canonicalize(distro_root) else {
        return Ok(());
    };
    let Ok(rel) = target.strip_prefix(distro_root) else {
        return Err(Error::BadRequest(format!("invalid mount source {src}: escapes WSL distro {distro}")));
    };
    let mut cur = distro_root.to_path_buf();
    for comp in rel.components() {
        cur.push(comp);
        if let Ok(link) = std::fs::read_link(&cur) {
            let link_str = link.to_string_lossy();
            if !cur.exists() && (link.is_absolute() || link_str.split('/').any(|c| c == "..")) {
                return Err(Error::BadRequest(format!("invalid mount source {src}: escapes WSL distro {distro}")));
            }
        }
        if cur.exists() {
            let canon = std::fs::canonicalize(&cur).map_err(Error::Io)?;
            if !canon.starts_with(&canon_root) {
                return Err(Error::BadRequest(format!("invalid mount source {src}: escapes WSL distro {distro}")));
            }
        }
    }
    Ok(())
}
```

A missing source is made mode 0755, even though the systemd unit sets `UMask=0027` and would make it 0750, shutting out the user (`crates/kiri/src/daemon/binds.rs:580`). The engine socket is matched by device and inode, the numbers that identify a file itself whatever path reaches it, so a hard link or a renamed link is still the engine (`crates/kiri/src/daemon/binds.rs:508`). The copy side belongs to [12-storage-and-binds.md](12-storage-and-binds.md).

## 12. Linux bridge mode: `bridge.rs`, `hostrelay.rs`, `hostaccess.rs`

`bridge.rs` is the WSL2 end of `kiri-win.exe`, which carries the Windows Docker client's traffic into WSL. Connections arrive multiplexed on standard input, and the bridge relays each to the daemon's socket, replying on standard output (`crates/kiri/src/bridge.rs:1`). A frame is a kind byte, a 32-bit connection id, a 32-bit length, then data. The kinds are `OPEN`, `DATA`, `EOF`, `CLOSE`, `ACK`, `NOTE`, and `PING` (`crates/kiri/src/bridge.rs:45`). A half-close gets its own frame, because WSL's localhost forwarding drops TCP half-closes.

Flow control is credit-based. Each direction starts with zero unacknowledged bytes and a 4 MiB window. The sender waits while its unacknowledged count is at least 4 MiB, then adds the piece it sends; the receiver acknowledges the bytes it has handed on since its last ack, and the sender subtracts them. An ack is sent every 1 MiB handed on. If a peer sends past its credit, or the daemon stops draining a connection, the receiver's queued count can reach the 8 MiB limit, and it closes the connection (`crates/kiri/src/bridge.rs:565`). A sender out of credit waits on its own thread, so one paused `attach` holds up only itself. If the daemon is not running, the bridge starts it once and every waiting connection shares that start (`crates/kiri/src/bridge.rs:323`).

`hostrelay.rs` lets the engine and containers in WSL reach services on Windows' own loopback, which the WSL network cannot reach (`crates/kiri/src/hostrelay.rs:1`). It opens a listener on the distro's `127.0.0.1` for each Windows proxy port and a catch-all on `192.168.65.254`. That address is what `host.docker.internal`, `host.kiri.internal`, and `host-gateway` resolve to inside WSL while the relay is active, matching Docker Desktop (`crates/kiri/src/hostrelay.rs:56`). For the catch-all the distro kernel rewrites the destination with nftables DNAT on `kiri*` interfaces, and the relay recovers the original with `SO_ORIGINAL_DST`, a socket option that returns the destination before the rewrite (`crates/kiri/src/hostrelay.rs:13`). The WSL side writes those netlink messages by hand, so a distro with neither `ip` nor `nft` works (`crates/kiri/src/hostrelay.rs:659`).

`hostaccess.rs` is onboarding on a Linux host. `kiri host-access <user>` does everything Kiri's desktop window needs root for, once: it makes the `kiri` group, adds the user, starts or restarts the engine, and adds the user to the socket's access list (`crates/kiri/src/hostaccess.rs:1`). It exits 0 when done, and 10 when the system keeps no access lists and the user must sign in again (`crates/kiri/src/hostaccess.rs:29`). For the Windows layout, read [17-windows-wsl.md](17-windows-wsl.md).

## 13. NFS volumes: container files in Finder

`nfs.rs` presents container files in Finder: a read-only Network File System version 3 (NFSv3) server on a Unix socket, one folder per running container, mounted at `~/Kiri` by macOS's own `mount_nfs`, with no administrator rights or kernel extension (`crates/kiri/src/daemon/nfs.rs:1`).

The server uses a socket, not a loopback port. Every account can reach loopback, and a network NFS client names its own user identifier (uid), so a loopback server would accept any claim. On a socket the kernel reports the connecting id, and the server accepts only user 0, the Mac's NFS client as root, and this user (`crates/kiri/src/daemon/nfs.rs:86`). The socket lives at `~/.kiri/files/nfs.sock`, in a folder only this user can open (`crates/kiri/src/daemon/nfs.rs:53`).

The mount options give a read-only view that never shows stale bytes (`crates/kiri/src/daemon/nfs.rs:131`):

```rust
let opts = format!("vers=3,proto=ticotsord,port={socket},mountport={socket},rdonly,nobrowse,nolocks,soft,intr,timeo=10,retrans=2,noac");
let status = std::process::Command::new("/sbin/mount_nfs").args(["-o", &opts, "<>:/"]).arg(&dir).status()?;
```

`ticotsord` selects a local socket transport; `port` and `mountport` hold the socket path, not a number, so `mount_nfs` reaches a server with no port. `rdonly` keeps the export read-only, and every write returns `ROFS`, the read-only-filesystem error (`crates/kiri/src/daemon/nfs.rs:623`). `soft` and `intr` fail instead of hang when the daemon is gone, `timeo=10,retrans=2` bound a retry to about a second, `nolocks` skips locking, `noac` makes every read ask for current attributes, and `nobrowse` keeps Finder from adding an entry.

The server keeps at most 50,000 file handles. Each carries a generation counter; when the table fills, the counter rises, older handles answer `STALE`, the NFS code for an expired handle, and the client looks the path up again (`crates/kiri/src/daemon/nfs.rs:252`). A read is answered in pieces of at most 512 KiB, the most the agent asks for in one request (`crates/kiri/src/daemon/nfs.rs:30`).

Kiri mounts over a missing folder, an empty one, or a mount this engine left behind; a folder with files, a file, a link, or another mount is left alone and the mount fails (`crates/kiri/src/daemon/nfs.rs:111`).

## 14. `vmnet.rs`: the macOS VM network

macOS gives a VM a NAT network through `VZNATNetworkDeviceAttachment`, a Virtualization.framework device that needs no setup: the VM gets an address on a private subnet and reaches the Internet through the Mac. The host side appears as a bridge interface, usually `bridge100`. `vmnet.rs` discovers that bridge and picks the VM's uplink address, its address on the shared network, when the normal VM network is not usable (issue #435).

It reads `com.apple.vmnet.plist` for `Shared_Net_Address` and `Shared_Net_Mask`, matches them against the live `bridge*` interfaces (`crates/kiri/src/daemon/vmnet.rs:47`), reads `/var/db/dhcpd_leases`, and picks an address no lease holds (`crates/kiri/src/daemon/vmnet.rs:144`):

```rust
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

The first branch reuses a lease for Kiri's own MAC; the second scans upward for a free one, and `usable_gateway` rejects zero, loopback and link-local gateways.

Shared NAT has a cost. Turning it on can start macOS `InternetSharing`. The shared network keeps port 53 in `mDNSResponder`, macOS's DNS responder, and its Dynamic Host Configuration Protocol (DHCP) server keeps UDP port 67 in `bootpd`. When `mDNSResponder` already holds port 53, a published port 53 fails, and a router on that port would fail too. The bind error names the fix: `kiri vm set --shared-nat off` and restart, or bind a high port with an `/etc/resolver/<domain>` file that gives `port <N>` (`crates/kiri/src/daemon/ports.rs:809`).

`shared_nat` is true by default. `KIRI_SHARED_NAT` wins over `vm.json`'s `shared_nat`, and the file over the default (`crates/kiri/src/daemon/engine.rs:415`). `kiri vm set --shared-nat off` writes that file and boots without the attachment (`crates/kiri/src/vm_cli.rs:1`). Without shared NAT, published ports use the slower vsock relay.

## 15. Aha: one `Publish` becomes one nftables DNAT rule

Aha: the daemon does not forward the bytes of a normal published port on the guest side; the guest kernel does. The daemon sends one `Publish` message, the agent rebuilds its nftables table, and the kernel rewrites the packets. The daemon's only data-plane work is copying bytes between two sockets that both terminate in the Mac's network stack; the guest side copies nothing.

The `Publish` message carries the id, a UDP flag, the host address, the host port, the target address, and the target port (`crates/kiri-proto/src/lib.rs:1357`):

```rust
Msg::Publish(p) => frame(out, kind::PUBLISH, |o| {
    put_str(o, p.id);
    put_u32(o, u32::from(p.udp));
    put_u32(o, u32::from_be_bytes(p.host_ip));
    put_u32(o, u32::from(p.host_port));
    put_u32(o, u32::from_be_bytes(p.to_ip));
    put_u32(o, u32::from(p.to_port));
}),
```

The agent copies those fields into a `Dnat` (`crates/kiri-init/src/linux/agent.rs:630`):

```rust
let d = super::netlink::Dnat { udp: p.udp, host_ip: p.host_ip, host_port: p.host_port, to_ip: p.to_ip, to_port: p.to_port };
```

The `Dnat` record is what the table builder consumes (`crates/kiri-init/src/linux/netlink.rs:726`):

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Dnat {
    pub udp: bool,
    pub host_ip: [u8; 4],
    pub host_port: u16,
    pub to_ip: [u8; 4],
    pub to_port: u16,
}
```

The table and the rule look like this. The VM form matches the Mac's own source address on the uplink, so another VM or the local network cannot reach the container this way:

```text
table ip kiri {
  chain prerouting { type nat hook prerouting priority -100; }
  chain output     { type nat hook output priority -100; }
  chain postrouting { type nat hook postrouting priority 100; }
}

# one rule in chain prerouting:
iif eth0 ip saddr 192.168.64.1 tcp dport 61000 dnat to 10.5.0.2:80
```

`dnat_rule_from("prerouting", d, Some((uplink_index, gateway)), None)` builds that rule: `meta iif` and payload source address match the uplink and the Mac's gateway, then protocol and destination port match, then `nat dnat` writes the target address and port (`crates/kiri-init/src/linux/netlink.rs:747`). On a Linux host, a wildcard binding's rule instead matches `fib daddr type local` and excludes `127.0.0.0/8`, in `prerouting` and `output`; a binding on one address matches that address (`crates/kiri-init/src/linux/netlink.rs:759`). Either way the kernel rewrites the packet, and the daemon never sees it.

The latency argument follows the copies. On the NAT path the daemon writes once into a socket, the guest kernel forwards, and the container receives. The daemon never touches the payload again, and no guest process sees it. On the vsock path the daemon writes into a virtual socket, a guest thread reads, writes to the container, and the reply makes the same trip. Each direction pays a context switch and a copy, so the kernel path is several times faster.

The fallback exists because the rule can break: a VPN that takes over the VM network's routes, or an older agent, breaks the NAT path. The daemon then marks the network down for 30 seconds and uses the framed vsock relay (`crates/kiri/src/daemon/ports.rs:1437`). Correctness holds; speed does not.

On a Linux host the same idea sits one layer lower. The daemon asks the host agent for DNAT through `vm.publish`, the same call, and the host kernel applies the rule for every non-loopback address (`crates/kiri/src/daemon/ports.rs:912`). So the networking modules stay small: the hard work is the rules and the address plan, and a relay loop runs only for Linux loopback, the domain router, and the vsock fallback.

## Source map

| File | Lines | What it holds |
|---|---|---|
| `crates/kiri/src/daemon/network.rs` | 1–1703 | `Network`, `V6`, `Networks`, address management, pool, ULA, persistence |
| `crates/kiri/src/daemon/ports.rs` | 1–5005 | Host listeners, NAT and vsock paths, splice relay, host-bound relay, session limits |
| `crates/kiri/src/daemon/dns.rs` | 1–532 | Loopback DNS server, guest DNS relay, resolver lookup |
| `crates/kiri/src/daemon/domains.rs` | 1–776 | HTTP and HTTPS routers, Host routing, web-port choice, step-aside |
| `crates/kiri/src/daemon/tls.rs` | 1–550 | Local CA, leaf issuance, macOS trust |
| `crates/kiri/src/daemon/vmnet.rs` | 1–328 | `bridge100` discovery, DHCP leases, uplink choice |
| `crates/kiri/src/daemon/nfs.rs` | 1–1085 | Read-only NFSv3 server, mount and Finder view |
| `crates/kiri/src/daemon/proxy.rs` | 1–238 | Outbound proxy settings and container environment |
| `crates/kiri/src/daemon/hostetc.rs` | 1–193 | Linux `/etc` files kept for bind mounts |
| `crates/kiri/src/daemon/binds.rs` | 1–946 | Bind source resolution, WSL paths, engine socket, source creation |
| `crates/kiri/src/bridge.rs` | 1–1260 | WSL2 bridge frames, flow control, engine start |
| `crates/kiri/src/hostrelay.rs` | 1–1591 | WSL to Windows loopback relay, nftables catch-all |
| `crates/kiri/src/hostaccess.rs` | 1–361 | Root onboarding on a Linux host |
| `crates/kiri-init/src/linux/netlink.rs` | 1–2170 | Guest `table ip kiri`, DNAT rules |
| `crates/kiri-init/src/linux/net.rs` | 1–1752 | Guest publish and uplink |
| `crates/kiri-init/src/linux/container.rs` | 1–4600+ | Container `/etc` files, resolver choice |

## What to read next

- The Engine API behind these routes is in [04-docker-engine-api.md](04-docker-engine-api.md).
- `Publish`, `Run`, `DnsRename` and the DNS relay are framed in [06-guest-wire-protocol.md](06-guest-wire-protocol.md).
- How the agent applies rules and starts containers is in [08-guest-pid1.md](08-guest-pid1.md) and [09-container-start.md](09-container-start.md).
- The copy side of bind mounts and volumes is in [12-storage-and-binds.md](12-storage-and-binds.md).
- The WSL layout and `kiri bridge` are in [17-windows-wsl.md](17-windows-wsl.md).
- Why the local CA and loopback-only router are security boundaries is in [18-security-model.md](18-security-model.md).
- Start from [README.md](README.md) for the full order.
