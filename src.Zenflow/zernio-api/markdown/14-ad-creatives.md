# Version 1 · Ad Creatives

The Ad Creatives group contains 26 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Creatives operation"]
```


```mermaid
flowchart TD
    N0_0["generateAdPreviews"] --> N0_1["Success 200"]
    N1_0["Other responses for generateAdPreviews"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## generateAdPreviews

```text
POST /v1/ads/preview
Security  bearerAuth
Render pre-create ad previews
Shows how a Meta creative will look in each placement before you create the ad, as embeddable previews.
Source  zernio-python/openapi.yaml:113698
body  application/json {accountId: string, adAccountId: string, formats?: array of string minItems=1 maxItems=10, existingCreativeId?: string, creativeSpec?: object, productItemIds?: array of string minItems=1 maxItems=50}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {previews?: array of {format?: string, html?: ['string', 'null']}}  Rendered previews
400    Invalid input, or Meta rejected the creative spec / ad_format; the message carries Meta's error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaRateLimited  Meta throttled the request (code `rate_limited`, `platform: meta`). Every Meta throttle returns 429 here, even when Meta itself answers HTTP 400:
501    Only supported on Meta (facebook/instagram)
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
```

## getAdPreviews

```text
GET /v1/ads/{adId}/preview
Security  bearerAuth
Render previews of an existing ad
Shows how an existing Meta, LinkedIn, Pinterest or X ad looks, as embeddable previews.
Source  zernio-python/openapi.yaml:113767
path adId  string
query accountId?  string
query formats?  string
query productItemIds?  string
409    Several active connections on the API key's profiles reach the ad account of this ad (code `ambiguous_account`), so the connection to act with is ambiguous. Keep one of them connected or move the others to a profile this key cannot access.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
200  application/json {adId?: string, platform?: string, synced?: boolean, previews?: array of {format?: string, html?: ['string', 'null'], url?: string}}  Rendered previews
400    Invalid input, an ad not yet created on the platform, or Meta rejected the ad_format; the message carries the platform's error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Ad not found
422    No active connection can read this ad (code `linked_account_required`). Reconnect the account.
429  MetaRateLimited  Meta throttled the request (code `rate_limited`, `platform: meta`). Every Meta throttle returns 429 here, even when Meta itself answers HTTP 400:
501    Not supported on this ad's network (Google, TikTok, ...). `accountId` naming a connection that is not Meta also answers 501.
```

## getAdMedia

```text
GET /v1/ads/{adId}/media
Security  bearerAuth
Direct video and image URLs for an ad
Returns fresh, short-lived download links for every image and video a Meta ad uses, including the original media of a boosted Instagram post.
Source  zernio-python/openapi.yaml:114063
path adId  string
query accountId?  string
409    Several active connections on the API key's profiles reach the ad account of this ad (code `ambiguous_account`), so the connection to act with is ambiguous. Keep one of them connected or move the others to a profile this key cannot access.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
200  application/json {adId?: string, platform?: string, synced?: boolean, media?: array of {type?: string enum=["image", "video"], url?: string, thumbnailUrl?: string, videoId?: string, length?: number, index?: integer}}  Media assets
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404    Ad not found
422    No active Meta connection for this ad. Reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram). `accountId` naming a connection that is not Meta also answers 501.
```

## listAdsTikTokIdentities

```text
GET /v1/ads/tiktok-identities
Security  bearerAuth
List TikTok ad identities
Lists the identities an ad on this TikTok advertiser may run as (the profile shown on the ad):
Source  zernio-python/openapi.yaml:115743
query accountId  string
query adAccountId  string
200  application/json {adAccountId?: string, identities?: array of {identityId?: string, identityType?: string enum=["TT_USER", "BC_AUTH_TT", "CUSTOMIZED_USER"], displayName?: ['string', 'null'], username?: ['string', 'null'], profileImage?: ['string', 'null'], identityAuthorizedBcId?: ['string', 'null']}}  Identities
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdCreatives

```text
GET /v1/ads/creatives
Security  bearerAuth
Creative library
Lists the creatives saved in a Meta ad account so you can reuse one in a new ad.
Source  zernio-python/openapi.yaml:116982
query accountId  string
query adAccountId  string
query fields?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Creatives (raw Meta shape)
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## createAdCreative

```text
POST /v1/ads/creatives
Security  bearerAuth
Create a standalone creative
Creates a reusable Meta creative from an image or carousel without creating an ad, ready to attach to ads later.
Source  zernio-python/openapi.yaml:117029
body  application/json {stage?: boolean, validateOnly?: boolean, accountId: string, adAccountId: string, headline: string maxLength=255, body: string, description?: string maxLength=255, callToAction?: string default="LEARN_MORE", linkUrl: string format="uri", callToActionLink?: MetaCallToActionLink, imageUrl?: string format="uri", imageHash?: string, carouselCards?: array of {imageUrl: string format="uri", linkUrl: string format="uri", headline?: string maxLength=255, description?: string maxLength=255, callToAction?: string} minItems=2 maxItems=10, instagramAccountId?: string minLength=1, optimizeCardOrder?: boolean, urlTags?: string, promotion?: MetaPromotion, creativeFeatures?: MetaCreativeFeatures, multiAdvertiser?: string enum=["OPT_IN", "OPT_OUT"], aiDisclosure?: string enum=["OPT_IN", "OPT_OUT"]}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json AdWriteValidation  Sent with `validateOnly: true`. Meta validated the creative and nothing was created or uploaded.
201  application/json {adAccountId?: string, creativeId?: string}  Creative created
400    Invalid input, or Meta rejected the create
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
422    No Facebook Page found to act as the story actor
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
502    Meta accepted the request then failed to produce the media (upload session, chunk transfer, processing timeout, or a response with no image hash). Inspect `platformError.reason`.
```

## getAdCreative

```text
GET /v1/ads/creatives/{creativeId}
Security  bearerAuth
Creative details
Shows the details of one Meta creative, such as its content, status and thumbnail.
Source  zernio-python/openapi.yaml:117181
path creativeId  string
query accountId  string
query fields?  string
query thumbnailWidth?  integer minimum=1 maximum=4096
query thumbnailHeight?  integer minimum=1 maximum=4096
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {creative?: object}  Creative details
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## updateAdCreative

```text
PUT /v1/ads/creatives/{creativeId}
Security  bearerAuth
Rename a creative
Renames a Meta creative (Meta does not allow other changes, so make a new creative to change its content).
Source  zernio-python/openapi.yaml:117218
path creativeId  string
body  application/json {stage?: boolean, accountId: string, name: string maxLength=255}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {creativeId?: string, name?: string, message?: string}  Creative renamed
400    Invalid input, or Meta rejected the update
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## deleteAdCreative

```text
DELETE /v1/ads/creatives/{creativeId}
Security  bearerAuth
Delete a creative
Deletes a Meta creative from the library, which Meta only allows when no ad uses it.
Source  zernio-python/openapi.yaml:117266
query stage?  boolean
path creativeId  string
query accountId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {creativeId?: string, message?: string}  Creative deleted
400    Invalid input, the creative is in use, or Meta rejected the delete
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## uploadAdImage

```text
POST /v1/ads/images
Security  bearerAuth
Upload an ad image from base64
Uploads an image file to a Meta ad account's library, for creatives that are not hosted at a public URL.
Source  zernio-python/openapi.yaml:128166
body  application/json {accountId: string, adAccountId: string, imageBase64: string, filename?: string}
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {adAccountId?: string, image?: {hash?: string, url?: string}}  Image uploaded
400    Invalid input, or Meta rejected the image
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
502    Meta accepted the request then failed to produce the media (upload session, chunk transfer, processing timeout, or a response with no image hash). Inspect `platformError.reason`.
```

## listAdImages

```text
GET /v1/ads/images
Security  bearerAuth
Ad image library
Lists the images in a Meta ad account's library so you can reuse one in a creative.
Source  zernio-python/openapi.yaml:128217
query accountId  string
query adAccountId  string
query fields?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Ad images (raw Meta shape)
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## uploadAdVideo

```text
POST /v1/ads/videos
Security  bearerAuth
Upload an ad video
Uploads a video to a Meta ad account from a URL or file, so you can preview it or use it in ads before any ad exists.
Source  zernio-python/openapi.yaml:128265
body  application/json {accountId: string, adAccountId: string, videoUrl?: string, videoBase64?: string, filename?: string maxLength=255, name?: string maxLength=255, async?: boolean default=false}
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409    `ads_connection_required`: the account is inactive or needs reconnection; reconnect it, then read GET /v1/accounts for its current account ID. `invalid_resource_state` (param `videoUrl`): an upload of the same videoUrl to this ad account is opening its Meta session; retry in a few seconds to get its video id.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {adAccountId?: string, video?: {id?: string, status?: string enum=["ready"], thumbnailUrl?: ['string', 'null']}}  Video uploaded and ready
202  application/json {adAccountId?: string, video?: {id?: string, status?: string enum=["processing"], thumbnailUrl?: ['string', 'null']}}  async: true, a videoUrl file over 500 MB, or the request ran out of time while Meta was still processing. The video id is final; the bytes may still be on their way to Meta
400    Invalid input, or Meta rejected the upload
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
502    Meta accepted the request then failed to produce the media (upload session, chunk transfer, processing timeout, or a response with no video id). Inspect `platformError.reason`.
422    The ad network reported that processing the video failed.
```

## listAdVideos

```text
GET /v1/ads/videos
Security  bearerAuth
Ad video library
Lists the videos in a Meta ad account's library, including ones uploaded elsewhere, so you can reuse one across ads.
Source  zernio-python/openapi.yaml:128374
query accountId  string
query adAccountId  string
query fields?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of object, paging?: {after?: ['string', 'null']}}  Ad videos (raw Meta shape)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## getAdVideoStatus

```text
GET /v1/ads/videos/{videoId}
Security  bearerAuth
Get ad video processing status
Checks whether an uploaded Meta ad video has finished processing and is ready to use in an ad.
Source  zernio-python/openapi.yaml:128437
path videoId  string
query accountId  string
query adAccountId  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, video?: {id: string, status: string enum=["processing", "ready", "error"], platformStatus: ['string', 'null'], processingProgress: ['integer', 'null'] minimum=0 maximum=100, error: ['string', 'null'], thumbnailUrl: ['string', 'null']}}  Processing status
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## deleteAdVideo

```text
DELETE /v1/ads/videos/{videoId}
Security  bearerAuth
Delete an ad video
Removes a video from a Meta ad account's video library.
Source  zernio-python/openapi.yaml:128488
query stage?  boolean
path videoId  string
query accountId  string
query adAccountId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, videoId?: string, success?: boolean}  Video deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## listPartnershipAdContent

```text
GET /v1/ads/partnership-content
Security  bearerAuth
List partnership ad content
Lists a creator's Instagram posts you can run as Partnership Ads, looked up by creator or post link (private beta).
Source  zernio-python/openapi.yaml:145685
query accountId  string
query creatorUsername?  string
query postUrl?  string format="uri"
query onlyAllowlisted?  boolean
200  application/json {media?: array of {id?: string, permalink?: string, ownerId?: string, hasPermissionForPartnershipAd?: boolean, adEligibility?: string, eligibilityErrors?: array of string}}  Advertisable Instagram media.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The advertiser Instagram Business Account, its Facebook Page or the business portfolio that owns the Page could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPartnershipAdPermissions

```text
GET /v1/ads/partnership-permissions
Security  bearerAuth
List partnership permissions
Lists the creators who have granted, or have pending, permission for your Instagram account to run Partnership Ads with them (private beta).
Source  zernio-python/openapi.yaml:145771
query accountId  string
query creatorUsername?  string
200  application/json {permissions?: array of {id?: string, permissionType?: string, status?: string}}  Partnership permissions.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The advertiser Instagram Business Account could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setPartnershipAdPermission

```text
POST /v1/ads/partnership-permissions
Security  bearerAuth
Set partnership permission
Asks a creator for permission to run Partnership Ads with their content, or revokes it (private beta).
Source  zernio-python/openapi.yaml:145826
body  application/json {stage?: boolean, accountId: string, creatorUsername: string minLength=1, revoke?: boolean}
200  application/json {permission?: {id?: string, permissionType?: string, status?: string}}  Partnership permission state.
201  application/json {permission?: {id?: string, permissionType?: string, status?: string}}  Partnership permission state.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The advertiser Instagram Business Account could not be resolved.
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkPartnershipApprovedCreators

```text
GET /v1/ads/partnership-approved-creators
Security  bearerAuth
Check approved creators
Tells which of the given creators are on your Instagram account's approved creators list, the creators allowed to tag your brand in branded content (private beta).
Source  zernio-python/openapi.yaml:145891
query accountId  string
query creatorUsernames  string
200  application/json {creators?: array of {username?: string, id?: ['string', 'null'], approved?: boolean}}  The creators asked for and whether each is approved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The brand Instagram Business Account could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approvePartnershipCreator

```text
POST /v1/ads/partnership-approved-creators
Security  bearerAuth
Approve a creator
Adds a creator to your Instagram account's approved creators list, so they can tag your brand in branded content (private beta).
Source  zernio-python/openapi.yaml:145951
body  application/json {accountId: string, creatorUsername: string minLength=1}
201  application/json {creator?: {username?: string, id?: ['string', 'null'], approved?: boolean}}  The creator is approved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The brand Instagram Business Account could not be resolved, or Instagram cannot find a professional account with that username.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removePartnershipApprovedCreator

```text
DELETE /v1/ads/partnership-approved-creators
Security  bearerAuth
Remove an approved creator
Removes a creator from your Instagram account's approved creators list (private beta).
Source  zernio-python/openapi.yaml:146009
query accountId  string
query creatorUsername  string
200  application/json {creator?: {username?: string, id?: ['string', 'null'], approved?: boolean}}  The creator is no longer approved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The brand Instagram Business Account could not be resolved, or Instagram cannot find a professional account with that username.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPartnershipCreatorPosts

```text
GET /v1/ads/partnership-creator-posts
Security  bearerAuth
List creator posts
Lists the latest posts of a creator's own Instagram account, to pick the one a brand may run as a Partnership Ad (private beta).
Source  zernio-python/openapi.yaml:146059
query accountId  string
200  application/json {posts?: array of {id?: string, permalink?: string, caption?: string, mediaType?: string, thumbnailUrl?: string, publishedAt?: string format="date-time"}}  The creator account posts.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The creator Instagram Business Account could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPartnershipAdCode

```text
POST /v1/ads/partnership-ad-codes
Security  bearerAuth
Create a partnership ad code
Creates a partnership ad code for one of the creator's Instagram posts (private beta).
Source  zernio-python/openapi.yaml:146117
body  application/json {accountId: string, mediaId: string}
201  application/json {mediaId?: string, adCode?: string}  The ad code of the post.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The creator Instagram Business Account could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deletePartnershipAdCode

```text
DELETE /v1/ads/partnership-ad-codes
Security  bearerAuth
Delete a partnership ad code
Deletes the partnership ad code of one of the creator's Instagram posts, so brands can no longer use it for new ads (private beta).
Source  zernio-python/openapi.yaml:146176
query accountId  string
query mediaId  string
200  application/json {mediaId?: string, deleted?: boolean}  The ad code is deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The creator Instagram Business Account could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPartnershipBoostAccess

```text
GET /v1/ads/partnership-boost-access
Security  bearerAuth
List brands allowed to boost a post
Lists the brands a creator allows to boost one of their branded content posts (private beta).
Source  zernio-python/openapi.yaml:146227
query accountId  string
query mediaId  string
200  application/json {mediaId?: string, sponsorIds?: array of string}  The brands allowed to boost the post.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The creator Instagram Business Account could not be resolved.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setPartnershipBoostAccess

```text
POST /v1/ads/partnership-boost-access
Security  bearerAuth
Allow or stop a brand boosting a post
Lets a creator allow a brand to boost one of their branded content posts, or withdraw that (private beta).
Source  zernio-python/openapi.yaml:146279
body  application/json {accountId: string, mediaId: string, brandUsername: string minLength=1, allowed: boolean}
200  application/json {mediaId?: string, sponsorId?: string, allowed?: boolean}  The boost access now in place.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Partnership operations also require private beta access.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The creator Instagram Business Account could not be resolved, or Instagram cannot find a professional account with that brand username.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Changes](13-ad-changes.md)

Next · [Version 1 · Ad Insights](15-ad-insights.md)
