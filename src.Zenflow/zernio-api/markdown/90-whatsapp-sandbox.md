# Version 1 · WhatsApp Sandbox

The WhatsApp Sandbox group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["WhatsApp Sandbox operation"]
```


```mermaid
flowchart TD
    N0_0["listWhatsAppSandboxSessions"] --> N0_1["Success 200"]
    N1_0["Other responses for listWhatsAppSandboxSessions"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listWhatsAppSandboxSessions

```text
GET /v1/whatsapp/sandbox/sessions
Security  bearerAuth
List your sandbox sessions
Returns all of the authenticated user's non-expired sandbox sessions
(pending + active) plus the sandbox phone number. In practice there
is at most one session per user since the sandbox is one-phone-per-user;
the array shape is preserved for forward compatibility.
Source  zernio-python/openapi.yaml:98856
200  application/json {sessions?: array of WhatsAppSandboxSession, sandboxNumber?: ['string', 'null']}  Sessions retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWhatsAppSandboxSession

```text
POST /v1/whatsapp/sandbox/sessions
Security  bearerAuth
Start a sandbox activation
Creates (or refreshes) a pending sandbox session for the given phone and
immediately fires the verified sandbox template from the shared sandbox
number to that phone. The session activates when the phone owner replies
to that WhatsApp message: the reply itself is proof of ownership.
Source  zernio-python/openapi.yaml:98888
body  application/json {phone: string}
200  application/json {session?: WhatsAppSandboxSession, sandboxNumber?: string}  Session created or refreshed; verification template sent
400    Returned when (a) phone format is invalid, (b) phone equals the sandbox
number itself, (c) the user already has a session for a different phone,
or (d) Meta rejected the template send. The `error` field contains the
specific reason; `param` is set when a field is at fault.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWhatsAppSandboxSession

```text
DELETE /v1/whatsapp/sandbox/sessions/{sessionId}
Security  bearerAuth
Revoke a sandbox session
Hard-deletes the session. The user loses the ability to send to that
phone via the sandbox until they re-activate it. Existing conversations
and messages already exchanged with that phone are untouched.
Revocation only blocks FUTURE sends.
Source  zernio-python/openapi.yaml:98946
path sessionId  string
200  application/json {success?: boolean}  Session revoked
400    Invalid or unknown session id
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · WhatsApp Phone Numbers](89-whatsapp-phone-numbers.md)

Next · [Version 1 · WhatsApp Templates](91-whatsapp-templates.md)
