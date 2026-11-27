# Testing, load, and operations

The server has unit, implementation, conformance, benchmark, and performance suites. The load package measures latency, delivery, and cache headers. Several operational entry points still reference an older `core` package, so local load mode needs correction before use.

## Test commands and environments

The server manifest separates each test class.

| Command | Configuration | Purpose |
|---|---|---|
| `pnpm test` | Implementation configuration | Default implementation suite |
| `pnpm test:unit` | `vitest.unit.config.ts` | Pure functions, middleware, storage helpers, and routing |
| `pnpm test:implementation` | `vitest.implementation.config.ts` | Worker and Durable Object behavior |
| `pnpm conformance` | `vitest.conformance.config.ts` | Official Durable Streams conformance suite |
| `pnpm bench` | `vitest.bench.config.ts` | Microbenchmarks |
| `pnpm perf` | `vitest.performance.config.ts` | Smoke, latency, and extreme stress tests |
| `pnpm test:coverage-all` | Unit and integration coverage | Merge coverage reports |
| `pnpm typecheck` | Three TypeScript projects | Source, unit, and Node script checks |

```json
// packages/server/package.json:30-45
"conformance": "pnpm exec vitest run --config vitest.conformance.config.ts",
"test": "pnpm run test:implementation",
"test:unit": "pnpm exec vitest run --config vitest.unit.config.ts",
"test:coverage": "pnpm exec vitest run --config vitest.unit.config.ts --coverage",
"test:implementation": "pnpm exec vitest run --config vitest.implementation.config.ts",
"test:implementation-coverage": "pnpm exec vitest run --config vitest.integration-coverage.config.ts && pnpm exec nyc report --temp-dir .nyc_output --report-dir coverage-integration --reporter=text --reporter=html --reporter=json-summary --cwd=. --include=src/** --exclude=src/**/*.d.ts --exclude=src/**/types.ts --exclude=src/**/schema.ts",
"test:coverage-all": "pnpm run test:coverage && pnpm run test:implementation-coverage && node scripts/merge-coverage.mjs",
"cov": "pnpm run test:coverage-all && pnpm run coverage",
"coverage": "node scripts/coverage-summary.mjs",
"coverage:unit": "node scripts/coverage-summary.mjs unit",
"coverage:integration": "node scripts/coverage-summary.mjs integration",
"bench": "pnpm exec vitest bench --config vitest.bench.config.ts",
"perf": "pnpm exec vitest run --config vitest.performance.config.ts",
"typecheck": "pnpm exec tsc -p tsconfig.src.json --noEmit && pnpm exec tsc -p tsconfig.unit.json --noEmit && pnpm exec tsc -p tsconfig.node.json --noEmit",
"openapi": "tsx scripts/generate-openapi.ts",
"generate-client": "tsx scripts/generate-openapi.ts && pnpm --filter @durable-streams-cloudflare/estuary-client run generate",
```

The implementation tests use Cloudflare's Vitest Worker pool. This runs code with Worker and Durable Object behavior rather than ordinary Node.js mocks. The development dependency is pinned to a specific package preview build. Conformance uses `@durable-streams/server-conformance-tests` version `^0.2.1`.

## Test inventory

The explored tree contains 75 `*.test.ts` files under `packages/server/test`. A text scan finds 1,099 `describe`, `it`, or `test` declarations. That number includes suites and is not a test-case count.

| Area | Coverage represented by files |
|---|---|
| Edge | Cache behavior, reader keys, entity tags, and tail cache headers |
| Streams | Create, append, close, delete, offsets, JavaScript Object Notation, producers, and concurrency |
| Long polls | Data, waiting, pre-cache, timestamps, deletion, and handler behavior |
| Realtime | Binary, line endings, lifecycle, multiple chunks, restart, and WebSocket delivery |
| Rotation | Alignment, segment rotation, retained operations, and truncated R2 data |
| Estuary | Subscribe, unsubscribe, read, delete, publish, inline fan-out, and queue fan-out |
| Unit middleware | Authentication, authorization support, Cross-Origin Resource Sharing, and coalescing |
| Unit protocol | Errors, expiry, headers, offsets, producers, body validation, close, and cursors |
| Unit storage | Segment encoding, hot reads, message reads, and write timestamps |
| Performance | Smoke, extreme stress, and latency |

Randomized invariant tests supplement concrete examples. Restart tests exercise object reconstruction. Fault-injection hooks force compaction, count operations, age producer state, and truncate the latest R2 segment. These hooks are exposed on the service-binding object interface and are not public protocol routes.

```mermaid
flowchart TD
    U[Unit tests] --> P[Pure protocol and storage helpers]
    I[Implementation tests] --> W[Worker and Durable Object runtime]
    C[Conformance tests] --> X[External protocol expectations]
    B[Benchmarks] --> M[Micro performance]
    S[Stress and performance] --> L[Latency and resource behavior]
    P --> R[Combined correctness evidence]
    W --> R
    X --> R
    M --> O[Operational evidence]
    L --> O
```

The test worker has a fan-out helper that writes `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. Production fan-out writes the `X-` forms. The production header mismatch therefore needs a direct regression test through `fanoutToSubscribers` and the real append parser. Existing helper coverage is not sufficient proof.

## Coverage and release checks

The root `test:all` task combines type-checking, format checks, lint, unit tests, conformance, package tests, and administration tests. It references absent `core` and `subscription` package paths at this commit. Run package-level commands directly until the root task is repaired.

The explored commit publishes server Drizzle migrations. The server package `files` list includes `src/` and `drizzle/`. This is necessary because runtime schema initialization imports migration content. A package check should verify that those files exist after publication.

OpenAPI generation and client generation are separate from tests. A release check should regenerate both and detect unexpected differences. The generated client's extra estuary `POST` shows why route-schema comparison matters.

This exploration did not execute the source test suites. It analyzed test files and configuration. The document does not claim a passing test run.

## Load runner modes

`packages/loadtest/src/run.ts` supports local and distributed modes. Distributed mode uses a deployed load-test Worker for readers. The orchestrator creates streams and writes messages. Reader connections spread across the selected streams.

| Option | Default | Meaning |
|---|---:|---|
| `--project-id` | `loadtest` | Project used in stream paths and tokens |
| `--clients` | 100 | Total reader connections |
| `--streams` | 10 | Streams across readers and writers |
| `--sse-ratio` | 1.0 | Fraction using Server-Sent Events instead of long polls |
| `--write-interval` | 1000 milliseconds | Delay between writes per stream |
| `--duration` | 300 seconds | Test duration |
| `--ramp-up` | 10 seconds | Client connection stagger |
| `--msg-size` | 256 bytes | Approximate message size |
| `--url` | None | Reader endpoint, commonly CDN-proxied |
| `--write-url` | Reader endpoint | Optional direct write endpoint |
| `--worker-url` | None | Enables distributed readers when supplied |
| `--secret` | None | Optional signing secret |

```ts
// packages/loadtest/src/run.ts:66-81
const { values: args } = parseArgs({
  args: rawArgs,
  options: {
    url: { type: "string" },
    "write-url": { type: "string" },
    "worker-url": { type: "string" },
    "project-id": { type: "string", default: "loadtest" },
    secret: { type: "string" },
    clients: { type: "string", default: "100" },
    streams: { type: "string", default: "10" },
    "sse-ratio": { type: "string", default: "1.0" },
    "write-interval": { type: "string", default: "1000" },
    duration: { type: "string", default: "300" },
    "ramp-up": { type: "string", default: "10" },
    "msg-size": { type: "string", default: "256" },
  },
```

The writer body contains time, sequence, stream index, and payload. Write latency records success or error. Read tokens use scope `read` and outlive the test by 300 seconds. Write tokens use scope `write` and a 7,200-second lifetime.

Local mode sets `CORE_CWD` to `packages/core`. That directory is absent. Its Wrangler command therefore targets an older layout. Distributed mode can target current deployed endpoints without that local directory.

```mermaid
flowchart LR
    O[Load orchestrator] -->|Create and append| W[Direct write Worker]
    O -->|Start readers| L[Load-test Worker]
    L -->|Server-Sent Events and long polls| C[CDN or reader endpoint]
    C --> S[Server Worker]
    W --> S
    L --> M[Latency, delivery, and cache summaries]
    O --> M
```

## Metrics collection

Operation metrics track count, errors, total time, minimum, maximum, and a reservoir of at most 10,000 latency samples. Summaries include average, minimum, maximum, and the 50th, 90th, and 99th percentiles. Delivery metrics use the same reservoir approach without operation errors.

```ts
// packages/loadtest/src/metrics.ts:21-39
const MAX_SAMPLES = 10_000;

export function recordSuccess(m: OpMetrics, ms: number) {
  m.count++;
  m.totalMs += ms;
  if (ms < m.minMs) m.minMs = ms;
  if (ms > m.maxMs) m.maxMs = ms;
  if (m.samples.length < MAX_SAMPLES) {
    m.samples.push(ms);
  } else {
    const idx = Math.floor(Math.random() * m.count);
    if (idx < MAX_SAMPLES) m.samples[idx] = ms;
  }
}

export function recordError(m: OpMetrics) {
  m.count++;
  m.errors++;
}
```

Reservoir sampling bounds memory during long runs. Percentiles describe the sample, not every request. Cache statistics count header strings, including a `(none)` bucket. Distributed summaries include received events, batches, errors, cache headers, offsets, points of presence, and delivery latency.

## CDN diagnosis

`diagnose-cdn.ts` tests concurrent historical reads and concurrent long polls. Defaults are ten concurrent requests, zero stagger, and three rounds. It prints status, `cf-cache-status`, `x-cache`, elapsed time, next offset, and cursor. It also counts unique offsets and cursors.

```ts
// packages/loadtest/src/diagnose-cdn.ts:23-37
const rawArgs = process.argv.slice(2).filter((a) => a !== "--");

const { values: args } = parseArgs({
  args: rawArgs,
  options: {
    url: { type: "string" },
    "project-id": { type: "string", default: "loadtest" },
    secret: { type: "string" },
    concurrency: { type: "string", default: "10" },
    stagger: { type: "string", default: "0" },
    rounds: { type: "string", default: "3" },
  },
  strict: true,
  allowPositionals: false,
});
```

The tool creates a stream and writes three initial messages. It primes a historical read, waits 200 milliseconds, and fires concurrent requests. It then bootstraps a long-poll cursor. Each later round fires a write after 500 milliseconds while concurrent long polls wait. The first successful response advances the next round's offset and cursor.

These results test behavior, not price. Compare them with account request, duration, row, and R2 metrics. [Cloudflare cost controls](10-cloudflare-cost-controls.md) lists the required measurements.

## Operational checks

Before deployment, reconcile class names and stale package templates. Verify registry privacy, administration protection, R2 lifecycle policy, and queue dead-letter handling. After deployment, monitor structured logs and Analytics Engine. Note that inline fan-out and queue-send metrics are incomplete, so dashboard absence is not proof of inactivity.

**Aha:** The load tools separate the write endpoint from the reader endpoint. This allows writers to bypass the CDN while readers exercise the cache path. A cache hit on reads then cannot be confused with a cache hit on writes.

## Related documents and next step

Read [Administration and demonstration](13-admin-and-demonstration.md) for metric consumers. [Cloudflare cost controls](10-cloudflare-cost-controls.md) turns load results into resource questions. Continue to [Critical assessment](15-critical-assessment.md) for limitations found across source and tests.

## Next document

Continue to [Critical assessment](15-critical-assessment.md).
