# Version 1 · Analytics

The Analytics group contains 52 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Analytics operation"]
```


```mermaid
flowchart TD
    N0_0["getAnalytics"] --> N0_1["Success 200, 202"]
    N1_0["Other responses for getAnalytics"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getAnalytics

```text
GET /v1/analytics
Security  bearerAuth
Get post analytics
Returns analytics for posts. With postId, returns a single post. Without it, returns a paginated list with overview stats.
Source  zernio-python/openapi.yaml:43570
query postId?  string
query platform?  string
query profileId?  string
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
query fromDate?  string format="date"
query toDate?  string format="date"
query limit?  integer default=50 minimum=1 maximum=100
query page?  integer default=1 minimum=1
query sortBy?  string enum=["date", "engagement", "impressions", "reach", "likes", "comments", "shares", "saves", "clicks", "views", "follows", "ig_reels_avg_watch_time", "ig_reels_video_view_total_time", "reposts", "reels_skip_rate", "completion_rate", "profile_views", "website_clicks"] default="date"
query order?  string enum=["asc", "desc"] default="desc"
query tags?  string
query view?  string enum=["full", "summary"] default="full"
200  application/json oneOf(AnalyticsSinglePostResponse, AnalyticsListResponse)  Analytics result
202  application/json AnalyticsSinglePostResponse  Analytics are being synced from the platform, or (single post lookup only) the post has not finished publishing on every platform yet.
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
424    Post failed to publish on all platforms. Analytics are unavailable. (single post lookup only)
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getAnalyticsDelta

```text
GET /v1/analytics/delta
Security  bearerAuth
Analytics changed since a cursor
Cursor feed of the analytics snapshots that CHANGED, across every account you can read, in one paginated stream. Built for integrations that would otherwise call `GET /v1/analytics` once per connected account.
Source  zernio-python/openapi.yaml:43866
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=100
query platform?  string
query profileId?  string default="all"
200  application/json AnalyticsDeltaResponse  One page of changed analytics
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    The caller cannot read the requested profile, the API key is scoped to other
profiles, or the profile sits outside the plan's profile limit (`code`
`PROFILE_OVER_LIMIT`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
500    Internal server error
503    The delta feed is temporarily unavailable, for example in the minutes between an application release and the analytics store catching up. Nothing is wrong with the request: retry it unchanged, honouring `Retry-After`.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getYouTubeChannelInsights

```text
GET /v1/analytics/youtube/channel-insights
Security  bearerAuth
Get YouTube channel insights
Returns channel-scoped aggregate metrics from YouTube Analytics API v2. Saves you
from looping /v1/analytics/youtube/daily-views over every video when you only need
channel totals.
Source  zernio-python/openapi.yaml:44054
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
200  application/json InstagramAccountInsightsResponse  Channel insights data
400    Bad request (invalid accountId / metrics / metricType / date range, or account is not a YouTube account)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412    Missing YouTube Analytics scope
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## getLinkedInOrgAggregateAnalytics

```text
GET /v1/analytics/linkedin/org-aggregate-analytics
Security  bearerAuth
Get LinkedIn org analytics
Returns aggregate analytics for a LinkedIn organization page. Parallel to
/v1/accounts/{id}/linkedin-aggregate-analytics (which handles personal accounts only).
Backed by LinkedIn's organizationalEntityShareStatistics,
organizationalEntityFollowerStatistics, and organizationPageStatistics endpoints.
Source  zernio-python/openapi.yaml:44161
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
200  application/json InstagramAccountInsightsResponse  Organization analytics data
400    Bad request. Common cases:
  - Account is a personal LinkedIn account, not organization (code personal_account_not_supported, use /v1/accounts/{id}/linkedin-aggregate-analytics instead)
  - Invalid metric name, metricType, or date range
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Platform error. The authenticated member lacks the required
ADMINISTRATOR role on the organization. LinkedIn enforces admin-only
access for all three org statistics endpoints. The error envelope is
type platform_error, and the raw LinkedIn error is echoed in the
platformError field.
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412    Missing LinkedIn organization analytics scopes (r_organization_social + r_organization_followers + r_organization_admin)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTikTokAccountInsights

```text
GET /v1/analytics/tiktok/account-insights
Security  bearerAuth
Get TikTok account-level insights
Returns account-level TikTok insights: the lifetime profile counters (live, with historical time series joined from Zernio's daily snapshotter) and TikTok's own daily account figures (video views, likes, comments, shares, profile views).
Source  zernio-python/openapi.yaml:44285
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
200  application/json InstagramAccountInsightsResponse  Account insights data
400    Bad request (invalid accountId / metrics / metricType / date range, or account is not a TikTok account)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412    Missing user.info.stats scope (or user.insights on a TikTok Business connection)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPinterestAccountInsights

```text
GET /v1/analytics/pinterest/account-insights
Security  bearerAuth
Get Pinterest account-level insights
Returns account-level daily Pinterest metrics, read live from Pinterest's account analytics, plus the follower history from Zernio's daily snapshots.
Source  zernio-python/openapi.yaml:44410
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
200  application/json InstagramAccountInsightsResponse  Account insights data
400    Bad request (invalid accountId / metrics / metricType, a fromDate older than 89 days, or account is not a Pinterest account)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTikTokDemographics

```text
GET /v1/analytics/tiktok/demographics
Security  bearerAuth
Get TikTok follower demographics
Returns the share of a TikTok account's followers by age, gender, country and city. Without `breakdown` it returns all four.
Source  zernio-python/openapi.yaml:44497
query accountId  string
query breakdown?  string
200  application/json {success?: boolean, accountId?: string, platform?: string enum=["tiktok"], metric?: string enum=["follower_demographics"], demographics?: object, note?: string}  Follower demographics for the account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on current plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412    The connection is missing the user.insights scope. Reconnect the account through the TikTok for Business app.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getYouTubeDailyViews

```text
GET /v1/analytics/youtube/daily-views
Security  bearerAuth
Get YouTube daily views
Returns daily view counts for a YouTube video including views, watch time, and subscriber changes. Requires yt-analytics.readonly scope (re-authorization may be needed).
Source  zernio-python/openapi.yaml:44614
query videoId  string
query accountId  string
query fromDate?  string format="date"
query toDate?  string format="date"
query startDate?  string format="date"
query endDate?  string format="date"
200  application/json YouTubeDailyViewsResponse  Daily views breakdown
400    Bad request (missing or invalid parameters)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied to this account.
412    Missing YouTube Analytics scope
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
500    Internal server error
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getYouTubeVideoRetention

```text
GET /v1/analytics/youtube/video-retention
Security  bearerAuth
Get YouTube video retention curve
Returns the audience retention curve for a single YouTube video, plus the video's duration for rendering the curve on a time axis. Requires yt-analytics.readonly scope (re-authorization may be needed).
Source  zernio-python/openapi.yaml:44769
query videoId  string
query accountId  string
query fromDate?  string format="date"
query toDate?  string format="date"
query startDate?  string format="date"
query endDate?  string format="date"
200  application/json YouTubeVideoRetentionResponse  Audience retention curve
400    Bad request (missing or invalid parameters)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied to this account.
404    Video not found, or it does not belong to this YouTube channel
412    Missing YouTube Analytics scope
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
500    Internal server error
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getFacebookPageInsights

```text
GET /v1/analytics/facebook/page-insights
Security  bearerAuth
Get Facebook Page insights
Returns page-level Facebook insights (media views, reach, views, post engagements, reaction counts, video metrics, follower counts). The response shape matches /v1/analytics/instagram/account-insights, so the same client handling works across platforms.
Source  zernio-python/openapi.yaml:44936
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
200  application/json InstagramAccountInsightsResponse  Page insights data
400    Bad request. Common cases:
  - Requested a deprecated metric (page_impressions, page_fans, page_fan_adds, page_fan_removes) - use current names instead
  - Account has no Page selected (metadata.pageAccessToken missing)
  - Invalid accountId / metrics / metricType / date range
  - Account is not a Facebook account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getFacebookPostEarnings

```text
GET /v1/analytics/facebook/post-earnings
Security  bearerAuth
Get Facebook post monetization earnings
Returns lifetime monetization earnings for ONE Facebook post, read live from Meta on every request.
Source  zernio-python/openapi.yaml:45127
query accountId  string
query postId  string
query metrics?  string
200  application/json FacebookPostEarningsResponse  Lifetime per-post monetization earnings
400    Bad request. Common cases:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramAccountInsights

```text
GET /v1/analytics/instagram/account-insights
Security  bearerAuth
Get Instagram insights
Returns account-level Instagram insights such as reach, views, accounts engaged, and total interactions.
Source  zernio-python/openapi.yaml:45248
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
query breakdown?  string
200  application/json InstagramAccountInsightsResponse  Account insights data
400    Bad request (invalid parameters)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied to this account.
404    Account not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramFollowerHistory

```text
GET /v1/analytics/instagram/follower-history
Security  bearerAuth
Get Instagram follower history
Returns a daily running Instagram follower count time series, served from Zernio's
cross-platform daily snapshotter. Exists because Meta removed follower_count from
the /insights endpoint in Graph API v22+ and never exposed a historical daily series
via any public API.
Source  zernio-python/openapi.yaml:45422
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query since?  string format="date"
query until?  string format="date"
query metricType?  string enum=["time_series", "total_value"] default="total_value"
200  application/json InstagramAccountInsightsResponse  Follower history data
400    Bad request (invalid accountId / metrics / date range, or account is not an Instagram account)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getFacebookDemographics

```text
GET /v1/analytics/facebook/demographics
Security  bearerAuth
Get Facebook Page demographics
Returns the follower breakdown of a connected Facebook Page by country and/or city, from Meta's latest daily snapshot.
Source  zernio-python/openapi.yaml:45500
query accountId  string
query breakdown?  string
200  application/json {success?: boolean, accountId?: string, platform?: string enum=["facebook"], metric?: string enum=["follower_demographics"], snapshotDate?: ['string', 'null'] format="date", demographics?: {country?: array of {dimension?: string, value?: integer}, city?: array of {dimension?: string, value?: integer}}, note?: string}  Follower demographics for the Page
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLinkedInDemographics

```text
GET /v1/analytics/linkedin/demographics
Security  bearerAuth
Get LinkedIn organization follower demographics
Returns the lifetime follower breakdown of a connected LinkedIn organization page by job function, seniority, industry, company size, country and region. Without `breakdown` it returns function, seniority, industry and company size; country and region are returned only when requested.
Source  zernio-python/openapi.yaml:45610
query accountId  string
query breakdown?  string
200  application/json {success?: boolean, accountId?: string, platform?: string enum=["linkedin"], metric?: string enum=["follower_demographics"], demographics?: object, note?: string}  Follower demographics for the organization page
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412    The LinkedIn connection is missing the organization analytics scopes. Reconnect the account to grant them.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramDemographics

```text
GET /v1/analytics/instagram/demographics
Security  bearerAuth
Get Instagram demographics
Returns audience demographic insights for an Instagram account, broken down by age, city, country, and/or gender.
Requires at least 100 followers. Returns top 45 entries per dimension.
Data may be delayed up to 48 hours.
Source  zernio-python/openapi.yaml:45724
query accountId  string
query metric?  string enum=["follower_demographics", "engaged_audience_demographics"] default="follower_demographics"
query breakdown?  string
query timeframe?  string enum=["this_week", "this_month"] default="this_month"
200  application/json InstagramDemographicsResponse  Demographic insights data
400    Bad request (invalid parameters)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied to this account.
404    Account not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramOnlineFollowers

```text
GET /v1/analytics/instagram/online-followers
Security  bearerAuth
Get Instagram online followers
Returns how many of an Instagram account's followers were online in each hour, for every day of the last 30 days that Meta has data for.
Source  zernio-python/openapi.yaml:45857
query accountId  string
200  application/json {success?: boolean, accountId?: string, platform?: string enum=["instagram"], metric?: string enum=["online_followers"], days?: array of {endTime?: string, hours?: object}, note?: string}  Followers online per hour, one entry per day with data
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    The API key cannot reach this account: the account's profile is outside the key's profile scope, or the key's analytics resource group is disabled.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502  UpstreamFailure  The platform returned a server error.
```

## getYouTubeDemographics

```text
GET /v1/analytics/youtube/demographics
Security  bearerAuth
Get YouTube demographics
Returns audience demographic insights for a YouTube channel, broken down by age, gender, and/or country. Pass videoId to get the audience profile of a single video instead of the whole channel.
Source  zernio-python/openapi.yaml:45950
query accountId  string
query videoId?  string
query breakdown?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query startDate?  string format="date"
query endDate?  string format="date"
200  application/json YouTubeDemographicsResponse  Demographic insights data
400    Bad request (invalid parameters or not a YouTube account)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied to this account, or the connected YouTube account or channel is suspended.
404    Account not found, or the video does not exist / does not belong to this YouTube channel.
412    YouTube Analytics scope not granted
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## getDailyMetrics

```text
GET /v1/analytics/daily-metrics
Security  bearerAuth
Get daily aggregated metrics
Returns daily aggregated analytics metrics and a per-platform breakdown.
Each day includes post count, platform distribution, and summed metrics (impressions, reach, likes, comments, shares, saves, clicks, views).
Defaults to the last 180 days.
Source  zernio-python/openapi.yaml:46131
query platform?  string
query profileId?  string
query accountId?  string
query fromDate?  string format="date-time"
query toDate?  string format="date-time"
query source?  string enum=["all", "late", "external"] default="all"
query attribution?  string enum=["publish", "received"] default="publish"
200  application/json {dailyData?: array of {date?: string, postCount?: integer, platforms?: object, metrics?: {impressions?: integer, reach?: integer, likes?: integer, comments?: integer, shares?: integer, saves?: integer, clicks?: integer, views?: integer}}, platformBreakdown?: array of {platform?: string, postCount?: integer, impressions?: integer, reach?: integer, likes?: integer, comments?: integer, shares?: integer, saves?: integer, clicks?: integer, views?: integer}, totals?: {postCount?: integer, impressions?: integer, reach?: integer, likes?: integer, comments?: integer, shares?: integer, saves?: integer, clicks?: integer, views?: integer, engagement?: integer}}  Daily metrics and platform breakdown
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getAnalyticsDashboard

```text
GET /v1/analytics/dashboard
Security  bearerAuth
Get an analytics dashboard
Everything an analytics dashboard needs in one call: window totals, follower growth, a per-day series, top posts, recent posts and, optionally, the same figures for the previous period.
Source  zernio-python/openapi.yaml:46305
query profileId?  string default="all"
query platform?  string default="all"
query fromDate  string format="date"
query toDate  string format="date"
query compare?  string enum=["previous_period"]
query topPosts?  integer default=5 minimum=0 maximum=25
query recentPosts?  integer default=10 minimum=0 maximum=25
200  application/json {dateRange: {fromDate?: string format="date", toDate?: string format="date"}, totals: AnalyticsDashboardTotals, previousTotals?: AnalyticsDashboardTotals, followers: AnalyticsDashboardFollowers, previousFollowers?: AnalyticsDashboardFollowers, daily: array of {date?: string format="date", impressions?: integer, reach?: integer, engagement?: integer, views?: integer, followersGained?: integer}, topPosts: array of AnalyticsDashboardPost, recentPosts: array of AnalyticsDashboardPost, dataAsOf: ['string', 'null'] format="date-time"}  Dashboard for the window
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    The profile is not accessible, or is beyond your plan's profile limit (PROFILE_OVER_LIMIT).
404    Profile not found or not accessible with this API key.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getBestTimeToPost

```text
GET /v1/analytics/best-time
Security  bearerAuth
Get best times to post
Returns the best times to post based on historical engagement data.
Groups all published posts by day of week and hour (UTC), calculating average engagement per slot.
Use this to auto-schedule posts at optimal times.
Source  zernio-python/openapi.yaml:46434
query platform?  string
query profileId?  string
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
200  application/json {slots?: array of {day_of_week?: integer minimum=0 maximum=6, hour?: integer minimum=0 maximum=23, avg_engagement?: number, post_count?: integer}}  Best time slots
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getContentDecay

```text
GET /v1/analytics/content-decay
Security  bearerAuth
Get content performance decay
Returns how engagement accumulates over time after a post is published.
Each bucket shows what percentage of the post's total engagement had been reached by that time window.
Useful for understanding content lifespan (e.g. "posts reach 78% of total engagement within 24 hours").
Source  zernio-python/openapi.yaml:46517
query platform?  string
query profileId?  string
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
200  application/json {buckets?: array of {bucket_order?: integer, bucket_label?: string, avg_pct_of_final?: number, post_count?: integer}}  Content decay buckets
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getPostingFrequency

```text
GET /v1/analytics/posting-frequency
Security  bearerAuth
Get frequency vs engagement
Returns the correlation between posting frequency (posts per week) and engagement rate, broken down by platform.
Helps find the optimal posting cadence for each platform. Each row represents a specific (platform, posts_per_week) combination
with the average engagement rate observed across all weeks matching that frequency.
Source  zernio-python/openapi.yaml:46617
query platform?  string
query profileId?  string
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
200  application/json {frequency?: array of {platform?: string, posts_per_week?: integer, avg_engagement_rate?: number, avg_engagement?: number, weeks_count?: integer}}  Posting frequency data
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getPostTimeline

```text
GET /v1/analytics/post-timeline
Security  bearerAuth
Get post analytics timeline
Returns a daily timeline of analytics metrics for a specific post, showing how impressions, likes,
and other metrics evolved day-by-day since publishing. Each row represents one day of data per platform.
For multi-platform Zernio posts, returns separate rows for each platform.
Source  zernio-python/openapi.yaml:48606
query postId  string
query fromDate?  string format="date-time"
query toDate?  string format="date-time"
200  application/json {postId?: string, timeline?: array of {date?: string format="date", platform?: string, platformPostId?: string, impressions?: integer, reach?: integer, likes?: integer, comments?: integer, shares?: integer, saves?: integer, clicks?: integer, views?: integer, follows?: ['integer', 'null'], completionRate?: number, profileViews?: integer, websiteClicks?: integer, impressionSources?: object, audienceTypes?: object, audienceCountries?: object, replays?: integer, retentionCurve?: object}, analyticsOff?: array of AnalyticsOffAccount}  Daily analytics timeline
400    Missing required postId parameter
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Forbidden (post belongs to another user or API key scope violation)
404    Post not found
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## runGoogleAnalyticsReport

```text
POST /v1/analytics/googleanalytics/report
Security  bearerAuth
Run a Google Analytics (GA4) report
Runs a report on a connected GA4 property through Google's Data API (`runReport`).
Source  zernio-python/openapi.yaml:48801
body  application/json allOf(GoogleAnalyticsReportFields, {dateRanges?: array of {startDate: string, endDate: string, name?: string} minItems=1 maxItems=4, offset?: integer minimum=0, keepEmptyRows?: boolean, currencyCode?: string})
200  application/json GoogleAnalyticsReport  Report rows from Google
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Google account that connected the property lost access to it, or revoked Zernio. Reconnect Google Analytics.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## runGoogleAnalyticsRealtimeReport

```text
POST /v1/analytics/googleanalytics/realtime
Security  bearerAuth
Run a Google Analytics (GA4) realtime report
Activity on a connected GA4 property in the last 30 minutes (up to 60 for Analytics 360),
through Google's `runRealtimeReport`. Not cached. Only realtime dimensions and metrics are
accepted, e.g. `country`, `unifiedScreenName` with `activeUsers`.
Source  zernio-python/openapi.yaml:48879
body  application/json allOf(GoogleAnalyticsReportFields, {minuteRanges?: array of {startMinutesAgo?: integer minimum=0 maximum=59, endMinutesAgo?: integer minimum=0 maximum=59, name?: string} minItems=1 maxItems=2})
200  application/json GoogleAnalyticsReport  Realtime report rows from Google
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Google account that connected the property lost access to it, or revoked Zernio. Reconnect Google Analytics.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getGoogleAnalyticsMetadata

```text
GET /v1/analytics/googleanalytics/metadata
Security  bearerAuth
List Google Analytics (GA4) dimensions and metrics
Every dimension and metric the connected GA4 property accepts in a report, including its
custom definitions. Cached for one hour.
Source  zernio-python/openapi.yaml:48938
query accountId  string
200  application/json {accountId?: string, propertyId?: string, dimensions?: array of {apiName?: string, uiName?: string, description?: string, category?: string, customDefinition?: boolean}, metrics?: array of {apiName?: string, uiName?: string, description?: string, type?: string, category?: string, customDefinition?: boolean}}  Available dimensions and metrics
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Google account that connected the property lost access to it, or revoked Zernio. Reconnect Google Analytics.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## queryGoogleSearchConsoleSearchAnalytics

```text
POST /v1/analytics/googlesearchconsole/search-analytics
Security  bearerAuth
Query Google Search Console search analytics
Clicks, impressions, CTR and average position from Google Search for a connected Search Console site, through Google's `searchAnalytics.query`.
Source  zernio-python/openapi.yaml:49003
body  application/json {accountId: string, fromDate?: string format="date", toDate?: string format="date", dimensions?: array of string enum=["date", "hour", "query", "page", "country", "device", "searchAppearance", "brandedClassification"], type?: string enum=["web", "image", "video", "news", "discover", "googleNews", "webMultimodal"], dimensionFilterGroups?: array of {groupType?: string enum=["and"], filters?: array of {dimension: string enum=["query", "page", "country", "device", "searchAppearance", "brandedClassification"], operator?: string enum=["equals", "notEquals", "contains", "notContains", "includingRegex", "excludingRegex"], expression: string}, filterLists?: array of {dimension: string enum=["country", "device"], expressions: array of string minItems=1} maxItems=2} maxItems=5, aggregationType?: string enum=["auto", "byPage", "byProperty", "byNewsShowcasePanel"], rowLimit?: integer minimum=1 maximum=25000, startRow?: integer minimum=0, dataState?: string enum=["final", "all", "hourly_all"]}
200  application/json {data?: array of {keys?: array of string, clicks?: number, impressions?: number, ctr?: number, position?: number}, pagination?: {hasMore?: boolean, nextStartRow?: ['integer', 'null']}, meta?: {accountId?: string, siteUrl?: string, fromDate?: string format="date", toDate?: string format="date", aggregationType?: ['string', 'null'], firstIncompleteDate?: ['string', 'null'] format="date", firstIncompleteHour?: ['string', 'null']}}  Rows from Google, ordered by clicks
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Google account that connected the site lost access to it in Search Console, or revoked Zernio. Reconnect Google Search Console.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Google could not be reached, or failed while answering. Nothing was changed; retry shortly.
```

## listGoogleSearchConsoleSitemaps

```text
GET /v1/analytics/googlesearchconsole/sitemaps
Security  bearerAuth
List Google Search Console sitemaps
The sitemaps submitted for a connected Search Console site, with when Google last read them, their errors and warnings and how many URLs each holds. Cached for 10 minutes.
Source  zernio-python/openapi.yaml:49140
query accountId  string
200  application/json {meta?: {accountId?: string, siteUrl?: string}, data?: array of {path?: string, lastSubmitted?: string format="date-time", lastDownloaded?: string format="date-time", isPending?: boolean, isSitemapsIndex?: boolean, type?: string, warnings?: string, errors?: string, contents?: array of {type?: string, submitted?: string, indexed?: string}}}  Sitemaps as Google reports them
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Google account that connected the site lost access to it in Search Console, or revoked Zernio. Reconnect Google Search Console.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Google could not be reached, or failed while answering. Nothing was changed; retry shortly.
```

## inspectGoogleSearchConsoleUrl

```text
POST /v1/analytics/googlesearchconsole/url-inspection
Security  bearerAuth
Inspect a URL in Google Search Console
Google's index status for one URL of a connected site: whether it is indexed, its canonical, last crawl, robots and fetch state, mobile usability and rich results. Returns Google's `inspectionResult` as is.
Source  zernio-python/openapi.yaml:49211
body  application/json {accountId: string, inspectionUrl: string format="uri", languageCode?: string}
200  application/json {data?: {inspectionUrl?: string, result?: object}, meta?: {accountId?: string, siteUrl?: string}}  Google's inspection result
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Google account that connected the site lost access to it in Search Console, or revoked Zernio. Reconnect Google Search Console.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Google could not be reached, or failed while answering. Nothing was changed; retry shortly.
```

## getCampaignManagerStandardReport

```text
GET /v1/analytics/campaignmanager360/reports/standard
Security  bearerAuth
Get a Campaign Manager 360 standard report
Impressions, clicks, media cost and total conversions of one CM360 advertiser, by day and campaign, from a CM360 standard report.
Source  zernio-python/openapi.yaml:49277
query accountId  string
query advertiserId  string
query fromDate?  string format="date"
query toDate?  string format="date"
200  application/json {status?: string enum=["ready"], data?: array of {date?: string format="date", campaignId?: string, campaignName?: string, impressions?: number, clicks?: number, mediaCost?: number, totalConversions?: number}, meta?: CampaignManagerReportMeta}  The report rows
202  application/json {status?: string enum=["processing"], retryAfterSeconds?: integer, meta?: CampaignManagerReportMeta}  CM360 is still building the report. Send the same request again after `Retry-After` seconds to collect it; the run is not started twice.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CampaignManagerReportForbidden  `campaignmanager360_reconnect_for_reports`: the connection was made without the reports scope (`dfareporting`), because it was connected before reports launched or the user left the permission unticked. Sending conversions keeps working. Reconnect Campaign Manager 360 once (`details.reconnect`) to read reports; the account id stays the same.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The date range is longer than 366 days (`query_too_large`). Split it into shorter windows.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Campaign Manager 360 could not be reached, or failed to build the report. Retry shortly, or narrow the date range.
```

## getCampaignManagerFloodlightReport

```text
GET /v1/analytics/campaignmanager360/reports/floodlight
Security  bearerAuth
Get a Campaign Manager 360 Floodlight report
Conversions and revenue of each Floodlight activity of one Floodlight configuration, by day, from a CM360 Floodlight report. Click-through and view-through conversions are split out.
Source  zernio-python/openapi.yaml:49395
query accountId  string
query floodlightConfigurationId  string
query fromDate?  string format="date"
query toDate?  string format="date"
200  application/json {status?: string enum=["ready"], data?: array of {date?: string format="date", activityId?: string, activityName?: string, totalConversions?: number, clickThroughConversions?: number, viewThroughConversions?: number, revenue?: number}, meta?: CampaignManagerReportMeta}  The report rows
202  application/json {status?: string enum=["processing"], retryAfterSeconds?: integer, meta?: CampaignManagerReportMeta}  CM360 is still building the report. Send the same request again after `Retry-After` seconds to collect it; the run is not started twice.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CampaignManagerReportForbidden  `campaignmanager360_reconnect_for_reports`: the connection was made without the reports scope (`dfareporting`), because it was connected before reports launched or the user left the permission unticked. Sending conversions keeps working. Reconnect Campaign Manager 360 once (`details.reconnect`) to read reports; the account id stays the same.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The date range is longer than 366 days (`query_too_large`). Split it into shorter windows.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Campaign Manager 360 could not be reached, or failed to build the report. Retry shortly, or narrow the date range.
```

## openTrackingWindow

```text
POST /v1/analytics/tracking
Security  bearerAuth
Open a tracking window
Starts watching a post's views and engagement.
Source  zernio-python/openapi.yaml:49505
body  application/json {postId?: string, accountId?: string, url?: string, trackingDays?: integer default=30 minimum=1 maximum=90, requestedBy?: string default="api"}
200  application/json TrackingWindowResponse  The post already had a window; it is returned unchanged
201  application/json TrackingWindowResponse  Window opened
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
404    Post or account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTrackingWindows

```text
GET /v1/analytics/tracking
Security  bearerAuth
List tracking windows
Lists the tracking windows you can see, newest first. Each window carries the latest verified
numbers we read from the platform.
Source  zernio-python/openapi.yaml:49589
query accountId?  string
query status?  string enum=["open", "completing", "completed", "cancelled"]
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {windows: array of TrackingWindow}  Tracking windows
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getTrackingWindow

```text
GET /v1/analytics/tracking/{windowId}
Security  bearerAuth
Get a tracking window
Returns one tracking window with the latest verified numbers we read from the platform. Once the window
has completed, `finalReadAt` and `completionReason` say how it closed.
Source  zernio-python/openapi.yaml:49641
path windowId  string
200  application/json TrackingWindowResponse  The tracking window
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
404    Tracking window not found
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## cancelTrackingWindow

```text
DELETE /v1/analytics/tracking/{windowId}
Security  bearerAuth
Cancel a tracking window
Stops tracking and returns the window with its final status. A window that already completed keeps its
`completed` status and its final read. A cancelled window gets no final read and fires no
`post.tracking_completed` webhook.
Source  zernio-python/openapi.yaml:49678
path windowId  string
200  application/json TrackingWindowResponse  The window after cancellation
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
404    Tracking window not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPostSamples

```text
GET /v1/analytics/samples
Security  bearerAuth
Get post samples
Returns the raw readings behind a post's numbers, oldest first.
Source  zernio-python/openapi.yaml:49717
query postId  string
query fromDate?  string format="date-time"
query toDate?  string format="date-time"
query limit?  integer default=500 minimum=1 maximum=2000
200  application/json {postId: string, samples: array of PostSample}  Samples for the post
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
404    Post not found
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getPostAuthenticity

```text
GET /v1/posts/{postId}/authenticity
Security  bearerAuth
Get a post's authenticity score
Returns Zernio's authenticity score for a post: an integer from 0 to 100 where higher means the view pattern looks more like organic viewing.
Source  zernio-python/openapi.yaml:49784
path postId  string
200  application/json PostAuthenticity  The post's authenticity score
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
404    Post not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPostAuthenticity

```text
GET /v1/analytics/authenticity
Security  bearerAuth
List authenticity scores
Lists the stored authenticity scores for one connected account, newest first. Analytics access is included on usage-based plans; legacy plans need the Analytics add-on.
Source  zernio-python/openapi.yaml:49829
query accountId  string
query minScore?  integer minimum=0 maximum=100
query maxScore?  integer minimum=0 maximum=100
query from?  string format="date-time"
query to?  string format="date-time"
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {scores: array of PostAuthenticity}  Authenticity scores
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    API key scope violation.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGoogleBusinessPerformance

```text
GET /v1/analytics/googlebusiness/performance
Security  bearerAuth
Get Google Business Profile performance metrics
Returns daily performance metrics for a Google Business Profile location.
Metrics include impressions (Maps/Search, desktop/mobile), website clicks,
call clicks, direction requests, conversations, bookings, and food orders.
Data may be delayed 2-3 days. Max 18 months of historical data.
Source  zernio-python/openapi.yaml:49902
query accountId  string
query metrics?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query startDate?  string format="date"
query endDate?  string format="date"
200  application/json {success?: boolean, accountId?: string, platform?: string, dateRange?: {startDate?: string format="date", endDate?: string format="date"}, metrics?: object, dataDelay?: string}  Performance metrics with daily time series
400    Invalid parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## getGoogleBusinessSearchKeywords

```text
GET /v1/analytics/googlebusiness/search-keywords
Security  bearerAuth
Get Google Business Profile search keywords
Returns search keywords that triggered impressions for a Google Business Profile location.
Source  zernio-python/openapi.yaml:50047
query accountId  string
query startMonth?  string
query endMonth?  string
query pageToken?  string
200  application/json {success?: boolean, accountId?: string, platform?: string, monthRange?: {startMonth?: string, endMonth?: string}, keywords?: array of {keyword?: string, impressions?: integer, impressionsThreshold?: ['integer', 'null']}, nextPageToken?: ['string', 'null'], note?: string}  Search keywords with impression counts
400    Invalid parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## getContentFormatBreakdown

```text
GET /v1/analytics/format-breakdown
Security  bearerAuth
Get performance by content format
Compares content formats (image, video, carousel, text) over a date range: how many posts of each format were published and what they received.
A GIF counts as `image` and a document as `text`. `formats` is sorted by `avgEngagementRate`, the best first, and lists only formats with posts in the range.
Source  zernio-python/openapi.yaml:50176
query platform?  string default="all"
query profileId?  string default="all"
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
query fromDate?  string format="date"
query toDate?  string format="date"
200  application/json {success: boolean, formats: array of {mediaType: string enum=["image", "video", "carousel", "text"], postCount: integer, totalImpressions: integer, totalReach: integer, totalViews: integer, totalLikes: integer, totalComments: integer, totalShares: integer, totalSaves: integer, avgEngagementRate: number}, overall: {avgEngagementRate: number}}  One row per content format.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    The profile is not accessible with this API key or caller.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getAnalyticsShareCard

```text
GET /v1/analytics/share-card
Security  bearerAuth
Get a period's shareable stats
The figures of a shareable summary card for one period: exposure (views, or impressions on platforms that report no views), followers, engagement rate, interactions, posts published and the top post by views.
Source  zernio-python/openapi.yaml:50288
query fromDate  string format="date"
query toDate?  string format="date"
query platform?  string default="all"
query profileId?  string default="all"
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
200  application/json AnalyticsShareCard  The card's figures.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    The caller cannot read the requested profile, the API key is scoped to other profiles, or the profile sits outside the plan's profile limit (`code` `PROFILE_OVER_LIMIT`).
404    The profile was not found, or `accountId` is not an account in this scope (`account_not_found`).
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getAnalyticsShareCardImage

```text
GET /v1/analytics/share-card/image
Security  bearerAuth
Get a period's share card image
Draws the figures of `GET /v1/analytics/share-card` as a PNG to post or send: 1080x1080 (`square`), 1080x1350 (`portrait`) or 1080x1920 (`story`).
Source  zernio-python/openapi.yaml:50345
query fromDate  string format="date"
query toDate?  string format="date"
query platform?  string default="all"
query profileId?  string default="all"
query accountId?  string
query source?  string enum=["all", "late", "external"] default="all"
query format?  string enum=["square", "portrait", "story"] default="square"
query theme?  string enum=["coral", "dark"] default="coral"
query hero?  string enum=["views", "followersGained", "followers", "engagementRate", "posts", "bestPlatform", "reach", "likes", "comments", "shares", "saves", "clicks"]
query stats?  string
query topPost?  boolean
query download?  boolean
200  image/png string format="binary"  The card as a PNG.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AnalyticsAddonRequired  Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    The caller cannot read the requested profile, the API key is scoped to other profiles, or the profile sits outside the plan's profile limit (`code` `PROFILE_OVER_LIMIT`).
404    The profile was not found, or `accountId` is not an account in this scope (`account_not_found`).
422    The period has no views, impressions or posts to draw (`share_card_empty`).
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## listExternalPosts

```text
GET /v1/external-posts
Security  bearerAuth
List an account's synced posts
Lists the posts Zernio synced from one connected account, newest first, with each post's platform ids. Deleted posts are left out. About the last 12 months are kept per account.
Source  zernio-python/openapi.yaml:53572
query accountId  string
query limit?  integer default=50 minimum=1
query page?  integer default=1 minimum=1
200  application/json {posts?: array of allOf(ExternalPostSummary, {_id?: string, contentNotRetained?: boolean}), pagination?: Pagination}  One page of synced posts
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## syncExternalPosts

```text
POST /v1/posts/sync-external
Security  bearerAuth
Sync an external post
Fetch an account's latest external posts (published directly on the platform, not through Zernio) on demand. A newly published post is then retrievable within seconds instead of waiting for the background sync, which refreshes each account at most every ~90 minutes.
Source  zernio-python/openapi.yaml:53628
body  application/json {accountId: string, url?: string, postId?: string}
200  application/json {synced?: {postsFound?: integer, postsSynced?: integer, skipped?: boolean}, found?: boolean, post?: oneOf(ExternalPostSummary, null), posts?: array of ExternalPostSummary}  Sync result. When `url` or `postId` is provided, returns the matched post (or `found: false`). When neither is provided, returns the account's freshly-synced recent posts.
400    Invalid request (e.g. `accountId` missing or malformed)
404    Account not found (or not owned by the authenticated user)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
401    The platform authorization has expired. Reconnect the account.
402  XReadPaymentRequired  The request is blocked by billing. `code` says which:
403    The API key lacks access to this account or the platform denied access. For X accounts it returns X_ANALYTICS_NOT_ENABLED when X analytics is not enabled for the account, or PAYMENT_REQUIRED when X access is paused for failed billing.
409    The account is inactive or needs reconnection. Stop scheduled retries until it is reconnected.
```

## getLinkedInAggregateAnalytics

```text
GET /v1/accounts/{accountId}/linkedin-aggregate-analytics
Security  bearerAuth
Get LinkedIn aggregate stats
Returns aggregate analytics across all posts for a LinkedIn personal account. Requires r_member_postAnalytics scope.
Source  zernio-python/openapi.yaml:70790
path accountId  string
query aggregation?  string enum=["TOTAL", "DAILY"] default="TOTAL"
query fromDate?  string format="date"
query toDate?  string format="date"
query startDate?  string format="date"
query endDate?  string format="date"
query metrics?  string
200  application/json oneOf(LinkedInAggregateAnalyticsTotalResponse, LinkedInAggregateAnalyticsDailyResponse)  Aggregate analytics data
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Missing required LinkedIn scope.
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502  UpstreamFailure  The platform returned a server error.
```

## getLinkedInPostAnalytics

```text
GET /v1/accounts/{accountId}/linkedin-post-analytics
Security  bearerAuth
Get LinkedIn post stats
Returns analytics for a specific LinkedIn post by URN. Works for both personal and organization accounts. Saves, sends, profile views, follows and premium custom button clicks are only populated for personal accounts (LinkedIn does not expose these metrics on the organization analytics endpoint).
Source  zernio-python/openapi.yaml:71021
path accountId  string
query urn  string
200  application/json {accountId?: string, platform?: string, accountType?: string enum=["personal", "organization"], username?: string, postUrn?: string, analytics?: {impressions?: integer, reach?: integer, likes?: integer, comments?: integer, shares?: integer, saves?: integer, sends?: integer, clicks?: integer, profileViews?: integer, follows?: integer, premiumCtaClicks?: integer, views?: integer, engagementRate?: number}, lastUpdated?: string format="date-time"}  Post analytics data
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Missing required LinkedIn scope.
404    Account or post not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## getLinkedInPostReactions

```text
GET /v1/accounts/{accountId}/linkedin-post-reactions
Security  bearerAuth
Get LinkedIn post reactions
Returns individual reactions for a specific LinkedIn post, including reactor profiles
(name, headline/job title, profile picture, profile URL, reaction type).
Only works for organization/company page accounts. LinkedIn restricts reaction
data for personal profiles (r_member_social_feed is a closed permission).
Source  zernio-python/openapi.yaml:71156
path accountId  string
query urn  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  integer default=0 minimum=0
200  application/json {accountId?: string, platform?: string, accountType?: string, username?: string, postUrn?: string, reactions?: array of {reactionType?: string, reactionLabel?: string, reactedAt?: string format="date-time", from?: {urn?: string, name?: string, headline?: string, username?: string, profilePicture?: string, profileUrl?: string}}, pagination?: {hasMore?: boolean, cursor?: string, total?: integer}, lastUpdated?: string format="date-time"}  Reactions with reactor profiles
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
403    Missing required LinkedIn scope.
404    Account or post not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getFacebookPostReactions

```text
GET /v1/accounts/{accountId}/facebook-post-reactions
Security  bearerAuth
Get Facebook post reactions
Returns the reaction breakdown for a Facebook Page post: a count per reaction type
plus the overall total.
Source  zernio-python/openapi.yaml:73421
path accountId  string
query postId  string
200  application/json {accountId?: string, platform?: string, username?: string, postId?: string, total?: integer, breakdown?: {like?: integer, love?: integer, haha?: integer, wow?: integer, sad?: integer, angry?: integer, care?: integer}, lastUpdated?: string format="date-time"}  Reaction breakdown for the post
400    Invalid accountId format, not a Facebook account, or missing postId parameter
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Facebook rejected the request
```

## listFacebookVisitorPosts

```text
GET /v1/accounts/{accountId}/facebook-visitor-posts
Security  bearerAuth
List visitor posts on a Facebook Page
Returns the posts other people published on the connected Facebook Page, newest first. A Page without visitor posts returns an empty `data` array.
Source  zernio-python/openapi.yaml:73489
path accountId  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string minLength=1 maxLength=4096
200  application/json {data: array of FacebookVisitorPost, nextCursor: ['string', 'null']}  One page of visitor posts
400    Invalid accountId, limit or cursor, an account on another platform (`platform_not_supported`), or Meta refused the request (`platform_api_error`, for example the Page was connected without the `pages_read_user_content` permission).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account.
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listFacebookTaggedPosts

```text
GET /v1/accounts/{accountId}/facebook-tagged-posts
Security  bearerAuth
List the posts a Facebook Page is tagged in
Returns the public posts where other people or Pages tagged the connected
Facebook Page, as Meta returns them from the Page's `tagged` edge.
Source  zernio-python/openapi.yaml:73600
path accountId  string
query limit?  integer default=25 minimum=1 maximum=50
query cursor?  string minLength=1 maxLength=1000
200  application/json {data: array of FacebookTaggedPost, nextCursor: ['string', 'null']}  One page of posts the Page is tagged in
400    Invalid accountId, limit or cursor, an account on another platform (`platform_not_supported`), or Meta refused the request (`platform_api_error`, for example a missing `pages_read_user_content` permission).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account.
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Targeting](18-ad-targeting.md)

Next · [Version 1 · Automations](20-automations.md)
