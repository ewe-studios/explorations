# Version 1 · Workspaces

The Workspaces group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Workspaces operation"]
```


```mermaid
flowchart TD
    N0_0["listWorkspaces"] --> N0_1["Success 200"]
    N1_0["Other responses for listWorkspaces"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listWorkspaces

```text
GET /v1/workspaces
Security  bearerAuth
List workspaces
Lists every workspace the key's owner belongs to, with their role in each: teams first by name, their Personal workspace last. Any key of the owner lists them all, whatever workspace that key acts in.
Source  zernio-python/openapi.yaml:58235
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {workspaces?: array of Workspace, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}}  Workspaces
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWorkspace

```text
POST /v1/workspaces
Security  bearerAuth
Create workspace
Creates a new, empty workspace owned by the key's owner, for example one per client of your product.
Source  zernio-python/openapi.yaml:58292
body  application/json {name: string minLength=1 maxLength=80, apiKey?: {name: string minLength=1, permission?: string enum=["read-write", "read"] default="read-write", expiresIn?: integer minimum=1, disabledResourceGroups?: array of string enum=["publishing", "engagement", "messages", "contacts", "analytics", "ads", "telephony", "accounts", "billing", "webhooks", "commerce", "creator_campaigns", "money", "calendar", "files"]}}
201  application/json {workspace?: WorkspaceWithBilling, apiKey?: oneOf(ApiKey, null), apiKeyError?: {code?: string enum=["api_key_not_created"], message?: string}}  Created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    The calling key acts in a workspace without billing, which cannot make changes through the API. Error code: workspace_billing_required. Set billing up for that workspace in the dashboard.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429    Creation cap reached. Error code: workspace_daily_limit_reached (5 a day) or workspace_limit_reached (20 owned without billing).
```

## getWorkspace

```text
GET /v1/workspaces/{workspaceId}
Security  bearerAuth
Get workspace
Returns one workspace the key's owner belongs to, with their role. Owners, admins and billing admins also get `billing` (whether it is set up, and where to set it up); members and viewers do not.
Source  zernio-python/openapi.yaml:58404
path workspaceId  string
200  application/json {workspace?: WorkspaceWithBilling}  Workspace
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWorkspace

```text
PATCH /v1/workspaces/{workspaceId}
Security  bearerAuth
Rename workspace
Renames a workspace. Owner or admin there, with a full-access key of this workspace (a key of another workspace gets 403: rename it from the dashboard). Only a Personal workspace can be called "Personal".
Source  zernio-python/openapi.yaml:58436
path workspaceId  string
body  application/json {name: string minLength=1 maxLength=80}
200  application/json {workspace?: WorkspaceWithBilling}  Renamed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    The calling key acts in a workspace without billing, which cannot make changes through the API. Error code: workspace_billing_required. Set billing up for that workspace in the dashboard.
403    The role there cannot rename it (workspace_forbidden), the key is not a full-access key, or the key acts in another workspace (insufficient_permissions: use a key of this workspace or the dashboard).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWorkspace

```text
DELETE /v1/workspaces/{workspaceId}
Security  bearerAuth
Delete workspace
Schedules the workspace for deletion 48 hours ahead, as the dashboard does. Members keep working, publishing is paused, and the owner or an admin can cancel from the dashboard until then. Only this workspace's data is deleted, never its members' accounts.
Source  zernio-python/openapi.yaml:58497
path workspaceId  string
query moveBalanceTo?  string
query forfeitBalance?  boolean
200  application/json {workspace?: WorkspaceWithBilling}  Deletion scheduled
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    The calling key acts in a workspace without billing, which cannot make changes through the API. Error code: workspace_billing_required. Set billing up for that workspace in the dashboard.
403    Only the owner can delete a workspace (workspace_forbidden), with a full-access key of this workspace (insufficient_permissions otherwise).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Refused: personal_workspace, deletion_already_scheduled, or deletion_blocked (a payment due, a phone number or a carrier registration; the message names it).
422    The workspace has a balance: send moveBalanceTo or forfeitBalance. Error code: deletion_balance_choice.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWorkspaceApiKey

```text
POST /v1/workspaces/{workspaceId}/api-keys
Security  bearerAuth
Create workspace key
Creates another API key that acts in this workspace as its creator. It covers every profile, and its full value is returned only once.
Source  zernio-python/openapi.yaml:58570
path workspaceId  string
body  application/json {name: string minLength=1, permission?: string enum=["read-write", "read"] default="read-write", expiresIn?: integer minimum=1, disabledResourceGroups?: array of string enum=["publishing", "engagement", "messages", "contacts", "analytics", "ads", "telephony", "accounts", "billing", "webhooks", "commerce", "creator_campaigns", "money", "calendar", "files"]}
201  application/json {apiKey?: ApiKey}  Created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    The calling key acts in a workspace without billing, which cannot make changes through the API. Error code: workspace_billing_required. Set billing up for that workspace in the dashboard.
403    The caller is not owner or admin there (workspace_forbidden), or the calling credential is not a full-access key of this workspace (insufficient_permissions).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Workflows](92-workflows.md)

Next · [Version 1 · iMessage](94-imessage.md)
