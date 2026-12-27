# Version 1 · Ad Targeting

The Ad Targeting group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Targeting operation"]
```


```mermaid
flowchart TD
    N0_0["searchAdInterests"] --> N0_1["Success 200"]
    N1_0["Other responses for searchAdInterests"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## searchAdInterests

```text
GET /v1/ads/interests
Security  bearerAuth
Deprecated  true
Search targeting interests
Deprecated alias for `GET /v1/ads/targeting/search?dimension=interest`. Kept for
backward compatibility, it returns the legacy `{ interests: [...] }` shape rather
than the normalized `{ results: [...] }`. New integrations should use
`GET /v1/ads/targeting/search` with `dimension=interest`.
Source  zernio-python/openapi.yaml:128532
query q  string
query accountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
400  BadRequest  Invalid request
200  application/json {interests?: array of allOf(TargetingSearchResult, {category?: string})}  Matching interests
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## searchAdTargeting

```text
GET /v1/ads/targeting/search
Security  bearerAuth
Search targeting options
Finds targeting options by name, such as locations, interests or behaviors, and returns the ids to use in ad targeting.
Source  zernio-python/openapi.yaml:128584
query accountId  string
query q  string
query dimension?  string enum=["geo", "interest", "interestSuggestion", "interestKeyword", "behavior", "hashtag", "income", "language", "workPosition", "workEmployer", "workIndustry", "industry", "jobFunction", "jobTitle", "seniority", "companySize", "skill", "community", "conversationKeyword"] default="interest"
query geoType?  string enum=["all", "country", "country_group", "region", "city", "subcity", "neighborhood", "place", "zip", "metro_area", "geo_market"] default="city"
query countryCode?  string minLength=2 maxLength=2
query adAccountId?  string
query locale?  string
query limit?  integer default=25 minimum=1 maximum=100
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
200  application/json {results?: array of TargetingSearchResult}  Matching targeting options (normalized)
400    Missing or invalid query parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## browseAdTargeting

```text
GET /v1/ads/targeting/browse
Security  bearerAuth
Browse targeting categories
Shows Meta's full tree of detailed targeting categories for an ad account, so you can browse options without a keyword.
Source  zernio-python/openapi.yaml:128814
query accountId  string
query adAccountId  string
query type?  string
query parentNodeId?  string
query selectable?  boolean
200  application/json {adAccountId: string, nodes: array of {nodeId: string, parentNodeId: ['string', 'null'], id: ['string', 'null'], name: string, type: ['string', 'null'], path: array of string, selectable: boolean, description?: string, audienceSizeLowerBound?: integer, audienceSizeUpperBound?: integer}}  The category tree as a flat list, in Meta's order (parents before their children).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    accountId is not a Meta connection (platform_not_supported).
```

## estimateAdReach

```text
POST /v1/ads/targeting/reach-estimate
Security  bearerAuth
Estimate audience reach
Estimates how many people a targeting setup would reach before you create a campaign.
Source  zernio-python/openapi.yaml:129080
body  application/json {accountId: string, adAccountId: string, spec?: allOf(TargetingSpec), rawTargeting?: object, optimizationGoal?: string}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
200  application/json {available: boolean, lower?: ['integer', 'null'], upper?: ['integer', 'null'], daily?: ['integer', 'null'], active?: ['integer', 'null'], currency?: ['string', 'null'], estimateReady?: ['boolean', 'null'], estimable?: boolean}  Normalized reach estimate
400    Missing required fields or a targeting field the platform cannot honour
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLinkedInBidPricing

```text
POST /v1/ads/targeting/bid-pricing
Security  bearerAuth
Suggested bid and budget bounds
LinkedIn-only. Returns the suggested bid and bid limits for a targeting
spec, plus the daily-budget bounds LinkedIn will accept. Use it before
creating a campaign to pick a bid inside the allowed range and warn the
user if their daily budget is below the minimum. Wraps LinkedIn's
`adBudgetPricing` finder.
Source  zernio-python/openapi.yaml:129173
body  application/json {accountId: string, adAccountId: string, spec: allOf(TargetingSpec), campaignType?: string enum=["TEXT_AD", "SPONSORED_UPDATES", "SPONSORED_INMAILS"], bidType?: string enum=["CPM", "CPC", "CPV"], matchType?: string enum=["EXACT", "AUDIENCE_EXPANDED"], currency?: string minLength=3 maxLength=3, objectiveType?: string, optimizationTargetType?: string, dailyBudget?: number}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {available: boolean, pricing?: {bidLimits?: {min?: MoneyAmount, max?: MoneyAmount}, suggestedBid?: {min?: MoneyAmount, default?: MoneyAmount, max?: MoneyAmount}, dailyBudgetLimits?: {min?: MoneyAmount, default?: MoneyAmount, max?: MoneyAmount}}}  Pricing insights
400    Invalid targeting or unsupported objective/optimization/bid combination.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLinkedInSupplyForecast

```text
POST /v1/ads/targeting/supply-forecast
Security  bearerAuth
Forecast ad delivery
LinkedIn-only. Forecasted impressions, clicks, spend and ~20 other
metrics for a targeting spec over a time range. Wraps LinkedIn's
`adSupplyForecasts` finder.
Source  zernio-python/openapi.yaml:129248
body  application/json {accountId: string, adAccountId: string, spec: allOf(TargetingSpec), campaignType?: string enum=["SPONSORED_UPDATES", "SPONSORED_INMAILS", "DYNAMIC"], timeRangeStart: integer, timeRangeEnd: integer, objectiveType?: string, optimizationTarget?: string, dailyBudget?: number, totalBudget?: number, currency?: string minLength=3 maxLength=3, competingBid?: {bidType: string enum=["CPM", "CPC", "CPV"], amount: number}, enableAudienceNetwork?: boolean, enableAudienceExpansion?: boolean, connectedTelevisionOnly?: boolean}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {available: boolean, forecast?: array of {metricType?: string, granularity?: string enum=["DAILY", "SEVEN_DAY", "THIRTY_DAY", "CUSTOM"], timeSeries?: array of {timestamp?: integer, value?: number, adForecastRange?: {lowEnd?: number, highEnd?: number}}}}  Forecast series
400    Invalid targeting, missing budget, or LinkedIn forecast validation error (e.g. END_DATE_MAX_HORIZON_FOR_FORECAST).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Rules](17-ad-rules.md)

Next · [Version 1 · Analytics](19-analytics.md)
