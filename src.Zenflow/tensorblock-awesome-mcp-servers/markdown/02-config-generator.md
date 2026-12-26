# config-generator

Turn a catalog entry and client choice into a configuration object.

```mermaid
flowchart TD
    N0_0["Source package"] --> N0_1["config-generator"] --> N0_2["generateConfig.ts"]
```

## Trace the boundary

The imports below locate the data types and functions used by this package. Compare the input to the returned fields before interpreting the result.

`tensorblock-awesome-mcp-servers/packages/config-generator/src/generateConfig.ts:1`

```ts
import type { CatalogEntry, Confidence } from "../../catalog-builder/src/types.js";

export type ClientName = "claude" | "cursor" | "codex" | "vscode";

export interface GeneratedConfig {
  serverId: string;
  client: ClientName;
  confidence: Confidence;
  config: {
    mcpServers: Record<string, ServerConfig>;
```


`tensorblock-awesome-mcp-servers/packages/config-generator/src/generateConfig.ts:35`

```ts
export const generateClientConfig = (
  entry: CatalogEntry,
  client: ClientName
): GeneratedConfig => {
  const serverConfig = buildServerConfig(entry);

  return {
    serverId: entry.id,
    client,
    confidence: entry.install.confidence,
```


```mermaid
flowchart TD
    N0_0["Input"] --> N0_1["Transform"] --> N0_2["Result"]
```

## What to check

**Key insight** The returned confidence comes from installation metadata. Generating a file cannot prove that the server starts.

`tensorblock-awesome-mcp-servers/packages/config-generator/src/generateConfig.ts:45`

```ts
    config: {
      mcpServers: {
        [entry.id]: serverConfig,
      },
    },
    ...(client === "codex" ? {
      nativeConfig: {
        filename: "config.toml" as const,
        format: "toml" as const,
        content: renderCodexConfig(entry.id, serverConfig),
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [catalog-builder](01-catalog-builder.md)

Next · [profile-renderer](03-profile-renderer.md)
