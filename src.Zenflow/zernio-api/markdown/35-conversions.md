# Version 1 · Conversions

The Conversions group contains 72 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Conversions operation"]
```


```mermaid
flowchart TD
    N0_0["testCustomEndpoint"] --> N0_1["Success 200"]
    N1_0["Other responses for testCustomEndpoint"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## testCustomEndpoint

```text
POST /v1/accounts/{accountId}/custom-endpoint/test
Security  bearerAuth
Send a test event to a custom endpoint
Posts one test event (`test: true`, `testCode: ZERNIO_TEST`) to a custom endpoint connection, signed like every delivery, and returns what the endpoint answered. Nothing is stored.
Source  zernio-python/openapi.yaml:67681
path accountId  string
200  application/json {delivered: boolean, statusCode: ['integer', 'null'], error?: string}  What the endpoint answered
400  BadRequest  Invalid request
401    Unauthorized, or the connection has no URL or signing secret (code reconnect_required).
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createFacebookDataset

```text
POST /v1/facebook/dataset
Security  bearerAuth
Get the Page dataset for Messenger events
Returns the dataset of a connected Facebook Page (Meta creates it the first time, a Page has one). Messenger
conversion events count only on this dataset: send them with `POST /v1/ads/conversions` using the Facebook Page
`accountId`, this `datasetId` as `destinationId`, `actionSource` `business_messaging` and `messaging.channel`
`messenger`.
Source  zernio-python/openapi.yaml:94773
body  application/json {accountId: string}
200  application/json {datasetId?: string}  The Page dataset
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Facebook account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The Page connection is missing `page_events`. Reconnect required
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Upstream Meta failure
```

## getConversionsQuality

```text
GET /v1/ads/conversions/quality
Security  bearerAuth
Get Event Match Quality
Shows how well your server-side conversion events match users, with event match quality and coverage for Meta or Pinterest.
Source  zernio-python/openapi.yaml:131007
query accountId  string
query destinationId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {platform?: string, rows?: array of {eventName?: string, compositeScore?: number, matchKeys?: array of {identifier?: string, coveragePercentage?: number}, eventCoveragePercentage?: number}}  Match-quality rows, one per event name.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
405    Platform does not expose Event Match Quality (neither Meta nor Pinterest).
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendConversions

```text
POST /v1/ads/conversions
Security  bearerAuth
Deprecated  true
Send conversion events to one destination (legacy)
Deprecated: use [`POST /v1/events`](https://docs.zernio.com/conversions/send-events) instead. It sends each event once to every saved destination or to the `destinations` you name, retries failures, stores the event and reports what each platform answered. [Move from the old Conversions API](https://docs.zernio.com/products/conversions-api/migrate-to-events) maps every field.
Source  zernio-python/openapi.yaml:131065
body  application/json {accountId: string, destinationId: string, events: array of ConversionEvent minItems=1 maxItems=1000, testCode?: string, consent?: allOf(EventConsent)}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["metaads", "googleads", "linkedinads", "tiktokads", "openaiads", "pinterestads", "redditads", "applovinads", "microsoftads", "xads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "googleanalytics", "klaviyo", "attentive", "impact", "awin", "campaignmanager360", "tradedeskads", "amazonads", "hubspot", "salesforce", "mailchimp", "customendpoint"], eventsReceived?: integer, eventsFailed?: integer, eventsDropped?: integer, warnings?: array of {code?: string enum=["consent_missing"], message?: string}, eventsQueued?: integer, queued?: array of {eventIndex?: integer, eventId?: string, message?: string, code?: oneOf(string, integer)}, drops?: array of ConsentDrop, failures?: array of {eventIndex?: integer, eventId?: string, message?: string, code?: oneOf(string, integer), field?: string, scope?: string enum=["event", "batch", "batch_rejected"], platformError?: object}, traceId?: string, platformMessages?: array of string, testCode?: ['string', 'null']}  Events processed. Inspect `eventsFailed` and `failures[]` to detect partial failure.
400    Invalid body (missing accountId/destinationId/events, malformed event shape, a `test_event_code` that is not a non-empty string, `testCode` and `test_event_code` with different values), or (Google Ads, param `destinationId`) the customer named in `destinationId` is not one of this connection's Google Ads accounts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    The account is not ready to receive conversions.
413  EventsBodyTooLarge  The request body is over 4 MB. Nothing was taken: split the events into smaller requests.
503    Zernio or the destination platform could not take the events right now, for example LinkedIn's token-level rate limit (600 requests a minute, 300k a day per token) with nothing left to queue. Send the same request again after `Retry-After`; the platform dedupes on `eventId`.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## adjustConversions

```text
POST /v1/ads/conversions/adjustments
Security  bearerAuth
Adjust uploaded conversions
Retracts, restates the value of, or enhances conversions you already sent to Google Ads, Impact or a Microsoft Ads offline conversion goal, for refunds or late customer data. To change Zernio's stored event too, and every platform at once, use `PATCH` or `DELETE /v1/events/{eventId}`.
Source  zernio-python/openapi.yaml:131427
body  application/json {accountId: string, destinationId: string, adjustments: array of {adjustmentType: string enum=["RETRACTION", "RESTATEMENT", "ENHANCEMENT"], adjustmentTime: number, orderId?: string, gclid?: string, conversionTime?: number, msclkid?: string, restatementValue?: number, currency?: string, user?: {email?: string, phone?: string}, userAgent?: string} minItems=1 maxItems=2000}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["googleads", "impact", "microsoftads"], adjustmentsReceived?: integer, adjustmentsFailed?: integer, failures?: array of {adjustmentIndex?: integer, message?: string, code?: oneOf(string, integer)}, traceId?: string}  Adjustments processed. Inspect `adjustmentsFailed` and `failures[]` for
partial failure (Google reports per-row errors via partial failure).
400    Invalid body, or a malformed adjustment (missing key, missing restatementValue for RESTATEMENT, missing identifiers for ENHANCEMENT), or (param `destinationId`) the customer named in `destinationId` is not one of this connection's Google Ads accounts.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Google Ads errors:
405    Conversion adjustments are only available for Google Ads (the account's platform is not `googleads`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listConversionActions

```text
GET /v1/ads/conversions/actions
Security  bearerAuth
List conversion actions
Lists the conversion actions in a Google Ads account, with the website tag snippets to install where available.
Source  zernio-python/openapi.yaml:131608
query accountId  string
query adAccountId?  string
query customerId?  string
query type?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {customerId?: string, actions?: array of ConversionAction, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  The resolved customer and its conversion actions.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Google Ads only. Two cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Conversion actions are only available for Google Ads (the account's platform is not `googleads`).
```

## createConversionAction

```text
POST /v1/ads/conversions/actions
Security  bearerAuth
Create conversion action
Creates a Google Ads conversion action: a website one counted by a tag on your site, or one counted from the conversions you send to Zernio.
Source  zernio-python/openapi.yaml:131691
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name: string minLength=1 maxLength=100, type: string enum=["WEBPAGE", "UPLOAD_CLICKS"], defaultValue?: number minimum=0, alwaysUseDefaultValue?: boolean, category?: string enum=["DEFAULT", "PAGE_VIEW", "PURCHASE", "SIGNUP", "DOWNLOAD", "ADD_TO_CART", "BEGIN_CHECKOUT", "SUBSCRIBE_PAID", "PHONE_CALL_LEAD", "IMPORTED_LEAD", "SUBMIT_LEAD_FORM", "BOOK_APPOINTMENT", "REQUEST_QUOTE", "GET_DIRECTIONS", "OUTBOUND_CLICK", "CONTACT", "ENGAGEMENT", "STORE_VISIT", "STORE_SALE", "QUALIFIED_LEAD", "CONVERTED_LEAD"], countingType?: string enum=["ONE_PER_CLICK", "MANY_PER_CLICK"], defaultCurrency?: string, clickThroughLookbackWindowDays?: integer minimum=1 maximum=90, viewThroughLookbackWindowDays?: integer minimum=1 maximum=30, primaryForGoal?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
201  application/json {action?: ConversionAction}  The created conversion action, with its tag snippets.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
422    Google Ads.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Conversion actions are only available for Google Ads (the account's platform is not `googleads`).
```

## listAdConversionGoals

```text
GET /v1/ads/conversions/goals
Security  bearerAuth
List account conversion goals
Lists a Google Ads account's default conversion goals, which ones are used for bidding, and the conversion actions in each.
Source  zernio-python/openapi.yaml:131801
query accountId  string
query adAccountId?  string
query customerId?  string
200  application/json {customerId?: string, goals?: array of GoogleCustomerConversionGoal, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Account conversion goals
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## updateAdConversionGoals

```text
PATCH /v1/ads/conversions/goals
Security  bearerAuth
Update account conversion goals
Turns bidding on or off for a Google Ads account's default conversion goals, which campaigns using account goals follow.
Source  zernio-python/openapi.yaml:131846
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, goals: array of GoogleBiddableGoalInput minItems=1 maxItems=100}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, goals?: array of GoogleCustomerConversionGoal}  Goals updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## updateConversionAction

```text
PATCH /v1/ads/conversions/actions/{actionId}
Security  bearerAuth
Update a conversion action's settings
Changes a Google Ads conversion action's settings, such as primary or secondary, counting, value and lookback windows, or removes or restores it.
Source  zernio-python/openapi.yaml:131903
path actionId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name?: string minLength=1 maxLength=100, status?: string enum=["ENABLED", "REMOVED"], defaultValue?: number minimum=0, alwaysUseDefaultValue?: boolean, category?: string enum=["DEFAULT", "PAGE_VIEW", "PURCHASE", "SIGNUP", "DOWNLOAD", "ADD_TO_CART", "BEGIN_CHECKOUT", "SUBSCRIBE_PAID", "PHONE_CALL_LEAD", "IMPORTED_LEAD", "SUBMIT_LEAD_FORM", "BOOK_APPOINTMENT", "REQUEST_QUOTE", "GET_DIRECTIONS", "OUTBOUND_CLICK", "CONTACT", "ENGAGEMENT", "STORE_VISIT", "STORE_SALE", "QUALIFIED_LEAD", "CONVERTED_LEAD"], countingType?: string enum=["ONE_PER_CLICK", "MANY_PER_CLICK"], defaultCurrency?: string, clickThroughLookbackWindowDays?: integer minimum=1 maximum=90, viewThroughLookbackWindowDays?: integer minimum=1 maximum=30, primaryForGoal?: boolean}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, action?: {id?: string, name?: string, status?: string, primaryForGoal?: boolean, category?: string, countingType?: string, defaultValue?: number, defaultCurrency?: string, alwaysUseDefaultValue?: boolean, clickThroughLookbackWindowDays?: integer, viewThroughLookbackWindowDays?: integer}}  Action updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## listCustomConversionGoals

```text
GET /v1/ads/conversions/custom-goals
Security  bearerAuth
List custom conversion goals
Lists the custom conversion goals in a Google Ads account, each a named set of conversion actions a campaign can bid on.
Source  zernio-python/openapi.yaml:131990
query accountId  string
query adAccountId?  string
query customerId?  string
200  application/json {customerId?: string, goals?: array of GoogleCustomConversionGoal, cachedAt?: ['string', 'null'] format="date-time", stale?: boolean}  Custom conversion goals
400  BadRequest  Invalid request
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## createCustomConversionGoal

```text
POST /v1/ads/conversions/custom-goals
Security  bearerAuth
Create a custom conversion goal
Creates a Google Ads custom conversion goal from a set of conversion actions, so a campaign can bid on just those.
Source  zernio-python/openapi.yaml:132028
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name: string minLength=1 maxLength=255, conversionActionIds: array of string minItems=1 maxItems=100}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
201  application/json {customerId?: string, id?: string, resourceName?: string}  Custom goal created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## updateCustomConversionGoal

```text
PATCH /v1/ads/conversions/custom-goals/{goalId}
Security  bearerAuth
Update a custom conversion goal
Renames a Google Ads custom conversion goal or replaces the conversion actions in it.
Source  zernio-python/openapi.yaml:132079
path goalId  string
body  application/json {stage?: boolean, accountId: string, adAccountId?: string, customerId?: string, name?: string minLength=1 maxLength=255, conversionActionIds?: array of string minItems=1 maxItems=100}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, goal?: GoogleCustomConversionGoal}  Custom goal updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Goal not found on this customer, or account unavailable
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## removeCustomConversionGoal

```text
DELETE /v1/ads/conversions/custom-goals/{goalId}
Security  bearerAuth
Remove a custom conversion goal
Deletes a Google Ads custom conversion goal; switch any campaigns using it to another goal first.
Source  zernio-python/openapi.yaml:132130
query stage?  boolean
path goalId  string
query accountId  string
query adAccountId?  string
query customerId?  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {customerId?: string, goalId?: string, removed?: boolean}  Custom goal removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    Goal not found on this customer, or account unavailable
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422  AdsConnectionUnusable  Code `ads_connection_required`: the ads connection cannot reach the ad network. For example a TikTok or X account has no Ads token, a Snapchat connection only sends conversions, or the Google user behind a Google Ads connection reaches no enabled customer account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only available on Google Ads accounts
```

## listEvents

```text
GET /v1/events
Security  bearerAuth
List stored events
Lists the conversion events stored by `POST /v1/events`, newest first: for one profile, or for every profile you can
access when `profileId` is omitted.
Source  zernio-python/openapi.yaml:132173
query profileId?  string
query limit?  integer default=50 minimum=1 maximum=200
query from?  string format="date-time"
query to?  string format="date-time"
query eventName?  string
query source?  string enum=["api", "relay", "hubspot", "meta_leads", "google_leads", "linkedin_leads", "tiktok_leads", "shopify", "woocommerce", "stripe", "paddle", "whop", "chargebee", "web", "salesforce", "gohighlevel", "postback", "form_leads", "agentic_order", "agent_conversation"]
query platform?  string
query deliveryStatus?  string enum=["sent", "failed"]
query fromAd?  boolean
query campaignId?  string
query cursor?  string
200  application/json {events?: array of allOf(StoredEvent, {deliveries?: array of {platform?: string, status?: string enum=["sent", "retrying", "failed", "dropped"], eventNameSent?: ['string', 'null']}}), nextCursor?: ['string', 'null']}  A page of stored events.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendEvents

```text
POST /v1/events
Security  bearerAuth
Send events to every destination
The recommended way to send conversions. Sends conversion events once and forwards them to every destination saved for the profile, ad platforms, CRMs and email, affiliate or custom endpoints alike (see `POST /v1/events/forwarding-rules`), or to the `destinations` given in the request.
Source  zernio-python/openapi.yaml:132277
header Idempotency-Key?  string maxLength=255
body  application/json {profileId: string, events: array of ConversionEvent minItems=1 maxItems=1000, destinations?: array of {accountId: string, destinationId: string} minItems=1 maxItems=20, consent?: allOf(EventConsent), testCode?: string, mode?: string enum=["sync", "async"] default="sync", source?: string enum=["sgtm"]}
200  application/json {eventsReceived?: integer, stored?: boolean, testCode?: ['string', 'null'], warnings?: array of EventSendWarning, destinations?: array of {accountId?: string, destinationId?: string, platform?: string enum=["metaads", "googleads", "linkedinads", "tiktokads", "openaiads", "pinterestads", "redditads", "applovinads", "microsoftads", "xads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "googleanalytics", "klaviyo", "attentive", "impact", "awin", "campaignmanager360", "tradedeskads", "amazonads", "hubspot", "salesforce", "mailchimp", "customendpoint"], eventsSent?: integer, eventsFailed?: integer, eventsDropped?: integer, drops?: array of ConsentDrop, eventsSkipped?: integer, skipped?: array of {eventIndex?: integer, eventId?: string, code?: string, message?: string}, failures?: array of {eventIndex?: integer, eventId?: string, message?: string, code?: oneOf(string, integer), field?: string, scope?: string enum=["event", "batch", "batch_rejected"], transient?: boolean, platformError?: object}, retryingEventIds?: array of string, processingRequests?: array of {requestId?: string, eventIds?: array of string}, error?: string, retrying?: boolean, traceId?: string, platformMessages?: array of string}, queuedDestinations?: integer}  Events processed. Check each destination for partial failure.
202  application/json {eventsReceived?: integer, stored?: boolean, queuedDestinations?: integer, destinations?: array of object maxItems=0, testCode?: ['string', 'null'], warnings?: array of EventSendWarning}  Stored and queued (`mode: async`). `destinations` is empty; follow each event on GET /v1/events/{eventId}.
400    Invalid body, including a `test_event_code` that is not a non-empty string, or `testCode` and `test_event_code` with different values (`param: test_event_code`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    - `idempotency_conflict`: a request with this Idempotency-Key is still in progress. Retry with the same key after `Retry-After` seconds; the retry answers the first request's result.
- `account_parked`: the account is parked. Unpark it in the dashboard or with `POST /v2/accounts/unpark`, then retry (https://docs.zernio.com/guides/connecting-accounts#parking).
413  EventsBodyTooLarge  The request body is over 4 MB. Nothing was taken: split the events into smaller requests.
422    `idempotency_key_reused`: this Idempotency-Key was already used with a different body. Use a new key for a new request.
429  EventQuotaExceeded  The request's events would go over the account's events-per-minute quota, shared by every API key of the billing account. Nothing was taken: send the same request again after `Retry-After`.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getConversionPaths

```text
GET /v1/events/paths
Security  bearerAuth
List the touch paths that lead to conversions
The most frequent sequences of touches people made before a conversion (sale, lead or another counted event) whose time falls in the range: ad clicks, tagged visits, search, referrals and earlier lead forms, oldest first.
Source  zernio-python/openapi.yaml:132493
query profileId?  string
query fromDate  string format="date"
query toDate  string format="date"
query limit?  integer default=10 minimum=1 maximum=50
200  application/json {fromDate: string format="date", toDate: string format="date", paths: array of {steps?: array of string, conversions?: integer, sales?: integer, revenue?: number, avgDays?: number}}  The paths, most frequent first.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSurveyAnswers

```text
GET /v1/events/survey
Security  bearerAuth
Get post-purchase survey answers
How buyers said they heard about the store, from the "How did you hear about us?" block on the Shopify thank-you page. Each answer comes with its orders and their revenue.
Source  zernio-python/openapi.yaml:132540
query profileId?  string
query fromDate  string format="date"
query toDate  string format="date"
query limit?  integer minimum=1 maximum=1000
200  application/json {fromDate: string format="date", toDate: string format="date", answers: array of {answer: string, orders: integer, revenue: number}, other?: {answers: integer, orders: integer, revenue: number}}  The answers, most given first.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLtvCohorts

```text
GET /v1/events/ltv
Security  bearerAuth
Get buyer cohorts by first purchase month and first channel
Buyers grouped by the month of their first purchase and the platform that first brought them, with their purchases added up over the year after (months 0, 1, 3, 6 and 12).
Source  zernio-python/openapi.yaml:132612
query profileId?  string
query fromMonth  string
query toMonth  string
200  application/json {fromMonth: string, toMonth: string, cohorts: array of {cohort?: string, channel?: string, currency?: string, customers?: integer, revenue?: {m0?: number, m1?: number, m3?: number, m6?: number, m12?: number}}}  The cohorts, newest first.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEventsAccuracy

```text
GET /v1/events/accuracy
Security  bearerAuth
Get delivery accuracy per destination
For each forwarding rule of a profile: what its destination received over a period, and how many of the profile's real sales reached it.
Source  zernio-python/openapi.yaml:132666
query profileId?  string
query period?  string enum=["today", "7d", "30d", "90d"] default="7d"
200  application/json {period?: string enum=["today", "7d", "30d", "90d"], destinations?: array of {ruleId?: string, profileId?: string, accountId?: string, platform?: string, accountName?: string, destinationId?: string, sales?: integer, sent?: integer, accepted?: integer, failed?: integer, retrying?: integer, notSent?: integer, accuracy?: ['number', 'null'], deliveries?: {events?: integer, accepted?: integer, failed?: integer, retrying?: integer}, match?: {events?: integer, identified?: integer, email?: integer, phone?: integer, externalId?: integer, clickId?: integer}, matchRate?: ['number', 'null'], failureReasons?: array of {code?: string, example?: string, events?: integer}}}  One entry per forwarding rule.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEventsOverview

```text
GET /v1/events/overview
Security  bearerAuth
Get today's tracking overview
How a profile's conversion tracking is doing today (UTC day): events stored, how many reached the ad platforms,
each forwarding rule's destination, each event source and, when the profile has a tracking site, the site's funnel.
Source  zernio-python/openapi.yaml:132755
query profileId?  string
200  application/json {today?: {conversions?: integer, value?: number, currency?: ['string', 'null'], sent?: integer, accepted?: integer, matched?: integer, counted?: integer}, platforms?: array of {profileId?: string, accountId?: string, platform?: string, accountName?: string, destinationName?: string, destinationId?: string, sentToday?: integer, failedToday?: integer, droppedToday?: {consentDenied?: integer, consentMissing?: integer, clickExpired?: integer, braidOnePerClick?: integer, invalid?: integer}, lastSentAt?: ['string', 'null'] format="date-time", lastEventName?: ['string', 'null'], lastError?: ['string', 'null'], fixUrl?: ['string', 'null'], warnings?: array of {code?: string enum=["consent_missing", "ad_account_not_selected", "invalid", "refused"], events?: integer, message?: string, fixUrl?: ['string', 'null']}}, sources?: array of {source?: string, label?: string, state?: string enum=["on", "available", "connect"], eventsToday?: integer, lastSeenAt?: ['string', 'null'] format="date-time"}, website?: {steps?: array of {name?: string, label?: string, count?: integer}, recovered?: integer, conversions?: integer, consented?: integer, visits?: integer, bots?: integer, serverPlatforms?: array of string}, sites?: array of {siteId?: string, profileId?: string, hitsToday?: integer, lastActiveOn?: ['string', 'null'] format="date", eventNamesLastWeek?: array of string, totals?: {today?: TrackingSitePeriodTotals, 7d?: TrackingSitePeriodTotals, 30d?: TrackingSitePeriodTotals}, sendsNowhere?: boolean}, eventNames?: array of {eventName?: string, serverSources?: array of string, fromWebsite?: boolean, websiteToday?: integer, serverToday?: integer}}  The profile's tracking overview.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEventsOverviewDaily

```text
GET /v1/events/overview/daily
Security  bearerAuth
Get daily tracking figures
The tracking figures of a period, day by day (UTC): events stored per event name, events sent to each ad platform and how many it accepted, the period's totals in the same shape as the overview's `today`, and how many website conversions each platform's browser pixel missed.
Source  zernio-python/openapi.yaml:132908
query profileId?  string
query period?  string enum=["today", "7d", "30d", "90d"] default="7d"
query eventName?  string maxLength=100
query sources?  string
query platform?  string maxLength=40
200  application/json {period?: string enum=["today", "7d", "30d", "90d"], totals?: {conversions?: integer, value?: number, valueSent?: number, currency?: ['string', 'null'], sent?: integer, accepted?: integer, matched?: integer, counted?: integer, fromAds?: integer}, days?: array of {day?: string format="date", conversions?: integer, sent?: integer, accepted?: integer, value?: number, valueSent?: number, fromAds?: integer, matched?: integer, byEvent?: object}, eventNames?: array of string, platforms?: array of {platform?: string, sent?: integer, accepted?: integer, days?: array of {day?: string format="date", sent?: integer, accepted?: integer}}, pixelMissed?: array of {platform?: string, conversions?: integer, missed?: integer, days?: array of {day?: string format="date", conversions?: integer, missed?: integer}}, breakdown?: {events?: array of {eventName?: string, conversions?: integer}, sources?: array of {source?: string, conversions?: integer}, campaigns?: array of {platform?: ['string', 'null'], campaignId?: ['string', 'null'], name?: ['string', 'null'], reason?: ['string', 'null'] enum=["not_from_an_ad", "campaign_not_found", null], conversions?: integer, value?: number}, assistants?: array of {assistant?: string, conversions?: integer, credit?: object}}, previous?: {totals?: object, days?: array of object, pixelMissed?: array of object}, duplicatesRemoved?: {repeatsNotSent?: integer, pixelCopiesMerged?: integer}}  The period's daily figures.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listEventNames

```text
GET /v1/events/names
Security  bearerAuth
List stored event names
The event names stored for a profile in the last 30 days, with how many events carry each, most used first.
It includes custom names, such as a site's own events, so you can filter `GET /v1/events` by `eventName`.
Source  zernio-python/openapi.yaml:133085
query profileId?  string
200  application/json {names?: array of {name?: string, events?: integer}}  The event names, up to 200.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEvent

```text
GET /v1/events/{eventId}
Security  bearerAuth
Get one stored event and its deliveries
Returns one stored event of a profile (the latest copy of it) and, for each destination it was forwarded to, the newest send: `sent`, `retrying` (failed for now and queued again), `failed` (final) or `dropped` (left out on purpose, `errorCode` says why).
Source  zernio-python/openapi.yaml:133128
path eventId  string
query profileId  string
200  application/json {event?: StoredEvent, deliveries?: array of {accountId?: string, destinationId?: string, platform?: ['string', 'null'] enum=["metaads", "googleads", "linkedinads", "tiktokads", "openaiads", "pinterestads", "redditads", "applovinads", "microsoftads", "xads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "googleanalytics", "klaviyo", "attentive", "impact", "awin", "campaignmanager360", "tradedeskads", "amazonads", "hubspot", "salesforce", "mailchimp", "customendpoint", null], status?: string enum=["sent", "retrying", "failed", "dropped"], attempt?: integer, error?: ['string', 'null'], errorCode?: ['string', 'null'], sentAt?: string format="date-time", valueSent?: ['number', 'null'], currencySent?: ['string', 'null'], eventNameSent?: ['string', 'null'], sentPayload?: ['object', 'null'], platformReply?: ['object', 'null']}, touches?: array of {at?: string format="date-time", kind?: string enum=["ad_click", "paid", "email", "social", "campaign", "organic_search", "ai_assistant", "referral", "lead_form", "event", "survey"], platform?: ['string', 'null'], adAccountId?: ['string', 'null'], campaignId?: ['string', 'null'], campaignName?: ['string', 'null'], detail?: {referrer?: string, page?: string, utmSource?: string, utmMedium?: string, utmCampaign?: string, eventName?: string, answer?: string}, credit?: object}, after?: array of {eventId?: string, eventName?: string, source?: string, eventTime?: string format="date-time", value?: ['number', 'null'], currency?: ['string', 'null']}}  The event and its deliveries.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## restateEvent

```text
PATCH /v1/events/{eventId}
Security  bearerAuth
Change a stored event's value
Changes the value of an event you already sent, for a partial refund or an upgrade. Send the corrected total, not a difference.
Source  zernio-python/openapi.yaml:133220
path eventId  string
body  application/json {profileId: string, value: number minimum=0, currency?: string}
200  application/json {eventId?: string, value?: number, destinations?: array of EventCorrection}  The event was restated. Check each destination.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## retractEvent

```text
DELETE /v1/events/{eventId}
Security  bearerAuth
Retract a stored event
Retracts an event you already sent, for a refund, a cancelled order or a lost deal. It stops counting in campaign results and ad rules.
Source  zernio-python/openapi.yaml:133270
path eventId  string
query profileId  string
200  application/json {eventId?: string, deleted?: boolean, destinations?: array of EventCorrection}  The event was retracted. Check each destination.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listEventDestinations

```text
GET /v1/events/destinations
Security  bearerAuth
Deprecated  true
List event destinations
The first name of `GET /v1/events/forwarding-rules`, which lists the same rules. It keeps working and answers under `destinations`.
Source  zernio-python/openapi.yaml:133314
query profileId?  string
200  application/json {destinations?: array of EventDestination}  Event destinations.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createEventDestination

```text
POST /v1/events/destinations
Security  bearerAuth
Deprecated  true
Add an event destination
The first name of `POST /v1/events/forwarding-rules`, which saves the same rule. It keeps working and answers under `destination`.
Source  zernio-python/openapi.yaml:133346
body  application/json {profileId: string, accountId: string, destinationId: string, eventNames?: array of string minItems=1 maxItems=50}
201  application/json {destination?: EventDestination}  Destination saved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The profile already sends events to this destination (code `invalid_resource_state`). `details.ruleId` (also `details.existingId`) is
that rule and `details.patchPath` the call that changes it, `PATCH /v1/events/forwarding-rules/{ruleId}`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteEventDestination

```text
DELETE /v1/events/destinations/{destinationId}
Security  bearerAuth
Deprecated  true
Remove an event destination
The first name of `DELETE /v1/events/forwarding-rules/{ruleId}`. `destinationId` here is the rule `id`, not the platform destination.
Source  zernio-python/openapi.yaml:133398
path destinationId  string
200  application/json {deleted?: boolean}  Destination removed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listForwardingRules

```text
GET /v1/events/forwarding-rules
Security  bearerAuth
List forwarding rules
Lists the forwarding rules of one profile, or of every profile you can access. A rule sends a profile's events to one ad platform destination.
Source  zernio-python/openapi.yaml:133429
query profileId?  string
200  application/json {forwardingRules?: array of ForwardingRule}  Forwarding rules.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createForwardingRule

```text
POST /v1/events/forwarding-rules
Security  bearerAuth
Add a forwarding rule
Saves where a profile's events go: every event sent to `POST /v1/events` for that profile is then forwarded to this destination.
Source  zernio-python/openapi.yaml:133460
body  application/json {profileId: string, accountId: string, destinationId: string, eventNames?: array of string minItems=1 maxItems=50, sources?: array of string enum=["api", "relay", "hubspot", "meta_leads", "google_leads", "linkedin_leads", "tiktok_leads", "shopify", "woocommerce", "stripe", "paddle", "whop", "chargebee", "web", "salesforce", "gohighlevel", "postback", "form_leads", "agentic_order", "agent_conversation"] minItems=1, eventNameMap?: ForwardingRuleEventNameMap, valueOverride?: ForwardingRuleValueOverride, valueCondition?: ForwardingRuleValueCondition, eventValues?: ForwardingRuleEventValues, agentPolicy?: ForwardingRuleAgentPolicy, agentEventName?: string minLength=1 maxLength=100, apiSecret?: string maxLength=200}
201  application/json {forwardingRule?: ForwardingRule}  Rule saved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The profile already forwards events to this destination (code `invalid_resource_state`). `details.ruleId` (also `details.existingId`) is
that rule and `details.patchPath` the call that changes it, such as `PATCH /v1/events/forwarding-rules/{ruleId}`; the message ends with
`Already exists: PATCH /v1/events/forwarding-rules/{ruleId}.`
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateForwardingRule

```text
PATCH /v1/events/forwarding-rules/{ruleId}
Security  bearerAuth
Update a forwarding rule
Changes the fields you send and keeps the others. Send `eventNameMap: null` to stop renaming, `valueOverride: { "mode": "original" }` to send the event's own value again, and `valueCondition: null` to forward whatever the value. `eventValues` replaces the whole map; `null` or `{}` clears it.
Source  zernio-python/openapi.yaml:133536
path ruleId  string
body  application/json {apiSecret?: string maxLength=200, eventNameMap?: oneOf(ForwardingRuleEventNameMap, null), valueOverride?: ForwardingRuleValueOverride, valueCondition?: oneOf(ForwardingRuleValueCondition, null), eventValues?: oneOf(ForwardingRuleEventValues, null), agentPolicy?: oneOf(ForwardingRuleAgentPolicy, null), agentEventName?: ['string', 'null'] minLength=1 maxLength=100}
200  application/json {forwardingRule?: ForwardingRule}  Rule saved.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteForwardingRule

```text
DELETE /v1/events/forwarding-rules/{ruleId}
Security  bearerAuth
Remove a forwarding rule
Stops forwarding events to this rule's destination. Events already sent are not affected.
Source  zernio-python/openapi.yaml:133602
path ruleId  string
200  application/json {deleted?: boolean}  Rule removed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTrackingSites

```text
GET /v1/tracking-sites
Security  bearerAuth
List tracking sites
The websites whose visits and conversions Zernio collects, newest first. Pass `profileId` to list one profile's sites.
Source  zernio-python/openapi.yaml:133633
query profileId?  string
query trackingStatus?  string enum=["tag_not_installed", "ready", "choose_ad_account", "no_ad_account_linked"]
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
200  application/json {sites?: array of TrackingSite, pagination?: {nextCursor?: ['string', 'null']}}  One page of sites.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createTrackingSite

```text
POST /v1/tracking-sites
Security  bearerAuth
Turn on server-side tracking for a website
Creates a tracking site. With `storeAccountId`, Zernio installs its tag on the connected Shopify, WordPress, Wix or Webflow site. A WordPress site needs no WooCommerce.
Source  zernio-python/openapi.yaml:133677
header Idempotency-Key  string maxLength=255
body  application/json oneOf({profileId: string, storeAccountId: string, url?: string format="uri", tagManagerContainer?: string, adAccounts?: TrackingSiteAdAccounts}, {profileId: string, url: string format="uri", adAccounts?: TrackingSiteAdAccounts})
201  application/json {site?: TrackingSite}  Site created.
400    Invalid body, an unsupported store (code `store_not_supported`), a store with no known address (code `store_url_unknown`), or a `url` no tag can run on (code `invalid_field_value`): a shared platform page (google.com, claude.ai), an example domain, an IP or nip.io host, or a domain with no DNS record.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The profile or store is not in your workspace, or an entry of `adAccounts` names an ad account or destination the profile does not have (`param` names the entry, such as `adAccounts.0.adAccountId`).
409    - The store already has a site (code `store_already_tracked`, with `details.siteId`).
- The workspace already tracks the `url` with another site, profile or install method (code `site_already_tracked`, with `details.siteId` when the caller can see it).
- The Tag Manager container already publishes another site (code `invalid_resource_state`, `param: tagManagerContainer`, with `details.siteId` when it is yours).
- The store or an ad account in `adAccounts` must be reconnected (code `reconnect_required`).
- An ad account in `adAccounts` has no destination Zernio can use or create (code `invalid_resource_state`).
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTrackingSite

```text
GET /v1/tracking-sites/{siteId}
Security  bearerAuth
Get a tracking site
One site, with its snippet, its custom subdomain and the latest result of each setup check.
Source  zernio-python/openapi.yaml:133789
path siteId  string
200  application/json {site?: TrackingSite}  The site.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateTrackingSite

```text
PATCH /v1/tracking-sites/{siteId}
Security  bearerAuth
Update a tracking site
Changes the site's name, domains, consent mode, custom subdomain or own-domain path. Send at least one field.
Source  zernio-python/openapi.yaml:133822
path siteId  string
body  application/json {name?: string minLength=1 maxLength=200, pixels?: array of TrackingSitePixel maxItems=20, consentModeBridge?: boolean, domains?: array of string minItems=1 maxItems=20, consentMode?: TrackingSiteConsentMode, destinationsMode?: string enum=["auto", "manual"], conversionValue?: string enum=["revenue", "profit"], customEvents?: array of {name: string minLength=1 maxLength=64, as: string minLength=1 maxLength=64, conversion: boolean} maxItems=50, captureLeads?: boolean, captureWidgets?: boolean, linksOnly?: boolean, customHostname?: ['string', 'null'] maxLength=253, proxyPath?: ['string', 'null'], googleTagIds?: array of string maxItems=10}
200  application/json {site?: TrackingSite}  The updated site.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Another site already uses this subdomain (code `custom_hostname_taken`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The subdomain could not be registered for now (code `provider_unavailable`). Try again.
```

## deleteTrackingSite

```text
DELETE /v1/tracking-sites/{siteId}
Security  bearerAuth
Delete a tracking site
Stops collecting at once, removes the tag from the connected store and releases the custom subdomain. Events already stored are kept.
Source  zernio-python/openapi.yaml:133933
path siteId  string
204    Site deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rotateTrackingSiteKey

```text
POST /v1/tracking-sites/{siteId}/rotate-key
Security  bearerAuth
Rotate a tracking site's key
Issues a new `siteKey`. The old key keeps working for 7 days, so update the snippet on your site within that time.
Source  zernio-python/openapi.yaml:133952
path siteId  string
header Idempotency-Key  string maxLength=255
200  application/json {site?: TrackingSite}  The site with its new key and snippet.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkTrackingSiteProxy

```text
POST /v1/tracking-sites/{siteId}/proxy-check
Security  bearerAuth
Check a tracking site's own-domain path
Loads `https://<first domain><proxyPath>/z.js` from Zernio's servers and records whether your proxy serves the tag, signed, in `proxy.status`. Once `verified`, cookies come from your own domain and Safari keeps them; a connected Tag Manager container moves to the path. Also runs after `proxyPath` changes.
Source  zernio-python/openapi.yaml:133988
path siteId  string
200  application/json {site?: TrackingSite}  The site with `proxy.status` updated. `proxy` is null when the site has no `proxyPath`.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkTrackingSiteTag

```text
POST /v1/tracking-sites/{siteId}/tag-check
Security  bearerAuth
Check the tag on a tracking site's homepage
Loads `https://<first domain>/` from Zernio's servers and says whether the site's tag is on it, before any visit arrives.
Source  zernio-python/openapi.yaml:134018
path siteId  string
200  application/json {result: string enum=["tag", "tag-manager", "store-pixel", "missing", "unreachable"], url: string, form: ['string', 'null'] enum=["script", "own-path", "own-subdomain", "app", null], failure: {reason: string enum=["status", "timeout", "off-site-redirect", "unreachable"], status: ['integer', 'null'], redirectHost: ['string', 'null']}, tagManagerIds: array of string, publishedContainers?: array of {id: string, holdsTag: ['boolean', 'null']}, platform: ['string', 'null']}  What the homepage shows.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getTrackingSiteDnsSetup

```text
GET /v1/tracking-sites/{siteId}/dns-setup
Security  bearerAuth
Get a one-click DNS setup link for a tracking site
Where the site's owner approves the `customHostname` DNS record at their DNS provider in one click (Domain Connect), instead of adding it by hand.
Source  zernio-python/openapi.yaml:134094
path siteId  string
200  application/json oneOf({supported: boolean, applyUrl: string format="uri", providerName: string}, {supported: boolean})  The link, or `supported` false.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkTrackingSiteHostname

```text
POST /v1/tracking-sites/{siteId}/hostname-check
Security  bearerAuth
Check a tracking site's custom subdomain now
Runs the hourly check of the site's `customHostname` at once, so a DNS record just added shows without the wait. When the hostname is pending and its record is now in place, it becomes `active`. Otherwise the site is returned as it is.
Source  zernio-python/openapi.yaml:134141
path siteId  string
200  application/json {site?: TrackingSite}  The site with its hostname status and checks.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## installTrackingSiteWithTagManager

```text
POST /v1/tracking-sites/{siteId}/tag-manager
Security  bearerAuth
Install a tracking site's tag through Google Tag Manager
Moves a site whose line is pasted by hand onto a Google Tag Manager container, which then publishes the site's tag. The site keeps its `siteKey`, its forwarding rules and its settings.
Source  zernio-python/openapi.yaml:134175
path siteId  string
body  application/json {storeAccountId: string, tagManagerContainer: string}
200  application/json {site?: TrackingSite}  The site, now installed through the container.
400    Invalid body, or `storeAccountId` is not a Google Tag Manager connection.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`), or no such connection on the site's profile (code `account_not_found`).
409    The site is not pasted by hand (a store or Tag Manager site is installed by its app), the container already holds another Zernio site (`details.siteId` when it is yours), the connection already has a site (code `store_already_tracked`), or it needs reconnecting (code `reconnect_required`).
422    The connection cannot edit that container. List the ones it can with `GET /v1/tracking-sites/tag-manager-containers`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## retryTrackingSiteInstall

```text
POST /v1/tracking-sites/{siteId}/retry-install
Security  bearerAuth
Retry a tracking site's tag install
Runs again the install of a store's or a Google Tag Manager container's tag when it failed, or when it has been pending for over 10 minutes without a result. A site whose install is fine or still running is returned as it is, so a repeated call is safe.
Source  zernio-python/openapi.yaml:134240
path siteId  string
200  application/json {site?: TrackingSite}  The site with its checks. The install runs in the background; read the site again for its result.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`), or its store connection is gone (code `account_not_found`).
409    The site's line is pasted by hand (code `invalid_resource_state`), or its store needs reconnecting (code `reconnect_required`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendTrackingSiteInstallEmail

```text
POST /v1/tracking-sites/{siteId}/install-email
Security  bearerAuth
Email a tracking site's install line
Emails the site's snippet, the domain it goes on and a link to the install guide to whoever edits the website, such as a developer or agency.
Source  zernio-python/openapi.yaml:134282
path siteId  string
body  application/json {to: string maxLength=320 format="email", platform?: string enum=["shopify", "wix", "webflow", "squarespace", "framer", "highlevel", "nextjs", "wordpress", "lovable", "vite"]}
200  application/json {sent: boolean}  Email sent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429    Too many install emails for this site or team (code `rate_limited`), or this API key's request limit is spent.
```

## listTrackingSiteRecentHits

```text
GET /v1/tracking-sites/{siteId}/recent-hits
Security  bearerAuth
List a tracking site's latest hits
The latest 50 hits the site sent in the last 30 minutes, newest first: a live view to confirm the tag works and which events and pixels fire.
Source  zernio-python/openapi.yaml:134341
path siteId  string
200  application/json {hits: array of {id: string, receivedAt: string format="date-time", eventName: string, pagePath: string, pixels: array of string, adStorage: boolean, bot: boolean, unmapped: boolean} maxItems=50}  The hits.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTrackingSiteSeenEvents

```text
GET /v1/tracking-sites/{siteId}/seen-events
Security  bearerAuth
List unmapped events seen on a tracking site
Event names the site sent in the last 7 days that are not mapped to a conversion, such as dataLayer events a Tag Manager setup pushes: up to 100, most hits first, bots left out. Names already in the site's `customEvents` are left out.
Source  zernio-python/openapi.yaml:134393
path siteId  string
200  application/json {events: array of {name: string, hits: integer, lastSeenAt: string format="date-time"} maxItems=100}  The event names.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTrackingSiteAdClicks

```text
GET /v1/tracking-sites/{siteId}/ad-clicks
Security  bearerAuth
List a tracking site's ad clicks by platform
Landings on the site from ad clicks in the last 7 days, by the platform the click id names (an ad platform such as `google` or `meta`, or an affiliate network such as `impact`), most first.
Source  zernio-python/openapi.yaml:134440
path siteId  string
200  application/json {adClicks: array of {platform: string, landings: integer}}  Landings by platform.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No site with this id in your workspace (code `tracking_site_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTrackingSiteAdAccounts

```text
GET /v1/tracking-sites/ad-accounts
Security  bearerAuth
List a profile's ad accounts that can receive conversions
Every ad account on the profile's connected ad platforms that can receive conversions, with the destinations (pixels, conversion actions, event sets) it can send to and the forwarding rules that already link it.
Source  zernio-python/openapi.yaml:134485
query profileId  string
200  application/json {adAccounts: array of {accountId: string, platform: string, adAccountId: ['string', 'null'], name: ['string', 'null'], destinations: array of {id: string, name: string, type?: string, status?: string enum=["active", "inactive"]}, canCreate: boolean, picked: boolean, error?: string, deliveryProblem?: string, rules: array of {id: string, destinationId: string, eventNames: array of string, sources: array of string, siteIds: array of string, eventValues: oneOf(ForwardingRuleEventValues, null), excludedUserFields?: oneOf(ForwardingRuleExcludedUserFields, null), eventNameMap?: ['object', 'null'], valueCondition?: oneOf(ForwardingRuleValueCondition, null), valueOverride?: ForwardingRuleValueOverride}}}  The ad accounts.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No profile with this id in your workspace (code `profile_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## linkTrackingSiteAdAccount

```text
POST /v1/tracking-sites/ad-accounts/link
Security  bearerAuth
Send a profile's conversions to an ad account
Creates a forwarding rule that sends the profile's conversions to one ad account: to `destinationId` when given, else its purchase destination, else a purchase destination Zernio creates for it (always created with `newDestination: true`).
Source  zernio-python/openapi.yaml:134574
body  application/json {profileId: string, accountId: string, adAccountId: ['string', 'null'] minLength=1 maxLength=100, destinationId?: string minLength=1 maxLength=200, newDestination?: boolean, replaceRuleId?: string, eventNames?: array of string minLength=1 maxLength=100 minItems=1 maxItems=50, sources?: array of string enum=["api", "relay", "hubspot", "meta_leads", "google_leads", "linkedin_leads", "tiktok_leads", "shopify", "woocommerce", "stripe", "paddle", "whop", "chargebee", "web", "salesforce", "gohighlevel", "postback", "form_leads", "agentic_order", "agent_conversation"] minItems=1, siteIds?: array of string minItems=1 maxItems=100, webEventNames?: array of string minLength=1 maxLength=100 minItems=1 maxItems=50, eventValues?: oneOf(ForwardingRuleEventValues, null), excludedUserFields?: oneOf(ForwardingRuleExcludedUserFields, null)}
201  application/json {ruleId: string, destination: {id: string, name: string, type?: string, status?: string enum=["active", "inactive"]}, trackingTagProblem?: string}  The rule.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No such profile (code `profile_not_found`), ad account on the connection (code `account_not_found`), destination on the ad account, or a site in `siteIds` not on the profile.
409    Zernio could not read the ad account (code `reconnect_required`), or the ad account has no destination and Zernio cannot create one on its platform (code `invalid_resource_state`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listTagManagerContainers

```text
GET /v1/tracking-sites/tag-manager-containers
Security  bearerAuth
List Google Tag Manager containers
The web containers a Google Tag Manager connection on the profile can edit, to choose where a site's tag goes (`tagManagerContainer` on `POST /v1/tracking-sites` or `POST /v1/tracking-sites/{siteId}/tag-manager`).
Source  zernio-python/openapi.yaml:134676
query profileId  string
query accountId  string
200  application/json {containers: array of {path: string, accountName: string, name: string, publicId: string}}  The containers.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No such profile in your workspace (code `profile_not_found`), or no Google Tag Manager connection with this id on it (code `account_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdConversionDestinations

```text
GET /v1/ads/conversions/destinations
Security  bearerAuth
List conversion destinations
Lists where an ad account can receive conversion events (pixels, conversion actions or rules), so you know where to send them.
Source  zernio-python/openapi.yaml:135104
query accountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["metaads", "googleads", "linkedinads", "tiktokads", "openaiads", "pinterestads", "redditads", "applovinads", "microsoftads", "xads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "googleanalytics", "klaviyo", "attentive", "impact", "awin", "campaignmanager360", "tradedeskads", "amazonads", "hubspot", "salesforce", "mailchimp", "customendpoint"], destinations?: array of {id?: string, name?: string, type?: string, status?: string enum=["active", "inactive"], adAccountId?: string, conversionEvents?: array of {id?: string, name?: string, eventType?: ['string', 'null'], customEventName?: ['string', 'null'], archived?: boolean, optimizable?: boolean}}}  Destinations listed
400    Account's platform is not supported by the Conversions API.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing),
OR (for LinkedIn) the connected account lacks the `rw_conversions` scope and must be reconnected.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    LinkedIn rate limit hit. Retry with backoff.
```

## createAdConversionDestination

```text
POST /v1/ads/conversions/destinations
Security  bearerAuth
Create a conversion destination
Creates a new place to send conversion events: a Google Ads conversion action or a LinkedIn conversion rule.
Source  zernio-python/openapi.yaml:135250
body  application/json {accountId: string, adAccountId: string, name: string maxLength=255, type: string, attributionType?: string enum=["LAST_TOUCH_BY_CAMPAIGN", "LAST_TOUCH_BY_CONVERSION"], postClickAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], viewThroughAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], valueType?: string enum=["DYNAMIC", "FIXED", "NO_VALUE"], value?: {currencyCode: string minLength=3 maxLength=3, amount: string}, autoAssociationType?: string enum=["ALL_CAMPAIGNS", "OBJECTIVE_BASED", "NONE"] default="ALL_CAMPAIGNS", countingType?: string enum=["MANY_PER_CLICK", "ONE_PER_CLICK"], primaryForGoal?: boolean}
201  application/json {platform?: string enum=["linkedinads", "googleads"], destination?: ConversionDestination}  Destination created
400    Invalid body or platform validation failure.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the connected LinkedIn account lacks the `rw_conversions` scope (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support destination creation.
409    Conflict. One of:
422    Google Ads connection not usable.
429    Rate limit hit. Retry with backoff.
```

## getAdConversionDestination

```text
GET /v1/ads/conversions/destinations/{destinationId}
Security  bearerAuth
Get a conversion destination
Shows one LinkedIn conversion rule with its full settings.
Source  zernio-python/openapi.yaml:135448
query accountId  string
path destinationId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], destination?: ConversionDestination}  Destination fetched
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support fetching a single destination.
429    LinkedIn rate limit hit. Retry with backoff.
```

## updateAdConversionDestination

```text
PATCH /v1/ads/conversions/destinations/{destinationId}
Security  bearerAuth
Update a conversion destination
Changes a LinkedIn conversion rule's name, value, attribution windows, or turns it on or off.
Source  zernio-python/openapi.yaml:135491
path destinationId  string
body  application/json {accountId: string, adAccountId: string, name?: string maxLength=255, enabled?: boolean, attributionType?: string enum=["LAST_TOUCH_BY_CAMPAIGN", "LAST_TOUCH_BY_CONVERSION"], postClickAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], viewThroughAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], valueType?: string enum=["DYNAMIC", "FIXED", "NO_VALUE"], value?: {currencyCode?: string, amount?: string}}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], destination?: ConversionDestination}  Destination updated (re-fetched canonical state)
400    Invalid body or LinkedIn validation failure.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support updating destinations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## deleteAdConversionDestination

```text
DELETE /v1/ads/conversions/destinations/{destinationId}
Security  bearerAuth
Delete a conversion destination
Disables a LinkedIn conversion rule, which is how LinkedIn deletes it; the rule can still be read afterwards.
Source  zernio-python/openapi.yaml:135573
query accountId  string
path destinationId  string
query adAccountId?  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
204    Soft-deleted.
400    adAccountId missing, or accountId is not a valid id.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support deleting destinations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## listAdConversionAssociations

```text
GET /v1/ads/conversions/destinations/{destinationId}/associations
Security  bearerAuth
List associated campaigns
Lists the LinkedIn campaigns that track a conversion rule, so you can spot newer campaigns that still need linking.
Source  zernio-python/openapi.yaml:135613
query accountId  string
path destinationId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], associations?: array of {campaignId?: string, conversionId?: string, associatedAt?: integer}}  Associations listed
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support associations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## addAdConversionAssociations

```text
POST /v1/ads/conversions/destinations/{destinationId}/associations
Security  bearerAuth
Associate campaigns
Links campaigns to a LinkedIn conversion rule so they track it, reporting which links succeeded or failed.
Source  zernio-python/openapi.yaml:135663
path destinationId  string
body  application/json {accountId: string, adAccountId: string, campaignIds: array of string minItems=1 maxItems=100}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], succeeded?: array of string, failed?: array of {campaignId?: string, reason?: string}}  Per-campaign batch result. Status is 200 even when some rows
failed. Inspect `failed[]` for details. Inputs that fail local
URN validation are bucketed into `failed` without ever hitting
LinkedIn.
400    Invalid body.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support associations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## removeAdConversionAssociations

```text
DELETE /v1/ads/conversions/destinations/{destinationId}/associations
Security  bearerAuth
Remove associated campaigns
Unlinks campaigns from a LinkedIn conversion rule so they stop tracking it.
Source  zernio-python/openapi.yaml:135732
query accountId  string
path destinationId  string
query adAccountId  string
query campaignIds  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], succeeded?: array of string, failed?: array of {campaignId?: string, reason?: string}}  Per-campaign batch result. Status is 200 even when some rows
failed. Inspect `failed[]` for details.
400    Validation error: missing `adAccountId` or `campaignIds`,
campaignIds exceeds 100 entries per request, or `accountId` is not
a valid id.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support associations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## getAdConversionMetrics

```text
GET /v1/ads/conversions/destinations/{destinationId}/metrics
Security  bearerAuth
Get attribution metrics
Shows the conversions an ad network credited to a destination over time, bucketed by date.
Source  zernio-python/openapi.yaml:135794
query accountId  string
path destinationId  string
query adAccountId  string
query startDate  string
query endDate?  string
query granularity?  string enum=["ALL", "DAILY", "MONTHLY", "YEARLY"] default="DAILY"
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads", "googleads"], granularity?: string enum=["ALL", "DAILY", "MONTHLY", "YEARLY"], rows?: array of {start?: string, end?: string, metrics?: object}}  Metrics rows
400    Validation error or invalid date range.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support metrics readback.
429    Platform analytics rate limit hit.
```

## listAdCustomConversions

```text
GET /v1/ads/conversions/custom-conversions
Security  bearerAuth
List custom conversions
Lists a Meta ad account's custom conversions, including archived ones.
Source  zernio-python/openapi.yaml:135866
query accountId  string
query adAccountId  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, data?: array of CustomConversion}  Custom conversions
400    Invalid input, or Meta rejected the query
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required, or the token lacks the ads permissions.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502  UpstreamFailure  The platform returned a server error.
```

## createAdCustomConversion

```text
POST /v1/ads/conversions/custom-conversions
Security  bearerAuth
Create custom conversion
Creates a Meta custom conversion for ads to optimise toward, reusing an existing one with the same name and pixel.
Source  zernio-python/openapi.yaml:135902
body  application/json {accountId: string, adAccountId: string, name: string maxLength=255, pixelId: string, customEventType: string, rule: object}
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

## listConversionDestinations

```text
GET /v1/accounts/{accountId}/conversion-destinations
Security  bearerAuth
Deprecated  true
List conversion destinations
The first path of `GET /v1/ads/conversions/destinations` (`listAdConversionDestinations`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:135960
path accountId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["metaads", "googleads", "linkedinads", "tiktokads", "openaiads", "pinterestads", "redditads", "applovinads", "microsoftads", "xads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "googleanalytics", "klaviyo", "attentive", "impact", "awin", "campaignmanager360", "tradedeskads", "amazonads", "hubspot", "salesforce", "mailchimp", "customendpoint"], destinations?: array of {id?: string, name?: string, type?: string, status?: string enum=["active", "inactive"], adAccountId?: string, conversionEvents?: array of {id?: string, name?: string, eventType?: ['string', 'null'], customEventName?: ['string', 'null'], archived?: boolean, optimizable?: boolean}}}  Destinations listed
400    Account's platform is not supported by the Conversions API.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing),
OR (for LinkedIn) the connected account lacks the `rw_conversions` scope and must be reconnected.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429    LinkedIn rate limit hit. Retry with backoff.
```

## createConversionDestination

```text
POST /v1/accounts/{accountId}/conversion-destinations
Security  bearerAuth
Deprecated  true
Create a conversion destination
The first path of `POST /v1/ads/conversions/destinations` (`createAdConversionDestination`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136072
path accountId  string
body  application/json {adAccountId: string, name: string maxLength=255, type: string, attributionType?: string enum=["LAST_TOUCH_BY_CAMPAIGN", "LAST_TOUCH_BY_CONVERSION"], postClickAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], viewThroughAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], valueType?: string enum=["DYNAMIC", "FIXED", "NO_VALUE"], value?: {currencyCode: string minLength=3 maxLength=3, amount: string}, autoAssociationType?: string enum=["ALL_CAMPAIGNS", "OBJECTIVE_BASED", "NONE"] default="ALL_CAMPAIGNS", countingType?: string enum=["MANY_PER_CLICK", "ONE_PER_CLICK"], primaryForGoal?: boolean}
201  application/json {platform?: string enum=["linkedinads", "googleads"], destination?: ConversionDestination}  Destination created
400    Invalid body or platform validation failure.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or the connected LinkedIn account lacks the `rw_conversions` scope (reconnect required).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support destination creation.
409    Conflict. One of:
422    Google Ads connection not usable.
429    Rate limit hit. Retry with backoff.
```

## getConversionDestination

```text
GET /v1/accounts/{accountId}/conversion-destinations/{destinationId}
Security  bearerAuth
Deprecated  true
Get a conversion destination
The first path of `GET /v1/ads/conversions/destinations/{destinationId}` (`getAdConversionDestination`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136229
path accountId  string
path destinationId  string
query adAccountId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], destination?: ConversionDestination}  Destination fetched
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support fetching a single destination.
429    LinkedIn rate limit hit. Retry with backoff.
```

## updateConversionDestination

```text
PATCH /v1/accounts/{accountId}/conversion-destinations/{destinationId}
Security  bearerAuth
Deprecated  true
Update a conversion destination
The first path of `PATCH /v1/ads/conversions/destinations/{destinationId}` (`updateAdConversionDestination`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136270
path accountId  string
path destinationId  string
body  application/json {adAccountId: string, name?: string maxLength=255, enabled?: boolean, attributionType?: string enum=["LAST_TOUCH_BY_CAMPAIGN", "LAST_TOUCH_BY_CONVERSION"], postClickAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], viewThroughAttributionWindowSize?: integer enum=[1, 7, 30, 90, 365], valueType?: string enum=["DYNAMIC", "FIXED", "NO_VALUE"], value?: {currencyCode?: string, amount?: string}}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], destination?: ConversionDestination}  Destination updated (re-fetched canonical state)
400    Invalid body or LinkedIn validation failure.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support updating destinations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## deleteConversionDestination

```text
DELETE /v1/accounts/{accountId}/conversion-destinations/{destinationId}
Security  bearerAuth
Deprecated  true
Delete a conversion destination
The first path of `DELETE /v1/ads/conversions/destinations/{destinationId}` (`deleteAdConversionDestination`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136348
path accountId  string
path destinationId  string
query adAccountId?  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
204    Soft-deleted.
400    adAccountId missing, or accountId is not a valid id.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support deleting destinations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## listConversionAssociations

```text
GET /v1/accounts/{accountId}/conversion-destinations/{destinationId}/associations
Security  bearerAuth
Deprecated  true
List associated campaigns
The first path of `GET /v1/ads/conversions/destinations/{destinationId}/associations` (`listAdConversionAssociations`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136381
path accountId  string
path destinationId  string
query adAccountId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], associations?: array of {campaignId?: string, conversionId?: string, associatedAt?: integer}}  Associations listed
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support associations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## addConversionAssociations

```text
POST /v1/accounts/{accountId}/conversion-destinations/{destinationId}/associations
Security  bearerAuth
Deprecated  true
Associate campaigns
The first path of `POST /v1/ads/conversions/destinations/{destinationId}/associations` (`addAdConversionAssociations`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136428
path accountId  string
path destinationId  string
body  application/json {adAccountId: string, campaignIds: array of string minItems=1 maxItems=100}
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], succeeded?: array of string, failed?: array of {campaignId?: string, reason?: string}}  Per-campaign batch result. Status is 200 even when some rows
failed. Inspect `failed[]` for details. Inputs that fail local
URN validation are bucketed into `failed` without ever hitting
LinkedIn.
400    Invalid body.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or LinkedIn reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support associations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## removeConversionAssociations

```text
DELETE /v1/accounts/{accountId}/conversion-destinations/{destinationId}/associations
Security  bearerAuth
Deprecated  true
Remove associated campaigns
The first path of `DELETE /v1/ads/conversions/destinations/{destinationId}/associations` (`removeAdConversionAssociations`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136495
path accountId  string
path destinationId  string
query adAccountId  string
query campaignIds  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads"], succeeded?: array of string, failed?: array of {campaignId?: string, reason?: string}}  Per-campaign batch result. Status is 200 even when some rows
failed. Inspect `failed[]` for details.
400    Validation error: missing `adAccountId` or `campaignIds`,
campaignIds exceeds 100 entries per request, or `accountId` is not
a valid id.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. One of:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support associations.
429    LinkedIn rate limit hit. Retry with backoff.
```

## getConversionMetrics

```text
GET /v1/accounts/{accountId}/conversion-destinations/{destinationId}/metrics
Security  bearerAuth
Deprecated  true
Get attribution metrics
The first path of `GET /v1/ads/conversions/destinations/{destinationId}/metrics` (`getAdConversionMetrics`), which does the same with `accountId` as a parameter. It keeps working.
Source  zernio-python/openapi.yaml:136552
path accountId  string
path destinationId  string
query adAccountId  string
query startDate  string
query endDate?  string
query granularity?  string enum=["ALL", "DAILY", "MONTHLY", "YEARLY"] default="DAILY"
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform?: string enum=["linkedinads", "googleads"], granularity?: string enum=["ALL", "DAILY", "MONTHLY", "YEARLY"], rows?: array of {start?: string, end?: string, metrics?: object}}  Metrics rows
400    Validation error or invalid date range.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access (included on usage-based plans; on a legacy plan, switch to usage-based billing) or reconnect required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
405    Platform does not support metrics readback.
429    Platform analytics rate limit hit.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Conversion Audit](34-conversion-audit.md)

Next · [Version 1 · Creator Campaigns](36-creator-campaigns.md)
