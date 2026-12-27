# cfld source map

The local development tool connects a local service to an external address. Use it for an isolated callback test with synthetic data.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/cfld`

Remote `git@github.com:cliftonc/cfld.git`

Revision `8ae1e366a610247644f3abe12ecc886d1ab66b27` · 0.2.7 · TypeScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [@cliftonc/cfld](02-cliftonc-cfld.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 55 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["cfld"] --> N1["package.json"] --> N2["@cliftonc/cfld"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 37 |
| `test/` | 8 |
| `.github/` | 2 |

## Verification targets

Test paths include `test/cert-zone.test.ts`, `test/dns-guard.test.ts`, `test/exec.test.ts`, `test/ready.test.ts`, `test/setup.test.ts`, `test/state-machine.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/cli.ts:49"]
    N0 --> N2["src/cli.ts:63"]
    N0 --> N3["src/cli.ts:123"]
```

## Entry points

Source `cfld/src/cli.ts:49`

```ts
export function splitAtDoubleDash(rawArgv: string[]): {
  argv: string[];
  afterDash: string[];
```

Source `cfld/src/cli.ts:63`

```ts
export function resolveExec(
  afterDash: string[],
  execFlag: string | undefined,
```

Source `cfld/src/cli.ts:123`

```ts
async function main(rawArgv: string[]): Promise<void> {
  // Everything after the first bare `--` is the user's dev command — split it
  // off before parseArgs so its own flags (e.g. `vite --port 3000`) are never
```

## Continue

[First package](02-cliftonc-cfld.md) · [All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
