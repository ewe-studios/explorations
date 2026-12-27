# Version 1 · Workflows

The Workflows group contains 16 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Workflows operation"]
```


```mermaid
flowchart TD
    N0_0["listWorkflows"] --> N0_1["Success 200"]
    N1_0["Other responses for listWorkflows"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listWorkflows

```text
GET /v1/workflows
Security  bearerAuth
List workflows
Returns workflows with run stats. Filter by status or profile.
Source  zernio-python/openapi.yaml:101505
query profileId?  string
query status?  string enum=["draft", "active", "paused"]
query limit?  integer default=50
query skip?  integer default=0
200  application/json {success?: boolean, workflows?: array of {id?: string, name?: string, description?: string, platform?: string, accountId?: string, accountName?: string, status?: string enum=["draft", "active", "paused"], nodeCount?: integer, totalStarted?: integer, totalCompleted?: integer, totalExited?: integer, createdAt?: string format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}}  Workflows list
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWorkflow

```text
POST /v1/workflows
Security  bearerAuth
Create workflow
Create a branching conversation workflow (draft) from a node/edge graph. Created in `draft` status; activate it to start matching inbound messages. The graph is validated structurally; completeness (a trigger node + reachable entry) is required at activation.
Source  zernio-python/openapi.yaml:101554
body  application/json {profileId: string, accountId: string, platform?: string enum=["whatsapp", "instagram", "facebook", "telegram", "twitter", "bluesky", "reddit", "tiktok", "line", "wechat", "sms", "rcs", "imessage"] default="whatsapp", name: string, description?: string, nodes?: array of WorkflowNode, edges?: array of WorkflowEdge, entryNodeId?: string}
200  application/json {success?: boolean, workflow?: {id?: string, name?: string, description?: string, platform?: string, status?: string, nodeCount?: integer, entryNodeId?: string, createdAt?: string format="date-time"}}  Workflow created
400    Invalid graph (duplicate node ids, edges referencing missing nodes, a WhatsApp-only node on another platform, or a WhatsApp interactive list node whose sections carry no rows)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWorkflow

```text
GET /v1/workflows/{workflowId}
Security  bearerAuth
Get workflow with graph
Returns a workflow including its full node/edge graph and run stats.
Source  zernio-python/openapi.yaml:101608
path workflowId  string
200  application/json {success?: boolean, workflow?: {id?: string, name?: string, description?: ['string', 'null'], platform?: string, accountId?: string, profileId?: string, status?: string enum=["draft", "active", "paused"], entryNodeId?: ['string', 'null'], nodes?: array of WorkflowNode, edges?: array of WorkflowEdge, totalStarted?: integer, totalCompleted?: integer, totalExited?: integer, createdAt?: string format="date-time", updatedAt?: string format="date-time"}}  Workflow details
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWorkflow

```text
PATCH /v1/workflows/{workflowId}
Security  bearerAuth
Update workflow
Update name, description, the graph, or reassign to a different account.
Source  zernio-python/openapi.yaml:101650
path workflowId  string
body?  application/json {name?: string, description?: string, nodes?: array of WorkflowNode, edges?: array of WorkflowEdge, entryNodeId?: ['string', 'null'], accountId?: string}
200  application/json {success?: boolean, workflow?: {id?: string, name?: string, description?: ['string', 'null'], status?: string, entryNodeId?: ['string', 'null'], nodeCount?: integer, updatedAt?: string format="date-time"}}  Workflow updated
400    Invalid graph (including a WhatsApp interactive list node whose sections carry no rows), or an account swap to an inactive account or to a platform workflows do not support
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWorkflow

```text
DELETE /v1/workflows/{workflowId}
Security  bearerAuth
Delete workflow
Permanently delete a workflow and all of its executions.
Source  zernio-python/openapi.yaml:101718
path workflowId  string
200  application/json {success?: boolean}  Workflow deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## activateWorkflow

```text
POST /v1/workflows/{workflowId}/activate
Security  bearerAuth
Activate workflow
Validate the graph is runnable and set the workflow live. Once active, matching inbound messages start executions. Idempotent.
Source  zernio-python/openapi.yaml:101736
path workflowId  string
200  application/json {success?: boolean, workflow?: {id?: string, status?: string, entryNodeId?: string}}  Workflow activated
400    Incomplete or invalid graph
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## pauseWorkflow

```text
POST /v1/workflows/{workflowId}/pause
Security  bearerAuth
Pause workflow
Stop matching new inbound messages. In-flight executions continue to completion. Idempotent.
Source  zernio-python/openapi.yaml:101768
path workflowId  string
200  application/json {success?: boolean, workflow?: {id?: string, status?: string}}  Workflow paused
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## takeOverWorkflow

```text
POST /v1/workflows/{workflowId}/take-over
Security  bearerAuth
Take over a workflow
Makes the caller the workflow's owner, so its AI steps use the caller's own AI key. Only the owner or an admin of the active workspace can take over, from the dashboard.
Source  zernio-python/openapi.yaml:101799
path workflowId  string
200  application/json {success?: boolean, workflow?: {id?: string, userId?: string}}  Workflow taken over
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Not the owner or an admin of the active workspace (insufficient_permissions).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWorkflowExecutions

```text
GET /v1/workflows/{workflowId}/executions
Security  bearerAuth
List workflow runs
Returns recent executions (runs) with their status, current node, and accumulated variables.
Source  zernio-python/openapi.yaml:101833
path workflowId  string
query status?  string enum=["running", "waiting", "completed", "exited", "failed"]
query limit?  integer default=25
query skip?  integer default=0
query cursor?  string
200  application/json {success?: boolean, executions?: array of {id?: string, status?: string enum=["running", "waiting", "completed", "exited", "failed"], currentNodeId?: ['string', 'null'], waitingFor?: {kind?: string enum=["timer", "reply"], nodeId?: string}, variables?: object, platformIdentifier?: string, conversationId?: ['string', 'null'], stepCount?: integer, lastError?: ['string', 'null'], resumeAt?: ['string', 'null'] format="date-time", createdAt?: string format="date-time", updatedAt?: string format="date-time", completedAt?: ['string', 'null'] format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean, nextCursor?: ['string', 'null']}}  Executions list
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## triggerWorkflow

```text
POST /v1/workflows/{workflowId}/executions
Security  bearerAuth
Manually start a workflow run
Kick off a run without waiting for an inbound message (useful for testing). Target an existing conversation by `conversationId`, or (WhatsApp only) a phone number via `to` (a conversation is found or created). `text` seeds the run's `lastMessage` variable. The graph must be runnable.
Source  zernio-python/openapi.yaml:101891
path workflowId  string
body  application/json {to?: string, conversationId?: string, text?: string}
200  application/json {success?: boolean, execution?: {id?: string, status?: string, currentNodeId?: ['string', 'null'], waitingFor?: ['object', 'null'], variables?: object, conversationId?: string}}  Run started
400    Missing target, invalid graph, or `to` used on a non-WhatsApp workflow
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `automation_runs_allowance_exceeded`: the team used its 2,000 free automation runs this month with no payment method on file. Add a card to resume.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## triggerApiCallWorkflow

```text
POST /v1/workflows/{workflowId}/trigger
Security  bearerAuth
Start an API-triggered workflow
Starts a run of an active workflow whose trigger type is `api_call`.
Source  zernio-python/openapi.yaml:101940
path workflowId  string
body  application/json {conversationId?: string, contactId?: string, to?: string, variables?: object}
201  application/json {executionId: string, warnings?: array of {code: string enum=["outside_messaging_window"], message: string, lastIncomingAt: ['string', 'null'] format="date-time"}}  Run started
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `automation_runs_allowance_exceeded`: the team used its 2,000 free automation runs this month with no payment method on file. Add a card to resume.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWorkflowExecutionEvents

```text
GET /v1/workflows/{workflowId}/executions/{executionId}/events
Security  bearerAuth
Get an execution's timeline
Returns the per-step run-log for a single workflow execution: trigger fired, each node visited, edge handles taken, errors, and durations. Backed by Tinybird (90-day retention). Used by the Runs UI drawer to render the timeline.
Source  zernio-python/openapi.yaml:102003
path workflowId  string
path executionId  string
200  application/json {success?: boolean, execution?: {id?: string, status?: string enum=["running", "waiting", "completed", "exited", "failed"], startedAt?: ['string', 'null'] format="date-time", completedAt?: ['string', 'null'] format="date-time"}, events?: array of WorkflowExecutionEvent}  Timeline events for the execution
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## duplicateWorkflow

```text
POST /v1/workflows/{workflowId}/duplicate
Security  bearerAuth
Duplicate a workflow
Create an independent copy of a workflow's graph, name, description, and account binding. The copy is created in `draft` status with fresh execution counters and a new id. Execution history is NOT copied. Useful for branching off a known-good workflow before making experimental edits.
Source  zernio-python/openapi.yaml:102044
path workflowId  string
200  application/json {success?: boolean, workflow?: {id?: string, name?: string, description?: string, status?: string enum=["draft"], platform?: string, accountId?: string, profileId?: string, entryNodeId?: ['string', 'null'], nodeCount?: integer, createdAt?: string format="date-time"}}  Workflow duplicated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWorkflowVersions

```text
GET /v1/workflows/{workflowId}/versions
Security  bearerAuth
List a workflow's version history
Returns the snapshot history. A new version is recorded automatically before every PATCH to `nodes` / `edges` / `entryNodeId`, and explicitly when a previous version is restored. Lightweight list. Call `getWorkflowVersion` for the full snapshot graph.
Source  zernio-python/openapi.yaml:102087
path workflowId  string
200  application/json {success?: boolean, versions?: array of {version?: integer, name?: string, description?: ['string', 'null'], createdBy?: ['string', 'null'], createdByEmail?: ['string', 'null'], restoredFromVersion?: ['integer', 'null'], createdAt?: string format="date-time"}}  Versions list
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWorkflowVersion

```text
GET /v1/workflows/{workflowId}/versions/{version}
Security  bearerAuth
Get a specific workflow version
Returns the full snapshot for a single historical version, including the graph.
Source  zernio-python/openapi.yaml:102129
path workflowId  string
path version  integer
200  application/json {success?: boolean, version?: {version?: integer, name?: string, description?: ['string', 'null'], entryNodeId?: ['string', 'null'], nodes?: array of WorkflowNode, edges?: array of WorkflowEdge, platform?: string, accountId?: string, profileId?: string, createdBy?: ['string', 'null'], createdByEmail?: ['string', 'null'], restoredFromVersion?: ['integer', 'null'], createdAt?: string format="date-time"}}  Version snapshot
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## restoreWorkflowVersion

```text
POST /v1/workflows/{workflowId}/versions/{version}/restore
Security  bearerAuth
Restore a workflow version
Replace the current graph with the named version's snapshot.
Source  zernio-python/openapi.yaml:102172
path workflowId  string
path version  integer
200  application/json {success?: boolean, workflow?: {id?: string, name?: string, description?: string, status?: string, entryNodeId?: ['string', 'null'], nodeCount?: integer, updatedAt?: string format="date-time"}, restoredFromVersion?: integer}  Workflow restored to the named version
400    Workflow is active, or the named version's graph is invalid for the current platform
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · WhatsApp Templates](91-whatsapp-templates.md)

Next · [Version 1 · Workspaces](93-workspaces.md)
