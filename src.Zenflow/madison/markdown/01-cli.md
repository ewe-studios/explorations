# Install the local application

@zernio/madison lives in `apps/cli`. The release installer checks Docker and hands setup to the downloaded release. The browser can collect remaining settings.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["apps/cli"] --> N0_2["src/main.mjs"]
```

## Trace the boundary

The production dependency list contains no direct @madison package. Check the entry point for the local modules it loads.

`madison/apps/cli/package.json:1`

```json
{
  "name": "@zernio/madison",
  "version": "0.0.0",
  "description": "Madison is an open source AI agent for your Google and Meta ads",
  "keywords": [
    "ai-agent",
```


`madison/apps/cli/src/main.mjs:1`

```mjs
// `madison`: installs Madison from a release, starts it, and opens it in the browser, which asks for the rest (the Zernio key, the
// company name, an Anthropic API key, and what to do with the data of an earlier Madison), or (with --yes) finishes the set-up with
// no browser, for an agent. The work of the install itself is done by the release's own `scripts/setup`: the secrets, the company
// folder, the checks. This program gets the files, checks Docker, and calls it. It never reads or prints `.env`, and a secret
// never goes in a command line.

import { spawnSync } from 'node:child_process'
import { randomUUID } from 'node:crypto'
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import { constants, homedir } from 'node:os'
import { join, resolve } from 'node:path'
import {
  brainIsExample,
  brandProblem,
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** A release selection and a workspace key belong to different stages. Check the chosen installation before diagnosing the first remote query.

`madison/apps/cli/package.json:7`

```json
    "claude",
    "google-ads",
    "marketing-automation",
    "mcp",
    "meta-ads",
    "ppc",
    "self-hosted"
  ],
  "homepage": "https://www.madison.sh",
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Follow an advertising query through Madison](00-overview.md)

Next · [Build the public pages](02-landing.md)
