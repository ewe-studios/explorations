# Version 1 · GMB Reviews

The GMB Reviews group contains 5 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Reviews operation"]
```


```mermaid
flowchart TD
    N0_0["getGoogleBusinessReviews"] --> N0_1["Success 200"]
    N1_0["Other responses for getGoogleBusinessReviews"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getGoogleBusinessReviews

```text
GET /v1/accounts/{accountId}/gmb-reviews
Security  bearerAuth
Get reviews
Returns reviews for a Google Business Profile account including ratings, comments, and owner replies. Use nextPageToken for pagination.
Source  zernio-python/openapi.yaml:63101
path accountId  string
query locationId?  string
query pageSize?  integer default=50 minimum=1 maximum=50
query pageToken?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, reviews?: array of GoogleBusinessReview, averageRating?: number, totalReviewCount?: integer, nextPageToken?: ['string', 'null']}  Reviews fetched successfully
400    Invalid request - not a Google Business Profile account or missing location
401    Missing or invalid API key (`missing_credentials` / `invalid_credentials`), the stored Google token could not be refreshed (`token_refresh_failed`), or Google Business Profile refused the token after a retry (`token_invalid`): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Permission denied for this location.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to fetch reviews
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## batchGetGoogleBusinessReviews

```text
POST /v1/accounts/{accountId}/gmb-reviews/batch
Security  bearerAuth
Batch get reviews
Fetches reviews across multiple locations in a single request. More efficient than calling GET /gmb-reviews per location for multi-location businesses.
Source  zernio-python/openapi.yaml:65283
path accountId  string
body  application/json {locationNames: array of string minItems=1 maxItems=50, pageSize?: integer default=50 minimum=1 maximum=50, pageToken?: string minLength=1, orderBy?: string enum=["updateTime desc", "rating", "rating desc"] default="updateTime desc"}
200  application/json {success?: boolean, accountId?: string, locationReviews?: array of {name?: string, review?: object}, nextPageToken?: string}  Batch reviews fetched successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGoogleBusinessReview

```text
GET /v1/accounts/{accountId}/gmb-reviews/{reviewId}
Security  bearerAuth
Get a review
Returns one Google Business Profile review, in the same shape as the entries of GET /v1/accounts/{accountId}/gmb-reviews.
Source  zernio-python/openapi.yaml:65380
path accountId  string
path reviewId  string
query locationId?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, review?: GoogleBusinessReview}  Review fetched successfully
400  BadRequest  Invalid request
401    Missing or invalid API key (`missing_credentials` / `invalid_credentials`), or the Google Business Profile token is no longer valid (`invalid_credentials`): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found, or no such review on this location
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to fetch the review
```

## replyToGoogleBusinessReview

```text
POST /v1/accounts/{accountId}/gmb-reviews/{reviewId}/reply
Security  bearerAuth
Reply to a review
Posts (or updates) the business owner reply to a Google Business Profile review.
Source  zernio-python/openapi.yaml:65467
path accountId  string
path reviewId  string
body  application/json {comment: string minLength=1}
200  application/json {success?: boolean, reviewId?: string, platform?: string}  Reply posted successfully
400    Invalid request, missing comment, non-Google Business Profile account, or account missing location metadata
401    Missing or invalid API key (`missing_credentials` / `invalid_credentials`), or the Google Business Profile token is no longer valid (`invalid_credentials`): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to post reply
```

## deleteGoogleBusinessReviewReply

```text
DELETE /v1/accounts/{accountId}/gmb-reviews/{reviewId}/reply
Security  bearerAuth
Delete a review reply
Removes the business owner reply from a Google Business Profile review. The review itself remains.
Source  zernio-python/openapi.yaml:65550
path accountId  string
path reviewId  string
200  application/json {success?: boolean, message?: string, platform?: string}  Reply deleted successfully
400    Invalid request, non-Google Business Profile account, or account missing location metadata
401    Missing or invalid API key (`missing_credentials` / `invalid_credentials`), or the Google Business Profile token is no longer valid (`invalid_credentials`): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to delete reply
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Place Actions](47-gmb-place-actions.md)

Next · [Version 1 · GMB Services](49-gmb-services.md)
