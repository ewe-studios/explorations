# stripe-connectrpc

The Stripe gateway exposes typed operations and a webhook verification path. A verified payment transition can support reconciliation with browser events.

[All repositories](../../README.md) · [wise-bank](../../wise-bank/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Reading order

- [Start here — Separate verified payments from clicks](00-overview.md)
- [Source map and tests](01-architecture.md)

## Packages and workspaces

- [service](02-service.md) — `service/Cargo.toml`
- [stripe-native](03-stripe-native.md) — `service/native/Cargo.toml`
- [stripe-connectrpc-web](04-stripe-connectrpc-web.md) — `service/web/package.json`
- [stripe-worker](05-stripe-worker.md) — `service/worker/Cargo.toml`
- [stripe-connectrpc](06-stripe-connectrpc.md) — `service/crates/connectrpc/Cargo.toml`
