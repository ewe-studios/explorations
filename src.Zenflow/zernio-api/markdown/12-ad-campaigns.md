# Version 1 · Ad Campaigns

The Ad Campaigns group contains 72 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Campaigns operation"]
```


```mermaid
flowchart TD
    N0_0["listAds"] --> N0_1["Success 200, 202"]
    N1_0["Other responses for listAds"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listAds

```text
GET /v1/ads
Security  bearerAuth
List ads
Lists your ads with their performance over a date range, including ads created directly in each platform's ads manager.
Source  zernio-python/openapi.yaml:103304
query page?  integer default=1 minimum=1
query limit?  integer default=50 minimum=1 maximum=500
query source?  string enum=["zernio", "all"] default="all"
query status?  AdStatus
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "taboola", "applovin", "apple", "metaads", "tiktokads", "linkedinads", "pinterestads", "googleads", "xads", "openaiads", "redditads", "microsoftads", "amazonads", "tradedeskdsp", "snapchatads", "taboolaads", "applovinads", "appleads"]
query accountId?  string
query adAccountId?  string
query pageId?  string
query profileId?  string
query campaignId?  string
query adSetId?  string
query platformAdId?  string
query effectiveObjectStoryId?  string
query effectiveInstagramMediaId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query view?  string enum=["full", "summary"] default="full"
query includeMetrics?  boolean default=true
200  application/json AdsListResponse  Paginated ads
202  application/json allOf(AdsListResponse, {backfillPending: boolean})  Meta only. Historical data is incomplete and backfill remains pending.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## listGoogleRecommendations

```text
GET /v1/ads/recommendations
Security  bearerAuth
List Google Ads recommendations
Lists Google's optimization suggestions for an ad account, with the estimated impact of each.
Source  zernio-python/openapi.yaml:103476
query accountId  string
query adAccountId?  string
query customerId?  string
query campaignId?  string
query types?  string
200  application/json {adAccountId: string, recommendations: array of GoogleRecommendation, cachedAt: ['string', 'null'] format="date-time", stale: boolean}  Recommendations.
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
422    No Google Ads customer on this connection, or it needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    accountId is not a Google Ads connection.
```

## applyGoogleRecommendations

```text
POST /v1/ads/recommendations/apply
Security  bearerAuth
Apply Google Ads recommendations
Applies Google's optimization suggestions to an ad account, using Google's values or your own; the changes cannot be undone.
Source  zernio-python/openapi.yaml:103526
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, recommendations: array of {resourceName: string, parameters?: object} minItems=1 maxItems=100}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {adAccountId: string, results: array of GoogleRecommendationResult}  Per-recommendation outcome. A failed item does not stop the others.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Google Ads customer on this connection, or it needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    accountId is not a Google Ads connection.
```

## dismissGoogleRecommendations

```text
POST /v1/ads/recommendations/dismiss
Security  bearerAuth
Dismiss Google Ads recommendations
Dismisses Google optimization suggestions so Google stops showing them.
Source  zernio-python/openapi.yaml:103604
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, resourceNames: array of string minItems=1 maxItems=100}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {adAccountId: string, results: array of GoogleRecommendationResult}  Per-recommendation outcome. A failed item does not stop the others.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Google Ads customer on this connection, or it needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    accountId is not a Google Ads connection.
```

## listBidStrategies

```text
GET /v1/ads/bid-strategies
Security  bearerAuth
List portfolio bid strategies
Lists a Google Ads account's shared bid strategies with how many campaigns use each and how they performed.
Source  zernio-python/openapi.yaml:103652
query accountId  string
query adAccountId?  string
query customerId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {customerId?: string, currency?: string, strategies?: array of PortfolioBidStrategy, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Portfolio bid strategies
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget exhausted; retry later.
501    Only available on Google Ads accounts
```

## createBidStrategy

```text
POST /v1/ads/bid-strategies
Security  bearerAuth
Create portfolio bid strategy
Creates a Google Ads bid strategy that several campaigns can share, such as one target CPA or ROAS.
Source  zernio-python/openapi.yaml:103701
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name: string minLength=1 maxLength=255, type: string enum=["TARGET_CPA", "TARGET_ROAS", "MAXIMIZE_CONVERSIONS", "MAXIMIZE_CONVERSION_VALUE", "TARGET_IMPRESSION_SHARE"], targetCpa?: number, targetRoas?: number, targetImpressionShare?: allOf(GoogleTargetImpressionShare)}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {strategy?: {customerId?: string, id?: string, resourceName?: string}}  Bid strategy created
400    Invalid input, or Google rejected the strategy (e.g. shared-budget alignment). The message carries Google's error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    No Google Ads customer accounts on this connection. Reconnect Google Ads.
429    Google Ads operations budget exhausted; retry later.
501    Only available on Google Ads accounts
```

## updateBidStrategy

```text
PATCH /v1/ads/bid-strategies/{strategyId}
Security  bearerAuth
Update portfolio bid strategy
Renames a shared Google Ads bid strategy or changes its target CPA or ROAS.
Source  zernio-python/openapi.yaml:103760
path strategyId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name?: string minLength=1 maxLength=255, type?: string enum=["TARGET_CPA", "TARGET_ROAS", "MAXIMIZE_CONVERSIONS", "MAXIMIZE_CONVERSION_VALUE", "TARGET_IMPRESSION_SHARE"], targetCpa?: number, targetRoas?: number, targetImpressionShare?: allOf(GoogleTargetImpressionShare)}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {strategy?: {customerId?: string}}  Bid strategy updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget exhausted; retry later.
501    Only available on Google Ads accounts
```

## listSharedBudgets

```text
GET /v1/ads/shared-budgets
Security  bearerAuth
List shared budgets
Lists a Google Ads account's shared budgets and how many campaigns draw from each.
Source  zernio-python/openapi.yaml:103827
query accountId  string
query adAccountId?  string
200  application/json {customerId?: string, budgets?: array of {id?: string, name?: string, amount?: ['number', 'null'], type?: ['string', 'null'] enum=["daily", "lifetime", null], deliveryMethod?: ['string', 'null'], status?: ['string', 'null'], campaignCount?: integer}}  Shared budgets
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## createSharedBudget

```text
POST /v1/ads/shared-budgets
Security  bearerAuth
Create a shared budget
Creates a daily Google Ads budget that several campaigns can share.
Source  zernio-python/openapi.yaml:103874
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, name: string minLength=1 maxLength=255, amount: number, type?: string enum=["daily", "lifetime"] default="daily"}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json {budget?: {customerId?: string, id?: string, resourceName?: string}}  Shared budget created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    Lifetime budget requested.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## listAdKeywords

```text
GET /v1/ads/keywords
Security  bearerAuth
List Search keywords
Lists the keywords and negative keywords in your Google Search, Amazon Ads and Apple Ads ad groups.
Source  zernio-python/openapi.yaml:104070
query page?  integer default=1 minimum=1
query limit?  integer default=50 minimum=1 maximum=500
query accountId?  string
query adAccountId?  string
query profileId?  string
query campaignId?  string
query adSetId?  string
query status?  string enum=["active", "paused"]
query matchType?  string enum=["exact", "phrase", "broad", "unknown"]
query negative?  boolean
query search?  string maxLength=200
200  application/json {keywords?: array of AdKeywordListItem, pagination?: Pagination}  Paginated keywords
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addAdKeywords

```text
POST /v1/ads/keywords
Security  bearerAuth
Add Search ad-group keywords
Adds keywords, or negative keywords, to a Google Search, Amazon Ads or Apple Ads ad group without replacing the ones already there.
Source  zernio-python/openapi.yaml:104139
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, accountId: string, adSetId: string, keywords: array of anyOf(string, {text: string minLength=1 maxLength=80, matchType?: string enum=["exact", "phrase", "broad"]}) minItems=1 maxItems=1000, negative?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
201  application/json {keywords?: array of AdKeyword}  Keywords added
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## updateAdKeyword

```text
PATCH /v1/ads/keywords/{keywordId}
Security  bearerAuth
Update a Search keyword
Pauses, re-enables or sets the bid of a single Google Search, Amazon Ads or Apple Ads keyword. Send `status`, `cpcBid` or both.
Source  zernio-python/openapi.yaml:104215
header Idempotency-Key?  string maxLength=255
path keywordId  string
body  application/json {stage?: boolean, status?: string enum=["active", "paused"], cpcBid?: number}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {keyword?: AdKeyword}  Keyword updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Negative keywords have no status or bid on Google; they cannot be paused, enabled or given a bid.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeAdKeyword

```text
DELETE /v1/ads/keywords/{keywordId}
Security  bearerAuth
Remove a Search keyword
Removes a single keyword or negative keyword from a Google Search, Amazon Ads or Apple Ads ad group.
Source  zernio-python/openapi.yaml:104273
query stage?  boolean
header Idempotency-Key?  string maxLength=255
path keywordId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
200  application/json {removed?: boolean, keywordId?: string, platformCriterionId?: string, resourceName?: string, campaignId?: string, adSetId?: string}  Keyword removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdCampaigns

```text
GET /v1/ads/campaigns
Security  bearerAuth
List campaigns
Lists your campaigns with spend, impressions and clicks summed across their ads, plus each campaign's status and budget.
Source  zernio-python/openapi.yaml:108040
query includeEmpty?  boolean
query page?  integer default=1 minimum=1
query limit?  integer default=20 minimum=1 maximum=100
query source?  string enum=["zernio", "all"] default="all"
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "taboola", "applovin", "apple", "metaads", "tiktokads", "linkedinads", "pinterestads", "googleads", "xads", "openaiads", "redditads", "microsoftads", "amazonads", "tradedeskdsp", "snapchatads", "taboolaads", "applovinads", "appleads"]
query status?  anyOf(AdStatus, string enum=["not_deleted"])
query adAccountId?  string
query campaignId?  string
query pageId?  string
query accountId?  string
query profileId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query hasDelivery?  boolean
query minSpend?  number minimum=0
query includeMetrics?  boolean default=true
query live?  boolean default=false
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {campaigns?: array of AdCampaign, pagination?: Pagination}  Paginated campaigns
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## createAdCampaign

```text
POST /v1/ads/campaigns
Security  bearerAuth
Create a standalone campaign
Creates an empty campaign, paused, so you can add ad sets and ads to it afterwards.
Source  zernio-python/openapi.yaml:108146
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, accountId: string, adAccountId: string, name: string maxLength=255, goal: string enum=["engagement", "traffic", "awareness", "video_views", "lead_generation", "lead_conversion", "job_applicants", "conversions", "app_promotion", "catalog_sales", "page_likes", "page_visits"], isSkadnetworkAttribution?: boolean, promotedObject?: AdPromotedObject, buyingType?: string enum=["AUCTION", "RESERVED"], validateOnly?: boolean, specialAdCategories?: array of string enum=["HOUSING", "EMPLOYMENT", "CREDIT", "ISSUES_ELECTIONS_POLITICS", "FINANCIAL_PRODUCTS_SERVICES", "ONLINE_GAMBLING_AND_GAMING"], budgetAmount?: number, budgetType?: string enum=["daily", "lifetime"], status?: string enum=["ACTIVE", "PAUSED"] default="PAUSED", startDate?: string format="date-time", endDate?: string format="date-time", countries?: array of string, regions?: array of {key: string}, metros?: array of {key: string}, platformSpecificData?: oneOf(AmazonAdsCampaignPlatformData, AppLovinAdsPlatformData, AppleAdsCampaignPlatformData), locationTargetingType?: allOf(GoogleLocationTargetingType), bidStrategy?: string enum=["LOWEST_COST_WITHOUT_CAP", "LOWEST_COST_WITH_BID_CAP", "COST_CAP", "LOWEST_COST_WITH_MIN_ROAS"], bidAmount?: number, roasAverageFloor?: number, portfolioBidStrategyId?: string, targetImpressionShare?: allOf(GoogleTargetImpressionShare), manualCpc?: GoogleManualCpc, networkSettings?: GoogleNetworkSettings}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The create was validated and stored, and nothing was created on the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {validateOnly?: boolean, adAccountId?: string, campaignId?: string, objective?: string, status?: string}  Campaign validation passed without creating a campaign.
201  application/json {adAccountId?: string, campaignId?: string, objective?: string, status?: string enum=["ACTIVE", "PAUSED"]}  Campaign created
400    Invalid input, or Meta rejected the create
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
501    `validateOnly: true` outside Meta, or campaign-only creation on a platform that does not support it. Carries code `feature_not_available`.
```

## updateAdCampaignStatus

```text
PUT /v1/ads/campaigns/{campaignId}/status
Security  bearerAuth
Pause or resume a campaign
Pauses or resumes a campaign, leaving the on/off switches of its ad sets and ads as they are.
Source  zernio-python/openapi.yaml:108348
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {status: string enum=["active", "paused"], platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "apple"], accountId?: string, stage?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
200  application/json {status?: string enum=["active", "paused"], platformCampaignStatus?: ['string', 'null'], statusReadAt?: ['string', 'null'] format="date-time", updated?: integer enum=[0, 1], skipped?: integer enum=[0, 1], skippedReasons?: array of string}  Campaign status updated
400    Invalid input (including an invalid `accountId`, or `stage: true` with `accountId` on a campaign Zernio has not synced), campaign spans multiple accounts, or the platform refused the write (`platform_api_error`, see Retrying above)
401    Missing or invalid API key (`missing_credentials` / `invalid_credentials`), or the platform no longer accepts the connection's token (`reconnect_required`): reconnect the account, then retry.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. Two codes:
404    No ads found for this campaign
422    One of:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCampaignAdSchedule

```text
GET /v1/ads/campaigns/{campaignId}/ad-schedule
Security  bearerAuth
Read a campaign's ad schedule (dayparting)
Shows the days and hours a Google campaign runs and its bid adjustments, optionally with performance by day and hour.
Source  zernio-python/openapi.yaml:108476
path campaignId  string
query platform?  string enum=["google"]
query includePerformance?  boolean
query windowDays?  integer default=30 minimum=1 maximum=90
query fromDate?  string format="date"
query toDate?  string format="date"
200  application/json {campaignId?: string, schedule?: array of AdScheduleWindow, servesAroundTheClock?: boolean, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean, performance?: {windowDays?: ['integer', 'null'], byDayOfWeek?: array of {dayOfWeek?: string enum=["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"], impressions?: integer, clicks?: integer, cost?: number, conversions?: number}, byHour?: array of {hour?: integer minimum=0 maximum=23, impressions?: integer, clicks?: integer, cost?: number, conversions?: number}}}  The campaign's ad schedule
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Not a Google Ads campaign: ad schedules are a Google criterion.
```

## updateCampaignAdSchedule

```text
PUT /v1/ads/campaigns/{campaignId}/ad-schedule
Security  bearerAuth
Replace a campaign's ad schedule (dayparting)
Replaces the days and hours a Google campaign runs, or clears them so it serves around the clock.
Source  zernio-python/openapi.yaml:108569
path campaignId  string
body  application/json {stage?: boolean, schedule: array of {dayOfWeek: string enum=["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"], startHour: integer minimum=0 maximum=23, startMinute?: integer enum=[0, 15, 30, 45] default=0, endHour: integer minimum=0 maximum=24, endMinute?: integer enum=[0, 15, 30, 45] default=0, bidModifier?: ['number', 'null'] minimum=0.1 maximum=10} maxItems=42}
200  application/json {campaignId?: string, schedule?: array of AdScheduleWindow, servesAroundTheClock?: boolean}  The schedule as Google stored it
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The schedule breaks a Google rule: too many windows on a day, an overlap, a window that ends before it starts, minutes on hour 24, or a bid modifier outside 0.1-10.0.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Not a Google Ads campaign: ad schedules are a Google criterion.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## getCampaignBidding

```text
GET /v1/ads/campaigns/{campaignId}/bidding
Security  bearerAuth
Read a campaign's current bidding
Shows a Google campaign's current bidding strategy and targets, ready to prefill an edit.
Source  zernio-python/openapi.yaml:108684
path campaignId  string
query accountId  string
query platform  string enum=["google"]
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json allOf({campaignId?: string}, CampaignBidding)  Campaign bidding
400    Invalid input (accountId, adAccountId, or a non-numeric campaignId), or a platform other than "google"
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Not a Google Ads account: the connection behind accountId resolves to another platform.
```

## getAdCampaignDetails

```text
GET /v1/ads/campaigns/{campaignId}
Security  bearerAuth
Get live campaign details
Shows a Meta campaign's current settings straight from Meta, such as its objective, budget, bid strategy, schedule and delivery issues.
Source  zernio-python/openapi.yaml:108764
path campaignId  string
query accountId  string
query fields?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {campaign?: object}  The campaign as returned by Meta
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## updateAdCampaign

```text
PUT /v1/ads/campaigns/{campaignId}
Security  bearerAuth
Update a campaign
Changes a campaign's settings, such as its name, budget, bidding or tracking URLs.
Source  zernio-python/openapi.yaml:108805
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {stage?: boolean, platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "apple"], accountId?: string, bidStrategy?: allOf(BidStrategy), bidAmount?: number, roasAverageFloor?: number, portfolioBidStrategyId?: string, allowSharedBudgetUpdate?: boolean default=false, targetImpressionShare?: allOf(GoogleTargetImpressionShare), manualCpc?: GoogleManualCpc, networkSettings?: GoogleNetworkSettings, trackingUrlTemplate?: string, finalUrlSuffix?: string, sharedBudgetId?: ['string', 'null'], budget?: {amount: number, type: string enum=["daily", "lifetime"]}, name?: string maxLength=255, platformSpecificData?: {spendCap?: ['number', 'null']}}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {updated?: integer, name?: string, budget?: AdCampaignBudget, budgetLevel?: string enum=["campaign"], bidStrategy?: BidStrategy, bidAmount?: number, roasAverageFloor?: number, portfolioBidStrategyId?: string, targetImpressionShare?: GoogleTargetImpressionShare, manualCpc?: GoogleManualCpc, networkSettings?: GoogleNetworkSettings, trackingUrlTemplate?: string, finalUrlSuffix?: string, sharedBudgetId?: ['string', 'null'], platformSpecificData?: object}  Campaign updated
400    Invalid input, or a field the resolved platform does not support at the campaign level (see the support table)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Returned with these codes:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409    The campaign budget setup blocks this update, or the connection is inactive:
422    `ads_connection_required` (`stage: true` on X only): the X Ads connection has no OAuth 1.0a credentials, so the live read cannot run. Nothing is staged. Reconnect X Ads, then retry.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Operation not supported on this platform
```

## deleteAdCampaign

```text
DELETE /v1/ads/campaigns/{campaignId}
Security  bearerAuth
Delete a campaign
Deletes a campaign on its platform, including a campaign that never got any ads.
Source  zernio-python/openapi.yaml:109018
path campaignId  string
body  application/json {stage?: boolean, platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "apple"], accountId?: string, adAccountId?: string}
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409    One of three conflicts:
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
400  BadRequest  Invalid request
200  application/json {deleted?: boolean, adCount?: integer}  Campaign deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Operation not supported on this platform
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## listCampaignNegativeKeywords

```text
GET /v1/ads/campaigns/{campaignId}/negative-keywords
Security  bearerAuth
List campaign-level negative keywords
Lists the negative keywords set on a whole Google campaign, separate from ad group negatives.
Source  zernio-python/openapi.yaml:109154
path campaignId  string
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"]
200  application/json {keywords?: array of {criterionId?: string, text?: string, matchType?: string enum=["exact", "phrase", "broad"]}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Campaign-level negative keywords
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Campaign not found
429    Google Ads operations budget exhausted; retry later
501    Only available on Google Ads campaigns
```

## replaceCampaignNegativeKeywords

```text
PUT /v1/ads/campaigns/{campaignId}/negative-keywords
Security  bearerAuth
Replace campaign-level negative keywords
Replaces a Google campaign's full list of campaign-level negative keywords, or clears it.
Source  zernio-python/openapi.yaml:109208
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {stage?: boolean, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], keywords: array of KeywordEntry maxItems=10000}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
200  application/json {created?: integer, removed?: integer, keywords?: array of {criterionId?: string, text?: string, matchType?: string enum=["exact", "phrase", "broad"]}}  Campaign-level negative keywords replaced
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Campaign not found
429    Google Ads operations budget exhausted; retry later
501    Only available on Google Ads campaigns
```

## editCampaignNegativeKeywords

```text
PATCH /v1/ads/campaigns/{campaignId}/negative-keywords
Security  bearerAuth
Add or remove campaign-level negative keywords
Adds and removes single campaign-level negative keywords on a Google campaign without resending the full set.
Source  zernio-python/openapi.yaml:109280
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {stage?: boolean, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], add?: array of KeywordEntry maxItems=10000, remove?: array of KeywordEntry maxItems=10000}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {created?: integer, removed?: integer, keywords?: array of {criterionId?: string, text?: string, matchType?: string enum=["exact", "phrase", "broad"]}}  Campaign-level negative keywords changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Campaign not found
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
429    Google Ads operations budget exhausted; retry later
501    Only available on Google Ads campaigns
```

## bulkUpdateAdCampaignStatus

```text
POST /v1/ads/campaigns/bulk-status
Security  bearerAuth
Pause or resume many campaigns
Pauses or resumes up to 50 campaigns in one call, with a separate result per campaign so one failure does not block the rest.
Source  zernio-python/openapi.yaml:109354
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, status: string enum=["active", "paused"], campaigns: array of {platformCampaignId: string, platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "googleads", "tiktokads", "linkedinads", "pinterestads", "xads", "openaiads", "redditads", "microsoftads", "snapchat", "snapchatads"]} maxItems=50}
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
200  application/json {status?: string enum=["active", "paused"], totals?: {updated?: integer, skipped?: integer, failed?: integer}, results?: array of {platformCampaignId?: string, platform?: string, updated?: integer enum=[0, 1], skipped?: integer enum=[0, 1], platformCampaignStatus?: ['string', 'null'], error?: string, errorCode?: string, retryAfterSeconds?: integer}}  Per-campaign results
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Returned with code `ads_allowance_exceeded` when the team has no payment method on file and has reached the 500 free live ads: add a card to resume.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## duplicateAdCampaign

```text
POST /v1/ads/campaigns/{campaignId}/duplicate
Security  bearerAuth
Duplicate a campaign
Copies a campaign with its ad sets, ads, creatives and targeting, created paused so you can review it before launch.
Source  zernio-python/openapi.yaml:109447
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {stage?: boolean, platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "google"], deepCopy?: boolean default=true, statusOption?: string enum=["ACTIVE", "PAUSED", "INHERITED_FROM_SOURCE"] default="PAUSED", startTime?: string format="date-time", endTime?: string format="date-time", renameStrategy?: string enum=["DEEP_RENAME", "ONLY_TOP_LEVEL_RENAME", "NO_RENAME"], renamePrefix?: string, renameSuffix?: string, syncAfter?: boolean default=true}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {copiedCampaignId?: string, adSetIdMap?: object, adIdMap?: object, discovery?: string enum=["triggered", "skipped", "failed"], raw?: object}  Campaign duplicated
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    One of two refusals:
404    Source campaign not found
422    Google only: the campaign has settings a copy cannot carry, listed in the message. Nothing is created.
501    Operation not supported on this platform, or a Google campaign that is not Performance Max
```

## getCampaignTargeting

```text
GET /v1/ads/campaigns/{campaignId}/targeting
Security  bearerAuth
Read a Google campaign's device, location, excluded location, language, and user list targeting
Shows a Google campaign's device, location, excluded location, language and user list targeting, with its audience mode, so you can build an editor for it.
Source  zernio-python/openapi.yaml:109618
path campaignId  string
query platform?  string enum=["google"]
200  application/json {devices?: array of {device?: string enum=["MOBILE", "DESKTOP", "TABLET", "CONNECTED_TV"], included?: boolean, bidModifier?: ['number', 'null']}, locations?: array of {geoTargetId?: string, negative?: boolean, name?: ['string', 'null'], canonicalName?: ['string', 'null'], type?: ['string', 'null'], countryCode?: ['string', 'null']}, excludedLocations?: array of {geoTargetId?: string, negative?: boolean, name?: ['string', 'null'], canonicalName?: ['string', 'null'], type?: ['string', 'null'], countryCode?: ['string', 'null']}, excludedLocationsEditable?: boolean, languages?: array of {code?: string, id?: string, name?: string}, locationTargetingType?: ['string', 'null'] enum=["presence", "presence_or_interest", null], audienceInclude?: array of string, audienceExclude?: array of string, audienceMode?: ['string', 'null'] enum=["observation", "targeting", null], audienceModeEditable?: boolean, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Current campaign targeting
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404    Campaign not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads campaigns
```

## updateCampaignTargeting

```text
PUT /v1/ads/campaigns/{campaignId}/targeting
Security  bearerAuth
Edit a Google campaign's device, location, excluded location, language, user list, or audience mode targeting
Changes a Google campaign's device, location, excluded location, language or user list targeting, or its audience mode, after it was created. Google only; every other platform returns 501.
Source  zernio-python/openapi.yaml:109741
path campaignId  string
body  application/json {stage?: boolean, platform: string enum=["google"], targeting: {devices?: array of oneOf(string enum=["MOBILE", "DESKTOP", "TABLET", "CONNECTED_TV"], {device: string enum=["MOBILE", "DESKTOP", "TABLET", "CONNECTED_TV"], bidModifier: number}), locations?: oneOf(array of string, {countries?: array of string, regions?: array of oneOf(string, {key: string, name?: string}), cities?: array of oneOf(string, {key: string, name?: string}), zips?: array of oneOf(string, {key: string, name?: string}), metros?: array of oneOf(string, {key: string, name?: string})}), languages?: array of string, excludedLocations?: oneOf(array of string, {countries?: array of string, regions?: array of oneOf(string, {key: string, name?: string}), cities?: array of oneOf(string, {key: string, name?: string}), zips?: array of oneOf(string, {key: string, name?: string}), metros?: array of oneOf(string, {key: string, name?: string})}), locationTargetingType?: GoogleLocationTargetingType, audienceInclude?: array of string, audienceExclude?: array of string, audienceMode?: string enum=["observation", "targeting"]}}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {campaignId?: string, adGroupId?: string, updated?: array of string enum=["devices", "locations", "excludedLocations", "languages", "locationTargetingType", "audienceInclude", "audienceExclude", "audienceMode"], audienceInclude?: array of string, audienceExclude?: array of string, audienceMode?: ['string', 'null'] enum=["observation", "targeting", null], locationTargetingType?: ['string', 'null'] enum=["presence", "presence_or_interest", null], devices?: array of {device?: string enum=["MOBILE", "DESKTOP", "TABLET", "CONNECTED_TV"], included?: boolean, bidModifier?: ['number', 'null']}, locations?: array of {geoTargetId?: string, negative?: boolean, name?: ['string', 'null'], canonicalName?: ['string', 'null'], type?: ['string', 'null'], countryCode?: ['string', 'null']}, excludedLocations?: array of {geoTargetId?: string, negative?: boolean, name?: ['string', 'null'], canonicalName?: ['string', 'null'], type?: ['string', 'null'], countryCode?: ['string', 'null']}, languages?: array of {code?: string, id?: string, name?: string}}  Targeting updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Returned with one of these codes:
404    Campaign not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The campaign does not support a requested device or the edit would switch off every device.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads campaigns
```

## listAdSets

```text
GET /v1/ads/ad-sets
Security  bearerAuth
List ad sets
Lists ad sets (ad groups on Google) with their targeting, bidding and optimization settings, optionally for one campaign.
Source  zernio-python/openapi.yaml:109993
query accountId?  string
query adAccountId?  string
query campaignId?  string
query adSetId?  string
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "taboola", "applovin", "apple", "metaads", "tiktokads", "linkedinads", "pinterestads", "googleads", "xads", "openaiads", "redditads", "microsoftads", "amazonads", "tradedeskdsp", "snapchatads", "taboolaads", "applovinads", "appleads"]
query status?  AdStatus
query page?  integer default=1 minimum=1
query limit?  integer default=500 minimum=1 maximum=500
query live?  boolean default=false
query view?  string enum=["full", "summary"] default="full"
200  application/json {adSets?: array of {platformAdSetId?: string, platform?: string, adSetName?: ['string', 'null'], status?: ['string', 'null'], platformAdSetStatus?: ['string', 'null'], platformCampaignId?: ['string', 'null'], platformAdAccountId?: string, accountId?: ['string', 'null'], profileId?: string, currency?: ['string', 'null'], budget?: {amount?: number, type?: string enum=["daily", "lifetime"], daily?: number, lifetime?: number, pacing?: string}, schedule?: {startDate?: string format="date-time", endDate?: string format="date-time"}, targeting?: {include?: object, exclude?: object, audienceExpansionEnabled?: boolean, offsiteDeliveryEnabled?: boolean}, isExternal?: ['boolean', 'null'], platformCreatedAt?: ['string', 'null'] format="date-time", statusReadAt?: ['string', 'null'] format="date-time", optimizationGoal?: ['string', 'null'], billingEvent?: ['string', 'null'], bidStrategy?: ['string', 'null'], bidAmount?: ['number', 'null'], promotedObject?: ['object', 'null'], nativeSettings?: object, configReadAt?: ['string', 'null'] format="date-time"}, pagination?: Pagination}  Ad sets
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdSet

```text
POST /v1/ads/ad-sets
Security  bearerAuth
Create a standalone ad group
Creates an empty ad group under an existing campaign, ready for ads to be added later.
Source  zernio-python/openapi.yaml:110145
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, accountId: string, platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "snapchat"], campaignId: string, name: string minLength=1 maxLength=255, status?: string enum=["ACTIVE", "PAUSED"] default="PAUSED", maxCpc?: number, adAccountId?: string, customerId?: string, budgetAmount?: number, budgetType?: string enum=["daily", "lifetime"], startDate?: string, endDate?: string, targeting?: allOf(TargetingSpec), promotedObject?: {pixelId?: string, customEventType?: string}, optimizationGoal?: string, bidStrategy?: string enum=["LOWEST_COST_WITHOUT_CAP", "LOWEST_COST_WITH_BID_CAP", "COST_CAP"], bidAmount?: number}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The create was validated and stored, and nothing was created on the ad network.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {adSetId?: string, campaignId?: string}  Ad group created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. The code says why:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Reddit: the campaign is a Reddit Max campaign, the ad account has no pixel, or the pixel never received the conversion event
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Google Ads and Reddit Ads
```

## duplicateAdSet

```text
POST /v1/ads/ad-sets/{adSetId}/duplicate
Security  bearerAuth
Duplicate an ad set
Copies an ad set, optionally with its ads and into another campaign, created paused so you can review it before launch.
Source  zernio-python/openapi.yaml:110279
header Idempotency-Key?  string maxLength=255
path adSetId  string
body  application/json {stage?: boolean, platform: string enum=["facebook", "instagram", "tiktok"], campaignId?: string, deepCopy?: boolean default=true, statusOption?: string enum=["ACTIVE", "PAUSED", "INHERITED_FROM_SOURCE"] default="PAUSED", startTime?: string format="date-time", endTime?: string format="date-time", renameStrategy?: string enum=["DEEP_RENAME", "ONLY_TOP_LEVEL_RENAME", "NO_RENAME"], renamePrefix?: string, renameSuffix?: string, syncAfter?: boolean default=true, websiteOnly?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {copiedAdSetId?: string, copiedAdIds?: array of string, adIdMap?: object, discovery?: string enum=["triggered", "skipped", "failed"], raw?: object}  Ad set duplicated
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Forbidden. Codes:
404    Source ad set not found
501    Only supported on Meta (facebook/instagram) and TikTok
```

## duplicateAd

```text
POST /v1/ads/{adId}/duplicate
Security  bearerAuth
Duplicate an ad
Copies a single Meta ad, optionally into another ad set, created paused so you can review it before launch.
Source  zernio-python/openapi.yaml:110407
header Idempotency-Key?  string maxLength=255
path adId  string
body?  application/json {stage?: boolean, adSetId?: string, statusOption?: string enum=["ACTIVE", "PAUSED", "INHERITED_FROM_SOURCE"] default="PAUSED", renameStrategy?: string enum=["DEEP_RENAME", "ONLY_TOP_LEVEL_RENAME", "NO_RENAME"], renamePrefix?: string, renameSuffix?: string, syncAfter?: boolean default=true, reuseSourceCreative?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409    Several active connections on the API key's profiles reach the ad account of this ad (code `ambiguous_account`), so the connection to act with is ambiguous. Keep one of them connected or move the others to a profile this key cannot access.
200  application/json {copiedAdId?: string, discovery?: string enum=["triggered", "skipped", "failed"], raw?: object}  Ad duplicated
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Forbidden. Two codes:
404    Ad not found
501    Only supported on Meta (facebook/instagram)
```

## getAdSetDetails

```text
GET /v1/ads/ad-sets/{adSetId}
Security  bearerAuth
Get live ad-set details
Shows a Meta ad set's current settings straight from Meta, including its learning phase, budget, schedule and targeting.
Source  zernio-python/openapi.yaml:110526
path adSetId  string
query accountId  string
query fields?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adSet?: object}  The ad set as returned by Meta
400    Invalid input, or Meta rejected the query; the message carries Meta's error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## updateAdSet

```text
PUT /v1/ads/ad-sets/{adSetId}
Security  bearerAuth
Update an ad set
Changes an ad set's settings, such as its budget, bid strategy, status or delivery options. At least one updatable field is required.
Source  zernio-python/openapi.yaml:110567
header Idempotency-Key?  string maxLength=255
path adSetId  string
body  application/json {validateOnly?: boolean, stage?: boolean, platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "snapchat", "apple"], budget?: {amount?: number, type?: string enum=["daily", "lifetime"]}, status?: string enum=["active", "paused"], name?: string maxLength=255, bidStrategy?: allOf(BidStrategy), dsaBeneficiary?: string minLength=1 maxLength=100, dsaPayor?: string minLength=1 maxLength=100, regionalRegulatedCategories?: array of string minLength=1, regionalRegulationIdentities?: object, smartTargeting?: {audience?: boolean, interestsBehaviors?: boolean}, placements?: {publisherPlatforms?: array of string enum=["facebook", "instagram", "threads", "messenger", "audience_network", "whatsapp"], facebookPositions?: array of string enum=["feed", "right_hand_column", "marketplace", "story", "search", "instream_video", "facebook_reels", "facebook_reels_overlay", "profile_feed", "notification"], instagramPositions?: array of string enum=["stream", "story", "explore", "explore_home", "reels", "profile_feed", "ig_search", "profile_reels"], messengerPositions?: array of string enum=["messenger_home", "sponsored_messages", "story"], audienceNetworkPositions?: array of string enum=["classic", "rewarded_video"], threadsPositions?: array of string enum=["threads_stream"], whatsappPositions?: array of string enum=["status"], devicePlatforms?: array of string enum=["mobile", "desktop"]}, startDate?: string, endDate?: ['string', 'null'], rawTargeting?: object, targeting?: allOf(TargetingSpec), bidAmount?: number, roasAverageFloor?: number, valueRuleSetId?: string, valueRulesApplied?: boolean, platformSpecificData?: {searchMatch?: boolean, devices?: array of string enum=["IPHONE", "IPAD"] minItems=1, customerType?: string enum=["all", "new", "returning"], placements?: array of string enum=["PLACEMENT_TIKTOK", "PLACEMENT_PANGLE", "PLACEMENT_GLOBAL_APP_BUNDLE"] minItems=1, optimizationGoal?: string, billingEvent?: string, startDate?: string, endDate?: ['string', 'null'], dailyMinSpendTarget?: number, lifetimeMinSpendTarget?: number, customerLifecycle?: MetaCustomerLifecycle, adSchedule?: allOf(MetaAdSchedule), promotedObject?: {pixelId?: string, customEventType?: string, customEventStr?: string, pageId?: string, applicationId?: string, objectStoreUrl?: string, customConversionId?: string, productCatalogId?: string, productSetId?: string, offlineConversionDataSetId?: string, whatsappPhoneNumber?: string}}}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {validateOnly?: boolean, results?: array of AdWriteValidationResult, message?: string, budget?: AdBudget, budgetLevel?: string enum=["adset"], status?: string enum=["active", "paused"], platformAdSetStatus?: ['string', 'null'], platformCampaignStatus?: ['string', 'null'], statusReadAt?: ['string', 'null'] format="date-time", statusUpdated?: integer enum=[0, 1], statusSkipped?: integer enum=[0, 1], statusSkippedReasons?: array of string, bidStrategy?: BidStrategy, bidAmount?: ['number', 'null'], roasAverageFloor?: ['number', 'null'], platformSpecificData?: object, targeting?: object, startDate?: string, endDate?: ['string', 'null'], name?: string, valueRuleSetId?: string, valueRulesApplied?: boolean, smartTargeting?: object, placements?: any, dsaBeneficiary?: string, dsaPayor?: string, regionalRegulatedCategories?: array of string, regionalRegulationIdentities?: object}  Ad set updated
400    Invalid input, including:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Returned with these codes:
404    Ad set not found
409    Conflict. Nothing is written.
422    One of:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta: the ad set's live targeting could not be read, so the placements or targeting update was not written; or Meta answered success to a platformSpecificData.adSchedule update but kept the previous schedule (param platformSpecificData.adSchedule)
501    bidStrategy not supported on the platform (Meta, TikTok, OpenAI, Reddit and Apple Ads only)
```

## deleteAdSet

```text
DELETE /v1/ads/ad-sets/{adSetId}
Security  bearerAuth
Delete an ad set
Deletes an ad set and its ads while keeping the campaign, archiving it instead on platforms without a hard delete.
Source  zernio-python/openapi.yaml:111082
query stage?  boolean
path adSetId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {deleted?: boolean, adCount?: integer}  Ad set deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Ad set not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Operation not supported on this platform
```

## getAdSetTargeting

```text
GET /v1/ads/ad-sets/{adSetId}/targeting
Security  bearerAuth
Read an ad group's targeting and schedule
Shows a Reddit ad group's live targeting and schedule in the same shape PUT /v1/ads/ad-sets/{adSetId} takes, so you can prefill an editor.
Source  zernio-python/openapi.yaml:111124
path adSetId  string
query platform?  string enum=["reddit", "amazon", "snapchat", "linkedin", "apple"]
200  application/json {adSetId?: string, targeting?: allOf(TargetingSpec), startDate?: ['string', 'null'], endDate?: ['string', 'null'], unmappedTargeting?: {include?: {and?: array of {or?: object}}, exclude?: {or?: object}}, creatives?: array of {platformAdId?: string, status?: ['string', 'null'], creative?: {headline?: string, body?: string, description?: string, callToAction?: string, linkUrl?: string, imageUrl?: string, videoUrl?: string}}}  Current ad group targeting and schedule
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Ad set not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform has no ad set targeting read (every platform but Reddit, Amazon, Snapchat, LinkedIn and Apple Ads)
```

## updateAdSetStatus

```text
PUT /v1/ads/ad-sets/{adSetId}/status
Security  bearerAuth
Pause or resume a single ad set
Pauses or resumes one ad set without touching its campaign, its sibling ad sets or the switches of its ads.
Source  zernio-python/openapi.yaml:111225
header Idempotency-Key?  string maxLength=255
path adSetId  string
body  application/json {status: string enum=["active", "paused"], platform: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "apple"], accountId?: string, stage?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {status?: string enum=["active", "paused"], platformAdSetStatus?: ['string', 'null'], platformCampaignStatus?: ['string', 'null'], statusReadAt?: ['string', 'null'] format="date-time", updated?: integer enum=[0, 1], skipped?: integer enum=[0, 1], skippedReasons?: array of string}  Ad set status updated
400    Invalid input, including an invalid `accountId` or `stage: true` with `accountId` on an ad set Zernio has not synced
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    One of two refusals:
404    Ad set not found
409    Code `invalid_resource_state`: the ad set has no ads yet, and on this platform its switch is written through its ads. Add an ad first. A Reddit ad group with no ads is switched directly.
422    `ads_connection_required` (`stage: true` on X only): the X Ads connection has no OAuth 1.0a credentials, so the live read cannot run. Nothing is staged. Reconnect X Ads, then retry.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdTree

```text
GET /v1/ads/tree
Security  bearerAuth
Get campaign tree
Shows your campaigns with their ad sets and ads nested inside, with spend and results rolled up at every level.
Source  zernio-python/openapi.yaml:111342
query page?  integer default=1 minimum=1
query limit?  integer default=20 minimum=1 maximum=100
query source?  string enum=["zernio", "all"] default="all"
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "tradedesk", "snapchat", "taboola", "applovin", "apple", "metaads", "tiktokads", "linkedinads", "pinterestads", "googleads", "xads", "openaiads", "redditads", "microsoftads", "amazonads", "tradedeskdsp", "snapchatads", "taboolaads", "applovinads", "appleads"]
query status?  anyOf(AdStatus, string enum=["not_deleted"])
query adAccountId?  string
query pageId?  string
query accountId?  string
query profileId?  string
query campaignId?  string
query updatedSince?  string format="date-time"
query search?  string maxLength=500
query fromDate?  string format="date"
query toDate?  string format="date"
query hasDelivery?  boolean
query minSpend?  number minimum=0
query sort?  string enum=["newest", "oldest", "spend_desc", "spend_asc", "results_desc", "results_asc", "cost_per_result_asc", "cost_per_result_desc"] default="newest"
query timeIncrement?  integer enum=[1]
query dailyLevel?  string enum=["campaign", "adset", "ad"] default="campaign"
query compare?  string enum=["previous"]
query results?  boolean
query model?  string enum=["last_click", "first_touch", "last_non_direct", "linear", "position_based", "time_decay", "w_shaped"] default="last_click"
query depth?  string enum=["campaign", "adset", "ad"] default="ad"
200  application/json AdTreeResponse  Nested campaign tree with pagination
202  application/json allOf(AdTreeResponse, {backfillPending: boolean})  Meta only. Historical data is incomplete and backfill remains pending.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## listAdsByPerformance

```text
GET /v1/ads/performance
Security  bearerAuth
Rank ads by performance
Returns an ads account's ads ranked by spend, impressions, clicks, results or ROAS over a date range, each with its creative (type, thumbnail, headline, body, link) and campaign.
Source  zernio-python/openapi.yaml:111463
query accountId  string
query adAccountId?  string
query fromDate  string format="date"
query toDate  string format="date"
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "applovin", "snapchat", "taboola"]
query sortBy?  string enum=["spend", "impressions", "clicks", "conversions", "roas"] default="spend"
query limit?  integer default=50 minimum=1 maximum=100
200  application/json AdsPerformanceResponse  Ads ranked by `sortBy`. Ads with no delivery in the range are left out.
202  application/json allOf(AdsPerformanceResponse, {backfillPending: boolean})  Meta only. Historical data is incomplete and backfill remains pending.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getAdsTimeline

```text
GET /v1/ads/timeline
Security  bearerAuth
Get daily account metrics
Returns an ads account's spend, results and other metrics day by day, ready for a daily performance chart.
Source  zernio-python/openapi.yaml:111527
query accountId  string
query adAccountId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit", "microsoft", "amazon", "snapchat"]
query breakdown?  string enum=["adAccount"]
query compare?  string enum=["previous"]
200  application/json AdsTimelineResponse  Daily time series of aggregate metrics. Empty `rows` means the account has no ad activity in the range.
202  application/json allOf(AdsTimelineResponse, {backfillPending: boolean})  Meta only. Historical data is incomplete and backfill remains pending.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getAd

```text
GET /v1/ads/{adId}
Security  bearerAuth
Get ad details
Shows one ad with its creative, targeting, status and performance metrics.
Source  zernio-python/openapi.yaml:111605
path adId  string
query live?  boolean default=false
query accountId?  string
200  application/json {ad?: anyOf(SingleAdWithIssues, null), cachedAt?: ['string', 'null'] format="date-time", stale?: boolean, statusReadAt?: ['string', 'null'] format="date-time", darkPost?: {platform?: string enum=["facebook"], platformPostId?: string, pageId?: string, isDarkPost?: boolean, adId?: ['string', 'null'], accountId?: ['string', 'null'], facebookAccountId?: string, platformAdAccountIds?: array of string, firstSeenAt?: string format="date-time", lastActivityAt?: string format="date-time"}}  Ad details
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    `accountId` names a connection that is not Meta (unsynced ad reads are Meta only).
```

## updateAd

```text
PUT /v1/ads/{adId}
Security  bearerAuth
Update ad
Changes an ad's status, budget, targeting or creative and applies the change on the platform.
Source  zernio-python/openapi.yaml:111730
header Idempotency-Key?  string maxLength=255
path adId  string
body  application/json {validateOnly?: boolean, stage?: boolean, headlines?: array of GoogleRsaHeadline minItems=1 maxItems=15, descriptions?: array of GoogleRsaDescription minItems=1 maxItems=5, finalUrls?: array of string format="uri" minItems=1, path1?: string maxLength=15, path2?: string maxLength=15, assetGroup?: allOf(GooglePmaxAssetGroupUpdate), demandGen?: allOf(GoogleDemandGenUpdate), status?: string enum=["active", "paused"], budget?: {amount?: number, type?: string enum=["daily", "lifetime"]}, targeting?: {keywords?: array of oneOf(string, {text: string maxLength=80, matchType?: string enum=["exact", "phrase", "broad"]}), negativeKeywords?: array of oneOf(string, {text: string maxLength=80, matchType?: string enum=["exact", "phrase", "broad"]}), devices?: array of oneOf(string enum=["MOBILE", "DESKTOP", "TABLET", "CONNECTED_TV"], {device: string enum=["MOBILE", "DESKTOP", "TABLET", "CONNECTED_TV"], bidModifier?: number minimum=0 maximum=10}), ageMin?: integer minimum=13 maximum=65, ageMax?: integer minimum=13 maximum=65, countries?: array of string, locations?: oneOf(array of string, {countries?: array of string, regions?: array of {key: string, name?: string}, cities?: array of {key: string, name?: string}, zips?: array of {key: string, name?: string}, metros?: array of {key: string, name?: string}}), languages?: array of string, interests?: array of oneOf(string minLength=1, {id: string minLength=1, name?: string}), behaviors?: array of oneOf(string minLength=1, {id: string minLength=1, name?: string}), advantage_audience?: oneOf(integer enum=[0, 1], boolean)}, creative?: {promotion?: MetaPromotion, creativeFeatures?: MetaCreativeFeatures, messageExtensions?: MetaMessageExtensions, catalogFormat?: string enum=["single_image", "carousel_images_multi_items", "carousel_images_single_item", "carousel_slideshows"], headline?: string, longHeadline?: string minLength=1 maxLength=90, businessName?: string minLength=1 maxLength=25, squareImageUrl?: string format="uri", body?: string, bodies?: array of string minLength=1 minItems=1 maxItems=50, headlines?: array of string minLength=1 minItems=1 maxItems=50, description?: string maxLength=255, descriptions?: array of string minLength=1 minItems=1 maxItems=50, callToAction?: string, linkUrl?: string format="uri", imageUrl?: string format="uri", videoUrl?: string format="uri", videoId?: string, existingCreativeId?: string, leadGenFormId?: string, caption?: string minLength=1, placementAssets?: allOf(MetaPlacementAssets), callToActionLink?: MetaCallToActionLink}, name?: string maxLength=255}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
200  application/json {validateOnly?: boolean, results?: array of AdWriteValidationResult, ad?: SingleAdWithIssues, message?: string}  Ad updated
400    Invalid update. Causes:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Returned with one of these codes:
404    Ad not found (`ad_not_found`), or `account_not_found` when the ad's connection is on a profile this API key can't access and no active connection of the same user on the key's profiles reaches the ad account. With one, the write acts through it; with several, the answer is 409 `ambiguous_account`.
429    Two causes, both code `rate_limited`:
422    The edit cannot be applied. One of:
501    targeting or creative not supported on the platform (supported on Meta, TikTok, and LinkedIn)
502    Meta accepted the request then failed to produce the media (upload session, chunk transfer, processing timeout, or a response with no image hash). Inspect `platformError.reason`. Also returned with code `platform_api_error` when a Meta or LinkedIn targeting update cannot read the current targeting: nothing is written, so retry the request.
```

## deleteAd

```text
DELETE /v1/ads/{adId}
Security  bearerAuth
Cancel an ad
Deletes an ad on the platform while keeping its history, and removes empty parents only when they were created through this API.
Source  zernio-python/openapi.yaml:112235
query stage?  boolean
path adId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {message?: string}  Ad cancelled
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Ad not found (`ad_not_found`), or `account_not_found` when the ad's connection is on a profile this API key can't access and no active connection of the same user on the key's profiles reaches the ad account. With one, the write acts through it; with several, the answer is 409 `ambiguous_account`.
409    Code `ambiguous_account`: several connections of the caller reach this ad. Send `accountId` to pick one.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdStatus

```text
PUT /v1/ads/{adId}/status
Security  bearerAuth
Pause or resume a single ad
Pauses or resumes a single ad without touching its ad set, campaign or sibling ads.
Source  zernio-python/openapi.yaml:112316
header Idempotency-Key?  string maxLength=255
path adId  string
body  application/json {status: string enum=["active", "paused"], accountId?: string, stage?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
422    One of:
200  application/json {updated?: integer, skipped?: integer, status?: string, configuredStatus?: ['string', 'null'], message?: string}  Ad status updated (or skipped when no change was needed)
400    Invalid input, including an invalid `accountId` or `stage: true` with `accountId` on an ad Zernio has not synced
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. The code says why:
404    Ad not found (`ad_not_found`), or `account_not_found` when the ad's connection is on a profile this API key can't access and no active connection of the same user on the key's profiles reaches the ad account. With one, the write acts through it; with several, the answer is 409 `ambiguous_account`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCampaignAssets

```text
GET /v1/ads/campaigns/{campaignId}/assets
Security  bearerAuth
List campaign assets
Lists the sitelinks, callouts and other assets attached directly to a Google campaign, and its business name and logo with their approval status.
Source  zernio-python/openapi.yaml:112442
path campaignId  string
query accountId  string
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {campaignId?: string, sitelinks?: array of {assetResourceName?: string, campaignAssetResourceName?: string, text?: string, linkUrl?: string format="uri", description1?: string, description2?: string}, callouts?: array of {assetResourceName?: string, campaignAssetResourceName?: string, calloutText?: string}, structuredSnippets?: array of {assetResourceName?: string, campaignAssetResourceName?: string, header?: string, values?: array of string}, callAssets?: array of allOf({assetResourceName?: string, campaignAssetResourceName?: string}, GoogleListedCallAsset), images?: array of {assetResourceName?: string, campaignAssetResourceName?: string, imageUrl?: string format="uri", width?: integer, height?: integer}, businessNames?: array of allOf({assetResourceName?: string, campaignAssetResourceName?: string, text?: string}, GoogleBusinessAssetReview), businessLogos?: array of allOf({assetResourceName?: string, campaignAssetResourceName?: string, imageUrl?: string format="uri", width?: integer, height?: integer}, GoogleBusinessAssetReview), otherAssets?: array of allOf({campaignAssetResourceName?: string}, GoogleLinkedAsset), cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## attachCampaignAssets

```text
POST /v1/ads/campaigns/{campaignId}/assets
Security  bearerAuth
Attach campaign assets
Adds sitelinks, callouts, structured snippets, call assets (phone numbers), images, and a Search campaign's business name and logo to a Google campaign in one step.
Source  zernio-python/openapi.yaml:112658
path campaignId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, sitelinks?: array of GoogleSitelink minItems=1 maxItems=20, callouts?: array of string minLength=1 maxLength=25 minItems=1 maxItems=20, structuredSnippets?: array of GoogleStructuredSnippet minItems=1 maxItems=20, callAssets?: array of GoogleCallAsset minItems=1 maxItems=20, images?: array of string format="uri" minItems=1 maxItems=20, businessName?: string minLength=1 maxLength=25, businessLogo?: string format="uri"}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {campaignId?: string, sitelinkAssetResourceNames?: array of string, calloutAssetResourceNames?: array of string, structuredSnippetAssetResourceNames?: array of string, callAssetResourceNames?: array of string, imageAssetResourceNames?: array of string, businessNameAssetResourceName?: string, businessLogoAssetResourceName?: string, warnings?: array of string}  Assets created and attached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Nothing was attached: the business name or logo, the only assets sent, was refused (`invalid_field_value`, `param` names the field).
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## updateCampaignAssets

```text
PUT /v1/ads/campaigns/{campaignId}/assets
Security  bearerAuth
Update campaign assets
Edits a Google campaign's existing assets, such as sitelinks or callouts, in place; the change applies everywhere that asset is used.
Source  zernio-python/openapi.yaml:112851
path campaignId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, updates: array of GoogleAssetUpdate minItems=1 maxItems=20}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {updated?: integer}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## removeCampaignAssets

```text
DELETE /v1/ads/campaigns/{campaignId}/assets
Security  bearerAuth
Remove campaign assets
Detaches assets from a Google campaign without deleting them, so they stay in the account and on anything else they are attached to.
Source  zernio-python/openapi.yaml:112959
query stage?  boolean
path campaignId  string
query accountId  string
query adAccountId?  string
query customerId?  string
query assetResourceNames  array of string minItems=1
query campaignAssetResourceNames  array of string minItems=1
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {removed?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## listAdGroupAssets

```text
GET /v1/ads/ad-sets/{adSetId}/assets
Security  bearerAuth
List ad-group assets
Lists the sitelinks, callouts, snippets and images attached directly to a Google ad group, not those inherited from the campaign or account.
Source  zernio-python/openapi.yaml:113038
path adSetId  string
query accountId  string
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {adGroupId?: string, sitelinks?: array of {assetResourceName?: string, adGroupAssetResourceName?: string, text?: string, linkUrl?: string format="uri", description1?: string, description2?: string}, callouts?: array of {assetResourceName?: string, adGroupAssetResourceName?: string, calloutText?: string}, structuredSnippets?: array of {assetResourceName?: string, adGroupAssetResourceName?: string, header?: string, values?: array of string}, callAssets?: array of allOf({assetResourceName?: string, adGroupAssetResourceName?: string}, GoogleListedCallAsset), images?: array of {assetResourceName?: string, adGroupAssetResourceName?: string, imageUrl?: string format="uri", width?: integer, height?: integer}, otherAssets?: array of allOf({adGroupAssetResourceName?: string}, GoogleLinkedAsset), cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## attachAdGroupAssets

```text
POST /v1/ads/ad-sets/{adSetId}/assets
Security  bearerAuth
Attach ad-group assets
Creates sitelinks, callouts, structured snippets, call assets (phone numbers) or image assets and attaches them to a Google ad group in one step.
Source  zernio-python/openapi.yaml:113219
path adSetId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, sitelinks?: array of GoogleSitelink minItems=1 maxItems=20, callouts?: array of string minLength=1 maxLength=25 minItems=1 maxItems=20, structuredSnippets?: array of GoogleStructuredSnippet minItems=1 maxItems=20, callAssets?: array of GoogleCallAsset minItems=1 maxItems=20, images?: array of string format="uri" minItems=1 maxItems=20}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {adGroupId?: string, sitelinkAssetResourceNames?: array of string, calloutAssetResourceNames?: array of string, structuredSnippetAssetResourceNames?: array of string, callAssetResourceNames?: array of string, imageAssetResourceNames?: array of string}  Assets created and attached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## updateAdGroupAssets

```text
PUT /v1/ads/ad-sets/{adSetId}/assets
Security  bearerAuth
Update ad-group assets
Edits a Google ad group's existing assets in place; the change applies everywhere that asset is used.
Source  zernio-python/openapi.yaml:113386
path adSetId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, updates: array of GoogleAssetUpdate minItems=1 maxItems=20}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {updated?: integer}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## removeAdGroupAssets

```text
DELETE /v1/ads/ad-sets/{adSetId}/assets
Security  bearerAuth
Remove ad-group assets
Detaches assets from a Google ad group without deleting them, so they stay in the account and on anything else they are attached to.
Source  zernio-python/openapi.yaml:113495
query stage?  boolean
path adSetId  string
query accountId  string
query adAccountId?  string
query customerId?  string
query assetResourceNames  array of string minItems=1
query adGroupAssetResourceNames  array of string minItems=1
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {removed?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## getAdReview

```text
GET /v1/ads/{adId}/review
Security  bearerAuth
Read the platform's review verdict for an ad
Shows whether the platform approved an ad, where it may not deliver, and every rejection reason, without re-enabling a paused ad.
Source  zernio-python/openapi.yaml:113829
path adId  string
query accountId?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
200  application/json {adId?: ['string', 'null'], platform?: string, platformAdId?: string, synced?: boolean, review?: {approved?: ['boolean', 'null'], reviewStatus?: ['string', 'null'], forbiddenPlacements?: array of string, forbiddenAges?: array of string, forbiddenLocations?: array of string, forbiddenOperatingSystems?: array of string, rejections?: array of {reasons?: array of string, suggestion?: ['string', 'null'], forbiddenPlacements?: array of string, forbiddenAges?: array of string, forbiddenLocations?: array of string, content?: {type?: ['string', 'null'], text?: ['string', 'null'], imageId?: ['string', 'null'], videoId?: ['string', 'null'], musicId?: ['string', 'null']}}, approvalStatus?: ['string', 'null'], policyTopics?: array of GooglePolicyTopicEntry, assetGroup?: {primaryStatus: ['string', 'null'], primaryStatusReasons: array of string, assets: array of {assetResourceName: string, fieldType: ['string', 'null'], approvalStatus: ['string', 'null'], reviewStatus: ['string', 'null'], policyTopics: array of GooglePolicyTopicEntry}}, reviewFeedback?: {global?: object, placementSpecific?: object}, issues?: array of object, readAt?: string format="date-time"}}  The review verdict
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Ad not found, it has no platform ad id yet, or the platform has no review record for it.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on TikTok, Google and Meta (Facebook and Instagram ads). `accountId` naming a connection that is not Meta also answers 501.
```

## getTikTokSmartPlusAdReview

```text
GET /v1/ads/{adId}/tiktok-smart-plus-review
Security  bearerAuth
Review status of each creative in a TikTok Smart+ ad
Shows which Spark post, video or carousel of an Upgraded Smart+ ad TikTok approved or rejected, with every rejection reason, keyed by the TikTok post id for a Spark post.
Source  zernio-python/openapi.yaml:113989
path adId  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
200  application/json {adId?: string, platform?: string enum=["tiktok"], platformAdId?: string, smartPlusAdId?: string, review?: TikTokSmartPlusAdLevelReview, materials?: array of TikTokSmartPlusMaterialReview, readAt?: string format="date-time"}  The Smart+ ad's review verdict per creative
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Ad not found, it has no TikTok ad or ad group id yet, or no Smart+ ad of its ad group holds it. In the last case `details.listedSmartPlusAds` is how many Smart+ ads TikTok lists in the ad group, deleted ones included: 0 means the ad group lists none.
422    The TikTok ad is not an Upgraded Smart+ ad (read it with GET /v1/ads/{adId}/review)
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on TikTok
```

## listAdsAlerts

```text
GET /v1/ads/alerts
Security  bearerAuth
List ads that need attention
Lists what needs attention across your ads, most severe first:
Source  zernio-python/openapi.yaml:115324
query accountId?  string
query profileId?  string
query includeDismissed?  boolean default=false
200  application/json {alerts?: array of AdsAlert, counts?: {error?: integer, warning?: integer, info?: integer}}  Alerts, most severe first.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## dismissAdsAlert

```text
POST /v1/ads/alerts/{alertId}/dismiss
Security  bearerAuth
Dismiss an ads alert
Hides an alert from `GET /v1/ads/alerts` for 30 days for the calling user. If the problem is still there after
that, the alert comes back.
Source  zernio-python/openapi.yaml:115386
path alertId  string maxLength=200
200  application/json {id?: string, dismissed?: boolean, dismissedUntil?: string format="date-time"}  Dismissed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Dismissing is temporarily unavailable (code `feature_not_available`).
```

## listTikTokSmartPlusReviews

```text
GET /v1/ads/tiktok-smart-plus-reviews
Security  bearerAuth
Review status of every TikTok Smart+ ad of an advertiser
Returns the review verdict of every Upgraded Smart+ ad of one TikTok advertiser, with each creative's verdict, in one paginated read.
Source  zernio-python/openapi.yaml:115896
query accountId  string
query adAccountId  string
query includeDeleted?  boolean default=false
query maxAgeSeconds?  integer default=3600 minimum=600 maximum=86400
query page?  integer default=1 minimum=1
query pageSize?  integer default=500 minimum=1 maximum=1000
200  application/json {adAccountId?: string, includeDeleted?: boolean, maxAgeSeconds?: integer, page?: integer, pageSize?: integer, totalPages?: integer, totalSmartPlusAds?: integer, listing?: {readAt?: string format="date-time", source?: string enum=["fresh", "fallback"], error?: {tiktokCode?: ['integer', 'null'], message?: string}}, reviewError?: {tiktokCode?: ['integer', 'null'], message?: string}, counts?: {fresh?: integer, stale?: integer, pending?: integer, failed?: integer}, oldestReadAt?: ['string', 'null'] format="date-time", items?: array of {smartPlusAdId?: string, adGroupId?: ['string', 'null'], campaignId?: ['string', 'null'], review?: TikTokSmartPlusAdLevelReview, materials?: array of TikTokSmartPlusMaterialReview, readAt?: string format="date-time"}, failedSmartPlusAds?: array of {smartPlusAdId?: string, adGroupId?: ['string', 'null'], campaignId?: ['string', 'null'], error?: {tiktokCode?: ['integer', 'null'], message?: string}, refusedAt?: ['string', 'null'] format="date-time"}, incomplete?: boolean, allFresh?: boolean, pendingSmartPlusAdIds?: array of string, retryAfterSeconds?: ['integer', 'null'], refreshState?: string enum=["ok", "paused", "refused", "error"]}  The reviews of one page of the advertiser's Smart+ ads. Check `incomplete`: when true, some Smart+ ads of the page were never read. `allFresh` says whether every review is within `maxAgeSeconds`.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    accountId is not a TikTok or TikTok Ads connection (code feature_not_available).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The TikTok connection has no TikTok Ads token: connect TikTok Ads first (code ads_connection_required).
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## listCampaignNegativeKeywordLists

```text
GET /v1/ads/campaigns/{campaignId}/negative-keyword-lists
Security  bearerAuth
List campaign negative lists
Lists the shared negative keyword lists attached to a Google campaign, separate from its own campaign-level negatives.
Source  zernio-python/openapi.yaml:118723
path campaignId  string
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"]
200  application/json {lists?: array of AdNegativeKeywordList, customerId?: string, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Successful response.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access and permission to the selected account are required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409    Ambiguous campaign or account selection. Use a profile-scoped key. A list still attached to a campaign may also be rejected by Google. The account may also be inactive or need reconnection (code ads_connection_required). Reconnect it and read GET /v1/accounts for its current ID before retrying.
422    Google Ads connection is missing or unavailable.
429    Google Ads operations budget or platform quota exhausted.
501    Available only on Google Ads.
```

## replaceCampaignNegativeKeywordLists

```text
PUT /v1/ads/campaigns/{campaignId}/negative-keyword-lists
Security  bearerAuth
Replace campaign negative lists
Sets exactly which shared negative keyword lists apply to a Google campaign, or detaches them all, without changing the lists themselves.
Source  zernio-python/openapi.yaml:118843
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {stage?: boolean, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], listIds: array of string maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {created?: integer, removed?: integer, customerId?: string}  Successful response.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access and permission to the selected account are required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409    Ambiguous campaign or account selection. Use a profile-scoped key. A list still attached to a campaign may also be rejected by Google. The account may also be inactive or need reconnection (code ads_connection_required). Reconnect it and read GET /v1/accounts for its current ID before retrying.
422    Google Ads connection is missing or unavailable.
429    Google Ads operations budget or platform quota exhausted.
501    Available only on Google Ads.
```

## editCampaignNegativeKeywordLists

```text
PATCH /v1/ads/campaigns/{campaignId}/negative-keyword-lists
Security  bearerAuth
Attach or detach campaign negative lists
Attaches and detaches single shared negative keyword lists on a Google campaign without resending the full set. The lists and their keywords are not changed.
Source  zernio-python/openapi.yaml:118975
header Idempotency-Key?  string maxLength=255
path campaignId  string
body  application/json {stage?: boolean, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], add?: array of string maxItems=20, remove?: array of string maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {created?: integer, removed?: integer, customerId?: string}  Successful response.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access and permission to the selected account are required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409    Ambiguous campaign or account selection. Use a profile-scoped key. A list still attached to a campaign may also be rejected by Google. The account may also be inactive or need reconnection (code ads_connection_required). Reconnect it and read GET /v1/accounts for its current ID before retrying.
422    Google Ads connection is missing or unavailable.
429    Google Ads operations budget or platform quota exhausted.
501    Available only on Google Ads.
```

## boostPost

```text
POST /v1/ads/boost
Security  bearerAuth
Boost post as ad
Turns an already published post into a paid ad that keeps the post's likes and comments, creating the campaign around it.
Source  zernio-python/openapi.yaml:124258
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, creativeFeatures?: MetaCreativeFeatures, postId?: string, platformPostId?: string, accountId: string, adAccountId: string, name: string maxLength=255, campaignName?: string maxLength=255, adSetName?: string maxLength=255, goal: string enum=["engagement", "traffic", "awareness", "video_views", "lead_generation", "conversions", "app_promotion"], adSetId?: string, existingCampaignId?: string, identityId?: string, identityType?: string enum=["TT_USER", "CUSTOMIZED_USER", "BC_AUTH_TT"], budgetAmount?: number, budgetType?: string enum=["daily", "lifetime"], lifetimeBudgetCap?: number, budget?: {amount: number, type: string enum=["daily", "lifetime"]}, instagramAccountId?: string, destinationType?: string enum=["INSTAGRAM_PROFILE", "WEBSITE", "ON_AD", "MESSENGER", "WHATSAPP", "INSTAGRAM_DIRECT"], whatsappPhoneNumber?: string, workflowId?: string, currency?: string minLength=3 maxLength=3, startDate?: string format="date-time", endDate?: string format="date-time", schedule?: {startDate?: string format="date-time", endDate?: string format="date-time"}, targeting?: {ageMin?: integer minimum=13 maximum=65, ageMax?: integer minimum=13 maximum=65, gender?: string enum=["all", "male", "female"], languages?: array of string, countries?: array of string, regions?: array of {key: string, name?: string}, cities?: array of {key: string, name?: string, radius?: number, distanceUnit?: string enum=["mile", "kilometer"]}, zips?: array of {key: string, name?: string}, metros?: array of {key: string, name?: string}, customLocations?: array of {latitude: number minimum=-90 maximum=90, longitude: number minimum=-180 maximum=180, radius: number, distanceUnit: string enum=["mile", "kilometer"], name?: string, address?: string}, interests?: array of {id: string, name: string}, advantage_audience?: oneOf(integer enum=[0, 1], boolean)}, rawTargeting?: object, metaSavedAudienceId?: string, bidStrategy?: allOf(BidStrategy), bidAmount?: number, roasAverageFloor?: number, platformSpecificData?: oneOf(LinkedInAdsPlatformData, MetaAdsPlatformData, TikTokAdsPlatformData), tracking?: {pixelId?: string, urlTags?: array of {key?: string, value?: string}}, specialAdCategories?: array of string enum=["HOUSING", "EMPLOYMENT", "CREDIT", "FINANCIAL_PRODUCTS_SERVICES", "ISSUES_ELECTIONS_POLITICS", "ONLINE_GAMBLING_AND_GAMING"], specialAdCategoryCountry?: array of string, regionalRegulatedCategories?: array of string, regionalRegulationIdentities?: object, linkUrl?: string format="uri", callToAction?: string, sparkAuthCode?: string, smartPlus?: boolean, sparkPosts?: array of {platformPostId: string, sparkAuthCode: string} minItems=1 maxItems=50, promoCodes?: array of {discountType: string enum=["PERCENTAGE", "CASH"], discountValue: number, discountCurrency?: string, promoCode?: string maxLength=30, minimumPurchaseType?: string enum=["QUANTITY", "SUBTOTAL"], minimumPurchaseValue?: number, minimumPurchaseCurrency?: string} minItems=1 maxItems=10, promotedObject?: {pixelId?: string, customEventType?: string, customEventStr?: string, customConversionId?: string}, dsaBeneficiary?: string maxLength=100, dsaPayor?: string maxLength=100, leadGenFormId?: string, status?: string enum=["ACTIVE", "PAUSED"], campaignStatus?: string enum=["ACTIVE", "PAUSED"], adSetStatus?: string enum=["ACTIVE", "PAUSED"], adStatus?: AdActivationStatus, budgetLevel?: string enum=["adset", "campaign"], attributionSpec?: array of {eventType: string enum=["CLICK_THROUGH", "VIEW_THROUGH", "ENGAGED_VIDEO_VIEW"], windowDays: integer enum=[1, 7, 28]} minItems=1 maxItems=3, bodies?: array of string minItems=1 maxItems=5, retryOnServerError?: boolean, rehostOnInstagramVideoRejection?: boolean, smartTargeting?: {audience?: boolean, interestsBehaviors?: boolean}, optimizationGoal?: string, metaObjective?: string enum=["OUTCOME_ENGAGEMENT"], validateOnly?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
404    Code `account_not_found` (`accountId`), or `post_not_found` (`postId`) when a Zernio post id matches no post this key can reach. A post published outside Zernio goes in platformPostId.
200  application/json {validateOnly?: boolean, results?: array of {node?: string enum=["campaign", "adSet", "creative", "ad"], status?: string enum=["validated", "skipped", "unverified"], reason?: string}, message?: string}  validateOnly dry-run passed (Meta), nothing was created
201  application/json {ad?: SingleAdWithIssues, message?: string, instagramVideoFallback?: InstagramVideoFallback, recoveredWrites?: MetaRecoveredWrites, managedReview?: allOf(ManagedAdReview), warnings?: array of string}  Ad created
400    Missing required fields or invalid values, `validateOnly: true` outside Meta, `dryRun` sent, or a Meta validateOnly validation failure (verbatim)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing. Also returned with these codes:
409    The account may also be inactive or need reconnection (code ads_connection_required). Reconnect it and read GET /v1/accounts for its current ID before retrying.
An identical boost request is already in progress (with or without
an Idempotency-Key). Wait for it to finish instead of retrying.
422    Returned with one of these codes:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## listGoogleAssetGroups

```text
GET /v1/ads/campaigns/{campaignId}/asset-groups
Security  bearerAuth
List Performance Max asset groups
Lists a Performance Max campaign's asset groups with their linked text, image and YouTube assets.
Source  zernio-python/openapi.yaml:124981
path campaignId  string
200  application/json {assetGroups: array of GooglePmaxAssetGroup, cachedAt: ['string', 'null'] format="date-time", stale: boolean}  Asset groups and linked assets.
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429    Google quota or operation budget exhausted with no cached response.
501    Campaign is not on Google Ads.
```

## createGoogleAssetGroup

```text
POST /v1/ads/campaigns/{campaignId}/asset-groups
Security  bearerAuth
Create a Performance Max asset group
Adds an asset group with its assets and optional product targeting to a Performance Max campaign, or just validates it without creating anything.
Source  zernio-python/openapi.yaml:125062
path campaignId  string
body  application/json {stage?: boolean, name: string minLength=1 maxLength=128, finalUrls: array of string format="uri" minItems=1 maxItems=10, finalMobileUrls?: array of string format="uri" minItems=1 maxItems=10, path1?: string maxLength=15, path2?: string maxLength=15, status?: string enum=["ENABLED", "PAUSED"] default="PAUSED", assets?: array of GoogleAssetGroupAssetLink maxItems=100, listingGroupFilter?: GoogleListingGroupTree, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json {assetGroup: {id: string, resourceName: string, campaignId: string}}  Asset group created.
200  application/json {validateOnly?: boolean, message?: string}  validateOnly request accepted by Google. Nothing was created.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Google Ads connection needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    Campaign is not on Google Ads.
```

## getGoogleAssetGroup

```text
GET /v1/ads/campaigns/{campaignId}/asset-groups/{assetGroupId}
Security  bearerAuth
Get a Performance Max asset group
Shows one Performance Max asset group with its linked assets, ad strength, status and product targeting tree.
Source  zernio-python/openapi.yaml:125140
path campaignId  string
path assetGroupId  string
200  application/json {assetGroup: GooglePmaxAssetGroupDetail, cachedAt: ['string', 'null'] format="date-time", stale: boolean}  The asset group.
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
422    Google Ads connection needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    Campaign is not on Google Ads.
```

## updateGoogleAssetGroup

```text
PATCH /v1/ads/campaigns/{campaignId}/asset-groups/{assetGroupId}
Security  bearerAuth
Update a Performance Max asset group
Changes a Performance Max asset group's name, status, final URLs or display paths.
Source  zernio-python/openapi.yaml:125176
path campaignId  string
path assetGroupId  string
body  application/json {stage?: boolean, name?: string minLength=1 maxLength=128, status?: string enum=["ENABLED", "PAUSED"], finalUrls?: array of string format="uri" minItems=1 maxItems=10, finalMobileUrls?: array of string format="uri" minItems=1 maxItems=10, path1?: ['string', 'null'] maxLength=15, path2?: ['string', 'null'] maxLength=15, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {assetGroupId?: string, updated?: array of string, validateOnly?: boolean}  Updated (or validated).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Google Ads connection needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    Campaign is not on Google Ads.
```

## removeGoogleAssetGroup

```text
DELETE /v1/ads/campaigns/{campaignId}/asset-groups/{assetGroupId}
Security  bearerAuth
Remove a Performance Max asset group
Permanently removes an asset group from a Performance Max campaign (this cannot be undone).
Source  zernio-python/openapi.yaml:125229
query stage?  boolean
path campaignId  string
path assetGroupId  string
query validateOnly?  boolean default=false
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {assetGroupId?: string, removed?: boolean, validateOnly?: boolean}  Removed (or validated).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Google Ads connection needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    Campaign is not on Google Ads.
```

## editGoogleAssetGroupAssets

```text
POST /v1/ads/campaigns/{campaignId}/asset-groups/{assetGroupId}/assets
Security  bearerAuth
Link or unlink asset group assets
Links new or existing assets to a Performance Max asset group and unlinks others in one change, keeping unlinked assets in the account library.
Source  zernio-python/openapi.yaml:125269
path campaignId  string
path assetGroupId  string
body  application/json {stage?: boolean, link?: array of GoogleAssetGroupAssetLink maxItems=100, unlink?: array of GoogleAssetGroupAssetUnlink maxItems=100, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {assetGroupId?: string, linked?: integer, unlinked?: integer, validateOnly?: boolean}  Links applied (or validated).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Google Ads connection needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    Campaign is not on Google Ads.
```

## replaceGoogleListingGroupFilters

```text
PUT /v1/ads/campaigns/{campaignId}/asset-groups/{assetGroupId}/listing-group-filters
Security  bearerAuth
Replace an asset group's listing-group tree
Replaces the product targeting tree of a Performance Max retail asset group; only works on campaigns linked to Merchant Center.
Source  zernio-python/openapi.yaml:125326
path campaignId  string
path assetGroupId  string
body  application/json {stage?: boolean, tree: GoogleListingGroupTree, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {assetGroupId?: string, removed?: integer, created?: integer, validateOnly?: boolean}  Tree replaced (or validated).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Google Ads connection needs reconnecting.
429    Google quota or the Zernio Google operations burst limit is exhausted.
501    Campaign is not on Google Ads.
```

## createStandaloneAd

```text
POST /v1/ads/create
Security  bearerAuth
Create standalone ad
Creates a paid ad with your own creative, building the campaign and ad set it needs or adding it to existing ones.
Source  zernio-python/openapi.yaml:125379
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, accountId: string, adAccountId: string, name?: string maxLength=255, campaignName?: string maxLength=255, adSetName?: string maxLength=255, adName?: string maxLength=255, tracking?: AdTracking, goal?: string enum=["engagement", "traffic", "awareness", "video_views", "lead_generation", "lead_conversion", "conversions", "app_promotion", "catalog_sales", "page_likes", "page_visits", "job_applicants"], smartTargeting?: {audience?: boolean, interestsBehaviors?: boolean}, optimizationGoal?: string, billingEvent?: string, buyingType?: string enum=["AUCTION", "RESERVED"] default="AUCTION", rfPredictionId?: string, promotion?: MetaPromotion, creativeFeatures?: MetaCreativeFeatures, catalogFormat?: string enum=["single_image", "carousel_images_multi_items", "carousel_images_single_item", "carousel_slideshows"], catalogIntroCards?: array of {imageUrl: string format="uri", headline: string minLength=1 maxLength=255, description?: string maxLength=255, linkUrl?: string format="uri", callToAction?: string} minItems=1 maxItems=3, messageExtensions?: MetaMessageExtensions, multiAdvertiser?: string enum=["OPT_IN", "OPT_OUT"], aiDisclosure?: string enum=["OPT_IN", "OPT_OUT"], websiteOnly?: boolean, allowComments?: boolean, retryOnServerError?: boolean, validateOnly?: boolean, budgetAmount?: number, budgetType?: string enum=["daily", "lifetime"], status?: string enum=["ACTIVE", "PAUSED"], campaignStatus?: string enum=["ACTIVE", "PAUSED"], adSetStatus?: string enum=["ACTIVE", "PAUSED"], adStatus?: AdActivationStatus, budgetLevel?: string enum=["adset", "campaign"], currency?: string minLength=3 maxLength=3, headline?: string, longHeadline?: string maxLength=90, body?: string, description?: string maxLength=255, bodies?: array of string minItems=1 maxItems=5, headlines?: array of string maxLength=255 minItems=1 maxItems=5, descriptions?: array of string maxLength=255 minItems=1 maxItems=5, callToAction?: string enum=["BOOK_TRAVEL", "CONTACT_US", "DONATE", "DONATE_NOW", "DOWNLOAD", "GET_DIRECTIONS", "GO_LIVE", "INTERESTED", "LEARN_MORE", "SEE_DETAILS", "LIKE_PAGE", "MESSAGE_PAGE", "RAISE_MONEY", "SAVE", "SEND_TIP", "SHOP_NOW", "SIGN_UP", "VIEW_INSTAGRAM_PROFILE", "INSTAGRAM_MESSAGE", "LOYALTY_LEARN_MORE", "PURCHASE_GIFT_CARDS", "PAY_TO_ACCESS", "SEE_MORE", "TRY_IN_CAMERA", "WHATSAPP_LINK", "GET_IN_TOUCH", "TRY_NOW", "ASK_A_QUESTION", "START_A_CHAT", "CHAT_NOW", "ASK_US", "CHAT_WITH_US", "SHOP_ON_RETAILER", "BOOK_NOW", "CHECK_AVAILABILITY", "ORDER_NOW", "WHATSAPP_MESSAGE", "GET_MOBILE_APP", "INSTALL_MOBILE_APP", "USE_MOBILE_APP", "INSTALL_APP", "USE_APP", "PLAY_GAME", "TRY_DEMO", "WATCH_VIDEO", "WATCH_MORE", "OPEN_LINK", "NO_BUTTON", "LISTEN_MUSIC", "MOBILE_DOWNLOAD", "GET_OFFER", "GET_OFFER_VIEW", "BUY_NOW", "BUY_TICKETS", "UPDATE_APP", "BET_NOW", "ADD_TO_CART", "SELL_NOW", "GET_SHOWTIMES", "LISTEN_NOW", "GET_EVENT_TICKETS", "REMIND_ME", "SEARCH_MORE", "PRE_REGISTER", "SWIPE_UP_PRODUCT", "SWIPE_UP_SHOP", "PLAY_GAME_ON_FACEBOOK", "VISIT_WORLD", "OPEN_INSTANT_APP", "JOIN_GROUP", "GET_PROMOTIONS", "SEND_UPDATES", "INQUIRE_NOW", "VISIT_PROFILE", "CHAT_ON_WHATSAPP", "EXPLORE_MORE", "CONFIRM", "JOIN_CHANNEL", "MAKE_AN_APPOINTMENT", "ASK_ABOUT_SERVICES", "BOOK_A_CONSULTATION", "GET_A_QUOTE", "BUY_VIA_MESSAGE", "ASK_FOR_MORE_INFO", "VIEW_PRODUCT", "VIEW_CHANNEL", "WATCH_LIVE_VIDEO", "JOIN_LIVE_VIDEO", "IMAGINE", "WATCH_NOW", "STREAM_NOW", "BUY_ACTIVITY_TICKETS", "CALL", "MISSED_CALL", "CALL_NOW", "CALL_ME", "APPLY_NOW", "BUY", "GET_QUOTE", "SUBSCRIBE", "RECORD_NOW", "VOTE_NOW", "GIVE_FREE_RIDES", "REGISTER_NOW", "OPEN_MESSENGER_EXT", "EVENT_RSVP", "CIVIC_ACTION", "SEND_INVITES", "REFER_FRIENDS", "REQUEST_TIME", "SEE_MENU", "SEARCH", "TRY_IT", "TRY_ON", "LINK_CARD", "DIAL_CODE", "FIND_YOUR_GROUPS", "START_ORDER", "REGISTER", "JOIN", "ATTEND", "REQUEST_DEMO", "VIEW_QUOTE", "APPLY"], linkUrl?: string format="uri", callToActionLink?: MetaCallToActionLink, leadGenFormId?: string, imageUrl?: string format="uri", images?: {landscape?: string format="uri", square?: string format="uri", logo?: string format="uri"}, video?: {url?: string format="uri", id?: string, thumbnailUrl?: string format="uri"}, creatives?: array of {creativeFeatures?: MetaCreativeFeatures, name?: string maxLength=255, headline: string maxLength=255, body: string, description?: string maxLength=255, imageUrl?: string format="uri", video?: {url: string format="uri", thumbnailUrl?: string format="uri"}, linkUrl: string format="uri", callToAction: string enum=["BOOK_TRAVEL", "CONTACT_US", "DONATE", "DONATE_NOW", "DOWNLOAD", "GET_DIRECTIONS", "GO_LIVE", "INTERESTED", "LEARN_MORE", "SEE_DETAILS", "LIKE_PAGE", "MESSAGE_PAGE", "RAISE_MONEY", "SAVE", "SEND_TIP", "SHOP_NOW", "SIGN_UP", "VIEW_INSTAGRAM_PROFILE", "INSTAGRAM_MESSAGE", "LOYALTY_LEARN_MORE", "PURCHASE_GIFT_CARDS", "PAY_TO_ACCESS", "SEE_MORE", "TRY_IN_CAMERA", "WHATSAPP_LINK", "GET_IN_TOUCH", "TRY_NOW", "ASK_A_QUESTION", "START_A_CHAT", "CHAT_NOW", "ASK_US", "CHAT_WITH_US", "SHOP_ON_RETAILER", "BOOK_NOW", "CHECK_AVAILABILITY", "ORDER_NOW", "WHATSAPP_MESSAGE", "GET_MOBILE_APP", "INSTALL_MOBILE_APP", "USE_MOBILE_APP", "INSTALL_APP", "USE_APP", "PLAY_GAME", "TRY_DEMO", "WATCH_VIDEO", "WATCH_MORE", "OPEN_LINK", "NO_BUTTON", "LISTEN_MUSIC", "MOBILE_DOWNLOAD", "GET_OFFER", "GET_OFFER_VIEW", "BUY_NOW", "BUY_TICKETS", "UPDATE_APP", "BET_NOW", "ADD_TO_CART", "SELL_NOW", "GET_SHOWTIMES", "LISTEN_NOW", "GET_EVENT_TICKETS", "REMIND_ME", "SEARCH_MORE", "PRE_REGISTER", "SWIPE_UP_PRODUCT", "SWIPE_UP_SHOP", "PLAY_GAME_ON_FACEBOOK", "VISIT_WORLD", "OPEN_INSTANT_APP", "JOIN_GROUP", "GET_PROMOTIONS", "SEND_UPDATES", "INQUIRE_NOW", "VISIT_PROFILE", "CHAT_ON_WHATSAPP", "EXPLORE_MORE", "CONFIRM", "JOIN_CHANNEL", "MAKE_AN_APPOINTMENT", "ASK_ABOUT_SERVICES", "BOOK_A_CONSULTATION", "GET_A_QUOTE", "BUY_VIA_MESSAGE", "ASK_FOR_MORE_INFO", "VIEW_PRODUCT", "VIEW_CHANNEL", "WATCH_LIVE_VIDEO", "JOIN_LIVE_VIDEO", "IMAGINE", "WATCH_NOW", "STREAM_NOW", "BUY_ACTIVITY_TICKETS", "CALL", "MISSED_CALL", "CALL_NOW", "CALL_ME", "APPLY_NOW", "BUY", "GET_QUOTE", "SUBSCRIBE", "RECORD_NOW", "VOTE_NOW", "GIVE_FREE_RIDES", "REGISTER_NOW", "OPEN_MESSENGER_EXT", "EVENT_RSVP", "CIVIC_ACTION", "SEND_INVITES", "REFER_FRIENDS", "REQUEST_TIME", "SEE_MENU", "SEARCH", "TRY_IT", "TRY_ON", "LINK_CARD", "DIAL_CODE", "FIND_YOUR_GROUPS", "START_ORDER"]} minItems=1 maxItems=50, adSetId?: string, existingCampaignId?: string, phoneNumber?: string, existingCreativeId?: string, businessName?: string maxLength=25, boardId?: string, organizationId?: string, targeting?: allOf(TargetingSpec), countries?: array of string, countryGroups?: array of string enum=["africa", "asia", "europe", "north_america", "south_america", "oceania", "central_america", "caribbean", "eea", "euro_area", "nafta", "mercosur", "afta", "apec", "gcc", "cisfta", "emerging_markets", "itunes_app_store", "android_free_store", "android_paid_store"], cities?: array of oneOf(string, {key: string, radius?: number, distance_unit?: string enum=["mile", "kilometer"]}), regions?: array of oneOf(string, {key: string}), ageMin?: integer minimum=13 maximum=65, ageMax?: integer minimum=13 maximum=65, interests?: array of {id: string, name: string}, zips?: array of oneOf(string, {key: string, name?: string}), metros?: array of oneOf(string, {key: string, name?: string}), customLocations?: array of {latitude: number minimum=-90 maximum=90, longitude: number minimum=-180 maximum=180, radius: number, distanceUnit: string enum=["mile", "kilometer"], name?: string, address?: string}, behaviors?: array of {id: string, name?: string}, workPositions?: array of {id: string, name?: string}, workEmployers?: array of {id: string, name?: string}, workIndustries?: array of {id: string, name?: string}, incomeTier?: string enum=["top_5", "top_10", "top_10_25", "top_25_50"], languages?: array of string, placements?: {publisherPlatforms?: array of string enum=["facebook", "instagram", "threads", "messenger", "audience_network", "whatsapp"], facebookPositions?: array of string enum=["feed", "right_hand_column", "marketplace", "story", "search", "instream_video", "facebook_reels", "facebook_reels_overlay", "profile_feed", "notification"], instagramPositions?: array of string enum=["stream", "story", "explore", "explore_home", "reels", "profile_feed", "ig_search", "profile_reels"], messengerPositions?: array of string enum=["messenger_home", "sponsored_messages", "story"], audienceNetworkPositions?: array of string enum=["classic", "rewarded_video"], threadsPositions?: array of string enum=["threads_stream"], whatsappPositions?: array of string enum=["status"], devicePlatforms?: array of string enum=["mobile", "desktop"]}, savedTargetingId?: string, metaSavedAudienceId?: string, rawTargeting?: object, specialAdCategories?: array of string enum=["HOUSING", "EMPLOYMENT", "CREDIT", "FINANCIAL_PRODUCTS_SERVICES", "ISSUES_ELECTIONS_POLITICS", "ONLINE_GAMBLING_AND_GAMING"], specialAdCategoryCountry?: array of string, regionalRegulatedCategories?: array of string, regionalRegulationIdentities?: object, endDate?: string format="date-time", startDate?: string format="date-time", pageId?: string, instagramAccountId?: string, dynamicCreative?: {imageUrls?: array of string format="uri" minItems=1 maxItems=10, videoUrls?: array of string format="uri" minItems=1 maxItems=10, bodies?: array of string maxItems=5, titles?: array of string maxItems=5, descriptions?: array of string maxItems=5, linkUrls?: array of string format="uri", callToActionTypes?: array of string enum=["BOOK_TRAVEL", "CONTACT_US", "DONATE", "DONATE_NOW", "DOWNLOAD", "GET_DIRECTIONS", "GO_LIVE", "INTERESTED", "LEARN_MORE", "SEE_DETAILS", "LIKE_PAGE", "MESSAGE_PAGE", "RAISE_MONEY", "SAVE", "SEND_TIP", "SHOP_NOW", "SIGN_UP", "VIEW_INSTAGRAM_PROFILE", "INSTAGRAM_MESSAGE", "LOYALTY_LEARN_MORE", "PURCHASE_GIFT_CARDS", "PAY_TO_ACCESS", "SEE_MORE", "TRY_IN_CAMERA", "WHATSAPP_LINK", "GET_IN_TOUCH", "TRY_NOW", "ASK_A_QUESTION", "START_A_CHAT", "CHAT_NOW", "ASK_US", "CHAT_WITH_US", "SHOP_ON_RETAILER", "BOOK_NOW", "CHECK_AVAILABILITY", "ORDER_NOW", "WHATSAPP_MESSAGE", "GET_MOBILE_APP", "INSTALL_MOBILE_APP", "USE_MOBILE_APP", "INSTALL_APP", "USE_APP", "PLAY_GAME", "TRY_DEMO", "WATCH_VIDEO", "WATCH_MORE", "OPEN_LINK", "NO_BUTTON", "LISTEN_MUSIC", "MOBILE_DOWNLOAD", "GET_OFFER", "GET_OFFER_VIEW", "BUY_NOW", "BUY_TICKETS", "UPDATE_APP", "BET_NOW", "ADD_TO_CART", "SELL_NOW", "GET_SHOWTIMES", "LISTEN_NOW", "GET_EVENT_TICKETS", "REMIND_ME", "SEARCH_MORE", "PRE_REGISTER", "SWIPE_UP_PRODUCT", "SWIPE_UP_SHOP", "PLAY_GAME_ON_FACEBOOK", "VISIT_WORLD", "OPEN_INSTANT_APP", "JOIN_GROUP", "GET_PROMOTIONS", "SEND_UPDATES", "INQUIRE_NOW", "VISIT_PROFILE", "CHAT_ON_WHATSAPP", "EXPLORE_MORE", "CONFIRM", "JOIN_CHANNEL", "MAKE_AN_APPOINTMENT", "ASK_ABOUT_SERVICES", "BOOK_A_CONSULTATION", "GET_A_QUOTE", "BUY_VIA_MESSAGE", "ASK_FOR_MORE_INFO", "VIEW_PRODUCT", "VIEW_CHANNEL", "WATCH_LIVE_VIDEO", "JOIN_LIVE_VIDEO", "IMAGINE", "WATCH_NOW", "STREAM_NOW", "BUY_ACTIVITY_TICKETS", "CALL", "MISSED_CALL", "CALL_NOW", "CALL_ME", "APPLY_NOW", "BUY", "GET_QUOTE", "SUBSCRIBE", "RECORD_NOW", "VOTE_NOW", "GIVE_FREE_RIDES", "REGISTER_NOW", "OPEN_MESSENGER_EXT", "EVENT_RSVP", "CIVIC_ACTION", "SEND_INVITES", "REFER_FRIENDS", "REQUEST_TIME", "SEE_MENU", "SEARCH", "TRY_IT", "TRY_ON", "LINK_CARD", "DIAL_CODE", "FIND_YOUR_GROUPS", "START_ORDER"], adFormat?: string enum=["SINGLE_IMAGE", "CAROUSEL_IMAGE", "SINGLE_VIDEO"]}, carouselCards?: array of {imageUrl?: string format="uri", video?: {url?: string format="uri", id?: string, thumbnailUrl?: string format="uri"}, linkUrl?: string format="uri", headline?: string maxLength=255, description?: string maxLength=255, callToAction?: string} minItems=2 maxItems=10, optimizeCardOrder?: boolean, defaultLocale?: string, translations?: array of {locale: string, headline: string maxLength=255, body: string, description: string maxLength=255, linkUrl?: string format="uri", imageUrl?: string format="uri", videoUrl?: string format="uri", thumbnailUrl?: string format="uri"} minItems=1 maxItems=10, placementAssets?: allOf(MetaPlacementAssets), audienceId?: string, campaignType?: string enum=["display", "search", "pmax", "demand_gen"], locationTargetingType?: allOf(GoogleLocationTargetingType), assetGroup?: GooglePmaxAssetGroupInput, merchantCenter?: {merchantId: string, feedLabel?: string, listingType?: string enum=["vehicles"]}, demandGen?: GoogleDemandGenInput, keywords?: array of KeywordEntry maxItems=1000, negativeKeywords?: array of KeywordEntry maxItems=1000, campaignNegativeKeywords?: array of KeywordEntry maxItems=1000, additionalHeadlines?: array of oneOf(string minLength=1, GoogleRsaHeadline), additionalDescriptions?: array of oneOf(string minLength=1, GoogleRsaDescription), sitelinks?: array of {text: string minLength=1 maxLength=25, linkUrl: string format="uri", description1?: string minLength=1 maxLength=35, description2?: string minLength=1 maxLength=35} minItems=2 maxItems=20, callouts?: array of string minLength=1 maxLength=25 minItems=1 maxItems=20, structuredSnippets?: array of {header: string enum=["Amenities", "Brands", "Courses", "Degree programs", "Destinations", "Featured hotels", "Insurance coverage", "Models", "Neighborhoods", "Service catalog", "Shows", "Styles", "Types"], values: array of string minLength=1 maxLength=25 minItems=3 maxItems=10} minItems=1 maxItems=20, callAssets?: array of GoogleCallAsset minItems=1 maxItems=20, advantageAudience?: oneOf(integer enum=[0, 1], boolean), attributionSpec?: array of {eventType: string enum=["CLICK_THROUGH", "VIEW_THROUGH", "ENGAGED_VIDEO_VIEW"], windowDays: integer enum=[1, 7, 28]} minItems=1 maxItems=3, gender?: string enum=["all", "male", "female"] default="all", bidStrategy?: allOf(BidStrategy), bidAmount?: number, roasAverageFloor?: number, portfolioBidStrategyId?: string, targetImpressionShare?: allOf(GoogleTargetImpressionShare), manualCpc?: GoogleManualCpc, networkSettings?: allOf(GoogleNetworkSettings), valueRuleSetId?: string, valueRulesApplied?: boolean, platformSpecificData?: oneOf(LinkedInAdsPlatformData, MetaAdsPlatformData, AmazonAdsPlatformData, AppLovinAdsPlatformData, TikTokAdsPlatformData, AppleAdsPlatformData), dsaBeneficiary?: string maxLength=100, dsaPayor?: string maxLength=100, brandIdentity?: {displayName: string minLength=1 maxLength=40, imageUrl: string format="uri"}, identityId?: string, identityType?: string enum=["TT_USER", "CUSTOMIZED_USER", "BC_AUTH_TT"], smartPlus?: boolean, userOs?: array of string minLength=1 minItems=1, userDevice?: array of string minLength=1 minItems=1, isSkadnetworkAttribution?: boolean, campaignAttribution?: string enum=["AEM", "SKADNETWORK"], promotedObject?: AdPromotedObject}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The create was validated and stored, and nothing was created on the ad network.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {validateOnly?: boolean, appliedDefaults?: AdAppliedDefaults, results?: array of {node?: string enum=["campaign", "adSet", "creative", "ad", "performanceMaxCampaign", "identity"], status?: string enum=["validated", "skipped", "unverified"], reason?: string}, message?: string}  validateOnly dry-run passed, nothing was created
201  application/json oneOf({ad: SingleAdWithIssues, appliedDefaults?: AdAppliedDefaults, message?: string, recoveredWrites?: MetaRecoveredWrites, managedReview?: ManagedAdReview, warnings?: array of string}, {ads: array of SingleAdWithIssues, platformCampaignId?: string, platformAdSetId?: string, appliedDefaults?: AdAppliedDefaults, message?: string, recoveredWrites?: MetaRecoveredWrites, managedReview?: ManagedAdReview, warnings?: array of string})  Ad(s) created.
400    Missing required fields, invalid values, non-Meta platform used with creatives[] / adSetId, or a Meta validateOnly validation failure (verbatim)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing. Also returned with these codes:
422    Platform ads connection required (TikTok Ads, X Ads) or missing linked account. Also returned:
501    The requested option is not supported on this platform: `validateOnly` outside Meta,
TikTok, ChatGPT and Google Performance Max / Demand Gen, or a shape the adapter does not implement. Carries code
`feature_not_available`.
502    The platform rejected the request, or failed to produce media the ad needs (e.g. Meta generated no poster for an uploaded video when no `video.thumbnailUrl` was supplied). An upstream 4xx status is forwarded instead of 502.
503    An upstream service is temporarily unavailable (most often the connection to Meta dropped mid-request). Retry after the indicated delay.
```

## getCampaignConversionGoals

```text
GET /v1/ads/campaigns/{campaignId}/conversion-goals
Security  bearerAuth
Get campaign conversion goals
Shows which conversion goals a Google campaign bids on, and whether it follows the account defaults or uses its own or a custom goal.
Source  zernio-python/openapi.yaml:134998
path campaignId  string
200  application/json allOf(GoogleCampaignConversionGoals, {customerId?: string, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean})  Campaign conversion goals
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Campaign not found
409    Campaign matches multiple accessible accounts, or the connection needs reconnecting
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads campaigns
```

## updateCampaignConversionGoals

```text
PATCH /v1/ads/campaigns/{campaignId}/conversion-goals
Security  bearerAuth
Update campaign conversion goals
Changes which conversions a Google campaign bids on, switching between account-default goals, its own goals or a custom goal.
Source  zernio-python/openapi.yaml:135037
path campaignId  string
body  application/json {stage?: boolean, goals?: array of GoogleBiddableGoalInput maxItems=100, goalConfigLevel?: string enum=["CUSTOMER", "CAMPAIGN"], customConversionGoalId?: ['string', 'null']}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json allOf(GoogleCampaignConversionGoals, {customerId?: string})  Campaign goals updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Campaign not found
409    Campaign matches multiple accessible accounts, or the connection needs reconnecting
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads campaigns
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Campaign Results](11-ad-campaign-results.md)

Next · [Version 1 · Ad Changes](13-ad-changes.md)
