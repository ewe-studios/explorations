# Share a tool definition

@madison/chat-tools lives in `packages/chat-tools`. The exports group input shapes, action checks, charts and proposal helpers. The agent service wraps these descriptions in its own runtime.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["packages/chat-tools"] --> N0_2["src/index.ts"]
```

## Trace the boundary

The production dependency list contains no direct @madison package. Check the entry point for the local modules it loads.

`madison/packages/chat-tools/package.json:1`

```json
{
  "name": "@madison/chat-tools",
  "version": "0.0.0",
  "private": true,
  "description": "Madison's own tools of a chat: the name, the description, the input and the check of each one, shared by the self-hosted agent service and the cloud Worker.",
  "type": "module",
```


`madison/packages/chat-tools/src/index.ts:1`

```ts
// Madison's own tools of a chat, as far as they need no program and no database: what the model reads (name, description, input) and
// the check of a call. The agent service wraps them for the Claude Agent SDK (apps/server/src/tools.ts). No Node import here: the
// cloud Worker bundles this package too.

export { type ActionToolName, CHAT_TOOLS, type ChatToolName, inputSchemaOf, isActionTool, type ShownToolName, STANDS_FOR } from './cloud.ts'
export { CHART_DESCRIPTION, CHART_TOOL_NAME, chartShape, chartSpec, checkChartSpec, renderChart } from './chart.ts'
export {
  checkRuleProposal,
  proposeRule,
  ruleProposal,
  RULE_PROPOSAL_DESCRIPTION,
  RULE_PROPOSAL_TOOL_NAME,
  ruleProposalShape,
} from './rule-proposal.ts'
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** A shared definition lets several hosts validate the same input without importing the server process.

`madison/packages/chat-tools/package.json:7`

```json
  "sideEffects": false,
  "exports": {
    ".": "./src/index.ts"
  },
  "scripts": {
    "test": "node --test 'test/*.test.ts'",
    "typecheck": "tsc --noEmit"
  },
  "dependencies": {
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Start the timed worker](05-scheduler.md)

Next · [Select settings by application](07-config.md)
