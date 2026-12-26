# registry-api

Load catalog and build information for the network server.

```mermaid
flowchart TD
    N0_0["Source package"] --> N0_1["registry-api"] --> N0_2["server.ts"]
```

## Trace the boundary

The imports below locate the data types and functions used by this package. Compare the input to the returned fields before interpreting the result.

`tensorblock-awesome-mcp-servers/packages/registry-api/src/server.ts:1`

```ts
import { createServer, type IncomingMessage, type ServerResponse } from "node:http";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import type { CatalogEntry, AuthType, Transport } from "../../catalog-builder/src/types.js";
import {
  generateClientConfig,
  type ClientName,
} from "../../config-generator/src/generateConfig.js";
import {
  findServer,
```


`tensorblock-awesome-mcp-servers/packages/registry-api/src/server.ts:46`

```ts
export const loadCatalog = (catalogPath = process.env.CATALOG_PATH ?? "data/catalog.json"): CatalogEntry[] =>
  JSON.parse(readFileSync(resolve(catalogPath), "utf8")) as CatalogEntry[];

export const loadBuildInfo = (buildInfoPath = process.env.BUILD_INFO_PATH ?? "data/build-info.json"): BuildInfo => {
  try {
    const raw = JSON.parse(readFileSync(resolve(buildInfoPath), "utf8")) as Partial<BuildInfo>;

    return {
      commitSha: typeof raw.commitSha === "string" ? raw.commitSha : null,
      builtAt: typeof raw.builtAt === "string" ? raw.builtAt : null,
```


```mermaid
flowchart TD
    N0_0["Input"] --> N0_1["Transform"] --> N0_2["Result"]
```

## What to check

**Key insight** The service reads built data. Changing a Markdown listing alone can leave served results unchanged.

`tensorblock-awesome-mcp-servers/packages/registry-api/src/server.ts:56`

```ts
    };
  } catch (error) {
    if (isNodeFileNotFoundError(error)) {
      return emptyBuildInfo();
    }

    throw error;
  }
};
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [profile-renderer](03-profile-renderer.md)

Next · [registry-mcp](05-registry-mcp.md)
