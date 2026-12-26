# mailflare

Mailflare handles inbound mail, outgoing queues and webhook retries. These paths have different business meanings.

[All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Reading order

- [Start here — Measure mail delivery transitions](00-overview.md)
- [Source map and tests](01-architecture.md)

## Packages and workspaces

- [mailflare](02-mailflare.md) — `package.json`
- [mailflare-email-relay](03-mailflare-email-relay.md) — `deploy/cloudflare-email-relay/package.json`
- [@mailflare/plugin-sdk](04-mailflare-plugin-sdk.md) — `src/plugins/sdk/package.json`
