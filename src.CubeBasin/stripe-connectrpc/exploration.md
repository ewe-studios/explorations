---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/stripe-connectrpc
repository: git@github.com:joeblew999/stripe-connectrpc.git
explored_at: 2026-12-26T16:02:59+00:00
language: Rust, TypeScript
---
# stripe-connectrpc — Separate verified payments from clicks

The Stripe gateway exposes typed operations and a webhook verification path. A verified payment transition can support reconciliation with browser events.

[All repositories](../README.md) · [wise-bank](../wise-bank/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The webhook host passes the current time into verify_event. The module uses the Stripe verification library and exposes a smaller event representation. The supplied clock lets native and Worker hosts use the same verification path.

```mermaid
flowchart TD
    N0["Stripe delivery"] --> N1["Signature verification"] --> N2["Verified event"]
```

## What to check in a product

**Key insight.** Deliver a verified event twice. Keep one provider event record and apply the business transition once. Distinguish the provider event identifier from the payment identifier. Model a refund as a separate correction. A purchase button click cannot settle a payment.

```mermaid
flowchart TD
    N0["Proposed event ledger"] --> N1["Payment transition"] --> N2["Revenue fact"]
```

## Source evidence

Source `stripe-connectrpc/service/crates/connectrpc/src/webhook.rs:18`

```rs
pub struct WebhookEvent {
    pub id: String,
    /// The Stripe event type, e.g. `checkout.session.completed`.
    pub event_type: String,
}
```

Source `stripe-connectrpc/service/crates/connectrpc/src/webhook.rs:27`

```rs
pub fn verify_event(
    payload: &str,
    sig: &str,
    secret: &str,
    now: i64,
) -> Result<WebhookEvent, String> {
```

Source `stripe-connectrpc/service/crates/connectrpc/src/webhook.rs:33`

```rs
    let event = Webhook::construct_event_with_timestamp(payload, sig, secret, now)
        .map_err(|e| format!("webhook verification failed: {e}"))?;
    Ok(WebhookEvent {
        id: event.id.to_string(),
        event_type: format!("{:?}", event.type_),
    })
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/stripe-connectrpc`

Remote `git@github.com:joeblew999/stripe-connectrpc.git`

Revision `92fa90616b26c4db424a6dd8cce0ba9303cdfd67` · use revision for version · Rust, TypeScript

Repository owner `joeblew999` · License record `No top-level license located`
