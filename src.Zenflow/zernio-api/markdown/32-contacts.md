# Version 1 · Contacts

The Contacts group contains 9 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Contacts operation"]
```


```mermaid
flowchart TD
    N0_0["listContacts"] --> N0_1["Success 200"]
    N1_0["Other responses for listContacts"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listContacts

```text
GET /v1/contacts
Security  bearerAuth
List contacts
List and search contacts for a profile. Supports filtering by tags, platform, subscription status, and text search on name, email and company.
Source  zernio-python/openapi.yaml:100195
query profileId?  string
query accountId?  string
query search?  string
query tag?  string
query tags?  string
query platform?  string enum=["instagram", "facebook", "telegram", "twitter", "bluesky", "reddit", "whatsapp", "slack", "sms", "rcs", "tiktok", "line", "wechat"]
query group?  string
query isSubscribed?  string enum=["true", "false"]
query limit?  integer default=50 maximum=200
query skip?  integer default=0
200  application/json {success?: boolean, contacts?: array of {id?: string, name?: ['string', 'null'], email?: string, company?: string, avatarUrl?: string, tags?: array of string, isSubscribed?: boolean, isBlocked?: boolean, lastMessageSentAt?: string format="date-time", lastMessageReceivedAt?: string format="date-time", messagesSentCount?: integer, messagesReceivedCount?: integer, customFields?: object, notes?: string, createdAt?: string format="date-time", platform?: string, platformIdentifier?: string, displayIdentifier?: string}, filters?: {tags?: array of string}, pagination?: {total?: integer, limit?: integer, skip?: integer, hasMore?: boolean}}  Contacts list with pagination and filter metadata
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createContact

```text
POST /v1/contacts
Security  bearerAuth
Create contact
Create a new contact. Optionally create a platform channel in the same request by providing accountId, platform, and platformIdentifier.
Source  zernio-python/openapi.yaml:100261
body  application/json {profileId: string, name: string, email?: string, company?: string, tags?: array of string, isSubscribed?: boolean default=true, notes?: string, accountId?: string, platform?: string enum=["instagram", "facebook", "telegram", "twitter", "bluesky", "reddit", "whatsapp", "slack", "sms", "rcs", "tiktok", "line", "wechat"], platformIdentifier?: string, displayIdentifier?: string}
200  application/json {success?: boolean, contact?: {id?: string, name?: ['string', 'null'], email?: string, company?: string, tags?: array of string, isSubscribed?: boolean, isBlocked?: boolean, customFields?: object, notes?: string, createdAt?: string format="date-time"}, channel?: {id?: string, platform?: string, platformIdentifier?: string, displayIdentifier?: string}, warning?: string}  Contact created
400    Invalid request. Channel fields are all-or-nothing: accountId, platform and platformIdentifier must be sent together (code: missing_required_field). A platform outside the enum does not support contact channels (code: platform_not_supported, details.supportedPlatforms lists the valid values).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
409    Duplicate channel. The platformIdentifier is already bound to a channel on this accountId.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listContactGroups

```text
GET /v1/contacts/groups
Security  bearerAuth
List contact groups
Lists the groups of a Google or Microsoft account's address book, read live from the provider: Google contact labels, and Outlook contact folders and categories. The account needs the contacts area.
Source  zernio-python/openapi.yaml:100326
query accountId  string
200  application/json {data?: array of {id?: string, name?: string, type?: string enum=["group", "folder", "category"], system?: boolean, memberCount?: ['integer', 'null']}, meta?: {accountId?: string}}  The account's contact groups
400    Invalid request, or the account is not a Google or Microsoft account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412    The account was connected without the contacts area
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## autocompleteContacts

```text
GET /v1/contacts/autocomplete
Security  bearerAuth
Search people
Finds people for an address field, read live from a Google or Microsoft account. Nothing is stored.
Source  zernio-python/openapi.yaml:100373
query accountId  string
query q  string minLength=1 maxLength=200
query limit?  integer default=10 minimum=1 maximum=50
200  application/json {data?: array of {name?: string, email?: ['string', 'null'], emails?: array of string, phones?: array of string, company?: ['string', 'null'], jobTitle?: ['string', 'null'], photoUrl?: ['string', 'null'], source?: string enum=["contacts", "other", "directory"]}, meta?: {accountId?: string, sources?: array of {source?: string enum=["contacts", "other", "directory"], searched?: boolean, error?: string enum=["not_available_for_this_account", "provider_error"]}}}  Matching people, best first, one entry per email address
400    Invalid request, or the account is not a Google or Microsoft account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
412    The account was connected without the contacts or directory area
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getContact

```text
GET /v1/contacts/{contactId}
Security  bearerAuth
Get contact
Returns a contact with all associated messaging channels.
Source  zernio-python/openapi.yaml:100433
path contactId  string
200  application/json {success?: boolean, contact?: {id?: string, name?: string, email?: string, company?: string, avatarUrl?: string, tags?: array of string, isSubscribed?: boolean, isBlocked?: boolean, messagesSentCount?: integer, messagesReceivedCount?: integer, lastMessageSentAt?: ['string', 'null'] format="date-time", lastMessageReceivedAt?: ['string', 'null'] format="date-time", customFields?: object, notes?: string, conversationIds?: array of string, createdAt?: string format="date-time", updatedAt?: string format="date-time"}, channels?: array of {id?: string, accountId?: string, platform?: string, platformIdentifier?: string, displayIdentifier?: string, isSubscribed?: boolean, conversationId?: string, lastActiveAt?: ['string', 'null'] format="date-time", createdAt?: string format="date-time"}}  Contact with channels
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateContact

```text
PATCH /v1/contacts/{contactId}
Security  bearerAuth
Update contact
Update one or more fields on a contact. Only provided fields are changed.
Source  zernio-python/openapi.yaml:100491
path contactId  string
body?  application/json {name?: string, email?: string, company?: string, avatarUrl?: string, tags?: array of string, isSubscribed?: boolean, isBlocked?: boolean, notes?: string}
200  application/json {success?: boolean, contact?: {id?: string, name?: string, email?: string, company?: string, avatarUrl?: string, tags?: array of string, isSubscribed?: boolean, isBlocked?: boolean, notes?: string, updatedAt?: string format="date-time"}}  Contact updated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteContact

```text
DELETE /v1/contacts/{contactId}
Security  bearerAuth
Delete contact
Permanently deletes a contact and all associated channels.
Source  zernio-python/openapi.yaml:100542
path contactId  string
200    Contact deleted
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getContactChannels

```text
GET /v1/contacts/{contactId}/channels
Security  bearerAuth
List channels for a contact
Returns all messaging channels linked to a contact (e.g. Instagram DM, Telegram, WhatsApp).
Source  zernio-python/openapi.yaml:100561
path contactId  string
200  application/json {success?: boolean, channels?: array of {id?: string, accountId?: string, platform?: string, platformIdentifier?: string, displayIdentifier?: string, isSubscribed?: boolean, conversationId?: string, metadata?: object, createdAt?: string format="date-time"}}  List of contact channels
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## bulkCreateContacts

```text
POST /v1/contacts/bulk
Security  bearerAuth
Bulk create contacts
Import up to 1000 contacts at a time. Skips duplicates, merging any new tags onto the existing contact.
Source  zernio-python/openapi.yaml:100601
body  application/json {profileId: string, accountId?: string, platform?: string, contacts: array of {name: string, platformIdentifier?: string, displayIdentifier?: string, email?: string, company?: string, tags?: array of string} maxItems=1000}
200  application/json {success?: boolean, created?: integer, skipped?: integer, errors?: array of string, total?: integer}  Bulk import results
400    Returned when:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Connected Apps](31-connected-apps.md)

Next · [Version 1 · Content Retention](33-content-retention.md)
