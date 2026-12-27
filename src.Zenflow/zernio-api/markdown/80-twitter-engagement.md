# Version 1 · Twitter Engagement

The Twitter Engagement group contains 8 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Twitter Engagement operation"]
```


```mermaid
flowchart TD
    N0_0["retweetPost"] --> N0_1["Success 200"]
    N1_0["Other responses for retweetPost"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## retweetPost

```text
POST /v1/twitter/retweet
Security  bearerAuth
Retweet a post
Retweet (repost) a tweet by ID.
Rate limit: 50 requests per 15-min window. Shares the 300/3hr creation limit with tweet creation.
Source  zernio-python/openapi.yaml:87603
body  application/json {accountId: string, tweetId: string}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
200  application/json {status?: string, tweetId?: string, retweeted?: boolean, platform?: string}  Tweet retweeted
400    Bad request or platform limitation
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    X rejected the request (e.g. suspended account, missing OAuth scope)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## undoRetweet

```text
DELETE /v1/twitter/retweet
Security  bearerAuth
Undo retweet
Undo a retweet (un-repost a tweet).
Source  zernio-python/openapi.yaml:87642
query accountId  string
query tweetId  string
200  application/json {status?: string, tweetId?: string, retweeted?: boolean, platform?: string}  Retweet undone
400    Bad request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    X rejected the request (e.g. suspended account, missing OAuth scope)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## bookmarkPost

```text
POST /v1/twitter/bookmark
Security  bearerAuth
Bookmark a tweet
Bookmark a tweet by ID.
Requires the bookmark.write OAuth scope.
Rate limit: 50 requests per 15-min window.
Source  zernio-python/openapi.yaml:87682
body  application/json {accountId: string, tweetId: string}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
200  application/json {status?: string, tweetId?: string, bookmarked?: boolean, platform?: string}  Tweet bookmarked
400    Bad request or platform limitation
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    X rejected the request (e.g. suspended account, missing OAuth scope)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeBookmark

```text
DELETE /v1/twitter/bookmark
Security  bearerAuth
Remove bookmark
Remove a bookmark from a tweet.
Source  zernio-python/openapi.yaml:87722
query accountId  string
query tweetId  string
200  application/json {status?: string, tweetId?: string, bookmarked?: boolean, platform?: string}  Bookmark removed
400    Bad request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    X rejected the request (e.g. suspended account, missing OAuth scope)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## followUser

```text
POST /v1/twitter/follow
Security  bearerAuth
Follow a user
Follow a user on X.
Requires the follows.write OAuth scope.
For protected accounts, a follow request is sent instead (pending_follow will be true).
Source  zernio-python/openapi.yaml:87762
body  application/json {accountId: string, targetUserId: string}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
200  application/json {status?: string, targetUserId?: string, following?: boolean, pending_follow?: boolean, platform?: string}  User followed or follow request sent
400    Bad request or platform limitation
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    X rejected the request (e.g. suspended account, missing OAuth scope)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## unfollowUser

```text
DELETE /v1/twitter/follow
Security  bearerAuth
Unfollow a user
Unfollow a user on X.
Source  zernio-python/openapi.yaml:87803
query accountId  string
query targetUserId  string
200  application/json {status?: string, targetUserId?: string, following?: boolean, platform?: string}  User unfollowed
400    Bad request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    X rejected the request (e.g. suspended account, missing OAuth scope)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## searchTweets

```text
GET /v1/twitter/search
Security  bearerAuth
Search recent tweets
Search public tweets from the last 7 days matching an X search query, e.g. to discover tweets to reply to.
Source  zernio-python/openapi.yaml:87843
query accountId  string
query query  string minLength=1 maxLength=512
query limit?  integer default=10 minimum=10 maximum=100
query sinceId?  string
query untilId?  string
query startTime?  string format="date-time"
query endTime?  string format="date-time"
query cursor?  string
query sortOrder?  string enum=["recency", "relevancy"] default="recency"
200  application/json {status?: string, tweets?: array of {id?: string, text?: string, created?: string format="date-time", conversationId?: string, inReplyToTweetId?: ['string', 'null'], lang?: string, author?: {id?: string, username?: string, displayName?: string, avatar?: string, verifiedType?: string}, likeCount?: integer, replyCount?: integer, retweetCount?: integer, quoteCount?: integer, platform?: string}, pagination?: {hasMore?: boolean, cursor?: ['string', 'null']}, meta?: {resultCount?: integer, newestId?: ['string', 'null'], oldestId?: ['string', 'null'], platform?: string}}  Matching tweets
400    Bad request (invalid params, or X rejected the query as malformed)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    X API spend cap reached for this billing period.
403    X analytics capability not enabled for this account (code X_ANALYTICS_NOT_ENABLED)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    X search rate limit exceeded (300 requests per 15 minutes)
```

## getTweet

```text
GET /v1/twitter/tweet
Security  bearerAuth
Look up a tweet
Resolve a single tweet by ID or URL into its text, author and public metrics.
Source  zernio-python/openapi.yaml:87966
query accountId  string
query tweetId  string
query id?  string
200  application/json {status?: string, tweet?: {id?: string, text?: string, created?: string format="date-time", conversationId?: string, inReplyToTweetId?: ['string', 'null'], lang?: string, author?: {id?: string, username?: string, displayName?: string, avatar?: string, verifiedType?: string}, likeCount?: integer, replyCount?: integer, retweetCount?: integer, quoteCount?: integer, platform?: string}}  The resolved tweet
400    Missing or malformed tweetId or accountId, or a query parameter this endpoint does not know (the message lists the accepted ones; nothing is silently ignored)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    X API spend cap reached for this billing period.
403    X analytics capability not enabled for this account (code X_ANALYTICS_NOT_ENABLED), or the tweet author is protected or suspended.
404    Account not found, or the tweet was deleted or never existed
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    X rate limit exceeded
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Treasury](79-treasury.md)

Next · [Version 1 · Usage](81-usage.md)
