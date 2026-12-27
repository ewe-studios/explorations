# Version 1 · Email

The Email group contains 37 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Email operation"]
```


```mermaid
flowchart TD
    N0_0["listEmailThreads"] --> N0_1["Success 200"]
    N1_0["Other responses for listEmailThreads"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listEmailThreads

```text
GET /v1/email/threads
Security  bearerAuth
List email threads
Threads of a connected Google, Microsoft or IMAP mailbox, newest first. Every filter that the provider cannot apply server-side is applied to the fetched page instead and named in `meta.filteredClientSide`, so a filtered page can hold fewer than `limit` items while `pagination.hasMore` stays true.
Source  zernio-python/openapi.yaml:79313
query accountId  string
query folder?  string
query unread?  boolean
query starred?  boolean
query hasAttachment?  boolean
query subject?  string
query from?  string
query to?  string
query cc?  string
query bcc?  string
query anyEmail?  string
query after?  string format="date-time"
query before?  string format="date-time"
query searchQueryNative?  string maxLength=500
query sortOrder?  string enum=["asc", "desc"] default="desc"
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {data?: array of EmailThread, pagination?: CursorPagination, meta?: EmailListMeta}  Threads
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## getEmailThread

```text
GET /v1/email/threads/{threadId}
Security  bearerAuth
Get an email thread with its messages
Source  zernio-python/openapi.yaml:79363
path threadId  string
query accountId  string
query clean?  boolean default=false
200  application/json {data?: allOf(EmailThread, {messages?: array of EmailMessage})}  The thread and every message in it, oldest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateEmailThread

```text
PATCH /v1/email/threads/{threadId}
Security  bearerAuth
Update every message in a thread
Applies `unread`, `starred`, `addLabels`, `removeLabels` or a `folder` move to each message of the thread.
Source  zernio-python/openapi.yaml:79396
path threadId  string
body  application/json EmailMessagePatch
200  application/json {data?: EmailThread}  The updated thread
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listEmailMessages

```text
GET /v1/email/messages
Security  bearerAuth
List email messages
Same filters and envelope as `GET /v1/email/threads`, one row per message. Bodies are omitted; fetch a message to read `text` and `html`.
Source  zernio-python/openapi.yaml:79429
query accountId  string
query folder?  string
query unread?  boolean
query starred?  boolean
query hasAttachment?  boolean
query subject?  string
query from?  string
query to?  string
query cc?  string
query bcc?  string
query anyEmail?  string
query after?  string format="date-time"
query before?  string format="date-time"
query searchQueryNative?  string maxLength=500
query sortOrder?  string enum=["asc", "desc"] default="desc"
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {data?: array of EmailMessage, pagination?: CursorPagination, meta?: EmailListMeta}  Messages
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## sendEmailMessage

```text
POST /v1/email/messages
Security  bearerAuth
Send an email
Sends from the connected mailbox and returns the stored sent copy.
Source  zernio-python/openapi.yaml:79480
header Idempotency-Key?  string maxLength=255
body  application/json SendEmailRequest
201  application/json {data?: EmailMessage}  The sent message
202  application/json {data?: ScheduledEmail}  Scheduled: the send leaves at `scheduledFor`
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  EmailCardRequired  Code `payment_required` (lowercase, no `reason`): sending from a Gmail or IMAP mailbox needs a payment method on the workspace and none is on file (`details.has_payment_method` is false). Reading mail works without one, and Microsoft mailboxes send without one.
403    Outlook refused `from`: the mailbox has no Send As or Send on Behalf right on it.
409  EmailBillingSetupIncompleteOrParked  Code `billing_setup_incomplete`: the workspace has no billing customer yet, so a send from a Gmail or IMAP mailbox cannot check for a payment method. Contact support before sending from that mailbox.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  EmailSendRefused  The send was refused before reaching the provider.
```

## listScheduledEmails

```text
GET /v1/email/messages/scheduled
Security  bearerAuth
List scheduled emails
Sends made with `scheduledFor` on this mailbox, in send order. Sent, failed and cancelled ones stay listed; filter with `status`.
Source  zernio-python/openapi.yaml:79560
query accountId  string
query status?  string enum=["scheduled", "sending", "sent", "failed", "cancelled"]
query cursor?  string
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {data?: array of ScheduledEmail, pagination?: CursorPagination}  Scheduled emails
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getScheduledEmail

```text
GET /v1/email/messages/scheduled/{scheduleId}
Security  bearerAuth
Get a scheduled email
Source  zernio-python/openapi.yaml:79589
path scheduleId  string
query accountId  string
200  application/json {data?: ScheduledEmail}  The scheduled email
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## cancelScheduledEmail

```text
DELETE /v1/email/messages/scheduled/{scheduleId}
Security  bearerAuth
Cancel a scheduled email
Cancels a send still waiting for its time and returns it with `status: cancelled`. One that is sending, sent or failed answers 409.
Source  zernio-python/openapi.yaml:79614
path scheduleId  string
query accountId  string
200  application/json {data?: ScheduledEmail}  The cancelled email
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The send already left, failed or was cancelled; the message names its status.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEmailMessage

```text
GET /v1/email/messages/{messageId}
Security  bearerAuth
Get an email message
Source  zernio-python/openapi.yaml:79642
path messageId  string
query accountId  string
query includeHeaders?  boolean default=false
query raw?  boolean default=false
query clean?  boolean default=false
200  application/json {data?: EmailMessage}  The message with its bodies
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateEmailMessage

```text
PATCH /v1/email/messages/{messageId}
Security  bearerAuth
Mark read or starred, label, or move a message
`addLabels` and `removeLabels` tag the message without moving it. `folder` moves it: on Google a move files the mail in one place, so it drops the inbox, trash, spam and user labels it held; `archive` removes the inbox label.
Source  zernio-python/openapi.yaml:79672
path messageId  string
body  application/json EmailMessagePatch
200  application/json {data?: EmailMessage}  The updated message. A move on Microsoft changes the message id; read it from `data.id`.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## trashEmailMessage

```text
DELETE /v1/email/messages/{messageId}
Security  bearerAuth
Move a message to trash
Source  zernio-python/openapi.yaml:79705
path messageId  string
query accountId  string
200  application/json {data?: {id?: string, trashed?: boolean}}  Trashed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replyEmailMessage

```text
POST /v1/email/messages/{messageId}/reply
Security  bearerAuth
Reply to a message
Replies inside the provider's thread: the provider builds the quoted original and threading headers, your `html` or `text` goes above the quote. `to`, `cc`, `bcc`, `replyTo`, `subject`, `headers` and `attachments` are honoured.
Source  zernio-python/openapi.yaml:79737
header Idempotency-Key?  string maxLength=255
path messageId  string
body  application/json allOf(SendEmailRequest, {mode?: string enum=["reply", "replyAll"] default="reply", subject?: string maxLength=998})
201  application/json {data?: EmailMessage}  The sent reply
202  application/json {data?: ScheduledEmail}  Scheduled: the send leaves at `scheduledFor`
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  EmailCardRequired  Code `payment_required` (lowercase, no `reason`): sending from a Gmail or IMAP mailbox needs a payment method on the workspace and none is on file (`details.has_payment_method` is false). Reading mail works without one, and Microsoft mailboxes send without one.
403    Outlook refused `from`: the mailbox has no Send As or Send on Behalf right on it.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  EmailBillingSetupIncompleteOrParked  Code `billing_setup_incomplete`: the workspace has no billing customer yet, so a send from a Gmail or IMAP mailbox cannot check for a payment method. Contact support before sending from that mailbox.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  EmailSendRefused  The send was refused before reaching the provider.
```

## forwardEmailMessage

```text
POST /v1/email/messages/{messageId}/forward
Security  bearerAuth
Forward a message
Forwards the message with its attachments. Your `text` or `html` goes above the forwarded mail, and the subject defaults to "Fwd: " plus the original's. On Google the forward stays in the original thread; on Microsoft it goes through Outlook's own forward.
Source  zernio-python/openapi.yaml:79788
header Idempotency-Key?  string maxLength=255
path messageId  string
body  application/json ForwardEmailRequest
201  application/json {data?: EmailMessage}  The sent forward
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  EmailCardRequired  Code `payment_required` (lowercase, no `reason`): sending from a Gmail or IMAP mailbox needs a payment method on the workspace and none is on file (`details.has_payment_method` is false). Reading mail works without one, and Microsoft mailboxes send without one.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  EmailBillingSetupIncompleteOrParked  Code `billing_setup_incomplete`: the workspace has no billing customer yet, so a send from a Gmail or IMAP mailbox cannot check for a payment method. Contact support before sending from that mailbox.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
413    attachment_too_large: the forwarded and added attachments pass 25 MB; details.limitBytes
429  EmailSendRefused  The send was refused before reaching the provider.
```

## listEmailDrafts

```text
GET /v1/email/drafts
Security  bearerAuth
List drafts
The mailbox's drafts, newest first, including drafts the user wrote in their mail app. Drafts in the trash are left out. Rows carry no bodies on Google; get a draft to read them.
Source  zernio-python/openapi.yaml:79828
query accountId  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {data?: array of EmailDraft, pagination?: CursorPagination, meta?: EmailListMeta}  A page of drafts
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createEmailDraft

```text
POST /v1/email/drafts
Security  bearerAuth
Create a draft
Saves a draft in the user's mailbox, where they see it in their mail app. Recipients and subject can come later. `inReplyTo` makes a reply draft in that thread and `forwardOf` a forward draft with the original's attachments; the `kind` is fixed for the life of the draft.
Source  zernio-python/openapi.yaml:79859
header Idempotency-Key?  string maxLength=255
body  application/json CreateEmailDraftRequest
201  application/json {data?: EmailDraft}  The saved draft
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEmailDraft

```text
GET /v1/email/drafts/{draftId}
Security  bearerAuth
Get a draft
The draft as it stands in the mailbox now, with its bodies. A draft deleted in the mail client answers 404.
Source  zernio-python/openapi.yaml:79895
path draftId  string
query accountId  string
200  application/json {data?: EmailDraft}  The draft
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateEmailDraft

```text
PATCH /v1/email/drafts/{draftId}
Security  bearerAuth
Update a draft
Changes the fields you send and keeps the rest. A reply draft stays in its thread, and a new body on a reply or forward draft goes above the quoted original. With `If-Match`, a draft someone edited since answers 412 `draft_conflict` with the current draft.
Source  zernio-python/openapi.yaml:79923
header If-Match?  string
path draftId  string
body  application/json UpdateEmailDraftRequest
200  application/json {data?: EmailDraft}  The updated draft. On Google `messageId` changes on every update; the draft `id` does not.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    draft_sending: a send of this draft is in flight
412    draft_conflict (stale If-Match, current draft in details.draft), or the mailbox precondition failed
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteEmailDraft

```text
DELETE /v1/email/drafts/{draftId}
Security  bearerAuth
Delete a draft
Source  zernio-python/openapi.yaml:79961
path draftId  string
query accountId  string
200  application/json {data?: {id?: string, deleted?: boolean}}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendEmailDraft

```text
POST /v1/email/drafts/{draftId}/send
Security  bearerAuth
Send a draft
Sends the draft as it stands in the mailbox now, edits made in their mail app included, and returns the sent message with `draftId`. The draft needs at least one recipient. A draft the user deleted or already sent answers 404 `draft_not_found`.
Source  zernio-python/openapi.yaml:79993
header If-Match?  string
header Idempotency-Key?  string maxLength=255
path draftId  string
body  application/json {accountId: string, sendAt?: string format="date-time"}
201  application/json {data?: EmailMessage}  The sent message
202  application/json {data?: ScheduledEmail}  Scheduled with `sendAt`
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  EmailCardRequired  Code `payment_required` (lowercase, no `reason`): sending from a Gmail or IMAP mailbox needs a payment method on the workspace and none is on file (`details.has_payment_method` is false). Reading mail works without one, and Microsoft mailboxes send without one.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    `draft_sending`: a send of this draft is in flight.
412    draft_conflict (the draft is no longer the If-Match version; the current draft is in details.draft), or the mailbox precondition failed
429  EmailSendRefused  The send was refused before reaching the provider.
```

## listEmailFolders

```text
GET /v1/email/folders
Security  bearerAuth
List mailbox folders
On Google, folders are Gmail labels (system labels carry `wellKnown`; `unreadCount` and `totalCount` are present only where Gmail reports them). There is no archive folder on Google; archived mail is listed with `folder=archive`.
Source  zernio-python/openapi.yaml:80053
query accountId  string
200  application/json {data?: array of EmailFolder, stale?: boolean, asOf?: string format="date-time"}  Folders, with `wellKnown` set on the provider's system folders
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## discoverImapSettings

```text
POST /v1/email/imap/discover
Security  bearerAuth
Find the mail settings for an address
The routing decision the hosted page makes, for your own connect form: Google or Microsoft OAuth, IMAP with the servers and the provider's app-password steps, or unsupported. Sources run in parallel inside 15 seconds: presets, MX, autoconfig, Thunderbird's ISPDB (sent the domain only), SRV records, then a probe.
Source  zernio-python/openapi.yaml:80087
body  application/json {email: string format="email"}
200  application/json {data?: ImapDiscovery}  Where this address connects, and how
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createImapAccount

```text
POST /v1/email/imap/accounts
Security  bearerAuth
Connect an IMAP mailbox
Connects any IMAP/SMTP mailbox without the hosted page. Email and password are enough when discovery finds the servers. Every check runs before anything is stored; a failure answers 422 with the failing stage's code. An address already on the profile is updated in place and keeps its accountId.
Source  zernio-python/openapi.yaml:80119
body  application/json {profileId: string, email: string format="email", name?: string, password?: string, imap?: {host?: string, port?: integer, security?: string enum=["tls", "starttls"], username?: string, password?: string}, smtp?: {host?: string, port?: integer, security?: string enum=["tls", "starttls"], username?: string, password?: string}, identities?: array of {email: string format="email", name?: string}, dryRun?: boolean, allowSelfSignedCertificate?: boolean, reconnectAccountId?: string}
200  application/json ImapConnectResult  A dry run passed, or an existing account was updated in place
201  application/json ImapConnectResult  The mailbox was connected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
422    A check failed. code names the stage (imap_auth_failed, app_password_required, use_oauth, imap_disabled, imap_unreachable, tls_hostname_mismatch, tls_untrusted, smtp_unreachable, smtp_auth_failed, provider_unsupported, discovery_failed). details.stages says which checks passed.
429    too_many_attempts: the provider is refusing sign-ins; wait before retrying.
```

## listEmailLabels

```text
GET /v1/email/labels
Security  bearerAuth
List labels
Gmail labels, system and user, or the Outlook category list. If an organization blocks reading the Outlook list, it comes back empty and categories still apply to messages by name.
Source  zernio-python/openapi.yaml:80204
query accountId  string
200  application/json {data?: array of EmailLabel}  The mailbox's labels
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createEmailLabel

```text
POST /v1/email/labels
Security  bearerAuth
Create a label
Creates a Gmail label or an Outlook category. Safe to repeat: when the name already exists (case-insensitive) the existing label comes back with 200.
Source  zernio-python/openapi.yaml:80230
body  application/json {accountId: string, name: string maxLength=225, color?: {backgroundColor: string, textColor: string}}
200  application/json {data?: EmailLabel}  A label with this name already existed
201  application/json {data?: EmailLabel}  The label was created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listEmailSendAs

```text
GET /v1/email/send-as
Security  bearerAuth
List send-as addresses
The addresses a mailbox can send from, for `from`, each with the signature `appendSignature` would add. Gmail lists every alias itself. Outlook lists the mailbox address and its aliases, plus any address declared with `POST /v1/email/send-as`.
Source  zernio-python/openapi.yaml:80280
query accountId  string
200  application/json {data?: array of EmailSendAs, meta?: {list?: string enum=["provider", "partial"], providerSignatures?: boolean}}  The mailbox's send-as addresses, the mailbox address first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## declareEmailSendAs

```text
POST /v1/email/send-as
Security  bearerAuth
Declare a send-as address
Adds an address the provider cannot list, such as an Outlook shared mailbox, so `from` accepts it. It starts `unverified` and becomes `accepted` after its first send. Gmail answers 400: add aliases in Gmail settings instead. An address already listed comes back with 200.
Source  zernio-python/openapi.yaml:80311
body  application/json {accountId: string, email: string format="email", name?: string maxLength=200}
200  application/json {data?: EmailSendAs}  The address was already listed
201  application/json {data?: EmailSendAs}  The address was declared
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteEmailSendAs

```text
DELETE /v1/email/send-as/{email}
Security  bearerAuth
Remove a declared send-as address
Removes an address declared with `POST /v1/email/send-as`. Addresses the provider lists cannot be removed here. URL-encode the `@`.
Source  zernio-python/openapi.yaml:80355
path email  string format="email"
query accountId  string
200  application/json {data?: {email?: string, deleted?: boolean}}  The declaration was removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listEmailSharedMailboxes

```text
GET /v1/email/shared-mailboxes
Security  bearerAuth
List shared mailboxes
The Outlook shared mailboxes added under this Microsoft account. Each one is an account: pass its `accountId` to any `/v1/email` endpoint.
Source  zernio-python/openapi.yaml:80388
query accountId  string
200  application/json {data?: array of EmailSharedMailbox}  The shared mailboxes, active ones first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addEmailSharedMailbox

```text
POST /v1/email/shared-mailboxes
Security  bearerAuth
Add a shared mailbox
Adds an Outlook shared mailbox the connected user can open (Full Access in Exchange) as an account of its own on the same profile. It counts as a connected account.
Source  zernio-python/openapi.yaml:80414
body  application/json {accountId: string, address: string format="email", displayName?: string maxLength=200}
200  application/json {data?: EmailSharedMailbox}  The shared mailbox was already added
201  application/json {data?: EmailSharedMailbox}  The shared mailbox was added as a new account
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    `shared_mailbox_access_denied`: the user cannot open that address. It must be a mailbox in the same organization, with Full Access granted to the user.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listEmailSignatures

```text
GET /v1/email/signatures
Security  bearerAuth
List signatures
Zernio-stored signatures: workspace-wide ones plus those of the accounts you can see. With `accountId`, only workspace-wide ones and that account's.
Source  zernio-python/openapi.yaml:80472
query accountId?  string
200  application/json {data?: array of EmailSignature}  The signatures
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createEmailSignature

```text
POST /v1/email/signatures
Security  bearerAuth
Create a signature
Stores a signature Zernio appends on any provider. Without `accountId` it is workspace-wide. `defaultFor` makes it what `appendSignature` uses for those sending addresses. Up to 50 per workspace, 100 KB of html, no scripts.
Source  zernio-python/openapi.yaml:80496
body  application/json {accountId?: string, name: string maxLength=100, html: string, text?: string maxLength=20000, defaultFor?: array of string format="email" maxItems=20}
201  application/json {data?: EmailSignature}  The signature was created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## importEmailSignatures

```text
POST /v1/email/signatures/import
Security  bearerAuth
Import Gmail signatures
Copies each Gmail send-as signature into a Zernio signature on that account, the default for its address. Repeating it refreshes the copies. Outlook answers 400: Microsoft Graph does not expose signatures.
Source  zernio-python/openapi.yaml:80532
query accountId  string
200  application/json {data?: array of EmailSignature}  The imported signatures
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getEmailSignature

```text
GET /v1/email/signatures/{signatureId}
Security  bearerAuth
Get a signature
Source  zernio-python/openapi.yaml:80559
path signatureId  string
200  application/json {data?: EmailSignature}  The signature
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateEmailSignature

```text
PATCH /v1/email/signatures/{signatureId}
Security  bearerAuth
Update a signature
Changes the name, html, text or `defaultFor`. Taking an address in `defaultFor` removes it from the other signatures of the same scope.
Source  zernio-python/openapi.yaml:80582
path signatureId  string
body  application/json {name?: string maxLength=100, html?: string, text?: ['string', 'null'], defaultFor?: array of string format="email" maxItems=20}
200  application/json {data?: EmailSignature}  The updated signature
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteEmailSignature

```text
DELETE /v1/email/signatures/{signatureId}
Security  bearerAuth
Delete a signature
Source  zernio-python/openapi.yaml:80618
path signatureId  string
200  application/json {data?: {id?: string, deleted?: boolean}}  The signature was deleted
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteEmailLabel

```text
DELETE /v1/email/labels/{labelId}
Security  bearerAuth
Delete a label
Deletes a Gmail user label or an Outlook category, by id or name (URL-encode a slash). Gmail removes the label from every message. Outlook keeps a deleted category on messages that already carry it; 412 when the organization blocks the category list.
Source  zernio-python/openapi.yaml:80646
path labelId  string
query accountId  string
200  application/json {data?: {id?: string, deleted?: boolean}}  The label was deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## downloadEmailAttachment

```text
GET /v1/email/attachments/{attachmentId}
Security  bearerAuth
Download an attachment
Streams the attachment bytes with its `Content-Type` and a `Content-Disposition` carrying the filename.
Source  zernio-python/openapi.yaml:80679
path attachmentId  string
query accountId  string
query messageId  string
200  application/octet-stream string format="binary"  The attachment bytes
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
412  MailboxPreconditionFailed  The connected account cannot serve this request until something outside the request changes. Four codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Discord](39-discord.md)

Next · [Version 1 · Feedback](41-feedback.md)
