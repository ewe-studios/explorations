# Version 1 · Ad Audiences

The Ad Audiences group contains 10 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Audiences operation"]
```


```mermaid
flowchart TD
    N0_0["listMetaSavedAudiences"] --> N0_1["Success 200"]
    N1_0["Other responses for listMetaSavedAudiences"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listMetaSavedAudiences

```text
GET /v1/ads/saved-audiences
Security  bearerAuth
List Meta saved audiences
Lists the saved audiences of a Meta ad account, read live from Meta (`GET /act_X/saved_audiences`).
Source  zernio-python/openapi.yaml:117305
query accountId  string
query adAccountId  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
200  application/json {adAccountId?: string, data?: array of MetaSavedAudience, paging?: {after?: ['string', 'null']}}  Saved audiences
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
501    Only supported on Meta ad accounts (facebook/instagram).
429  MetaRateLimited  Meta throttled the request (code `rate_limited`, `platform: meta`). Every Meta throttle returns 429 here, even when Meta itself answers HTTP 400:
```

## getMetaSavedAudience

```text
GET /v1/ads/saved-audiences/{savedAudienceId}
Security  bearerAuth
Read a Meta saved audience
Reads one saved audience of a Meta ad account, including the targeting spec it holds.
Source  zernio-python/openapi.yaml:117354
path savedAudienceId  string
query accountId  string
query adAccountId  string
200  application/json {adAccountId?: string, savedAudience?: MetaSavedAudience}  Saved audience
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    The connection is unavailable, or the saved audience is not on this ad account (`resource_not_found`).
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta ad accounts (facebook/instagram).
```

## listAdAudiences

```text
GET /v1/ads/audiences
Security  bearerAuth
List custom audiences
Lists the custom audiences in an ad account so you can reuse them for targeting.
Source  zernio-python/openapi.yaml:130100
query accountId  string
query adAccountId  string
query platform?  string enum=["facebook", "instagram", "googleads", "tiktok", "tiktokads", "pinterest", "linkedin", "linkedinads", "twitter", "xads", "redditads", "snapchatads", "microsoftads"]
query type?  string enum=["customer_list", "company_list", "engagement", "meta_engagement", "website", "website_retargeting", "lookalike", "saved_targeting"]
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
400  BadRequest  Invalid request
200  application/json {audiences?: array of {id?: ['string', 'null'], accountId?: string, platformAudienceId?: string, name?: string, description?: string, type?: string enum=["customer_list", "company_list", "engagement", "meta_engagement", "tiktok_engagement", "pinterest_engagement", "website", "website_retargeting", "lookalike", "saved_targeting", "reddit_engagement", "third_party", "in_market"], spec?: anyOf(TargetingSpec, null), platform?: string, size?: integer, summary?: string, status?: string}, truncated?: boolean}  Audiences
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502  UpstreamFailure  The platform returned a server error.
422    The connection cannot list audiences, such as an inactive connection (code `ads_connection_required`) or a platform without audiences (code `feature_not_available`).
```

## createAdAudience

```text
POST /v1/ads/audiences
Security  bearerAuth
Create custom audience
Creates a custom audience from a customer list, website visitors, a lookalike, or people who engaged with your content.
Source  zernio-python/openapi.yaml:130182
body  application/json oneOf({stage?: boolean, accountId: string, adAccountId: string, name: string maxLength=255, description?: string, type: string enum=["customer_list", "company_list", "engagement", "meta_engagement", "tiktok_engagement", "pinterest_engagement", "website", "website_retargeting", "lookalike"], matchRules?: array of {matchType: string enum=["EXACT", "STARTS_WITH", "CONTAINS", "ENDS_WITH"], matchValue: string} minItems=1 maxItems=50, sourceType?: string enum=["VIDEO_ADS", "LEAD_GEN_FORMS", "ORGANIZATION_PAGES", "EVENT_PAGES", "SINGLE_IMAGE_ADS"], trigger?: string, lookbackDays?: integer enum=[30, 60, 90, 180, 365], engagementSources?: array of string minItems=1 maxItems=50, companies?: array of {name?: string maxLength=255, domain?: string maxLength=100, website?: string maxLength=100, linkedinPageUrl?: string} minItems=1 maxItems=300000, pixelId?: string, retentionDays?: anyOf(integer minimum=1 maximum=540, integer), engagementSource?: string enum=["page", "instagram", "video"], sourceId?: string, event?: string maxLength=100, sourceAudienceId?: string, country?: string, ratio?: number minimum=0.01 maximum=0.2, size?: string enum=["narrow", "balanced", "broad"], source?: string enum=["ads", "organic_video", "live_video", "business_account"], sourceIds?: array of string minItems=1 maxItems=50, identityId?: string, identityType?: string enum=["TT_USER", "BC_AUTH_TT"], identityAuthorizedBcId?: string, engagerType?: integer enum=[1, 2], engagementType?: string enum=["click", "save", "closeup", "comment", "like"], engagementDomains?: array of string, campaignIds?: array of string, adIds?: array of string, pinIds?: array of string, urlContains?: string, rule?: object, customerFileSource?: string}, {stage?: boolean, type: string enum=["saved_targeting"], accountId: string, name: string maxLength=255, description?: string, spec: allOf(TargetingSpec)})
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {audience?: object, message?: string}  Audience created
400    Missing required fields
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
422    The platform or connection cannot create this audience type (code `feature_not_available`, `param` names the field), or the connection needs reconnection.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdAudience

```text
GET /v1/ads/audiences/{audienceId}
Security  bearerAuth
Get audience details
Shows a custom audience's details, including its latest data from the ad platform when available.
Source  zernio-python/openapi.yaml:130458
path audienceId  string
200  application/json {audience?: object, platformData?: ['object', 'null']}  Audience details
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdAudience

```text
PUT /v1/ads/audiences/{audienceId}
Security  bearerAuth
Update an audience
Renames or redescribes an audience, replaces a saved targeting audience's rules, or changes the rules of a Google Ads website or combined list.
Source  zernio-python/openapi.yaml:130506
path audienceId  string
body  application/json {stage?: boolean, name?: string maxLength=255, description?: string, spec?: allOf(TargetingSpec), urlContains?: oneOf(string minLength=1 maxLength=100, array of string minLength=1 maxLength=100 maxItems=20, null), retentionDays?: ['integer', 'null'], combinedListRules?: array of {operator: string enum=["any", "all", "none"], userListIds: array of string minItems=1 maxItems=100} minItems=1 maxItems=10, membershipStatus?: string enum=["open", "closed"]}
200  application/json {audience?: object, message?: string}  Audience updated
400    Invalid body (no fields provided, malformed spec, spec on a platform audience), a Google list rule field on the wrong list type, member lists Google does not have (`details.errors`), or a rule Google refuses
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The audience has no platform counterpart to update, Google Ads keeps the user list read-only, a list rule field or `membershipStatus` was sent for a network other than Google Ads, or `urlContains` would drop conditions it cannot express (code `feature_not_available`)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Platform audience updates are only supported on Meta and Google Ads
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
```

## deleteAdAudience

```text
DELETE /v1/ads/audiences/{audienceId}
Security  bearerAuth
Delete custom audience
Removes a custom audience from its ad platform (archiving it where the platform does not delete).
Source  zernio-python/openapi.yaml:130641
query stage?  boolean
path audienceId  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {message?: string}  Audience deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The Google Ads user list is still used by a campaign, an ad group, an Audience or a combined list (code `audience_in_use`). `details.uses` lists the uses and `details.useCount` counts them.
422    The platform does not allow removing this audience through its API (Google lookalike lists), or refused the removal.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Google Ads did not answer the check for where the user list is used, so nothing was removed (code `platform_api_error`). Try again later.
```

## addUsersToAdAudience

```text
POST /v1/ads/audiences/{audienceId}/users
Security  bearerAuth
Add users to audience
Uploads people to a customer list audience. Send each match key in plaintext or already SHA-256 hashed (64 hex characters): plaintext is normalized and hashed server-side, a hash is sent as is. Max 10,000 users per request.
Source  zernio-python/openapi.yaml:130730
path audienceId  string
body  application/json {users: array of AudienceUploadUser minItems=1 maxItems=10000}
200  application/json {message?: string, numReceived?: integer, numInvalid?: integer}  Users added
400    Invalid input (malformed audienceId, empty users array, a user with no match key)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Audience is not a customer_list type or has no platform ID yet
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeUsersFromAdAudience

```text
DELETE /v1/ads/audiences/{audienceId}/users
Security  bearerAuth
Remove users from audience
Removes people from a customer list audience on Meta, Google Ads, TikTok, LinkedIn, Pinterest, X, Reddit, Snapchat or Microsoft Ads. Same body as
`POST /v1/ads/audiences/{audienceId}/users`: plaintext keys are normalized and SHA-256 hashed
exactly like an upload and hashed keys are sent as is, so a row removes the person it added.
Source  zernio-python/openapi.yaml:130835
path audienceId  string
body  application/json {users: array of AudienceUploadUser minItems=1 maxItems=10000}
200  application/json {message?: string, numReceived?: integer, numInvalid?: integer, invalidEntrySamples?: object}  Users removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The audience is not a customer_list, is on a network without member removal (code `feature_not_available`), or has no platform ID yet.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replaceAdAudienceCompanies

```text
POST /v1/ads/audiences/{audienceId}/companies
Security  bearerAuth
Replace audience companies
Upload the company rows of a LinkedIn `company_list` audience (account-based marketing). LinkedIn-only, every other platform returns 422.
Source  zernio-python/openapi.yaml:130913
path audienceId  string
body  application/json {stage?: boolean, companies: array of {name?: string maxLength=255, domain?: string maxLength=100, website?: string maxLength=100, linkedinPageUrl?: string} minItems=1 maxItems=300000}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {message?: string, numReceived?: integer}  Companies uploaded
400    Invalid input (malformed audienceId, empty companies array, a row with no identifier)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required. Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Audience is not a company_list type, is not on LinkedIn, or has no platform ID yet
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Accounts](09-ad-accounts.md)

Next · [Version 1 · Ad Campaign Results](11-ad-campaign-results.md)
