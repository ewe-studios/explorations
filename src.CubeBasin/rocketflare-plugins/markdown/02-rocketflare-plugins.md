# rocketflare-plugins

The analytics plugin contributes a service, dashboard contracts and cube tools to a host. Its service is a model for connecting application permissions to the query compiler.

Source `rocketflare-plugins/package.json:1`. This page covers `.` at `032711337618`.

## Where the code lives

`scripts/release-plugin.mjs`, `scripts/release-site-nudge.mjs`, `scripts/lib/nudge-lib.mjs`, `scripts/lib/rename-lib.mjs`, `scripts/lib/upgrade-lib.mjs`, `scripts/lib/package-release.mjs`.

Selected declarations and module names in source order include `USAGE`, `pluginTag`, `findPlugin`, `hasPluginSection`, `checkTags`, `isGitCommit`, `commitsAll`, `versionOf`, `versionChange`, `siteReminder`, `hookJson`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["Root"] --> N2["package.json"] --> N3["rocketflare-plugins"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["rocketflare-plugins"] --> N1["Selected code"] --> N2["release-plugin.mjs"]
```

## Source coverage

This directory contains 18 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `scripts/lib/upgrade-lib.mjs` · 42 matches
- `scripts/lib/rename-lib.mjs` · 28 matches
- `scripts/release-plugin.mjs` · 24 matches
- `scripts/lib/package-release.mjs` · 15 matches

## Read the implementation

Source `rocketflare-plugins/scripts/release-plugin.mjs:38`

```mjs
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import {
```

Source `rocketflare-plugins/scripts/release-site-nudge.mjs:17`

```mjs
import { execFileSync } from 'node:child_process'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
```

Source `rocketflare-plugins/scripts/release-plugin.mjs:48`

```mjs
import { compareVersions, noteProblems, parseNote, VERSION_RE } from './lib/upgrade-lib.mjs'

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const abs = p => path.join(REPO_ROOT, p)
```

## Verification

Start with `scripts/tests/release-plugin.test.mjs`.

Declared script names include `release`, `release:check`, `release:test`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](03-rocketflare-plugin-analytics.md)
