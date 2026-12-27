# Version 1 · Messaging Ads

The Messaging Ads group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Messaging Ads operation"]
```


```mermaid
flowchart TD
    N0_0["createMessagingAd"] --> N0_1["Success 202, 200, 201"]
    N1_0["Other responses for createMessagingAd"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createMessagingAd

```text
POST /v1/ads/messaging
Security  bearerAuth
Create messaging ad
Creates a Meta ad that opens a chat with you on WhatsApp, Messenger or Instagram Direct when someone taps it: a Click-to-Message ad (Click-to-WhatsApp, Click-to-Messenger, Click-to-Instagram Direct).
Source  zernio-python/openapi.yaml:136924
header Idempotency-Key?  string maxLength=255
body  application/json allOf(CtwaAdRequestBody, {destination?: string enum=["whatsapp", "messenger", "instagram_direct"], destinations?: array of string enum=["whatsapp", "messenger", "instagram_direct"] minItems=2 maxItems=3, preset?: string enum=["click_to_whatsapp"], optimizationGoal?: string enum=["CONVERSATIONS", "LEAD_GENERATION"], placementAssets?: allOf(MetaPlacementAssets), workflowId?: string, validateOnly?: boolean})
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json allOf(AdValidationResult, {ignoredFields?: array of string, warnings?: array of string})  `validateOnly: true` only. Meta accepted every node; nothing was created.
201  application/json oneOf(CtwaSingleResponse, CtwaMultiResponse)  Ad(s) created and submitted for review. The route shares its handler with
`POST /v1/ads/ctwa`, so the body is the same tagged union discriminated by
`adType`: `single` carries `{ adType, ad, message }`, and `multi` carries
`{ adType, ads, platformCampaignId, platformAdSetId, message }`.
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Returned with these codes:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    No Facebook Page resolved for the account
502    Meta accepted the request then failed to produce the media (upload session, chunk transfer, processing timeout, or a response with no image hash). Inspect `platformError.reason`.
```

## listAdPresets

```text
GET /v1/ads/presets
Security  bearerAuth
List ad presets
Lists the presets a Meta ad account and Facebook Page can run, in the order the dashboard offers them. Empty when none applies.
Source  zernio-python/openapi.yaml:137183
query accountId  string
query adAccountId  string
query pageId?  string
200  application/json {presets: array of {preset: string enum=["click_to_whatsapp"], destination: string enum=["whatsapp"], optimizationGoal: string enum=["CONVERSATIONS"], whatsappPhoneNumber: string, linkedBy: string enum=["page", "business"], welcomeMessage: {text: string, prefillText: string}}}  The presets, first one first. Empty when none applies.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    `ad_account_not_selected`: the connection has selected ad accounts and this one is not among them.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCallAd

```text
POST /v1/ads/call
Security  bearerAuth
Create Click-to-Call ad
Creates a Meta ad with a Call Now button that dials your phone number, optimized for quality calls.
Source  zernio-python/openapi.yaml:137272
header Idempotency-Key?  string maxLength=255
body  application/json allOf(CtwaAdRequestBody, {phoneNumber: string, linkUrl: string format="uri"})
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json AdValidationResult  `validateOnly: true` only. Meta accepted every node; nothing was created.
201  application/json oneOf(CtwaSingleResponse, CtwaMultiResponse)  Ad(s) created and submitted for review. The route shares its handler with
`POST /v1/ads/ctwa`, so the body is the same tagged union discriminated by
`adType`: `single` carries `{ adType, ad, message }`, and `multi` carries
`{ adType, ads, platformCampaignId, platformAdSetId, message }`.
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Returned with one of these codes:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    No Facebook Page resolved for the account
502    Meta accepted the request then failed to produce the media (upload session, chunk transfer, processing timeout, or a response with no image hash). Inspect `platformError.reason`.
```

## createCtwaAd

```text
POST /v1/ads/ctwa
Security  bearerAuth
Deprecated  true
Create CTWA ad (deprecated)
Deprecated: use POST /v1/ads/messaging with `destination: whatsapp`. This endpoint stays available for back-compat; no removal planned.
Source  zernio-python/openapi.yaml:137365
header Idempotency-Key?  string maxLength=255
body  application/json CtwaAdRequestBody
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json AdValidationResult  `validateOnly: true` only. Meta accepted every node; nothing was created.
201  application/json oneOf(CtwaSingleResponse, CtwaMultiResponse)  CTWA ad(s) created and submitted to Meta for review. Response is a
tagged union discriminated by `adType`:
400    Invalid body.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  MetaAdAccountWriteLimited  Meta only (code `rate_limited`). Meta puts a security hold lasting days (code 31, subcode 3858385, "Please authenticate your account") on ad accounts that receive bursts of ad writes, and it counts `validateOnly` checks as writes.
403    Forbidden. Also returned with these codes:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Page is not connected to a verified WhatsApp number, or code `ad_account_unusable` when Meta refuses writes on the ad account (see `ErrorResponse.details`).
502    Meta rejected the request (e.g. WABA business verification
missing). Inspect `platformError` for the upstream Meta payload.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Mentions](59-mentions.md)

Next · [Version 1 · Metrics](61-metrics.md)
