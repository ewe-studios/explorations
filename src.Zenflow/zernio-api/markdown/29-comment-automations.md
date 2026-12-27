# Version 1 · Comment Automations

The Comment Automations group contains 8 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Comment Automations operation"]
```


```mermaid
flowchart TD
    N0_0["getCommentLinkTracking"] --> N0_1["Success 200"]
    N1_0["Other responses for getCommentLinkTracking"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getCommentLinkTracking

```text
GET /v1/user/comment-link-tracking
Security  bearerAuth
Get comment-to-DM link tracking
Whether link buttons in comment automation DMs are sent through a tracked redirect so their clicks are counted. On unless turned off. In a workspace the setting is the workspace's.
Source  zernio-python/openapi.yaml:55530
200  application/json {enabled: boolean}  The setting.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateCommentLinkTracking

```text
PATCH /v1/user/comment-link-tracking
Security  bearerAuth
Turn comment-to-DM link tracking on or off
When off, link buttons in comment automation DMs are sent exactly as written and clicks are not counted. In a workspace this changes the workspace's setting, which only its owner or an admin may do.
Source  zernio-python/openapi.yaml:55552
body  application/json {enabled: boolean}
200  application/json {enabled: boolean}  The new setting.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    In a workspace, the caller is not its owner or an admin.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCommentAutomations

```text
GET /v1/comment-automations
Security  bearerAuth
List comment-to-DM automations
List all comment-to-DM automations for a profile. Returns automations with their stats.
Source  zernio-python/openapi.yaml:102672
query profileId?  string
200  application/json {success?: boolean, automations?: array of {id?: string, name?: string, platform?: string enum=["instagram", "facebook", "tiktok", "threads", "linkedin", "youtube"], trigger?: string enum=["comment", "live_comment", "story_reply", "story_mention"], accountId?: string, platformPostId?: string, targetType?: string enum=["post", "ad"], postTitle?: string, postId?: string, keywords?: array of string, matchMode?: string enum=["exact", "contains", "word"], excludeKeywords?: array of string, typoTolerance?: boolean, dmMessage?: string, buttons?: array of DmButton, template?: CommentAutomationTemplate, commentReply?: string, dmMessageVariations?: array of string, commentReplyVariations?: array of string, linkTracking?: boolean, clickTag?: string, dmDelaySeconds?: integer, commentReplyDelaySeconds?: integer, alsoMatchInDms?: boolean, repeatPolicy?: CommentAutomationRepeatPolicy, dedupeSameTextHours?: integer, publicReplyPolicy?: string enum=["after_dm", "always"], actions?: CommentAutomationActions, quickReplies?: array of CommentAutomationQuickReply, dmMedia?: CommentAutomationDmMedia, audience?: CommentAutomationAudience, followGate?: CommentAutomationFollowGate, isActive?: boolean, stats?: CommentAutomationStats, createdAt?: string format="date-time"}}  Automations list
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## createCommentAutomation

```text
POST /v1/comment-automations
Security  bearerAuth
Create comment-to-DM automation
Create a keyword-triggered automation. On Instagram and Facebook, when someone comments a matching keyword (or, with `trigger: story_reply`, replies to your Instagram story with one), they automatically receive a DM.
Source  zernio-python/openapi.yaml:102743
body  application/json {profileId: string, accountId: string, trigger?: string enum=["comment", "live_comment", "story_reply", "story_mention"] default="comment", platformPostId?: string, targetType?: string enum=["post", "ad"] default="post", postId?: string, postTitle?: string, name: string, keywords?: array of string, matchMode?: string enum=["exact", "contains", "word"] default="contains", excludeKeywords?: array of string, typoTolerance?: boolean, dmMessage?: string, buttons?: array of DmButton maxItems=3, template?: allOf(CommentAutomationTemplate), commentReply?: string, dmMessageVariations?: array of string maxItems=5, commentReplyVariations?: array of string maxItems=5, linkTracking?: boolean default=true, clickTag?: string, dmDelaySeconds?: integer minimum=0 maximum=86400, commentReplyDelaySeconds?: integer minimum=0 maximum=86400, alsoMatchInDms?: boolean default=false, audience?: CommentAutomationAudience, followGate?: CommentAutomationFollowGate, repeatPolicy?: CommentAutomationRepeatPolicy, dedupeSameTextHours?: ['integer', 'null'] minimum=1 maximum=8760, publicReplyPolicy?: string enum=["after_dm", "always"] default="after_dm", actions?: CommentAutomationActions, quickReplies?: array of CommentAutomationQuickReply maxItems=13, dmMedia?: oneOf(CommentAutomationDmMedia, null), isActive?: boolean default=true}
200  application/json {success?: boolean, warnings?: array of string, automation?: {id?: string, name?: string, platform?: string enum=["instagram", "facebook", "tiktok", "threads", "linkedin", "youtube"], trigger?: string enum=["comment", "live_comment", "story_reply", "story_mention"], platformPostId?: string, keywords?: array of string, matchMode?: string enum=["exact", "contains", "word"], excludeKeywords?: array of string, typoTolerance?: boolean, dmMessage?: string, buttons?: array of DmButton, template?: CommentAutomationTemplate, commentReply?: string, dmMessageVariations?: array of string, commentReplyVariations?: array of string, linkTracking?: boolean, clickTag?: string, dmDelaySeconds?: integer, commentReplyDelaySeconds?: integer, audience?: CommentAutomationAudience, followGate?: CommentAutomationFollowGate, alsoMatchInDms?: boolean, repeatPolicy?: CommentAutomationRepeatPolicy, dedupeSameTextHours?: integer, publicReplyPolicy?: string enum=["after_dm", "always"], actions?: CommentAutomationActions, quickReplies?: array of CommentAutomationQuickReply, dmMedia?: CommentAutomationDmMedia, isActive?: boolean, stats?: CommentAutomationStats, createdAt?: string format="date-time"}}  Automation created
400    Validation error, including:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
409    An active per-post automation already exists for this platformPostId. Account-wide automations never conflict.
The body carries `code: invalid_resource_state`, `param: platformPostId` and `details.existingAutomationId`.
Treat this answer as "already exists": read or update that automation, or deactivate it first. Retrying the same create returns the same 409.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getCommentAutomation

```text
GET /v1/comment-automations/{automationId}
Security  bearerAuth
Get automation details
Returns an automation with its configuration, stats, and recent trigger logs.
Source  zernio-python/openapi.yaml:103003
path automationId  string
200  application/json {success?: boolean, automation?: {id?: string, name?: string, platform?: string enum=["instagram", "facebook", "tiktok", "threads", "linkedin", "youtube"], trigger?: string enum=["comment", "live_comment", "story_reply", "story_mention"], accountId?: string, platformPostId?: string, targetType?: string enum=["post", "ad"], postId?: string, postTitle?: string, keywords?: array of string, matchMode?: string enum=["exact", "contains", "word"], excludeKeywords?: array of string, typoTolerance?: boolean, dmMessage?: string, buttons?: array of DmButton, template?: CommentAutomationTemplate, commentReply?: string, dmMessageVariations?: array of string, commentReplyVariations?: array of string, linkTracking?: boolean, clickTag?: string, dmDelaySeconds?: integer, commentReplyDelaySeconds?: integer, audience?: CommentAutomationAudience, followGate?: CommentAutomationFollowGate, alsoMatchInDms?: boolean, repeatPolicy?: CommentAutomationRepeatPolicy, dedupeSameTextHours?: integer, publicReplyPolicy?: string enum=["after_dm", "always"], actions?: CommentAutomationActions, quickReplies?: array of CommentAutomationQuickReply, dmMedia?: CommentAutomationDmMedia, isActive?: boolean, stats?: CommentAutomationStats, createdAt?: string format="date-time", updatedAt?: string format="date-time"}, logs?: array of CommentAutomationLog}  Automation details with stats and recent trigger logs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateCommentAutomation

```text
PATCH /v1/comment-automations/{automationId}
Security  bearerAuth
Update automation settings
Update an automation's keywords, DM message, inline buttons, comment reply, post binding, or active status.
Source  zernio-python/openapi.yaml:103076
path automationId  string
body?  application/json {name?: string, trigger?: string enum=["comment", "live_comment", "story_reply", "story_mention"], keywords?: array of string, matchMode?: string enum=["exact", "contains", "word"], excludeKeywords?: array of string, typoTolerance?: boolean, platformPostId?: ['string', 'null'], targetType?: ['string', 'null'] enum=["post", "ad", null], postId?: ['string', 'null'], postTitle?: ['string', 'null'], dmMessage?: string, buttons?: array of DmButton maxItems=3, template?: oneOf(CommentAutomationTemplate, null), commentReply?: string, dmMessageVariations?: array of string maxItems=5, commentReplyVariations?: array of string maxItems=5, linkTracking?: boolean, clickTag?: string, alsoMatchInDms?: boolean, dmDelaySeconds?: integer minimum=0 maximum=86400, commentReplyDelaySeconds?: integer minimum=0 maximum=86400, audience?: CommentAutomationAudience, followGate?: CommentAutomationFollowGate, isActive?: boolean, repeatPolicy?: CommentAutomationRepeatPolicy, dedupeSameTextHours?: ['integer', 'null'] minimum=1 maximum=8760, publicReplyPolicy?: string enum=["after_dm", "always"], actions?: CommentAutomationActions, quickReplies?: array of CommentAutomationQuickReply maxItems=13, dmMedia?: oneOf(CommentAutomationDmMedia, null)}
200  application/json {success?: boolean, warnings?: array of string, automation?: {id?: string, name?: string, platform?: string enum=["instagram", "facebook", "tiktok", "threads", "linkedin", "youtube"], trigger?: string enum=["comment", "live_comment", "story_reply", "story_mention"], accountId?: string, platformPostId?: string, targetType?: string enum=["post", "ad"], keywords?: array of string, matchMode?: string enum=["exact", "contains", "word"], excludeKeywords?: array of string, typoTolerance?: boolean, dmMessage?: string, buttons?: array of DmButton, template?: CommentAutomationTemplate, commentReply?: string, dmMessageVariations?: array of string, commentReplyVariations?: array of string, audience?: CommentAutomationAudience, followGate?: CommentAutomationFollowGate, alsoMatchInDms?: boolean, repeatPolicy?: CommentAutomationRepeatPolicy, dedupeSameTextHours?: integer, publicReplyPolicy?: string enum=["after_dm", "always"], actions?: CommentAutomationActions, quickReplies?: array of CommentAutomationQuickReply, dmMedia?: CommentAutomationDmMedia, linkTracking?: boolean, createdAt?: string format="date-time", isActive?: boolean, stats?: CommentAutomationStats, updatedAt?: string format="date-time"}}  Automation updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    An active automation already exists for the post this request re-binds to
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteCommentAutomation

```text
DELETE /v1/comment-automations/{automationId}
Security  bearerAuth
Delete automation
Delete an automation. Its trigger logs are kept so tracked links already sent in DMs keep redirecting; they are removed with the account.
Source  zernio-python/openapi.yaml:103216
path automationId  string
200  application/json {success?: boolean}  Automation deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCommentAutomationLogs

```text
GET /v1/comment-automations/{automationId}/logs
Security  bearerAuth
List automation logs
Paginated list of every comment that triggered this automation, with send status and commenter info.
Source  zernio-python/openapi.yaml:103244
path automationId  string
query status?  string enum=["pending", "sent", "failed", "skipped", "gated"]
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {success?: boolean, logs?: array of CommentAutomationLog, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}, contentNotRetained?: boolean, misses?: {total?: integer, retentionDays?: integer, samples?: array of {commentText?: ['string', 'null'], commenterName?: ['string', 'null'], excludedBy?: string, at?: string format="date-time"}}}  Trigger logs with pagination
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Changelog](28-changelog.md)

Next · [Version 1 · Commerce](30-commerce.md)
