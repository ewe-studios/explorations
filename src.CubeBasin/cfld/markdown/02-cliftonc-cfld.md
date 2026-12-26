# @cliftonc/cfld

Zero-token, persistent Cloudflare tunnel CLI for local dev — same public HTTPS URL every run.

Source `cfld/package.json:1`. This page covers `.` at `8ae1e366a610`.

## Where the code lives

`src/cli.ts`, `tsup.config.ts`, `src/core/dns.ts`, `src/core/cert.ts`, `src/core/port.ts`, `src/ui/output.ts`.

Selected declarations and module names in source order include `CliFlags`, `splitAtDoubleDash`, `resolveExec`, `existingCnameTarget`, `cfargoTunnelUuid`, `CertToken`, `certExists`, `readCertToken`, `certHasZone`, `certZoneName`.


```mermaid
flowchart TD
    N0["cfld source tree"] --> N1["Root"] --> N2["package.json"] --> N3["@cliftonc/cfld"]
```

## Dependency boundary

Declared dependencies include `@clack/prompts`, `boxen`, `ink`, `picocolors`, `react`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@cliftonc/cfld"] --> N1["@clack/prompts"]
```

## Read the implementation

Source `cfld/src/cli.ts:1`

```ts
import { parseArgs } from "node:util";
import { readFileSync, realpathSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
```

Source `cfld/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/cli.ts"],
```

Source `cfld/src/core/dns.ts:1`

```ts
import { resolveCname } from "node:dns/promises";

/**
 * Best-effort DNS-ownership check used to guard `--overwrite-dns` from silently
```

## Verification

Start with `test/cert-zone.test.ts`, `test/dns-guard.test.ts`, `test/exec.test.ts`, `test/ready.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `prepublishOnly`.

**Integration check.** Resolve `@clack/prompts` in the environment that builds `@cliftonc/cfld`. Record the version before comparing results across deployments.

## Continue

[cfld](00-overview.md) · [Local index](README.md) · [Next chapter](01-architecture.md)
