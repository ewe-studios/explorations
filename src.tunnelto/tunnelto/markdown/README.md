---
title: Tunnelto Documentation
---

# Tunnelto Documentation

Tunnelto gives a local web server a public address. A command line client
keeps one WebSocket open to a control server. A public TCP listener reads the
Host header of each visitor connection, finds the client that owns that
sub-domain, and multiplexes the connection over the WebSocket. The client
forwards the bytes to the local port.

This is the `markdegrootnl` fork at revision `b9297b8`. It replaces database
authentication with one static token and rejects anonymous clients. These
eight documents explain the system from the public port to the local process.

## Where to start

| You want to | Read |
|-------------|------|
| Know what it is and trace one request | [00-overview.md](00-overview.md) |
| See the crates and the two planes | [01-architecture.md](01-architecture.md) |
| Understand every byte on the wire | [02-wire-protocol.md](02-wire-protocol.md) |
| Read the client | [03-client.md](03-client.md) |
| Read the server control plane | [04-server-control-plane.md](04-server-control-plane.md) |
| Read the server data plane | [05-server-data-plane.md](05-server-data-plane.md) |
| Use the request dashboard | [06-introspection-dashboard.md](06-introspection-dashboard.md) |
| Deploy it and judge its security | [07-operations-and-security.md](07-operations-and-security.md) |

## The documents

| Document | The question it answers |
|----------|-------------------------|
| [00-overview.md](00-overview.md) | What does tunnelto do, and what is the path of one request? |
| [01-architecture.md](01-architecture.md) | How are the three crates and the two planes arranged? |
| [02-wire-protocol.md](02-wire-protocol.md) | What are the hello messages and the control packet frames? |
| [03-client.md](03-client.md) | How does the client connect, forward, retry and close? |
| [04-server-control-plane.md](04-server-control-plane.md) | How does the server admit a client and register its host? |
| [05-server-data-plane.md](05-server-data-plane.md) | How does a visitor connection find its client and flow? |
| [06-introspection-dashboard.md](06-introspection-dashboard.md) | How does the local dashboard capture and replay requests? |
| [07-operations-and-security.md](07-operations-and-security.md) | How is it deployed, and what are its real limits? |

## The short model

- One WebSocket per client, at `/wormhole`, carrying JSON hello messages and
  then binary `ControlPacket` frames.
- One visitor TCP connection becomes one stream id.
- The server reads at most 4 KiB of the request head, takes the Host header,
  and from then on copies bytes.
- The client opens one local TCP connection per stream.
- Several server instances find the owner through an internal HTTP lookup and
  proxy the connection to it.
- Transport Layer Security ends at the Fly.io edge; the server speaks plain
  TCP.

## Rebuild the HTML

```bash
cd /Volumes/Outside/Dev/explorations
python3 build.py src.tunnelto/tunnelto
```

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Rust/src.localtunnel/tunnelto`
- **Repository:** `https://github.com/markdegrootnl/tunnelto`, a fork of `https://github.com/agrinman/tunnelto`
- **Revision read:** `b9297b8`
- **License:** MIT
