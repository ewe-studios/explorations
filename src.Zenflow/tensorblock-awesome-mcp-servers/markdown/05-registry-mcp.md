# registry-mcp

Expose catalog search and profiles to a Model Context Protocol client.

```mermaid
flowchart TD
    N0_0["Source package"] --> N0_1["registry-mcp"] --> N0_2["server.ts"]
```

## Trace the boundary

The imports below locate the data types and functions used by this package. Compare the input to the returned fields before interpreting the result.

`tensorblock-awesome-mcp-servers/packages/registry-mcp/src/server.ts:1`

```ts
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import type { CatalogEntry } from "../../catalog-builder/src/types.js";
import {
  generateClientConfig,
  type ClientName,
```


`tensorblock-awesome-mcp-servers/packages/registry-mcp/src/server.ts:39`

```ts
export const getServerProfile = (
  catalog: CatalogEntry[],
  serverId: string
): CatalogEntry | undefined => catalog.find((entry) => entry.id === serverId);

export const catalogPath = (): string =>
  resolve(dirname(fileURLToPath(import.meta.url)), "../../../data/catalog.json");

export const main = async (): Promise<void> => {
  const catalog = JSON.parse(
```


```mermaid
flowchart TD
    N0_0["Input"] --> N0_1["Transform"] --> N0_2["Result"]
```

## What to check

**Key insight** A tool can return another server’s profile. That lookup does not invoke the listed server.

`tensorblock-awesome-mcp-servers/packages/registry-mcp/src/server.ts:49`

```ts
    readFileSync(catalogPath(), "utf8")
  ) as CatalogEntry[];
  const server = new McpServer({
    name: "tensorblock-mcp-registry",
    version: "0.1.0",
  });

  server.registerTool(
    "search_servers",
    {
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [registry-api](04-registry-api.md)
