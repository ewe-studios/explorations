# Version 1 · Voice

The Voice group contains 19 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Voice operation"]
```


```mermaid
flowchart TD
    N0_0["createVoiceCall"] --> N0_1["Success 200"]
    N1_0["Other responses for createVoiceCall"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createVoiceCall

```text
POST /v1/voice/calls
Security  bearerAuth
Place an outbound phone call
Dials `to` FROM one of your voice-enabled numbers and, on answer, bridges the callee to the number's stored forward destination, or to the per-call `forwardTo` override.
Source  zernio-python/openapi.yaml:89937
header Idempotency-Key?  string maxLength=255
body  application/json {to: string, fromNumber?: string, forwardTo?: string, greeting?: string maxLength=1000, recordOverride?: boolean, transcribeOverride?: boolean, transcriptionLanguage?: string enum=["auto", "en", "es"], amd?: boolean, voicemailDropMessage?: string maxLength=1000, ringTimeoutSeconds?: integer default=30 minimum=5 maximum=120}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
200  application/json {success?: boolean, callId?: string, telnyxCallControlId?: string, status?: string enum=["dialing"], direction?: string enum=["outbound"], from?: string, to?: string, forwardTo?: string, greeting?: ['string', 'null'], recordingEnabled?: boolean, transcriptionEnabled?: boolean, transcriptionLanguage?: string enum=["auto", "en", "es"]}  Call originated; lifecycle continues asynchronously.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
422    No voice-enabled number matches `fromNumber`, or no forward destination configured (set the number's forward or pass `forwardTo`).
429    A team or profile call limit was reached (`call_limit_reached`). `details.limit` names it: `team_concurrent_calls`, `team_daily_cost`, `profile_outbound_calls_per_hour`, `profile_daily_call_spend`, or `outbound_paused`.
502    Carrier-side originate failed; the call has been marked failed.
```

## listVoiceCalls

```text
GET /v1/voice/calls
Security  bearerAuth
List phone calls
Your PSTN voice calls (inbound + outbound), newest first. Cursor
pagination: pass the returned `nextCursor` as `before` for the next
page. For a history that also includes WhatsApp calls, use
`GET /v1/calls`.
Source  zernio-python/openapi.yaml:90014
query status?  string enum=["ringing", "answered", "ended", "failed"]
query direction?  string enum=["inbound", "outbound"]
query number?  string
query before?  string format="date-time"
query limit?  integer default=50 minimum=1 maximum=200
query profileId?  string
query externalId?  string minLength=1 maxLength=255
200  application/json {calls?: array of CallRecord, nextCursor?: ['string', 'null'] format="date-time"}  Calls, newest first
400    Invalid query parameter, `profileId` together with `externalId`, or an `externalId` shared by two of your profiles.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The profile named by `profileId` / `externalId` is not visible to the caller.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getVoiceCall

```text
GET /v1/voice/calls/{id}
Security  bearerAuth
Get a phone call
Full call detail, including the transcript segments when transcription was on.
Source  zernio-python/openapi.yaml:90063
path id  string
200  application/json {call?: CallRecord}  Call
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Call not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## endVoiceCall

```text
POST /v1/voice/calls/{id}/end
Security  bearerAuth
Hang up a live call
Hangs up a live call on demand, including an outbound call that is still ringing and has not been answered yet (the callee stops ringing immediately).
Source  zernio-python/openapi.yaml:90091
path id  string
200  application/json {success?: boolean, callId?: string, status?: string}  Hangup issued (or the call was already over).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Call not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Carrier-side hangup failed
```

## getVoiceCallRecording

```text
GET /v1/voice/calls/{id}/recording
Security  bearerAuth
Get a call recording
Resolves a fresh, playable MP3 URL for the call's recording
(provider-signed URLs expire ~10 minutes after signing, so this
endpoint re-signs on demand). Default responds `302 Found` redirecting
to the fresh URL; pass `as=json` to receive `{ url }` instead.
Source  zernio-python/openapi.yaml:90135
path id  string
query as?  string enum=["json"]
302    Redirect to a freshly-signed recording URL.
200  application/json {url?: ['string', 'null'], contentNotRetained?: boolean}  Recording URL (`as=json` only).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Call not found, or no recording is available for this call. A team that does not retain content gets 404 on the redirect form and `{ url: null, contentNotRetained: true }` with JSON.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Recording provider lookup failed
```

## transferVoiceCall

```text
POST /v1/voice/calls/{id}/transfer
Security  bearerAuth
Blind-transfer a live call
Moves the call's current leg to a new destination (a phone number or a SIP endpoint).
Source  zernio-python/openapi.yaml:90170
path id  string
body  application/json {to: string, callerId?: string enum=["business", "caller"] default="business"}
200  application/json {success?: boolean, callId?: string, transferredTo?: string}  Transfer issued.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Call not found
409    Call is not connected yet, or has already ended
422    The carrier refused presenting the caller's number on this route. Retry with callerId business.
429    A transfer to a phone number would go past a team or profile call limit (`call_limit_reached`). `details.limit` names it: `team_concurrent_calls`, `team_daily_cost`, `team_daily_forward_cost`, `team_hourly_forward_minutes`, `profile_daily_call_spend`, or `profile_daily_forward_minutes`. A transfer to a `sip:` URI is not checked against these limits.
```

## getVoiceCallEstimate

```text
GET /v1/voice/calls/estimate
Security  bearerAuth
Estimate call cost
Pre-call cost estimate for an outbound phone call, placed through the Voice API or through a [SIP trunk](/platforms/voice/integrations/elevenlabs).
Source  zernio-python/openapi.yaml:90215
query to  string
query from?  string
query fromNumberId?  string
query trunkId?  string
query via?  string enum=["trunk", "voice"]
query forwardTo?  string
query minutes?  integer default=1 minimum=1 maximum=120
query recording?  boolean
query transcription?  boolean
200  application/json {via?: string enum=["trunk", "voice"], destinationCountry?: string, lineType?: string enum=["mobile", "landline", "fixed_line_or_mobile", "other", "unknown"], callerId?: ['string', 'null'], callerCountry?: ['string', 'null'], minutes?: integer, perMinuteUsd?: number, billingIncrementSeconds?: {first?: integer, next?: integer}, rates?: {mobile?: VoiceCallLineRates, landline?: VoiceCallLineRates}, trunk?: {id?: ['string', 'null'], limitsSource?: string enum=["trunk", "default"], maxDestinationRateUsd?: ['number', 'null'], destinationWhitelisted?: boolean, rateCheck?: string enum=["under", "partial", "over"], outboundEnabled?: ['boolean', 'null'], wouldBlock?: boolean, blockReasons?: array of string enum=["destination_not_whitelisted", "rate_above_cap", "outbound_paused"]}, breakdown?: {telnyxCostUSD?: number, carrierCostUSD?: number, callControlCostUSD?: number, recordingCostUSD?: number, transcriptionCostUSD?: number, brandedCallUSD?: number, billableCostUSD?: number, totalCostUSD?: number}}  Estimate
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    The carrier price list is unavailable. Retry shortly.
```

## createVoiceWebSession

```text
POST /v1/voice/calls/web
Security  bearerAuth
Mint a browser softphone session
Step 1 of the two-step browser softphone handshake. Mints a WebRTC session (token + credential) the browser registers with the `@telnyx/webrtc` SDK.
Source  zernio-python/openapi.yaml:90310
200  application/json {success?: boolean, token?: string, credentialId?: string, expiresAt?: string format="date-time", sdk?: string}  WebRTC session minted.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Failed to mint the WebRTC session
```

## createVoiceWebInboundSession

```text
POST /v1/voice/calls/web/inbound
Security  bearerAuth
Register a browser to receive calls
Mints a login token for the `@telnyx/webrtc` SDK so a browser can receive inbound calls to numbers with `ringInBrowser` on.
Source  zernio-python/openapi.yaml:90347
body?  application/json {phoneNumberId?: string}
200  application/json {enabled: boolean, token?: string, sdk?: string}  Token minted, or browser ringing is off.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    A connector token, a profile-scoped API key or a team member that cannot reach the number's profile, or calls are turned off for this team member.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Failed to mint the WebRTC token
```

## dialVoiceWebCall

```text
POST /v1/voice/calls/web/dial
Security  bearerAuth
Dial from the browser softphone
Step 2 of the browser softphone handshake: rings the browser registered with the credential from `POST /v1/voice/calls/web` first, and dials the target only once the browser answers.
Source  zernio-python/openapi.yaml:90397
body  application/json {to: string, credentialId: string, fromNumber?: string, recordOverride?: boolean, ringTimeoutSeconds?: integer default=30 minimum=5 maximum=120}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
200  application/json {success?: boolean, callId?: string, telnyxCallControlId?: string, status?: string enum=["dialing"], direction?: string enum=["outbound"], from?: string, to?: string, recordingEnabled?: boolean}  Call originated; answer/bridge continue asynchronously.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
422    Invalid or unknown WebRTC credential, or no voice-enabled number matches `fromNumber`
429    A team or profile call limit was reached (`call_limit_reached`). `details.limit` names it: `team_concurrent_calls`, `team_daily_cost`, `profile_outbound_calls_per_hour`, `profile_daily_call_spend`, or `outbound_paused`.
502    Carrier-side originate failed
```

## enableVoiceOnNumber

```text
POST /v1/phone-numbers/{id}/voice
Security  bearerAuth
Enable phone calling on a number
Turns on regular phone (PSTN) calling for one of your numbers and configures how inbound calls are handled.
Source  zernio-python/openapi.yaml:97739
path id  string
body?  application/json {forwardTo?: string, sipAuthUsername?: ['string', 'null'] maxLength=128, sipAuthPassword?: ['string', 'null'] maxLength=256, ringInBrowser?: boolean, recordingEnabled?: boolean, transcriptionEnabled?: boolean, transcriptionLanguage?: string enum=["auto", "en", "es"], voicemailEnabled?: boolean, voicemailGreeting?: string maxLength=1000, businessHoursEnabled?: boolean, businessHoursTimezone?: string maxLength=64, businessHours?: array of {day: integer minimum=0 maximum=6, open: string, close: string} maxItems=21, blockedCallers?: array of string maxItems=1000, forwardCallerId?: string enum=["business", "caller"], ivrEnabled?: boolean, ivrPrompt?: string maxLength=1000, ivrOptions?: array of {digit: string, forwardTo: string, label?: string maxLength=80} maxItems=12}
200  application/json {enabled?: boolean, phoneNumber?: string, pstnForwardTo?: ['string', 'null'], sipAuthUsername?: ['string', 'null'], sipAuthPasswordConfigured?: boolean, ringInBrowser?: boolean, recordingEnabled?: boolean, transcriptionEnabled?: boolean, transcriptionLanguage?: string enum=["auto", "en", "es"], voicemailEnabled?: boolean, voicemailGreeting?: ['string', 'null'], businessHoursEnabled?: boolean, businessHoursTimezone?: ['string', 'null'], businessHours?: array of {day?: integer, open?: string, close?: string}, blockedCallers?: array of string, forwardCallerId?: string enum=["business", "caller"], ivrEnabled?: boolean, ivrPrompt?: ['string', 'null'], ivrOptions?: array of {digit?: string, forwardTo?: string, label?: string}}  Voice enabled; the full effective voice config is echoed back.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
409    This number is attached to a SIP trunk (detach it first), or it is a Zernio number that is not active yet or was released (code invalid_resource_state).
422    This number is hosted by your own carrier (brought via WhatsApp embedded signup), so calls can't be enabled on it.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## disableVoiceOnNumber

```text
DELETE /v1/phone-numbers/{id}/voice
Security  bearerAuth
Disable phone calling on a number
Turns off PSTN calling for the number. The stored forward destination
and settings are preserved, so re-enabling restores the prior config.
Source  zernio-python/openapi.yaml:97843
path id  string
200  application/json {enabled?: boolean, phoneNumber?: string}  Voice disabled.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createSipTrunk

```text
POST /v1/phone-numbers/sip-trunks
Security  bearerAuth
Create a SIP trunk
Creates a SIP trunk an external voice platform (Retell, ElevenLabs,
Vapi, or any SIP endpoint) can import your Zernio numbers into. The
trunk carries both directions: inbound calls on attached numbers are
delivered to `sipHost`, and the platform originates outbound calls
through `termination.uri` with the digest credentials.
Source  zernio-python/openapi.yaml:97986
body  application/json {label: string maxLength=80, sipHost: string, sipPort?: integer minimum=1 maximum=65535, transport?: string enum=["tls", "tcp", "udp"]}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
201  application/json {id?: string, label?: string, sipHost?: string, sipPort?: integer, transport?: string enum=["tls", "tcp", "udp"], termination?: {uri?: string, username?: string}, numbersAttached?: integer, createdAt?: ['string', 'null'] format="date-time", digestPassword?: string}  Trunk created. The digest password is shown only here and on rotate.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    The team is on legacy (non-usage-based) billing, which cannot invoice trunk call costs (code feature_not_available). Move to usage-based billing to use SIP trunking.
409    The team trunk limit was reached (code invalid_resource_state).
422    The host cannot be used as a trunk destination (e.g. a Zernio or carrier host).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listSipTrunks

```text
GET /v1/phone-numbers/sip-trunks
Security  bearerAuth
List SIP trunks
Source  zernio-python/openapi.yaml:98048
200  application/json {trunks?: array of {id?: string, label?: string, sipHost?: string, sipPort?: integer, transport?: string enum=["tls", "tcp", "udp"], termination?: {uri?: string, username?: string}, numbersAttached?: integer, outboundStatus?: ['string', 'null'] enum=["active", "paused_billing", "disabled", null], createdAt?: ['string', 'null'] format="date-time"}, enabled?: boolean}  The team's trunks. Passwords are never included.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSipTrunk

```text
GET /v1/phone-numbers/sip-trunks/{id}
Security  bearerAuth
Get a SIP trunk
Source  zernio-python/openapi.yaml:98090
path id  string
200  application/json {id?: string, label?: string, sipHost?: string, sipPort?: integer, transport?: string enum=["tls", "tcp", "udp"], termination?: {uri?: string, username?: string}, numbersAttached?: integer, createdAt?: ['string', 'null'] format="date-time", numbers?: array of {id?: string, phoneNumber?: string}}  Trunk detail, including the attached numbers.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    SIP trunk not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteSipTrunk

```text
DELETE /v1/phone-numbers/sip-trunks/{id}
Security  bearerAuth
Delete a SIP trunk
Detaches every number still attached to the trunk (their inbound calls
go back to Zernio calling), then tears down the trunk and its
carrier-side objects. Its credentials stop working immediately.
Source  zernio-python/openapi.yaml:98133
path id  string
200  application/json {deleted?: boolean, detachedNumbers?: array of string}  Trunk deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    SIP trunk not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rotateSipTrunkCredentials

```text
POST /v1/phone-numbers/sip-trunks/{id}/rotate-credentials
Security  bearerAuth
Rotate a SIP trunk's password
Mints a new digest password on the trunk. The old password stops
working immediately, so update the destination platform right away.
Source  zernio-python/openapi.yaml:98168
path id  string
200  application/json {termination?: {uri?: string, username?: string}, digestPassword?: string}  New credentials. The password is shown only here.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    SIP trunk not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## attachNumberToSipTrunk

```text
POST /v1/phone-numbers/{id}/sip-trunk
Security  bearerAuth
Attach a number to a SIP trunk
Routes the number's calls to the trunk. The external platform receives its inbound directly and can present it as outbound caller ID.
Source  zernio-python/openapi.yaml:98204
path id  string
body  application/json {trunkId: string}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
200  application/json {attached?: boolean, phoneNumber?: string, trunkId?: string}  Number attached (idempotent for the same trunk).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    The team is on legacy (non-usage-based) billing, which cannot invoice trunk call costs (code feature_not_available). Move to usage-based billing to use SIP trunking. Also returned when the API key is scoped to profiles that do not include this number.
404    Number or trunk not found
409    The number still has Calls or WhatsApp calling enabled, is mid WhatsApp verification, is not active, or is attached to another trunk (code invalid_resource_state).
422    This number is hosted by your own carrier (brought via WhatsApp embedded signup), so it cannot be trunked.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## detachNumberFromSipTrunk

```text
DELETE /v1/phone-numbers/{id}/sip-trunk
Security  bearerAuth
Detach a number from its SIP trunk
Returns the number's calls to Zernio routing. Idempotent when the
number is not attached to any trunk.
Source  zernio-python/openapi.yaml:98248
path id  string
200  application/json {attached?: boolean, phoneNumber?: string}  Number detached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Verify](84-verify.md)

Next · [Version 1 · WhatsApp](86-whatsapp.md)
