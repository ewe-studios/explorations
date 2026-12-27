# Version 1 · Calls

The Calls group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Calls operation"]
```


```mermaid
flowchart TD
    N0_0["listCalls"] --> N0_1["Success 200"]
    N1_0["Other responses for listCalls"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listCalls

```text
GET /v1/calls
Security  bearerAuth
List all calls (unified history)
Unified call history across ALL of your numbers: both channels
(WhatsApp Business Calling + regular phone/PSTN), inbound and outbound,
newest first. Unlike `GET /v1/voice/calls` (PSTN-only) and
`GET /v1/whatsapp/calls` (one account at a time), this endpoint needs no
`accountId` and never requires fanning out one request per number.
Source  zernio-python/openapi.yaml:89809
query channel?  string enum=["whatsapp", "pstn"]
query status?  string enum=["ringing", "answered", "ended", "failed"]
query direction?  string enum=["inbound", "outbound"]
query number?  string
query search?  string
query before?  string format="date-time"
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {calls?: array of allOf(CallRecord, {contactName?: string}), nextCursor?: ['string', 'null'] format="date-time"}  Calls, newest first
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCall

```text
GET /v1/calls/{id}
Security  bearerAuth
Get a call (any channel)
Channel-agnostic call detail: works for both WhatsApp and regular
phone (PSTN) calls, so any row from `GET /v1/calls` can be opened
without branching on `channel`. Returns the full call including
transcript segments, with `contactId`/`contactName` set when the
counterparty matches a CRM contact.
Source  zernio-python/openapi.yaml:89862
path id  string
200  application/json {call?: allOf(CallRecord, {contactName?: string})}  Call
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Call not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCallRecording

```text
GET /v1/calls/{id}/recording
Security  bearerAuth
Get a call recording
Channel-agnostic recording fetch: resolves a fresh, playable MP3 URL
for any call regardless of channel (provider-signed URLs expire ~10
minutes after signing, so this re-signs on demand). Default responds
`302 Found` redirecting to the fresh URL; pass `as=json` to receive
`{ url }` instead.
Source  zernio-python/openapi.yaml:89900
path id  string
query as?  string enum=["json"]
302    Redirect to a freshly-signed recording URL.
200  application/json {url?: ['string', 'null'], contentNotRetained?: boolean}  Recording URL (`as=json` only).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Call not found, or no recording is available for this call. A team that does not retain content gets 404 on the redirect form and `{ url: null, contentNotRetained: true }` with JSON.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Recording provider lookup failed
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Calendar](26-calendar.md)

Next · [Version 1 · Changelog](28-changelog.md)
