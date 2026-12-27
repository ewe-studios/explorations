# Version 1 · Reviews

The Reviews group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Reviews operation"]
```


```mermaid
flowchart TD
    N0_0["listInboxReviews"] --> N0_1["Success 200"]
    N1_0["Other responses for listInboxReviews"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listInboxReviews

```text
GET /v1/inbox/reviews
Security  bearerAuth
List reviews
Fetch reviews from all connected Facebook Pages and Google Business Profile accounts. Aggregates data with filtering and sorting options.
Supported platforms: Facebook, Google Business Profile.
Source  zernio-python/openapi.yaml:88244
query profileId?  string
query platform?  string enum=["facebook", "googlebusiness"]
query minRating?  integer minimum=1 maximum=5
query maxRating?  integer minimum=1 maximum=5
query hasReply?  boolean
query sortBy?  string enum=["date", "rating"] default="date"
query sortOrder?  string enum=["asc", "desc"] default="desc"
query limit?  integer default=25 minimum=1 maximum=50
query cursor?  string
query accountId?  string
200  application/json {status?: string, data?: array of {id?: string, platform?: string, accountId?: string, accountUsername?: string, locationId?: string, locationName?: ['string', 'null'], reviewer?: {id?: ['string', 'null'], name?: string, profileImage?: ['string', 'null']}, rating?: ['integer', 'null'], recommendationType?: ['string', 'null'] enum=["positive", "negative", null], text?: string, created?: string format="date-time", hasReply?: boolean, hasPhotos?: boolean, photoCount?: integer, photos?: array of {url?: string format="uri"}, reply?: {id?: string, text?: string, created?: string format="date-time"}, replies?: array of {id: string, text: string, created: string format="date-time", parentId: ['string', 'null'], fromPage: boolean, author: {id: ['string', 'null'], name: ['string', 'null']}}, reviewUrl?: ['string', 'null']}, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}, meta?: {accountsQueried?: integer, accountsFailed?: integer, failedAccounts?: array of {accountId?: string, accountUsername?: ['string', 'null'], platform?: string, error?: string, code?: ['string', 'null'], retryAfter?: ['integer', 'null']}, lastUpdated?: string format="date-time", accountsSkipped?: array of {accountId?: string, platform?: string}, truncatedAccounts?: array of {accountId?: string, platform?: string}}, summary?: {totalReviews?: integer, averageRating?: ['number', 'null']}}  Aggregated reviews
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replyToInboxReview

```text
POST /v1/inbox/reviews/{reviewId}/reply
Security  bearerAuth
Reply to review
Post a reply to a review. Requires accountId in request body.
Source  zernio-python/openapi.yaml:88423
path reviewId  string
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string, message: string}
200  application/json {status?: string, reply?: {id?: string, text?: ['string', 'null'], contentNotRetained?: boolean, created?: string format="date-time"}, platform?: string}  Reply posted
400    Facebook refused the reply for this review (code platform_api_error, platform facebook, Meta error 12 echoed in platformError). Permanent for that review: Graph cannot address its underlying post, and it usually already carries a reply from the Page, which the review listing reports under hasReply. Do not retry.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    The platform no longer has this review (deleted or not addressable by this account). Permanent for that review: do not retry.
409    Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The platform failed the call (upstream 5xx or an unreadable response). Transient: safe to retry with backoff.
```

## deleteInboxReviewReply

```text
DELETE /v1/inbox/reviews/{reviewId}/reply
Security  bearerAuth
Delete review reply
Delete a reply to a review (Google Business Profile only). Requires accountId in request body.
Source  zernio-python/openapi.yaml:88522
path reviewId  string
body  application/json {accountId: string}
200  application/json {status?: string, message?: string, platform?: string}  Reply deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    The platform no longer has this review or its reply. Permanent: do not retry.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The platform failed the call (upstream 5xx or an unreadable response). Transient: safe to retry with backoff.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Reddit Search](71-reddit-search.md)

Next · [Version 1 · SMS](73-sms.md)
