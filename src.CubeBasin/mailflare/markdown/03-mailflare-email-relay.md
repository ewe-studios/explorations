# mailflare-email-relay

Forwards email from the Cloudflare deployment to the application.

Source `mailflare/deploy/cloudflare-email-relay/package.json:1`. This page covers `deploy/cloudflare-email-relay` at `6bd59fee3157`.

## Where the code lives

`deploy/cloudflare-email-relay/src/index.ts`.


```mermaid
flowchart TD
    N0["mailflare source tree"] --> N1["deploy/cloudflare-email-relay"] --> N2["package.json"] --> N3["mailflare-email-relay"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["mailflare-email-relay"] --> N1["Selected code"] --> N2["index.ts"]
```

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `deploy/cloudflare-email-relay/src/index.ts` · 8 matches

## Read the implementation

Source `mailflare/deploy/cloudflare-email-relay/src/index.ts:36`

```ts
const STORAGE_THRESHOLD_BYTES = 4_000_000;

/**
 * Puts a large message in the server's object storage and returns its key. Null when the server takes it
```

Source `mailflare/deploy/cloudflare-email-relay/src/index.ts:59`

```ts
export default {
	async email(message: ForwardableEmailMessage, env: Env) {
		if (message.rawSize > 25 * 1024 * 1024) {
			message.setReject("Message rejected: raw email exceeds the 25 MiB receiving limit. Send a download link instead.");
```

Source `mailflare/deploy/cloudflare-email-relay/package.json:1`

```json
{
  "name": "mailflare-email-relay",
  "private": true,
  "version": "0.1.0",
```

## Verification

Declared script names include `deploy`, `dev`.

**Scope check.** Use `deploy/cloudflare-email-relay/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[mailflare](00-overview.md) · [Local index](README.md) · [Next chapter](04-mailflare-plugin-sdk.md)
