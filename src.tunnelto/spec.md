# src.tunnelto -- Spec

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Rust/src.localtunnel/tunnelto`
- **Repository:** `git@github.com:markdegrootnl/tunnelto.git` (a fork of `agrinman/tunnelto`)
- **Language:** Rust, edition 2018
- **License:** MIT
- **Size:** 24 Rust files, about 3,190 lines, three workspace crates

## What This Project Is

Tunnelto exposes a local web server through a public address. A command line
client opens one WebSocket to a control server and receives stream requests.
A public TCP listener reads the Host header of each incoming connection, finds
the client that owns that sub-domain, and multiplexes the bytes over the
control WebSocket. The server can run as several instances, and an internal
network service forwards a connection to the instance that owns the host. This
fork replaces the original database authentication with one static token.

## Documentation Goal

A reader should understand:

1. What the system does, and the path of one request from a browser to a local
   process
2. The three crates and why they are split
3. The wire protocol: hello messages, control packet framing, stream life
4. The client: configuration, reconnect, local forwarding, optional TLS
5. The server control plane: admission, authentication, client registry, ping
6. The server data plane: host parsing, stream allocation, forwarding
7. Multi-instance routing through the internal network
8. The introspection dashboard and request replay
9. Deployment on Fly.io, the TLS boundary, and the security model
10. What is unused in this fork, and which limits it carries

## Documentation Structure

```
src.tunnelto/
├── spec.md
├── index.html
└── tunnelto/
    ├── spec.md
    ├── markdown/
    │   ├── README.md
    │   ├── 00-overview.md
    │   ├── 01-architecture.md
    │   ├── 02-wire-protocol.md
    │   ├── 03-client.md
    │   ├── 04-server-control-plane.md
    │   ├── 05-server-data-plane.md
    │   ├── 06-introspection-dashboard.md
    │   └── 07-operations-and-security.md
    └── html/
        ├── index.html
        ├── styles.css
        └── *.html
```

## Build

```bash
cd /Volumes/Outside/Dev/explorations
python3 build.py src.tunnelto/tunnelto
```

## Resume Point

See the task table in [`tunnelto/spec.md`](tunnelto/spec.md). Start at the
first row marked TODO.
