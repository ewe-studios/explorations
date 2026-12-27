# Version 1 · Usage

The Usage group contains 12 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Usage operation"]
```


```mermaid
flowchart TD
    N0_0["getBilling"] --> N0_1["Success 200"]
    N1_0["Other responses for getBilling"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getBilling

```text
GET /v1/billing
Security  bearerAuth
Account billing snapshot (plan, cycle, balance, caps, status)
The billing "wallet/statement" view: current plan, billing cycle,
accrued balance + remaining credits this period, spend caps, and
payment / access status. This is the billing half of the legacy
`/v1/usage-stats` snapshot. The per-product consumption half is metering
and lives on `GET /v1/usage`.
Source  zernio-python/openapi.yaml:51801
200  application/json BillingSnapshot  Billing snapshot
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBillingDetails

```text
GET /v1/billing/details
Security  bearerAuth
Get billing details
The name, address and tax ids your invoices are issued to: the billing owner's details, as Billing > Billing details shows them. Top-ups over EUR 400 need a name and street address here (`billing_address_required` on `POST /v1/balance/top-ups`).
Source  zernio-python/openapi.yaml:51830
200  application/json BillingDetails  The billing details
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    Code `plan_managed_manually`: the plan is managed by the Zernio team.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBillingDetails

```text
PATCH /v1/billing/details
Security  bearerAuth
Update billing details
Sets the name, address and tax id your invoices are issued to. Omitted fields keep their value; send at least one. Answers the details as saved.
Source  zernio-python/openapi.yaml:51864
body  application/json {name?: string minLength=1 maxLength=256, address?: {line1?: string minLength=1 maxLength=256, line2?: ['string', 'null'] maxLength=256, city?: ['string', 'null'] maxLength=128, state?: ['string', 'null'] maxLength=128, postal_code?: ['string', 'null'] maxLength=32, country: string minLength=2 maxLength=2}, taxId?: {type: string, value: string minLength=1 maxLength=64}}
200  application/json BillingDetails  The billing details as saved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    Code `plan_managed_manually`: the plan is managed by the Zernio team.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getXApiPricing

```text
GET /v1/billing/x-pricing
Security  bearerAuth
Get X API pricing table
Returns Zernio's canonical X API pricing table. Each X action has its
own billing product and its own rate, and Zernio passes X API costs through
at exact rates with zero markup.
Source  zernio-python/openapi.yaml:51948
200  application/json XApiPricing  X pricing table
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getUsage

```text
GET /v1/usage
Security  bearerAuth
Usage snapshot (default) or billed-spend metering (with params)
Dual-mode endpoint, selected by query params, and fully backward compatible.
Source  zernio-python/openapi.yaml:52030
query reconcile?  boolean
query range?  string enum=["cycle", "prev-cycle", "7d", "14d", "30d", "3mo", "12mo", "custom"] default="cycle"
query from?  string format="date"
query to?  string format="date"
query granularity?  string enum=["day", "month", "total"] default="day"
query groupBy?  string enum=["profile", "account"]
query profileId?  string
query externalId?  string minLength=1 maxLength=255
query accountId?  string
200  application/json oneOf(UsageStats, UsageMetering)  Snapshot (no metering params) or billed spend by product over the
window (with metering params).
400    Invalid query parameter, conflicting filters (`profileId` / `externalId` / `accountId`), or an `externalId` shared by two of your profiles.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The profile (`profileId` / `externalId`) or account is not visible to the caller.
429    The billing backend is rate limiting reads (code `rate_limited`). Wait `Retry-After` seconds and retry. Before 1.81.0 this surfaced as a 500.
```

## getUsageStats

```text
GET /v1/usage-stats
Security  bearerAuth
Deprecated  true
Get plan and usage snapshot (plan, limits, payment status)
The plan / quota / payment-status snapshot: current plan name, billing period, plan limits, usage counts, and access state.
Source  zernio-python/openapi.yaml:52190
query reconcile?  boolean
query profileId?  string
query externalId?  string minLength=1 maxLength=255
200  application/json UsageStats  Usage stats
400    Invalid query parameter, `profileId` together with `externalId`, or an `externalId` shared by two of your profiles.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The user, or the profile named by `profileId` / `externalId`, was not found.
429    The billing backend is rate limiting reads (code `rate_limited`). Wait `Retry-After` seconds and retry. Before 1.81.0 this surfaced as a 500.
```

## getCallsUsage

```text
GET /v1/usage/calls
Security  bearerAuth
Calling usage and cost
Aggregated calling usage across your numbers, both channels
(WhatsApp Business Calling + regular phone/PSTN): call counts,
answered counts, minutes, and cost. Use it for cost visibility or to
rebill your own customers per number.
Source  zernio-python/openapi.yaml:52320
query since?  string format="date-time"
query until?  string format="date-time"
query channel?  string enum=["whatsapp", "pstn"]
query number?  string
query groupBy?  string enum=["day", "number", "channel", "profile"]
query profileId?  string
query externalId?  string minLength=1 maxLength=255
200  application/json {since?: string format="date-time", until?: string format="date-time", groupBy?: ['string', 'null'] enum=["day", "number", "channel", "profile", null], profile?: UsageProfileRef, totals?: {calls?: integer, answered?: integer, minutes?: number, billableUSD?: number, metaUSD?: number, brandedCalls?: integer, brandedCallUSD?: number}, groups?: array of {key?: string, profileId?: string, externalId?: ['string', 'null'], calls?: integer, answered?: integer, minutes?: number, billableUSD?: number, metaUSD?: number, brandedCalls?: integer, brandedCallUSD?: number}}  Usage totals (+ breakdown when groupBy is set).
400    since must be before until, `profileId` together with `externalId`, or an `externalId` shared by two of your profiles.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The profile named by `profileId` / `externalId` is not visible to the caller.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSmsUsage

```text
GET /v1/usage/sms
Security  bearerAuth
SMS usage (volumes)
Aggregated SMS/MMS volumes across your numbers: sent, received, and
total message counts, with an optional breakdown by UTC day or by
number. Defaults to the last 30 days.
Source  zernio-python/openapi.yaml:52407
query since?  string format="date-time"
query until?  string format="date-time"
query number?  string
query groupBy?  string enum=["day", "number", "profile"]
query profileId?  string
query externalId?  string minLength=1 maxLength=255
200  application/json {since?: string format="date-time", until?: string format="date-time", groupBy?: ['string', 'null'] enum=["day", "number", "profile", null], profile?: UsageProfileRef, totals?: {sent?: integer, received?: integer, total?: integer}, groups?: array of {key?: string, profileId?: string, externalId?: ['string', 'null'], sent?: integer, received?: integer, total?: integer}}  Volume totals (+ breakdown when groupBy is set).
400    since must be before until, `profileId` together with `externalId`, or an `externalId` shared by two of your profiles.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    `number` doesn't match any of your SMS-enabled numbers, or the profile named by `profileId` / `externalId` is not visible to the caller.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAnalyticsAddonAccess

```text
GET /v1/user/analytics-access
Security  bearerAuth
Check Analytics add-on access
Whether the caller can use the Analytics endpoints, and what the analytics add-on would cost on their plan.
Source  zernio-python/openapi.yaml:55321
200  application/json {hasAccess: boolean, required: boolean, reason?: string enum=["free_plan", "appsumo_no_analytics", "no_analytics"], canAddToSubscription: boolean, isAppSumoUser: boolean, appSumoTier: ['integer', 'string', 'null'], trialAvailable: boolean, plan: {name?: string, billingPeriod?: string enum=["monthly", "yearly"], quantity?: integer}, analytics: {price?: number, priceId?: ['string', 'null'], monthlyPrice?: number}, inheritedFromRootUser: boolean}  Access and add-on pricing.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInboxAddonAccess

```text
GET /v1/user/inbox-access
Security  bearerAuth
Check Inbox add-on access
Whether the caller can use the Inbox (comments, DMs and reviews), and what the inbox add-on would cost on their plan.
Source  zernio-python/openapi.yaml:55370
200  application/json {hasAccess: boolean, required: boolean, reason?: string enum=["free_plan", "appsumo_no_inbox", "no_inbox"], canAddToSubscription: boolean, isAppSumoUser: boolean, appSumoTier: ['integer', 'string', 'null'], trialAvailable: boolean, subscription?: {subscriptionId?: string, priceId?: string, cancelAtPeriodEnd?: boolean, cancelAt?: ['string', 'null'] format="date-time"}, plan: {name?: string, billingPeriod?: string enum=["monthly", "yearly"], quantity?: integer}, inbox: {price?: number, priceId?: ['string', 'null'], monthlyPrice?: number}, inheritedFromRootUser: boolean}  Access and add-on pricing.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdsAddonAccess

```text
GET /v1/user/ads-access
Security  bearerAuth
Check ads access
Whether the caller can use the Ads endpoints (boosts, campaigns and ad accounts), and, on a legacy plan without ads, what ads would cost on that plan.
Source  zernio-python/openapi.yaml:55427
200  application/json {hasAccess: boolean, required: boolean, reason?: string enum=["free_plan", "appsumo_no_ads", "no_ads"], canAddToSubscription: boolean, isAppSumoUser: boolean, appSumoTier: ['integer', 'string', 'null'], trialAvailable: boolean, subscription?: {subscriptionId?: string, priceId?: string, cancelAtPeriodEnd?: boolean, cancelAt?: ['string', 'null'] format="date-time"}, plan: {name?: string, billingPeriod?: string enum=["monthly", "yearly"], quantity?: integer}, ads: {price?: number, priceId?: ['string', 'null'], monthlyPrice?: number}, inheritedFromRootUser: boolean}  Access and add-on pricing.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAutoUpgrade

```text
PATCH /v1/user/auto-upgrade
Security  bearerAuth
Turn plan auto-upgrade on or off
When on, a legacy paid plan moves to the next tier instead of refusing a post or account over its limit. Set on the account that pays: a billing admin changes the owner's setting.
Source  zernio-python/openapi.yaml:55484
body  application/json {autoUpgradeEnabled: boolean}
200  application/json {_id: string, autoUpgradeEnabled: boolean}  The new setting.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller may not manage billing, the key is restricted, or the plan has no auto-upgrade (`feature_not_available`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Twitter Engagement](80-twitter-engagement.md)

Next · [Version 1 · Users](82-users.md)
