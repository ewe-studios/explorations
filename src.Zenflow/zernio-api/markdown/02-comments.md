# Version 1 · Comments

The Comments group contains 15 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Comments operation"]
```


```mermaid
flowchart TD
    N0_0["listInboxComments"] --> N0_1["Success 200"]
    N1_0["Other responses for listInboxComments"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listInboxComments

```text
GET /v1/inbox/comments
Security  bearerAuth
List commented posts
Returns posts with comment counts from all connected accounts. Aggregates data across multiple accounts.
Source  zernio-python/openapi.yaml:86047
query profileId?  string
query platform?  string enum=["facebook", "instagram", "twitter", "bluesky", "threads", "youtube", "linkedin", "reddit", "tiktok", "metaads"]
query minComments?  integer minimum=0
query since?  string format="date-time"
query sortBy?  string enum=["date", "comments"] default="date"
query sortOrder?  string enum=["asc", "desc"] default="desc"
query limit?  integer default=50 minimum=1 maximum=100
query view?  string enum=["full", "summary"] default="full"
query cursor?  string
query accountId?  string
200  application/json {data?: array of {id?: string, platform?: string, accountId?: string, accountUsername?: string, content?: string, picture?: ['string', 'null'], contentTruncated?: boolean, permalink?: ['string', 'null'], createdTime?: string format="date-time", commentCount?: integer, likeCount?: integer, cid?: ['string', 'null'], subreddit?: ['string', 'null'], isAd?: boolean, adId?: string, placement?: string enum=["facebook", "instagram"]}, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}, meta?: {accountsQueried?: integer, accountsFailed?: integer, failedAccounts?: array of {accountId?: string, accountUsername?: ['string', 'null'], platform?: string, error?: string, code?: ['string', 'null'], retryAfter?: ['integer', 'null']}, lastUpdated?: string format="date-time", accountsSkipped?: array of {accountId?: string, platform?: string}}}  Aggregated posts with comments
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInboxPostComments

```text
GET /v1/inbox/comments/{postId}
Security  bearerAuth
Get post comments
Fetch comments for a specific post. Requires accountId query parameter.
Source  zernio-python/openapi.yaml:86214
path postId  string
query accountId  string
query subreddit?  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
query commentId?  string
query view?  string enum=["full", "summary"] default="full"
200  application/json {status?: string, comments?: array of {id?: string, message?: string, createdTime?: string format="date-time", from?: {id?: string, name?: string, username?: string, picture?: ['string', 'null'], isOwner?: boolean, headline?: string, profileUrl?: string format="uri", verifiedType?: ['string', 'null'] enum=["blue", "government", "business", "none"]}, likeCount?: integer, replyCount?: integer, platform?: string, url?: ['string', 'null'], replies?: array of object, repliesHasMore?: boolean, canReply?: boolean, canDelete?: boolean, canHide?: boolean, canLike?: boolean, isHidden?: boolean, isLiked?: boolean, attachment?: allOf(CommentAttachment), likeUri?: ['string', 'null'], cid?: ['string', 'null'], parentId?: ['string', 'null'], rootUri?: ['string', 'null'], rootCid?: ['string', 'null']}, post?: anyOf({id?: string, fullname?: string, title?: string, selftext?: string, author?: string, subreddit?: string, permalink?: string, url?: string, score?: integer, numComments?: integer, createdUtc?: integer, over18?: boolean, stickied?: boolean, flairText?: ['string', 'null'], isGallery?: boolean}, {id: string, permalink: ['string', 'null'] format="uri", text: ['string', 'null'], thumbnailUrl: ['string', 'null'] format="uri", mediaUrl: ['string', 'null'] format="uri", mediaType: ['string', 'null'], productType: ['string', 'null'], createdAt: ['string', 'null']}, null), comment?: object, pagination?: {hasMore?: boolean, cursor?: ['string', 'null']}, meta?: {platform?: string, postId?: string, accountId?: string, subreddit?: ['string', 'null'], postUrn?: string, lastUpdated?: string format="date-time", adComments?: {adId?: string, adCommentsUrl?: string}}}  Comments for the post
400    Invalid request. Also returned when:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or the connected account is not permitted to read this post on the platform (code platform_api_error, type platform_error)
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Upstream platform error (code platform_api_error, type platform_error)
```

## replyToInboxPost

```text
POST /v1/inbox/comments/{postId}
Security  bearerAuth
Reply to comment
Post a reply to a post or specific comment. Requires accountId in request body.
Source  zernio-python/openapi.yaml:86468
path postId  string
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string, message: string, attachmentUrl?: string format="uri", attachmentType?: string enum=["image", "gif"], commentId?: string, mentionAuthor?: boolean, parentCid?: string, rootUri?: string, rootCid?: string}
200  application/json {success?: boolean, data?: {commentId?: string, isReply?: boolean, cid?: ['string', 'null']}}  Reply posted
400    Invalid request (e.g. attachmentUrl on a platform other than Facebook, Bluesky, LinkedIn, Threads and X, or attachmentType on a platform other than Facebook, Threads and X, code PLATFORM_NOT_SUPPORTED).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), the connected account is not permitted to comment on this post on the platform (code platform_api_error, type platform_error), or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
409    Same Idempotency-Key still processing; retry after a short backoff
422    Idempotency-Key reused with a different request, or the platform rejected the comment (for example a locked thread, a deleted parent or a post too old for comments; code platform_api_error)
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Upstream platform error (code platform_api_error, type platform_error)
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## deleteInboxComment

```text
DELETE /v1/inbox/comments/{postId}
Security  bearerAuth
Delete comment
Delete a comment on a post. Supported by Facebook, Instagram, Threads, LinkedIn, Reddit, Bluesky, X (Twitter), YouTube, and TikTok (accounts connected through the TikTok for Business app). Not supported on Google Business (reviews only).
Requires accountId and commentId query parameters.
Source  zernio-python/openapi.yaml:86603
path postId  string
query accountId  string
query commentId  string
200  application/json {success?: boolean, data?: {message?: string}}  Comment deleted
400    Platform rejected the operation (e.g., comment already deleted)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), the connected account is not permitted to delete this comment on the platform (code platform_api_error, type platform_error), or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Upstream platform error (code platform_api_error, type platform_error)
```

## editInboxComment

```text
PATCH /v1/inbox/comments/{postId}/{commentId}
Security  bearerAuth
Edit comment
Edit the body of a comment the connected account posted. Supported on Reddit only.
Source  zernio-python/openapi.yaml:86672
path postId  string
path commentId  string
body  application/json {accountId: string, platform: string enum=["reddit"], content: string minLength=1}
200  application/json {status?: string, commentId?: string, platform?: string}  Comment edited
400    Platform does not support editing comments (code: platform_not_supported), or content missing.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    Reddit was unreachable or returned an unclassified error. Reddit 4xx statuses are forwarded as-is.
```

## setCommentModeration

```text
POST /v1/inbox/comments/{postId}/{commentId}/moderation
Security  bearerAuth
Set comment moderation status
Set a comment's moderation status. Supported on YouTube only.
Source  zernio-python/openapi.yaml:86740
path postId  string
path commentId  string
body  application/json {accountId: string, platform: string enum=["youtube"], moderationStatus: string enum=["published", "rejected", "heldForReview"], banAuthor?: boolean}
200  application/json {success?: boolean}  Moderation status applied
400    Platform does not support comment moderation (code: platform_not_supported), or banAuthor was set without moderationStatus=rejected.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
502    YouTube rejected the request (e.g. the account does not own the video).
```

## hideInboxComment

```text
POST /v1/inbox/comments/{postId}/{commentId}/hide
Security  bearerAuth
Hide comment
Hide a comment on a post. Supported by Facebook, Instagram, Threads, X, and TikTok
(accounts connected through the TikTok for Business app).
Hidden comments are only visible to the commenter and page admin.
Source  zernio-python/openapi.yaml:86819
path postId  string
path commentId  string
body  application/json {accountId: string}
200  application/json {status?: string, commentId?: string, hidden?: boolean, platform?: string}  Comment hidden
400    Platform does not support hiding comments (code PLATFORM_LIMITATION), or the platform rejected the call (code PLATFORM_API_ERROR with the upstream status, for example a comment that no longer exists; the platform's own error code and subcode are in platformError).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## unhideInboxComment

```text
DELETE /v1/inbox/comments/{postId}/{commentId}/hide
Security  bearerAuth
Unhide comment
Unhide a previously hidden comment. Supported by Facebook, Instagram, Threads, X, and
TikTok (accounts connected through the TikTok for Business app).
Source  zernio-python/openapi.yaml:86879
path postId  string
path commentId  string
query accountId  string
200  application/json {status?: string, commentId?: string, hidden?: boolean, platform?: string}  Comment unhidden
400    Platform does not support unhiding comments (code PLATFORM_LIMITATION), or the platform rejected the call (code PLATFORM_API_ERROR with the upstream status, for example a comment that no longer exists; the platform's own error code and subcode are in platformError).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## pinInboxComment

```text
POST /v1/inbox/comments/{postId}/{commentId}/pin
Security  bearerAuth
Pin comment
Pin a top-level comment to the top of a post's comment section. TikTok accounts
connected through the TikTok for Business app only; every other platform returns 400.
Source  zernio-python/openapi.yaml:86931
path postId  string
path commentId  string
body  application/json {accountId: string}
200  application/json {status?: string, commentId?: string, pinned?: boolean, platform?: string}  Comment pinned
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## unpinInboxComment

```text
DELETE /v1/inbox/comments/{postId}/{commentId}/pin
Security  bearerAuth
Unpin comment
Unpin a previously pinned comment. TikTok accounts connected through the TikTok for
Business app only.
Source  zernio-python/openapi.yaml:86984
path postId  string
path commentId  string
query accountId  string
200  application/json {status?: string, commentId?: string, pinned?: boolean, platform?: string}  Comment unpinned
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## likeInboxComment

```text
POST /v1/inbox/comments/{postId}/{commentId}/like
Security  bearerAuth
Like comment
Like or upvote a comment on a post. Supported platforms: Facebook, X, Bluesky, Reddit, LinkedIn, TikTok, and Instagram (see below).
Source  zernio-python/openapi.yaml:87034
path postId  string
path commentId  string
body  application/json {accountId: string, reactionType?: string enum=["LIKE", "PRAISE", "EMPATHY", "INTEREST", "APPRECIATION", "ENTERTAINMENT"], cid?: string}
200  application/json {status?: string, commentId?: string, liked?: boolean, likeUri?: string, alreadyReacted?: boolean, reactionType?: string, platform?: string}  Comment liked
400    Platform does not support liking comments
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), the account is missing the platform permission, or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
409    LinkedIn only: the account already holds a reaction on this target, either of a different type or one LinkedIn does not let this account read (code invalid_resource_state); remove it before creating another.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## unlikeInboxComment

```text
DELETE /v1/inbox/comments/{postId}/{commentId}/like
Security  bearerAuth
Unlike comment
Remove a like from a comment. Supported platforms: Facebook, X, Bluesky,
Reddit, LinkedIn, TikTok, and Instagram.
Source  zernio-python/openapi.yaml:87117
path postId  string
path commentId  string
query accountId  string
query likeUri?  string
200  application/json {status?: string, commentId?: string, liked?: boolean, platform?: string}  Comment unliked
400    Platform does not support unliking comments
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or the account is missing the platform permission.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## likePost

```text
POST /v1/inbox/posts/{postId}/like
Security  bearerAuth
Like post
Like (or react to) a post as a connected account.
Source  zernio-python/openapi.yaml:87176
path postId  string
body  application/json {accountId: string, reactionType?: string enum=["LIKE", "PRAISE", "EMPATHY", "INTEREST", "APPRECIATION", "ENTERTAINMENT"], cid?: string}
200  application/json {status?: string, postId?: string, platform?: string, liked?: boolean, likeUri?: string, alreadyReacted?: boolean, reactionType?: string}  Post liked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or the account is missing the platform scope.
404    Account or post not found
409    LinkedIn only: the account already holds a reaction on this target, either of a different type or one LinkedIn does not let this account read (code invalid_resource_state); remove it before creating another.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## unlikePost

```text
DELETE /v1/inbox/posts/{postId}/like
Security  bearerAuth
Unlike post
Remove this account's like from a post.
Source  zernio-python/openapi.yaml:87265
path postId  string
query accountId  string
query likeUri?  string
200  application/json {status?: string, postId?: string, platform?: string, liked?: boolean}  Post unliked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), or the account is missing the platform scope.
404    Account or post not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## sendPrivateReplyToComment

```text
POST /v1/inbox/comments/{postId}/{commentId}/private-reply
Security  bearerAuth
Send private reply
Send a direct message to the author of a comment. Supported on Instagram and Facebook only.
Source  zernio-python/openapi.yaml:87324
path postId  string
path commentId  string
body  application/json {accountId: string, message: string, quickReplies?: array of {title: string maxLength=20, payload: string, imageUrl?: string format="uri"} maxItems=13, buttons?: array of oneOf({type: string enum=["url"], title: string maxLength=20, url: string format="uri"}, {type: string enum=["postback"], title: string maxLength=20, payload: string}, {type: string enum=["phone"], title: string maxLength=20, phone: string}) minItems=1 maxItems=3}
200  application/json {status?: string, messageId?: string, commentId?: string, platform?: string enum=["instagram", "facebook"]}  Private reply sent successfully
400    Bad request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), code `message_allowance_exceeded` when the team has no payment method on file and has used its free monthly messages, or code `account_read_only` (`details.requiredScope: comments`) when the account was connected read-only: reconnect it without `scopes`, or with `comments`.
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta returned a server error after receiving the reply; outcome unknown, usually delivered. Do not retry blindly.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Accounts](01-accounts.md)

Next · [Version 1 · Connect](03-connect.md)
