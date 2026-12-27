# Version 1 · Instagram

The Instagram group contains 14 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Instagram operation"]
```


```mermaid
flowchart TD
    N0_0["listInstagramStories"] --> N0_1["Success 200"]
    N1_0["Other responses for listInstagramStories"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listInstagramStories

```text
GET /v1/accounts/{accountId}/instagram/stories
Security  bearerAuth
List active Instagram stories
Returns the IG Business/Creator account's currently-active stories.
Meta keeps stories live for 24h.
Source  zernio-python/openapi.yaml:71517
path accountId  string
query includeExpired?  boolean default=false
query limit?  integer default=100 minimum=1 maximum=500
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {data: array of {id: string, mediaType?: ['string', 'null'], mediaProductType?: ['string', 'null'], mediaUrl?: ['string', 'null'], permalink?: ['string', 'null'], thumbnailUrl?: ['string', 'null'], timestamp?: ['string', 'null'] format="date-time", expired?: boolean, metrics?: {views?: integer, reach?: integer, replies?: integer, shares?: integer, follows?: integer, profileVisits?: integer, linkClicks?: integer, lastUpdated?: ['string', 'null'] format="date-time"}}}  Active stories
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramPublishingLimit

```text
GET /v1/accounts/{accountId}/instagram/publishing-limit
Security  bearerAuth
Get Instagram publishing limit
Returns the account's remaining content-publishing quota for Instagram's rolling
24-hour window, so you can pace publishing and warn before the cap is reached.
Source  zernio-python/openapi.yaml:71600
path accountId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {quotaUsage?: integer, quotaTotal?: integer, quotaDurationSeconds?: integer}  Remaining publishing quota for the rolling window
400    Not an Instagram account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Instagram rejected the request
```

## searchInstagramAudio

```text
GET /v1/accounts/{accountId}/instagram/audio
Security  bearerAuth
Search Instagram audio
Search Instagram's audio catalog (licensed music or original sounds),
or list what is currently trending by omitting `q`. Returns up to ~30
assets; Meta exposes no pagination on this edge.
Source  zernio-python/openapi.yaml:71646
path accountId  string
query audioType  string enum=["music", "original_sound"]
query q?  string minLength=1 maxLength=200
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {audio?: array of InstagramAudioAsset}  Matching audio assets (may be empty)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Instagram rejected the request
```

## getInstagramAudio

```text
GET /v1/accounts/{accountId}/instagram/audio/{audioId}
Security  bearerAuth
Get Instagram audio metadata
Fetch one audio asset's metadata by ID. Use it to re-validate a stored
`audioId` before a scheduled Reel publishes, or to refresh the preview
`downloadUrl` (Meta expires preview URLs after roughly 1.5 days).
Source  zernio-python/openapi.yaml:71710
path accountId  string
path audioId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {audio?: InstagramAudioAsset}  The audio asset
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Instagram rejected the request
```

## getInstagramBusinessDiscovery

```text
GET /v1/accounts/{accountId}/instagram/business-discovery
Security  bearerAuth
Look up a public Instagram Business account
Returns the public profile and most recent media of any Instagram
Business or Creator account, looked up by username through one of your
connected Instagram accounts. Useful for competitor and market research.
Personal accounts and private accounts cannot be looked up.
Source  zernio-python/openapi.yaml:71758
path accountId  string
query username  string maxLength=31
query limit?  integer default=12 minimum=1 maximum=25
200  application/json InstagramBusinessDiscovery  Public profile and recent media
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The account is not reachable by the caller (`account_not_found`), or no public Business or Creator account has that username (`instagram_profile_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## searchInstagramHashtag

```text
GET /v1/accounts/{accountId}/instagram/hashtag-search
Security  bearerAuth
Search public Instagram media by hashtag
Resolves a hashtag to its Instagram hashtag ID, then returns the top
and the recent public media carrying it, read through one of your
connected Instagram accounts. Useful for trend, content and
competitor research.
Source  zernio-python/openapi.yaml:71818
path accountId  string
query hashtag  string maxLength=101
query limit?  integer default=24 minimum=1 maximum=50
200  application/json InstagramHashtagResearch  The hashtag with its top and recent media
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The account is not reachable by the caller (`account_not_found`), or Instagram has no hashtag by that name (`instagram_hashtag_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    The account reached Meta's limit of 30 unique hashtags per rolling 7 days (`instagram_hashtag_search_limit_reached`, type `rate_limit_error`). Hashtags already searched in the window still work.
```

## listInstagramMediaCollaborators

```text
GET /v1/accounts/{accountId}/instagram/media/{mediaId}/collaborators
Security  bearerAuth
List the collaborators of an Instagram post
Returns the accounts invited as collaborators on one of the connected
account's own posts (feed image, Reel or carousel), with whether each
invitation was accepted or is still pending. Use it to check who
accepted a collab post after publishing it.
Source  zernio-python/openapi.yaml:71898
path accountId  string
path mediaId  string
200  application/json {data: array of InstagramMediaCollaborator maxItems=5}  Collaborators of the post
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The account is not reachable by the caller (`account_not_found`), or the media does not exist or does not belong to this account (`resource_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listInstagramLiveMedia

```text
GET /v1/accounts/{accountId}/instagram/live-media
Security  bearerAuth
List the live broadcasts of an Instagram account
Returns the live videos the connected Instagram account is broadcasting right now.
Source  zernio-python/openapi.yaml:71968
path accountId  string
200  application/json {data: array of InstagramLiveMedia}  Live broadcasts in progress
400    Invalid accountId, an account on another platform (`platform_not_supported`) or an account connected with Instagram Login (`instagram_live_media_requires_facebook_login`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the request (`platform_api_error`, for example a missing permission).
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listInstagramTaggedMedia

```text
GET /v1/accounts/{accountId}/instagram/tags
Security  bearerAuth
List the posts an Instagram account is tagged in
Returns the media where other Instagram users photo-tagged the connected
account, newest first. Private media is never returned.
Source  zernio-python/openapi.yaml:72033
path accountId  string
query limit?  integer default=25 minimum=1 maximum=50
query cursor?  string minLength=1 maxLength=1000
200  application/json {data: array of InstagramTaggedMedia, nextCursor: ['string', 'null']}  One page of tagged media
400    Invalid accountId, limit or cursor, an account on another platform (`platform_not_supported`) or an account connected with Instagram Login (`instagram_tagged_media_requires_facebook_login`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the request (`platform_api_error`, for example a missing permission).
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listInstagramCollaborationInvites

```text
GET /v1/accounts/{accountId}/instagram/collaboration-invites
Security  bearerAuth
List the collaboration invites an Instagram account received
Returns the pending invites to co-author other accounts' feed posts, Reels and carousels. Stories are not supported.
Source  zernio-python/openapi.yaml:72113
path accountId  string
query limit?  integer default=25 minimum=1 maximum=50
query cursor?  string minLength=1 maxLength=1000
200  application/json {data: array of InstagramCollaborationInvite, nextCursor: ['string', 'null']}  One page of pending collaboration invites
400    Invalid accountId, limit or cursor, an account on another platform (`platform_not_supported`) or an account connected with Instagram Login (`instagram_collaboration_invites_require_facebook_login`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the call for a missing permission (`reconnect_required`, with `details.requiredPermissions`). Reconnect the account with Facebook Login.
404    The account is not reachable by the caller (`account_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## respondToInstagramCollaborationInvite

```text
POST /v1/accounts/{accountId}/instagram/collaboration-invites/{mediaId}
Security  bearerAuth
Accept or decline an Instagram collaboration invite
Accepts or declines a pending collaboration invite. Accepting shows the post on the account's profile as a co-author.
Source  zernio-python/openapi.yaml:72184
path accountId  string
path mediaId  string maxLength=32
body  application/json {action: string enum=["accept", "decline"]}
200  application/json {success: boolean, mediaId: string, action: string enum=["accept", "decline"]}  Meta recorded the response to the invite
400    Invalid accountId, mediaId or action, an account on another platform (`platform_not_supported`) or an account connected with Instagram Login (`instagram_collaboration_invites_require_facebook_login`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the call for a missing permission (`reconnect_required`, with `details.requiredPermissions`). Reconnect the account with Facebook Login.
404    The account is not reachable by the caller (`account_not_found`), or the media does not exist or has no collaboration invite for this account (`resource_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta did not confirm the response (`platform_api_error`). List the pending invites before retrying.
```

## getInstagramMentionedMedia

```text
GET /v1/accounts/{accountId}/instagram/mentions/media/{mediaId}
Security  bearerAuth
Get a post that mentions an Instagram account in its caption
Returns a post in which another Instagram user @mentioned the
connected account in the caption. Meta sends the media ID in its
mention notification and offers no list of mentions, so this reads one
mention by ID. Mentions in Stories are not supported by Meta.
Source  zernio-python/openapi.yaml:72266
path accountId  string
path mediaId  string maxLength=32
200  application/json InstagramMentionedMedia  Get a post that mentions an Instagram account in its caption
400    Invalid accountId or mediaId, an account on another platform (`platform_not_supported`), an account connected with Instagram Login (`instagram_mentions_require_facebook_login`), or a Meta rejection (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the request (`platform_api_error`, for example a missing permission).
404    The account is not reachable by the caller (`account_not_found`), or the media does not exist or does not mention the account in its caption, or Meta does not serve it as organic media (`resource_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramMentionedComment

```text
GET /v1/accounts/{accountId}/instagram/mentions/comments/{commentId}
Security  bearerAuth
Get a comment that mentions an Instagram account
Returns a comment in which another Instagram user @mentioned the connected account, with the post it was left on.
Source  zernio-python/openapi.yaml:72328
path accountId  string
path commentId  string maxLength=32
200  application/json InstagramMentionedComment  Get a comment that mentions an Instagram account
400    Invalid accountId or commentId, an account on another platform (`platform_not_supported`), an account connected with Instagram Login (`instagram_mentions_require_facebook_login`), or a Meta rejection (`platform_api_error`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is not scoped to this account, or Meta refused the request (`platform_api_error`, for example a missing permission).
404    The account is not reachable by the caller (`account_not_found`), or the comment does not exist or does not mention the account, or Meta does not serve it as organic media (`resource_not_found`).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInstagramStoryInsights

```text
GET /v1/accounts/{accountId}/instagram/stories/{storyId}/insights
Security  bearerAuth
Get Instagram story insights
Returns metrics for a single story. The `source` field discriminates between four states:
Source  zernio-python/openapi.yaml:72389
path accountId  string
path storyId  string
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {data: {source: string enum=["live", "archived", "cached", "unavailable"], metrics: {views: integer, reach: integer, replies: integer, shares: integer, navigation: integer, tapsForward: integer, tapsBack: integer, exits: integer, swipesForward: integer, profileVisits: integer, follows: integer, reposts: integer, totalInteractions: integer, linkClicks: integer}}}  Story insights
400    Invalid request.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Instagram rejected the request.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Inbox Analytics](51-inbox-analytics.md)

Next · [Version 1 · Invites](53-invites.md)
