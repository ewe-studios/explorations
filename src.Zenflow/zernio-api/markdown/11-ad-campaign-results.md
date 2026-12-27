# Version 1 · Ad Campaign Results

The Ad Campaign Results group contains 14 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Campaign Results operation"]
```


```mermaid
flowchart TD
    N0_0["uploadCampaignResults"] --> N0_1["Success 202"]
    N1_0["Other responses for uploadCampaignResults"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## uploadCampaignResults

```text
POST /v1/ads/campaign-results
Security  bearerAuth
Upload your results per campaign
Sends your own daily numbers per campaign (qualified leads, sales, revenue...) so rules and reports can use them next to spend.
Source  zernio-python/openapi.yaml:107495
header Idempotency-Key?  string maxLength=255
body  application/json {rows: array of {date: string format="date", campaignId?: string, utmCampaign?: string, campaignName?: string, adAccountId?: string, values: object} minItems=1 maxItems=1000}
202  application/json {uploadId: string, rows: integer, status: string enum=["queued"]}  Queued for matching.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `ads_addon_required` when the team has no ads access.
409    The same `Idempotency-Key` is still being processed. Retry shortly.
413    Code `payload_too_large`: the body is over 512 KB.
422    The `Idempotency-Key` was used with a different body.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## listCampaignResults

```text
GET /v1/ads/campaign-results
Security  bearerAuth
List your results per campaign
Your results summed per campaign over a date range, one entry per campaign with every metric it has, for the ad accounts your key can see. Each day counts its newest uploaded value only, plus the events sent to `POST /v1/events` that are tied to the campaign (`sales`, `revenue`, `leads`, `qualified_leads`).
Source  zernio-python/openapi.yaml:107561
query fromDate  string format="date"
query toDate  string format="date"
query model?  string enum=["last_click", "first_touch", "last_non_direct", "linear", "position_based", "time_decay", "w_shaped"] default="last_click"
query campaignIds?  string
query limit?  integer default=100 minimum=1 maximum=500
query cursor?  string
200  application/json {fromDate: string format="date", toDate: string format="date", model: string, campaigns: array of {platform: string, adAccountId: string, campaignId: string, values: object}, nextCursor: ['string', 'null']}  One page of campaigns.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignResultsUpload

```text
GET /v1/ads/campaign-results/uploads/{uploadId}
Security  bearerAuth
Check a results upload
How an upload was matched: rows matched and unmatched, and up to 100 unmatched rows with why (`no_campaign` or `ambiguous`).
Source  zernio-python/openapi.yaml:107616
path uploadId  string
200  application/json {uploadId: string, status: string enum=["queued", "done", "failed"], source: string enum=["api", "csv", "hubspot"], rowsReceived: integer, rowsMatched: integer, rowsUnmatched: integer, unmatched: array of {index?: integer, campaign?: string, reason?: string enum=["no_campaign", "ambiguous"]}, failureReason: ['string', 'null'] enum=["queue_unavailable", "processing_failed", null], createdAt: string format="date-time", completedAt: ['string', 'null'] format="date-time"}  The upload's outcome.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignResultsTotals

```text
GET /v1/ads/campaign-results/totals
Security  bearerAuth
Get your results totals
Each metric you send summed over a date range across every campaign of the ad accounts your key can see, or of the ones you name. Each day counts its newest uploaded value only, plus the events sent to `POST /v1/events` that are tied to a campaign.
Source  zernio-python/openapi.yaml:107668
query fromDate  string format="date"
query toDate  string format="date"
query model?  string enum=["last_click", "first_touch", "last_non_direct", "linear", "position_based", "time_decay", "w_shaped"] default="last_click"
query adAccountIds?  string
200  application/json {fromDate: string format="date", toDate: string format="date", model: string, totals: object}  The totals by metric key.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignResultEvents

```text
GET /v1/ads/campaign-results/events
Security  bearerAuth
List the events that count as campaign results
The names of the events sent to `POST /v1/events` that your team counts as campaign results. Only these are tied to a campaign when they arrive. Until you choose, they are `Purchase`, `Lead` and `QualifiedLead`.
Source  zernio-python/openapi.yaml:107711
200  application/json {eventNames: array of string}  The event names.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setCampaignResultEvents

```text
PUT /v1/ads/campaign-results/events
Security  bearerAuth
Choose the events that count as campaign results
Sets which stored events are tied to a campaign when they arrive and add to its results.
Source  zernio-python/openapi.yaml:107736
body  application/json {eventNames: array of string minLength=1 maxLength=100 maxItems=50}
200  application/json {eventNames: array of string}  The event names now counted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTagNewAds

```text
GET /v1/ads/campaign-results/tag-new-ads
Security  bearerAuth
Get the Tag new ads setting
Whether new Meta and Google ads created through Zernio carry the Zernio ad tag (`zrn=<platform ad id>` on the landing URL) when the create request does not set `tracking.zernioTag`. Off until you turn it on.
Source  zernio-python/openapi.yaml:107780
200  application/json {enabled: boolean}  The setting.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setTagNewAds

```text
PUT /v1/ads/campaign-results/tag-new-ads
Security  bearerAuth
Turn Tag new ads on or off
With `enabled: true`, every new Meta and Google ad created through `POST /v1/ads/create` carries `zrn=<platform ad id>` on its landing URL, so the conversions it brings are tied to its campaign. A request that sets `tracking.zernioTag` keeps its own choice.
Source  zernio-python/openapi.yaml:107805
body  application/json {enabled: boolean}
200  application/json {enabled: boolean}  The setting now in force.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignResultProfit

```text
GET /v1/ads/campaign-results/profit
Security  bearerAuth
Get your profit setting
The margin and cost per order your team's profit metrics use. Both are `null` until you set them.
Source  zernio-python/openapi.yaml:107843
200  application/json CampaignResultProfit  The setting.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setCampaignResultProfit

```text
PUT /v1/ads/campaign-results/profit
Security  bearerAuth
Set your margin and cost per order
With a `marginPercent`, your team gets three built-in formulas, listed in `GET /v1/ads/campaign-results/metrics` and readable in `GET /v1/ads/campaign-results`, the Campaigns table and ad rules (`result:profit`), under every attribution model:
Source  zernio-python/openapi.yaml:107864
body  application/json {marginPercent: ['number', 'null'] minimum=0 maximum=100, costPerOrder?: ['number', 'null'] minimum=0 maximum=1000000}
200  application/json CampaignResultProfit  The setting now in force.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignResultMetrics

```text
GET /v1/ads/campaign-results/metrics
Security  bearerAuth
List your result metrics
The metric keys your team has sent, with their label and kind, then the formulas: your own and the built-in ones (`cac_percent`, `cost_per_sale`, `cost_per_lead`, `cost_per_qualified_lead`, `lead_to_sale`, `qualified_rate`, `zernio_roas`).
Source  zernio-python/openapi.yaml:107903
200  application/json {metrics: array of CampaignResultMetric}  The metrics.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignResultConversionActions

```text
GET /v1/ads/campaign-results/conversion-actions
Security  bearerAuth
List Google conversion actions for formulas
The Google Ads conversion actions on the ad accounts your key can see, sorted by name: each account's enabled actions, plus any action whose conversions Zernio already synced. Each `id` is the one in the `google_*_<id>` keys a formula reads (see `PUT /v1/ads/campaign-results/metrics/{key}`).
Source  zernio-python/openapi.yaml:107933
200  application/json {conversionActions: array of {id: string, name: string}}  The conversion actions.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setCampaignResultMetric

```text
PUT /v1/ads/campaign-results/metrics/{key}
Security  bearerAuth
Name a result metric or define a formula
Sets a metric key's label and kind: `count` for things you count (leads, sales), `money` with its currency (revenue), `percent` or `ratio`.
Source  zernio-python/openapi.yaml:107968
path key  string
body  application/json {label: string maxLength=80, kind: string enum=["count", "money", "percent", "ratio"], currency?: ['string', 'null'], formula?: ['string', 'null'] maxLength=200}
200  application/json {metric: CampaignResultMetric}  The metric.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteCampaignResultMetric

```text
DELETE /v1/ads/campaign-results/metrics/{key}
Security  bearerAuth
Delete a formula
Deletes a formula your team defined with `PUT /v1/ads/campaign-results/metrics/{key}`. It leaves the Campaigns table, reports and `GET /v1/ads/campaign-results`. Ad rules that read it get no value.
Source  zernio-python/openapi.yaml:108014
path key  string
204    Deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Audiences](10-ad-audiences.md)

Next · [Version 1 · Ad Campaigns](12-ad-campaigns.md)
