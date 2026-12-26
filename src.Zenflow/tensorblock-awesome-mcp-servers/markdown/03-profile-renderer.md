# profile-renderer

Project a catalog entry and base address into a server profile.

```mermaid
flowchart TD
    N0_0["Source package"] --> N0_1["profile-renderer"] --> N0_2["renderProfiles.ts"]
```

## Trace the boundary

The imports below locate the data types and functions used by this package. Compare the input to the returned fields before interpreting the result.

`tensorblock-awesome-mcp-servers/packages/profile-renderer/src/renderProfiles.ts:1`

```ts
import { mkdirSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import type { CatalogEntry } from "../../catalog-builder/src/types.js";
import { badgeMarkdown } from "../../registry-api/src/badge.js";

export interface ServerProfile {
  id: string;
  name: string;
  description: string;
  category: string;
```


`tensorblock-awesome-mcp-servers/packages/profile-renderer/src/renderProfiles.ts:34`

```ts
export const renderProfile = (entry: CatalogEntry, baseUrl: string): ServerProfile => {
  const normalizedBaseUrl = baseUrl.endsWith("/") ? baseUrl.slice(0, -1) : baseUrl;
  const profileUrl = `${normalizedBaseUrl}/${entry.id}`;

  return {
    id: entry.id,
    name: entry.name,
    description: entry.description,
    category: entry.category,
    profileUrl,
```


```mermaid
flowchart TD
    N0_0["Input"] --> N0_1["Transform"] --> N0_2["Result"]
```

## What to check

**Key insight** A profile can change presentation without changing the server implementation. Inspect the source entry when metadata is wrong.

`tensorblock-awesome-mcp-servers/packages/profile-renderer/src/renderProfiles.ts:44`

```ts
    badgeMarkdown: badgeMarkdown(entry, profileUrl),
    links: entry.links,
    install: entry.install,
    transport: entry.transport,
    auth: entry.auth,
    clients: entry.clients,
    license: entry.license,
    installReady: entry.installReady,
    verifiedAt: entry.verifiedAt,
    health: entry.health,
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [config-generator](02-config-generator.md)

Next · [registry-api](04-registry-api.md)
