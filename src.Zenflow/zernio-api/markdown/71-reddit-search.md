# Version 1 · Reddit Search

The Reddit Search group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Reddit Search operation"]
```


```mermaid
flowchart TD
    N0_0["searchReddit"] --> N0_1["Success 200"]
    N1_0["Other responses for searchReddit"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## searchReddit

```text
GET /v1/reddit/search
Security  bearerAuth
Search posts
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:51321
query accountId  string
query subreddit?  string
query q  string
query restrict_sr?  string enum=["0", "1"]
query sort?  string enum=["relevance", "hot", "top", "new", "comments"] default="new"
query limit?  integer default=25 maximum=100
query after?  string
200  application/json {items?: array of RedditPost, after?: ['string', 'null'], before?: ['string', 'null']}  Search results
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No active Reddit account with this ID is available to the API key.
It may have been disconnected or deleted, or it belongs to a profile
the key cannot access. Re-connecting an account issues a NEW account
ID, so an ID stored from before a reconnect will not resolve.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## getRedditFeed

```text
GET /v1/reddit/feed
Security  bearerAuth
Get subreddit feed
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:51406
query accountId  string
query subreddit?  string
query sort?  string enum=["hot", "new", "top", "rising"] default="hot"
query limit?  integer default=25 maximum=100
query after?  string
query t?  string enum=["hour", "day", "week", "month", "year", "all"]
200  application/json {items?: array of RedditPost, after?: ['string', 'null'], before?: ['string', 'null']}  Feed items
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No active Reddit account with this ID is available to the API key.
It may have been disconnected or deleted, or it belongs to a profile
the key cannot access. Re-connecting an account issues a NEW account
ID, so an ID stored from before a reconnect will not resolve.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## getRedditPostComments

```text
GET /v1/reddit/comments/{postId}
Security  bearerAuth
Get the comments of a Reddit post
Temporarily unavailable: Reddit has blocked third-party apps from its API, so this endpoint returns 503 `PLATFORM_DISABLED` until Reddit restores access. Reddit Ads is not affected.
Source  zernio-python/openapi.yaml:51503
path postId  string
query accountId  string
query sort?  string enum=["new", "top", "best", "controversial", "old", "qa"] default="new"
query limit?  integer default=25 maximum=100
query commentId?  string
200  application/json {post?: oneOf(RedditPost, null), items?: array of RedditComment, more?: array of string}  The post and its comments
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Reddit refused the thread, typically a private or quarantined subreddit (`platform_api_error`).
404    Either no active Reddit account with this ID is available to the API key
(`account_not_found`), or Reddit no longer serves the post, for example because it was
deleted (`platform_api_error`).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503    Organic Reddit is temporarily unavailable while Reddit blocks third-party API access (`PLATFORM_DISABLED`).
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Reach and Frequency](70-reach-and-frequency.md)

Next · [Version 1 · Reviews](72-reviews.md)
