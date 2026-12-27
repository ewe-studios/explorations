# Version 1 · WhatsApp Flows

The WhatsApp Flows group contains 15 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["WhatsApp Flows operation"]
```


```mermaid
flowchart TD
    N0_0["listWhatsAppFlows"] --> N0_1["Success 200"]
    N1_0["Other responses for listWhatsAppFlows"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listWhatsAppFlows

```text
GET /v1/whatsapp/flows
Security  bearerAuth
List flows
List all WhatsApp Flows for the Business Account (WABA) associated with the given account.
Source  zernio-python/openapi.yaml:99456
query accountId  string
200  application/json {success?: boolean, flows?: array of {id?: string, name?: string, status?: string enum=["DRAFT", "PUBLISHED", "DEPRECATED", "BLOCKED", "THROTTLED"], categories?: array of string, validation_errors?: array of object, version?: integer, lineageId?: string}}  Flows retrieved
400    WABA ID not found on account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWhatsAppFlow

```text
POST /v1/whatsapp/flows
Security  bearerAuth
Create flow
Create a new WhatsApp Flow in DRAFT status. Optionally clone an existing flow.
After creating, upload a Flow JSON definition, then publish to make it sendable.
Source  zernio-python/openapi.yaml:99504
body  application/json {accountId: string, name: string maxLength=128, categories: array of string enum=["SIGN_UP", "SIGN_IN", "APPOINTMENT_BOOKING", "LEAD_GENERATION", "CONTACT_US", "CUSTOMER_SUPPORT", "SURVEY", "OTHER"] minItems=1, cloneFlowId?: string, asVersion?: boolean, endpointUri?: string format="uri"}
200  application/json {success?: boolean, flow?: {id?: string, name?: string, status?: string, categories?: array of string, version?: integer, lineageId?: string}}  Flow created
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppFlow

```text
GET /v1/whatsapp/flows/{flowId}
Security  bearerAuth
Get flow
Get details for a specific flow, including status, categories, validation errors, and preview URL.
Source  zernio-python/openapi.yaml:99571
path flowId  string
query accountId  string
query fields?  string
200  application/json {success?: boolean, flow?: {id?: string, name?: string, status?: string, categories?: array of string, validation_errors?: array of object, json_version?: string, preview?: {preview_url?: string, expires_at?: string}}}  Flow details
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    Flow or account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppFlow

```text
PATCH /v1/whatsapp/flows/{flowId}
Security  bearerAuth
Update flow
Update metadata (name, categories, endpointUri) of a DRAFT flow. Published flows are immutable.
Source  zernio-python/openapi.yaml:99618
path flowId  string
body  application/json {accountId: string, name?: string maxLength=128, categories?: array of string enum=["SIGN_UP", "SIGN_IN", "APPOINTMENT_BOOKING", "LEAD_GENERATION", "CONTACT_US", "CUSTOMER_SUPPORT", "SURVEY", "OTHER"] minItems=1, endpointUri?: string format="uri"}
200  application/json {success?: boolean}  Flow updated
400    At least one of name, categories or endpointUri is required, or flow is not in DRAFT status
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account or flow not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWhatsAppFlow

```text
DELETE /v1/whatsapp/flows/{flowId}
Security  bearerAuth
Delete flow
Delete a DRAFT flow. This is irreversible. Only flows in DRAFT status can be deleted.
Source  zernio-python/openapi.yaml:99663
path flowId  string
query accountId  string
200  application/json {success?: boolean}  Flow deleted
400    Flow is not in DRAFT status
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account or flow not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppFlowJson

```text
GET /v1/whatsapp/flows/{flowId}/json
Security  bearerAuth
Get flow JSON asset
Get the flow JSON asset metadata, including a temporary download URL for the Flow JSON file.
Source  zernio-python/openapi.yaml:99694
path flowId  string
query accountId  string
200  application/json {success?: boolean, assets?: array of {name?: string, asset_type?: string, download_url?: string}}  Flow JSON asset
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadWhatsAppFlowJson

```text
PUT /v1/whatsapp/flows/{flowId}/json
Security  bearerAuth
Upload flow JSON
Upload or update the Flow JSON for a DRAFT flow. The Flow JSON defines all screens,
components (text inputs, dropdowns, date pickers, etc.), and navigation.
Source  zernio-python/openapi.yaml:99730
path flowId  string
body  application/json {accountId: string, flow_json: oneOf(object, string)}
200  application/json {success?: boolean, validation_errors?: array of {error?: string, error_type?: string, message?: string, line_start?: integer, line_end?: integer, column_start?: integer, column_end?: integer}}  Flow JSON uploaded
400    Invalid JSON or flow is not in DRAFT status
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppFlowPreview

```text
GET /v1/whatsapp/flows/{flowId}/preview
Security  bearerAuth
Get flow preview URL
Get Meta's public web-preview URL for a flow (drafts included), embeddable as an
interactive iframe. The link is reused across calls (valid ~30 days); pass
invalidate=true to mint a fresh one (the previous link stops working).
Source  zernio-python/openapi.yaml:99823
path flowId  string
query accountId  string
query invalidate?  boolean
200  application/json {preview_url?: ['string', 'null'], expires_at?: ['string', 'null']}  Preview URL
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    Flow or account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWhatsAppFlowVersions

```text
GET /v1/whatsapp/flows/{flowId}/versions
Security  bearerAuth
List flow versions
List the flow's version history (the clone lineage Zernio tracks, since Meta has no
native versioning), newest version first. Each entry is enriched with the version's
live name and status from Meta. A flow with no lineage returns only itself as version 1.
Source  zernio-python/openapi.yaml:99857
path flowId  string
query accountId  string
200  application/json {versions?: array of {flowId?: string, version?: integer, parentFlowId?: ['string', 'null'], name?: ['string', 'null'], status?: ['string', 'null'], missing?: boolean}}  Version history
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    Flow or account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## publishWhatsAppFlow

```text
POST /v1/whatsapp/flows/{flowId}/publish
Security  bearerAuth
Publish flow
Publish a DRAFT flow. This is irreversible. Once published, the flow and its JSON
become immutable and the flow can be sent to users. To update a published flow,
create a new flow (optionally cloning this one via cloneFlowId).
Source  zernio-python/openapi.yaml:99899
path flowId  string
body  application/json {accountId: string}
200  application/json {success?: boolean}  Flow published
400    Flow is not in DRAFT status or has validation errors
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deprecateWhatsAppFlow

```text
POST /v1/whatsapp/flows/{flowId}/deprecate
Security  bearerAuth
Deprecate flow
Deprecate a PUBLISHED flow. This is irreversible. Deprecated flows cannot be sent
or opened, but existing active sessions may continue until they complete.
Source  zernio-python/openapi.yaml:99940
path flowId  string
body  application/json {accountId: string}
200  application/json {success?: boolean}  Flow deprecated
400    Flow is not in PUBLISHED status
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppFlowsEncryptionKey

```text
GET /v1/whatsapp/flows/encryption-key
Security  bearerAuth
Get Flows encryption key status
Read the RSA business public key registered on the phone number for WhatsApp Flows endpoint encryption. Only one key is active per phone number at a time.
Source  zernio-python/openapi.yaml:99980
query accountId  string
200  application/json {publicKey?: ['string', 'null'], signatureStatus?: ['string', 'null'] enum=["VALID", "MISMATCH"], registered?: boolean}  Encryption key status retrieved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request
```

## setWhatsAppFlowsEncryptionKey

```text
POST /v1/whatsapp/flows/encryption-key
Security  bearerAuth
Register a Flows encryption key
Register (or replace) the RSA business public key for WhatsApp Flows endpoint encryption on the phone number.
Source  zernio-python/openapi.yaml:100027
body  application/json {accountId: string, businessPublicKey: string}
200  application/json {success?: boolean}  Encryption key registered
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request
```

## sendWhatsAppFlowMessage

```text
POST /v1/whatsapp/flows/send
Security  bearerAuth
Send flow message
Send a published flow as an interactive message with a CTA button.
When the recipient taps the button, the flow opens natively in WhatsApp.
Flow responses are received via webhooks.
Source  zernio-python/openapi.yaml:100069
body  application/json {accountId: string, to: string, flow_id: string, flow_cta: string maxLength=20, flow_action?: string enum=["navigate", "data_exchange"] default="navigate", flow_token?: string maxLength=200, flow_action_payload?: {screen?: string, data?: object}, body: string, header?: {type?: string enum=["text"], text?: string}, footer?: string, draft?: boolean}
200  application/json {success?: boolean, messageId?: string}  Flow message sent
400    Validation error or missing phone number ID
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWhatsAppFlowResponses

```text
GET /v1/whatsapp/flow-responses
Security  bearerAuth
List flow responses
List the responses customers submitted when completing a flow (parsed from the nfm_reply messages received via webhook), newest first.
Source  zernio-python/openapi.yaml:100145
query accountId  string
query flowId?  string
query limit?  integer default=50 maximum=200
200  application/json {responses?: array of {id?: string, receivedAt?: string format="date-time", from?: ['string', 'null'], senderName?: ['string', 'null'], conversationId?: ['string', 'null'], flowToken?: ['string', 'null'], data?: ['object', 'null'], raw?: ['string', 'null'], contentNotRetained?: boolean}}  Flow responses
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · WhatsApp Calling](87-whatsapp-calling.md)

Next · [Version 1 · WhatsApp Phone Numbers](89-whatsapp-phone-numbers.md)
