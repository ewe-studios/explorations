# Version 1 · Ad Insights

The Ad Insights group contains 11 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Insights operation"]
```


```mermaid
flowchart TD
    N0_0["getAdsSearchTerms"] --> N0_1["Success 200"]
    N1_0["Other responses for getAdsSearchTerms"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getAdsSearchTerms

```text
GET /v1/ads/search-terms
Security  bearerAuth
Search terms report
Shows the actual searches that triggered your Google Ads or Apple Ads ads, with spend and results, so you can spot wasted spend and add negative keywords.
Source  zernio-python/openapi.yaml:103391
query accountId  string
query adAccountId?  string
query customerId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query campaignId?  string
query adSetId?  string
query adGroupId?  string
query pageToken?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {customerId?: string, data?: array of {searchTerm?: ['string', 'null'], status?: ['string', 'null'], matchType?: ['string', 'null'], matchSource?: ['string', 'null'], campaignId?: ['string', 'null'], campaignName?: ['string', 'null'], adGroupId?: ['string', 'null'], adGroupName?: ['string', 'null'], impressions?: integer, clicks?: integer, costMicros?: integer, conversions?: number, conversionsValue?: number}, paging?: {nextPageToken?: ['string', 'null']}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Search terms
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Google Ads operations budget exhausted; retry later.
501    Only available on Google Ads accounts
```

## listLocalServicesLeads

```text
GET /v1/ads/local-services/leads
Security  bearerAuth
Google Local Services Ads leads
Lists the calls, messages and bookings your Google Local Services Ads generated, newest first.
Source  zernio-python/openapi.yaml:103930
query accountId  string
query adAccountId?  string
query customerId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query leadType?  string enum=["PHONE_CALL", "MESSAGE", "BOOKING"]
query leadStatus?  string
query chargedOnly?  boolean
query pageToken?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {customerId?: string, data?: array of {id?: ['string', 'null'], leadType?: ['string', 'null'], categoryId?: ['string', 'null'], serviceId?: ['string', 'null'], contact?: {consumerName?: ['string', 'null'], email?: ['string', 'null'], phoneNumber?: ['string', 'null']}, status?: ['string', 'null'], createdTime?: ['string', 'null'], locale?: ['string', 'null'], charged?: boolean, creditState?: ['string', 'null'], creditStateLastUpdate?: ['string', 'null']}, paging?: {nextPageToken?: ['string', 'null']}}  Local Services leads
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Google Ads operations budget exhausted; retry later.
501    Only available on Google Ads accounts
```

## listLocalServicesLeadConversations

```text
GET /v1/ads/local-services/leads/{leadId}/conversations
Security  bearerAuth
List lead conversations
Shows the calls (with recordings) and messages exchanged with one Google Local Services lead, oldest first.
Source  zernio-python/openapi.yaml:104003
path leadId  string
query accountId  string
query adAccountId?  string
query customerId?  string
query pageToken?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {customerId?: string, data?: array of {id?: ['string', 'null'], channel?: ['string', 'null'], participantType?: ['string', 'null'], eventDateTime?: ['string', 'null'], phoneCall?: {callDurationMillis?: ['integer', 'null'], callRecordingUrl?: ['string', 'null']}, message?: {text?: ['string', 'null'], attachmentUrls?: array of string}}, paging?: {nextPageToken?: ['string', 'null']}}  Lead conversations
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Google Ads operations budget exhausted; retry later.
501    Only available on Google Ads accounts
```

## getCampaignAnalytics

```text
GET /v1/ads/campaigns/{campaignId}/analytics
Security  bearerAuth
Get campaign analytics
Returns a campaign's performance summary and daily timeline, with optional breakdowns by age, gender and other audience dimensions.
Source  zernio-python/openapi.yaml:113574
path campaignId  string
query platform?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query breakdowns?  string
200  application/json CampaignAnalyticsResponse  Campaign analytics
202  application/json allOf(CampaignAnalyticsResponse, {backfillPending: boolean})  Meta only. Historical data is incomplete and backfill remains pending.
400    Invalid parameter (e.g. an unknown `breakdowns` dimension). The message lists the offending value(s) and the supported set.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429    The team's analytics read cap was reached (`details.scope` is `campaign-analytics`), or the Google operations budget or quota is exhausted without a cached impression-share result.
```

## generateKeywordIdeas

```text
POST /v1/ads/keywords/ideas
Security  bearerAuth
Generate keyword ideas
Suggests new keywords from seed keywords or a website using Google Keyword Planner, with search volume, competition and bid estimates.
Source  zernio-python/openapi.yaml:114133
body  application/json {accountId: string, adAccountId?: string, customerId?: string, seedKeywords?: array of string maxLength=80 minItems=1 maxItems=20, seedUrl?: string format="uri", countries?: array of string minLength=2 maxLength=2 minItems=1 maxItems=10, languageConstantId?: string default="1000", network?: string enum=["GOOGLE_SEARCH", "GOOGLE_SEARCH_AND_PARTNERS"] default="GOOGLE_SEARCH", includeAdultKeywords?: boolean, pageSize?: integer minimum=1 maximum=10000, pageToken?: string}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {customerId?: string, data?: array of object, aggregateMetricResults?: ['object', 'null'], paging?: {nextPageToken?: ['string', 'null']}}  Keyword idea rows (raw Keyword Planner shape)
400    Invalid input, or Google rejected the request; the message carries Google's error
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Zernio Google Ads burst limit (15 requests per minute per connected account, 120 per minute per user) or a Google rate limit reached; the message says which and when to retry.
501    Only supported on Google Ads
```

## generateKeywordHistoricalMetrics

```text
POST /v1/ads/keywords/historical-metrics
Security  bearerAuth
Get historical keyword metrics
Gets historical search volume, competition and bid ranges for up to 1,000 keywords from Google Keyword Planner.
Source  zernio-python/openapi.yaml:114196
body  application/json {accountId: string, adAccountId?: string, customerId?: string, keywords: array of string maxLength=80 minItems=1 maxItems=1000, countries?: array of string minLength=2 maxLength=2 minItems=1 maxItems=10, languageConstantId?: string default="1000", network?: string enum=["GOOGLE_SEARCH", "GOOGLE_SEARCH_AND_PARTNERS"] default="GOOGLE_SEARCH", includeAdultKeywords?: boolean, includeAverageCpc?: boolean}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {customerId?: string, data?: array of object, aggregateMetricResults?: ['object', 'null']}  Historical metric rows (raw Keyword Planner shape)
400    Invalid input, or Google rejected the request; the message carries Google's error
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429    Zernio Google Ads burst limit (15 requests per minute per connected account, 120 per minute per user) or a Google rate limit reached; the message says which and when to retry.
501    Only supported on Google Ads
```

## queryAdInsights

```text
GET /v1/ads/insights
Security  bearerAuth
Flexible live insights query
Runs a custom performance query against Meta, Google Ads or TikTok and returns the platform's rows as is, for reports the fixed endpoints don't cover. The account's platform picks the contract.
Source  zernio-python/openapi.yaml:114253
query accountId  string
query objectId?  string
query query?  string maxLength=10000
query adAccountId?  string
query reportType?  string enum=["BASIC", "AUDIENCE"] default="BASIC"
query dataLevel?  string enum=["AUCTION_ADVERTISER", "AUCTION_CAMPAIGN", "AUCTION_ADGROUP", "AUCTION_AD"]
query dimensions?  string
query metrics?  string
query page?  integer default=1 minimum=1
query pageSize?  integer default=100 minimum=1 maximum=1000
query customerId?  string
query pageToken?  string
query level?  string enum=["ad", "adset", "campaign", "account"]
query fields?  string
query breakdowns?  string
query actionBreakdowns?  string
query actionAttributionWindows?  string
query actionReportTime?  string
query useUnifiedAttributionSetting?  boolean
query filtering?  string
query datePreset?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query timeIncrement?  string
query limit?  integer default=25 minimum=1 maximum=500
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Meta: `query_too_large` when Meta refuses the query as too much data (code 1). Narrow the date range, level, breakdowns or limit, or run it with POST /v1/ads/insights/reports.
200  application/json {objectId?: string, adAccountId?: string, customerId?: string, fieldMask?: ['string', 'null'], data?: array of object, paging?: {after?: ['string', 'null'], nextPageToken?: ['string', 'null'], page?: integer, pageSize?: integer, totalRows?: integer, totalPages?: integer}}  Insight rows (raw platform shape)
400    Invalid input, or the platform rejected the query (unknown field, invalid breakdown combo, malformed GAQL); the message carries the platform's error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    TikTok: the connection cannot read that advertiser.
429    Platform rate limit reached. For Google this is the per-user burst limit or a Google rate limit; the message says which and when to retry. For Meta every throttle (codes 4, 17, 32, 613, 80000-80014) returns 429 `rate_limited` with `Retry-After`, even when Meta answers HTTP 400.
501    Only supported on Meta (facebook/instagram), Google Ads and TikTok
503    The access check timed out, or Meta could not complete the query. Retry once after the delay in `Retry-After`. If the query fails again, shorten the date range, ask for fewer fields or breakdowns, or run it with POST /v1/ads/insights/reports.
504    `temporarily_unavailable` when Google Ads or TikTok does not answer before the request deadline. Narrow the date range or breakdowns and retry.
```

## createAdInsightsReport

```text
POST /v1/ads/insights/reports
Security  bearerAuth
Submit async insights report
Starts a background Meta insights report for long date ranges or large accounts where a live query would be too slow.
Source  zernio-python/openapi.yaml:114408
body  application/json {accountId: string, objectId: string, level?: string enum=["ad", "adset", "campaign", "account"], fields?: string, breakdowns?: string, actionBreakdowns?: string, actionAttributionWindows?: array of string, actionReportTime?: string, useUnifiedAttributionSetting?: boolean, filtering?: array of {field: string, operator: string, value?: any}, datePreset?: string, fromDate?: string format="date", toDate?: string format="date", timeIncrement?: oneOf(integer minimum=1 maximum=90, string enum=["monthly", "all_days"])}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
202  application/json {reportRunId?: string, status?: string}  Report run submitted
400    Invalid input, or Meta rejected the report parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaRateLimited  Meta throttled the request (code `rate_limited`, `platform: meta`). Every Meta throttle returns 429 here, even when Meta itself answers HTTP 400:
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## getAdInsightsReport

```text
GET /v1/ads/insights/reports/{reportRunId}
Security  bearerAuth
Poll an async insights report run
Checks progress of a background Meta insights report and returns its results once it has finished.
Source  zernio-python/openapi.yaml:114479
path reportRunId  string
query accountId  string
query limit?  integer default=25 minimum=1 maximum=500
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {reportRunId?: string, status?: string, percentCompletion?: integer, dateStart?: string, dateStop?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Report run status (plus results when completed)
400    Invalid input, or the report run is not readable with this account's token
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaRateLimited  Meta throttled the request (code `rate_limited`, `platform: meta`). Every Meta throttle returns 429 here, even when Meta itself answers HTTP 400:
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## getAdAnalytics

```text
GET /v1/ads/{adId}/analytics
Security  bearerAuth
Get ad analytics
Returns one ad's performance summary and daily timeline, with optional audience breakdowns on Meta, TikTok and LinkedIn.
Source  zernio-python/openapi.yaml:114530
path adId  string
query fromDate?  string format="date"
query toDate?  string format="date"
query breakdowns?  string
409    Several active connections on the API key's profiles reach the ad account of this ad (code `ambiguous_account`), so the connection to act with is ambiguous. Keep one of them connected or move the others to a profile this key cannot access.
200  application/json AdAnalyticsResponse  Ad analytics
202  application/json allOf(AdAnalyticsResponse, {backfillPending: boolean})  Meta only. Historical data is incomplete and backfill remains pending.
400    Invalid parameter (e.g. an unknown `breakdowns` dimension). The message lists the offending value(s) and the supported set.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getTikTokSmartPlusMaterialReport

```text
GET /v1/ads/tiktok-smart-plus-materials
Security  bearerAuth
Per-creative performance inside TikTok Smart+ ads
Breaks a Smart+ ad (or ad group) down by creative material, one row per Spark post, video or image, from TikTok's Smart+ material report. For a Spark post `tiktokItemId` is the TikTok post id.
Source  zernio-python/openapi.yaml:115791
query accountId  string
query adAccountId  string
query startDate  string format="date"
query endDate  string format="date"
query level?  string enum=["ad", "adGroup"] default="ad"
query smartPlusAdIds?  string
query adGroupIds?  string
query page?  integer default=1 minimum=1
query pageSize?  integer default=100 minimum=1 maximum=1000
200  application/json {adAccountId?: string, level?: string enum=["ad", "adGroup"], startDate?: string, endDate?: string, page?: integer, pageSize?: integer, totalRows?: integer, totalPages?: integer, missingRows?: integer, rows?: array of {materialId?: string, materialType?: ['string', 'null'], tiktokItemId?: ['string', 'null'], name?: ['string', 'null'], smartPlusAdId?: ['string', 'null'], adGroupId?: ['string', 'null'], metrics?: {spend?: ['number', 'null'], impressions?: ['number', 'null'], clicks?: ['number', 'null'], cpc?: ['number', 'null'], addToCart?: ['number', 'null'], initiateCheckout?: ['number', 'null'], addPaymentInfo?: ['number', 'null'], purchases?: ['number', 'null'], purchaseValue?: ['number', 'null'], roas?: ['number', 'null']}}}  Material rows
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    accountId is not a TikTok or TikTok Ads connection (code feature_not_available).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The TikTok connection has no TikTok Ads token: connect TikTok Ads first (code ads_connection_required).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Retry later. Returned when:
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Creatives](14-ad-creatives.md)

Next · [Version 1 · Ad Library](16-ad-library.md)
