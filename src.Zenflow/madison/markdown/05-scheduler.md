# Start the timed worker

@madison/scheduler lives in `apps/scheduler`. The Node scheduler constructs a runtime and timers. Its Zernio client selection belongs to the scheduler process.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["apps/scheduler"] --> N0_2["src/node.ts"]
```

## Trace the boundary

The manifest declares these internal dependencies. @madison/config, @madison/core, @madison/errors, @madison/jobs.

`madison/apps/scheduler/package.json:1`

```json
{
  "name": "@madison/scheduler",
  "version": "0.0.0",
  "private": true,
  "description": "Runs Madison's sweeps and chat routines on a timer in a Node process (src/node.ts). It imports packages/core through the @madison/core/* path alias.",
  "scripts": {
```


`madison/apps/scheduler/src/node.ts:190`

```ts
function zernioClients(
  runtime: SchedulerRuntime,
  processEnv: NodeJS.ProcessEnv,
): () => Promise<{ client: ZernioApi } | { missing: string }> {
  const clientOf = (key: string) => registerZernioReads({ ...runtime.env, ZERNIO_STAFF_API_KEY: key });
  if (envZernioKey(processEnv)) {
    const client = clientOf(runtime.env.ZERNIO_STAFF_API_KEY);
    return async () => ({ client });
  }
  let current: { key: string; client: ZernioApi } | null = null;
  return async () => {
    const { source } = await runtime.withDb((db) => loadZernioKey(() => db, processEnv));
    const key = zernioApiKey(processEnv);
    if (!key)
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** The ZernFlow scheduled_jobs table cannot establish that a Madison timer ran. Inspect the Madison schedule and process separately.

`madison/apps/scheduler/package.json:7`

```json
    "cloud:bundle": "wrangler deploy --dry-run --outdir .wrangler/bundle",
    "start": "exec node --import tsx src/node.ts",
    "cloud-adopt": "node --import tsx src/cloud-adopt.ts",
    "rotate-keys": "node --import tsx src/rotate-keys.ts",
    "sync-rules": "node --import tsx src/sync-rules.ts",
    "test": "vitest run",
    "typecheck": "tsc --noEmit"
  },
  "dependencies": {
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Place the agent service](04-server.md)

Next · [Share a tool definition](06-chat-tools.md)
