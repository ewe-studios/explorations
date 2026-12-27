# Version 1 · Ad Accounts

The Ad Accounts group contains 108 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Accounts operation"]
```


```mermaid
flowchart TD
    N0_0["createZernioManagedAdAccount"] --> N0_1["Success 201, 202"]
    N1_0["Other responses for createZernioManagedAdAccount"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createZernioManagedAdAccount

```text
POST /v1/connect/{platform}/zernio-managed
Security  bearerAuth
Open an ad account by Zernio
"Create an ad account with Zernio": opens a Meta or Google ad account that Zernio owns and pays for, in the profile, funded from your USD balance. Every call opens another account: send an `Idempotency-Key` to retry one safely.
Source  zernio-python/openapi.yaml:60119
path platform  string enum=["metaads", "googleads"]
header Idempotency-Key?  string maxLength=255
body  application/json {profileId?: string, timeZone?: string maxLength=64, currency?: string enum=["USD", "EUR", "GBP"] default="USD", enrollmentId?: string, website?: string maxLength=300 format="uri", customerLegalName?: string maxLength=200, name?: string maxLength=100, endAdvertiserId?: string, dsaPayor?: string maxLength=200, alertEmail?: string format="email"}
201  application/json OpenedManagedAdAccount  The account is open
202  application/json OpenedManagedAdAccount  The account was requested and opens on its own
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key or a connect token.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The workspace pays per seat (`usage_billing_required`, with `details.pricing`), the profile has no workspace or billing yet, or the same Idempotency-Key is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Code `platform_disabled`: ad accounts by Zernio are not available on this network yet.
```

## getManagedAdAccountPage

```text
GET /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/page
Security  bearerAuth
Get the Page step of a Meta ad account by Zernio
The Facebook Page step of a Meta ad account by Zernio: where it stands (`pageConnection`), the Pages connected in the profile it may run as (`candidates`), and the one Zernio would pick (`suggestedPageId`).
Source  zernio-python/openapi.yaml:60216
path platform  string enum=["metaads"]
path managedAdAccountId  string
200  application/json {pageConnection: ManagedPageConnection, candidates: array of {pageId: string, name: ['string', 'null'], accountId: string}, suggestedPageId: ['string', 'null']}  The Page step
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectManagedAdAccountPage

```text
POST /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/page
Security  bearerAuth
Connect a Page to a Meta ad account by Zernio
Shares your Facebook Page with Zernio's business portfolio through your own Facebook connection, so the account's ads can run as it.
Source  zernio-python/openapi.yaml:60273
path platform  string enum=["metaads"]
path managedAdAccountId  string
body?  application/json {pageId?: string}
200  application/json {pageConnection: ManagedPageConnection}  The Page step
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account is still opening or no longer delivers, or another Page is set or was asked for.
422    Code `linked_account_required`: the Page is not connected on the account's profile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkManagedAdAccountPage

```text
POST /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/page/check
Security  bearerAuth
Re-check the Page step now
Runs a pending Page share again now, after a Facebook reconnect or an approval in Business Settings, instead of waiting for the 15-minute re-check.
Source  zernio-python/openapi.yaml:60348
path platform  string enum=["metaads"]
path managedAdAccountId  string
200  application/json {pageConnection: ManagedPageConnection}  The Page step
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429    Code `rate_limited`: checked a moment ago.
```

## createManagedAdAccountPagePortfolio

```text
POST /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/page/portfolio
Security  bearerAuth
Create a business portfolio for the Page
For a Page outside any business portfolio (`nextAction.type: create_business_portfolio`): Zernio creates a portfolio with your own Facebook connection, named after the Page unless `name` says otherwise, adds the Page to it and shares it. Meta keeps the portfolio permanently, so send `consent: true` only after the person agreed to `nextAction.consent`.
Source  zernio-python/openapi.yaml:60408
path platform  string enum=["metaads"]
path managedAdAccountId  string
body  application/json {consent: boolean, name?: string maxLength=100}
200  application/json {pageConnection: ManagedPageConnection}  The Page step
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: no portfolio is needed, Facebook must be reconnected, or you lack full control of the Page.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getManagedMerchantCenter

```text
GET /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/merchant-center
Security  bearerAuth
Get the Merchant Center of a Google ad account by Zernio
The Merchant Center Zernio set up for a Google ad account by Zernio: what is left to do (verify the website) and where its products come from. `merchantCenter` is null until it is started.
Source  zernio-python/openapi.yaml:60474
path platform  string enum=["googleads"]
path managedAdAccountId  string
200  application/json {merchantCenter: anyOf(ManagedMerchantCenter, null)}  The Merchant Center
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## startManagedMerchantCenter

```text
POST /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/merchant-center
Security  bearerAuth
Set up Merchant Center for a Google ad account by Zernio
Opens the account's Merchant Center under Zernio's, fed by a connected Shopify or WooCommerce store (Zernio serves its feed) or by a product feed URL, and answers the meta tag and the DNS record that prove the website is yours.
Source  zernio-python/openapi.yaml:60525
path platform  string enum=["googleads"]
path managedAdAccountId  string
body  application/json {websiteUrl: string format="uri", storeAccountId?: string, feedUrl?: string format="uri", contentLanguage?: string default="en", targetCountries: array of string minItems=1 maxItems=20}
200  application/json {merchantCenter: ManagedMerchantCenter}  The Merchant Center
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account is not open, or the website is taken.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## checkManagedMerchantCenter

```text
POST /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/merchant-center/check
Security  bearerAuth
Check the Merchant Center website now
Checks the website now, after you added the meta tag or the DNS record, and finishes the Merchant Center setup as far as it can: verify, claim, product source, link to the ad account. `lastError` says what stopped it.
Source  zernio-python/openapi.yaml:60607
path platform  string enum=["googleads"]
path managedAdAccountId  string
200  application/json {merchantCenter: ManagedMerchantCenter}  The Merchant Center
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## connectManagedAdAccountConversions

```text
POST /v1/connect/{platform}/zernio-managed/{managedAdAccountId}/conversions
Security  bearerAuth
Connect conversion tracking to an ad account by Zernio
Sends the profile's tracked sales and leads to this ad account by Zernio too, now, and answers where its conversions stand after. Zernio already tries this when the account opens; call it after adding the tracking tag, or to retry.
Source  zernio-python/openapi.yaml:60657
path platform  string enum=["metaads", "googleads"]
path managedAdAccountId  string
200  application/json {conversions: ManagedConversions}  Where the account's conversions stand
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account is not open yet.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdComments

```text
GET /v1/ads/{adId}/comments
Security  bearerAuth
List comments on an ad
Lists the comments on an ad's post, including dark posts that never ran organically, so you can moderate ad engagement.
Source  zernio-python/openapi.yaml:114778
path adId  string
query placement?  string enum=["facebook", "instagram"]
query limit?  integer default=25 minimum=1 maximum=100
query since?  string
query until?  string
query cursor?  string
200  application/json {status: string enum=["success"], comments: array of object, pagination: {hasMore?: boolean, cursor?: string}, meta: {platform: string enum=["facebook", "instagram", "tiktok", "linkedin"], postUrn?: string, linkedinAccountId?: string, placement?: string enum=["facebook", "instagram"], adId: ['string', 'null'], platformAdId?: string, effectiveStoryId?: string, tiktokItemId?: ['string', 'null'], since?: string format="date", until?: string format="date", facebookAccountId?: ['string', 'null'], instagramUserId?: string, instagramPermalink?: string, instagramAccountId?: string, accountId: ['string', 'null'], lastUpdated: string format="date-time"}}  Comments on the ad.
400    Invalid ad ID format, or the ad's creative format does not expose a commentable
underlying post (code ad_not_commentable).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing),
or ad platform is not Meta, TikTok or LinkedIn (code feature_not_available), or no connected
LinkedIn account can read the post a LinkedIn ad promotes (code ad_not_commentable).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
422    Ads account token unavailable, or (for Instagram-placed ads) no connected
Instagram account on the profile can read the ad's media (code ads_connection_required),
or (for LinkedIn ads) no connected LinkedIn account stands behind the ads connection (code linked_account_required).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replyToAdComment

```text
POST /v1/ads/{adId}/comments/{commentId}/reply
Security  bearerAuth
Reply to an ad comment
Reply to a first-level TikTok ad comment. Replies to replies are rejected. The response commentId identifies the new reply.
Source  zernio-python/openapi.yaml:114995
path adId  string
path commentId  string
query since?  string
query until?  string
body  application/json {text: string minLength=1}
200  application/json {status: string enum=["success"], commentId: string}  Comment action completed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access or supported identity is unavailable (feature_not_available), or TikTok denies ad-detail access or comment-management permission (insufficient_permissions). Grant permission and reconnect the TikTok Ads account before retrying.
404    Ad is inaccessible or unavailable on TikTok for identity resolution (ad_not_found), or the comment was not found on this ad in the selected date window (resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    TikTok Ads connection is unavailable.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Moderation on this route supports TikTok. Use the inbox comment routes for Meta.
502    TikTok rejected the request or was unavailable. Inspect platformError for its code and message.
```

## hideAdComment

```text
POST /v1/ads/{adId}/comments/{commentId}/hide
Security  bearerAuth
Hide or unhide an ad comment
Hide or restore a TikTok ad comment. Send hidden=true to hide it or hidden=false to make it public again.
Source  zernio-python/openapi.yaml:115101
path adId  string
path commentId  string
query since?  string
query until?  string
body  application/json {hidden: boolean}
200  application/json {status: string enum=["success"], commentId: string, hidden?: boolean}  Comment action completed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access or the required TikTok comment capability is unavailable.
404    Ad is inaccessible or the comment was not found on this ad in the selected date window.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    TikTok Ads connection is unavailable.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Moderation on this route supports TikTok. Use the inbox comment routes for Meta.
502    TikTok rejected the request or was unavailable. Inspect platformError for its code and message.
```

## deleteAdComment

```text
DELETE /v1/ads/{adId}/comments/{commentId}
Security  bearerAuth
Delete an ad comment
Delete your own TikTok ad comment or reply. TikTok must return can_delete=true for the comment. Other users' comments can be hidden instead.
Source  zernio-python/openapi.yaml:115195
path adId  string
path commentId  string
query since?  string
query until?  string
200  application/json {status: string enum=["success"], commentId: string}  Comment action completed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access, own-comment deletion or supported identity is unavailable (feature_not_available), or TikTok denies ad-detail access (insufficient_permissions).
404    Ad is inaccessible or unavailable on TikTok for identity resolution (ad_not_found), or the comment was not found on this ad in the selected date window (resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    TikTok Ads connection is unavailable.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Moderation on this route supports TikTok. Use the inbox comment routes for Meta.
502    TikTok rejected the request or was unavailable. Inspect platformError for its code and message.
```

## listAdsBusinessCenters

```text
GET /v1/ads/business-centers
Security  bearerAuth
List TikTok Business Centers
Returns the TikTok Business Centers (BCs) the connected `tiktokads` account can read.
Each BC reports its advertiser count so callers can build agency-style pickers
without re-walking `/v1/ads/accounts` per BC.
Source  zernio-python/openapi.yaml:115285
query accountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {businessCenters?: array of BusinessCenter}  Business centers
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    TikTok Ads not connected
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdsActivityLog

```text
GET /v1/ads/activity
Security  bearerAuth
Ad account change / audit log
Shows who changed what in an ad account and when, as an audit log of edits to campaigns, ad sets and ads.
Source  zernio-python/openapi.yaml:115433
query accountId  string
query adAccountId  string
query since?  string format="date"
query until?  string format="date"
query objectId?  string
query limit?  integer default=50 minimum=1 maximum=200
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Activity rows (raw Meta shape; Google changes mapped onto it)
400    Invalid input, a Google since older than 30 days, or the platform rejected the query
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram) and Google
```

## listAdStudies

```text
GET /v1/ads/studies
Security  bearerAuth
A/B tests and lift studies
Lists the A/B tests and lift studies on a Meta ad account, with their timing and test groups.
Source  zernio-python/openapi.yaml:115696
query accountId  string
query adAccountId  string
query fields?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Ad studies (raw Meta shape)
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## listAdsInstagramAccounts

```text
GET /v1/ads/instagram-accounts
Security  bearerAuth
List Instagram ad identities
Lists the Instagram accounts a Meta ad connection can run ads as, so you can pick the identity for a new ad.
Source  zernio-python/openapi.yaml:116093
query accountId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {accounts: array of allOf(MetaInstagramIdentityRef, {isPageBacked: boolean, source: string enum=["ad_account", "page_backed", "business", "business_partner", "promote_pages"]}), pages: array of {pageId: string, name: string, instagramBusinessAccount?: MetaInstagramIdentityRef, connectedInstagramAccount?: MetaInstagramIdentityRef}, resolved: {pageId: ['string', 'null'], igUserId: ['string', 'null'], source: ['string', 'null'] enum=["ad_account", "page_backed", "business", "business_partner", "promote_pages", null]}}  Instagram identities and Page linkage.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The account or Meta asset is not accessible.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta Ads and Facebook accounts.
```

## listAdsInstagramPosts

```text
GET /v1/ads/instagram-posts
Security  bearerAuth
List Instagram posts to boost
Lists posts from the Instagram account a Meta ad connection can reach, so you can boost one as an ad.
Source  zernio-python/openapi.yaml:116166
query accountId  string
query adAccountId?  string
query igUserId?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {igUserId: string, username: string, posts: array of {id: string, caption?: string, mediaType: string, mediaUrl?: string, thumbnailUrl?: string, permalink?: string, timestamp: string}, paging: {after: ['string', 'null']}}  Instagram posts available to boost.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The connection predates Instagram access (code reconnect_required) and must be reconnected, or the Meta asset is not accessible.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    The Facebook Page has no linked Instagram professional account (code instagram_business_account_unresolved), or the connection has no Page selected and no adAccountId was passed (code linked_account_required).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta Ads, Facebook and Instagram accounts.
```

## listAdvertisableApplications

```text
GET /v1/ads/advertisable-applications
Security  bearerAuth
List advertisable apps
Lists the mobile apps a Meta ad account can promote, with their platforms and store links, for app install campaigns.
Source  zernio-python/openapi.yaml:116245
query accountId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {applications: array of {id: string, name: string, supportedPlatforms: array of string, storeUrls: object}}  Applications available for promotion.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The account or Meta asset is not accessible.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta Ads and Facebook accounts.
```

## getIosFourteenCampaignLimits

```text
GET /v1/ads/ios-fourteen-campaign-limits
Security  bearerAuth
Get iOS 14 campaign limits
Shows Meta's iOS 14 campaign limits for an app on an ad account (it does not confirm the app is set up for iOS promotion).
Source  zernio-python/openapi.yaml:116303
query accountId  string
query adAccountId  string
query applicationId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {limits: {campaignGroupLimit?: ['number', 'null'], campaignLimit?: ['number', 'null'], campaignGroupLimitsDetails?: array of any}}  Application campaign limits.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The account or Meta asset is not accessible.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta Ads and Facebook accounts.
```

## listMetaBusinesses

```text
GET /v1/ads/businesses
Security  bearerAuth
Businesses list
Lists the Meta business portfolios the connected user belongs to, with their verification status.
Source  zernio-python/openapi.yaml:116351
query accountId  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {data?: array of object, paging?: {after?: ['string', 'null']}}  Businesses (raw Meta shape)
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## listMetaBusinessUsers

```text
GET /v1/ads/businesses/users
Security  bearerAuth
Business users
Lists the people and system users of a Meta business portfolio, with the ids you need to assign them to Pages or ad accounts.
Source  zernio-python/openapi.yaml:116396
query accountId  string
query businessId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {businessId?: string, users?: array of MetaBusinessUser, systemUsers?: array of MetaBusinessUser}  Business users
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token lacks business_management or business admin access.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
```

## listPageUsers

```text
GET /v1/ads/page-users
Security  bearerAuth
Page users of a business
Lists the people in a business portfolio who are assigned to a Facebook Page it owns or was shared as a partner.
Source  zernio-python/openapi.yaml:116439
query accountId  string
query pageId  string
query businessId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {pageId?: string, businessId?: string, users?: array of MetaAssignedUser}  Assigned users
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token lacks business_management or business admin access.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
```

## assignPageUser

```text
POST /v1/ads/page-users
Security  bearerAuth
Assign a user to a Page
Gives a person in your business portfolio tasks on a Facebook Page, such as advertising, so they can run ads for it.
Source  zernio-python/openapi.yaml:116478
body  application/json {stage?: boolean, accountId: string, pageId: string, businessId: string, userId: string, tasks: array of string enum=["MANAGE", "CREATE_CONTENT", "MODERATE", "MESSAGING", "ADVERTISE", "ANALYZE"] minItems=1}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404    Account not found, or Meta could not load the user or Page.
201  application/json {pageId?: string, businessId?: string, user?: {id?: string, tasks?: array of string}}  User assigned
400    Invalid input, or Meta rejected the request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token lacks business_management or business admin access.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## removePageUser

```text
DELETE /v1/ads/page-users
Security  bearerAuth
Remove a user from a Page
Removes a person's access to a Facebook Page assigned through your business portfolio.
Source  zernio-python/openapi.yaml:116541
query stage?  boolean
query accountId  string
query pageId  string
query userId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404    Account not found, or Meta could not load the user or Page.
200  application/json {pageId?: string, userId?: string, removed?: boolean}  User removed
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
400    Invalid input, or Meta rejected the request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token lacks business_management or business admin access.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
```

## listAdLabels

```text
GET /v1/ads/labels
Security  bearerAuth
List ad labels
Lists the labels used to organise campaigns and ads in an ad account.
Source  zernio-python/openapi.yaml:116579
query accountId  string
query adAccountId?  string
query customerId?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of anyOf(GoogleAdLabel, {id: string, name: string, created_time?: string, updated_time?: string}), paging?: {after?: ['string', 'null']}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Ad labels
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta and Google Ads accounts
```

## createAdLabel

```text
POST /v1/ads/labels
Security  bearerAuth
Create a Google Ads label
Creates a Google Ads label you can then attach to campaigns, ad groups, ads and keywords to organize and filter them.
Source  zernio-python/openapi.yaml:116637
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name: string minLength=1 maxLength=80, backgroundColor?: string, description?: string maxLength=200}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json {customerId?: string, id?: string, resourceName?: string}  Label created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## updateAdLabel

```text
PATCH /v1/ads/labels/{labelId}
Security  bearerAuth
Update a Google Ads label
Changes a Google Ads label's name, color or description.
Source  zernio-python/openapi.yaml:116690
path labelId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name?: string minLength=1 maxLength=80, backgroundColor?: string, description?: string maxLength=200}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, label?: GoogleAdLabel}  Label updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Label not found on this customer, or account unavailable
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## removeAdLabel

```text
DELETE /v1/ads/labels/{labelId}
Security  bearerAuth
Remove a Google Ads label
Deletes a Google Ads label and removes it from everything it was attached to.
Source  zernio-python/openapi.yaml:116741
query stage?  boolean
path labelId  string
query accountId  string
query adAccountId?  string
query customerId?  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, labelId?: string, removed?: boolean}  Label removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Label not found on this customer, or account unavailable
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## attachAdLabel

```text
POST /v1/ads/labels/{labelId}/assignments
Security  bearerAuth
Attach a Google Ads label
Attaches a Google Ads label to campaigns, ad groups, ads and keywords in one call, skipping any that already have it.
Source  zernio-python/openapi.yaml:116782
path labelId  string
body  application/json GoogleAdLabelAssignments
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, labelId?: string, attached?: integer, unchanged?: integer}  Label attached
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Label not found on this customer, or account unavailable
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## detachAdLabel

```text
DELETE /v1/ads/labels/{labelId}/assignments
Security  bearerAuth
Detach a Google Ads label
Removes a Google Ads label from the campaigns, ad groups, ads or keywords you name, skipping any that do not have it.
Source  zernio-python/openapi.yaml:116832
query stage?  boolean
path labelId  string
query accountId  string
query adAccountId?  string
query customerId?  string
query campaignIds?  array of string minItems=1 maxItems=1000
query adSetIds?  array of string minItems=1 maxItems=1000
query adIds?  array of string minItems=1 maxItems=1000
query keywordIds?  array of string minItems=1 maxItems=1000
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, labelId?: string, detached?: integer, unchanged?: integer}  Label detached
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Label not found on this customer, or account unavailable
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## listHighDemandPeriods

```text
GET /v1/ads/high-demand-periods
Security  bearerAuth
List high-demand periods
Lists the scheduled budget increases set on a Meta campaign or ad set.
Source  zernio-python/openapi.yaml:116878
query accountId  string
query campaignId?  string
query adSetId?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {objectId?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Budget schedules (raw Meta shape)
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## createHighDemandPeriod

```text
POST /v1/ads/high-demand-periods
Security  bearerAuth
Schedule a budget increase
Schedules a temporary budget increase on a Meta campaign or ad set for a busy period, like Black Friday or a launch.
Source  zernio-python/openapi.yaml:116924
body  application/json {stage?: boolean, accountId: string, campaignId?: string, adSetId?: string, budgetValue: number, budgetValueType: string enum=["ABSOLUTE", "MULTIPLIER"], timeStart: integer, timeEnd: integer, recurrenceType?: string enum=["ONE_TIME", "WEEKLY", "MONTHLY"], currency?: string}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {objectId?: string, id?: string}  Budget schedule created
400    Invalid input, or Meta rejected the schedule
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## listValueRuleSets

```text
GET /v1/ads/value-rule-sets
Security  bearerAuth
List value rule sets
Lists a Meta ad account's value rule sets, which raise or lower bids for audience segments you value differently.
Source  zernio-python/openapi.yaml:117393
query accountId  string
query adAccountId  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of ValueRuleSet, paging?: {after?: ['string', 'null']}}  Value rule sets
400    Invalid input, or Meta rejected the query. Meta answers a bad rule-set id with GraphMethodException code 100 / subcode 33, which is indistinguishable between not-found, no-permission, and account-not-enabled.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## createValueRuleSet

```text
POST /v1/ads/value-rule-sets
Security  bearerAuth
Create a value rule set
Creates a Meta value rule set that raises or lowers bids for chosen audience segments, ready to attach to ad sets.
Source  zernio-python/openapi.yaml:117452
body  application/json {stage?: boolean, accountId: string, adAccountId: string, name: string minLength=1 maxLength=255, rules: array of ValueRule minItems=1 maxItems=10}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {adAccountId?: string, valueRuleSetId?: ['string', 'null']}  Value rule set created
400    Invalid input, or Meta rejected the create (per-account rule-set cap, ineligible criteria, or an account that is not enabled for value rules)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## getValueRuleSet

```text
GET /v1/ads/value-rule-sets/{valueRuleSetId}
Security  bearerAuth
Read a value rule set
Shows one Meta value rule set with all its rules and criteria, the first step before editing it.
Source  zernio-python/openapi.yaml:117539
path valueRuleSetId  string
query accountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {valueRuleSet?: ValueRuleSet}  Value rule set
400    Invalid input, or Meta rejected the read. A bad id comes back as GraphMethodException code 100 / subcode 33, which cannot be told apart from a permission problem.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## updateValueRuleSet

```text
PUT /v1/ads/value-rule-sets/{valueRuleSetId}
Security  bearerAuth
Replace a value rule set
Replaces a Meta value rule set with the rules you send, so any rule left out is deleted.
Source  zernio-python/openapi.yaml:117579
path valueRuleSetId  string
body  application/json {stage?: boolean, accountId: string, name: string minLength=1 maxLength=255, rules: array of ValueRule minItems=1 maxItems=10}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {valueRuleSetId?: string, name?: string, rules?: array of ValueRule, message?: string}  Value rule set replaced
400    Invalid input, or Meta rejected the update
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## deleteValueRuleSet

```text
DELETE /v1/ads/value-rule-sets/{valueRuleSetId}
Security  bearerAuth
Delete a value rule set
Deletes a Meta value rule set (detach it from ad sets first, since they are not changed here).
Source  zernio-python/openapi.yaml:117650
query stage?  boolean
path valueRuleSetId  string
query accountId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {valueRuleSetId?: string, message?: string}  Value rule set deleted
400    Invalid input, or Meta rejected the delete. A bad id comes back as GraphMethodException code 100 / subcode 33, which reads like a permission error rather than a 404.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## listAdNegativeKeywordLists

```text
GET /v1/ads/accounts/negative-keyword-lists
Security  bearerAuth
List negative keyword lists
Lists the shared negative keyword lists in a Google Ads account, which you can apply to many campaigns at once.
Source  zernio-python/openapi.yaml:117691
query accountId  string
query adAccountId?  string
query customerId?  string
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

## createAdNegativeKeywordList

```text
POST /v1/ads/accounts/negative-keyword-lists
Security  bearerAuth
Create a negative keyword list
Creates a shared Google Ads negative keyword list, optionally with starting keywords; it is not attached to any campaign yet.
Source  zernio-python/openapi.yaml:117827
header Idempotency-Key?  string maxLength=255
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], name: string minLength=1 maxLength=255, keywords?: array of KeywordEntry maxItems=5000}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json {id?: string, resourceName?: string, created?: integer, customerId?: string}  Successful response.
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

## getAdNegativeKeywordList

```text
GET /v1/ads/accounts/negative-keyword-lists/{listId}
Security  bearerAuth
Get a negative keyword list
Shows one shared Google Ads negative keyword list with all of its keywords.
Source  zernio-python/openapi.yaml:117980
path listId  string
query accountId  string
query adAccountId?  string
query customerId?  string
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"]
200  application/json {list?: allOf(AdNegativeKeywordList, {keywords?: array of AdNegativeKeywordListKeyword}), customerId?: string, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Successful response.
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

## updateAdNegativeKeywordList

```text
PUT /v1/ads/accounts/negative-keyword-lists/{listId}
Security  bearerAuth
Rename a negative keyword list
Renames a shared Google Ads negative keyword list without changing its keywords or the campaigns using it.
Source  zernio-python/openapi.yaml:118135
header Idempotency-Key?  string maxLength=255
path listId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], name: string minLength=1 maxLength=255}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {updated?: boolean, customerId?: string}  Successful response.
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

## deleteAdNegativeKeywordList

```text
DELETE /v1/ads/accounts/negative-keyword-lists/{listId}
Security  bearerAuth
Delete a negative keyword list
Deletes a shared Google Ads negative keyword list; detach it from every campaign first.
Source  zernio-python/openapi.yaml:118274
query stage?  boolean
header Idempotency-Key?  string maxLength=255
path listId  string
query accountId  string
query adAccountId?  string
query customerId?  string
query platform?  string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"]
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {removed?: boolean, customerId?: string}  Successful response.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409    Ambiguous campaign or account selection. Use a profile-scoped key. A list still attached to a campaign may also be rejected by Google. The account may also be inactive or need reconnection (code ads_connection_required). Reconnect it and read GET /v1/accounts for its current ID before retrying.
422    Google Ads connection is missing or unavailable.
429    Google Ads operations budget or platform quota exhausted.
501    Available only on Google Ads.
```

## replaceAdNegativeKeywordListKeywords

```text
PUT /v1/ads/accounts/negative-keyword-lists/{listId}/keywords
Security  bearerAuth
Replace negative list keywords
Replaces all keywords in a shared Google Ads negative keyword list (or clears it), affecting every campaign that uses the list.
Source  zernio-python/openapi.yaml:118407
header Idempotency-Key?  string maxLength=255
path listId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], keywords: array of KeywordEntry maxItems=5000}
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

## editAdNegativeKeywordListKeywords

```text
PATCH /v1/ads/accounts/negative-keyword-lists/{listId}/keywords
Security  bearerAuth
Add or remove negative list keywords
Adds and removes single keywords in a shared Google Ads negative keyword list without resending the full set, affecting every campaign that uses the list.
Source  zernio-python/openapi.yaml:118562
header Idempotency-Key?  string maxLength=255
path listId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, platform?: string enum=["facebook", "instagram", "tiktok", "linkedin", "pinterest", "google", "twitter", "openai", "reddit"], add?: array of KeywordEntry maxItems=5000, remove?: array of KeywordEntry maxItems=5000}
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

## listAccountCallouts

```text
GET /v1/ads/accounts/callouts
Security  bearerAuth
List account callouts
Lists the callouts attached at account level in Google Ads, which can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:119116
query accountId  string
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {customerId?: string, callouts?: array of {assetId?: string, status?: string, text?: string}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## addAccountCallouts

```text
POST /v1/ads/accounts/callouts
Security  bearerAuth
Add account callouts
Creates callouts and attaches them at account level in Google Ads so they can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:119214
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, callouts: array of string minLength=1 maxLength=25 minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {customerId?: string, callouts?: array of {assetId?: string, text?: string}}  Assets created and attached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## updateAccountCallouts

```text
PUT /v1/ads/accounts/callouts
Security  bearerAuth
Update account callouts
Edits existing Google Ads callouts in place; the change applies everywhere that callout is used.
Source  zernio-python/openapi.yaml:119323
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, updates: array of {assetResourceName: string, calloutAsset?: {calloutText: string minLength=1 maxLength=25}} minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {updated?: integer, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## removeAccountCallout

```text
DELETE /v1/ads/accounts/callouts
Security  bearerAuth
Remove account callout
Detaches a callout from the Google Ads account level, leaving it on any campaigns or ad groups that still use it.
Source  zernio-python/openapi.yaml:119443
query stage?  boolean
query accountId  string
query adAccountId?  string
query customerId?  string
query assetId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {removed?: boolean, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## listAccountSitelinks

```text
GET /v1/ads/accounts/sitelinks
Security  bearerAuth
List account sitelinks
Lists the sitelinks attached at account level in Google Ads, which can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:119516
query accountId  string
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {customerId?: string, sitelinks?: array of {assetId?: string, status?: string, assetResourceName?: string, customerAssetResourceName?: string, text?: string, linkUrl?: string format="uri", description1?: string, description2?: string}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## addAccountSitelinks

```text
POST /v1/ads/accounts/sitelinks
Security  bearerAuth
Add account sitelinks
Creates sitelinks and attaches them at account level in Google Ads so they can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:119625
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, sitelinks: array of GoogleSitelink minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {customerId?: string, sitelinks?: array of {assetId?: string, text?: string minLength=1 maxLength=25, linkUrl?: string format="uri", description1?: string minLength=1 maxLength=35, description2?: string minLength=1 maxLength=35}}  Assets created and attached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## updateAccountSitelinks

```text
PUT /v1/ads/accounts/sitelinks
Security  bearerAuth
Update account sitelinks
Edits existing Google Ads sitelinks in place; the change applies everywhere that sitelink is used.
Source  zernio-python/openapi.yaml:119746
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, updates: array of {assetResourceName: string, sitelinkAsset?: {linkText?: string minLength=1 maxLength=25, description1?: string maxLength=35, description2?: string maxLength=35, linkUrl?: string format="uri"}, finalUrls?: array of string format="uri" minItems=1} minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {updated?: integer, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## removeAccountSitelink

```text
DELETE /v1/ads/accounts/sitelinks
Security  bearerAuth
Remove account sitelink
Detaches a sitelink from the Google Ads account level, leaving it on any campaigns or ad groups that still use it.
Source  zernio-python/openapi.yaml:119884
query stage?  boolean
query accountId  string
query adAccountId?  string
query customerId?  string
query assetId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {removed?: boolean, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## listAccountStructuredSnippets

```text
GET /v1/ads/accounts/structured-snippets
Security  bearerAuth
List account snippets
Lists the structured snippets attached at account level in Google Ads, which can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:119957
query accountId  string
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {customerId?: string, structuredSnippets?: array of {assetId?: string, status?: string, assetResourceName?: string, customerAssetResourceName?: string, header?: string, values?: array of string}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## addAccountStructuredSnippets

```text
POST /v1/ads/accounts/structured-snippets
Security  bearerAuth
Add account snippets
Creates structured snippets and attaches them at account level in Google Ads so they can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:120063
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, structuredSnippets: array of GoogleStructuredSnippet minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {customerId?: string, structuredSnippets?: array of {assetId?: string, header?: string enum=["Amenities", "Brands", "Courses", "Degree programs", "Destinations", "Featured hotels", "Insurance coverage", "Models", "Neighborhoods", "Service catalog", "Shows", "Styles", "Types"], values?: array of string minLength=1 maxLength=25 minItems=3 maxItems=10}}  Assets created and attached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## updateAccountStructuredSnippets

```text
PUT /v1/ads/accounts/structured-snippets
Security  bearerAuth
Update account snippets
Edits existing Google Ads structured snippets in place; the change applies everywhere that snippet is used.
Source  zernio-python/openapi.yaml:120196
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, updates: array of {assetResourceName: string, structuredSnippetAsset?: GoogleStructuredSnippet} minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {updated?: integer, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## removeAccountStructuredSnippet

```text
DELETE /v1/ads/accounts/structured-snippets
Security  bearerAuth
Remove account snippet
Detaches a structured snippet from the Google Ads account level, leaving it on any campaigns or ad groups that still use it.
Source  zernio-python/openapi.yaml:120313
query stage?  boolean
query accountId  string
query adAccountId?  string
query customerId?  string
query assetId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {removed?: boolean, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## listAccountCallAssets

```text
GET /v1/ads/accounts/call-assets
Security  bearerAuth
List account call assets
Lists the call assets (phone numbers) attached at account level in Google Ads, which can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:120386
query accountId  string
query adAccountId?  string
query customerId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {customerId?: string, callAssets?: array of allOf({assetId?: string, status?: string, assetResourceName?: string, customerAssetResourceName?: string}, GoogleListedCallAsset), cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## addAccountCallAssets

```text
POST /v1/ads/accounts/call-assets
Security  bearerAuth
Add account call assets
Creates call assets (phone numbers) and attaches them at account level in Google Ads so they can show on ads across all campaigns.
Source  zernio-python/openapi.yaml:120488
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, callAssets: array of GoogleCallAsset minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {customerId?: string, callAssets?: array of allOf({assetId?: string}, GoogleCallAsset)}  Assets created and attached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## updateAccountCallAssets

```text
PUT /v1/ads/accounts/call-assets
Security  bearerAuth
Update account call assets
Edits existing Google Ads call assets in place; the change applies everywhere that call asset is used.
Source  zernio-python/openapi.yaml:120602
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, updates: array of {assetResourceName: string, callAsset?: GoogleCallAsset} minItems=1 maxItems=20}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {updated?: integer, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## removeAccountCallAsset

```text
DELETE /v1/ads/accounts/call-assets
Security  bearerAuth
Remove account call asset
Detaches a call asset from the Google Ads account level, leaving it on any campaigns or ad groups that still use it.
Source  zernio-python/openapi.yaml:120716
query stage?  boolean
query accountId  string
query adAccountId?  string
query customerId?  string
query assetId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {removed?: boolean, customerId?: string}  Assets returned.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access is required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads operations budget or platform quota exhausted.
501    Only supported on Google Ads.
```

## getAdAccountHierarchy

```text
GET /v1/ads/accounts/hierarchy
Security  bearerAuth
Get manager account hierarchy
Shows the Google Ads manager (MCC) and client account tree for a connection, including pending invitations and link status.
Source  zernio-python/openapi.yaml:120789
query accountId  string
query adAccountId?  string
query customerId?  string
200  application/json {accountId?: string, roots?: array of {customerId?: string, name?: ['string', 'null'], currency?: ['string', 'null'], timeZone?: ['string', 'null'], manager?: boolean, testAccount?: boolean, status?: ['string', 'null'], managerLinks?: array of {managerCustomerId?: string, managerLinkId?: string, status?: string enum=["ACTIVE", "PENDING"]}, clients?: array of GoogleAdsHierarchyClient}, directCustomers?: array of {customerId?: string, manager?: boolean, pendingInvitations?: array of {managerCustomerId?: string, managerLinkId?: string}}, unavailable?: array of {customerId?: string, reason?: string}, truncated?: boolean, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Manager and client hierarchy
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## inviteAdAccountToManager

```text
POST /v1/ads/accounts/manager-links
Security  bearerAuth
Invite a client account to a manager
Invites a Google Ads account to be managed by one of your manager accounts; the link stays pending until the client accepts.
Source  zernio-python/openapi.yaml:120891
body  application/json {stage?: boolean, accountId: string, managerCustomerId: string, clientCustomerId: string, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json GoogleAdsManagerLink  Invitation sent
200  application/json GoogleAdsManagerLink  Validated only (validateOnly true), nothing sent
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## updateAdAccountManagerLink

```text
PATCH /v1/ads/accounts/manager-links
Security  bearerAuth
Accept, decline, cancel or end a manager link
Accepts, declines or cancels a Google Ads manager invitation, or ends an existing manager-client link.
Source  zernio-python/openapi.yaml:120945
body  application/json {stage?: boolean, accountId: string, managerCustomerId: string, clientCustomerId: string, managerLinkId: string, action: string enum=["accept", "decline", "cancel", "unlink"], validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json GoogleAdsManagerLink  Link updated, or validated only when validateOnly is true
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## getAdAccountBilling

```text
GET /v1/ads/accounts/billing
Security  bearerAuth
Get ad account billing
Reads the payments accounts a Google Ads account can be billed to, plus its billing setups and account budgets.
Source  zernio-python/openapi.yaml:120999
query accountId  string
query adAccountId?  string
200  application/json {customerId?: string, paymentsAccounts?: array of {paymentsAccountId?: string, name?: ['string', 'null'], currency?: ['string', 'null'], paymentsProfileId?: ['string', 'null'], payingManagerCustomerId?: ['string', 'null']}, billingSetups?: array of {billingSetupId?: string, status?: string enum=["PENDING", "APPROVED_HELD", "APPROVED", "CANCELLED", "UNKNOWN"], paymentsAccountId?: ['string', 'null'], startDateTime?: ['string', 'null'], endDateTime?: ['string', 'null']}, accountBudgets?: array of {accountBudgetId?: string, status?: string enum=["PENDING", "APPROVED", "CANCELLED", "UNKNOWN"], billingSetupId?: ['string', 'null'], approvedSpendingLimitMicros?: ['string', 'null'], approvedSpendingLimitType?: ['string', 'null'], pendingProposalId?: ['string', 'null']}, pendingBudgetProposals?: array of {accountBudgetProposalId?: string, billingSetupId?: ['string', 'null']}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Billing state of the customer
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## setUpAdAccountBilling

```text
POST /v1/ads/accounts/billing
Security  bearerAuth
Set up ad account billing (monthly invoicing)
Bills a Google Ads account to a monthly invoicing payments account of a manager above it, and proposes its account budget, so the account can serve without anyone opening Google Ads.
Source  zernio-python/openapi.yaml:121081
body  application/json {stage?: boolean, accountId: string, adAccountId: string, paymentsAccountId: string, spendingLimit?: number, budgetName?: string default="Zernio account budget" minLength=1 maxLength=255, purchaseOrderNumber?: string minLength=1 maxLength=64, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json {customerId?: string, paymentsAccountId?: string, paymentsAccountName?: ['string', 'null'], billingSetupId?: string, reusedBillingSetup?: boolean, accountBudgetProposalId?: ['string', 'null'], validateOnly?: boolean, nextSteps?: string}  Billing setup created (or reused) and account budget proposed.
200  application/json {customerId?: string, paymentsAccountId?: string, paymentsAccountName?: ['string', 'null'], billingSetupId?: ['string', 'null'], reusedBillingSetup?: boolean, accountBudgetProposalId?: ['string', 'null'], validateOnly?: boolean}  validateOnly: checks passed, nothing created. billingSetupId is set when an existing setup would be reused.
400    Invalid input, a payments account the customer cannot use (the message lists the available ones), or a Google rejection. A rejected budget after a created setup carries details.billingSetupId: resend the same request to finish.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409    The customer already has billing: a current billing setup with a budget, or one on another payments account. Nothing is changed.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
502    Google did not confirm the billing setup (details.creationStatus=unknown) or the budget proposal. Read GET /v1/ads/accounts/billing before retrying.
```

## listAdAccountUserInvitations

```text
GET /v1/ads/accounts/user-invitations
Security  bearerAuth
List user access invitations
Lists the email invitations to a Google Ads account, with their role and status.
Source  zernio-python/openapi.yaml:121202
query accountId  string
query adAccountId?  string
200  application/json {customerId?: string, invitations?: array of GoogleAdsUserAccessInvitation, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Invitations of the customer
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## inviteAdAccountUser

```text
POST /v1/ads/accounts/user-invitations
Security  bearerAuth
Invite a user to an ad account by email
Emails someone an invitation to a Google Ads account with the access role you choose, for example to hand a client account you created under your manager to its owner.
Source  zernio-python/openapi.yaml:121251
body  application/json {stage?: boolean, accountId: string, adAccountId: string, emailAddress: string format="email", accessRole: GoogleAdsAccessRole, validateOnly?: boolean default=false}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json GoogleAdsUserAccessInvitationResult  Invitation sent, or held for multi-party approval
200  application/json GoogleAdsUserAccessInvitationResult  Validated only (validateOnly true), nothing sent
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## revokeAdAccountUserInvitation

```text
DELETE /v1/ads/accounts/user-invitations
Security  bearerAuth
Revoke a user access invitation
Withdraws an email invitation to a Google Ads account that has not been accepted yet.
Source  zernio-python/openapi.yaml:121315
query stage?  boolean
query accountId  string
query adAccountId  string
query invitationId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, invitationId?: string, revoked?: boolean}  Invitation revoked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## listAdAccountUserInvitationApprovals

```text
GET /v1/ads/accounts/user-invitations/pending-approvals
Security  bearerAuth
List invitations awaiting multi-party approval
Lists the email invitations to a Google Ads account that Google is holding until a second admin approves them.
Source  zernio-python/openapi.yaml:121357
query accountId  string
query adAccountId?  string
200  application/json {customerId?: string, approvals?: array of GoogleAdsUserInvitationApproval, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Invitations awaiting approval on the customer
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## withdrawAdAccountUserInvitationApproval

```text
DELETE /v1/ads/accounts/user-invitations/pending-approvals
Security  bearerAuth
Withdraw an invitation awaiting multi-party approval
Cancels an email invitation that Google is still holding for a second admin's approval, so the same address can be invited again right away.
Source  zernio-python/openapi.yaml:121401
query stage?  boolean
query accountId  string
query adAccountId  string
query multiPartyAuthReviewId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, multiPartyAuthReviewId?: string, status?: string enum=["REVOKED"]}  Approval request withdrawn
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Google Ads operations budget or quota exhausted; retry later.
501    Only available on Google Ads accounts
```

## listAdAccountUsers

```text
GET /v1/ads/accounts/users
Security  bearerAuth
Ad account users
Lists the people in a business portfolio assigned to a Meta ad account, with what each can do.
Source  zernio-python/openapi.yaml:121445
query accountId  string
query adAccountId  string
query businessId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, businessId?: string, users?: array of MetaAssignedUser}  Assigned users
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token lacks business_management or business admin access.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
```

## assignAdAccountUser

```text
POST /v1/ads/accounts/users
Security  bearerAuth
Assign a user to an ad account
Gives a person in your business portfolio access to a Meta ad account, as admin, advertiser, analyst or draft editor.
Source  zernio-python/openapi.yaml:121483
body  application/json {stage?: boolean, accountId: string, adAccountId: string, userId: string, tasks: array of string enum=["MANAGE", "ADVERTISE", "ANALYZE", "DRAFT"] minItems=1}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404    Account not found, or Meta could not load the user or ad account.
201  application/json {adAccountId?: string, user?: {id?: string, tasks?: array of string}}  User assigned
400    Invalid input, or Meta rejected the request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token lacks business_management or business admin access.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
```

## removeAdAccountUser

```text
DELETE /v1/ads/accounts/users
Security  bearerAuth
Remove a user from an ad account
Removes a person's access to a Meta ad account assigned through your business portfolio.
Source  zernio-python/openapi.yaml:121542
query stage?  boolean
query accountId  string
query adAccountId  string
query userId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404    Account not found, or Meta could not load the user or ad account.
200  application/json {adAccountId?: string, userId?: string, removed?: boolean}  User removed
400    Invalid input, or Meta rejected the request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta (facebook/instagram)
```

## getAdAccountFinance

```text
GET /v1/ads/accounts/finance
Security  bearerAuth
Ad account finances
Shows a Meta ad account's balance, total spend, spend cap and funding source.
Source  zernio-python/openapi.yaml:121580
query accountId  string
query adAccountId  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, currency?: string, balance?: number, amountSpent?: number, spendCap?: ['number', 'null'], fundingSource?: {displayString?: string, type?: integer}}  Account finances
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## getAdAccountHealth

```text
GET /v1/ads/accounts/health
Security  bearerAuth
Check an ad account before creating ads
Checks whether a Meta ad account can run ads right now, with a fix link for each problem.
Source  zernio-python/openapi.yaml:121626
query accountId  string
query adAccountId  string
200  application/json {adAccountId?: string, status?: string enum=["ok", "attention", "blocked"], ready?: boolean, blockers?: array of {check: string, code: string, message: string, hint: string, fix?: {label?: string, url?: string}}, checkedAt?: string format="date-time", checks?: array of {id: string enum=["account_status", "payment", "spend_cap", "page", "instagram", "lead_terms", "pixel", "whatsapp", "last_refusal"], status: string enum=["ok", "warning", "error", "missing", "unknown"], title: string, message: string, code?: string, hint?: string, fix?: {label?: string, url?: string}}}  Account checks
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## getAdAccountLiveEntities

```text
GET /v1/ads/accounts/live
Security  bearerAuth
Read an ad account's campaigns and ad sets live
Reads an ad account's campaigns and ad sets straight from Meta, TikTok or Pinterest, so checks like budget limits see current values.
Source  zernio-python/openapi.yaml:121733
query accountId  string
query adAccountId  string
query status?  string
query level?  string enum=["campaign", "adSet"]
query limit?  integer default=200 minimum=1 maximum=500
query after?  string
200  application/json {accountId?: string, adAccountId?: string, platform?: string enum=["facebook", "tiktok", "pinterest"], currency?: string, readAt?: string format="date-time", campaigns?: array of {platformCampaignId?: string, campaignName?: ['string', 'null'], platformCampaignStatus?: ['string', 'null'], configuredStatus?: ['string', 'null'], status?: string, budget?: {amount?: number, type?: string enum=["daily", "lifetime"]}, dailyBudget?: ['number', 'null'], lifetimeBudget?: ['number', 'null'], budgetMode?: ['string', 'null'], budgetRemaining?: ['number', 'null'], spendCap?: ['number', 'null'], bidStrategy?: ['string', 'null'], schedule?: {startDate?: string format="date-time", endDate?: string format="date-time"}}, adSets?: array of {platformAdSetId?: string, adSetName?: ['string', 'null'], platformCampaignId?: ['string', 'null'], platformAdSetStatus?: ['string', 'null'], configuredStatus?: ['string', 'null'], status?: string, budget?: {amount?: number, type?: string enum=["daily", "lifetime"]}, dailyBudget?: ['number', 'null'], lifetimeBudget?: ['number', 'null'], budgetMode?: ['string', 'null'], budgetRemaining?: ['number', 'null'], bidStrategy?: ['string', 'null'], bidAmount?: ['number', 'null'], optimizationGoal?: ['string', 'null'], billingEvent?: ['string', 'null'], promotedObject?: ['object', 'null'], targeting?: ['object', 'null'], schedule?: {startDate?: string format="date-time", endDate?: string format="date-time"}, adSchedule?: oneOf(MetaAdSchedule, null)}, paging?: {campaigns?: {after?: ['string', 'null']}, adSets?: {after?: ['string', 'null']}}}  Live campaigns and ad sets
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Platform rate limit reached; retry later (after the indicated delay on Meta).
501    The platform has no bulk live read (Meta, TikTok and Pinterest today). Use the synced GET /v1/ads/campaigns and GET /v1/ads/ad-sets there.
502    The platform did not return the ad account or its currency (for example a deleted ad account).
```

## createAdAccount

```text
POST /v1/ads/accounts
Security  bearerAuth
Create ad account
Creates a new Meta ad account in the user's own business portfolio, or a Google Ads client account under a manager (MCC) account the connection reaches. Billing must then be set up on the platform.
Source  zernio-python/openapi.yaml:121935
header Idempotency-Key?  string maxLength=255
body  application/json oneOf(CreateMetaAdAccountRequest, CreateGoogleAdAccountRequest)
409    The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying (code ads_connection_required). Also returned when a request with the same Idempotency-Key is still in progress: retry shortly.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
200  application/json {platform: string enum=["google"], managerCustomerId: string, validateOnly: boolean}  Google validateOnly request accepted by Google. Nothing was created.
201  application/json oneOf(CreatedMetaAdAccount, CreatedGoogleAdAccount)  Ad account created. Check connectionUpdated and the billing instructions.
400    Invalid input, a managerCustomerId the connection does not reach, or a Meta or Google rejection. For Meta, details.reason identifies creation_limit, business_verification_required, unsupported_currency, unsupported_timezone or business_unavailable when recognized.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access denied, Meta permission missing (details.reason may be business_management_required, business_admin_required or business_access_required), or Google denied the connection's user permission on managerCustomerId.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    Google Ads rate limit or quota reached before the account was created. Retry later.
501    platform google was sent with an accountId that is not a googleads connection.
502    Creation outcome unknown (details.creationStatus=unknown). Check Ads Manager or the Google Ads manager account before repeating this non-idempotent request. A Google validateOnly request answers 502 without creationStatus when Google did not respond; that is safe to retry.
```

## listAdAccounts

```text
GET /v1/ads/accounts
Security  bearerAuth
List ad accounts
Lists the ad accounts a connection can manage, such as Meta ad accounts, TikTok advertisers or Google Ads customers.
Source  zernio-python/openapi.yaml:122141
query accountId  string
query adAccountId?  string
query limit?  integer minimum=1 maximum=1000
query inScopeOnly?  boolean default=false
query live?  boolean default=false
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
400  BadRequest  Invalid request
200  application/json {accounts?: array of {id?: string, name?: string, currency?: string, businessId?: string, businessName?: string, managerCustomerId?: string, status?: string, accountStatus?: any, approvalStatus?: string, timezone?: string, type?: string, disableReason?: integer, balance?: number, cashBalance?: number, grantBalance?: number, timezoneName?: string, timezoneOffsetHoursUtc?: number, minimumDailyBudget?: number, fundingSource?: string, fundingSourceDetails?: {id?: string, displayString?: string, type?: integer}, billingStatus?: string enum=["ok", "missing", "unknown"], selectable?: boolean, unusableReason?: ['string', 'null'], selected?: boolean, managedByZernio?: boolean}, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Ad accounts
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
422    Platform ads connection required (TikTok Ads, X Ads, code `ads_connection_required`), or Instagram missing linked Facebook account. Code `ads_no_ad_accounts`: the TikTok Ads connection is in place but its login has no advertiser accounts; create one in TikTok Ads Manager or grant access to it, then reconnect.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## updateAdAccount

```text
PATCH /v1/ads/accounts
Security  bearerAuth
Update ad account settings
Changes a Meta ad account's name, spend cap or default EU DSA beneficiary and payor.
Source  zernio-python/openapi.yaml:122279
body  application/json {stage?: boolean, accountId: string, adAccountId: string, name?: string maxLength=255, spendCap?: ['number', 'null'], resetAmountSpent?: boolean, defaultDsaBeneficiary?: string maxLength=100, defaultDsaPayor?: string maxLength=100, trackingUrlTemplate?: string, finalUrlSuffix?: string}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {adAccountId?: string, urlTracking?: {trackingUrlTemplate?: string, finalUrlSuffix?: string}, dsaDefaults?: {beneficiary?: string, payor?: string}, settings?: {name?: string, currency?: string, balance?: number, amountSpent?: number, spendCap?: ['number', 'null'], fundingSource?: {displayString?: string, type?: integer}}}  Settings updated (each block re-read from Meta after the write)
400    Unsupported platform (non-Meta account), invalid adAccountId, or Meta rejected the update
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta refused: the token cannot manage this ad account.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## getManagedAdsEnrollment

```text
GET /v1/ads/managed/enrollment
Security  bearerAuth
Get the application for ad accounts by Zernio
The workspace's application for ad accounts by Zernio (Zernio-managed ad accounts, paid from your balance), what Google's advertiser verification still asks for on its Google accounts, and the billing address to suggest as the registered address.
Source  zernio-python/openapi.yaml:122392
query enrollmentId?  string
query accountId?  string
query profileId?  string
query status?  string enum=["awaiting_email_verification", "pending", "approved", "rejected"]
query limit?  integer default=50 minimum=1 maximum=200
query cursor?  string
200  application/json {enrollment: anyOf(ManagedAdsEnrollment, null), enrollments: array of ManagedAdsEnrollment, googleVerifications: array of {managedAdAccountId: string, enrollmentId?: ['string', 'null'], name: string, platformAdAccountId: ['string', 'null'], display: string enum=["handled", "documents_needed", "verify_with_google"], verified?: boolean, stage?: string enum=["not_asked", "in_progress", "verified"], link?: string, needs?: array of string enum=["representative_id", "registration_document"], deadline?: ['string', 'null'] format="date-time"}, prefill: {registeredAddress?: ['string', 'null']}, pagination?: {nextCursor: ['string', 'null'], hasMore: boolean}}  The application and the verification follow-ups
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A profile-scoped key (`insufficient_permissions`), a restricted key without the `ads` resource group, or a role other than owner, admin or billing admin (`workspace_billing_forbidden`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createManagedAdsEnrollment

```text
POST /v1/ads/managed/enrollment
Security  bearerAuth
Apply for ad accounts by Zernio
Applies for ad accounts by Zernio: Meta and Google ad accounts Zernio opens and pays for, funded from your balance. Media spend is passed through at the amount the platforms bill, with no Zernio spend fee.
Source  zernio-python/openapi.yaml:122496
body  application/json {entityType?: string enum=["business", "individual"], profileId?: string, legalName: string minLength=2 maxLength=200, website: string maxLength=300 format="uri", industry?: string enum=["ecommerce", "software", "agency", "professional_services", "education", "hospitality", "local_services", "media", "real_estate", "nonprofit", "other", "crypto", "gambling", "finance", "health", "weight_loss", "political", "dating", "adult", "weapons", "tobacco"], vatId: string minLength=4 maxLength=40, country?: string minLength=2 maxLength=2, currency?: string enum=["USD"], contactName?: string minLength=2 maxLength=120, contactEmail?: string maxLength=254 format="email", contactPhone?: string maxLength=40, registeredAddress?: string minLength=10 maxLength=500, registrationDocumentKey?: string maxLength=200, brandName?: string maxLength=120, applyingFor?: string enum=["own", "client"], clientNote?: string minLength=1 maxLength=500, acceptFee?: boolean, switchBilling?: boolean}
201  application/json {enrollment: ManagedAdsEnrollment, warnings: array of {field: string enum=["vatId", "legalName", "website", "contactEmail", "industry", "country"], code: string, message: string}, billingSwitch?: {status?: string enum=["active", "scheduled", "pending", "needs_card"], mode?: string, migratesAt?: ['string', 'null'], switchUrl?: string, pricing?: ['object', 'null']}, next_action?: {type: string enum=["fund_account"], url: string format="uri", reason: string}}  The application was stored
202  application/json {enrollment: ['object', 'null'], billingSwitch: {status?: string enum=["scheduled", "pending"], mode?: string, migratesAt?: ['string', 'null'], switchUrl?: string, pricing?: ['object', 'null']}, message: string}  With `switchBilling: true`: the switch to usage-based billing is scheduled (`scheduled`, at `migratesAt`) or being set up (`pending`). The application was not stored: apply again once billing is active.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Code `payment_method_required`: switching to usage-based billing needs a card. Add it in Billing, then apply again.
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The same business already applied or is approved (`invalid_resource_state`, `details.reason: enrollment_exists`), or the workspace pays per seat (`usage_billing_required`, with `details.pricing`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateManagedAdsEnrollment

```text
PATCH /v1/ads/managed/enrollment
Security  bearerAuth
Add verification details to the application
Adds what Google's advertiser verification asked for to the workspace's live application: the registered address, the company registration document, or the photo ID of the business's authorized representative. Send at least one.
Source  zernio-python/openapi.yaml:122655
body  application/json {enrollmentId?: string, registeredAddress?: string minLength=10 maxLength=500, registrationDocumentKey?: string maxLength=200, representativeIdDocumentKey?: string maxLength=200, sectorLicenceDocumentKey?: string maxLength=200, replaceOnSuspension?: boolean}
200  application/json {enrollment: ManagedAdsEnrollment}  The updated application
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: no live application, or it changed meanwhile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## verifyManagedAdsContactEmail

```text
POST /v1/ads/managed/enrollment/verify-email
Security  bearerAuth
Deprecated  true
Deprecated no-op; email verification codes are no longer required
Deprecated compatibility no-op. Email verification codes are no longer required or verified; accepts and ignores any body, mutates nothing, and returns `{ deprecated: true, sent: false, message }`.
Source  zernio-python/openapi.yaml:122720
body?  application/json object
200  application/json {deprecated: boolean, sent: boolean, message: string}  Deprecated no-op response (nothing verified)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Compatibility response; email verification codes are no longer required.
429    Sent when the request is over this API key's own request limit (see `ApiKeyRateLimited`): the body is then `ApiKeyRateLimitError`, with `Retry-After` and `X-RateLimit-*` headers.
```

## resendManagedAdsVerification

```text
POST /v1/ads/managed/enrollment/resend-verification
Security  bearerAuth
Deprecated  true
Deprecated no-op; email verification codes are no longer sent
Deprecated compatibility no-op. Email verification codes are no longer required or sent; accepts and ignores any body, mutates nothing, and returns `{ deprecated: true, sent: false, message }`.
Source  zernio-python/openapi.yaml:122781
body?  application/json object
200  application/json {deprecated: boolean, sent: boolean, message: string}  Deprecated no-op response (no email sent)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Compatibility response; email verification codes are no longer required.
429    Sent when the request is over this API key's own request limit (see `ApiKeyRateLimited`): the body is then `ApiKeyRateLimitError`, with `Retry-After` and `X-RateLimit-*` headers.
```

## changeManagedAdsContactEmail

```text
POST /v1/ads/managed/enrollment/contact-email
Security  bearerAuth
Deprecated  true
Deprecated; update a pending application's contact email without sending a code
Deprecated. Updates the contact email on a pending application without sending any verification code or changing approval status.
Source  zernio-python/openapi.yaml:122842
body  application/json {contactEmail: string maxLength=254 format="email", enrollmentId?: string}
200  application/json {enrollment: ManagedAdsEnrollment, deprecated?: boolean, sent?: boolean, message?: string}  The application with the updated contact email (no code sent)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the application is not waiting for its email to be confirmed, or it changed meanwhile.
429    Code `rate_limited`: wait a minute, or the 5 emails per application are used up.
```

## answerManagedAdsInfoRequest

```text
POST /v1/ads/managed/enrollment/info-answer
Security  bearerAuth
Answer the review's request for a detail
Answers the detail Zernio's review asked for on a pending application (`enrollment.infoRequest`). The answer goes to the person deciding the application; answering again replaces it.
Source  zernio-python/openapi.yaml:122913
body  application/json {enrollmentId: string, requestId?: string, answer: string minLength=2 maxLength=2000}
200  application/json {enrollment: ManagedAdsEnrollment}  The application with your answer
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the application is not waiting for a detail from you.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## prefillManagedAdsEnrollment

```text
POST /v1/ads/managed/enrollment/prefill
Security  bearerAuth
Look up the business in a public registry
The legal name and registered address a public registry holds, to fill in the application: VIES for an EU VAT number, Companies House for a UK company number. Send `vatId` or `companyNumber`. Every field is null when no registry answered (Spain and Germany never disclose them through VIES).
Source  zernio-python/openapi.yaml:122971
body  application/json {country: string minLength=2 maxLength=2, vatId?: string minLength=4 maxLength=40, companyNumber?: string minLength=6 maxLength=12, website?: string minLength=3 maxLength=2048}
200  application/json {prefill: {legalName: ['string', 'null'], registeredAddress: ['string', 'null'], source: ['string', 'null'] enum=["vies", "companies_house", null], website?: {verdict: string enum=["ok", "platform_admin", "password_protected", "coming_soon", "unreachable"], platform: ['string', 'null'], suggestedWebsite: ['string', 'null'], industry: ['string', 'null'] enum=["ecommerce", null]}}}  What the registry holds
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429    Code `rate_limited`: 10 registry lookups a minute per workspace.
```

## createManagedAdsDocumentUpload

```text
POST /v1/ads/managed/enrollment/document
Security  bearerAuth
Get an upload link for a verification document
A 15-minute upload link for a document Google's advertiser verification uses, as a PDF, JPEG or PNG of up to 10 MB.
Source  zernio-python/openapi.yaml:123055
body  application/json {contentType: string enum=["application/pdf", "image/jpeg", "image/png"]}
201  application/json {uploadUrl: string, documentKey: string, contentType: string, maxBytes: integer, expiresIn: integer}  The upload link
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions` for a profile-scoped key or a caller without access to every profile, `workspace_billing_forbidden` for a role that does not manage the workspace's billing (only an owner or billing admin does).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## askManagedAdsOwner

```text
POST /v1/ads/managed/enrollment/ask-owner
Security  bearerAuth
Ask an owner to finish the application
Emails the workspace's owner and billing admins a link to finish the application for ad accounts by Zernio, which needs someone who manages billing. Any member may ask (not with a profile-scoped key). `asked` is the number of emails sent; a person asked in the last day is skipped.
Source  zernio-python/openapi.yaml:123111
200  application/json {asked: integer}  The emails were sent
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: already submitted or approved, or nobody else to ask.
429    Code `rate_limited`: the workspace's owners were asked less than an hour ago.
```

## getManagedAdsCapabilities

```text
GET /v1/ads/managed/capabilities
Security  bearerAuth
What ad accounts by Zernio cannot run
What an ad account by Zernio refuses before anything is sent, so an ad builder can grey it out.
Source  zernio-python/openapi.yaml:123167
200  application/json {capabilities: {unavailableSpecialAdCategories?: array of string, unavailableSpecialAdCategoriesMessage?: string, unavailableCountries?: array of {code?: string, name?: string}, unavailableCountryGroups?: array of string, unavailableCountriesMessage?: string, unavailableCampaignTypes?: array of string, unavailableCampaignTypesMessage?: string, unavailableMerchantCenter?: boolean, reservedBuying?: {available?: boolean, message?: string}, checkedChanges?: array of string}}  The unavailable features
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getManagedAppAuthorization

```text
GET /v1/ads/managed/app-authorization
Security  bearerAuth
Check a Meta app's authorization of an ad account by Zernio
Whether your Meta app lists this ad account by Zernio under "Authorized ad account IDs", which Meta requires before the app's ads can run from it.
Source  zernio-python/openapi.yaml:123220
query accountId  string
query appId  string
200  application/json {authorization: {ready: boolean, appId: string, adAccountId: string, settingsUrl: string, steps: array of string}}  Whether the app may run ads from the account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No ads access (legacy plans without ads access), or a restricted key without the `ads` resource group.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## listManagedAdReviews

```text
GET /v1/ads/managed/reviews
Security  bearerAuth
List the Zernio check of ads
The Zernio check of each ad on the workspace's ad accounts by Zernio, newest first: where it stands (`stage`), the sentence to show (`message`) and, for an edit of a live ad, the edit's own check (`pendingChange`).
Source  zernio-python/openapi.yaml:123288
query adId?  string
query accountId?  string
query enrollmentId?  string
query status?  string enum=["pending", "approved", "rejected", "paused"]
query limit?  integer default=50 minimum=1 maximum=200
query cursor?  string
200  application/json {reviews: array of allOf(ManagedAdReviewState, {name: ['string', 'null'], platform: string enum=["metaads", "googleads"], managedAdAccountId: string, canEdit?: boolean, createdAt: string format="date-time", decidedAt: ['string', 'null'] format="date-time", disputedAt?: ['string', 'null'] format="date-time", requestedStatus?: ['string', 'null'] enum=["active", "paused", null], pendingChange: {status?: string enum=["pending", "rejected"], reason?: ['string', 'null'], submittedAt?: string format="date-time"}}), pagination?: {nextCursor: ['string', 'null'], hasMore: boolean}}  The reviews
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A profile-scoped key (`insufficient_permissions`), a restricted key without the `ads` resource group, or a role other than owner, admin or billing admin (`workspace_billing_forbidden`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## disputeManagedAdReview

```text
POST /v1/ads/managed/reviews/{adId}/dispute
Security  bearerAuth
Ask a person to review an ad
"Ask a person to review": once per ad that did not pass the Zernio check. Zernio checks it again, usually within 24 hours (`stage: staff_review`, `expectedBy`). Repeating it answers the review as it stands.
Source  zernio-python/openapi.yaml:123383
path adId  string
body?  application/json {note?: string minLength=1 maxLength=1000}
200  application/json {review: allOf(ManagedAdReviewState, {disputedAt: ['string', 'null'] format="date-time"})}  The review
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A profile-scoped key (`insufficient_permissions`), a restricted key without the `ads` resource group, or a role other than owner, admin or billing admin (`workspace_billing_forbidden`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the ad did not fail the check, or the review changed meanwhile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## recheckManagedAdReview

```text
POST /v1/ads/managed/reviews/{adId}/recheck
Security  bearerAuth
Ask for a recheck of a paused ad
"Ask for a recheck" on an ad Zernio paused, once what the pause named is fixed: the Zernio check runs again. A pass (`passed: true`) does not switch the ad on in the response; Zernio starts reviewing it immediately and the ad stays paused until that decision completes.
Source  zernio-python/openapi.yaml:123448
path adId  string
200  application/json {review: ManagedAdReviewState, passed: boolean}  The review after the check
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A profile-scoped key (`insufficient_permissions`), a restricted key without the `ads` resource group, or a role other than owner, admin or billing admin (`workspace_billing_forbidden`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the ad is not paused by Zernio, or it already passed its recheck.
429    Code `rate_limited`: checked less than 15 minutes ago, or kept paused today.
```

## getAdBudget

```text
GET /v1/ads/budget
Security  bearerAuth
Get the ad budget of ad accounts by Zernio
Your balance seen from ads: what ad accounts by Zernio spent today and this month, the Zernio fee, the days of spend the balance still covers, and each account with where it stands.
Source  zernio-python/openapi.yaml:123511
query enrollmentId?  string
query accountId?  string
query profileId?  string
query status?  ManagedAdAccountStatus
query limit?  integer default=50 minimum=1 maximum=200
query cursor?  string
200  application/json {adBudget: {state: string enum=["not_enrolled", "in_review", "rejected", "active", "low", "empty", "paused"], currency: string, balanceCents: integer, owedCents: integer, owedExplanation: ['string', 'null'], totalBalanceCents?: integer, creditCents?: integer, internalBilling?: boolean, adsEverSpent?: boolean, negativeBreakdown?: {adSpendCents: integer, otherUsageCents: integer}, feeBps: integer, spendTodayCents: integer, feeTodayCents: integer, spendMonthCents: integer, feeMonthCents: integer, runwayDays: ['integer', 'null'], lowBalance: ['string', 'null'] enum=["low", "critical", null], runsAboveCents: ['integer', 'null'], resumesAboveCents: ['integer', 'null'], fullSpeedAboveCents?: ['integer', 'null'], firstAdRunsAboveCents?: ['integer', 'null'], liveDailyBudgetCents?: integer, enrollment: {status?: string enum=["awaiting_email_verification", "pending", "approved", "rejected"], reason?: ['string', 'null'], legalName?: string, feeAcceptedAt?: string format="date-time", review?: ['string', 'null'] enum=["automatic", "person", null]}, accounts: array of allOf({id: string, enrollmentId?: ['string', 'null'], accountId: ['string', 'null'], profileId: ['string', 'null'], platform: string enum=["metaads", "googleads"], name: string, currency: string, platformAdAccountId: ['string', 'null'], status: ManagedAdAccountStatus, replacementStatus?: ['string', 'null'] enum=["opening", "migrating", "cloning", "live", "blocked", "failed", null], pause: {reason?: string enum=["budget", "monthly_limit", "fleet_limit", "instant_ramp", "charge_failed", "policy", "paused_by_you", "paused_by_api", "suspended", "verification_deadline", "verification_failed"], message?: string}, monthlyCapCents: ['integer', 'null'], spendMonthCents: integer, nativeSpendMonthCents?: integer, resumedAt: ['string', 'null'] format="date-time", dailyBudgetLimit?: {appliedCents?: integer, requestedCents?: integer}, createdAt: string format="date-time", conversions: anyOf(ManagedConversions, null), transition: ['string', 'null'] enum=["switching_on", "switching_off", null]}, ManagedAdAccountState), pagination?: {nextCursor: ['string', 'null'], hasMore: boolean}}}  The ad budget
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A profile-scoped key (`insufficient_permissions`), a restricted key without the `money` resource group, or a role other than owner, admin or billing admin (`workspace_billing_forbidden`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdSpendStatement

```text
GET /v1/ads/spend-statement
Security  bearerAuth
Get the ad spend statement
What ad accounts by Zernio charged to your balance over `[from, to)`, media spend and the Zernio fee itemized apart, per account and per day.
Source  zernio-python/openapi.yaml:123670
query from  string format="date-time"
query to  string format="date-time"
query currency?  string enum=["usd", "eur"] default="usd"
query enrollmentId?  string
query accountId?  string
query limit?  integer default=50 minimum=1 maximum=200
query cursor?  string
200  application/json {currency: string enum=["usd", "eur"], from: string format="date-time", to: string format="date-time", feeBps: integer, spendCents: integer, feeCents: integer, accounts: array of {managedAdAccountId: string, enrollmentId: ['string', 'null'], spendCents: integer, feeCents: integer, accountCurrency?: string, nativeSpendCents?: integer, days: array of {day: string format="date", spendCents: integer, feeCents: integer, final: boolean, heldSpendCents?: integer, accountCurrency?: string, nativeSpendCents?: integer, fxRate?: number, fxRateDate?: string format="date"}}, businesses: array of {enrollmentId: ['string', 'null'], legalName: ['string', 'null'], spendCents: integer, feeCents: integer, managedAdAccountIds: array of string}, owedCurrency?: string enum=["usd"], owedCents?: integer, owedExplanation?: ['string', 'null'], pagination?: {nextCursor: ['string', 'null'], hasMore: boolean}}  The statement
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    Not on usage-based billing (`feature_not_available`), a profile-scoped key (`insufficient_permissions`), a restricted key without the `money` resource group, or a role other than owner, admin or billing admin (`workspace_billing_forbidden`).
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setManagedAdAccountMonthlyCap

```text
PUT /v1/ads/accounts/{accountId}/monthly-cap
Security  bearerAuth
Set the monthly cap of an ad account by Zernio
Sets, or removes with null, your own monthly spend cap on an ad account by Zernio, in USD cents. The month is the calendar month in the account's time zone.
Source  zernio-python/openapi.yaml:123799
path accountId  string
body  application/json {monthlyCapCents: ['integer', 'null'] minimum=100 maximum=100000000}
200  application/json {account: ManagedAdAccount}  The account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account is closed.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## pauseManagedAdAccount

```text
POST /v1/ads/accounts/{accountId}/pause
Security  bearerAuth
Pause an ad account by Zernio
Pauses a whole ad account by Zernio: every running campaign stops now and comes back on when you resume it (`POST /v1/ads/accounts/{accountId}/resume`). A paused account spends nothing.
Source  zernio-python/openapi.yaml:123870
path accountId  string
200  application/json {account: ManagedAdAccount}  The paused account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No ads access (legacy plans without ads access), or a restricted key without the `ads` resource group.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account cannot be paused right now.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## resumeManagedAdAccount

```text
POST /v1/ads/accounts/{accountId}/resume
Security  bearerAuth
Resume an ad account by Zernio
Ends your pause of an ad account by Zernio (`canResume`): the campaigns that were running when you paused it switch back on immediately in the background, once the balance allows. An account that is running or paused for its budget (balance or spend limit) is returned as it stands.
Source  zernio-python/openapi.yaml:123931
path accountId  string
200  application/json {account: ManagedAdAccount}  The account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No ads access (legacy plans without ads access), or a restricted key without the `ads` resource group.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account cannot be resumed right now.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## stopManagedAdAccountSpend

```text
POST /v1/ads/accounts/{accountId}/stop-spend
Security  bearerAuth
Stop all ad spend on an ad account by Zernio
"Stop all ad spend": pauses every running campaign of an ad account by Zernio and leaves the account open. Switch campaigns back on one by one. To pause and later resume the whole account, use `POST /v1/ads/accounts/{accountId}/pause`.
Source  zernio-python/openapi.yaml:123990
path accountId  string
200  application/json {account: ManagedAdAccount}  The account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No ads access (legacy plans without ads access), or a restricted key without the `ads` resource group.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account is closed or was never created at the network.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## keepManagedAdAccount

```text
POST /v1/ads/accounts/{accountId}/keep
Security  bearerAuth
Keep an unused ad account by Zernio
"Keep this account": stops Zernio closing an ad account by Zernio that had no campaigns and no spend, after it warned (`closesUnusedAt`, `canKeep`). Works once per account.
Source  zernio-python/openapi.yaml:124049
path accountId  string
200  application/json {account: ManagedAdAccount}  The account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No ads access (legacy plans without ads access), or a restricted key without the `ads` resource group.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: only an account Zernio warned it would close can be kept, and only once.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## closeManagedAdAccount

```text
POST /v1/ads/accounts/{accountId}/close
Security  bearerAuth
Close an ad account by Zernio
Closes an ad account by Zernio and stops ads immediately. Late network spend is charged during about 72 hours of settling; then the account closes and leaves your profile. An account that never spent and never held a campaign closes right away. Works on running, paused or suspended accounts.
Source  zernio-python/openapi.yaml:124108
path accountId  string
200  application/json {account: ManagedAdAccount}  The account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: the caller does not manage the workspace's billing, lacks access to every profile, or uses a profile-scoped key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Code `invalid_resource_state`: the account is still being created.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getDsaDefaults

```text
GET /v1/ads/dsa-defaults
Security  bearerAuth
Get ad account DSA defaults
Shows the default EU DSA beneficiary and payor set on a Meta ad account.
Source  zernio-python/openapi.yaml:124167
query accountId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {adAccountId?: string, dsaDefaults?: {beneficiary?: string, payor?: string}}  Current DSA defaults (empty object when none are set)
400    Non-Meta adAccountId
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getDsaRecommendations

```text
GET /v1/ads/dsa-recommendations
Security  bearerAuth
Get DSA recommendations
Suggests beneficiary and payor names for a Meta ad account's EU DSA disclosures, for your user to pick from.
Source  zernio-python/openapi.yaml:124211
query accountId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {adAccountId?: string, recommendations?: array of string}  Suggested DSA strings (may be empty when Meta has no recommendations)
400    Non-Meta adAccountId
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCustomConversions

```text
GET /v1/accounts/{accountId}/custom-conversions
Security  bearerAuth
Deprecated  true
List custom conversions
The first path of `GET /v1/ads/conversions/custom-conversions` (`listAdCustomConversions`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:137515
path accountId  string
query adAccountId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of CustomConversion}  Custom conversions
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the token lacks the ads permissions.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502  UpstreamFailure  The platform returned a server error.
```

## createCustomConversion

```text
POST /v1/accounts/{accountId}/custom-conversions
Security  bearerAuth
Deprecated  true
Create custom conversion
The first path of `POST /v1/ads/conversions/custom-conversions` (`createAdCustomConversion`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:137551
path accountId  string
body  application/json {adAccountId: string, name: string maxLength=255, pixelId: string, customEventType: string, rule: object}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json CustomConversionResult  An existing custom conversion was reused
201  application/json CustomConversionResult  Custom conversion created
400    Invalid input, or Meta rejected the conversion (bad rule, per-account cap reached)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the token lacks the ads permissions.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502  UpstreamFailure  The platform returned a server error.
```

## listTikTokAdPixels

```text
GET /v1/ads/pixels
Security  bearerAuth
List TikTok ad pixels
Lists pixels and their supported optimization events for a connected TikTok Ads account. The advertiser defaults to the first advertiser on the connection. Reconnect if Pixel Management permission has not been granted.
Source  zernio-python/openapi.yaml:145577
query accountId  string
query adAccountId?  string
query advertiserId?  string
query code?  string
200  application/json {advertiserId?: string, pixels?: array of {pixelId?: string, pixelCode?: string, name?: string, events?: array of string, eventDetails?: array of {name?: string, optimizationEvent?: ['string', 'null'], custom?: boolean}}}  TikTok pixels.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    Pixel Management permission is missing (code reconnect_required). Reconnect TikTok Ads to grant it.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Account Settings](08-account-settings.md)

Next · [Version 1 · Ad Audiences](10-ad-audiences.md)
