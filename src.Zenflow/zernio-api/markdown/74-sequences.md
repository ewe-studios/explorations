# Version 1 · Sequences

The Sequences group contains 10 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Sequences operation"]
```


```mermaid
flowchart TD
    N0_0["listSequences"] --> N0_1["Success 200"]
    N1_0["Other responses for listSequences"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listSequences

```text
GET /v1/sequences
Security  bearerAuth
List sequences
Returns sequences with enrollment stats. Filter by status, platform, or profile.
Source  zernio-python/openapi.yaml:102216
query profileId?  string
query status?  string enum=["draft", "active", "paused"]
query limit?  integer default=50
query skip?  integer default=0
200  application/json {success?: boolean, sequences?: array of {id?: string, name?: string, description?: ['string', 'null'], platform?: string, accountId?: string, accountName?: string, messagePreview?: string, status?: string enum=["draft", "active", "paused"], stepsCount?: integer, exitOnReply?: boolean, exitOnUnsubscribe?: boolean, totalEnrolled?: integer, totalCompleted?: integer, totalExited?: integer, createdAt?: string format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}}  Sequences list
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createSequence

```text
POST /v1/sequences
Security  bearerAuth
Create sequence
Create a multi-step messaging sequence. Each step has a delay and a message or WhatsApp template.
Source  zernio-python/openapi.yaml:102270
body  application/json {profileId: string, accountId: string, platform: string enum=["instagram", "facebook", "telegram", "twitter", "bluesky", "reddit", "whatsapp", "slack", "sms", "rcs", "imessage", "line", "wechat"], name: string, description?: string, steps?: array of {order: integer, delayMinutes: integer, message?: {text?: string}, template?: {name?: string, language?: string, variableMapping?: object}}, exitOnReply?: boolean default=true, exitOnUnsubscribe?: boolean default=true}
200  application/json {success?: boolean, sequence?: {id?: string, name?: string, description?: ['string', 'null'], platform?: string, status?: string, stepsCount?: integer, createdAt?: string format="date-time"}}  Sequence created
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSequence

```text
GET /v1/sequences/{sequenceId}
Security  bearerAuth
Get sequence with steps
Returns a sequence with all its steps and enrollment stats.
Source  zernio-python/openapi.yaml:102341
path sequenceId  string
200  application/json {success?: boolean, sequence?: {id?: string, name?: string, description?: ['string', 'null'], platform?: string, accountId?: string, status?: string enum=["draft", "active", "paused"], steps?: array of {order?: integer, delayMinutes?: integer, message?: {text?: string}, template?: {name?: string, language?: string, variableMapping?: object}}, exitOnReply?: boolean, exitOnUnsubscribe?: boolean, totalEnrolled?: integer, totalCompleted?: integer, totalExited?: integer, createdAt?: string format="date-time", updatedAt?: string format="date-time"}}  Sequence details with steps
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateSequence

```text
PATCH /v1/sequences/{sequenceId}
Security  bearerAuth
Update sequence
Update a sequence's name, steps, or exit conditions. Steps can only be modified while the sequence is draft or paused.
Source  zernio-python/openapi.yaml:102391
path sequenceId  string
body?  application/json {name?: string, description?: string, steps?: array of {order: integer, delayMinutes: integer, message?: {text?: string}, template?: {name?: string, language?: string, variableMapping?: object}}, exitOnReply?: boolean, exitOnUnsubscribe?: boolean}
200  application/json {success?: boolean, sequence?: {id?: string, name?: string, description?: ['string', 'null'], status?: string, steps?: array of object, exitOnReply?: boolean, exitOnUnsubscribe?: boolean, updatedAt?: string format="date-time"}}  Sequence updated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteSequence

```text
DELETE /v1/sequences/{sequenceId}
Security  bearerAuth
Delete sequence
Permanently delete a sequence. Active enrollments are stopped.
Source  zernio-python/openapi.yaml:102462
path sequenceId  string
200  application/json {success?: boolean}  Sequence deleted
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## activateSequence

```text
POST /v1/sequences/{sequenceId}/activate
Security  bearerAuth
Activate sequence
Start a draft or paused sequence. The sequence must have at least one step.
Source  zernio-python/openapi.yaml:102482
path sequenceId  string
200  application/json {success?: boolean, sequence?: {id?: string, status?: string}}  Sequence activated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## pauseSequence

```text
POST /v1/sequences/{sequenceId}/pause
Security  bearerAuth
Pause sequence
Pause an active sequence. Enrolled contacts stop receiving messages until the sequence is reactivated.
Source  zernio-python/openapi.yaml:102514
path sequenceId  string
200  application/json {success?: boolean, sequence?: {id?: string, status?: string}}  Sequence paused
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## enrollContacts

```text
POST /v1/sequences/{sequenceId}/enroll
Security  bearerAuth
Enroll contacts in a sequence
Enroll one or more contacts into a sequence. Contacts already enrolled are skipped.
Source  zernio-python/openapi.yaml:102546
path sequenceId  string
body  application/json {contactIds: array of string, channelIds?: array of string}
200  application/json {success?: boolean, enrolled?: integer, failed?: integer, results?: array of {contactId?: string, success?: boolean, error?: string}}  Enrollment results
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `automation_runs_allowance_exceeded`: the team used its 2,000 free automation runs this month with no payment method on file. Add a card to resume.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## unenrollContact

```text
DELETE /v1/sequences/{sequenceId}/enroll/{contactId}
Security  bearerAuth
Unenroll contact
Remove a contact from a sequence. No further messages will be sent to this contact.
Source  zernio-python/openapi.yaml:102594
path sequenceId  string
path contactId  string
200  application/json {success?: boolean}  Contact unenrolled
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listSequenceEnrollments

```text
GET /v1/sequences/{sequenceId}/enrollments
Security  bearerAuth
List enrollments for a sequence
Returns enrolled contacts with their progress, status, and next scheduled step.
Source  zernio-python/openapi.yaml:102615
path sequenceId  string
query status?  string enum=["active", "completed", "exited", "paused"]
query limit?  integer default=50
query skip?  integer default=0
200  application/json {success?: boolean, enrollments?: array of {id?: string, contactId?: string, channelId?: string, platformIdentifier?: string, contactName?: ['string', 'null'], currentStepIndex?: integer, status?: string enum=["active", "completed", "exited", "paused"], exitReason?: ['string', 'null'], nextStepAt?: ['string', 'null'] format="date-time", stepsSent?: integer, lastStepSentAt?: ['string', 'null'] format="date-time", createdAt?: string format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}}  Enrollments list with progress
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · SMS](73-sms.md)

Next · [Version 1 · Slack](75-slack.md)
