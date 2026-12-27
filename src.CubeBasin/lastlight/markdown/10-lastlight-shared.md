# lastlight-shared

Light modules shared by the Last Light CLI and lastlight-core — providers, oauth, overlay bootstrap/assets, core-pin, the workflow loader, and the config types it needs. No heavy runtime deps.

Source `lastlight/packages/shared/package.json:1`. This page covers `packages/shared` at `d3fc2143434c`.

## Where the code lives

`packages/shared/src/index.ts`, `packages/shared/src/test-support/index.ts`, `packages/shared/src/oauth.ts`, `packages/shared/src/core-pin.ts`, `packages/shared/src/pi-config.ts`, `packages/shared/src/providers.ts`.

Selected declarations and module names in source order include `StoredCredentials`, `AuthMap`, `OAUTH_ONLY_PROVIDERS`, `oauthProviderIdForModel`, `oauthEnvVarForProvider`, `resolveAuthFile`, `loadAuthMap`, `saveAuthMap`, `hasOAuthCredentials`, `OAuthKeyResult`, `resolveOAuthApiKey`, `LegacyOAuthProvider`, `getOAuthProviders`, `getOAuthProvider`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["packages/shared"] --> N2["package.json"] --> N3["lastlight-shared"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `lastlight-workflow-engine`.

Other manifests here that declare this name include `lastlight-evals`, `lastlight-core`, `lastlight`.

Declared dependencies include `@clack/prompts`, `@earendil-works/pi-ai`, `chalk`, `lastlight-workflow-engine`, `yaml`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-evals"] --> N1["lastlight-shared"] --> N2["@clack/prompts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [lastlight / lastlight-workflow-engine](11-lastlight-workflow-engine.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [lastlight / lastlight-core](05-lastlight-core.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-evals](04-lastlight-evals.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight](08-lastlight.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 22 tracked paths outside nested package directories. The index found declarations in 17. The following files have the most matches. Counts include fields and test helpers.

- `packages/shared/src/test-support/fake-github.ts` · 214 matches
- `packages/shared/src/repo-config-schema.ts` · 115 matches
- `packages/shared/src/pi-config.ts` · 110 matches
- `packages/shared/src/config-types.ts` · 101 matches

## Read the implementation

Source `lastlight/packages/shared/src/index.ts:16`

```ts
export * from "./providers.js";
export * from "./oauth.js";
export * from "./overlay-bootstrap.js";
export * from "./overlay-assets.js";
```

Source `lastlight/packages/shared/src/oauth.ts:25`

```ts
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import type {
  AuthInteraction,
```

Source `lastlight/packages/shared/src/index.ts:20`

```ts
export * from "./overlay-workflow-files.js";
export * from "./core-pin.js";
export * from "./workflow-loader.js";
export * from "./cron-schema.js";
```

## Verification

Declared script names include `build`, `typecheck`.

**Change impact.** Check the contract in `lastlight-evals` when changing `lastlight-shared`. A package test can pass while its caller still expects the earlier interface.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](11-lastlight-workflow-engine.md)
