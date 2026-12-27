# Version 1 · Accounts

The Accounts group contains 43 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Accounts operation"]
```


```mermaid
flowchart TD
    N0_0["listAccounts"] --> N0_1["Success 200"]
    N1_0["Other responses for listAccounts"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listAccounts

```text
GET /v1/accounts
Security  bearerAuth
List accounts
Returns connected accounts. Only includes accounts within the plan limit by default. Follower data requires analytics access.
Source  zernio-python/openapi.yaml:56124
query profileId?  string
query platform?  string
query status?  string enum=["connected", "disconnected"]
query search?  string minLength=1 maxLength=100
query category?  string enum=["social", "ads", "communication", "blogs", "crm", "analytics"]
query sort?  string enum=["account", "platform", "profile", "status", "connected"]
query order?  string enum=["asc", "desc"] default="asc"
query includeOverLimit?  boolean default=false
query excludeHidden?  boolean default=false
query platforms?  string
query adAccountRows?  boolean default=false
query includeCreatorAccounts?  boolean default=false
query includeSandbox?  boolean default=false
query includeStatusCounts?  boolean default=false
query page?  integer minimum=1
query limit?  integer minimum=1 maximum=500
query cursor?  string
query profileIds?  string
query perProfile?  integer minimum=1 maximum=24
200  application/json AccountsListResponse  Accounts (with optional pagination)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getFollowerStats

```text
GET /v1/accounts/follower-stats
Security  bearerAuth
Get follower stats
Returns follower count history and growth metrics for connected accounts.
Requires analytics access. Follower counts are refreshed once per day.
Source  zernio-python/openapi.yaml:56308
query accountIds?  string
query profileId?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query granularity?  string enum=["daily", "weekly", "monthly"] default="daily"
query limit?  integer minimum=1 maximum=25
query cursor?  string
200  application/json FollowerStatsResponse  Follower stats
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Analytics access required. Legacy plans need the Analytics add-on; included by default on usage-based plans.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAccount

```text
GET /v1/accounts/{accountId}
Security  bearerAuth
Get account
Returns one connected account, in the same shape as an item of `GET /v1/accounts`.
Source  zernio-python/openapi.yaml:56409
path accountId  string
200  application/json {account: ListedAccount}  The account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## updateAccount

```text
PUT /v1/accounts/{accountId}
Security  bearerAuth
Update account
Updates a connected account's display name or username override.
Source  zernio-python/openapi.yaml:56461
path accountId  string
body  application/json {username?: string, displayName?: string, xCapabilities?: {analytics?: boolean, inbox?: boolean}, metaAdsSyncEnabled?: boolean}
200  application/json {message?: string, username?: string, displayName?: string, xCapabilities?: {analytics?: boolean, inbox?: boolean}, metaAdsSyncEnabled?: boolean}  Updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    `metaAdsSyncEnabled: true` on a Facebook account without `ads_management` and `ads_read` (`reconnect_required`), without ads access (`ads_addon_required`) or over the managed ads allowance (`ads_allowance_exceeded`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## moveAccountToProfile

```text
PATCH /v1/accounts/{accountId}
Security  bearerAuth
Move account to another profile
Moves a connected account to a different profile of the same team (in
the active workspace, when the request has one). The target profile can
be any profile of that team, not only one created by the account's owner.
Source  zernio-python/openapi.yaml:56585
path accountId  string
body  application/json {profileId: string}
200  application/json {message?: string, profileId?: string}  Account moved
400    Missing or invalid profileId
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    API key does not have access to the source account or target profile.
404    Account or target profile not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAccount

```text
DELETE /v1/accounts/{accountId}
Security  bearerAuth
Disconnect account
Disconnects and removes a connected account, and fires account.disconnected with disconnectionType intentional.
Source  zernio-python/openapi.yaml:56636
path accountId  string
query purge?  boolean default=false
200  application/json {message?: string, purged?: boolean, gracePeriodEndsAt?: string format="date-time", warning?: {code: string enum=["whatsapp_history_retained"], message: string}}  Disconnected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAllAccountsHealth

```text
GET /v1/accounts/health
Security  bearerAuth
Check accounts health
Returns health status of all connected accounts including token validity, permissions, and issues needing attention. A failing or stalled analytics sync (see `analyticsSync`) raises a healthy account to at least warning.
Source  zernio-python/openapi.yaml:56693
query profileId?  string
query platform?  string enum=["facebook", "instagram", "linkedin", "twitter", "tiktok", "youtube", "threads", "pinterest", "reddit", "bluesky", "googlebusiness", "googlechat", "telegram", "snapchat", "discord", "slack", "whatsapp", "shopify", "wordpress", "wix", "linkedinads", "metaads", "pinterestads", "tiktokads", "xads", "googleads", "openaiads", "redditads", "microsoftads", "dv360ads", "sms", "phone", "rcs", "imessage", "whopads", "applovinads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "klaviyo", "attentive", "mailchimp", "kit", "customendpoint", "impact", "awin", "hubspot", "salesforce", "gohighlevel", "webflow", "webhook", "googleanalytics", "line", "wechat", "googletagmanager", "googlesearchconsole", "stripe", "paddle", "chargebee", "revenuecat", "campaignmanager360", "tradedeskads", "tradedeskdsp", "appleads", "amazonads", "google", "microsoft", "imap"]
query status?  string enum=["healthy", "warning", "error"]
200  application/json {summary?: {total?: integer, healthy?: integer, warning?: integer, error?: integer, needsReconnect?: integer}, accounts?: array of {accountId?: string, platform?: string, username?: string, displayName?: string, profileId?: string, status?: string enum=["healthy", "warning", "error"], canPost?: boolean, canFetchAnalytics?: boolean, analyticsSupported?: boolean, scopeAreas?: object, tokenValid?: boolean, tokenExpiresAt?: string format="date-time", needsReconnect?: boolean, issues?: array of string, ownerUserId?: string, disconnectReason?: ['string', 'null'], disconnectionType?: ['string', 'null'] enum=["intentional", "unintentional", null], unhealthySince?: ['string', 'null'] format="date-time", providerError?: oneOf(AuthProviderError, null), analyticsSync?: {status?: string enum=["ok", "failing", "stalled", "never_synced"], lastSyncedAt?: ['string', 'null'] format="date-time"}, analyticsOff?: AnalyticsOff, inboundActivity?: anyOf(InboundActivity, null), coexistenceHistorySync?: anyOf(CoexistenceHistorySync, null), publishingRestriction?: {reason?: string enum=["restricted", "suspended", "verification_required", "auth_expired"], message?: string, since?: string format="date-time", lastFailedAt?: string format="date-time", blocksPublishNow?: boolean}, messagingRestriction?: {code?: ['integer', 'null'], subcode?: ['integer', 'null'], message?: ['string', 'null'], firstSeenAt?: string format="date-time", lastSeenAt?: string format="date-time", pausedUntil?: ['string', 'null'] format="date-time"}}}  Account health summary
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAccountHealth

```text
GET /v1/accounts/{accountId}/health
Security  bearerAuth
Check account health
Returns detailed health info for a specific account including token status, permissions, and recommendations.
Source  zernio-python/openapi.yaml:57071
path accountId  string
200  application/json {accountId?: string, platform?: string, integrationLane?: string enum=["business", "developer"], sendCap?: {limit?: integer, baseLimit?: integer, doubled?: boolean, doublesAt?: ['string', 'null'] format="date-time", used?: integer, resetsAt?: string format="date-time"}, push?: string enum=["active", "pending", "failed", "not_applicable"], mailbox?: {status?: string enum=["unavailable"], reason?: string enum=["no_mailbox", "gmail_not_enabled"], message?: string, detectedAt?: string format="date-time"}, sentItemsSync?: string enum=["push", "poll"], username?: string, displayName?: string, status?: string enum=["healthy", "warning", "error"], tokenStatus?: {valid?: boolean, expiresAt?: string format="date-time", expiresIn?: string, needsRefresh?: boolean}, permissions?: {posting?: array of {scope?: string, granted?: boolean, required?: boolean}, analytics?: array of {scope?: string, granted?: boolean, required?: boolean}, optional?: array of {scope?: string, granted?: boolean, required?: boolean}, canPost?: boolean, canFetchAnalytics?: boolean, analyticsSupported?: boolean, missingRequired?: array of string, scopeAreas?: object}, issues?: array of string, recommendations?: array of string, ownerUserId?: string, disconnectReason?: ['string', 'null'], disconnectionType?: ['string', 'null'] enum=["intentional", "unintentional", null], unhealthySince?: ['string', 'null'] format="date-time", providerError?: oneOf(AuthProviderError, null), analyticsSync?: {status?: string enum=["ok", "failing", "stalled", "never_synced"], lastSyncedAt?: ['string', 'null'] format="date-time"}, analyticsOff?: AnalyticsOff, inboundActivity?: anyOf(InboundActivity, null), publishingRestriction?: {reason?: string enum=["restricted", "suspended", "verification_required", "auth_expired"], message?: string, since?: string format="date-time", lastFailedAt?: string format="date-time", blocksPublishNow?: boolean}, messagingRestriction?: {code?: ['integer', 'null'], subcode?: ['integer', 'null'], message?: ['string', 'null'], firstSeenAt?: string format="date-time", lastSeenAt?: string format="date-time", pausedUntil?: ['string', 'null'] format="date-time"}, coexistenceHistorySync?: anyOf(CoexistenceHistorySync, null), platformConnection?: {status?: string enum=["connected", "disconnected", "unknown"], checkedAt?: string format="date-time", phoneStatus?: ['string', 'null'], metaError?: {code?: integer, subcode?: integer, message?: string}, inboundWebhookSubscribed?: ['boolean', 'null'], movedToAnotherProvider?: boolean, canSendMessage?: ['string', 'null'], messagingBlockers?: array of {entityType?: ['string', 'null'], canSendMessage?: string, code?: ['integer', 'null'], description?: string, possibleSolution?: ['string', 'null']}}, lineWebhook?: {active?: ['boolean', 'null'], destination?: ['string', 'null'] enum=["zernio", "another_zernio_account", "other", "missing", null], checkedAt?: string format="date-time"}}  Account health details
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAccountPosts

```text
GET /v1/accounts/{accountId}/posts
Security  bearerAuth
List posts published on the platform
Returns the most recent posts that exist on the platform for a connected account, newest first, read live from the platform API. This covers everything on the account, including posts that were never created through Zernio. LinkedIn personal profiles are the exception: their list is always empty.
Source  zernio-python/openapi.yaml:57404
path accountId  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {status?: string enum=["success"], posts?: array of {id?: string, platform?: string, message?: string, createdTime?: string format="date-time", permalink?: string, picture?: string, mediaType?: string, commentCount?: integer, likeCount?: integer, reactionCount?: integer, shareCount?: integer, cid?: string, subreddit?: string, title?: string, description?: string, link?: string, boardId?: string, boardOwnerUsername?: string, isOwner?: boolean}, pagination?: {hasMore: boolean, nextCursor: ['string', 'null']}, lastUpdated?: string format="date-time"}  Posts list
400    Invalid accountId, limit or cursor, platform does not support posts listing, or the account has no access token
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  XReadPaymentRequired  The request is blocked by billing. `code` says which:
403    X analytics capability not enabled for this account (code X_ANALYTICS_NOT_ENABLED), or Meta refused to read a Facebook Page feed for a missing permission (pages_read_user_content not granted, or the Page left out of a later Meta authorization) (code reconnect_required): reconnect without scopes, or with comments in scopes, and select the Page.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## getInstagramFollowStatus

```text
GET /v1/accounts/{accountId}/follow-status/{userId}
Security  bearerAuth
Check whether an Instagram user follows the account
Resolves the follow relationship between an Instagram user and the connected account, plus their public profile counters.
Source  zernio-python/openapi.yaml:57532
path accountId  string
path userId  string
query refresh?  boolean
200  application/json {userId: string, accountId: string, isFollower: ['boolean', 'null'], isFollowedByAccount?: ['boolean', 'null'], followerCount?: ['integer', 'null'], isVerified?: ['boolean', 'null'], username?: ['string', 'null'], name?: ['string', 'null'], unavailableReason?: ['string', 'null'] enum=["consent_required", "dm_access_disabled", "not_messageable", "error", null]}  Follow status (fields are null when Meta would not resolve it)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTikTokCommercialMusic

```text
GET /v1/accounts/{accountId}/tiktok/commercial-music
Security  bearerAuth
List trending commercial music
Returns the 100 currently trending tracks of TikTok's Commercial Music Library for a TikTok account connected through the TikTok for Business app.
Source  zernio-python/openapi.yaml:57611
path accountId  string
query countryCode?  string minLength=2 maxLength=2
200  application/json {tracks?: array of {id?: string, commercialMusicId?: string, name?: string, artist?: string, durationSec?: integer, genres?: array of string, previewUrl?: string, thumbnailUrl?: string, rank?: integer, clip?: {id?: string, durationSec?: integer, previewUrl?: string}}}  The trending tracks, rank 1 first
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## searchTikTokLocations

```text
GET /v1/accounts/{accountId}/tiktok/locations
Security  bearerAuth
Search TikTok location tags
Searches the location tags a TikTok account connected through the TikTok for Business app can attach to a video post.
Source  zernio-python/openapi.yaml:57677
path accountId  string
query query  string minLength=1 maxLength=100
200  application/json {locations?: array of {id?: string, name?: string, address?: string}}  The closest location tags, best match first
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTikTokCreatorInfo

```text
GET /v1/accounts/{accountId}/tiktok/creator-info
Security  bearerAuth
Get TikTok creator info
Returns TikTok creator details, available privacy levels, posting limits, and commercial content options for a specific TikTok account. Only works with TikTok accounts.
Source  zernio-python/openapi.yaml:57726
path accountId  string
query mediaType?  string enum=["video", "photo"] default="video"
200  application/json {creator?: {nickname?: string, avatarUrl?: string, isVerified?: boolean, canPostMore?: boolean}, privacyLevels?: array of {value?: string, label?: string}, postingLimits?: {maxVideoDurationSec?: integer, interactionSettings?: {allow_comment?: {enabled?: boolean, required?: boolean, default?: boolean, label?: string}, allow_duet?: {enabled?: boolean, required?: boolean, default?: boolean, label?: string}, allow_stitch?: {enabled?: boolean, required?: boolean, default?: boolean, label?: string}}}, commercialContentTypes?: array of {value?: string, label?: string, requires?: array of string}}  TikTok creator info and posting options
400    Account is not a TikTok account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Creator has reached TikTok daily posting limit
```

## listBusinessPartners

```text
GET /v1/accounts/{accountId}/business-partners
Security  bearerAuth
List partner businesses of the Page
The business portfolios (Meta Business Managers) that may act on the Facebook Page
behind this account, plus the Page's owning portfolio and linked Instagram
professional account. Works on Facebook accounts and on Instagram accounts connected
through Facebook Login.
Source  zernio-python/openapi.yaml:70085
path accountId  string
200  application/json {page?: MetaPageOwnership, partners?: array of MetaPagePartner}  Page ownership and partners
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused the connecting user:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Facebook Page is linked (Instagram Login account, or no Page selected).
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## grantBusinessPartner

```text
POST /v1/accounts/{accountId}/business-partners
Security  bearerAuth
Share the Page with a partner business
Grants a partner business portfolio tasks on the Facebook Page behind this account.
Source  zernio-python/openapi.yaml:70121
path accountId  string
body  application/json {businessId: string, permittedTasks?: array of string enum=["MANAGE", "CREATE_CONTENT", "MODERATE", "MESSAGING", "ADVERTISE", "ANALYZE", "MODERATE_COMMUNITY", "MANAGE_JOBS", "PAGES_MESSAGING", "PAGES_MESSAGING_SUBSCRIPTIONS", "READ_PAGE_MAILBOXES", "VIEW_MONETIZATION_INSIGHTS", "MANAGE_LEADS", "CASHIER_ROLE", "GLOBAL_STRUCTURE_MANAGEMENT", "PROFILE_PLUS_FULL_CONTROL", "PROFILE_PLUS_MANAGE", "PROFILE_PLUS_FACEBOOK_ACCESS", "PROFILE_PLUS_CREATE_CONTENT", "PROFILE_PLUS_MODERATE", "PROFILE_PLUS_MODERATE_DELEGATE_COMMUNITY", "PROFILE_PLUS_MESSAGING", "PROFILE_PLUS_ADVERTISE", "PROFILE_PLUS_ANALYZE", "PROFILE_PLUS_REVENUE", "PROFILE_PLUS_MANAGE_LEADS", "PROFILE_PLUS_CREATIVE_MANAGEMENT", "PROFILE_PLUS_CREATOR_MANAGEMENT", "PROFILE_PLUS_GLOBAL_STRUCTURE_MANAGEMENT"]}
201  application/json {page?: MetaPageOwnership, partner?: {businessId?: string, permittedTasks?: array of string}}  Page shared
200  application/json {page?: MetaPageOwnership, partner?: {businessId?: string, permittedTasks?: array of string}, alreadyShared?: boolean}  The portfolio already had access; nothing changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused the connecting user:
404    Account not found, or Meta could not load the partner business.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The Page is not owned by a business portfolio, or no Page is linked to the account.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## revokeBusinessPartner

```text
DELETE /v1/accounts/{accountId}/business-partners
Security  bearerAuth
Revoke a partner business from the Page
Removes every task the partner business portfolio held on the Page.
Source  zernio-python/openapi.yaml:70203
path accountId  string
query businessId  string
200  application/json {pageId?: string, businessId?: string, revoked?: boolean}  Access revoked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the connecting user lacks business_management or is not an admin of the owning portfolio.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Facebook Page is linked to the account.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getHubSpotSettings

```text
GET /v1/accounts/{accountId}/hubspot-settings
Security  bearerAuth
Get HubSpot account settings
Read a connected HubSpot portal and what Zernio syncs to it.
Source  zernio-python/openapi.yaml:74288
path accountId  string
200  application/json {account?: HubSpotSettings}  HubSpot settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateHubSpotSettings

```text
PATCH /v1/accounts/{accountId}/hubspot-settings
Security  bearerAuth
Update HubSpot account settings
Turn contact sync, message logging, delivery status, deal reporting or qualified leads on or off for a connected HubSpot portal, or set defaults for the contact properties the portal requires. Send at least one field; omitted fields keep their value. Settings survive reconnecting the same portal.
Source  zernio-python/openapi.yaml:74322
path accountId  string
body  application/json {syncContacts?: boolean, logMessages?: boolean, logDeliveryStatus?: boolean, contactDefaults?: object, reportDeals?: boolean, useDealsAsResults?: boolean, qualifiedLeads?: {enabled: boolean, property: string, values: array of string minLength=1 maxLength=200 maxItems=50}}
200  application/json {message?: string, account?: HubSpotSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listHubSpotContactProperties

```text
GET /v1/accounts/{accountId}/hubspot-settings/contact-properties
Security  bearerAuth
List HubSpot contact properties
The connected portal's visible contact properties, with the values of those that have a fixed list. Use it to pick the property and values of `qualifiedLeads`. Cached for 10 minutes.
Source  zernio-python/openapi.yaml:74429
path accountId  string
200  application/json {properties?: array of HubSpotContactProperty}  Contact properties, sorted by label
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGohighlevelSettings

```text
GET /v1/accounts/{accountId}/gohighlevel-settings
Security  bearerAuth
Get LeadConnector account settings
Read a connected LeadConnector sub-account and what Zernio relays from it and writes back to it.
Source  zernio-python/openapi.yaml:74469
path accountId  string
200  application/json {account?: GohighlevelSettings}  LeadConnector settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateGohighlevelSettings

```text
PATCH /v1/accounts/{accountId}/gohighlevel-settings
Security  bearerAuth
Update LeadConnector account settings
Turn the conversion relay, the write-back to LeadConnector contacts, forwarding to the profile's ad platforms, contact sync, conversation logging, delivery marks or the ad lead sync on or off for a connected LeadConnector sub-account. Send at least one field; omitted fields keep their value. Settings survive reconnecting the same sub-account.
Source  zernio-python/openapi.yaml:74503
path accountId  string
body  application/json {relayConversions?: boolean, writeBackAttribution?: boolean, reportToAds?: boolean, syncContacts?: boolean, logMessages?: boolean, logDeliveryStatus?: boolean, syncAdLeads?: boolean, mirrorConversations?: boolean}
200  application/json {message?: string, account?: GohighlevelSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listGohighlevelAudienceSyncs

```text
GET /v1/accounts/{accountId}/gohighlevel-audiences
Security  bearerAuth
List LeadConnector tag audience syncs
List the tags of a connected LeadConnector sub-account that Zernio keeps as customer list audiences on Meta and Reddit ad accounts, the ad accounts a tag can sync to (`targetChoices`), and the sub-account's tags. Pass a `targetChoices` entry to `startGohighlevelAudienceSync` to start a sync.
Source  zernio-python/openapi.yaml:74575
path accountId  string
200  application/json GohighlevelAudienceSyncOverview  Tag audience syncs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## startGohighlevelAudienceSync

```text
POST /v1/accounts/{accountId}/gohighlevel-audiences
Security  bearerAuth
Sync a LeadConnector tag to ad audiences
Keep every LeadConnector contact with a tag as a customer list audience on one or more Meta or Reddit ad accounts of the profile. Take `targets` from `targetChoices` of `listGohighlevelAudienceSyncs`.
Source  zernio-python/openapi.yaml:74611
path accountId  string
body  application/json {tag: string maxLength=100, targets: array of {accountId: string, adAccountId: string} minItems=1 maxItems=20, audienceName?: string maxLength=200}
201  application/json {sync?: GohighlevelAudienceSync, failedTargets?: array of string}  Sync started
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is read-only.
404    Account not found
409    The tag is being set up or synced right now, or is already synced. Retry later, or stop the existing sync first.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## stopGohighlevelAudienceSync

```text
DELETE /v1/accounts/{accountId}/gohighlevel-audiences/{syncId}
Security  bearerAuth
Stop a LeadConnector tag audience sync
Stop keeping a tag in sync. Its audiences stay on the ad accounts with their current members, so running ads keep their targeting; delete an audience with `deleteAdAudience`. Needs a read-write key.
Source  zernio-python/openapi.yaml:74702
path accountId  string
path syncId  string
200  application/json {message?: string}  Sync stopped
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is read-only.
404    Account or sync not found
409    The tag is being set up or synced right now, or is already synced. Retry later, or stop the existing sync first.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGohighlevelFunnelTracking

```text
GET /v1/accounts/{accountId}/gohighlevel-funnel-tracking
Security  bearerAuth
Get LeadConnector funnel tracking
Get the Zernio tag for a connected LeadConnector sub-account's funnels and websites, created on the first call, and the line to paste into each funnel's tracking code (the funnel's Settings, then Head tracking code).
Source  zernio-python/openapi.yaml:74752
path accountId  string
200  application/json GohighlevelFunnelTracking  Funnel tracking
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## verifyGohighlevelFunnelTracking

```text
POST /v1/accounts/{accountId}/gohighlevel-funnel-tracking/verify
Security  bearerAuth
Check the Zernio tag on a LeadConnector funnel page
Load a live funnel or website page and report whether it carries the sub-account's Zernio tag. A page that does adds its domain to the tag's domains, so visits there are tied to the contacts who fill its forms.
Source  zernio-python/openapi.yaml:74789
path accountId  string
body  application/json {url: string maxLength=2048 format="uri"}
200  application/json GohighlevelFunnelTracking  Funnel tracking, with the page check
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is read-only.
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendGohighlevelPastWonDeals

```text
POST /v1/accounts/{accountId}/gohighlevel-won-deals-backfill
Security  bearerAuth
Send past LeadConnector won deals as conversions
Send the opportunities a connected LeadConnector sub-account won in the last 90 days through the conversion relay. Each is stored as a Purchase conversion and forwarded to the profile's ad platforms when `reportToAds` is on.
Source  zernio-python/openapi.yaml:74845
path accountId  string
200  application/json {outcome: string enum=["sent", "relay_off"], sent?: integer, failed?: integer, remaining?: integer}  Backfill result
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is read-only.
404    Account not found
409    Another call is sending this sub-account's past won deals. Retry when it ends.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSalesforceSettings

```text
GET /v1/accounts/{accountId}/salesforce-settings
Security  bearerAuth
Get Salesforce account settings
Read a connected Salesforce org and what Zernio syncs to it.
Source  zernio-python/openapi.yaml:74906
path accountId  string
200  application/json {account?: SalesforceSettings}  Salesforce settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateSalesforceSettings

```text
PATCH /v1/accounts/{accountId}/salesforce-settings
Security  bearerAuth
Update Salesforce account settings
Turn person creation, conversation logging, delivery marks or closed-won Opportunities (in ad results, to ad platforms) on or off for a connected Salesforce org, or choose whether new people become Leads or Contacts. Send at least one field; omitted fields keep their value. Settings survive reconnecting the same org.
Source  zernio-python/openapi.yaml:74940
path accountId  string
body  application/json {syncContacts?: boolean, logMessages?: boolean, createAs?: string enum=["lead", "contact"], logDeliveryStatus?: boolean, useOpportunitiesInResults?: boolean, reportOpportunitiesToAds?: boolean}
200  application/json {message?: string, account?: SalesforceSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getStripeSettings

```text
GET /v1/accounts/{accountId}/stripe-settings
Security  bearerAuth
Get Stripe account settings
Read a connected Stripe account and whether its sales go to the ad platforms.
Source  zernio-python/openapi.yaml:75556
path accountId  string
200  application/json {account?: StripeSettings}  Stripe settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateStripeSettings

```text
PATCH /v1/accounts/{accountId}/stripe-settings
Security  bearerAuth
Update Stripe account settings
Turn sending Stripe sales to the ad platforms on or off for a connected Stripe account. Sales are always stored and counted in campaign results; this only decides whether they are also forwarded.
Source  zernio-python/openapi.yaml:75589
path accountId  string
body  application/json {forwardSales: boolean}
200  application/json {message?: string, account?: StripeSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getStoreSettings

```text
GET /v1/accounts/{accountId}/store-settings
Security  bearerAuth
Get Shopify or WooCommerce store settings
Read whether a connected Shopify store's or WordPress (WooCommerce) site's orders go to the ad platforms.
Source  zernio-python/openapi.yaml:75643
path accountId  string
200  application/json {account?: StoreSettings}  Store settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateStoreSettings

```text
PATCH /v1/accounts/{accountId}/store-settings
Security  bearerAuth
Update Shopify or WooCommerce store settings
Turn sending a store's paid orders to the ad platforms on or off. Orders are always stored and counted in campaign results; this only decides whether they are also forwarded. Meta and TikTok get them only from a forwarding rule whose sources list the store (`shopify` or `woocommerce`).
Source  zernio-python/openapi.yaml:75676
path accountId  string
body  application/json {forwardOrders: boolean}
200  application/json {message?: string, account?: StoreSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPaddleSettings

```text
GET /v1/accounts/{accountId}/paddle-settings
Security  bearerAuth
Get Paddle sales settings
Read whether a connected Paddle account's sales go to the ad platforms, and since when.
Source  zernio-python/openapi.yaml:75731
path accountId  string
200  application/json {account?: SalesSettings}  Sales settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updatePaddleSettings

```text
PATCH /v1/accounts/{accountId}/paddle-settings
Security  bearerAuth
Update Paddle sales settings
Turn sending a Paddle account's sales to the ad platforms on or off. Sales are always stored and counted in campaign results; this only decides whether they are also forwarded.
Source  zernio-python/openapi.yaml:75764
path accountId  string
body  application/json {forwardSales: boolean}
200  application/json {message?: string, account?: SalesSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhopSettings

```text
GET /v1/accounts/{accountId}/whop-settings
Security  bearerAuth
Get Whop sales settings
Read whether a connected Whop account's sales go to the ad platforms, and since when. The account is the Whop connection (platform `whopads`).
Source  zernio-python/openapi.yaml:75819
path accountId  string
200  application/json {account?: SalesSettings}  Sales settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhopSettings

```text
PATCH /v1/accounts/{accountId}/whop-settings
Security  bearerAuth
Update Whop sales settings
Turn sending a Whop account's sales to the ad platforms on or off. Sales are always stored and counted in campaign results; this only decides whether they are also forwarded.
Source  zernio-python/openapi.yaml:75852
path accountId  string
body  application/json {forwardSales: boolean}
200  application/json {message?: string, account?: SalesSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getChargebeeSettings

```text
GET /v1/accounts/{accountId}/chargebee-settings
Security  bearerAuth
Get Chargebee sales settings
Read whether a connected Chargebee account's sales go to the ad platforms, and since when.
Source  zernio-python/openapi.yaml:75907
path accountId  string
200  application/json {account?: SalesSettings}  Sales settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateChargebeeSettings

```text
PATCH /v1/accounts/{accountId}/chargebee-settings
Security  bearerAuth
Update Chargebee sales settings
Turn sending a Chargebee account's sales to the ad platforms on or off. Sales are always stored and counted in campaign results; this only decides whether they are also forwarded.
Source  zernio-python/openapi.yaml:75940
path accountId  string
body  application/json {forwardSales: boolean}
200  application/json {message?: string, account?: SalesSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSlackSettings

```text
GET /v1/accounts/{accountId}/slack-settings
Security  bearerAuth
Get Slack account settings
Returns the connected Slack channel details and the default message identity (name and avatar shown as the author on every post, with Slack's APP badge). The identity applies to messages only; the app's own Slack profile is global and cannot be changed per workspace.
Source  zernio-python/openapi.yaml:75995
path accountId  string
200  application/json {account?: {_id?: string, platform?: string, displayName?: ['string', 'null'], channelId?: ['string', 'null'], channelName?: ['string', 'null'], channelType?: ['string', 'null'], teamId?: ['string', 'null'], teamName?: ['string', 'null'], defaultUsername?: ['string', 'null'], defaultIconUrl?: ['string', 'null']}}  Slack account settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateSlackSettings

```text
PATCH /v1/accounts/{accountId}/slack-settings
Security  bearerAuth
Update Slack account settings
Set or clear the default message identity for this channel. Empty string clears a field; per-post platformSpecificData.username/iconUrl still override these defaults.
Source  zernio-python/openapi.yaml:76034
path accountId  string
body  application/json {defaultUsername?: string maxLength=80, defaultIconUrl?: string, applyToWorkspace?: boolean default=false}
200    Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBlueskySettings

```text
GET /v1/accounts/{accountId}/bluesky-settings
Security  bearerAuth
Get Bluesky account settings
Returns the account's default post languages (defaultLangs), applied at publish time whenever a post's platformSpecificData.langs is absent. Null when no default is set.
Source  zernio-python/openapi.yaml:76068
path accountId  string
200  application/json {defaultLangs?: array of string}  Bluesky account settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBlueskySettings

```text
PATCH /v1/accounts/{accountId}/bluesky-settings
Security  bearerAuth
Update Bluesky account settings
Set or clear the account's default post languages. 1-3 BCP-47 codes (e.g. "pt", "en-US"), the same validation as per-post langs; explicit null clears the default. Per-post platformSpecificData.langs always overrides this default. Applies to posts published after the change; already-published posts cannot be retagged (Bluesky has no post edit).
Source  zernio-python/openapi.yaml:76098
path accountId  string
body  application/json {defaultLangs: array of string minItems=1 maxItems=3}
200    Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Read the contract before choosing a route](00-overview.md)

Next · [Version 1 · Comments](02-comments.md)
