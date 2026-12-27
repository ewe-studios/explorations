# icelight

Coordinates setup, demo data and Worker deployment. The setup scripts create storage infrastructure outside the request path.

Source `icelight/package.json:1`. This page covers `.` at `901cfdc5e6c8`.

## Reconstruct the resource graph

The bucket and the stream use different naming rules. The setup derives both from a project name. Inventory records whether the named resources exist. A rerun can skip creation for an existing name. Inspect the actual settings before reusing an older deployment.

Source `icelight/scripts/setup/steps/config.ts:27`

```ts
  const underscoreName = projectName.replace(/-/g, '_');
  return {
    bucketName: `${projectName}-data`,
    streamName: `${underscoreName}_events_stream`,
    sinkName: `${underscoreName}_events_sink`,
    pipelineName: `${underscoreName}_events_pipeline`,
```

```mermaid
flowchart TD
    Bucket --> Catalog
    Catalog --> Sink
    Schema --> Stream
    Stream --> Pipeline
    Pipeline --> Sink
    Stream --> Binding
    Binding --> IngestWorker
    Catalog --> Warehouse
    Warehouse --> QueryWorker
    DashboardDatabase --> QueryWorker
    Cache --> QueryWorker
```

The query Worker needs the catalog warehouse for reading. The ingest Worker only needs a path to the stream for writing. Separate their privileges. Check the stream access settings and the selected table before allowing real events.

[Worked example](../../markdown/03-iceberg.md)

## Where the code lives

`scripts/setup/index.ts`, `scripts/reseed/index.ts`, `scripts/teardown/index.ts`, `scripts/setup/core/index.ts`, `scripts/teardown/core/index.ts`, `scripts/shared/components/index.ts`.

Selected declarations and module names in source order include `SetupPhase`, `SetupContext`, `SetupApp`, `ReseedApp`, `NAMESPACE`, `TABLE`, `ReseedOptions`, `ReseedPlan`, `prepareReseed`, `purgeQueryCache`, `waitForEvents`.


```mermaid
flowchart TD
    N0["icelight source tree"] --> N1["Root"] --> N2["package.json"] --> N3["icelight"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["icelight"] --> N1["Selected code"] --> N2["index.ts"]
```

## Source coverage

This directory contains 80 tracked paths outside nested package directories. The index found declarations in 57. The following files have the most matches. Counts include fields and test helpers.

- `scripts/setup/core/types.ts` · 54 matches
- `scripts/teardown/core/types.ts` · 40 matches
- `scripts/setup/core/wrangler.ts` · 27 matches
- `scripts/reseed/App.tsx` · 26 matches

## Read the implementation

Source `icelight/scripts/setup/index.ts:11`

```ts
import React from 'react';
import { render } from 'ink';
import { SetupApp } from './App.js';
```

Source `icelight/scripts/reseed/index.ts:22`

```ts
import React from 'react';
import { render } from 'ink';
import { ReseedApp } from './App.js';
import { NAMESPACE, TABLE, type ReseedOptions } from './steps.js';
```

Source `icelight/scripts/teardown/index.ts:15`

```ts
import React from 'react';
import { render } from 'ink';
import { TeardownApp } from './App.js';
import type { TeardownOptions } from './core/types.js';
```

## Verification

Declared script names include `build`, `dev:ingest`, `dev:query`, `dev:ui`, `build:ui`, `deploy:ingest`, `deploy:query`, `deploy:all`, `launch`, `teardown`, `reseed`, `generate-events`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[icelight](00-overview.md) · [Local index](README.md) · [Next chapter](03-icelight-core.md)
