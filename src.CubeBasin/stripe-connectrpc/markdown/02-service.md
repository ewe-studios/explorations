# service

This Cargo workspace groups the Rust packages for stripe-connectrpc. Its build settings apply across members. Resolve inherited versions here before comparing individual crates.

Source `stripe-connectrpc/service/Cargo.toml:1`. This page covers `service` at `92fa90616b26`.


```mermaid
flowchart TD
    N0["stripe-connectrpc source tree"] --> N1["service"] --> N2["Cargo.toml"] --> N3["service"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["service"] --> N1["Build inputs"] --> N2["Cargo.toml"]
```

## Read the implementation

Source `stripe-connectrpc/service/Cargo.toml:1`

```toml
# Rust ConnectRPC Stripe gateway — runs on Cloudflare Workers (worker/) AND
# native (native/), sharing one service crate (crates/connectrpc).
# Build per-package per-target — see the cf:* / native:* mise tasks. A bare
# workspace-wide `cargo build` is NOT meaningful (worker = wasm32 only).
```

Source `stripe-connectrpc/service/Cargo.toml:6`

```toml
resolver = "2"
members = ["crates/connectrpc", "worker", "native"]

# Wasm size matters (Workers 10 MB limit) — applies to the worker build.
```

Source `stripe-connectrpc/service/Cargo.toml:12`

```toml
lto = true
codegen-units = 1
# NOT `true`: a full strip drops the wasm `target_features` section, and
# worker-build >= 0.8.7 (always `--force-enable-abort-handler`) then fails in
```

## Verification

**Scope check.** Use `service/Cargo.toml` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[stripe-connectrpc](00-overview.md) · [Local index](README.md) · [Next chapter](03-stripe-native.md)
