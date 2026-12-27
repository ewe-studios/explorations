# stripe-connectrpc-web

Connects a browser checkout client to the typed Stripe transport.

Source `stripe-connectrpc/service/web/package.json:1`. This page covers `service/web` at `92fa90616b26`.

## Where the code lives

`service/web/src/main.tsx`, `service/web/vite.config.ts`, `service/web/src/App.tsx`, `service/web/src/client.ts`, `service/web/src/LoginCard.tsx`, `service/web/gen/stripe/v1/checkout_pb.ts`.

Selected declarations and module names in source order include `App`, `transport`, `checkoutClient`, `StripeIdentity`, `whoami`, `LoginCard`, `file_stripe_v1_checkout`, `CreateCheckoutSessionRequest`, `CreateCheckoutSessionRequestSchema`, `CreateCheckoutSessionResponse`, `CreateCheckoutSessionResponseSchema`, `CheckoutService`.


```mermaid
flowchart TD
    N0["stripe-connectrpc source tree"] --> N1["service/web"] --> N2["package.json"] --> N3["stripe-connectrpc-web"]
```

## Dependency boundary

Declared dependencies include `@joeblew999/kumo-connectrpc-kit`, `@bufbuild/protobuf`, `@cloudflare/kumo`, `@connectrpc/connect`, `@connectrpc/connect-web`, `react`, `react-dom`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["stripe-connectrpc-web"] --> N1["@joeblew999/kumo-connectrpc-kit"]
```

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `service/web/gen/stripe/v1/checkout_pb.ts` · 13 matches
- `service/web/src/client.ts` · 6 matches
- `service/web/src/main.tsx` · 2 matches
- `service/web/src/LoginCard.tsx` · 2 matches

## Read the implementation

Source `stripe-connectrpc/service/web/src/main.tsx:1`

```tsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "@cloudflare/kumo/styles/standalone";
import { AuthProvider } from "@joeblew999/kumo-connectrpc-kit";
```

Source `stripe-connectrpc/service/web/vite.config.ts:1`

```ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
export default defineConfig({ plugins: [react()] });
```

Source `stripe-connectrpc/service/web/src/App.tsx:1`

```tsx
import { useEffect, useState } from "react";
import { Button, Text } from "@cloudflare/kumo";
import {
  AuthHero,
```

## Verification

Declared script names include `generate`, `dev`, `build`, `typecheck`.

**Integration check.** Resolve `@joeblew999/kumo-connectrpc-kit` in the environment that builds `stripe-connectrpc-web`. Record the version before comparing results across deployments.

## Continue

[stripe-connectrpc](00-overview.md) · [Local index](README.md) · [Next chapter](05-stripe-worker.md)
