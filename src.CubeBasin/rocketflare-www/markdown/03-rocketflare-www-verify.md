# rocketflare-www-verify

The release pass's own tools (CLAUDE.md, "The full pass"). Not part of the site: the root npm install and CI never install these; lib.mjs runs `npm ci` here on first use.

Source `rocketflare-www/scripts/verify/package.json:1`. This page covers `scripts/verify` at `9d6636c26c78`.

## Where the code lives

`scripts/verify/lib.mjs`, `scripts/verify/og.mjs`, `scripts/verify/axe.mjs`, `scripts/verify/checks.mjs`, `scripts/verify/lighthouse.mjs`.

Selected declarations and module names in source order include `MODULES`, `AXE`, `LIGHTHOUSE`, `CHROME`, `BASE`, `puppeteer`, `launch`, `open`, `sleep`.


```mermaid
flowchart TD
    N0["rocketflare-www source tree"] --> N1["scripts/verify"] --> N2["package.json"] --> N3["rocketflare-www-verify"]
```

## Dependency boundary

Declared dependencies include `axe-core`, `lighthouse`, `puppeteer-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["rocketflare-www-verify"] --> N1["axe-core"]
```

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `scripts/verify/lib.mjs` · 11 matches
- `scripts/verify/lighthouse.mjs` · 4 matches
- `scripts/verify/og.mjs` · 3 matches
- `scripts/verify/checks.mjs` · 3 matches

## Read the implementation

Source `rocketflare-www/scripts/verify/lib.mjs:10`

```mjs
import { createRequire } from 'node:module'
import { execFileSync } from 'node:child_process'
import { existsSync, mkdtempSync } from 'node:fs'
import { tmpdir } from 'node:os'
```

Source `rocketflare-www/scripts/verify/og.mjs:8`

```mjs
import { launch, open, sleep } from './lib.mjs'

const browser = await launch()
const page = await open(browser, '/og/', { width: 1200, height: 630, dsf: 1, theme: 'day' })
```

Source `rocketflare-www/scripts/verify/axe.mjs:8`

```mjs
import { AXE, launch, open } from './lib.mjs'

const pages = process.argv.slice(2).length
	? process.argv.slice(2)
```

## Verification

**Integration check.** Resolve `axe-core` in the environment that builds `rocketflare-www-verify`. Record the version before comparing results across deployments.

## Continue

[rocketflare-www](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
