# @rocketflare/kit-examples

Provides example features such as employee leave for host integration tests.

Source `rocketflare/packages/kit-examples/package.json:1`. This page covers `packages/kit-examples` at `9d7205085f79`.

## Where the code lives

`packages/kit-examples/src/example-hr/web/index.ts`, `packages/kit-examples/src/example-hr/shared/index.ts`, `packages/kit-examples/src/example-sales/cli/index.ts`, `packages/kit-examples/src/example-sales/web/index.ts`, `packages/kit-examples/src/example-agents/web/index.ts`, `packages/kit-examples/src/example-sales/shared/index.ts`.

Selected declarations and module names in source order include `exampleHr`, `EXAMPLE_HR_ID`, `EXAMPLE_HR_FLAG`, `EXAMPLE_LEAVE_SUBJECT`, `EXAMPLE_LEAVE_APPROVED_EVENT`, `EXAMPLE_HR_POLICY_SOURCE`, `EXAMPLE_HR_POLICY_TITLE_MAX`, `EXAMPLE_HR_POLICY_TEXT_MAX`, `createHrPolicySchema`, `CreateHrPolicy`, `hrPolicyIngestResponseSchema`, `HrPolicyIngestResponse`, `EXAMPLE_HR_LEAVE_ENTITY`, `EXAMPLE_HR_AVAILABILITY_TOOL`, `EXAMPLE_HR_POLICY_SEARCH_TOOL`, `EXAMPLE_LEAVE_REASON_MAX`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-examples"] --> N2["package.json"] --> N3["@rocketflare/kit-examples"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-sdk`.

Other manifests here that declare this name include `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-sdk`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/kit-testkit"] --> N1["@rocketflare/kit-examples"] --> N2["@rocketflare/kit-cli"]
```

## Read the implementation

Source `rocketflare/packages/kit-examples/src/example-hr/web/index.ts:14`

```ts
import {
  EXAMPLE_HR_FLAG,
  EXAMPLE_HR_ID,
  EXAMPLE_LEAVE_SUBJECT,
```

Source `rocketflare/packages/kit-examples/src/example-hr/shared/index.ts:17`

```ts
import { paginatedResponse, paginationQuerySchema } from '@rocketflare/kit-contracts/pagination'
import type { SharedDomain } from '@rocketflare/kit-contracts/plugins/types'
import type { FeatureDefinition } from '@rocketflare/kit-contracts/registry/features'
import { z } from 'zod'
```

Source `rocketflare/packages/kit-examples/src/example-hr/web/index.ts:20`

```ts
import { requireFeature } from '@rocketflare/kit-sdk/auth'
import { defineDomain } from '@rocketflare/kit-sdk/domain'
import { exampleHrRouter } from './server/routes'
import { seed, seedDemo } from './server/seed'
```

## Verification

Start with `packages/kit-examples/src/example-sales/cli/index.test.ts`, `packages/kit-examples/tests/example-agents/api/agent-recordings.test.ts`, `packages/kit-examples/tests/example-agents/api/agent-replay.test.ts`, `packages/kit-examples/tests/example-agents/api/recordings/research-topic-onboarding.json`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/kit-testkit` when changing `@rocketflare/kit-examples`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](13-rocketflare-kit-integrations.md)
