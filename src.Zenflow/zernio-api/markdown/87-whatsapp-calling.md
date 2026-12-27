# Version 1 · WhatsApp Calling

The WhatsApp Calling group contains 16 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["WhatsApp Calling operation"]
```


```mermaid
flowchart TD
    N0_0["getWhatsAppCallingConfig"] --> N0_1["Success 200"]
    N1_0["Other responses for getWhatsAppCallingConfig"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getWhatsAppCallingConfig

```text
GET /v1/whatsapp/calling
Security  bearerAuth
Get calling config for an account
Returns the local calling configuration snapshot for the connected WhatsApp account:
Source  zernio-python/openapi.yaml:89306
query accountId  string
200  application/json {phoneNumberDocId?: string, phoneNumber?: string, callingEnabled?: boolean, callDeepLink?: ['string', 'null'], forwardTo?: ['string', 'null'], recordingEnabled?: boolean, sipAuthUsername?: ['string', 'null'], sipAuthPasswordConfigured?: boolean, callIconCountries?: array of string minLength=2 maxLength=2, callerIdMode?: string enum=["business", "platform"], callerIdVerified?: boolean, maxCallDurationSeconds?: ['integer', 'null'], forwardCallerId?: string enum=["business", "caller"]}  Calling config
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp phone number not found for this account
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## enableWhatsAppCallingLegacy

```text
POST /v1/whatsapp/phone-numbers/{id}/calling
Security  bearerAuth
Deprecated  true
Enable calling on a number
Deprecated alias of `/v1/phone-numbers/{id}/whatsapp/calling`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:89360
path id  string
body  application/json {accountId: string, forwardTo: string, sipAuthUsername?: string, sipAuthPassword?: string, recordingEnabled?: boolean default=false, callIconCountries?: array of string minLength=2 maxLength=2, maxCallDurationSeconds?: integer minimum=30 maximum=14400, forwardCallerId?: string enum=["business", "caller"] default="business"}
200  application/json {success?: boolean, callingEnabled?: boolean, sipHostname?: string, forwardTo?: string, callerIdMode?: string enum=["business", "platform"]}  Calling enabled
400    Invalid request (including forwardTo set to the number itself), or Meta refused enablement (platform_api_error with platformError.code 138015, for example a production number below the 2,000-recipient messaging tier; Meta public test numbers and Sandbox accounts are exempt)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp phone number not found.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    Not eligible to enable calling: not on usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppCallingLegacy

```text
PATCH /v1/whatsapp/phone-numbers/{id}/calling
Security  bearerAuth
Deprecated  true
Update calling config
Deprecated alias of `/v1/phone-numbers/{id}/whatsapp/calling`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:89421
path id  string
body  application/json {accountId: string, forwardTo?: string, sipAuthUsername?: ['string', 'null'], sipAuthPassword?: ['string', 'null'], recordingEnabled?: boolean, callIconCountries?: array of string minLength=2 maxLength=2, maxCallDurationSeconds?: ['integer', 'null'] minimum=30 maximum=14400, forwardCallerId?: string enum=["business", "caller"]}
200    Updated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp phone number not found.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    Calling must be enabled before settings can be updated
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## disableWhatsAppCallingLegacy

```text
DELETE /v1/whatsapp/phone-numbers/{id}/calling
Security  bearerAuth
Deprecated  true
Disable calling on a number
Deprecated alias of `/v1/phone-numbers/{id}/whatsapp/calling`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:89469
path id  string
query accountId  string
200    Disabled
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp phone number not found.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppCallPermissions

```text
GET /v1/whatsapp/call-permissions
Security  bearerAuth
Check call permission
Returns the permission state and the list of available actions for
a given consumer wa_id (e.g. `start_call`, `send_call_permission_request`).
Use this before placing a call to decide whether to prompt for
consent first.
Source  zernio-python/openapi.yaml:89499
query accountId  string
query to  string
200  application/json {permission?: {status?: string enum=["temporary", "no_permission", "permanent"], expiration_time?: integer}, actions?: array of {action_name?: string enum=["send_call_permission_request", "start_call"], can_perform_action?: boolean}}  Permission state
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    WhatsApp account not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## initiateWhatsAppCall

```text
POST /v1/whatsapp/calls
Security  bearerAuth
Initiate outbound call
Initiates an outbound Business-Initiated Call. The Telnyx-side SIP
leg is originated server-side (Option B: SIP-first). Telnyx INVITEs
Meta directly over TLS:5061 with the SIP digest credentials we
captured at calling-enablement time). No client-side SDP is
required; pass only `accountId` and `to`.
Source  zernio-python/openapi.yaml:89542
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string, to: string, action?: string enum=["send_call_permission_request"], bodyText?: string maxLength=1024, forwardTo?: string, recordOverride?: boolean, biz_opaque_callback_data?: string maxLength=512}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
200  application/json {success?: boolean, callId?: string, telnyxCallControlId?: string, status?: string enum=["dialing"], direction?: string enum=["outbound"], to?: string, forwardTo?: ['string', 'null'], recordingEnabled?: boolean}  Call originated; lifecycle continues asynchronously via webhooks.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
409    No active call permission. Send a permission request first.
422    Calling not enabled, BIC country blocked, or missing Meta SIP credentials
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Telnyx-side originate failed; the Call doc has been marked failed.
```

## listWhatsAppCalls

```text
GET /v1/whatsapp/calls
Security  bearerAuth
List call history for an account
Compact history listing for a single connected account. Results are
scoped to the resolved SocialAccount; profile-scoped team members
cannot read calls on sibling accounts.
Source  zernio-python/openapi.yaml:89634
query accountId  string
query status?  string enum=["ringing", "answered", "ended", "failed"]
query direction?  string enum=["inbound", "outbound"]
query since?  string format="date-time"
query until?  string format="date-time"
query before?  string format="date-time"
query limit?  integer minimum=1 maximum=200
200  application/json {calls?: array of {_id?: string, direction?: string enum=["inbound", "outbound"], from?: string, to?: string, status?: string enum=["ringing", "answered", "ended", "failed"], startedAt?: string format="date-time", endedAt?: string format="date-time", durationSeconds?: integer, endReason?: string enum=["hangup", "no_answer", "rejected", "meta_rejected", "error"], recordingUrl?: string, billing?: {metaCostUSD?: number, telnyxCostUSD?: number, recordingCostUSD?: number, billableCostUSD?: number, totalCostUSD?: number, currency?: string}}, nextCursor?: ['string', 'null'] format="date-time"}  Calls
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppCall

```text
GET /v1/whatsapp/calls/{id}
Security  bearerAuth
Get a single call
Source  zernio-python/openapi.yaml:89698
path id  string
query accountId  string
200  application/json {call?: object}  Call
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    Call not found
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppCallRecording

```text
GET /v1/whatsapp/calls/{id}/recording
Security  bearerAuth
Get a call recording
Resolves a fresh, playable MP3 URL for the call's recording.
Source  zernio-python/openapi.yaml:89727
path id  string
query accountId  string
query as?  string enum=["json"]
302    Redirect to a freshly-signed recording URL.
200  application/json {url?: ['string', 'null'], contentNotRetained?: boolean}  Recording URL (`as=json` only).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    Call not found, or no recording is available for this call. A team that does not retain content gets 404 on the redirect form and `{ url: null, contentNotRetained: true }` with JSON.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Recording provider lookup failed
```

## getWhatsAppCallEstimate

```text
GET /v1/whatsapp/calls/estimate
Security  bearerAuth
Estimate per-minute cost
Returns a zero-markup estimated cost for an outbound call to the
given destination, broken down by Meta + Telnyx + recording line
items. Costs are pass-through, no margin applied.
Source  zernio-python/openapi.yaml:89766
query accountId  string
query to  string
query minutes?  integer minimum=1 maximum=120
query recording?  boolean
200  application/json {destinationCountry?: ['string', 'null'], perMinuteUsd?: number, breakdown?: {metaMinutes?: integer, metaCostUSD?: number, telnyxCostUSD?: number, recordingCostUSD?: number, billableCostUSD?: number, totalCostUSD?: number}}  Estimate
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppCalling

```text
GET /v1/phone-numbers/{id}/whatsapp/calling
Security  bearerAuth
Get calling config for a number
The WhatsApp Business Calling configuration of this number, keyed the same way as the POST/PATCH/DELETE below (full read-write on one sub-resource).
Source  zernio-python/openapi.yaml:98474
path id  string
200  application/json {phoneNumber?: string, callingEnabled?: boolean, callDeepLink?: ['string', 'null'], forwardTo?: ['string', 'null'], recordingEnabled?: boolean, sipAuthUsername?: ['string', 'null'], sipAuthPasswordConfigured?: boolean, callIconCountries?: array of string minLength=2 maxLength=2, outboundDisabled?: boolean, callerIdMode?: string enum=["business", "platform"], callerIdVerified?: boolean, maxCallDurationSeconds?: ['integer', 'null'], forwardCallerId?: string enum=["business", "caller"]}  Calling config
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## enableWhatsAppCalling

```text
POST /v1/phone-numbers/{id}/whatsapp/calling
Security  bearerAuth
Enable calling on a number
Enable WhatsApp Business Calling on a connected number. Configures
Meta calling.status=ENABLED with our Telnyx SIP endpoint, fetches and
stores the Meta-issued SIP password (encrypted), and snapshots the
customer's forward-to destination.
Source  zernio-python/openapi.yaml:98522
path id  string
body  application/json {accountId: string, forwardTo: string, sipAuthUsername?: string, sipAuthPassword?: string, recordingEnabled?: boolean default=false, callIconCountries?: array of string minLength=2 maxLength=2, maxCallDurationSeconds?: integer minimum=30 maximum=14400, forwardCallerId?: string enum=["business", "caller"] default="business"}
200  application/json {success?: boolean, callingEnabled?: boolean, sipHostname?: string, forwardTo?: string, callerIdMode?: string enum=["business", "platform"]}  Calling enabled
400    Invalid request (including forwardTo set to the number itself), or Meta refused enablement (platform_api_error with platformError.code 138015, for example a production number below the 2,000-recipient messaging tier; Meta public test numbers and Sandbox accounts are exempt)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Phone number not found
409    This number is attached to a SIP trunk; detach it first (code invalid_resource_state).
422    Not eligible to enable calling: not on usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppCalling

```text
PATCH /v1/phone-numbers/{id}/whatsapp/calling
Security  bearerAuth
Update calling config
Update fields on an already-enabled number. Only fields present in
the body are written; `undefined` leaves the stored value alone,
explicit `null` clears a nullable field. No Meta side effect, this
only changes local routing state consumed by the Telnyx webhook
handler.
Source  zernio-python/openapi.yaml:98583
path id  string
body  application/json {accountId: string, forwardTo?: string, sipAuthUsername?: ['string', 'null'], sipAuthPassword?: ['string', 'null'], recordingEnabled?: boolean, callIconCountries?: array of string minLength=2 maxLength=2, maxCallDurationSeconds?: ['integer', 'null'] minimum=30 maximum=14400, forwardCallerId?: string enum=["business", "caller"]}
200    Updated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Phone number not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Calling must be enabled before settings can be updated
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## disableWhatsAppCalling

```text
DELETE /v1/phone-numbers/{id}/whatsapp/calling
Security  bearerAuth
Disable calling on a number
Disable calling. Sends calling.status=DISABLED to Meta (best-effort)
and flips the local `callingEnabled` flag off. forwardTo and SIP
creds are preserved so a re-enable does not lose the destination.
Source  zernio-python/openapi.yaml:98627
path id  string
query accountId  string
200    Disabled
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Phone number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## startWhatsAppCallerIdVerification

```text
POST /v1/phone-numbers/{id}/whatsapp/caller-id-verification
Security  bearerAuth
Start caller-ID verification for a customer-brought number
Sends a one-time code to a customer-brought (BYO) WhatsApp number by SMS or voice call, to verify it as caller ID. Re-POST to resend.
Source  zernio-python/openapi.yaml:98652
path id  string
body?  application/json {method?: string enum=["sms", "call"] default="sms"}
200  application/json {verified?: boolean, codeSent?: boolean, method?: string enum=["sms", "call"]}  Code sent (or the number was already verified)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429    Too many verification attempts for this number; wait before retrying
```

## verifyWhatsAppCallerId

```text
POST /v1/phone-numbers/{id}/whatsapp/caller-id-verification/verify
Security  bearerAuth
Confirm the caller-ID verification code
Submits the one-time code the number received. On success, `tel:`
call forwards present the business number itself as caller ID
(`callerIdMode: business`).
Source  zernio-python/openapi.yaml:98695
path id  string
body  application/json {code: string minLength=4 maxLength=10}
200  application/json {verified?: boolean}  Verified
400    Invalid or expired code, or malformed request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429    Attempt lockout from the carrier; wait a few minutes, then request a fresh code
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · WhatsApp](86-whatsapp.md)

Next · [Version 1 · WhatsApp Flows](88-whatsapp-flows.md)
