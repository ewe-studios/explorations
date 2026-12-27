# Version 1 · Messages

The Messages group contains 26 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Messages operation"]
```


```mermaid
flowchart TD
    N0_0["listInboxConversations"] --> N0_1["Success 200"]
    N1_0["Other responses for listInboxConversations"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listInboxConversations

```text
GET /v1/inbox/conversations
Security  bearerAuth
List conversations
Fetch conversations (DMs) from all connected messaging accounts in a single API call. Supports filtering by profile and platform. Results are aggregated and deduplicated.
Source  zernio-python/openapi.yaml:81886
query profileId?  string
query platform?  string enum=["facebook", "instagram", "twitter", "bluesky", "reddit", "telegram", "whatsapp", "imessage", "sms", "line", "wechat", "googlechat"]
query updatedSince?  string format="date-time"
query status?  string enum=["active", "archived"]
query folder?  string enum=["inbox", "requests"] default="inbox"
query sortOrder?  string enum=["asc", "desc"] default="desc"
query limit?  integer default=50 minimum=1 maximum=100
query cursor?  string
query accountId?  string
query tags?  string
query unread?  boolean
200  application/json {data?: array of {id?: string, platform?: string, accountId?: string, accountUsername?: string, pageId?: ['string', 'null'], participantId?: string, participantName?: ['string', 'null'], contentNotRetained?: boolean, participantPicture?: ['string', 'null'], participantVerifiedType?: ['string', 'null'] enum=["blue", "government", "business", "none"], businessScopedUserId?: string, whatsappUsername?: string, lastMessage?: ['string', 'null'], updatedTime?: string format="date-time", updatedAt?: string format="date-time", status?: string enum=["active", "archived"], unreadCount?: ['integer', 'null'] maximum=1000, threadControl?: string enum=["app", "ai_agent", "other"], folder?: string enum=["requests"], isGroup?: boolean, url?: ['string', 'null'], instagramProfile?: {isFollower?: ['boolean', 'null'], isFollowing?: ['boolean', 'null'], followerCount?: ['integer', 'null'], isVerified?: ['boolean', 'null'], fetchedAt?: ['string', 'null'] format="date-time"}, metadata?: InboxConversationAdMetadata, adAttribution?: ConversationAdAttribution}, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}, sync?: {nextUpdatedSince?: ['string', 'null'] format="date-time"}, meta?: {accountsQueried?: integer, accountsFailed?: integer, failedAccounts?: array of {accountId?: string, accountUsername?: ['string', 'null'], platform?: string, error?: string, code?: ['string', 'null'], retryAfter?: ['integer', 'null']}, lastUpdated?: string format="date-time", accountsSkipped?: array of {accountId?: string, platform?: string}}}  Aggregated conversations
400    Invalid query, a platform without direct messages (PLATFORM_NOT_SUPPORTED), or folder=requests on one account Meta will not list the folder for (PLATFORM_LIMITATION).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createInboxConversation

```text
POST /v1/inbox/conversations
Security  bearerAuth
Create conversation
Start a direct message conversation with a user. If a conversation with that recipient already exists, the message is added to the existing thread.
Source  zernio-python/openapi.yaml:82127
body  application/json {accountId: string, participantId?: string, participantUsername?: string, message?: string, subject?: string maxLength=998, cc?: array of string format="email" maxItems=50, skipDmCheck?: boolean default=false, templateName?: string, category?: string enum=["utility"], linkPreview?: boolean default=true, templateLanguage?: string, templateParams?: array of string, templateButtonParams?: array of {index: integer minimum=0 maximum=9, subType: string enum=["url", "copy_code", "flow"], value: string minLength=1} maxItems=10, templateCards?: array of {cardIndex: integer minimum=0 maximum=9, params?: array of string, headerMedia?: {type: string enum=["image", "video", "document"], link?: string, id?: string}, buttons?: array of {index: integer minimum=0 maximum=1, subType: string enum=["quick_reply", "url"], value: string minLength=1} maxItems=2} maxItems=10, headerMedia?: {type: string enum=["image", "video", "document"], link?: string, id?: string, filename?: string}, headerLocation?: {latitude: number, longitude: number, name?: string, address?: string}} or multipart/form-data {accountId: string, participantId?: string, participantUsername?: string, message?: string, attachment?: string format="binary", skipDmCheck?: string enum=["true", "false"] default="false"}
201  application/json {success?: boolean, data?: {messageId?: string, conversationId?: string, participantId?: string, participantName?: ['string', 'null'], participantUsername?: ['string', 'null']}}  Conversation created successfully
400    Validation error or platform not supported. Specific cases:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), profile limit reached, or a sandbox send with a template other than the locked sandbox template.
404    Account or recipient user not found (Reddit: PARTICIPANT_NOT_FOUND when the u/username does not exist)
409    iMessage only. The contact opted out of this sender (recipient_opted_out); or this contact has never written to the sender and either the sender lacks the add-on for new contacts or three messages already went out and the contact has not replied (recipient_must_message_first).
422    Recipient does not accept DMs from this account (X), or does not accept direct messages from you (Reddit)
429    X API rate limit exceeded, Reddit rate limit reached, Meta rejected the WhatsApp template-definition lookup (a lookup failure sends no message), or an iMessage sender reached its new-contact pacing or warm-up limit (new_contact_limit; the error says when to retry).
502    Both WhatsApp cases carry code `platform_api_error`; only the lookup failure has `details.phase: template_lookup`:
default    Meta rejected the WhatsApp template-definition lookup with another upstream status. No message was sent.
```

## getInboxUnreadCount

```text
GET /v1/inbox/unread-count
Security  bearerAuth
Count unread conversations
Count the conversations holding at least one unread incoming message, across the connected messaging accounts. Use it for an unread badge instead of paging GET /v1/inbox/conversations?unread=true, which lists the same conversations.
Source  zernio-python/openapi.yaml:82626
query profileId?  string
query platform?  string enum=["facebook", "instagram", "twitter", "bluesky", "reddit", "telegram", "whatsapp", "sms", "rcs", "slack", "tiktok", "imessage", "line", "wechat", "googlechat", "google", "microsoft", "imap"]
query accountId?  string
query status?  string enum=["active", "archived"]
200  application/json {data?: {unreadConversations?: integer minimum=0 maximum=1000, capped?: boolean}, meta?: {accountsQueried?: integer, accountsSkipped?: array of {accountId?: string, platform?: string}}}  Unread conversation count
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## searchInboxConversations

```text
GET /v1/inbox/conversations/search
Security  bearerAuth
Search conversations
Search your conversations two ways at once, and get back the matching conversations, most-recent match first.
Source  zernio-python/openapi.yaml:82704
query query  string minLength=2 maxLength=200
query direction?  string enum=["incoming", "outgoing"]
query profileId?  string
query platform?  string enum=["facebook", "instagram", "telegram", "whatsapp", "sms", "rcs", "slack", "imessage", "line", "wechat", "googlechat"]
query accountId?  string
query limit?  integer default=20 minimum=1 maximum=50
query cursor?  string
200  application/json {data?: array of {conversation?: {id?: string, platform?: string, accountId?: string, participantId?: ['string', 'null'], participantName?: ['string', 'null'], participantUsername?: ['string', 'null'], participantPicture?: ['string', 'null'], contentNotRetained?: boolean, businessScopedUserId?: string, whatsappUsername?: string, status?: string enum=["active", "archived"], lastMessage?: ['string', 'null'], lastMessageAt?: ['string', 'null'] format="date-time"}, matchCount?: integer, matches?: array of {id?: string, text?: ['string', 'null'], direction?: string enum=["incoming", "outgoing"], timestamp?: string format="date-time"}}, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}, meta?: {accountsQueried?: integer, accountsFailed?: integer, failedAccounts?: array of {accountId?: string, accountUsername?: ['string', 'null'], platform?: string, error?: string}, lastUpdated?: string format="date-time", contentNotRetained?: boolean, accountsSkipped?: array of {accountId?: string, platform?: string}}}  Conversations containing the query, most recent match first
400    Invalid query, unsupported platform, or malformed cursor
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInboxConversation

```text
GET /v1/inbox/conversations/{conversationId}
Security  bearerAuth
Get conversation
Retrieve details and metadata for a specific conversation. Requires accountId query parameter.
Source  zernio-python/openapi.yaml:82849
path conversationId  string
query accountId  string
200  application/json {data?: {id?: string, accountId?: string, accountUsername?: string, pageId?: ['string', 'null'], platform?: string, status?: string enum=["active", "archived"], participantName?: ['string', 'null'], contentNotRetained?: boolean, participantId?: string, participantVerifiedType?: ['string', 'null'] enum=["blue", "government", "business", "none"], businessScopedUserId?: string, whatsappUsername?: string, lastMessage?: ['string', 'null'], lastMessageAt?: string format="date-time", updatedTime?: string format="date-time", participants?: array of {id?: string, name?: string}, instagramProfile?: {isFollower?: ['boolean', 'null'], isFollowing?: ['boolean', 'null'], followerCount?: ['integer', 'null'], isVerified?: ['boolean', 'null'], fetchedAt?: ['string', 'null'] format="date-time"}, metadata?: InboxConversationAdMetadata, adAttribution?: ConversationAdAttribution}}  Conversation details
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Conversation not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateInboxConversation

```text
PUT /v1/inbox/conversations/{conversationId}
Security  bearerAuth
Update conversation status
Archive or activate a conversation. Requires accountId in request body.
Source  zernio-python/openapi.yaml:82946
path conversationId  string
body  application/json {accountId: string, status: string enum=["active", "archived"]}
200  application/json {success?: boolean, data?: {id?: string, accountId?: string, status?: string enum=["active", "archived"], platform?: string, updatedAt?: string format="date-time"}}  Conversation updated
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Conversation not found (WhatsApp only; other platforms upsert)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteInboxConversation

```text
DELETE /v1/inbox/conversations/{conversationId}
Security  bearerAuth
Delete conversation
Permanently deletes Zernio's stored copy of one conversation and every message in it, in one transaction, and unlinks the contact channel that pointed at it.
Source  zernio-python/openapi.yaml:82999
path conversationId  string
query accountId  string
200  application/json {success?: boolean, data?: {id?: string, accountId?: string, platform?: string, deletedMessages?: integer}}  Conversation deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getInboxConversationMessages

```text
GET /v1/inbox/conversations/{conversationId}/messages
Security  bearerAuth
List messages
Fetch messages for a specific conversation, with cursor-based pagination and ordering control.
Source  zernio-python/openapi.yaml:83064
path conversationId  string
query accountId?  string
query limit?  integer default=100 minimum=1 maximum=100
query cursor?  string
query sortOrder?  string enum=["asc", "desc"] default="asc"
200  application/json {status?: string, pagination?: {hasMore?: boolean, nextCursor?: ['string', 'null']}, sortOrderApplied?: string enum=["asc", "desc"], messages?: array of {id?: string, conversationId?: string, accountId?: string, platform?: string, message?: ['string', 'null'], contentNotRetained?: boolean, senderId?: string, senderName?: ['string', 'null'], senderVerifiedType?: ['string', 'null'] enum=["blue", "government", "business", "none"], direction?: string enum=["incoming", "outgoing"], createdAt?: string format="date-time", attachments?: array of {id?: string, type?: string, originalType?: string, mimeType?: string, url?: string, unavailableReason?: string enum=["platform_access", "processing", "download_failed"], refreshUrl?: ['string', 'null'], filename?: ['string', 'null'], previewUrl?: ['string', 'null'], payload?: object}, subject?: ['string', 'null'], storyReply?: {storyId?: string, storyUrl?: string}, isStoryMention?: boolean, noRenderableContent?: boolean, isEdited?: boolean, editedAt?: ['string', 'null'] format="date-time", editCount?: integer, editHistory?: array of InboxMessageEditHistoryEntry, isDeleted?: boolean, deletedAt?: ['string', 'null'] format="date-time", deliveryStatus?: ['string', 'null'] enum=["sent", "delivered", "read", "played", "failed", "deleted"], deliveredAt?: ['string', 'null'] format="date-time", readAt?: ['string', 'null'] format="date-time", sentAt?: ['string', 'null'] format="date-time", deliveryError?: {code?: integer, title?: string, message?: string, details?: string, href?: string format="uri"}, reactions?: array of {emoji?: string, fromMe?: boolean, reactedAt?: string format="date-time"}, metadata?: object, sentVia?: ['string', 'null'] enum=["human", "api", "broadcast", "sequence", "workflow", "comment_automation", "bulk-api", null]}, lastUpdated?: string format="date-time"}  Messages in conversation
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account not found, or (without `accountId`) no conversation with this id on an account you can access. With `accountId` on a WhatsApp account other than the shared sandbox, also `CONVERSATION_NOT_FOUND` when that account has no conversation with this id.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## sendInboxMessage

```text
POST /v1/inbox/conversations/{conversationId}/messages
Security  bearerAuth
Send message
Send a message in a conversation. Supports text, attachments, quick replies, buttons, templates, and message tags. Attachment and interactive message support varies by platform.
Source  zernio-python/openapi.yaml:83360
path conversationId  string
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string, message?: string, attachmentUrl?: string, category?: string enum=["utility"], linkPreview?: boolean default=true, attachmentType?: string enum=["image", "video", "audio", "file", "sticker"], attachmentName?: string, voiceNote?: boolean, subject?: string maxLength=1000, cc?: array of string format="email" maxItems=50, effect?: string enum=["slam", "loud", "gentle", "invisibleInk", "echo", "spotlight", "balloons", "confetti", "love", "lasers", "fireworks", "shootingStar", "celebration"], contactCard?: boolean, channel?: string enum=["imessage", "sms", "rcs", "whatsapp"], sharedMediaId?: string, sticker?: string enum=["like_heart"], quickReplies?: array of {title: string maxLength=20, payload: string, imageUrl?: string} maxItems=13, buttons?: array of {type: string enum=["url", "postback", "phone"], title: string maxLength=20, url?: string, payload?: string, phone?: string} maxItems=3, template?: {type?: string enum=["generic"], imageAspectRatio?: string enum=["horizontal", "square"], elements?: array of {title?: string maxLength=80, subtitle?: string, imageUrl?: string, buttons?: array of {type?: string enum=["url", "postback"], title?: string maxLength=20, url?: string, payload?: string} maxItems=3, name?: string, language?: string, components?: array of object} maxItems=10}, interactive?: {type: string enum=["list", "cta_url", "flow", "location_request_message", "request_contact_info", "voice_call", "product", "product_list", "catalog_message", "carousel", "address_message"], header?: {type?: string enum=["text", "image", "video", "document"], text?: string, image?: {link?: string}, video?: {link?: string}, document?: {link?: string}}, body?: {text: string}, footer?: {text?: string}, action?: oneOf({button: string, sections: array of {title?: string, rows: array of {id: string, title: string, description?: string} minItems=1 maxItems=10} minItems=1 maxItems=10}, {name: string enum=["cta_url"], parameters: {display_text: string, url: string format="uri"}}, {name: string enum=["voice_call"], parameters?: {display_text?: string maxLength=20, ttl_minutes?: integer minimum=1 maximum=43200, payload?: string maxLength=512}}, {name: string enum=["flow"], parameters: {flow_message_version?: string enum=["3"], flow_token: string, flow_id: string, flow_cta: string, flow_action: string enum=["navigate", "data_exchange"], flow_action_payload?: {screen?: string, data?: object}, mode?: string enum=["draft"]}}, {name: string enum=["send_location"]}, {name: string enum=["request_contact_info"]}, {catalog_id: string, product_retailer_id: string}, {catalog_id: string, sections: array of {title?: string, product_items: array of {product_retailer_id: string} minItems=1} minItems=1 maxItems=10}, {name: string enum=["catalog_message"], parameters?: {thumbnail_product_retailer_id?: string}}, {cards: array of {card_index?: integer minimum=0 maximum=9, type?: string, header?: object, body?: object, action?: object} minItems=2 maxItems=10}, {name: string enum=["address_message"], parameters: {country: string, values?: object, saved_addresses?: array of object, validation_errors?: object}})}, replyMarkup?: {type?: string enum=["inline_keyboard", "reply_keyboard"], keyboard?: array of array of {text?: string, callbackData?: string maxLength=64, url?: string}, oneTime?: boolean default=true}, messagingType?: string enum=["RESPONSE", "UPDATE", "MESSAGE_TAG"], messageTag?: string enum=["CONFIRMED_EVENT_UPDATE", "POST_PURCHASE_UPDATE", "ACCOUNT_UPDATE", "HUMAN_AGENT"], replyTo?: string, location?: {latitude: number, longitude: number, name?: string, address?: string}, contacts?: array of {name: {formatted_name: string, first_name?: string, last_name?: string}, phones?: array of {phone?: string, type?: string}, emails?: array of {email?: string, type?: string}}, commerce?: CommerceMessageRef} or multipart/form-data {accountId: string, message?: string, attachment?: string format="binary", quickReplies?: string, buttons?: string, template?: string, replyMarkup?: string, messagingType?: string enum=["RESPONSE", "UPDATE", "MESSAGE_TAG"], messageTag?: string enum=["CONFIRMED_EVENT_UPDATE", "POST_PURCHASE_UPDATE", "ACCOUNT_UPDATE", "HUMAN_AGENT"], replyTo?: string, voiceNote?: string enum=["true"]}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
200  application/json {success?: boolean, warnings?: array of {code: string enum=["ignored_field"], param: string enum=["replyTo"], message: string}, data?: {messageId?: string, conversationId?: string, attachments?: array of {type?: string, url?: string}, messageIds?: array of string, partialFailure?: {part?: string enum=["text"], error?: string, platformError?: {code?: integer, subcode?: integer, fbtraceId?: string, type?: string}}}}  Message sent
400    Bad request, e.g.:
500    The platform rejected or failed the send. Meta 5xx failures arrive as a `502` platform_error envelope instead (code platform_api_error, with platform and platformError set).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox), a sandbox send with a template other than the locked sandbox template, or Meta rejected the send outside the messaging window (type platform_error, code platform_api_error, platform, platformError with code/subcode/fbtraceId/type).
409    Conflict. One of:
422    Idempotency-Key reused with a different request, or the audio at attachmentUrl could not be downloaded (code attachment_fetch_failed, param attachmentUrl, the upstream HTTP status in the message): the URL is private, expired or gone. Nothing was sent.
429    Rate limited. Either the connected account's upstream platform quota is exhausted (code rate_limited, see Retry-After; Reddit allows 1000 requests per 10 minutes per connected user; TikTok code 40100 also lands here with platform and platformError set), or Meta rejected the WhatsApp template-definition lookup (code platform_api_error). No message was sent.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502    - The WhatsApp account has no Business Account ID, or the platform returned an upstream failure (a template with no approved variant in that language is a 400). No WhatsApp template message is sent when definition lookup fails.
- A WhatsApp, Facebook or Instagram send that Meta answers with a server error (5xx, e.g. WhatsApp code 131000) is a `502` `platform_api_error` that may have reached the recipient: Meta did not say whether it was delivered.
- Sending it again can deliver it twice, so retry only if a duplicate is acceptable. A retry with the same Idempotency-Key replays this `502` without sending, so a resend needs a new key.
default    Meta rejected the WhatsApp template-definition lookup with another upstream status. No message was sent.
```

## editInboxMessage

```text
PATCH /v1/inbox/conversations/{conversationId}/messages/{messageId}
Security  bearerAuth
Edit message
Edit a previously sent message. Platform support:
- Telegram: text and/or reply markup, any time
- 'iMessage: text only, within 15 minutes of sending (Apple''s limit; 409 `edit_window_expired` after that). Group messages included. The stored message keeps its edit history.'
- All others: returns 400
Source  zernio-python/openapi.yaml:84229
path conversationId  string
path messageId  string
body  application/json {accountId: string, text?: string, replyMarkup?: {type?: string enum=["inline_keyboard"], keyboard?: array of array of {text?: string, callbackData?: string, url?: string}}}
200  application/json {success?: boolean, data?: {messageId?: integer}}  Message edited
400    Not supported or invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteInboxMessage

```text
DELETE /v1/inbox/conversations/{conversationId}/messages/{messageId}
Security  bearerAuth
Delete message
Delete a message from a conversation. Platform support varies:
Source  zernio-python/openapi.yaml:84304
path conversationId  string
path messageId  string
query accountId  string
200  application/json {success?: boolean}  Message deleted
400    Platform does not support deletion or invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendTypingIndicator

```text
POST /v1/inbox/conversations/{conversationId}/typing
Security  bearerAuth
Send typing indicator
Show a typing indicator in a conversation.
Source  zernio-python/openapi.yaml:84363
path conversationId  string
body  application/json {accountId: string}
200  application/json {success?: boolean}  Typing indicator sent (or no-op on unsupported platforms)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setConversationThreadControl

```text
POST /v1/inbox/conversations/{conversationId}/thread-control
Security  bearerAuth
Change who answers a conversation (handover)
Changes who answers a conversation: Meta Business Agent handover on WhatsApp, Meta's conversation routing on Facebook and Instagram. On Instagram, Conversation Routing replaced the Handover Protocol in October 2025 and kept the thread-control calls below.
Source  zernio-python/openapi.yaml:84428
path conversationId  string
body  application/json {accountId: string, action: string enum=["release", "take", "pass", "request"], target?: string enum=["ai_agent"], targetAppId?: string, metadata?: string maxLength=2000}
200  application/json {success?: boolean, control?: {owner?: string enum=["app", "ai_agent", "other"], ownerAppId?: string}}  Control transferred (or, for request, asked for)
400    Invalid field, take / request on an Instagram account connected with Instagram Login (code platform_not_supported), or Meta refused the handover (code platform_api_error, for example Meta code 27 when conversation routing does not allow Zernio to take the thread)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getMessengerContact

```text
GET /v1/inbox/conversations/{conversationId}/messenger-contact
Security  bearerAuth
Get a Messenger contact's language, time zone and gender
Reads the language, time zone and gender of the person in a Facebook Messenger conversation, live from Meta with the Page token.
Source  zernio-python/openapi.yaml:84534
path conversationId  string
query accountId  string
200  application/json {data?: {locale: ['string', 'null'], timezone: ['number', 'null'], gender: ['string', 'null']}}  The contact's details
400    Invalid accountId, a conversation that is not on Facebook (code platform_not_supported), or Meta refused the read (code platform_api_error)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta did not name the person in the thread, or Meta failed (code platform_api_error)
```

## acceptConversationRequest

```text
POST /v1/inbox/conversations/{conversationId}/accept
Security  bearerAuth
Accept a message request
Accept a Facebook or Instagram Message Request by replying to it.
Source  zernio-python/openapi.yaml:84609
path conversationId  string
body  application/json {accountId: string, message: string minLength=1}
200  application/json {success?: boolean, data?: {messageId?: string}}  Reply sent, the request is accepted
400    Invalid body, or an account that is not Facebook or Instagram (PLATFORM_NOT_SUPPORTED)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox) or plan limit reached.
404    Account or conversation not found
409    The same Idempotency-Key is still processing, or another app owns the thread under Meta's conversation routing (code not_thread_owner, `details.ownerAppId` names it when Meta says). Take control with thread-control first (accounts connected through a Facebook Page only; an Instagram Login connection cannot take).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listInboxLabels

```text
GET /v1/inbox/labels
Security  bearerAuth
List the Page's conversation labels
Facebook Messenger only. Lists the custom labels defined on the Page (Graph `/{page-id}/custom_labels`). Other platforms answer 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:84685
query accountId  string
200  application/json {labels?: array of {id?: string, name?: string}}  The Page's labels
400    Invalid accountId, or an account that is not Facebook (platform_not_supported), or Meta refusing for good (platform_api_error with Meta's error_user_title and error_user_msg in the message, e.g. the Page has not accepted the label privacy terms, subcode 2018344, in platformError). A transient Meta failure answers 502
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account not found
422    No Facebook Page is selected on this account (linked_account_required); reconnect it and select the Page
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createInboxLabel

```text
POST /v1/inbox/labels
Security  bearerAuth
Create a conversation label
Facebook Messenger only. Creates a custom label on the Page (Graph `POST /{page-id}/custom_labels`). Other platforms answer 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:84735
body  application/json {accountId: string, name: string minLength=1}
201  application/json {label?: {id?: string, name?: string}}  Label created
400    Invalid body, or an account that is not Facebook (platform_not_supported), or Meta refusing for good (platform_api_error with Meta's error_user_title and error_user_msg in the message, e.g. the Page has not accepted the label privacy terms, subcode 2018344, in platformError). A transient Meta failure answers 502
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Facebook Page is selected on this account (linked_account_required); reconnect it and select the Page
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteInboxLabel

```text
DELETE /v1/inbox/labels/{labelId}
Security  bearerAuth
Delete a conversation label
Facebook Messenger only. Deletes a custom label from the Page (Graph `DELETE /{label-id}`), which also removes it from every conversation. The id must be one of the Page's custom labels, otherwise 404 `resource_not_found`. Other platforms answer 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:84793
path labelId  string
query accountId  string
200  application/json {success?: boolean}  Label deleted
400    Invalid id, or an account that is not Facebook (platform_not_supported), or Meta refusing for good (platform_api_error with Meta's error_user_title and error_user_msg in the message, e.g. the Page has not accepted the label privacy terms, subcode 2018344, in platformError). A transient Meta failure answers 502
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account not found, or the label is not one of the Page's custom labels
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Facebook Page is selected on this account (linked_account_required); reconnect it and select the Page
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listConversationLabels

```text
GET /v1/inbox/conversations/{conversationId}/labels
Security  bearerAuth
List the labels on a conversation
Facebook Messenger only. Lists the Page's custom labels applied to the person in this conversation (Graph `/{psid}/custom_labels`). Other platforms answer 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:84846
path conversationId  string
query accountId  string
200  application/json {labels?: array of {id?: string, name?: string}}  The labels on the conversation's participant
400    Invalid accountId, or an account that is not Facebook (platform_not_supported), or Meta refusing for good (platform_api_error with Meta's message, e.g. the Page has not accepted the label privacy terms, subcode 2018344, in platformError). A transient Meta failure answers 502
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found
422    No Facebook Page is selected on this account (linked_account_required); reconnect it and select the Page
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addConversationLabel

```text
POST /v1/inbox/conversations/{conversationId}/labels
Security  bearerAuth
Add a label to a conversation
Facebook Messenger only. Applies one of the Page's custom labels to the person in this conversation (Graph `POST /{label-id}/label?user={psid}`). The id must be one of the Page's custom labels, otherwise 404 `resource_not_found`. Other platforms answer 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:84901
path conversationId  string
body  application/json {accountId: string, labelId: string}
200  application/json {success?: boolean}  Label added
400    Invalid body, or an account that is not Facebook (platform_not_supported), or Meta refusing for good (platform_api_error with Meta's message in platformError). A transient Meta failure answers 502
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found, or the label is not one of the Page's custom labels
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Facebook Page is selected on this account (linked_account_required); reconnect it and select the Page
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeConversationLabel

```text
DELETE /v1/inbox/conversations/{conversationId}/labels/{labelId}
Security  bearerAuth
Remove a label from a conversation
Facebook Messenger only. Removes one of the Page's custom labels from the person in this conversation (Graph `DELETE /{label-id}/label?user={psid}`). The label itself stays on the Page. The id must be one of the Page's custom labels, otherwise 404 `resource_not_found`. Other platforms answer 400 `platform_not_supported`.
Source  zernio-python/openapi.yaml:84962
path conversationId  string
path labelId  string
query accountId  string
200  application/json {success?: boolean}  Label removed
400    Invalid id, or an account that is not Facebook (platform_not_supported), or Meta refusing for good (platform_api_error with Meta's message in platformError). A transient Meta failure answers 502
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found, or the label is not one of the Page's custom labels
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    No Facebook Page is selected on this account (linked_account_required); reconnect it and select the Page
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## markConversationRead

```text
POST /v1/inbox/conversations/{conversationId}/read
Security  bearerAuth
Mark a conversation as read
Marks all unread incoming messages in the conversation as read.
Source  zernio-python/openapi.yaml:85019
path conversationId  string
body  application/json {accountId: string}
200  application/json {success?: boolean, markedCount?: integer}  Conversation marked read
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account or conversation not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addMessageReaction

```text
POST /v1/inbox/conversations/{conversationId}/messages/{messageId}/reactions
Security  bearerAuth
Add reaction
Add an emoji reaction to a message.
Source  zernio-python/openapi.yaml:85090
path conversationId  string
path messageId  string
body  application/json {accountId: string, emoji: string}
200  application/json {success?: boolean, messageId?: string, platformMessageId?: string}  The platform accepted the reaction request. This does not guarantee the reaction was placed: the platform never confirms what it acted on.
400    Platform does not support reactions or invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account, conversation or message not found (message_not_found when messageId does not resolve to a message in this conversation)
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeMessageReaction

```text
DELETE /v1/inbox/conversations/{conversationId}/messages/{messageId}/reactions
Security  bearerAuth
Remove reaction
Remove a reaction from a message.
Source  zernio-python/openapi.yaml:85157
path conversationId  string
path messageId  string
query accountId  string
200  application/json {success?: boolean, messageId?: string, platformMessageId?: string}  The platform accepted the removal request. This does not guarantee a reaction was removed: the platform never confirms what it acted on, and a reaction placed by the other participant cannot be removed (platform rule). Check `fromMe` on GET /messages to know who placed a reaction.
400    Platform does not support reactions or invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account, conversation or message not found (message_not_found when messageId does not resolve to a message in this conversation)
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadMediaDirect

```text
POST /v1/media/upload-direct
Security  bearerAuth
Upload media file
Upload a media file using API key authentication and get back a publicly accessible URL. The URL can be used as attachmentUrl when sending inbox messages.
Source  zernio-python/openapi.yaml:85220
body  multipart/form-data {file: string format="binary", contentType?: string}
200  application/json {url?: string, filename?: string, contentType?: string, size?: integer}  File uploaded successfully
400    No file provided, file too large, or (code `media_empty_or_corrupt`) the file is empty or corrupt: 0 bytes, a video under 10 KB, an MP4/MOV cut short or without a video track, or an image whose bytes are no image. `details.files` names the file and the `reason`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getMessageAttachment

```text
GET /v1/inbox/conversations/{conversationId}/messages/{messageId}/attachments/{index}
Security  bearerAuth
Resolve message attachment
Resolve one attachment on a message to a media url that works right now.
Source  zernio-python/openapi.yaml:85954
path conversationId  string
path messageId  string
path index  integer minimum=0
query accountId  string
query format?  string enum=["redirect", "json"] default="redirect"
200  application/json {status?: string, url?: string, refreshed?: boolean}  Resolved url (only when format=json)
302    Redirect to the live media url
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account, conversation, message or attachment not found, or the platform no longer serves the media
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Connect](03-connect.md)

Next · [Version 1 · Webhooks](05-webhooks.md)
