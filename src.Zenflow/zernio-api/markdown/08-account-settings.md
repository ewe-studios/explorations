# Version 1 · Account Settings

The Account Settings group contains 27 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Account Settings operation"]
```


```mermaid
flowchart TD
    N0_0["getFacebookPageInfo"] --> N0_1["Success 200"]
    N1_0["Other responses for getFacebookPageInfo"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getFacebookPageInfo

```text
GET /v1/accounts/{accountId}/facebook-page-info
Security  bearerAuth
Get a Facebook Page's public info
Returns the public info of the Page selected on a `facebook` account: about,
description, website, phone, emails and opening hours, as Meta returns them
from the Page node. Text fields the Page never filled come back as null.
Source  zernio-python/openapi.yaml:70390
path accountId  string
200  application/json FacebookPageInfo  The Page's public info
400    Invalid accountId, an account on another platform (`platform_not_supported`), or Meta refused the request (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account.
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateFacebookPageInfo

```text
PATCH /v1/accounts/{accountId}/facebook-page-info
Security  bearerAuth
Update a Facebook Page's public info
Updates the public info of the Page selected on a `facebook` account. Only the
fields in the body are sent to Meta, every other field keeps its value. Send an
empty string to clear a text field. Unknown fields are rejected with a 400.
Source  zernio-python/openapi.yaml:70441
path accountId  string
body  application/json {about?: string maxLength=100, description?: string, website?: string, phone?: string, emails?: array of string format="email", hours?: object}
200  application/json FacebookPageInfo  The Page's public info after the update
400    Invalid accountId, an empty body, an unknown or malformed field, an account on another platform (`platform_not_supported`), or Meta refused the value (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the edit (`platform_api_error`, for example a Page role that cannot edit the Page).
404    The account is not reachable by the caller (`account_not_found`).
409    The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getFacebookPageImages

```text
GET /v1/accounts/{accountId}/facebook-page-images
Security  bearerAuth
Get a Facebook Page's profile picture and cover
Returns the profile picture and cover photo of the Page selected on a `facebook`
account, as Meta returns them from the Page node. Image URLs are temporary
Facebook CDN links.
Source  zernio-python/openapi.yaml:70538
path accountId  string
200  application/json FacebookPageImages  The Page's profile picture and cover
400    Invalid accountId, an account on another platform (`platform_not_supported`), or Meta refused the request (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account.
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateFacebookPageImages

```text
PATCH /v1/accounts/{accountId}/facebook-page-images
Security  bearerAuth
Set a Facebook Page's profile picture or cover
Sets the profile picture, the cover photo, or both, of the Page selected on a
`facebook` account from public image URLs that Meta downloads. The cover is
uploaded as an unpublished Page photo, then set as the cover.
Source  zernio-python/openapi.yaml:70589
path accountId  string
body  application/json {pictureUrl?: string maxLength=2048 format="uri", coverUrl?: string maxLength=2048 format="uri"}
200  application/json FacebookPageImages  The Page's profile picture and cover after the update
400    Invalid accountId, an empty body, an unknown field or a URL that is not http(s), an account on another platform (`platform_not_supported`), or Meta refused the image (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the edit (`platform_api_error`, for example a Page role that cannot edit the Page).
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta accepted the cover image but returned no photo ID, so the cover was not changed (`platform_api_error`). Retry the request.
```

## listFacebookAlbums

```text
GET /v1/accounts/{accountId}/facebook-albums
Security  bearerAuth
List a Facebook Page's photo albums
Returns the photo albums of the Page selected on a `facebook` account, as Meta
returns them from the Page's `albums` edge.
Source  zernio-python/openapi.yaml:70665
path accountId  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string minLength=1 maxLength=1000
200  application/json {data: array of FacebookAlbum, nextCursor: ['string', 'null']}  One page of the Page's albums
400    Invalid accountId, limit or cursor, an account on another platform (`platform_not_supported`), or Meta refused the request (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the request (`platform_api_error`, for example a missing permission).
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listFacebookBlockedUsers

```text
GET /v1/accounts/{accountId}/facebook-blocked-users
Security  bearerAuth
List the people blocked on a Facebook Page
Returns the people blocked on the Page selected on a `facebook` account, as Meta
returns them from the Page's `blocked` edge.
Source  zernio-python/openapi.yaml:73697
path accountId  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string minLength=1 maxLength=1000
200  application/json {data: array of FacebookBlockedUser, nextCursor: ['string', 'null']}  One page of blocked people
400    Invalid accountId, limit or cursor, an account on another platform (`platform_not_supported`), or Meta refused the request (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the read (`platform_api_error`, for example a missing Page permission).
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## blockFacebookUser

```text
POST /v1/accounts/{accountId}/facebook-blocked-users
Security  bearerAuth
Block a person on a Facebook Page
Blocks one person on the Page selected on a `facebook` account. Send `psid` for a
Messenger contact (the participant id of a Facebook inbox conversation) or `userId`
for a page-scoped user id or a Page id, never both.
Source  zernio-python/openapi.yaml:73771
path accountId  string
body  application/json FacebookBlockedUserRef
200  application/json {id: string, blocked: boolean}  Meta's answer for the person
400    Invalid accountId, a body without exactly one numeric `psid` or `userId`, an account on another platform (`platform_not_supported`), or Meta refused the block (`platform_api_error`, for example a reblock too soon after unblocking or the block limit).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the block (`platform_api_error`, for example a missing Page permission).
404    The account is not reachable by the caller (`account_not_found`).
409    The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## unblockFacebookUser

```text
DELETE /v1/accounts/{accountId}/facebook-blocked-users
Security  bearerAuth
Unblock a person on a Facebook Page
Unblocks one person on the Page selected on a `facebook` account. Pass `psid` for a
Messenger contact or `userId` for a page-scoped user id or a Page id, never both.
Source  zernio-python/openapi.yaml:73853
path accountId  string
query psid?  string
query userId?  string
200  application/json {id: string, unblocked: boolean}  Meta's answer for the person
400    Invalid accountId, not exactly one numeric `psid` or `userId`, an account on another platform (`platform_not_supported`), or Meta refused the unblock (`platform_api_error`, for example an unknown id).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account.
404    The account is not reachable by the caller (`account_not_found`).
409    The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    The connection has no Facebook Page selected (`linked_account_required`). Select a Page or reconnect the account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getMessengerMenu

```text
GET /v1/accounts/{accountId}/messenger-menu
Security  bearerAuth
Get persistent menu
Get the persistent menu configuration for a Facebook Messenger or Instagram account. Instagram accounts connected through Facebook Login are read through their linked Page (Meta's `platform=instagram`), Instagram Login accounts through the Instagram API.
Source  zernio-python/openapi.yaml:85276
path accountId  string
200  application/json {data?: array of object}  Persistent menu configuration
400    Not a Facebook or Instagram account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setMessengerMenu

```text
PUT /v1/accounts/{accountId}/messenger-menu
Security  bearerAuth
Set persistent menu
Set the persistent menu for a Facebook Messenger or Instagram account. Max 3 top-level items, max 5 nested items.
Source  zernio-python/openapi.yaml:85305
path accountId  string
body  application/json {persistent_menu: array of object}
200    Menu set successfully
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    The page has no Get Started button. Set one with PUT /v1/accounts/{accountId}/messenger-get-started and retry.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteMessengerMenu

```text
DELETE /v1/accounts/{accountId}/messenger-menu
Security  bearerAuth
Delete persistent menu
Removes the persistent menu from this Facebook Messenger or Instagram account.
Source  zernio-python/openapi.yaml:85349
path accountId  string
200    Menu deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getMessengerGetStarted

```text
GET /v1/accounts/{accountId}/messenger-get-started
Security  bearerAuth
Get FB Get Started button
Get the Get Started button payload for a Facebook Messenger account. `data` is null when the page has none.
Source  zernio-python/openapi.yaml:85373
path accountId  string
200  application/json {data?: {payload?: string}}  Get Started button configuration
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setMessengerGetStarted

```text
PUT /v1/accounts/{accountId}/messenger-get-started
Security  bearerAuth
Set FB Get Started button
Set the Get Started button shown on a Facebook page's Messenger welcome screen. Meta requires it before a persistent menu can be set.
Source  zernio-python/openapi.yaml:85405
path accountId  string
body  application/json {payload: string minLength=1 maxLength=1000}
200  application/json {success?: boolean}  Get Started button set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteMessengerGetStarted

```text
DELETE /v1/accounts/{accountId}/messenger-get-started
Security  bearerAuth
Delete FB Get Started button
Remove the Get Started button. Meta refuses while a persistent menu is set, so delete the menu first.
Source  zernio-python/openapi.yaml:85454
path accountId  string
200  application/json {success?: boolean}  Get Started button deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    A persistent menu is still set. Delete it with DELETE /v1/accounts/{accountId}/messenger-menu first.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getMessengerGreeting

```text
GET /v1/accounts/{accountId}/messenger-greeting
Security  bearerAuth
Get FB greeting text
Get the greeting text a Facebook page shows on its Messenger welcome screen, one entry per locale. `data` is empty when the page has none.
Source  zernio-python/openapi.yaml:85490
path accountId  string
200  application/json {data?: array of MessengerGreeting}  Greeting locales
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setMessengerGreeting

```text
PUT /v1/accounts/{accountId}/messenger-greeting
Security  bearerAuth
Set FB greeting text
Set the greeting text on a Facebook page's Messenger welcome screen (Meta's `greeting` Messenger Profile field). One entry must use locale `default`; add more for other locales. Meta personalises `{{user_first_name}}`, `{{user_last_name}}` and `{{user_full_name}}`. Replaces every locale already set.
Source  zernio-python/openapi.yaml:85521
path accountId  string
body  application/json {greeting: array of MessengerGreeting minItems=1}
200  application/json {success?: boolean}  Greeting set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteMessengerGreeting

```text
DELETE /v1/accounts/{accountId}/messenger-greeting
Security  bearerAuth
Delete FB greeting text
Remove the greeting text from every locale.
Source  zernio-python/openapi.yaml:85567
path accountId  string
200  application/json {success?: boolean}  Greeting deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getMessengerIceBreakers

```text
GET /v1/accounts/{accountId}/messenger-ice-breakers
Security  bearerAuth
Get FB ice breakers
Get the ice breakers (FAQ questions shown when a person opens a new Messenger thread) for a Facebook page, one entry per locale. Instagram ice breakers live at /v1/accounts/{accountId}/instagram-ice-breakers.
Source  zernio-python/openapi.yaml:85598
path accountId  string
200  application/json {data?: array of MessengerIceBreakerLocale}  Ice breakers per locale
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setMessengerIceBreakers

```text
PUT /v1/accounts/{accountId}/messenger-ice-breakers
Security  bearerAuth
Set FB ice breakers
Set up to 4 ice breakers per locale for a Facebook page (Meta's `ice_breakers` Messenger Profile field). Replaces every locale already set.
Source  zernio-python/openapi.yaml:85629
path accountId  string
body  application/json {ice_breakers: array of MessengerIceBreakerLocale minItems=1}
200  application/json {success?: boolean}  Ice breakers set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteMessengerIceBreakers

```text
DELETE /v1/accounts/{accountId}/messenger-ice-breakers
Security  bearerAuth
Delete FB ice breakers
Remove the ice breakers from every locale.
Source  zernio-python/openapi.yaml:85682
path accountId  string
200  application/json {success?: boolean}  Ice breakers deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramIceBreakers

```text
GET /v1/accounts/{accountId}/instagram-ice-breakers
Security  bearerAuth
Get IG ice breakers
Get the ice breaker configuration for an Instagram account.
Source  zernio-python/openapi.yaml:85713
path accountId  string
200  application/json {data?: array of object}  Ice breaker configuration
400    Not an Instagram account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setInstagramIceBreakers

```text
PUT /v1/accounts/{accountId}/instagram-ice-breakers
Security  bearerAuth
Set IG ice breakers
Set ice breakers for an Instagram account. Max 4 ice breakers, question max 80 chars.
Source  zernio-python/openapi.yaml:85742
path accountId  string
body  application/json {ice_breakers: array of {question: string minLength=1 maxLength=80, payload: string minLength=1} minItems=1 maxItems=4}
200    Ice breakers set successfully
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteInstagramIceBreakers

```text
DELETE /v1/accounts/{accountId}/instagram-ice-breakers
Security  bearerAuth
Delete IG ice breakers
Removes the ice breaker questions from an Instagram account's Messenger experience.
Source  zernio-python/openapi.yaml:85783
path accountId  string
200    Ice breakers deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTelegramCommands

```text
GET /v1/accounts/{accountId}/telegram-commands
Security  bearerAuth
Get TG bot commands
Get the bot commands configuration for a Telegram account.
Source  zernio-python/openapi.yaml:85807
path accountId  string
200  application/json {data?: array of {command?: string minLength=1 maxLength=32, description?: string minLength=1 maxLength=256}}  Bot commands list
400    Not a Telegram account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setTelegramCommands

```text
PUT /v1/accounts/{accountId}/telegram-commands
Security  bearerAuth
Set TG bot commands
Set bot commands for a Telegram account.
Source  zernio-python/openapi.yaml:85842
path accountId  string
body  application/json {commands: array of {command: string minLength=1 maxLength=32, description: string minLength=1 maxLength=256} maxItems=100}
200    Commands set successfully
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteTelegramCommands

```text
DELETE /v1/accounts/{accountId}/telegram-commands
Security  bearerAuth
Delete TG bot commands
Clears all bot commands configured for a Telegram bot account.
Source  zernio-python/openapi.yaml:85882
path accountId  string
200    Commands deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWechatServerConfig

```text
GET /v1/accounts/{accountId}/wechat-server-config
Security  bearerAuth
Get WeChat server config
Returns the Server URL, Token and EncodingAESKey of a connected WeChat Official Account: the same values the connect response carries, for pasting into Server Configuration in the Official Accounts Platform (Safe mode). The AppSecret is never returned.
Source  zernio-python/openapi.yaml:85906
path accountId  string
200  application/json {server?: {url?: string format="uri", token?: string, encodingAESKey?: string, encryptionMode?: string enum=["safe"]}}  Server configuration
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Read-only team member, read-only API key or OAuth access token (code `insufficient_permissions`), or an API key without access to the account's profile.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Account Groups](07-account-groups.md)

Next · [Version 1 · Ad Accounts](09-ad-accounts.md)
