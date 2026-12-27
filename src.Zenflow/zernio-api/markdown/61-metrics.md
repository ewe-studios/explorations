# Version 1 · Metrics

The Metrics group contains 13 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Metrics operation"]
```


```mermaid
flowchart TD
    N0_0["getMetricsCatalog"] --> N0_1["Success 200"]
    N1_0["Other responses for getMetricsCatalog"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getMetricsCatalog

```text
GET /v1/metrics/catalog
Security  bearerAuth
List the metrics, groupings and limits of each metrics endpoint
Describes each metrics endpoint (`GET /v1/metrics/posts`, `/accounts`, `/insights`, `/inbox`, `/ads`, `/campaigns` and `/ad-accounts`): the scope it needs, the most ids per scope, the longest and default date window, the granularities, sorts, includes, groupBy values, attributions and every metric with its unit, platforms and freshness.
Source  zernio-python/openapi.yaml:41514
query entity?  string enum=["posts", "accounts", "inbox", "insights", "ads", "campaigns", "ad-accounts"]
query platform?  string enum=["tiktok", "instagram", "facebook", "youtube", "linkedin", "twitter", "threads", "pinterest", "reddit", "bluesky", "googlebusiness", "telegram", "snapchat", "whatsapp", "discord", "slack", "google", "microsoft", "openai", "applovin"]
200  application/json MetricsCatalogResponse  One entry per entity.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getPostMetrics

```text
GET /v1/metrics/posts
Security  bearerAuth
Read post metrics by id, day by day, as a list, or grouped
Reads the metrics Zernio synced for published posts, Zernio posts and posts published outside Zernio alike. Send exactly one scope: `postId`, `platformPostId`, `accountId` or `profileId`, or read the change feed with `changedSince`.
Source  zernio-python/openapi.yaml:41665
query postId?  string minLength=1
query platformPostId?  string minLength=1
query accountId?  string minLength=1
query profileId?  string minLength=1
query metrics?  string minLength=1
query groupBy?  string minLength=1
query fromDate?  string format="date"
query toDate?  string format="date"
query platform?  string enum=["tiktok", "instagram", "facebook", "youtube", "linkedin", "twitter", "threads", "pinterest", "reddit", "bluesky", "googlebusiness", "telegram", "snapchat", "whatsapp", "discord", "slack"]
query granularity?  string enum=["total", "day"] default="total"
query origin?  string enum=["all", "zernio", "external"]
query sort?  string minLength=1
query include?  string minLength=1
query changedSince?  string minLength=1 maxLength=600
query limit?  integer default=50 maximum=100
query cursor?  string minLength=1
200  application/json PostMetricsResponse  Rows of the shape the query asks for: `PostMetricRow` by id and in lists, `PostMetricGroup` with groupBy=post, `PostMetricSlot` with groupBy=dayOfWeek,hour, `PostMetricAge` with groupBy=postAge, `PostMetricFormat` with groupBy=format, `PostMetricChange` with changedSince.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getAccountMetrics

```text
GET /v1/metrics/accounts
Security  bearerAuth
Read follower and post totals per account, platform or scope over time
Reads followers, the account counters the platform reports (media count, video count...) and the totals of the posts each account published, per account, per platform or for the whole scope, for the whole window or by day, week or month.
Source  zernio-python/openapi.yaml:42116
query accountId?  string minLength=1
query profileId?  string minLength=1
query metrics?  string minLength=1
query groupBy?  string minLength=1
query fromDate?  string format="date"
query toDate?  string format="date"
query platform?  string enum=["tiktok", "instagram", "facebook", "youtube", "linkedin", "twitter", "threads", "pinterest", "reddit", "bluesky", "googlebusiness", "telegram", "snapchat", "whatsapp", "discord", "slack"]
query granularity?  string enum=["total", "day", "week", "month"] default="total"
query attribution?  string enum=["publish", "received"] default="publish"
query limit?  integer default=50 maximum=100
query cursor?  string minLength=1
200  application/json AccountMetricsResponse  One row per account, platform or scope, and period.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getInsightMetrics

```text
GET /v1/metrics/insights
Security  bearerAuth
Read live account or post insights from the platform
Reads insights the platform computes and Zernio does not store (page views, profile visits, watch time, audience demographics...), live from the platform, for one account or one of its posts (`platformPostId`).
Source  zernio-python/openapi.yaml:42313
query accountId  string
query metrics?  string minLength=1
query platformPostId?  string minLength=1 maxLength=200
query granularity?  string enum=["total", "day"]
query groupBy?  string minLength=1
query breakdown?  string minLength=1
query timeframe?  string enum=["this_week", "this_month"]
query cursor?  string minLength=1
query limit?  integer minimum=1 maximum=25000
query include?  string minLength=1
query fromDate?  string format="date"
query toDate?  string format="date"
200  application/json InsightMetricsResponse  One row per period, or per segment with groupBy.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401    Missing or invalid API key, or the account is disconnected (`code: account_disconnected`, `action: reconnect`).
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getInboxMetrics

```text
GET /v1/metrics/inbox
Security  bearerAuth
Read message volume and response times
Counts messages received, sent, read and failed, conversations and replies, and response times (median, p90, p99, mean, min, max) across the inbox, from the messages Zernio logged.
Source  zernio-python/openapi.yaml:42638
query conversationId?  string minLength=1
query accountId?  string minLength=1
query profileId?  string minLength=1
query metrics?  string minLength=1
query groupBy?  string minLength=1
query fromDate?  string format="date"
query toDate?  string format="date"
query platform?  string maxLength=30
query source?  string maxLength=40
query granularity?  string enum=["total", "day", "week"] default="total"
query sort?  string minLength=1
query include?  string minLength=1
query limit?  integer minimum=1 maximum=1000
query cursor?  string minLength=1
200  application/json InboxMetricsResponse  One row per period and group.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getAdMetrics

```text
GET /v1/metrics/ads
Security  bearerAuth
Read ad metrics by id, or one ad day by day with breakdowns
Reads the delivery and conversion metrics Zernio synced from the ad networks for up to 100 Zernio ad ids (`adId`, as `GET /v1/ads` returns them). Ids you cannot read come back in `meta.missingIds`.
Source  zernio-python/openapi.yaml:42837
query adId  string minLength=1
query granularity?  string enum=["total", "day"] default="total"
query fromDate?  string format="date"
query toDate?  string format="date"
query breakdowns?  string minLength=1
query attributionWindows?  string minLength=1
200  application/json AdMetricsResponse  One row per ad.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getCampaignMetrics

```text
GET /v1/metrics/campaigns
Security  bearerAuth
Read the delivery metrics or the uploaded results of each campaign over a window
Without `metrics`, sums per campaign each result metric you uploaded (one key per metric, as `GET /v1/ads/campaign-results/metrics` lists them), with `cac_percent`, `cost_per_sale`, `cost_per_lead`, `cost_per_qualified_lead`, `lead_to_sale`, `qualified_rate` and `zernio_roas` next to them, over `fromDate` to `toDate` (both required, at most 400 days). Filter with `campaignId` (platform campaign ids); pages with `cursor`.
Source  zernio-python/openapi.yaml:42990
query limit?  integer default=50 maximum=100
query cursor?  string minLength=1
query fromDate  string format="date"
query toDate  string format="date"
query campaignId?  string minLength=1
query metrics?  string minLength=1
query granularity?  string enum=["total", "day"] default="total"
200  application/json CampaignMetricsResponse  One row per campaign with results in the window, or with metrics one row per visible asked campaign.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
422    More than 9,200 campaign days with metrics: split the range or the campaignIds.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getAdSetMetrics

```text
GET /v1/metrics/ad-sets
Security  bearerAuth
Read the delivery metrics of ad sets over a window
Sums the delivery metrics of every ad of each ad set from the stored daily rows, over `fromDate` to `toDate` (both required, at most 400 days). Send the ad sets by id with `adSetId` (up to 100), or one `campaignId` for its ad sets, paged with `cursor`.
Source  zernio-python/openapi.yaml:43089
query limit?  integer default=50 maximum=100
query cursor?  string minLength=1
query fromDate  string format="date"
query toDate  string format="date"
query adSetId?  string minLength=1
query campaignId?  string minLength=1
query metrics  string minLength=1
query granularity?  string enum=["total", "day"] default="total"
200  application/json AdSetMetricsResponse  One row per visible ad set.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
422    More than 9,200 ad set days: split the range or the ad sets.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getAdAccountMetrics

```text
GET /v1/metrics/ad-accounts
Security  bearerAuth
Read the uploaded results summed across ad accounts
Sums each result metric you uploaded across ad accounts (every ad account the key can read, or the platform ids in `adAccountId`) over `fromDate` to `toDate` (both required, at most 400 days), with the same metrics as `GET /v1/metrics/campaigns`.
Source  zernio-python/openapi.yaml:43180
query fromDate  string format="date"
query toDate  string format="date"
query adAccountId?  string minLength=1
200  application/json AdAccountMetricsResponse  The results summed over the window.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## queryMetaAds

```text
POST /v1/metrics/platform-queries/meta-ads
Security  bearerAuth
Run a Meta Marketing API insights query on one ad account
Reads Meta's insights for one ad account (`act_<n>`). Read its campaigns, ad sets or ads with `level` and `filtering` on the same ad account.
Source  zernio-python/openapi.yaml:43238
body  application/json MetaAdsPlatformQueryBody
200  application/json PlatformQueryPage  The platform's rows for the query.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## queryGoogleAds

```text
POST /v1/metrics/platform-queries/google-ads
Security  bearerAuth
Run a Google Ads Query Language search on one customer
Runs a GAQL `SELECT` on one Google Ads customer, read only. Without `adAccountId` it reads the connection's own customer.
Source  zernio-python/openapi.yaml:43314
body  application/json GoogleAdsPlatformQueryBody
200  application/json PlatformQueryPage  The platform's rows for the query.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## queryTikTokAds

```text
POST /v1/metrics/platform-queries/tiktok-ads
Security  bearerAuth
Run a TikTok Marketing API report on one advertiser
Runs a synchronous TikTok report (`BASIC` or `AUDIENCE`) for one advertiser at the data level asked.
Source  zernio-python/openapi.yaml:43389
body  application/json TikTokAdsPlatformQueryBody
200  application/json PlatformQueryPage  The platform's rows for the query.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  MetricsAdsForbidden  `ads_addon_required`: the account has no ads access (included on usage-based plans). `insufficient_permissions`: the API key can read no profile. Also returned for a restricted key without the `ads` resource group.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## queryGoogleAnalytics

```text
POST /v1/metrics/platform-queries/google-analytics
Security  bearerAuth
Run a GA4 standard or realtime report on one property
Runs a GA4 `standard` report over up to 4 date ranges, paged, or a `realtime` report on the last 30 minutes. Analytics access is included on usage-based plans; legacy plans need the Analytics add-on.
Source  zernio-python/openapi.yaml:43471
body  application/json GoogleAnalyticsPlatformQueryBody
200  application/json PlatformQueryPage  The platform's rows for the query.
400  MetricsBadRequest  The query is invalid: an unknown or repeated parameter, a missing or second scope, a metric, groupBy, include or sort the entity does not have, or a window past its limit. `param` names the field. `GET /v1/metrics/catalog` lists what each entity accepts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  MetricsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Messaging Ads](60-messaging-ads.md)

Next · [Version 1 · OAuth Server](62-oauth-server.md)
