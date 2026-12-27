# @launch/cli

Launch kit command-line interface (login via browser → API key, whoami, tenant-scoped commands)

Source `rocketflare-launch/apps/cli/package.json:1`. This page covers `apps/cli` at `64f8d882090a`.

## Where the code lives

`apps/cli/src/cli.ts`, `apps/cli/src/plugins/index.ts`, `apps/cli/src/plugins/analytics/index.ts`, `apps/cli/vitest.config.ts`, `apps/cli/src/api.ts`, `apps/cli/src/auth.ts`.

Selected declarations and module names in source order include `CLI_PLUGINS`, `cliPlugins`, `runAnalyticsPagesList`, `runAnalyticsCheckFacts`, `runAnalyticsRefreshFacts`, `AnalyticsSeams`, `runAnalyticsPageShow`, `AnalyticsPageCreateOptions`, `runAnalyticsPageCreate`, `AnalyticsPageUpdateOptions`, `runAnalyticsPageUpdate`, `AnalyticsPageVisibilityOptions`, `runAnalyticsPageVisibility`, `runAnalyticsPageReset`, `runAnalyticsPageRemove`, `runAnalyticsTemplatesList`.


```mermaid
flowchart TD
    N0["rocketflare-launch source tree"] --> N1["apps/cli"] --> N2["package.json"] --> N3["@launch/cli"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@launch/shared`.

Declared dependencies include `@launch/shared`, `chalk`, `commander`, `open`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@launch/cli"] --> N1["@launch/shared"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [rocketflare-launch / @launch/shared](06-launch-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 114 tracked paths outside nested package directories. The index found declarations in 105. The following files have the most matches. Counts include fields and test helpers.

- `apps/cli/src/commands/api.ts` · 103 matches
- `apps/cli/src/config.ts` · 56 matches
- `apps/cli/src/commands/sessions-debug.ts` · 55 matches
- `apps/cli/src/commands/agents.ts` · 53 matches

## Read the implementation

Source `rocketflare-launch/apps/cli/src/cli.ts:8`

```ts
import { Command, InvalidArgumentError } from 'commander'
import { registerAccessCommands } from './commands/access'
import { registerActivityCommands } from './commands/activity'
import { registerAdminCommands } from './commands/admin'
```

Source `rocketflare-launch/apps/cli/src/cli.ts:12`

```ts
import { registerAgentAccountsCommands } from './commands/agent-accounts'
import { registerAgentsCommands } from './commands/agents'
import { registerAiCommands } from './commands/ai'
import { registerApiCommands } from './commands/api'
```

Source `rocketflare-launch/apps/cli/src/cli.ts:16`

```ts
import { registerApprovalsCommands } from './commands/approvals'
import { registerAppsCommands } from './commands/apps'
import { registerAuditCommands } from './commands/audit'
import { registerChatCommands } from './commands/chat'
```

## Verification

Start with `apps/cli/tests/admin-platform.test.ts`, `apps/cli/tests/admin.test.ts`, `apps/cli/tests/agents-answer.test.ts`, `apps/cli/tests/agents.test.ts`.

Declared script names include `dev`, `build`, `typecheck`, `test`, `clean`.

**Integration check.** Resolve `@launch/shared` in the environment that builds `@launch/cli`. Record the version before comparing results across deployments.

## Continue

[rocketflare-launch](00-overview.md) · [Local index](README.md) · [Next chapter](04-launch-evals.md)
