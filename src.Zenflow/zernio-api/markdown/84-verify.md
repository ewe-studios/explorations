# Version 1 · Verify

The Verify group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Verify operation"]
```


```mermaid
flowchart TD
    N0_0["createVerification"] --> N0_1["Success 201, 200"]
    N1_0["Other responses for createVerification"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createVerification

```text
POST /v1/verify/verifications
Security  bearerAuth
Send a verification code
Generate a one-time code, deliver it to the recipient, and store only its hash. Check the user-typed code with POST /v1/verify/verifications/{verificationId}/check.
Source  zernio-python/openapi.yaml:145433
body  application/json {channel: string enum=["sms", "whatsapp"], to: string, from?: string, brandName?: string maxLength=30, codeLength?: integer default=6 minimum=4 maximum=8, ttlMinutes?: integer default=10 minimum=1 maximum=15}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
201  application/json Verification  Verification created and the code sent.
200  application/json Verification  Active verification found: a fresh code was resent (`resend: true`).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    Verifications require usage-based billing.
404    The 'from' number is not an SMS-enabled (sms) or connected WhatsApp (whatsapp) number on this account.
409    The recipient has opted out of messages from your number.
422    No number on your account for the channel (code linked_account_required), or, on whatsapp, the verification template is still in Meta review (code template_pending, retry after `retryAfterSeconds`) or was rejected, paused or disabled by Meta (code template_rejected, `details.status` and `details.reason` say why), or the WhatsApp number needs reconnection (code invalid_resource_state).
429    Resend cooldown or a send cap was hit; `retryAfterSeconds` says when to retry.
```

## getVerification

```text
GET /v1/verify/verifications/{verificationId}
Security  bearerAuth
Get a verification
Current state of a verification. `status` is effective (a pending code
past its expiry reads as `expired`). Verification records are deleted
24 hours after creation, after which this returns 404.
Source  zernio-python/openapi.yaml:145503
path verificationId  string
200  application/json Verification  The verification.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Verification not found (or already reaped).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkVerification

```text
POST /v1/verify/verifications/{verificationId}/check
Security  bearerAuth
Check a verification code
Verify the code the user typed. Wrong, expired, and exhausted codes
answer 200 with `valid: false` and the settled `status`. Only an
unknown id is a 404. A correct code consumes the verification
(single-use, `status: approved`) and fires the `verification.approved`
webhook; the 5th wrong attempt settles it as `max_attempts_reached`
and fires `verification.failed`.
Source  zernio-python/openapi.yaml:145532
path verificationId  string
body  application/json {code: string}
200  application/json allOf(Verification, {valid?: boolean})  Check result: the verification plus `valid`.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Verification not found (or already reaped).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Validate](83-validate.md)

Next · [Version 1 · Voice](85-voice.md)
