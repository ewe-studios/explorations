# Version 1 · Posts

The Posts group contains 16 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Posts operation"]
```


```mermaid
flowchart TD
    N0_0["listPosts"] --> N0_1["Success 200"]
    N1_0["Other responses for listPosts"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listPosts

```text
GET /v1/posts
Security  bearerAuth
List posts
Returns a paginated list of posts. Published posts include platformPostUrl with the public URL on each platform. A platform draft (such as Facebook or TikTok) reads `published` with an empty or missing URL.
Source  zernio-python/openapi.yaml:52479
query page?  integer default=1 minimum=1
query limit?  integer default=10 minimum=1 maximum=500
query offset?  integer minimum=0
query cursor?  string
query fields?  string
query view?  string enum=["full", "summary"] default="full"
query updatedSince?  string format="date-time"
query externalId?  string minLength=1 maxLength=255
query source?  string enum=["zernio", "external"] default="zernio"
query status?  string
query platform?  string
query profileId?  string
query createdBy?  string
query fromDate?  string format="date"
query toDate?  string format="date"
query dateFrom?  string format="date"
query dateTo?  string format="date"
query includeHidden?  boolean default=false
query search?  string
query tags?  string
query sortBy?  string enum=["scheduled-desc", "scheduled-asc", "created-desc", "created-asc", "status", "platform"] default="scheduled-desc"
query accountId?  string
200  application/json PostsListResponse  Paginated posts
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPost

```text
POST /v1/posts
Security  bearerAuth
Create post
Create a post, and optionally publish it in the same request. A post published immediately (`publishNow: true`) comes back with `platformPostUrl` in the response, empty for a Facebook draft (`facebookSettings.draft`).
Source  zernio-python/openapi.yaml:52702
header Idempotency-Key?  string maxLength=255
header x-request-id?  string format="uuid"
body  application/json {title?: string, content?: string, mediaItems?: array of MediaItem, platforms?: array of {platform: string, accountId: string, customContent?: string, customMedia?: array of MediaItem, scheduledFor?: string format="date-time", platformSpecificData?: oneOf(TwitterPlatformData, ThreadsPlatformData, FacebookPlatformData, InstagramPlatformData, LinkedInPlatformData, PinterestPlatformData, YouTubePlatformData, GoogleBusinessPlatformData, TikTokPlatformData, TelegramPlatformData, SnapchatPlatformData, RedditPlatformData, BlueskyPlatformData, DiscordPlatformData, SlackPlatformData)}, scheduledFor?: string format="date-time", publishNow?: boolean default=false, isDraft?: boolean default=false, requiresApproval?: boolean default=false, dryRun?: boolean default=false, timezone?: string, tags?: array of string, hashtags?: array of string, mentions?: array of string, crosspostingEnabled?: boolean default=true, metadata?: object, externalId?: ['string', 'null'] minLength=1 maxLength=255, tiktokSettings?: TikTokPlatformData, facebookSettings?: FacebookSettings, recycling?: RecyclingConfig, queuedFromProfile?: string, queueId?: string, profileId?: string}
200  application/json oneOf(TikTokDryRunVerdict, PostCreateResponse)  Nothing was created. Either a dryRun preview (TikTok only), which deliberately carries no
numeric cap detail, only a per-account go/no-go and a reason; or a retry matched by
`Idempotency-Key` or `x-request-id`, which returns the original post
(`PostCreateResponse`, with `message: "Post already exists (idempotent retry)"`).
201  application/json PostCreateResponse  Post created
207  application/json PostPublishIncompleteResponse  The post was created, but the inline publish (`publishNow: true`, or a `scheduledFor` that is already due) did not fully succeed.
202  application/json PostPublishIncompleteResponse  Balance billing only. The post was saved, but its X platform found the balance at $0 even after auto top-up.
402    Balance billing only: X calls are paid from the balance ($0.015 per post, $0.20 with a link). The post publishes to X now and the balance is at $0 after auto top-up tried the saved card (`insufficient_balance` or `usage_limit_reached`). Nothing was created. Add funds at `funding_url`, then retry.
400    Validation error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    Forbidden. Distinguish by the `code` field:
404    `code: account_not_found`. A target `accountId` does not exist, usually because the account was deleted or reconnected under a new ID. Retrying with the same ID never succeeds: refresh account IDs from `GET /v1/accounts` and drop the stale one.
409    Duplicate content detected (`code: duplicate_content`). Returned when the requested post matches an existing one on `(platform, accountId, content-hash)` within the last 24 hours, AND the request was NOT an `x-request-id` retry. Distinct from same-`x-request-id` retries (which return HTTP 200 with the original post; see operation description for the idempotency contract).
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
422    `code: account_restricted`: a target account failed its last three publishes with the same account-level error (suspended, restricted, an identity or security check, or an expired login), and this post publishes now. Nothing was created. `details` names the account, `reason` and last failure; `account.restricted` reported it.
429    Rate limit exceeded. Possible causes: API rate limit, account cooldown, or daily platform limits. During an account cooldown (for example an Instagram or TikTok 24-hour publishing limit) `error` says when posting resumes and `details.rateLimitedUntil` carries the time; a post scheduled after it is accepted.
```

## getPost

```text
GET /v1/posts/{postId}
Security  bearerAuth
Get post
Fetch a single post created through Zernio by ID. For published posts, this returns platformPostUrl for each platform. A platform draft (such as Facebook or TikTok) reads `published` with an empty or missing URL.
Source  zernio-python/openapi.yaml:53781
path postId  string
200  application/json PostGetResponse  Post
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updatePost

```text
PUT /v1/posts/{postId}
Security  bearerAuth
Update post
Update an existing post. Draft, scheduled, failed, partial, and cancelled posts can be edited. Published posts can only have their recycling config and `externalId` updated: to change the text of a live post, use `POST /v1/posts/{postId}/edit`.
Source  zernio-python/openapi.yaml:53915
path postId  string
body  application/json {title?: string, content?: string, mediaItems?: array of MediaItem, platforms?: array of {platform: string, accountId: string, customContent?: string, customMedia?: array of MediaItem, scheduledFor?: string format="date-time", platformSpecificData?: object}, scheduledFor?: string format="date-time", publishNow?: boolean default=false, isDraft?: boolean, requiresApproval?: boolean, timezone?: string, visibility?: string enum=["public", "private", "unlisted"], tags?: array of string, hashtags?: array of string, mentions?: array of string, crosspostingEnabled?: boolean, metadata?: object, externalId?: ['string', 'null'] minLength=1 maxLength=255, queuedFromProfile?: string, queueId?: string, tiktokSettings?: TikTokPlatformData, facebookSettings?: FacebookSettings, recycling?: RecyclingConfig}
200  application/json PostUpdateResponse  Post updated
207  application/json PostPublishIncompleteResponse  The post was updated, but the inline publish that followed did not fully succeed.
202  application/json PostPublishIncompleteResponse  Balance billing only. The post was saved, but its X platform found the balance at $0 even after auto top-up.
402    Balance billing only. `publishNow: true` targets X, and the balance is at $0 after auto top-up tried the saved card (code `insufficient_balance` or `usage_limit_reached`). The post was not changed. Add funds at `funding_url`, then send the request again.
400    Invalid request. `code: ACCOUNT_NOTIFICATION_ONLY` means a target account is connected for notifications only (`purpose=notifications`) and cannot publish; reconnect it without the purpose to publish with it.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    Forbidden. A target `accountId` exists but does not belong to the authenticated user, is disconnected (`code: ACCOUNT_DISCONNECTED`), or was connected read-only (`code: account_read_only`, `details.requiredScope: posting`: reconnect it without `scopes`, or with `posting`).
404    The post does not exist, or a target `accountId` does not exist (`code: account_not_found`: the account was deleted or reconnected under a new ID, so refresh account IDs from `GET /v1/accounts`).
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
409    Conflict. One of:
422    Invalid resource state (`invalid_resource_state`): this team does not retain content and the post text was cleared once publishing finished, so the post cannot be changed or published again. Create a new post instead.
```

## deletePost

```text
DELETE /v1/posts/{postId}
Security  bearerAuth
Delete post
Delete a post from Zernio. Upload quota is automatically refunded for draft and scheduled posts.
Source  zernio-python/openapi.yaml:54105
path postId  string
200  application/json PostDeleteResponse  Deleted
400    Cannot delete published posts (`code: invalid_resource_state`). Use `POST /v1/posts/{postId}/unpublish` to delete it from the platforms.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## bulkUploadPosts

```text
POST /v1/posts/bulk-upload
Security  bearerAuth
Bulk upload from CSV
Create multiple posts by uploading a CSV file. Use dryRun=true to validate without creating posts.
Source  zernio-python/openapi.yaml:54175
query dryRun?  boolean default=false
body  multipart/form-data {file?: string format="binary"}
200  application/json BulkUploadResult  Bulk upload results. Returned when every row succeeded (or every row failed).
A mix of successes and failures returns `207` instead, with the same body shape.
207  application/json BulkUploadResult  Partial success: some rows were created and some failed. Body is identical in
shape to the `200` response. Inspect each entry in `results` (`ok` plus `errors`)
to see which rows failed and why.
400    Invalid CSV or validation errors
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Payment required: the account owner has a failed payment. Not returned on dry-run.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Authenticated user not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limit exceeded. Possible causes: API rate limit (requests per minute) or account cooldown (one or more accounts for platforms specified in the CSV are temporarily rate-limited).
```

## bulkDeletePosts

```text
DELETE /v1/posts/bulk-delete
Security  bearerAuth
Delete posts in bulk
Deletes several posts in one call, chosen by ID or by filter.
Source  zernio-python/openapi.yaml:54323
body  application/json {postIds?: array of string maxItems=100, filters?: {status?: string, platform?: string, profileId?: string, createdBy?: string, dateFrom?: string, dateTo?: string, timezone?: string}}
200  application/json {message: string, deletedCount: integer, hiddenCount: integer, skippedPublished: integer}  The posts were deleted or hidden.
400    Neither `postIds` nor `filters` was sent, more than 100 `postIds`, an invalid ID or date, or (with `unauthorizedPosts`) at least one matched post the caller may not delete, in which case nothing was deleted.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A profile-scoped API key does not reach every account of the matched posts.
404    No post matched (`post_not_found`).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## hidePost

```text
POST /v1/posts/{postId}/hide
Security  bearerAuth
Hide post
Hides a post from your Zernio post list and calendar. Works in any status, published included. Nothing changes on the platforms: a published post stays live. To remove it from a platform, use `POST /v1/posts/{postId}/unpublish`; to remove a post that is not published, use `DELETE /v1/posts/{postId}`.
Source  zernio-python/openapi.yaml:54420
path postId  string
200  application/json {post: Post, message: string}  The post, now hidden.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller may not change this post, or a profile-scoped API key does not reach its accounts.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## retryPost

```text
POST /v1/posts/{postId}/retry
Security  bearerAuth
Retry failed post
Immediately retries publishing a failed or partial post and returns the updated post with a per-platform result.
Source  zernio-python/openapi.yaml:54460
path postId  string
body?  application/json PostRetryRequest
200  application/json PostRetryResponse  Retry successful
207  application/json PostRetryResponse  The retry ran, but publishing did not fully succeed. Covers both a partial publish and a retry in which no platform published.
202  application/json PostPublishIncompleteResponse  Balance billing only. The post was saved, but its X platform found the balance at $0 even after auto top-up.
400    Invalid request or state. Distinguish by the `code` field:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Payment required, and the post was not changed. Either the account owner has a failed payment, or (balance billing) the post retries to X and the balance is at $0 after auto top-up tried the saved card: code `insufficient_balance` or `usage_limit_reached`, add funds at `funding_url`, then retry.
403    Forbidden. Distinguish by the `code` field:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post is currently publishing, or another post with identical content is already active for the account within 24 hours (`details` carries `platform`, `accountId` and `existingPostId`). The post was not changed.
422    Invalid resource state (`invalid_resource_state`): this team does not retain content and the post text was cleared once publishing finished, so the post cannot be changed or published again. Create a new post instead.
429    Rate limit exceeded. Possible causes: API rate limit (requests per minute) or account cooldown (temporarily rate-limited due to repeated errors).
```

## reviewPost

```text
POST /v1/posts/{postId}/review
Security  bearerAuth
Approve or reject a post
Approves or rejects a post saved with `requiresApproval: true` (status `pending_approval`).
`approve` schedules the post for its `scheduledFor` and fires the `post.scheduled` webhook. When that time has already passed, the post publishes within a couple of minutes.
`reject` returns the post to `draft`.
Source  zernio-python/openapi.yaml:54606
path postId  string
body  application/json {decision: string enum=["approve", "reject"], comment?: string maxLength=2000}
200  application/json PostGetResponse  The reviewed post
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post is not pending_approval (code: invalid_resource_state), for example because it was already approved or rejected.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## unpublishPost

```text
POST /v1/posts/{postId}/unpublish
Security  bearerAuth
Unpublish post
Deletes a published post from the specified platform. The post record in Zernio is kept but its status is updated to cancelled.
Not supported on Instagram, TikTok, or Snapchat. Threaded posts delete all items. YouTube deletion is permanent.
Source  zernio-python/openapi.yaml:54674
path postId  string
body  application/json {platform: string enum=["threads", "facebook", "twitter", "linkedin", "youtube", "pinterest", "reddit", "bluesky", "googlebusiness", "telegram"], accountId?: string}
200  application/json {success?: boolean, message?: string}  Post deleted from platform
400    Invalid request: platform not supported for deletion, post not on that platform (or not for the given accountId), not published, no platform post ID, or no access token.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post was published to several accounts on this platform and no accountId was sent (ambiguous_account).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Platform API deletion failed
```

## pinPost

```text
POST /v1/posts/{postId}/pin
Security  bearerAuth
Pin post
Pins a published Facebook Page post to the top of its Page. Only Facebook posts can be pinned; any other platform answers 400 `platform_not_supported`. Works for posts on Pages connected through Facebook Login.
Source  zernio-python/openapi.yaml:54758
path postId  string
body  application/json PinPostRequest
200  application/json PinPostResponse  Pin applied on Facebook
400    Invalid request: invalid postId or accountId, the post or the chosen account is not on Facebook (`platform_not_supported`), the Facebook entry is not published or has no platform post ID, no access token, or Facebook rejected the change.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post was published to several Facebook accounts and no accountId was sent (ambiguous_account).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Facebook API call failed
```

## unpinPost

```text
POST /v1/posts/{postId}/unpin
Security  bearerAuth
Unpin post
Unpins a published Facebook Page post from the top of its Page. Only Facebook posts can be unpinned; any other platform answers 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:54830
path postId  string
body  application/json PinPostRequest
200  application/json PinPostResponse  Unpin applied on Facebook
400    Invalid request: invalid postId or accountId, the post or the chosen account is not on Facebook (`platform_not_supported`), the Facebook entry is not published or has no platform post ID, no access token, or Facebook rejected the change.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post was published to several Facebook accounts and no accountId was sent (ambiguous_account).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Facebook API call failed
```

## setPostCommentsEnabled

```text
POST /v1/posts/{postId}/comments-enabled
Security  bearerAuth
Turn comments on or off
Turns comments on or off on a published Instagram post, Reel or carousel, after publishing. Works for accounts connected through Instagram Login and through Facebook Login.
Source  zernio-python/openapi.yaml:54902
path postId  string
body  application/json SetPostCommentsEnabledRequest
200  application/json SetPostCommentsEnabledResponse  Comments setting applied on Instagram
400    Invalid request: invalid postId, accountId or enabled, the post or the chosen account is not on Instagram (`platform_not_supported`), the Instagram entry is not published or has no platform post ID, no access token, or Instagram rejected the change.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post was published to several Instagram accounts and no accountId was sent (ambiguous_account).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Instagram API call failed
```

## editPost

```text
POST /v1/posts/{postId}/edit
Security  bearerAuth
Edit published post
Edit the text of an already-published post. Supported on X, Discord, Facebook, Reddit, LinkedIn, Telegram, Pinterest, Google Business Profile, YouTube, and Slack.
Source  zernio-python/openapi.yaml:54978
path postId  string
body  application/json {platform: string enum=["twitter", "discord", "facebook", "reddit", "linkedin", "telegram", "pinterest", "googlebusiness", "youtube", "slack"], content: string, accountId?: string}
200  application/json {success?: boolean, id?: string, url?: string format="uri", message?: string}  Post edited successfully
400    Invalid request: platform not supported, post not published, edit window expired, not X Premium, or missing content.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post was published to several accounts on this platform and no accountId was sent (ambiguous_account).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Platform API edit failed for a reason the platform did not classify.
```

## updatePostMetadata

```text
POST /v1/posts/{postId}/update-metadata
Security  bearerAuth
Update post metadata
Updates metadata of a published video on the specified platform without re-uploading. Supported on YouTube and Facebook. At least one updatable field is required.
Source  zernio-python/openapi.yaml:55135
path postId  string
body  application/json {platform: string enum=["youtube", "facebook"], videoId?: string, accountId?: string, title?: string maxLength=100, description?: string, tags?: array of string maxLength=100, categoryId?: string, privacyStatus?: string enum=["public", "private", "unlisted"], thumbnailUrl?: string format="uri", madeForKids?: boolean, containsSyntheticMedia?: boolean, playlistId?: string, defaultLanguage?: string, defaultAudioLanguage?: string}
200  application/json {success?: boolean, message?: string, videoId?: string, updatedFields?: array of string}  Metadata updated successfully
400    Invalid request: unsupported platform, a field the platform does not support (Facebook accepts only thumbnailUrl), post not published, a Facebook post that is not a feed video or Reel, missing fields, validation error, or the thumbnail could not be set.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The post was published to several accounts on this platform and no accountId was sent (ambiguous_account).
429    YouTube rate-limited the thumbnail upload for the channel (uploadRateLimitExceeded). Retry later, not immediately.
500    Platform API update failed
503    Facebook is still processing the video, so the cover cannot be set yet. Retry in a few minutes.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Phone Numbers](63-phone-numbers.md)

Next · [Version 1 · Product Catalogs](65-product-catalogs.md)
