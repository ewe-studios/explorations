# Version 1 · iMessage

The iMessage group contains 20 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["iMessage operation"]
```


```mermaid
flowchart TD
    N0_0["listImessageSenders"] --> N0_1["Success 200"]
    N1_0["Other responses for listImessageSenders"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listImessageSenders

```text
GET /v1/imessage/senders
Security  bearerAuth
List iMessage senders
Lists the iMessage senders registered across your accessible profiles.
Source  zernio-python/openapi.yaml:90451
200  application/json {senders?: array of ImessageSender}  Registered iMessage senders
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## registerImessageSender

```text
POST /v1/imessage/senders
Security  bearerAuth
Register an iMessage sender
Registers a provider-provisioned iMessage sender (a phone number or an email handle) that YOU already own on a profile. It creates an `imessage` account that sends and receives through the inbox conversation endpoints.
Source  zernio-python/openapi.yaml:90472
body  application/json {profileId: string, sender: string, displayName?: string maxLength=100, provider?: string enum=["loopmessage"]}
200  application/json {success?: boolean, account?: ImessageSender}  Sender registered
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    No valid card (payment_method_required), or the last payment is unpaid (payment_required). On balance billing, the balance must hold the first month plus what orders awaiting approval owe, unless auto top-up can refill it (insufficient_balance, with `funding_url` and `required_cents`). Fix it in Billing, then retry.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile not found or access denied
409    Sender already registered to another profile (code: imessage_sender_conflict), or billing setup is incomplete and support must finish it (code: billing_setup_incomplete)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listImessageSenderOrders

```text
GET /v1/imessage/senders/order
Security  bearerAuth
List iMessage sender orders
Every sender lifecycle doc your team owns (ordered or registered), across statuses. Canceled senders are omitted unless `includeCanceled=true`.
Source  zernio-python/openapi.yaml:90523
query includeCanceled?  boolean default=false
200  application/json {senders?: array of ImessageSenderLifecycle}  Sender lifecycle docs, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## orderImessageSender

```text
POST /v1/imessage/senders/order
Security  bearerAuth
Order a new iMessage sender
Orders a NEW dedicated iMessage sender from the delivery provider. Compare with POST /v1/imessage/senders, which registers a sender you already own.
Source  zernio-python/openapi.yaml:90547
body  application/json {profileId: string, kind: string enum=["phone", "email"], region?: string enum=["US", "GB"], availableNumberId?: string, zipCode?: string, emailName?: string, emailDomain?: string, displayName?: string maxLength=100, purchaseIntentId?: string maxLength=100, contact?: {firstName: string maxLength=64, lastName?: string maxLength=64, photoUrl?: string format="uri"}}
202  application/json {success?: boolean, sender?: ImessageSenderLifecycle}  Order accepted; activation continues asynchronously. `sender.status` is `ordering` or `activating` when the provider has the order, `awaiting_payment` while the first-month charge is still being confirmed (poll the sender; it moves on by itself).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    Nothing is ordered. No valid card (payment_method_required), a failed payment or declined first month (payment_required), or, on balance billing, a balance that cannot hold the first month plus what orders awaiting approval owe (insufficient_balance or usage_limit_reached, with `funding_url` and `required_cents`). Fix it in Billing, then order again.
403    Sender limit reached (code: imessage_sender_limit)
404    Profile not found or access denied
409    Billing setup is incomplete and support must finish it (code: billing_setup_incomplete).
422    Workspace is not on usage-based billing (code: usage_billing_required)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The provider rejected the order. Nothing was charged, or a first month already billed is given back as account credit.
```

## getImessageSender

```text
GET /v1/imessage/senders/{senderId}
Security  bearerAuth
Get iMessage sender status
Lifecycle status of an ordered or registered sender (poll while an order activates), plus the provider's live platform health for it.
Source  zernio-python/openapi.yaml:90622
path senderId  string
200  application/json {success?: boolean, sender?: ImessageSenderLifecycle, health?: {imessage?: string enum=["active", "degradation", "outage"], whatsapp?: string enum=["active", "degradation", "outage"]}, imessageLink?: ['string', 'null'], autoPresence?: string enum=["off", "read", "typing"]}  Sender lifecycle
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Sender not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateImessageSender

```text
PATCH /v1/imessage/senders/{senderId}
Security  bearerAuth
Update an iMessage sender
Updates what the sender shows and where its calls go:
Source  zernio-python/openapi.yaml:90654
path senderId  string
body  application/json {displayName?: string maxLength=100, contact?: {firstName: string maxLength=64, lastName?: string maxLength=64, photoUrl?: string format="uri"}, callForwardingNumber?: ['string', 'null'], autoPresence?: string enum=["off", "read", "typing"]}
200  application/json {success?: boolean, sender?: ImessageSenderLifecycle}  Sender updated
400    Invalid body, a callForwardingNumber outside the sender's country or settings the iMessage provider refuses, such as a contact photo (code: invalid_field_value), or call forwarding set on an email sender, a sender registered from your own provider account, or a canceled sender (code: imessage_call_forwarding_unavailable).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Sender not found
409    callForwardingNumber or autoPresence was set while the sender is still being set up (code: imessage_sender_setting_up)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## cancelImessageSender

```text
DELETE /v1/imessage/senders/{senderId}
Security  bearerAuth
Cancel an iMessage sender
Cancels the sender at the provider and deactivates its messaging
account. Billing stops with the current month (no proration or
refunds, matching phone numbers). A sender still being set up
(status ordering or activating) cannot be canceled; contact support
to change the order.
Source  zernio-python/openapi.yaml:90713
path senderId  string
200  application/json {success?: boolean, sender?: ImessageSenderLifecycle}  Sender canceled
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Sender not found
409    The sender is still being set up and cannot be canceled yet (code: imessage_sender_setting_up)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listImessageAudience

```text
GET /v1/imessage/audience
Security  bearerAuth
List iMessage audience
Contacts who have messaged your iMessage senders (1:1 threads), with subscription state and, for threads opened through a tracked opt-in link, the parameters that brought them in. Newest activity first.
Source  zernio-python/openapi.yaml:90747
query accountId?  string
query status?  string enum=["subscribed", "unsubscribed"]
query search?  string maxLength=120
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {contacts?: array of ImessageAudienceContact, total?: integer, limit?: integer, skip?: integer}  Audience page
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listImessageSandboxContacts

```text
GET /v1/imessage/sandbox/contacts
Security  bearerAuth
List iMessage sandbox contacts
Returns the shared sandbox line and your sandbox contacts.
Source  zernio-python/openapi.yaml:90782
200  application/json {sandbox?: {accountId?: string, handle?: string, contactLimit?: integer}, contacts?: array of ImessageSandboxContact}  Sandbox line and contacts
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox.
404    The sandbox is not available right now
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addImessageSandboxContact

```text
POST /v1/imessage/sandbox/contacts
Security  bearerAuth
Add an iMessage sandbox contact
Adds your own phone (E.164) or Apple ID email. The contact starts as pending; it becomes active when its joinText arrives at the sandbox line from that handle (joinLink opens Messages with it prefilled). Adding a handle that is already on your list returns it unchanged.
Source  zernio-python/openapi.yaml:90822
body  application/json {handle: string}
201  application/json {contact?: ImessageSandboxContact}  Contact added
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Your plan does not include the inbox.
404    The sandbox is not available right now
409    Contact limit reached, or the handle is on someone else's sandbox list
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeImessageSandboxContact

```text
DELETE /v1/imessage/sandbox/contacts/{contactId}
Security  bearerAuth
Remove an iMessage sandbox contact
Removes the contact and its sandbox conversation. Messages from that handle to the sandbox line are no longer delivered to you.
Source  zernio-python/openapi.yaml:90855
path contactId  string
200  application/json {success?: boolean}  Removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Sandbox contact not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setImessageSubscription

```text
POST /v1/imessage/audience/subscription
Security  bearerAuth
Subscribe or opt out an iMessage contact
Opted-out contacts are refused at send time (409 recipient_opted_out) until re-subscribed. Their inbound messages still arrive. Scoped to your account: it does not change the contact's state with other businesses.
Source  zernio-python/openapi.yaml:90880
body  application/json {accountId: string, conversationId: string, subscribed: boolean}
200  application/json {success?: boolean, conversationId?: string, subscribed?: boolean}  Updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account or conversation not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createImessageOptInLink

```text
POST /v1/imessage/senders/{senderId}/opt-in-links
Security  bearerAuth
Create a tracked iMessage opt-in link
Generates a per-campaign link that opens Messages on this sender with `body` prefilled.
Source  zernio-python/openapi.yaml:90916
path senderId  string
body  application/json {body: string maxLength=500, parameters?: object, optInCode?: string minLength=3 maxLength=8}
200  application/json {success?: boolean, link?: {id?: string, imessage?: string, sms?: ['string', 'null'], whatsapp?: ['string', 'null'], url?: string}}  Opt-in link created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Sender not found
409    The sender is not active yet
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listImessageAvailableNumbers

```text
GET /v1/imessage/senders/available-numbers
Security  bearerAuth
List instantly available iMessage numbers
Phone numbers the provider has already registered and can assign on the spot.
Source  zernio-python/openapi.yaml:90981
query region?  string enum=["US", "GB"]
200  application/json {numbers?: array of {id?: string, phone?: string, region?: string, location?: string}, region?: ['string', 'null']}  Available numbers
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The provider could not list numbers; ordering without availableNumberId still works
```

## reserveImessageAvailableNumber

```text
POST /v1/imessage/senders/available-numbers/{numberId}/reserve
Security  bearerAuth
Reserve an available iMessage number
Holds the number for 3 minutes so nobody else can order it while the buyer decides. Place the order (POST /v1/imessage/senders/order with availableNumberId) before the hold expires. No request body.
Source  zernio-python/openapi.yaml:91025
path numberId  string
200  application/json {success?: boolean, numberId?: string, expiresInSeconds?: integer}  Number reserved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
409    The number could not be reserved (already taken)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createImessageGroup

```text
POST /v1/imessage/groups
Security  bearerAuth
Start an iMessage group chat
Creates a group chat from one of your senders and sends its first message.
Source  zernio-python/openapi.yaml:91052
body  application/json {accountId: string, contacts: array of string minItems=2 maxItems=32, text: string maxLength=10000, name?: string maxLength=32, channel?: string enum=["imessage", "sms", "rcs", "whatsapp"] default="imessage"}
202  application/json {success?: boolean, requestId?: string}  Group creation accepted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found
409    The sender cannot start conversations (code: recipient_must_message_first)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getImessageGroup

```text
GET /v1/imessage/groups/{conversationId}
Security  bearerAuth
Get an iMessage group
The group's name, participants and channel as the provider currently sees them. The conversation must be a group thread of the given account.
Source  zernio-python/openapi.yaml:91104
path conversationId  string
query accountId  string
200  application/json {success?: boolean, conversationId?: string, group?: {id?: string, name?: ['string', 'null'], participants?: array of string, channel?: ['string', 'null'], createdAt?: ['string', 'null'] format="date-time"}}  Group details
400    Bad request, or the conversation is not a group thread
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateImessageGroup

```text
PATCH /v1/imessage/groups/{conversationId}
Security  bearerAuth
Rename an iMessage group or change its photo
One change per call: either `name` or `photoUrl` (an empty `photoUrl` removes the photo). Applied asynchronously by the provider; a rename is mirrored on the inbox conversation right away.
Source  zernio-python/openapi.yaml:91138
path conversationId  string
body  application/json {accountId: string, name?: string maxLength=32, photoUrl?: string}
200  application/json {success?: boolean, conversationId?: string}  Change accepted
400    Bad request, or the conversation is not a group thread
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addImessageGroupParticipant

```text
POST /v1/imessage/groups/{conversationId}/participants
Security  bearerAuth
Add a participant to an iMessage group
Applied asynchronously by the provider; the participant list on the next group webhook reflects it.
Source  zernio-python/openapi.yaml:91176
path conversationId  string
body  application/json {accountId: string, contact: string}
200  application/json {success?: boolean, conversationId?: string, contact?: string}  Change accepted
400    Bad request, or the conversation is not a group thread
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeImessageGroupParticipant

```text
DELETE /v1/imessage/groups/{conversationId}/participants
Security  bearerAuth
Remove a participant from an iMessage group
Applied asynchronously by the provider.
Source  zernio-python/openapi.yaml:91212
path conversationId  string
query accountId  string
query contact  string
200  application/json {success?: boolean, conversationId?: string, contact?: string}  Change accepted
400    Bad request, or the conversation is not a group thread
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account or conversation not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Workspaces](93-workspaces.md)

Next · [Version 1 models · AccountCursorPagination to AdTreeResponse](110-models.md)
