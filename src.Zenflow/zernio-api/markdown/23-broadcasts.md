# Version 1 · Broadcasts

The Broadcasts group contains 10 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Broadcasts operation"]
```


```mermaid
flowchart TD
    N0_0["listBroadcasts"] --> N0_1["Success 200"]
    N1_0["Other responses for listBroadcasts"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listBroadcasts

```text
GET /v1/broadcasts
Security  bearerAuth
List broadcasts
Returns broadcasts with delivery stats. Filter by status, platform, or profile.
Source  zernio-python/openapi.yaml:100853
query profileId?  string
query status?  string enum=["draft", "scheduled", "sending", "completed", "failed", "cancelled"]
query platform?  string
query limit?  integer default=50
query skip?  integer default=0
200  application/json {success?: boolean, broadcasts?: array of {id?: string, name?: string, description?: string, platform?: string, accountId?: string, accountName?: string, status?: string enum=["draft", "scheduled", "sending", "completed", "failed", "cancelled"], messagePreview?: string, scheduledAt?: string format="date-time", startedAt?: string format="date-time", completedAt?: string format="date-time", recipientCount?: integer, sentCount?: integer, deliveredCount?: integer, readCount?: integer, failedCount?: integer, createdAt?: string format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}}  Broadcasts list
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBroadcast

```text
POST /v1/broadcasts
Security  bearerAuth
Create broadcast draft
Create a broadcast in draft status. Add recipients and then send or schedule it.
Source  zernio-python/openapi.yaml:100910
body  application/json {profileId: string, accountId: string, platform: string enum=["instagram", "facebook", "telegram", "twitter", "bluesky", "reddit", "whatsapp", "sms", "slack", "imessage", "line"], name: string, description?: string, message?: {text?: string, attachments?: array of {type?: string, url?: string, filename?: string} maxItems=10, messageTag?: string enum=["CONFIRMED_EVENT_UPDATE", "POST_PURCHASE_UPDATE", "ACCOUNT_UPDATE", "HUMAN_AGENT"]}, template?: {name?: string, language?: string, components?: array of object, variableMapping?: object}, segmentFilters?: {tags?: array of string, isSubscribed?: boolean, customFields?: object}}
200  application/json {success?: boolean, broadcast?: {id?: string, name?: string, description?: string, platform?: string, accountId?: string, status?: string, createdAt?: string format="date-time"}}  Broadcast created
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBroadcast

```text
GET /v1/broadcasts/{broadcastId}
Security  bearerAuth
Get broadcast details
Returns a broadcast with its full configuration and delivery stats.
Source  zernio-python/openapi.yaml:100997
path broadcastId  string
200  application/json {success?: boolean, broadcast?: {id?: string, name?: string, description?: string, platform?: string, accountId?: string, message?: {text?: string}, template?: {name?: string, language?: string}, segmentFilters?: {tags?: array of string, isSubscribed?: boolean, customFields?: object}, status?: string enum=["draft", "scheduled", "sending", "completed", "failed", "cancelled"], scheduledAt?: string format="date-time", startedAt?: string format="date-time", completedAt?: string format="date-time", recipientCount?: integer, sentCount?: integer, deliveredCount?: integer, readCount?: integer, failedCount?: integer, createdAt?: string format="date-time", updatedAt?: string format="date-time"}}  Broadcast details with stats
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBroadcast

```text
PATCH /v1/broadcasts/{broadcastId}
Security  bearerAuth
Update broadcast
Update a broadcast's name, message, template, or segment filters. Only draft broadcasts can be updated.
Source  zernio-python/openapi.yaml:101043
path broadcastId  string
body?  application/json {name?: string, description?: string, message?: {text?: string, attachments?: array of {type?: string, url?: string, filename?: string} maxItems=10, messageTag?: string enum=["CONFIRMED_EVENT_UPDATE", "POST_PURCHASE_UPDATE", "ACCOUNT_UPDATE", "HUMAN_AGENT"]}, template?: {name?: string, language?: string, variableMapping?: object}, segmentFilters?: object}
200  application/json {success?: boolean, broadcast?: {id?: string, name?: string, description?: string, status?: string, updatedAt?: string format="date-time"}}  Broadcast updated
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBroadcast

```text
DELETE /v1/broadcasts/{broadcastId}
Security  bearerAuth
Delete broadcast
Permanently delete a broadcast. Only drafts can be deleted.
Source  zernio-python/openapi.yaml:101107
path broadcastId  string
200    Broadcast deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendBroadcast

```text
POST /v1/broadcasts/{broadcastId}/send
Security  bearerAuth
Send broadcast now
Immediately start sending a draft broadcast to its recipients.
Source  zernio-python/openapi.yaml:101126
path broadcastId  string
200  application/json {success?: boolean, status?: string enum=["sending", "completed", "failed"], sent?: integer, failed?: integer, recipientCount?: integer}  Broadcast sending started
400    Invalid status or no recipients
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## scheduleBroadcast

```text
POST /v1/broadcasts/{broadcastId}/schedule
Security  bearerAuth
Schedule broadcast for later
Schedule a draft broadcast, or move the date of an already scheduled one, to a future date and time.
Source  zernio-python/openapi.yaml:101157
path broadcastId  string
body  application/json {scheduledAt: string format="date-time"}
200  application/json {success?: boolean, broadcast?: {id?: string, status?: string, scheduledAt?: string format="date-time"}}  Broadcast scheduled
400    Invalid date or status
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## cancelBroadcast

```text
POST /v1/broadcasts/{broadcastId}/cancel
Security  bearerAuth
Cancel broadcast
Cancel a scheduled or in-progress broadcast. Already-sent messages are not affected.
Source  zernio-python/openapi.yaml:101199
path broadcastId  string
200  application/json {success?: boolean, broadcast?: {id?: string, status?: string}}  Broadcast cancelled
400    Cannot cancel in current status
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBroadcastRecipients

```text
GET /v1/broadcasts/{broadcastId}/recipients
Security  bearerAuth
List broadcast recipients
Returns recipients for a broadcast with individual delivery status. Filter by status.
Source  zernio-python/openapi.yaml:101231
path broadcastId  string
query status?  string enum=["pending", "sent", "delivered", "read", "failed"]
query limit?  integer default=50
query skip?  integer default=0
200  application/json {success?: boolean, recipients?: array of {id?: string, contactId?: string, channelId?: string, platformIdentifier?: string, contactName?: ['string', 'null'], status?: string enum=["pending", "sent", "delivered", "read", "failed"], messageId?: string, error?: string, errorCode?: ['integer', 'null'], errorExplanation?: ['string', 'null'], errorTraceId?: ['string', 'null'], sentAt?: string format="date-time", deliveredAt?: string format="date-time", readAt?: string format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}, summary?: {total?: integer, pending?: integer, sent?: integer, delivered?: integer, read?: integer, failed?: integer}}  Recipients list with delivery status
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addBroadcastRecipients

```text
POST /v1/broadcasts/{broadcastId}/recipients
Security  bearerAuth
Add recipients to a broadcast
Add recipients by contact IDs, raw phone numbers, or from the broadcast's segment filters.
Source  zernio-python/openapi.yaml:101295
path broadcastId  string
body  application/json {contactIds?: array of string, phones?: array of string maxItems=20000, useSegment?: boolean}
200  application/json {success?: boolean, added?: integer, skipped?: integer}  Recipients added
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Branded Calling](22-branded-calling.md)

Next · [Version 1 · Business Agent](24-business-agent.md)
