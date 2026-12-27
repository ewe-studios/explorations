# Version 1 · Branded Calling

The Branded Calling group contains 17 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Branded Calling operation"]
```


```mermaid
flowchart TD
    N0_0["createBrandedCallingEnterprise"] --> N0_1["Success 201"]
    N1_0["Other responses for createBrandedCallingEnterprise"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createBrandedCallingEnterprise

```text
POST /v1/branded-calling/enterprises
Security  bearerAuth
Register a business for Branded Calling
Stores the legal entity behind your caller identities. Nothing is filed with the carrier until the business's first identity passes review.
Source  zernio-python/openapi.yaml:92125
header Idempotency-Key?  string maxLength=255
body  application/json {legalName: string minLength=3 maxLength=64, doingBusinessAs: string maxLength=255, organizationType: string enum=["commercial", "government", "non_profit"], organizationLegalType: string enum=["corporation", "llc", "partnership", "nonprofit", "other"], countryCode: string, jurisdictionOfIncorporation: string maxLength=255, website: string format="uri", fein: string, industry: string, numberOfEmployees: string enum=["1-10", "11-50", "51-200", "201-500", "501-2000", "2001-10000", "10001+"], organizationContact: BrandedCallingContact, billingContact: BrandedCallingContact, physicalAddress: BrandedCallingAddress, billingAddress: BrandedCallingAddress}
201  application/json BrandedCallingEnterprise  Business stored.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
422    The business is not registered in the US or Canada (code feature_not_available), or the Idempotency-Key was reused with a different body (code idempotency_key_reused).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBrandedCallingEnterprises

```text
GET /v1/branded-calling/enterprises
Security  bearerAuth
List registered businesses
Source  zernio-python/openapi.yaml:92176
200  application/json {enterprises?: array of BrandedCallingEnterprise}  The workspace's businesses.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBrandedCallingEnterprise

```text
GET /v1/branded-calling/enterprises/{id}
Security  bearerAuth
Get a registered business
Source  zernio-python/openapi.yaml:92200
path id  string
200  application/json BrandedCallingEnterprise  The business.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Business not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBrandedCallingEnterprise

```text
DELETE /v1/branded-calling/enterprises/{id}
Security  bearerAuth
Delete a registered business
Refused while the business still has caller identities (delete those first).
Source  zernio-python/openapi.yaml:92222
path id  string
200  application/json {status?: string enum=["deleted"]}  Deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Business not found
409    The business still has caller identities (code invalid_resource_state).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## shareBrandedCallingIdentityForm

```text
POST /v1/branded-calling/share
Security  bearerAuth
Create a caller identity share link
Creates a single-use link (valid 7 days) where the end business fills in the caller identity itself, with no Zernio login. It covers display name, logo, call reasons, the authorizer and the three references.
Source  zernio-python/openapi.yaml:92250
body?  application/json {enterpriseId?: string, identityId?: string}
200  application/json {url?: string, expiresAt?: string format="date-time"}  Share link created.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Business or identity not found, or the identity is not in review
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBrandedCallingCallReasons

```text
GET /v1/branded-calling/call-reasons
Security  bearerAuth
List pre-approved call reasons
The carrier catalogue of call reasons that pass vetting automatically. Any other wording is allowed on an identity but is vetted by hand.
Source  zernio-python/openapi.yaml:92298
200  application/json {callReasons?: array of string}  The catalogue.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBrandedCallingIdentity

```text
POST /v1/branded-calling/identities
Security  bearerAuth
Create a caller identity
Creates a caller identity: what the callee sees (display name, logo and call reasons). It is backed by a registered business and three references the carrier vetting team phones.
Source  zernio-python/openapi.yaml:92321
header Idempotency-Key?  string maxLength=255
body  application/json {enterpriseId: string, displayName: string minLength=1 maxLength=35, callReasons: array of string maxLength=64 minItems=1 maxItems=10, logoUrl?: string, authorizer: {name: string maxLength=255, email: string format="email"}, references: BrandedCallingReferences}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
201  application/json BrandedCallingIdentity  Identity created, in review.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    Usage-based billing is required (code usage_billing_required).
404    Business not found
409  IdempotencyKeyInFlight  Same Idempotency-Key still processing; retry after a short backoff
422    The logo could not be downloaded or is not an image, or the Idempotency-Key was reused with a different body (code idempotency_key_reused).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBrandedCallingIdentities

```text
GET /v1/branded-calling/identities
Security  bearerAuth
List caller identities
Source  zernio-python/openapi.yaml:92389
200  application/json {identities?: array of BrandedCallingIdentity}  The workspace's identities with their numbers.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## preflightBrandedCallingIdentity

```text
POST /v1/branded-calling/identities/preflight
Security  bearerAuth
Dry-run a caller identity before creating it
Validates the exact body `POST /v1/branded-calling/identities` takes and runs the same deterministic lints the review runs on it, without creating anything. Findings carry the same codes and fields as the queued identity's findings.
Source  zernio-python/openapi.yaml:92413
body  application/json {enterpriseId: string, displayName: string minLength=1 maxLength=35, callReasons: array of string maxLength=64 minItems=1 maxItems=10, logoUrl?: string, authorizer: {name: string maxLength=255, email: string format="email"}, references: BrandedCallingReferences}
200  application/json {ok?: boolean, findings?: array of {code?: string enum=["display-name-mismatch", "call-reasons-manual", "authorizer-free-mail", "authorizer-domain-mismatch", "reference-phone-duplicate", "reference-internal", "reference-financial-free-mail", "reference-timezone-invalid", "logo-unreachable"], severity?: string enum=["block", "warn"], field?: string, message?: string}}  The findings; nothing was created.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Business not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBrandedCallingIdentity

```text
GET /v1/branded-calling/identities/{id}
Security  bearerAuth
Get a caller identity
Poll this for review and vetting progress, or subscribe to `branded_calling.identity.status_updated`.
Source  zernio-python/openapi.yaml:92475
path id  string
200  application/json BrandedCallingIdentity  The identity with its numbers.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBrandedCallingIdentity

```text
PATCH /v1/branded-calling/identities/{id}
Security  bearerAuth
Edit or resubmit a caller identity
Allowed while the identity is `requested`, `changes_requested` or `rejected`.
Answering a change request (send `reviewAnswers` keyed by point id, and any
edited fields) puts it back in review. On a carrier rejection the edits are
applied at the carrier and the identity is resubmitted straight away.
Source  zernio-python/openapi.yaml:92498
path id  string
body  application/json {displayName?: string minLength=1 maxLength=35, callReasons?: array of string maxLength=64 minItems=1 maxItems=10, logoUrl?: string, authorizer?: {name: string maxLength=255, email: string format="email"}, references?: BrandedCallingReferences, reviewAnswers?: object, reviewNote?: string maxLength=4000}
200  application/json BrandedCallingIdentity  The updated identity.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found
409    The identity cannot be edited in its current status (code invalid_resource_state).
422    reviewAnswers names a point id that is not on the open change request, or there is no open request (code invalid_field_value, param reviewAnswers).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBrandedCallingIdentity

```text
DELETE /v1/branded-calling/identities/{id}
Security  bearerAuth
Delete a caller identity
Detaches its numbers and removes the identity at the carrier, which ends the monthly fee. Refused while an infringement claim is open.
Source  zernio-python/openapi.yaml:92553
path id  string
200  application/json {status?: string enum=["deleted"]}  Deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found
409    An infringement claim is open on this identity (code invalid_resource_state).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## resendBrandedCallingAuthorizerCode

```text
POST /v1/branded-calling/identities/{id}/verify-email
Security  bearerAuth
Resend the authorizer's code
Emails the authorizer a fresh 6-digit code (the previous one stops working). Only while the identity is `pending_email_verification`.
Source  zernio-python/openapi.yaml:92581
path id  string
200  application/json {status?: string enum=["sent"]}  Code sent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found
409    The identity is not waiting for a code (code invalid_resource_state).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## confirmBrandedCallingAuthorizerEmail

```text
POST /v1/branded-calling/identities/{id}/verify-email/confirm
Security  bearerAuth
Confirm the authorizer's code
The last customer step. On success the stored references are filed and the
identity is submitted to carrier vetting in the same call (`in_review`). If a
later step fails the identity stays `pending_email_verification` with the email
already verified; calling again resumes from that step.
Source  zernio-python/openapi.yaml:92609
path id  string
body  application/json {code: string}
200  application/json BrandedCallingIdentity  The identity, now in carrier vetting.
400    The code is wrong or expired (param code), or the body is invalid.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found
409    The identity is not waiting for a code (code invalid_resource_state).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBrandedCallingIdentityNumbers

```text
GET /v1/branded-calling/identities/{id}/numbers
Security  bearerAuth
List the numbers on a caller identity
Source  zernio-python/openapi.yaml:92647
path id  string
200  application/json {numbers?: array of BrandedCallingIdentityNumber}  Attached numbers with their vetting status.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## attachBrandedCallingNumbers

```text
POST /v1/branded-calling/identities/{id}/numbers
Security  bearerAuth
Attach numbers to a verified identity
Files a Letter of Authorization signed by you (Zernio is named as the authorized agent managing the numbers) and opens a vetting batch of up to 15 US numbers you own.
Source  zernio-python/openapi.yaml:92674
path id  string
body  application/json {phoneNumberIds: array of string minItems=1 maxItems=15, signature: {imageBase64: string, signerName?: string maxLength=255}}
201  application/json {numbers?: array of BrandedCallingIdentityNumber}  Batch opened.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity or phone number not found
409    The identity is not verified yet, or a number already belongs to an identity (code invalid_resource_state).
422    A number is not a US number or not active, or the carrier refused the batch (the message names the number).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## detachBrandedCallingNumbers

```text
DELETE /v1/branded-calling/identities/{id}/numbers
Security  bearerAuth
Detach numbers from an identity
Deregisters the numbers at the carrier and frees them for another identity. Up to 100 per call.
Source  zernio-python/openapi.yaml:92724
path id  string
body  application/json {phoneNumbers: array of string minItems=1 maxItems=100}
200  application/json {removed?: array of string}  Numbers detached.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Identity not found, or none of the numbers is attached to it
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Blogs](21-blogs.md)

Next · [Version 1 · Broadcasts](23-broadcasts.md)
