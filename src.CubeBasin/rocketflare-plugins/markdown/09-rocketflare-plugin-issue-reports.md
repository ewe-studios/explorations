# @rocketflare/plugin-issue-reports

Adds issue reporting to the host. Count submitted reports separately from attempts.

Source `rocketflare-plugins/plugins/issue-reports/package.json:1`. This page covers `plugins/issue-reports` at `032711337618`.

## Where the code lives

`plugins/issue-reports/src/server.ts`, `plugins/issue-reports/src/ui/index.ts`, `plugins/issue-reports/src/contracts/index.ts`, `plugins/issue-reports/scaffold/apps/web/src/plugins/issue-reports/server.ts`, `plugins/issue-reports/src/public.ts`, `plugins/issue-reports/src/prompts.ts`.

Selected declarations and module names in source order include `issueReportsEngine`, `issueReportsUiEngine`, `ISSUE_REPORTS_ID`, `ISSUE_REPORTS_AGENT_KEY`, `ISSUE_REPORTS_PROMPT_KEY`, `ISSUE_REPORTS_API_ROOT`, `ISSUE_REPORT_DESCRIPTION_MAX`, `ISSUE_REPORT_PAGE_PATH_MAX`, `ISSUE_REPORT_QUESTION_MAX`, `ISSUE_REPORT_TITLE_MAX`, `ISSUE_REPORT_DRAFT_BODY_MAX`, `ISSUE_REPORT_MAX_ROUNDS`, `ISSUE_REPORT_FILE_CHOICE`, `ISSUE_REPORT_KINDS`, `issueReportKindSchema`, `IssueReportKind`.


```mermaid
flowchart TD
    N0["rocketflare-plugins source tree"] --> N1["plugins/issue-reports"] --> N2["package.json"] --> N3["@rocketflare/plugin-issue-reports"]
```

## Dependency boundary

Declared dependencies include `@rocketflare/kit-contracts`, `@rocketflare/kit-sdk`, `react-markdown`, `remark-gfm`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/plugin-issue-reports"] --> N1["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 49 tracked paths outside nested package directories. The index found declarations in 22. The following files have the most matches. Counts include fields and test helpers.

- `plugins/issue-reports/src/services/github.ts` · 28 matches
- `plugins/issue-reports/src/contracts/index.ts` · 28 matches
- `plugins/issue-reports/src/agent/refine.ts` · 16 matches
- `plugins/issue-reports/tests/config/agent.test.ts` · 13 matches

## Read the implementation

Source `rocketflare-plugins/plugins/issue-reports/src/server.ts:11`

```ts
import type { ServerPlugin } from '@rocketflare/kit-sdk/plugin-types'
import { issueReportsAgent } from './agent/refine'
import {
  ISSUE_REPORTS_AGENT_KEY,
```

Source `rocketflare-plugins/plugins/issue-reports/src/ui/index.ts:8`

```ts
import type { UiPlugin } from '@rocketflare/kit-sdk/ui-wiring'
import { issueReportsShared } from '../contracts/index'
import { issueReportsQueryKeys } from './query-keys'
```

Source `rocketflare-plugins/plugins/issue-reports/src/contracts/index.ts:16`

```ts
import type { SharedPlugin } from '@rocketflare/kit-contracts/plugins/types'
import { z } from 'zod'

export const ISSUE_REPORTS_ID = 'issue-reports'
```

## Verification

Start with `plugins/issue-reports/scaffold/apps/web/src/plugins/issue-reports/tests/api/routes/status-order.test.ts`, `plugins/issue-reports/scaffold/apps/web/src/plugins/issue-reports/tests/api/routes/status.test.ts`, `plugins/issue-reports/tests/config/agent.test.ts`, `plugins/issue-reports/tests/config/issue-body.test.ts`.

Declared script names include `typecheck`.

**Integration check.** Resolve `@rocketflare/kit-contracts` in the environment that builds `@rocketflare/plugin-issue-reports`. Record the version before comparing results across deployments.

## Continue

[rocketflare-plugins](00-overview.md) · [Local index](README.md) · [Next chapter](10-rocketflare-plugin-m365.md)
