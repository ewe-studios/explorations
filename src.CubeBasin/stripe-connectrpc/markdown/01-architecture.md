# stripe-connectrpc source map

The Stripe gateway exposes typed operations and a webhook verification path. A verified payment transition can support reconciliation with browser events.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/stripe-connectrpc`

Remote `git@github.com:joeblew999/stripe-connectrpc.git`

Revision `92fa90616b26c4db424a6dd8cce0ba9303cdfd67` · use revision for version · Rust, TypeScript

Repository owner `joeblew999` · License record `No top-level license located`

## Package boundaries

- [service](02-service.md) — `service/Cargo.toml`
- [stripe-native](03-stripe-native.md) — `service/native/Cargo.toml`
- [stripe-connectrpc-web](04-stripe-connectrpc-web.md) — `service/web/package.json`
- [stripe-worker](05-stripe-worker.md) — `service/worker/Cargo.toml`
- [stripe-connectrpc](06-stripe-connectrpc.md) — `service/crates/connectrpc/Cargo.toml`

The inventory uses tracked files at the recorded revision. It counts 89 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["stripe-connectrpc"] --> N1["service/Cargo.toml"] --> N2["service"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `service/` | 45 |
| `scripts/` | 19 |
| `data/` | 14 |
| `docs/` | 3 |
| `images/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["service/crates/connectrpc/src/webhook.rs:18"]
    N0 --> N2["service/crates/connectrpc/src/webhook.rs:27"]
    N0 --> N3["service/crates/connectrpc/src/webhook.rs:33"]
```

## Entry points

Source `stripe-connectrpc/service/crates/connectrpc/src/webhook.rs:18`

```rs
pub struct WebhookEvent {
    pub id: String,
    /// The Stripe event type, e.g. `checkout.session.completed`.
```

Source `stripe-connectrpc/service/crates/connectrpc/src/webhook.rs:27`

```rs
pub fn verify_event(
    payload: &str,
    sig: &str,
```

Source `stripe-connectrpc/service/crates/connectrpc/src/webhook.rs:33`

```rs
    let event = Webhook::construct_event_with_timestamp(payload, sig, secret, now)
        .map_err(|e| format!("webhook verification failed: {e}"))?;
    Ok(WebhookEvent {
```

## Continue

[First package](02-service.md) · [All repositories](../../README.md) · [wise-bank](../../wise-bank/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
