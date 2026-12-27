# Version 1 · Automations

The Automations group contains 40 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Automations operation"]
```


```mermaid
flowchart TD
    N0_0["listAiProviderKeys"] --> N0_1["Success 200"]
    N1_0["Other responses for listAiProviderKeys"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listAiProviderKeys

```text
GET /v1/me/ai-providers
Security  bearerAuth
List AI provider keys
Which AI providers have a key of yours on file (bring your own key), used by the AI steps of automations and workflows. Keys are never returned, only whether each is set.
Source  zernio-python/openapi.yaml:58812
200  application/json {providers: {anthropic?: boolean, openai?: boolean, google?: boolean, mistral?: boolean, groq?: boolean, openrouter?: boolean}, workspaceFallback?: boolean, canManage?: boolean}  Which providers have a key.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAiProviderFallback

```text
PATCH /v1/me/ai-providers
Security  bearerAuth
Let members use the workspace's AI keys
Turns `workspaceFallback` on or off. Workspaces only (409 elsewhere); only the workspace owner or an admin may call it.
Source  zernio-python/openapi.yaml:58850
body  application/json {workspaceFallback: boolean}
200  application/json {workspaceFallback: boolean}  The new setting.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is not the workspace's owner or an admin.
409    Not in a workspace (`invalid_resource_state`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setAiProviderKey

```text
PUT /v1/me/ai-providers/{provider}
Security  bearerAuth
Set an AI provider key
Stores your key for one provider, encrypted. AI steps of automations and workflows then run on it instead of Zernio's. Replaces any key already set. The key is checked only for its format, not against the provider, and is never returned.
Source  zernio-python/openapi.yaml:58902
path provider  string enum=["anthropic", "openai", "google", "mistral", "groq", "openrouter"]
body  application/json {apiKey: string minLength=8}
200  application/json {provider: string, configured: boolean}  The key is set.
400    Unknown provider, or the key does not have that provider's format (`param` is `apiKey`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    In a workspace, the caller is not its owner or an admin.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAiProviderKey

```text
DELETE /v1/me/ai-providers/{provider}
Security  bearerAuth
Remove an AI provider key
Removes your key for one provider; AI steps go back to Zernio's. Succeeds when no key was set. In a workspace this removes the workspace's key, which only its owner or an admin may do.
Source  zernio-python/openapi.yaml:58949
path provider  string enum=["anthropic", "openai", "google", "mistral", "groq", "openrouter"]
200  application/json {provider: string, configured: boolean}  The key is removed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    In a workspace, the caller is not its owner or an admin.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAutomations

```text
GET /v1/automations
Security  bearerAuth
List automations
Lists the automations on the profiles your key can reach, newest first, across every kind: ad rules, event automations, scheduled automations, sequences, comment to DM and flows. One `cursor` pages them all.
Source  zernio-python/openapi.yaml:104322
query accountId?  string
query adAccountId?  string
query q?  string minLength=2 maxLength=100
query kind?  string
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {automations: array of Automation, nextCursor: ['string', 'null']}  Automations
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAutomation

```text
POST /v1/automations
Security  bearerAuth
Create an automation
Creates an automation. Its trigger picks the kind:
Source  zernio-python/openapi.yaml:104381
header Idempotency-Key?  string maxLength=255
body  application/json oneOf(AutomationDefinition, GraphAutomationDefinition)
201  application/json {automation: Automation}  Automation created
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ad rules only: no ads access (`ads_addon_required`), the ad account is not one the connection selected (`ad_account_not_selected`), or turning it on would raise live spend past the free ads allowance (`ads_allowance_exceeded`).
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomationCatalog

```text
GET /v1/automations/catalog
Security  bearerAuth
Get the automations catalog
What an automation can contain and where each part works, built from the same checks that validate a save, so it never offers what saving refuses.
Source  zernio-python/openapi.yaml:104469
200  application/json {schema: object, triggers: array of {kind: string enum=["ad_rule", "event", "scheduled", "sequence", "comment", "workflow"], group: string enum=["social", "messaging", "ads"], resourceGroup: ['string', 'null'] enum=["messages", "ads", null], type: string, label: string, description: string, subject?: string, scope?: object, platforms?: array of string, orTriggers?: array of string, facts?: array of {name?: string, type?: string enum=["string", "number", "boolean"], description?: string}, subjects?: array of object, every?: array of string, times?: object, filterOperators?: array of string, steps: array of string, boost?: object, limits?: array of string}, subjects: array of {each?: string enum=["campaign", "adset", "ad", "keyword", "search_term"], platforms?: array of string, compareTo?: array of string, metrics?: array of {metric?: string, platforms?: array of string}, steps?: array of {type?: string, platforms?: array of string}}, filters: object, groups: object, alert: object, conditions: object, limits: array of string, approval: object}  Catalog
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAutomationActions

```text
GET /v1/automations/actions
Security  bearerAuth
List automation actions
Every change your ad rules made, newest first: what changed, the value before and after, and whether it was applied, skipped or failed. What event and scheduled automations did is in each one's checks.
Source  zernio-python/openapi.yaml:104554
query automationId?  string
query accountId?  string
query type?  string enum=["ads.pause", "ads.activate", "ads.set_budget", "ads.duplicate", "ads.edit_name", "ads.set_bid", "ads.set_target", "ads.reallocate_budget"]
query from?  string format="date-time"
query to?  string format="date-time"
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {actions: array of AutomationAction, nextCursor: ['string', 'null']}  Actions
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAutomationChecks

```text
GET /v1/automations/{automationId}/checks
Security  bearerAuth
List an automation's checks
Each time the automation ran, newest first, with what matched and what it did. For an event automation, each check is one event that reached it.
Source  zernio-python/openapi.yaml:104606
path automationId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
200  application/json {checks: array of AutomationCheck, nextCursor: ['string', 'null']}  Checks
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAutomationRuns

```text
GET /v1/automations/{automationId}/runs
Security  bearerAuth
List an automation's runs
Every run of any kind of automation, newest first, in one shape. Flows read both their run stores, comment to DM reads its engine runs and its older trigger logs, and ad rules, event and scheduled automations list their checks that acted or tried to (`/checks` lists every check).
Source  zernio-python/openapi.yaml:104646
path automationId  string
query status?  string enum=["live", "paused", "completed", "exited", "failed"]
query since?  string format="date-time"
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
200  application/json {runs: array of AutomationRun, nextCursor: ['string', 'null']}  Runs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomationRun

```text
GET /v1/automations/{automationId}/runs/{runId}
Security  bearerAuth
Get one run of an automation
The run with each step it took, where its store keeps them: a flow run's nodes, a comment to DM log's DM and public reply, an ad rule, event or scheduled check's actions.
Source  zernio-python/openapi.yaml:104693
path automationId  string
path runId  string
200  application/json {run: AutomationRunDetail}  Run
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## testAutomation

```text
POST /v1/automations/{automationId}/test
Security  bearerAuth
Test an automation on a sample event
Runs one sample through the automation's own decision code and says whether it would run, what it matched and the steps it would take. Nothing is claimed, sent or written, whatever the automation does.
Source  zernio-python/openapi.yaml:104729
path automationId  string
body?  application/json {event?: object, subjectId?: string}
200  application/json {decision: AutomationTestDecision}  Decision
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomationTestSample

```text
GET /v1/automations/{automationId}/test/sample
Security  bearerAuth
Get a sample test body for an automation
A body `POST /v1/automations/{automationId}/test` accepts for this automation: a comment with its first keyword, an inbound event its flow's trigger takes, its event's webhook payload with sample values, or the contact a sequence enrolled last. Kinds that read live data instead take no event.
Source  zernio-python/openapi.yaml:104785
path automationId  string
200  application/json {kind: string enum=["ad_rule", "event", "scheduled", "sequence", "comment", "workflow"], sample: {event?: object, subjectId?: string, description: string}}  Sample
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## previewAutomationDraft

```text
POST /v1/automations/preview
Security  bearerAuth
Preview an unsaved automation
Shows what an ad rule would do if it ran now, without saving it or changing anything: every object it checks, each condition with its actual value, and the steps a match would run. It refuses what saving would refuse.
Source  zernio-python/openapi.yaml:104824
query limit?  integer default=100 minimum=1 maximum=500
body  application/json oneOf(AutomationDefinition, GraphAutomationDefinition)
200  application/json AutomationPreview  Preview
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
409    A keyword or search term rule is still loading its daily history from Google (`history_loading`). Loading starts when the rule is saved and a 30-day window takes about two minutes. The message says how many days are loaded. Try again shortly.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomation

```text
GET /v1/automations/{automationId}
Security  bearerAuth
Get an automation
An automation installed from a template also carries `template`.
Source  zernio-python/openapi.yaml:104873
path automationId  string
200  application/json {automation: Automation}  Automation
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAutomation

```text
PATCH /v1/automations/{automationId}
Security  bearerAuth
Edit an automation
Replaces the top-level fields you send and keeps the rest: to change one step, send all of `steps`. The result is checked as a whole automation, so problems carry the same paths as on create.
Source  zernio-python/openapi.yaml:104898
path automationId  string
header If-Match?  string
body  application/json {name?: string minLength=1 maxLength=200, description?: string, status?: string enum=["draft", "active", "paused"], trigger?: object, orTriggers?: array of object, graph?: object, subjects?: oneOf(AutomationSubjects, AutomationPostSubjects), filter?: AutomationFactCondition, conditions?: AdRuleConditions, alert?: oneOf(AutomationAlert, null), steps?: array of oneOf(AutomationStep, AutomationBoostStep, AutomationSequenceStep) minItems=1, limits?: object}
200  application/json {automation: Automation}  Automation updated
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The automation was saved after the `version` in `If-Match` (code `automation_stale`). `details.version` is the current one: read it again and resend your edit.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAutomation

```text
DELETE /v1/automations/{automationId}
Security  bearerAuth
Delete an automation
Source  zernio-python/openapi.yaml:104976
path automationId  string
200  application/json {success?: boolean}  Automation deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## activateAutomation

```text
POST /v1/automations/{automationId}/activate
Security  bearerAuth
Turn an automation on
An ad rule's first check runs right away.
Source  zernio-python/openapi.yaml:105000
path automationId  string
200  application/json {automation: Automation}  Automation on
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## pauseAutomation

```text
POST /v1/automations/{automationId}/pause
Security  bearerAuth
Turn an automation off
Pausing never needs ads access.
Source  zernio-python/openapi.yaml:105031
path automationId  string
200  application/json {automation: Automation}  Automation off
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## takeOverAutomation

```text
POST /v1/automations/{automationId}/take-over
Security  bearerAuth
Take over an automation
Makes the caller the automation's owner, so its AI steps use the caller's own AI key. Only the owner or an admin of the active workspace can take over, from the dashboard.
Source  zernio-python/openapi.yaml:105062
path automationId  string
200  application/json {automation: {id?: string, userId?: string}}  Automation taken over
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: not the owner or an admin of the active workspace.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## previewAutomation

```text
POST /v1/automations/{automationId}/preview
Security  bearerAuth
Preview a saved automation
Shows what an ad rule would do if it ran now. Nothing is changed. Event and scheduled automations cannot be previewed yet (400, `not_supported`).
Source  zernio-python/openapi.yaml:105100
path automationId  string
query limit?  integer default=100 minimum=1 maximum=500
200  application/json AutomationPreview  Preview
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    A keyword or search term rule is still loading its daily history from Google (`history_loading`). Loading starts when the rule is saved and a 30-day window takes about two minutes. The message says how many days are loaded. Try again shortly.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAutomationTemplates

```text
GET /v1/automations/templates
Security  bearerAuth
List automation templates
Lists your team's templates, newest first. Every team member sees the templates any member saved. A team keeps up to 200.
Source  zernio-python/openapi.yaml:105137
query scope?  string enum=["team"] default="team"
200  application/json {templates: array of AutomationTemplate}  Templates
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAutomationTemplate

```text
POST /v1/automations/templates
Security  bearerAuth
Create an automation template
Saves a reusable setup of one or more automations (up to 20) that your team, or anyone you share it with, can install. Start from your own automations, one of Zernio's templates, a shared template, or definitions sent as they are.
Source  zernio-python/openapi.yaml:105174
header Idempotency-Key?  string maxLength=255
body  application/json allOf({name: string minLength=1 maxLength=200, description?: string default="" maxLength=1000}, AutomationTemplateContent)
201  application/json {template: AutomationTemplate}  Template created
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    An automation in `from.automationIds`, the Zernio template or the shared template was not found.
409    Your team already keeps 200 templates (code `automation_template_limit`); delete one to save another. Also returned when the same Idempotency-Key is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomationTemplate

```text
GET /v1/automations/templates/{templateId}
Security  bearerAuth
Get an automation template
Returns one of your team's templates, with its inputs and automations.
Source  zernio-python/openapi.yaml:105261
path templateId  string
200  application/json {template: AutomationTemplate}  Template
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No template with this id in your team.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAutomationTemplate

```text
PATCH /v1/automations/templates/{templateId}
Security  bearerAuth
Update an automation template
Renames a template, turns its share link on or off, or replaces its automations. Send at least one field.
Source  zernio-python/openapi.yaml:105302
path templateId  string
body  application/json allOf({name?: string minLength=1 maxLength=200, description?: string maxLength=1000, visibility?: string enum=["team", "link"]}, AutomationTemplateContent)
200  application/json {template: AutomationTemplate}  Template updated
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No template with this id in your team, or a source in `from` was not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAutomationTemplate

```text
DELETE /v1/automations/templates/{templateId}
Security  bearerAuth
Delete an automation template
Deletes one of your team's templates and its share link. Automations already installed from it stay.
Source  zernio-python/openapi.yaml:105366
path templateId  string
200  application/json {deleted: boolean}  Template deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No template with this id in your team.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## installAutomationTemplate

```text
POST /v1/automations/templates/{templateId}/install
Security  bearerAuth
Install an automation template
Creates every automation in the template, with your values in place of its inputs. All or nothing: if one automation fails, the ones already created are removed. New automations stay paused unless `status` is `active`.
Source  zernio-python/openapi.yaml:105407
path templateId  string
header Idempotency-Key?  string maxLength=255
body  application/json AutomationTemplateInstallRequest
201  application/json AutomationTemplateInstallResponse  Installed. `installation` for one install, `installations` when `targets` was sent and every target installed.
207  application/json {installations: array of AutomationTemplateTargetResult}  Some targets installed and some failed: check each `installations[].status`.
400    The request is invalid, or an input is missing, unknown or of the wrong type: `details.problems` lists each one at its path, such as `inputs.adAccount`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404    No template with this id in your team.
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSharedAutomationTemplate

```text
GET /v1/automations/templates/shared/{shareToken}
Security  bearerAuth
Get a shared automation template
Returns a template shared by link, from any team. Who made it and its install counts in that team are left out, and `share` is null.
Source  zernio-python/openapi.yaml:105506
path shareToken  string minLength=1 maxLength=64
200  application/json {template: AutomationTemplate}  Template
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No template is shared with this token, or its link was turned off.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## installSharedAutomationTemplate

```text
POST /v1/automations/templates/shared/{shareToken}/install
Security  bearerAuth
Install a shared automation template
Installs a template shared by link into your account, the same way as your own templates.
Source  zernio-python/openapi.yaml:105549
path shareToken  string minLength=1 maxLength=64
header Idempotency-Key?  string maxLength=255
body  application/json AutomationTemplateInstallRequest
201  application/json AutomationTemplateInstallResponse  Installed. `installation` for one install, `installations` when `targets` was sent and every target installed.
207  application/json {installations: array of AutomationTemplateTargetResult}  Some targets installed and some failed: check each `installations[].status`.
400    The request is invalid, or an input is missing, unknown or of the wrong type: `details.problems` lists each one at its path, such as `inputs.adAccount`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404    No template is shared with this token, or its link was turned off.
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getZernioAutomationTemplate

```text
GET /v1/automations/templates/zernio/{templateId}
Security  bearerAuth
Get a Zernio automation template
Returns one of Zernio's ready-made templates in the same shape as your own: an ad rule (like `stop_losers`), a comment to DM (`comment-keyword-dm`, `comment-keyword-dm-follow-gate`) or a sequence (`sequence-welcome-series`, `sequence-nurture`).
Source  zernio-python/openapi.yaml:105647
path templateId  string minLength=1 maxLength=100
200  application/json {template: AutomationTemplate}  Template
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No Zernio template with this id.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## installZernioAutomationTemplate

```text
POST /v1/automations/templates/zernio/{templateId}/install
Security  bearerAuth
Install a Zernio automation template
Installs one of Zernio's ready-made templates. Leave a value input out to keep the template's default.
Source  zernio-python/openapi.yaml:105696
path templateId  string minLength=1 maxLength=100
header Idempotency-Key?  string maxLength=255
body  application/json AutomationTemplateInstallRequest
201  application/json AutomationTemplateInstallResponse  Installed. `installation` for one install, `installations` when `targets` was sent and every target installed.
207  application/json {installations: array of AutomationTemplateTargetResult}  Some targets installed and some failed: check each `installations[].status`.
400    The request is invalid, or an input is missing, unknown or of the wrong type: `details.problems` lists each one at its path, such as `inputs.adAccount`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404    No Zernio template with this id.
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomationControls

```text
GET /v1/automations/controls
Security  bearerAuth
Get automation controls
The team's switch for every ad rule, and each ad account's own switch and daily raise limit. Boosting automations do not read them.
Source  zernio-python/openapi.yaml:105795
200  application/json {controls: AutomationControls}  Controls
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAutomationControls

```text
PATCH /v1/automations/controls
Security  bearerAuth
Turn every ad automation off or on
Turns every ad rule of the team off (`paused: true`) or back on. Each rule keeps its own status, so turning the switch back on resumes exactly the rules that were active.
Source  zernio-python/openapi.yaml:105824
body  application/json {paused: boolean}
200  application/json {controls: AutomationControls}  The controls after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` when the caller is not the account owner or a full-access team member, or `ads_addon_required` when the account has no ads access.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAutomationAdAccountControls

```text
PATCH /v1/automations/controls/ad-accounts
Security  bearerAuth
Update one ad account's controls
Turns ad rules off or on for one ad account, sets its daily raise limit, or both. Send at least one of `paused` and `dailyRaiseLimit`; fields you leave out keep their value.
Source  zernio-python/openapi.yaml:105878
body  application/json {accountId: string, adAccountId: string minLength=1 maxLength=64, paused?: boolean, dailyRaiseLimit?: ['number', 'null'] minimum=0.01 maximum=100000000}
200  application/json {controls: AutomationControls}  The controls after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `ads_addon_required` when the account has no ads access, or `ad_account_not_selected` when the ad account is not among the connection's selected ad accounts.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `ads_connection_required`: the connection needs reconnecting.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAutomationApprovals

```text
GET /v1/automations/{automationId}/approvals
Security  bearerAuth
List an automation's approval requests
The requests an automation sent for a person's approval before acting, newest first. Each lists the changes it holds, who may decide it and until when.
Source  zernio-python/openapi.yaml:105955
path automationId  string
query status?  string enum=["pending", "approved", "rejected", "expired", "cancelled"]
query limit?  integer default=20 minimum=1 maximum=100
200  application/json {approvals: array of AutomationApproval}  Approval requests
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: this automation never waits for approval.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAutomationApproval

```text
GET /v1/automations/{automationId}/approvals/{approvalId}
Security  bearerAuth
Get an approval request
One approval request with the changes it holds, who may decide it and whether you can.
Source  zernio-python/openapi.yaml:106015
path automationId  string
path approvalId  string
200  application/json {approval: AutomationApproval}  Approval request
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: this automation never waits for approval.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approveAutomationApproval

```text
POST /v1/automations/{automationId}/approvals/{approvalId}/approve
Security  bearerAuth
Approve an approval request
Approves a pending request, so the automation acts on each change it holds. Each change is checked again first, and one that no longer applies is skipped.
Source  zernio-python/openapi.yaml:106061
path automationId  string
path approvalId  string
body?  application/json AutomationApprovalDecision
200  application/json {approval: AutomationApproval}  The request after the decision
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` when you are not one of the approvers or `token` was sent to someone else, or `ads_addon_required` when the account has no ads access.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AutomationApprovalRefused  Code `invalid_resource_state`. Nothing was changed. The request was already approved or rejected, it expired, or it was cancelled when the automation stopped asking for approval.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rejectAutomationApproval

```text
POST /v1/automations/{automationId}/approvals/{approvalId}/reject
Security  bearerAuth
Reject an approval request
Rejects a pending request: every change it holds is skipped and nothing is changed on the ad account.
Source  zernio-python/openapi.yaml:106122
path automationId  string
path approvalId  string
body?  application/json AutomationApprovalDecision
200  application/json {approval: AutomationApproval}  The request after the decision
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: you are not one of the approvers, or `token` was sent to someone else.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AutomationApprovalRefused  Code `invalid_resource_state`. Nothing was changed. The request was already approved or rejected, it expired, or it was cancelled when the automation stopped asking for approval.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## backtestAutomationDraft

```text
POST /v1/automations/backtest
Security  bearerAuth
Backtest an unsaved automation
Replays an automation over past days on stored daily metrics, without saving it or changing anything. It refuses what saving would refuse.
Source  zernio-python/openapi.yaml:106181
query days?  integer default=30 minimum=1 maximum=90
body  application/json oneOf(AutomationDefinition, GraphAutomationDefinition)
200  application/json AutomationBacktest  Backtest
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## backtestAutomation

```text
POST /v1/automations/{automationId}/backtest
Security  bearerAuth
Backtest a saved automation
What a saved automation would have done over the last `days` days, replayed on stored daily metrics. Nothing is changed.
Source  zernio-python/openapi.yaml:106224
path automationId  string
query days?  integer default=30 minimum=1 maximum=90
200  application/json AutomationBacktest  Backtest
400  AutomationInvalid  The automation is invalid, or holds something its kind cannot: `details.problems` lists each problem with its JSON path. A few ad rule checks (an unsupported platform, step or metric, a cooldown shorter than the schedule, approvers not on the team) answer with `param` instead.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AutomationsAdsRequired  Ad rules only: your account has no ads access (code `ads_addon_required`). Ads are included on usage-based plans. Event and scheduled automations never get this 403: a boost step without ads access is refused with a 400 at its path.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Analytics](19-analytics.md)

Next · [Version 1 · Blogs](21-blogs.md)
