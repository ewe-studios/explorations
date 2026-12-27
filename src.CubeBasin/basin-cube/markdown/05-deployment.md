# Distinguish a successful deployment from a visible event

The task runner builds two applications. One is local to this repository. The other comes from a separate clone of Icelight. A green booking test cannot prove that the historical application has ingested anything.

## Resolve the configuration before starting

Source `basin-cube/mise.toml:51`

```toml
[env]
# This repo's Worker (the app component), in workers/app
APP_DIR = "workers/app"
APP_NAME = "basin-cube"                                       # the Worker and its D1 database; workers/app/wrangler.jsonc must match
WORKER_PORT = "latest"                                          # app:dev
WORKER_URL = "http://localhost:{{env.WORKER_PORT}}"
WORKER_TEST_PORT = "latest"                                     # app:test's temporary Worker, so it works next to app:dev
```

The checkout sets WORKER_PORT and WORKER_TEST_PORT to the string latest. These are port settings. They must resolve to distinct available numeric ports before the local server and temporary test server can run. The development task passes the string directly to Wrangler. The test task builds an address from the second value. The documentation cannot assume the development port is 8787 just because the Vite fallback uses that number.

Source `basin-cube/mise-tasks/app/dev:7`

```sh
set -euo pipefail
if [ "${usage_ui:-false}" = "true" ]; then exec aube exec vite; fi
exec aube exec wrangler dev --port "$WORKER_PORT"
```

For a local evaluation choose two free numeric ports, for example 8787 and 8788. Confirm WORKER_URL resolves to the address of the first. Keep the UI server at 5173 unless the local setup changes it. Confirm the resolved URL before running a query. If the metadata helper fails, inspect the process and address first.

Source `basin-cube/mise-tasks/app/.helpers.sh:12`

```sh
# Exits with a hint unless a cube Worker answers at the given URL.
require_worker() {
  curl -sf -o /dev/null "$1/cubejs-api/v1/meta" || { echo "No Worker at $1. Start it with: mise run app:dev" >&2; exit 1; }
}
```

The helper requires a response from the metadata endpoint. It does not check the schema. A successful metadata request confirms the server answers on that path. It cannot establish that seed rows exist or that the expected version is running.

Source `basin-cube/mise-tasks/app/query:6`

```sh
#USAGE flag "--org <org>" default="remy" help="Organisation to ask as: remy, org-a or org-b"
set -euo pipefail
. "$(dirname "$0")/.helpers.sh"
require_worker "$WORKER_URL"
curl -sS -X POST "$WORKER_URL/cubejs-api/v1/load" -H 'content-type: application/json' \
  -H "x-organisation-id: ${usage_org}" -d "{\"query\":${usage_json}}" | jq '.results[0].data // .'
```

The command-line query takes a serialized query and wraps it. Give it the inner query only. Its organization flag defaults to remy. The output filter displays the first result’s rows or the complete response when that lookup fails. Check the response status separately when automating this command.

## Build and test boundaries

```mermaid
flowchart TD
    A["app setup"] --> B["Local D1 migration"]
    B --> C["Vite build"]
    C --> D["Type check"]
    D --> E["Node fixture checks"]
    E --> F["Temporary Worker"]
    F --> G["Network fixture checks"]
    H["Icelight setup"] --> I["Pinned clone"]
    I --> J["Separate package and UI build"]
```

Source `basin-cube/mise-tasks/app/setup:6`

```sh
#USAGE flag "--latest" help="First upgrade every package past its range to its newest release (aube update --latest). aube holds back anything published in the last 24 hours or that lost its trusted-publisher proof. Run 3:test after"
set -euo pipefail
if [ "${usage_latest:-false}" = "true" ]; then aube update --latest; fi
aube install
# CI=1 only answers wrangler's "continue?" prompt. Don't set it for aube: it turns shared folders off.
CI=1 aube exec wrangler d1 migrations apply "$APP_NAME" --local
```

The setup step installs dependencies and applies migrations locally. The optional latest switch requests a dependency update. Leave it off when reproducing the pinned proof. A comparison after upgrading needs a new dependency record.

Source `basin-cube/mise-tasks/app/build:5`

```sh
#MISE dir="{{env.APP_DIR}}"
#MISE depends=["app:setup"]
#MISE sources=["ui/index.html", "ui/src/**/*", "vite.config.ts", "aube-lock.yaml"]
#MISE outputs=["ui/dist/index.html"]
set -euo pipefail
aube exec vite build
```

The build task depends on setup. It tracks interface sources and the lock file as inputs. The output is a static entry document. A server-only change need not change that file. A fresh static build can coexist with a stale running Worker.

Source `basin-cube/mise-tasks/app/test:11`

```sh
if [ "${usage_prod:-false}" = "true" ]; then
  url="$WORKER_PROD_URL"
elif [ "${usage_dev:-false}" = "true" ]; then
  url="$WORKER_URL"
  require_worker "$url"
else
  echo "== types";          aube exec tsc -p .
  echo "== checks in Node"; aube exec tsx test/checks.ts
  # A temporary Worker, stopped when this task exits.
  url="http://localhost:$WORKER_TEST_PORT"
  log=.wrangler/app-test.log
  aube exec wrangler dev --port "$WORKER_TEST_PORT" > "$log" 2>&1 &
  pid=$!
```

The production and development switches select existing addresses. The default path checks types and runs the fixture before starting the temporary Worker. The script polls metadata for readiness. Its exit trap stops the process. A startup timeout has different corrective action from a failed total. Inspect the worker log before changing a test expectation.

Source `basin-cube/mise.toml:79`

```toml
description = "Build everything: app (its UI), icelight (its packages and UI), then docs (the generated task reference)"
run = [{ task = "app:build" }, { task = "icelight:build" }, { task = "docs:build" }]

[tasks."3:test"]
description = "Every test that needs no deployment: app (types, 7 checks in Node, 7 in a temporary Worker), docs (up to date, no broken links), then tools (nothing comes from your machine's own mise config)"
run = [{ task = "app:test" }, { task = "docs:test" }, { task = "tools:test" }]
```

Phase 3 runs application checks, documentation checks and tool checks. The Icelight integration test is a separate task. It posts data to configured endpoints. Never run it against a customer warehouse as a harmless read.

## Pin the second checkout

Source `basin-cube/mise.toml:59`

```toml
# cliftonc's icelight, cloned unchanged into workers/icelight
ICELIGHT_DIR = "workers/icelight"
ICELIGHT_REF = "901cfdc"
```

Source `basin-cube/mise-tasks/icelight/setup:5`

```sh
set -euo pipefail
[ -d "$ICELIGHT_DIR" ] || git clone -q https://github.com/cliftonc/icelight "$ICELIGHT_DIR"
git -C "$ICELIGHT_DIR" fetch -q origin
git -C "$ICELIGHT_DIR" checkout -q "$ICELIGHT_REF"
cd "$ICELIGHT_DIR"
pnpm install --frozen-lockfile
```

Setup clones into workers/icelight when absent. It fetches and selects the configured revision, installs the workspace from its frozen lock and installs the query interface separately. The short reference matches the start of the Icelight revision recorded by this exploration. A sibling directory named icelight is not consulted by the deployment script.

A change made in that sibling will not enter a deployment unless the selected clone contains it. Record the actual commit inside workers/icelight, the workspace lock and the interface lock together. The live app has its own lock. Cross-check all three before diagnosing a client version mismatch.

## Know what deployment mutates

Source `basin-cube/mise-tasks/app/deploy:8`

```sh
db_id() { aube exec wrangler d1 list --json 2>/dev/null | jq -r '.[] | select(.name == env.APP_NAME) | .uuid'; }
id=$(db_id)
if [ -z "$id" ]; then
  aube exec wrangler d1 create "$APP_NAME" > /dev/null
  id=$(db_id)
  echo "created D1 database $APP_NAME ($id)"
fi
sed -i '' -E "s/\"database_id\": \"[^\"]*\"/\"database_id\": \"$id\"/" wrangler.jsonc
CI=1 aube exec wrangler d1 migrations apply "$APP_NAME" --remote
aube exec wrangler deploy
```

The booking deploy task looks up the remote database by name. If missing it creates one. It then rewrites the database identifier in the Worker configuration, applies remote migrations and deploys. This sequence changes the checkout and the target account. A failure after the migration can leave a newer database under the previous Worker. Check migration compatibility before retrying.

The Icelight deployment creates a separate graph of resources. The helper uses the project name to derive resources, checks existing objects, attempts creation and checks again. It refuses to proceed with missing required resources. The catalog supplies the warehouse name. The stream identifier configures the write Worker. The warehouse, cache and dashboard database configure the query Worker.

Source `basin-cube/mise-tasks/icelight/.deploy.mts:37`

```mts
const resources = await checkExistingResources(config)
const missing = Object.entries(getResourcesNeeded(resources))
  .filter(([name, needed]) => name.startsWith('needs') && needed)
  .map(([name]) => name.slice('needs'.length))
if (missing.length) fail(`still missing after creating: ${missing.join(', ')}`)
const catalog = (await getCatalogInfo(config.bucketName)) ?? fail(`no Basin Catalog on bucket ${config.bucketName}`)
console.log(`   all present; warehouse ${catalog.warehouseName}`)
```

The deployment can seed thirty days of demonstration activity. The no-seed option controls that initial action. The scheduled handler is part of the query Worker configuration. Disable the schedule separately when preparing a private environment. The two operations have different lifetimes.

Source `basin-cube/mise-tasks/icelight/deploy:9`

```sh
load_secrets "$@"
here=$(cd "$(dirname "$0")" && pwd)
write_icelight_env
seed=true
[ "${usage_no_seed:-false}" = "true" ] && seed=false
(cd "$ICELIGHT_DIR" && ICELIGHT_SEED=$seed as_wrangler_login pnpm exec tsx "$here/.deploy.mts")
```

## Why the smoke test can pass too early

```mermaid
sequenceDiagram
    participant T as Integration task
    participant I as Ingest Worker
    participant S as Sink
    participant Q as Query Worker
    T->>I: Send Proof Check
    I->>S: Submit through stream binding
    I-->>T: Send acknowledged
    T->>Q: Count all events since 2000
    Q-->>T: Existing count greater than zero
    Note over T,Q: Test can pass here
    Note over S,Q: The new row can become visible later
```

Source `basin-cube/mise-tasks/icelight/test:6`

```sh
. "$ICELIGHT_DIR/.env"
curl -sS -X POST "$ICELIGHT_INGEST_URL/v1/track" -H "Authorization: Bearer $ICELIGHT_INGEST_TOKEN" \
  -H 'content-type: application/json' -d '{"userId":"basin-cube","event":"Proof Check"}' | jq -c .
# Through his cube API, as his UI and MCP query. A range ending now is a new query every run, so his KV cache can't serve it.
now=$(date -u +%Y-%m-%dT%H:%M:%S)
count=$(curl -sS -X POST "$ICELIGHT_QUERY_URL/cubejs-api/v1/load" -H 'content-type: application/json' \
  -d "{\"query\":{\"measures\":[\"Events.count\"],\"timeDimensions\":[{\"dimension\":\"Events.timestamp\",\"dateRange\":[\"2000-01-01T00:00:00\",\"$now\"]}]}}" \
  | jq -r '.results[0].data[0]["Events.count"] // "none"')
echo "events through his cube API: $count"
[ "$count" != none ] && [ "$count" -gt 0 ] || { echo "no events yet; they show after the next sink roll, about 2 minutes" >&2; exit 1; }
```

The task writes one event and asks for the count of events across a broad range. It compares the resulting count with zero. A table containing yesterday’s sample already satisfies the condition. The end time changes between invocations. That can change a cache key. It does not prove the new event entered a committed Iceberg snapshot.

**Key insight.** A positive result proves a readable population in the selected range. It does not identify the latest write. The query also lacks a viewer bearer header. An installation that requires API_TOKEN needs an authenticated reader for this test.

For a stronger proof, use an isolated deployment. Generate an opaque message identifier before sending. Record the expected tenant and receipt window. Check the response status and accepted count. Poll a bounded query for that exact identifier with an authorized reader. Count the number of matches. Zero before the deadline means pending. Zero after the deadline needs investigation. More than one indicates repeated delivery. One matching row with the wrong tenant is an isolation failure. Check a second tenant cannot read it.

Separate acceptance latency, first direct visibility and first chart visibility. Retain those measurements alongside the tested revisions. Stop polling at a declared deadline. An unbounded retry can turn a missing event into an expensive query loop.

## Recovery scope

A status command can distinguish reachability from missing services. It cannot certify completeness. Local cleanup removes generated files and local state. The teardown phase removes deployed resources. Neither is an ordinary remedy for a stale chart. Before considering removal, verify account ownership and preserve every required historical record.

## Continue

[Icelight delivery](../../icelight/markdown/08-delivery.md) · [Booking fixture](04-fixtures.md) · [Local index](README.md)
