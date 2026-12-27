# drizzle-cube-plugin source map

The plugin presents cube operations to an agent. Some calls use ordinary web endpoints. Others can use a remote Model Context Protocol session.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-plugin`

Remote `git@github.com:cliftonc/drizzle-cube-plugin.git`

Revision `bb0a8f857ef8865f28481c7a2a891a62a7d1b1bb` · 3.0.0 · TypeScript, Python, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [drizzle-cube-plugin](02-drizzle-cube-plugin.md) — `package.json`
- [drizzle-cube-plugin-eval-fixture](03-drizzle-cube-plugin-eval-fixture.md) — `evals/fixtures/app/package.json`

The inventory uses tracked files at the recorded revision. It counts 65 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-plugin"] --> N1["package.json"] --> N2["drizzle-cube-plugin"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `skills/` | 24 |
| `evals/` | 20 |
| `commands/` | 6 |
| `dist/` | 4 |
| `.claude-plugin/` | 2 |
| `src/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/index.ts:85"]
    N0 --> N2["src/index.ts:237"]
    N0 --> N3["src/index.ts:253"]
```

## Entry points

Source `drizzle-cube-plugin/src/index.ts:85`

```ts
function loadConfig(): Config {
  // Priority 1: Project config (.drizzle-cube.json in current directory)
  const projectConfigPath = join(process.cwd(), '.drizzle-cube.json')
```

Source `drizzle-cube-plugin/src/index.ts:237`

```ts
async function callWithFallback(opts: {
  mcpToolName: string
  mcpArgs: Record<string, unknown>
```

Source `drizzle-cube-plugin/src/index.ts:253`

```ts
  if (config.mode === 'mcp') {
    try {
      const client = await getMcpClient()
```

## Continue

[First package](02-drizzle-cube-plugin.md) · [All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
