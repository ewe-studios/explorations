# drizzle-cube-plugin — Tool transport and fallback

The plugin presents cube operations to an agent. Some calls use ordinary web endpoints. Others can use a remote Model Context Protocol session.

[All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Execution boundary

loadConfig reads project and home files and environment values. Check the resolved destination before sending credentials. callWithFallback accepts a tool name, arguments and a web equivalent. A forced web mode or known unavailable tool transport goes directly to the web request. Forced tool mode clears the client on failure and propagates the error.

```mermaid
flowchart TD
    N0["Project config"] --> N1["Global fallback"] --> N2["Environment fallback"]
```

## What to check in a product

**Key insight.** Disable the tool endpoint and repeat discovery and loading. Record which calls still work through web routes. Require the same tenant policy for both paths. A successful metadata request does not prove that the tool session has the same identity.

```mermaid
flowchart TD
    N0["Tool request"] --> N1["Transport selection"] --> N2["Remote cube server"]
```

## Source evidence

Source `drizzle-cube-plugin/src/index.ts:85`

```ts
function loadConfig(): Config {
  // Priority 1: Project config (.drizzle-cube.json in current directory)
  const projectConfigPath = join(process.cwd(), '.drizzle-cube.json')
  const projectConfig = loadConfigFile(projectConfigPath)

  // Priority 2: Global config (~/.drizzle-cube/config.json)
```

Source `drizzle-cube-plugin/src/index.ts:237`

```ts
async function callWithFallback(opts: {
  mcpToolName: string
  mcpArgs: Record<string, unknown>
  restEndpoint: string
  restMethod?: 'GET' | 'POST'
  restBody?: unknown
```

Source `drizzle-cube-plugin/src/index.ts:253`

```ts
  if (config.mode === 'mcp') {
    try {
      const client = await getMcpClient()
      const result = await client.callTool({
        name: mcpToolName,
        arguments: mcpArgs,
```

## Continue

[Follow this integration across projects](../../markdown/06-api.md)

[Architecture and packages](01-architecture.md) · [Local index](README.md)
