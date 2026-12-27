# Version 1 · Reach and Frequency

The Reach and Frequency group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Reach and Frequency operation"]
```


```mermaid
flowchart TD
    N0_0["createRfPrediction"] --> N0_1["Success 201"]
    N1_0["Other responses for createRfPrediction"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createRfPrediction

```text
POST /v1/ads/rf-predictions
Security  bearerAuth
Create reach-frequency prediction
Quotes the reach or budget for a Meta reach and frequency campaign over a date range, without buying anything.
Source  zernio-python/openapi.yaml:115507
body  application/json {accountId: string, adAccountId: string, budgetAmount?: number, reach?: integer, startDate: string format="date-time", endDate: string format="date-time", frequencyCap?: integer minimum=1 maximum=90, targeting?: object, placements?: object}
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {adAccountId?: string, currency?: string, prediction?: RfPrediction}  Prediction created (usually ready within seconds)
400    Invalid input, or Meta rejected the prediction; the message carries Meta's error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
422    No Facebook Page resolved for the account
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## getRfPrediction

```text
GET /v1/ads/rf-predictions/{predictionId}
Security  bearerAuth
Get reach-frequency prediction
Shows a Meta reach and frequency prediction, with its estimate and status.
Source  zernio-python/openapi.yaml:115581
path predictionId  string
query accountId  string
query adAccountId  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {adAccountId?: string, currency?: string, prediction?: RfPrediction}  Prediction status and estimates
400    Invalid input
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## cancelRfReservation

```text
DELETE /v1/ads/rf-predictions/{predictionId}
Security  bearerAuth
Cancel reach-frequency booking
Cancels a Meta reach and frequency reservation, releasing its locked price and inventory.
Source  zernio-python/openapi.yaml:115615
path predictionId  string
query accountId  string
query adAccountId  string
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200    Reservation cancelled
400    Invalid input, or Meta rejected the cancel
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## reserveRfPrediction

```text
POST /v1/ads/rf-predictions/{predictionId}/reserve
Security  bearerAuth
Reserve reach-frequency inventory
Locks the quoted price and inventory of a Meta reach and frequency prediction so you can launch a campaign on it.
Source  zernio-python/openapi.yaml:115645
path predictionId  string
body  application/json {accountId: string, adAccountId: string}
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
201  application/json {adAccountId?: string, prediction?: RfPrediction, warnings?: array of string}  Reserved; `prediction.predictionId` is the new RESERVED id
400    Invalid input, or Meta rejected the reserve
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
501    Only supported on Meta (facebook/instagram)
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · RCS](69-rcs.md)

Next · [Version 1 · Reddit Search](71-reddit-search.md)
