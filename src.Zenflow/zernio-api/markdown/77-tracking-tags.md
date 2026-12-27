# Version 1 · Tracking Tags

The Tracking Tags group contains 22 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Tracking Tags operation"]
```


```mermaid
flowchart TD
    N0_0["getAdTrackingTags"] --> N0_1["Success 200"]
    N1_0["Other responses for getAdTrackingTags"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getAdTrackingTags

```text
GET /v1/ads/{adId}/tracking-tags
Security  bearerAuth
Get ad tracking tags
Shows the tracking parameters added to an ad's click URLs, such as UTM tags (not pixels).
Source  zernio-python/openapi.yaml:114621
path adId  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
200  application/json {platform?: string, level?: string enum=["creative", "campaign"], urlTags?: ['string', 'null'], templateUrlSpec?: ['object', 'null'], trackingUrlTemplate?: ['string', 'null'], finalUrlSuffix?: ['string', 'null'], dynamicValueParameters?: ['object', 'null'], customValueParameters?: ['object', 'null']}  Tracking tags for the ad's platform (shape varies by platform).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Ad not found
405    Platform has no click-URL tracking surface
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdTrackingTags

```text
PATCH /v1/ads/{adId}/tracking-tags
Security  bearerAuth
Set ad tracking tags
Sets the tracking parameters added to an ad's click URLs, such as UTM tags, without rebuilding the rest of the ad.
Source  zernio-python/openapi.yaml:114668
path adId  string
body  application/json {stage?: boolean, urlTags?: array of {key: string, value: string}, creative?: {headline: string, body: string, callToAction: string, linkUrl: string format="uri", imageUrl: string format="uri", videoUrl?: string format="uri", callToActionLink?: MetaCallToActionLink}, trackingUrlTemplate?: string, finalUrlSuffix?: string, dynamicValueParameters?: object, customValueParameters?: object}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {platform?: string}  The tags as they now stand, in the same shape the GET on this path returns:
`platform` plus the fields that platform supports. Meta returns `level`,
`urlTags` and `templateUrlSpec`; Google returns `trackingUrlTemplate` and
`finalUrlSuffix`. A field the platform does not support is absent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Forbidden. Codes:
404    Ad not found
405    Platform has no click-URL tracking surface
422    Meta creative cannot be rebuilt (e.g. placement-customized/asset-feed/dark creative)
502    Meta failed to produce the media (upload, chunk transfer, processing timeout, or no image hash): read `platformError.reason`. Or the ad's creative, read back after the update, lacks the requested url_tags: the tags were not applied, and the message names the url_tags it carries. Retry, or send `creative`.
```

## listTrackingTags

```text
GET /v1/accounts/{accountId}/tracking-tags
Security  bearerAuth
List tracking tags
Lists the pixels and other measurement tags an ads account can see, so you can inspect or install them.
Source  zernio-python/openapi.yaml:139227
path accountId  string
query adAccountId?  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["metaads", "openaiads", "tiktokads", "googleads", "xads", "linkedinads", "pinterestads", "whopads", "applovinads"], tags?: array of TrackingTag}  Tracking tags listed
400    Account platform not supported, or invalid `adAccountId`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## createTrackingTag

```text
POST /v1/accounts/{accountId}/tracking-tags
Security  bearerAuth
Create a tracking tag
Creates a measurement pixel on an ad account and returns the snippet to install on your site.
Source  zernio-python/openapi.yaml:139308
path accountId  string
body  application/json {adAccountId: string, name: string minLength=1 maxLength=200, defaultEventType?: string enum=["order_created", "lead_created", "items_added", "contents_viewed", "checkout_started", "registration_completed", "subscription_created", "trial_started", "appointment_scheduled", "page_viewed", "app_installed", "app_opened"], automaticMatchingFields?: array of string enum=["em", "ph", "fn", "ln", "ge", "db", "ct", "st", "zp", "country", "external_id"]}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {platform?: string enum=["metaads", "openaiads", "tiktokads", "googleads", "xads", "linkedinads", "pinterestads", "whopads", "applovinads"], tag?: TrackingTag}  Tracking tag created
400    Invalid body, invalid `adAccountId`, over the per-business pixel cap, or ad account not in a Business Manager.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
422    OpenAI Ads only: the ad account is not enabled for pixel management. Contact your OpenAI partner representative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Creating a pixel is NOT idempotent, so before retrying confirm with GET /v1/accounts/{accountId}/tracking-tags that no pixel was created.
```

## getTrackingTag

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}
Security  bearerAuth
Get a tracking tag
Shows one pixel or measurement tag in full, including its install snippet, when it last fired and its conversion events.
Source  zernio-python/openapi.yaml:139432
path accountId  string
path tagId  string
query adAccountId?  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
400  BadRequest  Invalid request
200  application/json {platform?: string enum=["metaads", "tiktokads", "googleads", "xads", "openaiads", "linkedinads", "pinterestads", "whopads", "applovinads"], tag?: TrackingTag}  Tracking tag fetched
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## updateTrackingTag

```text
PATCH /v1/accounts/{accountId}/tracking-tags/{tagId}
Security  bearerAuth
Update a tracking tag
Changes a pixel's settings, such as its name or automatic matching, on platforms that allow edits.
Source  zernio-python/openapi.yaml:139507
path accountId  string
path tagId  string
body  application/json {adAccountId?: string, name?: string minLength=1 maxLength=200, enableAutomaticMatching?: boolean, automaticMatchingFields?: array of string enum=["em", "ph", "fn", "ln", "ge", "db", "ct", "st", "zp", "country", "external_id"], firstPartyCookieStatus?: string enum=["empty", "first_party_cookie_disabled", "first_party_cookie_enabled"], dataUseSetting?: string enum=["advertising_and_analytics", "analytics_only", "empty"], enableFirstPartyCookies?: boolean, autoTagging?: boolean}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["metaads", "tiktokads", "googleads", "xads", "openaiads", "linkedinads", "pinterestads", "whopads", "applovinads"], tag?: TrackingTag}  Tracking tag updated (re-fetched canonical state)
400    Invalid body (e.g. no fields supplied) or Meta validation failure.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## listTrackingTagSharedAccounts

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/shared-accounts
Security  bearerAuth
List accounts it is shared with
Lists the other ad accounts a pixel is shared with.
Source  zernio-python/openapi.yaml:139623
path accountId  string
path tagId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
400  BadRequest  Invalid request
200  application/json {platform?: string enum=["metaads", "linkedinads"], sharedAccounts?: array of SharedAdAccount}  Shared ad accounts listed
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## addTrackingTagSharedAccount

```text
POST /v1/accounts/{accountId}/tracking-tags/{tagId}/shared-accounts
Security  bearerAuth
Share with an ad account
Shares a pixel with another ad account so its campaigns and audiences can use it. Meta, LinkedIn and TikTok; other platforms return 501.
Source  zernio-python/openapi.yaml:139669
path accountId  string
path tagId  string
body  application/json {adAccountId: string}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {platform?: string enum=["metaads", "linkedinads"], ok?: boolean}  Tracking tag shared with the ad account
400    Invalid body / `adAccountId`, or Meta rejected the share (e.g. personal ad account).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## removeTrackingTagSharedAccount

```text
DELETE /v1/accounts/{accountId}/tracking-tags/{tagId}/shared-accounts
Security  bearerAuth
Stop sharing with an account
Stops sharing a pixel with an ad account.
Source  zernio-python/openapi.yaml:139730
path accountId  string
path tagId  string
query adAccountId?  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
204    Ad account unshared (no content).
400    `adAccountId` missing (neither query nor body), or Meta rejected the unshare.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## installTrackingTagOnStore

```text
POST /v1/accounts/{accountId}/tracking-tags/{tagId}/install
Security  bearerAuth
Install on a Shopify, WordPress, Wix or Webflow site
Installs a pixel on a connected Shopify store or WordPress, Wix or Webflow site, so store visits and purchases are reported without editing the theme.
Source  zernio-python/openapi.yaml:139769
path accountId  string
path tagId  string
body  application/json {storeAccountId: string, adAccountId?: string, sidebarId?: string, verifyHomepage?: boolean default=true}
200  application/json {platform?: string enum=["metaads", "tiktokads", "googleads", "xads", "openaiads", "linkedinads", "pinterestads", "whopads", "applovinads"], install?: allOf(StorePixelInstall, {replacedTagId?: ['string', 'null'], sidebarName?: string, created?: boolean, homepageCheck?: string enum=["found", "not_found", "unreachable", "skipped"]})}  Pixel installed on the store
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
409    The store must re-approve the Zernio app (Shopify or Wix), or connect a Webflow site with the Zernio Webflow app, to grant pixel access (code `reconnect_required`). Send the merchant to `details.authUrl`; the account id stays the same. Also returned while the store account itself needs reconnection (code `ads_connection_required`).
422    WordPress only: the site cannot run the pixel and nothing was left on it. Code `tracking_tag_install_blocked`; the reason is in `details.reason`.
502    Meta, Shopify or the WordPress site was unreachable or returned an unclassified error. On WordPress a write may have completed; call GET before retrying.
```

## getTrackingTagStoreInstall

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/install
Security  bearerAuth
Get store install status
Shows whether a tracking tag is installed on your Shopify store or WordPress, Wix or Webflow site, and whether a WordPress install would be blocked.
Source  zernio-python/openapi.yaml:139981
path accountId  string
path tagId  string
query storeAccountId  string
query adAccountId?  string
200  application/json {platform?: string enum=["metaads", "tiktokads", "googleads", "xads", "openaiads", "linkedinads", "pinterestads", "whopads", "applovinads"], install?: allOf(StorePixelInstall, {preflight?: {ready?: boolean, reason?: ['string', 'null'], sidebars?: array of {id?: string, name?: string}}})}  Install status
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
409    The store must re-approve the Zernio app (Shopify or Wix), or connect a Webflow site with the Zernio Webflow app, to grant pixel access (code `reconnect_required`). Send the merchant to `details.authUrl`; the account id stays the same. Also returned while the store account itself needs reconnection (code `ads_connection_required`).
```

## removeTrackingTagFromStore

```text
DELETE /v1/accounts/{accountId}/tracking-tags/{tagId}/install
Security  bearerAuth
Remove from a Shopify, WordPress, Wix or Webflow site
Removes a tracking tag from your Shopify store or WordPress, Wix or Webflow site, leaving other platforms' tags and hand-added pixel code in place.
Source  zernio-python/openapi.yaml:140066
path accountId  string
path tagId  string
query storeAccountId  string
query adAccountId?  string
200  application/json {platform?: string enum=["metaads", "tiktokads", "googleads", "xads", "openaiads", "linkedinads", "pinterestads", "whopads", "applovinads"], install?: allOf(StorePixelInstall, {removed?: integer})}  Pixel removed (or was not installed)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
409    The store fires a different pixel (code `invalid_resource_state`), or the store must re-approve the Zernio app (code `reconnect_required`, see `details.authUrl`).
```

## listTrackingTagEvents

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/events
Security  bearerAuth
List conversion events
Lists the conversion events tied to a tracking tag, such as Google conversion actions or Meta custom conversions.
Source  zernio-python/openapi.yaml:140124
path accountId  string
path tagId  string
query adAccountId?  string
200  application/json {platform?: string, events?: array of TrackingTagEvent}  Conversion events listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
501    The platform has no conversion-event objects (code `platform_not_supported`); the message names the alternative.
```

## createTrackingTagEvent

```text
POST /v1/accounts/{accountId}/tracking-tags/{tagId}/events
Security  bearerAuth
Create a conversion event
Creates a conversion event on a tracking tag, such as a purchase or lead, so ads can measure and optimise toward it.
Source  zernio-python/openapi.yaml:140214
path accountId  string
path tagId  string
body  application/json allOf(TrackingTagEventInput, object)
201  application/json {platform?: string, event?: TrackingTagEvent}  Conversion event created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
501    The platform cannot create conversion events through its API (code `platform_not_supported`).
```

## updateTrackingTagEvent

```text
PATCH /v1/accounts/{accountId}/tracking-tags/{tagId}/events/{eventId}
Security  bearerAuth
Update a conversion event
Changes a conversion event's settings, such as its name or default value, where the platform allows edits.
Source  zernio-python/openapi.yaml:140335
path accountId  string
path tagId  string
path eventId  string
body  application/json TrackingTagEventInput
200  application/json {platform?: string, event?: TrackingTagEvent}  Conversion event updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
501    The platform cannot update conversion events through its API (code `platform_not_supported`).
```

## deleteTrackingTagEvent

```text
DELETE /v1/accounts/{accountId}/tracking-tags/{tagId}/events/{eventId}
Security  bearerAuth
Delete a conversion event
Removes a conversion event from a tracking tag, or archives or disables it on platforms that have no hard delete.
Source  zernio-python/openapi.yaml:140400
path accountId  string
path tagId  string
path eventId  string
query adAccountId?  string
200  application/json {platform?: string, eventId?: string, state?: string enum=["deleted", "archived", "disabled"]}  Conversion event removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
501    The platform cannot remove conversion events through its API (code `platform_not_supported`).
```

## listTrackingTagUsers

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/users
Security  bearerAuth
List tag users
Lists the people and system users in the owning Meta business who have access to a pixel.
Source  zernio-python/openapi.yaml:140465
path accountId  string
path tagId  string
200  application/json {platform?: string, users?: array of TrackingTagUser}  Tag users listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform has no tag user assignment (code `platform_not_supported`).
```

## assignTrackingTagUser

```text
POST /v1/accounts/{accountId}/tracking-tags/{tagId}/users
Security  bearerAuth
Assign a user to a tag
Gives a person in the owning Meta business access to a pixel, or replaces the tasks they already have on it.
Source  zernio-python/openapi.yaml:140507
path accountId  string
path tagId  string
body  application/json {userId: string, tasks: array of string minItems=1 maxItems=10}
200  application/json {platform?: string, userId?: string, tasks?: array of string}  User assigned
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform has no tag user assignment (code `platform_not_supported`).
```

## removeTrackingTagUser

```text
DELETE /v1/accounts/{accountId}/tracking-tags/{tagId}/users/{userId}
Security  bearerAuth
Remove a user from a tag
Removes a user's access to the tag, on platforms whose API allows it.
Source  zernio-python/openapi.yaml:140559
path accountId  string
path tagId  string
path userId  string
200  application/json {platform?: string, userId?: string, removed?: boolean}  User removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform cannot remove tag users through its API (code `platform_not_supported`); the message says where to do it.
```

## listTrackingTagPartners

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/partners
Security  bearerAuth
List partner businesses of a tag
Lists the partner businesses a Meta pixel is shared with (read-only, sharing with new partners is not supported).
Source  zernio-python/openapi.yaml:140598
path accountId  string
path tagId  string
200  application/json {platform?: string, partners?: array of TrackingTagPartner}  Partners listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform has no partner sharing (code `platform_not_supported`).
```

## getTrackingTagDiagnostics

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/diagnostics
Security  bearerAuth
Get tag diagnostics
Shows Meta's health checks for a pixel, such as events missing parameters or product ids that do not match your catalogs.
Source  zernio-python/openapi.yaml:140640
path accountId  string
path tagId  string
200  application/json {platform?: string, checks?: array of TrackingTagDiagnostic}  Diagnostics fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the platform token lacks the permission (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    The platform has no tag diagnostics (code `platform_not_supported`).
502    The platform was unreachable or returned an unclassified error (type: platform_error). Retryable.
```

## getTrackingTagStats

```text
GET /v1/accounts/{accountId}/tracking-tags/{tagId}/stats
Security  bearerAuth
Get aggregated event stats
Shows event counts or health for a tracking tag so you can confirm it is firing, where the platform reports them.
Source  zernio-python/openapi.yaml:140682
path accountId  string
path tagId  string
query adAccountId?  string
query aggregation?  string enum=["event", "host", "url", "url_by_rule", "pixel_fire", "device_type", "device_os", "browser_type", "had_pii", "custom_data_field", "match_keys", "event_source", "event_detection_method", "event_processing_results", "event_total_counts", "event_value_count"]
query startTime?  integer
query endTime?  integer
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["metaads", "tiktokads", "googleads", "xads", "openaiads", "linkedinads", "pinterestads", "whopads", "applovinads"], stats?: {aggregation?: string, startTime?: integer, endTime?: integer, rows?: array of object}}  Stats fetched
400    Invalid query parameter, or (Meta) the startTime/endTime window is too large for Meta to answer: narrow it, e.g. into 7-day ranges.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the Meta token lacks ads permissions (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    The platform does not offer this operation (code `platform_not_supported`); the message names the reason and the alternative.
502    Meta was unreachable or returned an unclassified error (type: platform_error; the raw Meta payload is in platformError). Retryable.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Support Assistant](76-support-assistant.md)

Next · [Version 1 · Tracking links](78-tracking-links.md)
