# Reading and verifying the Pi source

The [exploration](exploration.md) is pinned to the local checkout of earendil-works/pi at `d5c6ac060b`. The [source map](markdown/06-inventory.md) is derived from tracked files at that revision. The old third-party notes are preserved separately from current implementation claims.

## Source setup

The installed terminal CLI requires Node 22.19 or later. Use Node 26.15.1 or later for Roam development at this revision. The page needs the Navigation API. For a disposable source setup use the upstream sequence in `apps/roam/docs/developing.md` from the Pi repository.

```bash
npm ci --ignore-scripts
npm run hydrate:model-data
npm run build
(cd packages/env && npm run build:daemon)
```

The daemon build uses Cargo. It is optional for [Node-only local operations on non-Windows hosts](markdown/14-env-mcp.md). A released daemon directory can instead be selected with `PI_ROAM_PI_ENV_DAEMONS`. The root `npm run build:offline` uses existing model data. For a separate named instance from source, run the following from the Pi root. Treat the resulting owner link as a credential.

```bash
node --conditions=source --disable-warning=ExperimentalWarning apps/roam/src/bin.ts start --pi dev
node --conditions=source --disable-warning=ExperimentalWarning apps/roam/src/bin.ts paths --pi dev
node --conditions=source --disable-warning=ExperimentalWarning apps/roam/src/bin.ts status --pi dev
node --conditions=source --disable-warning=ExperimentalWarning apps/roam/src/bin.ts stop --pi dev
```

Roam separates configuration, data, logs and cache. On macOS look under `~/.config/pi/server/dev` and `~/Library/Application Support/Pi/pis/dev` for configuration and data. Linux follows XDG roots. `--dir` combines these locations. Use `pi-roam config check` for configuration problems and `pi-roam plugin list` for active plugins.

## Test the boundaries

Run `npm run check` for repository checks. After building, use `./test.sh` with rg and fd available for the package suite with credentials isolated. Raw root npm tests can contact providers when credentials are present. Pi TUI uses Node's test runner. Pi evals separates host cases from paired documentation comparisons in containers.

```bash
./test.sh scripts/test-suite.sh durable
./test.sh scripts/test-suite.sh chord
(cd apps/roam && npm test -- plugins/sessions/test/agent-conversation.test.ts plugins/harness/test/runtime.test.ts)
```

Roam has its own runner. It supports real database server tests, scripted-model agents, Chromium component tests and full pages with `PI_ROAM_BROWSER_TESTS=1`. Native tests live in `apps/roam-mac/AppTests`, `UITests` and PiKit, and `apps/roam-windows/Pi.Core.Tests` and `Pi.UITests`.

| Question | Source evidence under test directories |
| --- | --- |
| Can a view advance ahead of disk? | Durable `harness-deferred-progress.test.ts` and `harness-group-commit.test.ts` |
| What happens after losing a provider response? | Durable `harness-generation-recovery.test.ts` and `harness-restart-failure.test.ts` |
| Does a repeated nested call redo its side effect? | Durable `harness-nested-tools-restart.test.ts` and `codemode-park-restart.test.ts` |
| Can two readers share a transcript? | Roam sessions `agent-conversation.test.ts` and Durable `conversation-transcript.test.ts` |
| Who restarts a worker? | Roam sessions `start-pass.test.ts`, `reporter.test.ts` and Roam `test/worker-sleep.test.ts` |
| Can a harness reload under an open page? | Roam harness `sessions-reload.test.ts` and `runtime.test.ts` |

## Check telemetry across processes

Run this from the Pi checkout using Node with TypeScript support. It exercises the real child process from the propagation tests without a running Roam server, model account or telemetry exporter.

```bash
node --input-type=module <<'JS'
import assert from "node:assert/strict"
import { execFileSync } from "node:child_process"
import { InMemoryTelemetryContext } from "./packages/telemetry/src/index.ts"

const ctx = new InMemoryTelemetryContext()
const carrier = await ctx.startSpan({ name: "caller" }, span => ctx.inject(span))
const output = execFileSync(process.execPath, [
  "packages/telemetry/test/propagation-worker.ts", JSON.stringify(carrier)
], { encoding: "utf8" })
const spans = JSON.parse(output)
assert.equal(spans.length, 1)
assert.deepEqual(spans[0].parentContext, carrier)
assert.equal(spans[0].parentId, null)
assert.notDeepEqual(spans[0].context, carrier)
JS
```

A successful run exits silently. The child can identify its remote parent even though its own recorder has no local parent ID. This checks the package’s propagation mechanism. To determine whether a specific Roam request uses it, follow the [instrumentation and Session Info walkthrough](markdown/15-models-telemetry.md).

## Refresh this guide

From the explorations root, use `python3 src.pi/inventory.py /Volumes/MacSSD/GitSources/src.pi-ai/pi` and `python3 src.pi/build.py`. The inventory script reads the revision in the exploration frontmatter. When updating that revision, review the source links and revisit the window bounds, worker idle behavior, plugin requirements and replay rules. The commands in the earlier sections are upstream verification recipes, separate from building the guide.
