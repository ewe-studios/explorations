# Internal Tunnel Service: Design Handoff

**Status:** design discussion, no code written
**Date:** 2026-11-28
**Input:** the tunnelto exploration in `src.tunnelto/tunnelto/` and the questions below
**Goal:** decide how to expose local services to a small, known group of users, and what to build if we build anything.

---

## 1. The short version

- Tunnelto is a good reference, not a good starting point for us. Most of its 3,200 lines exist to be self-hosted, multi-instance and protocol-agnostic. We need none of that at first.
- For internal use, an existing tool probably wins: Tailscale for devices, Cloudflare Tunnel with Access for team browsers.
- If a third party must reach a local service (webhook, OAuth callback), we need a public endpoint. Then a small virtual machine with a small relay is the right shape.
- The registry is always ours. DNS maps a name to an address; it cannot map a name to a live client. Cloudflare can host the registry, but it cannot remove it.
- TLS is configuration, not a project. Cloudflare can issue the public certificate, or a proxy can terminate with a Let's Encrypt wildcard.
- The client link does not have to be WebSocket. On our own machine, raw TCP with TLS is simpler and faster. UDP needs a different carrier: a port per tunnel, or QUIC datagrams.
- "Internal only" removes abuse, billing and scale work. It does not remove visitor authentication, revocation, TLS, or the registry.

---

## 2. What tunnelto does, in one page

Tunnelto gives a local web server a public address.

```mermaid
flowchart LR
    B[Browser] -->|HTTPS| E[Edge: TLS ends]
    E -->|TCP 8080| D[Server data listener]
    D -->|peek Host header| R[Client registry]
    R -->|stream frames| W[Control WebSocket]
    W --> C[Client]
    C -->|local TCP| L[localhost:8000]
```

Facts from the source at revision `b9297b8`:

| Part | Fact |
|------|------|
| Size | 24 Rust files, about 3,190 lines, three crates |
| Control | WebSocket `/wormhole`; JSON hello, then binary control packets |
| Stream | 8-byte random stream id; packets `Init`, `Data`, `Refused`, `End`, `Ping` |
| Data | Public TCP; peeks at most 4 KiB; routes by the Host header |
| Multi-instance | Internal DNS lookup plus a TCP proxy to the owning instance |
| Auth in this fork | One static `AUTH_TOKEN`; anonymous clients are rejected |
| TLS | Ends at the Fly.io edge; the server speaks plain TCP |
| Dashboard | Local capture and replay of request and response bytes |

Two limits matter for comparison:

1. It needs an HTTP/1.x request head with a Host header. SSH and other raw TCP protocols are dropped.
2. It has no UDP support.

The full explanation is in `src.tunnelto/tunnelto/markdown/`.

---

## 3. The questions asked, with answers

The exact questions are quoted. The answers are the conclusions from this discussion.

### Q1. "Is it me or does tunnelto seem overly complex?"

It is complex for its goals, not for the problem.

Tunnelto's code exists to be:

- self-hosted on any edge,
- spread over several instances,
- usable without a platform.

Your design removes goals 2 and 3, so most of its code is unnecessary. The parts that remain are the stream protocol, the registry, host routing, TLS, and the client.

### Q2. "I should just link my namecheap domain to be managed by cloudflare, then have a durable object which everyone trying to host a network connects to and also uses its sqlite to register addresses and subdomains ... and from then on anyone can use that to connect to the DO, which just spawns a tcp reverse proxy between the two endpoints ... will not that achieve what tunnelto is doing?"

Yes for HTTP and WebSocket. No for raw TCP.

Corrections:

- A Durable Object cannot accept inbound public TCP. Ingress is a Worker (HTTP or WebSocket). Raw TCP needs Cloudflare Spectrum.
- The Durable Object cannot dial the client, because the client is behind Network Address Translation. The client must hold an outbound WebSocket.
- A single Durable Object for every tunnel serializes registration and traffic. Use one object per name or per shard.

The design works if the scope is HTTP and WebSocket.

### Q3. "what if the Do was just used for registration, then we have it control a container on cloudflare that does all the routing and proxying ... would that reduce DO cost?"

Yes for the Durable Object data path. Not necessarily for the total.

- The object stops relaying bytes and can hibernate. That is a real saving.
- The container bills processor, memory and disk while it runs. It must stay warm to hold the client WebSocket, so idle tunnels cost money.
- Cloudflare containers are reached through a Worker, not a public address. The Worker stays on the request path.
- A container is controlled by a Durable Object, so the object is still in the lifecycle, just not in the byte path.

The container wins when traffic is busy or message-heavy. It loses when tunnels are open but quiet.

### Q4. "the idea is DO and cloudflare container is just one deployment arm, is cheaper so a good default"

As one arm, yes. As the only arm, no.

A good default arm needs a shared contract:

1. Register a name and attach a client.
2. Route a visitor to that client.
3. Report health and drain.
4. Reassign on failure.

If every arm speaks the same client protocol, the Cloudflare arm, a virtual machine arm and a local arm are interchangeable. "Cheaper" then depends on the idle ratio, not on the platform.

### Q5. "Ok, so we we buy a cheap hertzner vps, all these issues go away?"

The Cloudflare issues go away. The tunnel issues remain, and new operational issues appear.

Gone: message billing, container warm cost, Worker limits, cold starts, the HTTP/TCP DNS split.

Remaining: the stream protocol, NAT, the registry, TLS, TCP routing, auth, quotas.

New: a single failure domain, DDoS exposure, patching, backups, abuse handling, scaling limits.

A small Hetzner machine is still the best default arm for a small service.

### Q6. "why websocket, what happened to pure tcp connection proxying, same for udp?"

WebSocket is only the client-to-server leg. The visitor leg and the local leg are already pure TCP.

Tunnelto used WebSocket because its edge accepted HTTP and WebSocket only, not arbitrary TCP ports. On our own machine, we can use raw TCP with TLS and our own framing. QUIC is better if we need many streams and UDP.

UDP cannot go over WebSocket without changing its semantics. Options:

- one UDP port per tunnel, with a session table,
- QUIC datagrams,
- encapsulation over a reliable stream, which is correct only for DNS-like traffic.

### Q7. "Was not cloudflare supposed to handle it since it has manages the domain, then service just has a internal mapping e.g sqlite of registerd routes"

Cloudflare handles DNS, the public edge certificate, and DDoS. It does not handle the name-to-client map.

DNS maps a name to an address. It cannot map a name to the client that connected five minutes ago. The service must read the Host header or the TLS Server Name Indication and look up the owner.

So yes: the service has an internal mapping, for example SQLite. That mapping is the registry, and it exists on every arm.

Cloudflare can host the registry in D1, KV or a Durable Object. The logic, ownership rules and conflict handling remain ours.

### Q8. "Silly certs from Cloudflare, a proxy can terminate tls e.g nginx or self built one"

Correct. TLS termination is a configuration choice, not a project.

| Setup | Public certificate | Origin certificate | Renewal |
|-------|--------------------|--------------------|---------|
| Cloudflare proxied, origin TLS | Cloudflare edge, zone plus one-level wildcard | Cloudflare Origin CA, trusted only through Cloudflare | None for the origin |
| Cloudflare proxied, origin HTTP | Cloudflare edge | None | None |
| DNS only, origin TLS | Origin needs a public certificate | Let's Encrypt wildcard by DNS-01 | Caddy, nginx, certbot |
| Raw TCP with TLS | Origin or local service | Let's Encrypt wildcard | Caddy or certbot |

A wildcard certificate covers one label. `*.tunnel.example.com` covers `foo.tunnel.example.com`, not `a.b.tunnel.example.com`.

For raw TCP names, Cloudflare's proxy cannot help. Those names are DNS-only, or they need Spectrum.

### Q9. "also this will be for us only, so no one else gets to use this"

That removes most of the complexity, and changes the first question: do we need a public endpoint at all?

Three cases:

| Case | Who connects | Best tool |
|------|--------------|-----------|
| Our devices only | Laptops and phones | Tailscale or WireGuard |
| Our team, in a browser | Staff | Cloudflare Tunnel plus Access, or Tailscale |
| A third party | GitHub, Stripe, an OAuth provider | Public endpoint, with a secret path, signature, allowlist or mutual TLS |

Only the third case needs a public tunnel. The first two already have better tools.

Internal-only does not remove visitor authentication. A public name with no visitor check is public.

---

## 4. Assumptions that were corrected

| Assumption | Reality |
|------------|---------|
| A Durable Object can accept public TCP | No. A Worker accepts HTTP and WebSocket. Raw TCP needs Spectrum. |
| A container can be a public listener | No. It is reached through a Worker binding. |
| The Durable Object can dial the client | No. The client is behind NAT and must connect out. |
| DNS can route a name to a client | No. DNS routes a name to an address. The registry routes to a client. |
| Cloudflare can hold the whole route table | It can host the table. It cannot decide ownership or handle races for you. |
| A Cloudflare Origin CA certificate works anywhere | It is trusted only through the Cloudflare proxy. |
| A wildcard certificate covers every depth | It covers one label. |
| Tunnelto is a general TCP tunnel | No. It needs an HTTP head with Host. |
| Tunnelto supports UDP | No. |
| One shared token is enough for several users | No. One token produces one client identity, so users collide in the registry. |

---

## 5. Options, side by side

| Option | Servers | Raw TCP | UDP | Cost | Effort | Best for |
|--------|---------|---------|-----|------|--------|----------|
| Tailscale | None | Yes, inside the tailnet | Yes | Free to low | Hours | Our own devices |
| Cloudflare Tunnel plus Access | None | No, unless Spectrum | No | Free to low | Hours | Team browsers |
| Tunnelto on a virtual machine | One | HTTP-head protocols only | No | Flat | Hours | A ready-made HTTP tunnel |
| frp or rathole on a virtual machine | One | Yes | Partial | Flat | Hours | A small internal relay |
| Custom relay on a virtual machine | One | Yes | With work | Flat | Weeks | Control and learning |
| Cloudflare Durable Object plus container | None | No | No | Per use | Weeks | Bursty HTTP, zero operations |

---

## 6. Recommendation

### 6.1 If only our devices need access

Use Tailscale. No public endpoint, no registry to build, device authentication included.

### 6.2 If our team needs browser access

Use Cloudflare Tunnel with Access. Put every name behind single sign-on. This is the smallest safe system for the "us only" requirement.

### 6.3 If a third party must reach a local service

Build the small relay. This is the only case that justifies it.

```mermaid
flowchart LR
    T[Third party] -->|HTTPS or TCP| P[Public endpoint]
    P -->|Host, SNI or port| G[Registry]
    G -->|framed bytes| C[Client]
    C -->|local TCP or UDP| L[Local service]
```

Use this shape:

1. **One small virtual machine.** No containers, no multi-instance gossip.
2. **Static registry.** A configuration file or one SQLite table: name, client token hash, local target, owner.
3. **One token per client, or mutual TLS.** Revoke by deleting one entry.
4. **Client link:** raw TCP with TLS and length-prefixed frames. Add QUIC if UDP is needed.
5. **Visitor routing:** Host for HTTP, Server Name Indication for TLS passthrough, a fixed port for raw TCP.
6. **TLS:** Caddy with a Let's Encrypt wildcard, or Cloudflare proxy with an Origin CA certificate.
7. **Visitor authentication:** Access, basic authentication, an allowlist, a signature, or mutual TLS. Do not skip it.
8. **Logging and revocation:** one line per connection, with name and client identity.

### 6.4 What not to build

- Public sign-up, accounts, billing, quotas for strangers.
- A dashboard in the first version.
- Multi-region or multi-instance routing.
- A Cloudflare container arm before the single-machine relay works.
- UDP before a concrete need exists.

---

## 7. Minimal custom design, if we build

### 7.1 Components

| Component | Job |
|-----------|-----|
| Client | Connects out, registers a name, multiplexes streams, dials the local service |
| Relay | Accepts clients and visitors, routes by name, copies bytes |
| Registry | Name to client and local target |
| DNS | One wildcard record |
| TLS | One wildcard certificate |
| Auth | Client token or mutual TLS; visitor policy |

### 7.2 Client wire format

A suggestion, not a requirement:

```text
frame: type u8 | stream u32 | length u32 | payload
types: HELLO, REGISTER, OPEN, DATA, END, REFUSED, PING, PONG
```

- One TLS TCP connection per client, or one QUIC connection.
- Bounded queues in both directions. Backpressure by pausing reads.
- Keepalive every 30 seconds. Reconnect with a new registration.
- Streams are lost on disconnect, as with any tunnel.

WebSocket is optional. Use it only if the client must cross an HTTP-only network.

### 7.3 Registry

Minimum fields:

| Field | Meaning |
|-------|---------|
| name | The first DNS label |
| client_id | The owning client |
| token_hash | The credential hash |
| target | Local host and port |
| created_at, last_seen | Lifecycle |
| enabled | Revocation switch |

Rules:

- A name has one owner.
- A duplicate registration is refused, or replaces only with the same credential.
- A dropped client frees the name after a short grace period.
- A stale entry is removed by last-seen age.

### 7.4 Routing

| Visitor traffic | Key |
|-----------------|-----|
| HTTP, WebSocket | Host header |
| HTTPS passthrough | TLS Server Name Indication |
| Other TLS | Server Name Indication or a port |
| Raw TCP | Port per tunnel, or a protocol handshake |
| UDP | Port per tunnel, with a session table |

### 7.5 Security checklist

- TLS on every leg, including the client link.
- Visitor authentication on every public name.
- One credential per client; revocation in one step.
- A firewall that allows only the ports in use.
- Connection and rate limits per client and per name.
- Logs that name the client and the visitor, with retention.
- No open registration endpoint.

---

## 8. Cost picture

| Option | Monthly shape |
|--------|---------------|
| Tailscale | Free personal tier, or per-seat |
| Cloudflare Tunnel plus Access | Free tunnel, Access per seat |
| Hetzner virtual machine | A few euros, flat, large traffic allowance |
| Cloudflare Durable Object plus container | Per request, per duration, per container time |
| Custom development | Engineer time, the largest cost |

For many idle tunnels, the virtual machine wins. For no operations staff and bursty traffic, the Cloudflare arm wins on people time.

---

## 9. Risks

| Risk | Effect | Reduction |
|------|--------|-----------|
| Public endpoint with no visitor auth | Internal data exposed | Access, allowlist, secret path, mutual TLS |
| One machine | Every tunnel down on failure | A second machine and DNS failover later |
| Shared token | Client identity collision | One token per client |
| Raw TCP routing by port | Port exhaustion, awkward clients | Server Name Indication where possible |
| UDP over a reliable stream | Latency and head-of-line blocking | QUIC datagrams, or refuse UDP |
| Cloudflare terms | Service blocked | Read the terms before depending on the arm |
| Certificate expiry | Outage | Automatic renewal, and a monitor |

---

## 10. Plan

| Phase | Work | Exit criterion |
|-------|------|----------------|
| P0 | Decide the case: devices, team, or third party | Written decision, with the visitor types listed |
| P1 | If building: client link with raw TCP, TLS and framing; one HTTP name; Host routing | One local HTTP service reachable through one name |
| P2 | Registry, client tokens, visitor auth, wildcard TLS | Two clients, two names, one revoked |
| P3 | Raw TCP routing by Server Name Indication or port; UDP decision | One TCP service, or a written decision to defer UDP |
| P4 | Hardening: logs, limits, backups, monitoring | Restart, revoke and restore all tested |

Do P0 first. It may remove the need for P1 to P4.

---

## 11. Open decisions for the owner

1. Who connects: our devices only, our team in browsers, or a third party?
2. Which visitor protocols: HTTP, WebSocket, TLS, raw TCP, UDP?
3. Use an existing tool, or build the relay?
4. Client authentication: token or mutual TLS?
5. Visitor authentication: Access, allowlist, secret path, or mutual TLS?
6. Registry: static file or SQLite?
7. TLS: Cloudflare proxy or direct Let's Encrypt?
8. Is UDP needed in the first version?
9. Is a second machine needed for availability?
10. Who handles abuse reports if a name becomes public?

---

## 12. Glossary

| Term | Meaning |
|------|---------|
| Durable Object | A Cloudflare single-threaded object with storage and WebSocket support; reachable through a Worker |
| Worker | A Cloudflare edge function; accepts HTTP and WebSocket, not raw inbound TCP |
| Spectrum | A Cloudflare Layer 4 product for public TCP and UDP |
| Origin CA | A Cloudflare certificate trusted only through the Cloudflare proxy |
| SNI | Server Name Indication, the TLS field that names the requested host |
| NAT | Network Address Translation; why a client must connect out |
| QUIC | A UDP-based transport with streams and unreliable datagrams |
| Registry | The name-to-client mapping; the part DNS cannot do |

---

## 13. References

- Tunnelto overview: `src.tunnelto/tunnelto/markdown/00-overview.md`
- Architecture: `src.tunnelto/tunnelto/markdown/01-architecture.md`
- Wire protocol: `src.tunnelto/tunnelto/markdown/02-wire-protocol.md`
- Client: `src.tunnelto/tunnelto/markdown/03-client.md`
- Control plane: `src.tunnelto/tunnelto/markdown/04-server-control-plane.md`
- Data plane: `src.tunnelto/tunnelto/markdown/05-server-data-plane.md`
- Dashboard: `src.tunnelto/tunnelto/markdown/06-introspection-dashboard.md`
- Operations and security: `src.tunnelto/tunnelto/markdown/07-operations-and-security.md`
- Source: `/Volumes/Outside/GitSources/src.Rust/src.localtunnel/tunnelto`, revision `b9297b8`
