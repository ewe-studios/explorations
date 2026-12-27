# Version 1 · Ad Rules

The Ad Rules group contains 13 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Rules operation"]
```


```mermaid
flowchart TD
    N0_0["listAdRules"] --> N0_1["Success 200"]
    N1_0["Other responses for listAdRules"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listAdRules

```text
GET /v1/ads/rules
Security  bearerAuth
List ad rules
Lists the ad rules on the profiles your key can reach, newest first.
Source  zernio-python/openapi.yaml:106264
query accountId?  string
query adAccountId?  string
query limit?  integer default=50 minimum=1 maximum=100
query skip?  integer default=0 minimum=0
200  application/json {rules: array of AdRule}  Rules
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdRule

```text
POST /v1/ads/rules
Security  bearerAuth
Create an ad rule
Creates a rule that checks the campaigns, ad sets, ads, keywords or search terms of one ad account on a schedule and acts on each one that meets every condition.
Source  zernio-python/openapi.yaml:106318
body  application/json {name: string minLength=1 maxLength=200, accountId: string, adAccountId: string maxLength=64, level: AdRuleLevel, campaignIds?: array of string minItems=1 maxItems=100, filters?: AdRuleFilters, groups?: AdRuleGroups, lifecycle?: oneOf(AdRuleLifecycle, null), conditions: AdRuleConditions, actions: AdRuleActions, schedule?: allOf(AdRuleSchedule), cooldownMinutes?: integer default=1440 minimum=0 maximum=43200, enabled?: boolean default=true}
201  application/json {rule: AdRule}  Rule created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `ads_addon_required` when the team has no ads access (a legacy plan), `ad_account_not_selected` when `adAccountId` is not in the connection's selected ad accounts, or `ads_allowance_exceeded` when a rule that reactivates or raises budgets is created for a team past its free live-ads allowance with no payment method.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdRuleTemplates

```text
GET /v1/ads/rules/templates
Security  bearerAuth
List ready-made ad rules
Common rules to start from: stop losers, scale winners, pause ads with no conversions, creative fatigue and spend spike alerts.
Source  zernio-python/openapi.yaml:106422
200  application/json {templates: array of {id: string, name: string, description: string, level: AdRuleLevel, conditions: AdRuleConditions, actions: AdRuleActions, goal: string enum=["protect", "scale", "schedule", "alert"], schedule: AdRuleSchedule, cooldownMinutes: integer, platforms: array of string, filters?: AdRuleFilters, asksForCampaigns?: boolean}}  The templates.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdRuleHourlyWindows

```text
GET /v1/ads/rules/hourly-windows
Security  bearerAuth
Check whether an ad account has hourly windows
Hourly windows (`last_complete_hour`, `last_3h`, `today_so_far`) read campaign totals hour by hour, which Zernio syncs only for some Meta and Google ad accounts.
Source  zernio-python/openapi.yaml:106467
query accountId  string
query adAccountId  string
200  application/json {hourlyWindows: boolean}  Whether hourly windows read data on the ad account.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdRuleActivity

```text
GET /v1/ads/rules/activity
Security  bearerAuth
List every change ad rules made
What your rules did over the last 31 days, newest first, across all rules of the profiles the key can reach.
Source  zernio-python/openapi.yaml:106512
query ruleId?  string
query accountId?  string
query type?  string enum=["pause", "activate", "adjust_budget", "adjust_bid", "adjust_target", "reallocate_budget", "duplicate", "edit_name"]
query from?  string format="date-time"
query to?  string format="date-time"
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {activity: array of AdRuleActivityEntry, nextCursor: ['string', 'null']}  Changes, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## undoAdRuleActivity

```text
POST /v1/ads/rules/activity/{activityId}/undo
Security  bearerAuth
Undo a change an ad rule made
Puts back a pause, reactivation, budget or bid change, or name tag a rule applied, as a new change recorded in the activity feed. The rule's cooldown then covers the object.
Source  zernio-python/openapi.yaml:106583
path activityId  string
200  application/json {undo: {id: string, status: string enum=["applied", "skipped", "unknown"], reason: ['string', 'null']}}  The undo was recorded and attempted
202    The platform did not answer; `undo.status` is `unknown` and the rule's next run reads back whether it went through.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The platform refused the undo (code `platform_api_error`). The change can be undone again.
404    No such activity entry in the profiles the key can reach.
409    The change cannot be undone (code `invalid_resource_state`); `error` says why.
```

## getAdRule

```text
GET /v1/ads/rules/{ruleId}
Security  bearerAuth
Get an ad rule
Returns one ad rule.
Source  zernio-python/openapi.yaml:107114
path ruleId  string
200  application/json {rule: AdRule}  Rule
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdRule

```text
PATCH /v1/ads/rules/{ruleId}
Security  bearerAuth
Update an ad rule
Changes any field of a rule except its connection and ad account. Send `campaignIds: null` to
check the whole ad account again. Changing the schedule, or enabling a disabled rule, moves the
next run; re-sending `enabled: true` on an enabled rule does not.
Source  zernio-python/openapi.yaml:107153
path ruleId  string
body  application/json {name?: string minLength=1 maxLength=200, level?: AdRuleLevel, campaignIds?: array of string minItems=1 maxItems=100, filters?: AdRuleFilters, groups?: allOf(AdRuleGroups), lifecycle?: oneOf(AdRuleLifecycle, null), conditions?: AdRuleConditions, actions?: AdRuleActions, schedule?: AdRuleSchedule, cooldownMinutes?: integer minimum=0 maximum=43200, enabled?: boolean}
200  application/json {rule: AdRule}  Rule updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `ads_addon_required` when the team has no ads access, or `ads_allowance_exceeded` when the change enables a rule that reactivates or raises budgets for a team past its free live-ads allowance with no payment method.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAdRule

```text
DELETE /v1/ads/rules/{ruleId}
Security  bearerAuth
Delete an ad rule
Deletes a rule and its run history. Changes the rule already made on the platform stay.
Source  zernio-python/openapi.yaml:107220
path ruleId  string
200  application/json {success?: boolean}  Rule deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## previewAdRule

```text
POST /v1/ads/rules/{ruleId}/preview
Security  bearerAuth
Preview an ad rule
Evaluates a rule against current metrics and returns what it would match right now, without
acting on anything, sending a webhook or starting a cooldown. Works on disabled rules.
Source  zernio-python/openapi.yaml:107259
path ruleId  string
200  application/json AdRuleEvaluation  Evaluation
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    A keyword or search term rule is still loading its daily history from Google (`history_loading`). Loading starts when the rule is saved and a 30-day window takes about two minutes. The message says how many days are loaded. Try again shortly.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdAccountRuleAlerts

```text
GET /v1/ads/rules/alerts
Security  bearerAuth
List an ad account's open alerts
The open alerts of every rule of one ad account, newest first, in one call: each alert names its rule in `ruleId`.
Only `open` alerts are listed. For one rule's pending and resolved alerts, use `GET /v1/ads/rules/{ruleId}/alerts`.
Source  zernio-python/openapi.yaml:107309
query accountId  string
query adAccountId  string
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {alerts: array of {ruleId: string, id: string, objectId: string, state: string enum=["open"], severity: ['string', 'null'] enum=["warning", "critical", null], consecutiveMatches: integer, openedAt: ['string', 'null'] format="date-time", lastMatchedAt: string format="date-time", lastEvaluatedAt: string format="date-time", resolvedAt: ['string', 'null'] format="date-time", resolvedReason: ['string', 'null']}, nextCursor: ['string', 'null']}  Open alerts, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdRuleAlerts

```text
GET /v1/ads/rules/{ruleId}/alerts
Security  bearerAuth
List a rule's alerts
The alert episodes of a rule with a `lifecycle`, newest first. `pending` alerts are confirming, `open` ones were acted on, `resolved` ones ended, with `resolvedReason` saying why. Resolved alerts are kept 90 days.
Source  zernio-python/openapi.yaml:107374
path ruleId  string
query state?  string enum=["pending", "open", "resolved"]
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {alerts: array of {id: string, objectId: string, state: string enum=["pending", "open", "resolved"], severity: ['string', 'null'] enum=["warning", "critical", null], consecutiveMatches: integer, openedAt: ['string', 'null'] format="date-time", lastMatchedAt: string format="date-time", lastEvaluatedAt: string format="date-time", resolvedAt: ['string', 'null'] format="date-time", resolvedReason: ['string', 'null'] enum=["condition_cleared", "action_applied", "not_evaluated", "automation_changed", "automation_off", null]}, nextCursor: ['string', 'null']}  Alerts, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Rule not found in the profiles the key can reach.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdRuleRuns

```text
GET /v1/ads/rules/{ruleId}/runs
Security  bearerAuth
List an ad rule's runs
Lists a rule's scheduled runs, newest first: what each run evaluated, matched and did.
A run that matched nothing or did not happen (`no_match`, `paused`) is kept 7 days, any other run 31 days.
For every change across all rules, use `GET /v1/ads/rules/activity`.
Source  zernio-python/openapi.yaml:107440
path ruleId  string
query limit?  integer default=20 minimum=1 maximum=100
query skip?  integer default=0 minimum=0
200  application/json {runs: array of AdRuleRun}  Runs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Library](16-ad-library.md)

Next · [Version 1 · Ad Targeting](18-ad-targeting.md)
