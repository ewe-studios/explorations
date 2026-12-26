---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/cfld
repository: git@github.com:cliftonc/cfld.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript
---
# cfld — Expose a local development server

The local development tool connects a local service to an external address. Use it for an isolated callback test with synthetic data.

[All repositories](../README.md) · [icelight](../icelight/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

splitAtDoubleDash separates arguments for the child. resolveExec distinguishes an argument vector from a shell command. It rejects both forms together and returns undefined when no command is requested.

```mermaid
flowchart TD
    N0["Command line"] --> N1["Split arguments"] --> N2["Resolve child command"]
```

## What to check in a product

**Key insight.** Point a test sender at a disposable ingest instance. Check that the callback path and authentication survive forwarding. Disable the tunnel after testing. A reachable address must not expose the raw query editor or live account credentials.

```mermaid
flowchart TD
    N0["Local port"] --> N1["Tunnel"] --> N2["External callback"]
```

## Source evidence

Source `cfld/src/cli.ts:49`

```ts
export function splitAtDoubleDash(rawArgv: string[]): {
  argv: string[];
  afterDash: string[];
} {
  const i = rawArgv.indexOf("--");
  if (i === -1) return { argv: rawArgv, afterDash: [] };
```

Source `cfld/src/cli.ts:63`

```ts
export function resolveExec(
  afterDash: string[],
  execFlag: string | undefined,
): DevCommand | undefined {
  const hasArgv = afterDash.length > 0;
  const hasShell = execFlag !== undefined && execFlag.trim() !== "";
```

Source `cfld/src/cli.ts:123`

```ts
async function main(rawArgv: string[]): Promise<void> {
  // Everything after the first bare `--` is the user's dev command — split it
  // off before parseArgs so its own flags (e.g. `vite --port 3000`) are never
  // interpreted as cfld options.
  const { argv, afterDash } = splitAtDoubleDash(rawArgv);
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/cfld`

Remote `git@github.com:cliftonc/cfld.git`

Revision `8ae1e366a610247644f3abe12ecc886d1ab66b27` · 0.2.7 · TypeScript

Repository owner `cliftonc` · License record `LICENSE`
