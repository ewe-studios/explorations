# Tunnelto -- Spec

## Source

- **Location:** `/Volumes/Outside/GitSources/src.Rust/src.localtunnel/tunnelto`
- **Repository:** `git@github.com:markdegrootnl/tunnelto.git`, fork of `https://github.com/agrinman/tunnelto`
- **Revision read:** `b9297b8` ("updated dockerfile build")
- **Language:** Rust, edition 2018, Tokio 1.0
- **License:** MIT
- **Size:** 24 Rust files, about 3,190 lines; three workspace members

## What This Project Is

Tunnelto gives a local web server a public address. The `tunnelto` client opens
one WebSocket to the `tunnelto_server` control endpoint. The server accepts
public Transmission Control Protocol (TCP) connections on a second port, reads
the Hypertext Transfer Protocol (HTTP) Host header, maps the sub-domain to a
connected client, allocates a stream, and forwards the connection bytes over
the WebSocket. The client opens a local TCP connection for each stream and
copies bytes both ways. The server can run as several instances; an internal
network service asks each instance whether it owns a host, and forwards the
connection to the owner. The fork replaces database authentication with one
static token from the `AUTH_TOKEN` environment variable.

## Documentation Goal

A reader should be able to explain and trace:

1. The purpose, the public ports, and the difference between the control plane
   and the data plane
2. The three crates and their dependency direction
3. The exact wire format: JSON hello messages, the five control packet kinds,
   the stream identifier, and the ping and reconnect token
4. The client life cycle: greeting, stream setup, local forwarding, optional
   Transport Layer Security (TLS) to the local service, reconnect, and the
   five-second end delay
5. The server control plane: WebSocket admission, the static token check,
   sub-domain validation, the client and host maps, and the ping loop
6. The server data plane: the 4 KiB header peek, Host parsing, the allowed-host
   rule, stream allocation, refusal and not-found responses, and cleanup
7. Multi-instance routing: the DNS query, the internal network lookup, and the
   TCP proxy to the owning instance
8. The introspection dashboard: byte capture per stream, parsing, storage,
   the templates, and replay
9. Deployment: Fly.io services and TLS termination, the Docker image, the
   musl build, Continuous Integration (CI), and observability
10. The security model and its limits, and what this fork leaves unused

## Document Scope

| File | Covers | Main sources |
|------|--------|--------------|
| `00-overview.md` | Purpose, request path, ports, numbers, the fork's change | `README.md`, `fly.toml`, `tunnelto_lib/src/lib.rs` |
| `01-architecture.md` | Three crates, processes, control and data planes, dependency direction | all `Cargo.toml`, both `main.rs`, `tunnelto_server/src/network/mod.rs` |
| `02-wire-protocol.md` | Hello, server hello, control packets, ids, ping, reconnect token | `tunnelto_lib/src/lib.rs`, `auth/reconnect_token.rs` |
| `03-client.md` | Config, CLI, connect loop, stream setup, local TLS, reconnect | `tunnelto/src/main.rs`, `config.rs`, `local.rs`, `cli_ui.rs`, `error.rs`, `update.rs` |
| `04-server-control-plane.md` | Admission, token auth, validation, registry, ping, packet loop | `control_server.rs`, `auth/*`, `connected_clients.rs`, `active_stream.rs`, `config.rs` |
| `05-server-data-plane.md` | Remote listener, peek, host routing, streams, multi-instance | `main.rs`, `remote.rs`, `network/*`, `active_stream.rs` |
| `06-introspection-dashboard.md` | Capture, parsing, templates, detail, replay, console log | `tunnelto/src/introspect/*`, `templates/*`, `static/*` |
| `07-operations-and-security.md` | Fly.io, TLS boundary, Docker, musl, CI, auth limits, unused code | `fly.toml`, `Dockerfile`, `Procfile`, `musl_build.sh`, `.github/workflows/*`, `auth/auth_db.rs` |

## Tasks

| Phase | Task | Status |
|-------|------|--------|
| 1 | Create spec.md | DONE |
| 2 | Write 00-overview.md | DONE |
| 3 | Write 01-architecture.md | DONE |
| 4 | Write 02-wire-protocol.md | DONE |
| 5 | Write 03-client.md | DONE |
| 6 | Write 04-server-control-plane.md | DONE |
| 7 | Write 05-server-data-plane.md | DONE |
| 8 | Write 06-introspection-dashboard.md | DONE |
| 9 | Write 07-operations-and-security.md | DONE |
| 10 | Write README.md | DONE |
| 11 | Grandfather review of every document | DONE |
| 12 | Fresh-reader review of every document, then fix every gap | DONE |
| 13 | Build HTML with `python3 build.py src.tunnelto/tunnelto` | DONE |

## Quality Requirements

The ten Iron Rules of
[`documentation_directive.md`](../../markdown_engineering/documentation_directive.md)
apply without exception. Additional rules for this project:

- Spell out every abbreviation at first use in each document.
- Do not describe an original upstream feature as if this fork still has it.
  The static-token fork disables anonymous clients and the database path.
- State which code is compiled but unused.
- Every document passes the grandfather review and the fresh-reader review.

## Expected Outcome

A reader who finishes the set can:

- Trace one browser request through the public port, the control WebSocket,
  the client, and the local service, and back
- Read any source file and place it in the control plane, the data plane, or
  the client
- Explain how multi-instance routing finds the owning instance
- Deploy the server and know where TLS ends
- Name the security limits of the static token and of the public listener

## Resume Point

Start at the first row in the task table marked TODO. Mark a row DONE only
after the document passes both reviews. Build the HTML last.

## Completion Record

| Item | Value |
|------|-------|
| Source revision read | `b9297b8` |
| Documents written | 8, plus the README index |
| Total words | about 24,600 |
| HTML pages | 10 (9 pages plus `index.html`) |
| Mermaid diagrams | at least 2 in every document |
| Automated check | every sibling link resolves; every cited file and line range exists; every declaration line in a code block exists in the source; no unsafe Mermaid labels |
| Fresh-reader gate | every document was read by a fresh agent; an independent second reader covered 00–05 and the data-plane corrections were re-checked |

## Resume Point

All tasks are DONE. Rebuild with `python3 build.py src.tunnelto/tunnelto`.
