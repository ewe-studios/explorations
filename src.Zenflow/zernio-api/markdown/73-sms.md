# Version 1 · SMS

The SMS group contains 24 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["SMS operation"]
```


```mermaid
flowchart TD
    N0_0["sendSms"] --> N0_1["Success 200"]
    N1_0["Other responses for sendSms"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## sendSms

```text
POST /v1/sms/messages
Security  bearerAuth
Send an SMS/MMS
Sends an SMS (or MMS when `mediaUrls` is set) from one of your
SMS-enabled numbers. At least one of `text` / `mediaUrls` is required.
Both numbers are normalized to E.164, so `from` matches regardless of
formatting and replies thread into the same inbox conversation.
Source  zernio-python/openapi.yaml:91244
header Idempotency-Key?  string maxLength=255
body  application/json {from: string, to: string, text?: string, mediaUrls?: array of string format="uri" maxItems=10, sendAt?: string format="date-time"}
200  application/json {id?: string, conversationId?: string, status?: string enum=["sent"]}  Message accepted for delivery.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is profile-scoped and `from` belongs to a profile outside its scope (alphanumeric sender IDs included)
404    No SMS-enabled number matches `from`
409    Recipient has opted out (replied STOP), or the same Idempotency-Key is still in flight
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Carrier-side send failed
```

## lookupSmsNumber

```text
GET /v1/sms/lookup
Security  bearerAuth
Look up carrier + line type
Carrier name and line type (mobile / landline / voip / toll-free) for a
number, plus `smsReachable`. Use it to
validate recipients before sending. Each lookup is billed by the
carrier-data provider, so call it explicitly (e.g. pre-validating an
opt-in list), not on every send.
Source  zernio-python/openapi.yaml:91790
query number  string minLength=8
200  application/json {phoneNumber?: string, carrierName?: ['string', 'null'], lineType?: string enum=["mobile", "landline", "voip", "toll-free", "unknown"], smsReachable?: boolean}  Lookup result. An unknown/invalid number returns lineType `unknown` with `smsReachable` false rather than an error.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Lookup provider failed
```

## listSmsOptOuts

```text
GET /v1/sms/opt-outs
Security  bearerAuth
List SMS opt-outs
The recipients who opted out of SMS across your numbers, most recent
first: those who replied STOP and those you recorded with
`POST /v1/sms/opt-outs`. `source` says which. Compliance surface: you
must be able to see and export your opt-out list. Pass `format=csv` to
download a CSV instead of JSON.
Source  zernio-python/openapi.yaml:91826
query format?  string enum=["json", "csv"] default="json"
query limit?  integer default=500 minimum=1 maximum=5000
200  application/json {optOuts?: array of {phoneNumber?: string, optedOutAt?: ['string', 'null'] format="date-time", keyword?: ['string', 'null'], from?: ['string', 'null'], source?: ['string', 'null'] enum=["inbound_stop", "api", null]}, count?: integer} or text/csv string  Opt-out list
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createSmsOptOut

```text
POST /v1/sms/opt-outs
Security  bearerAuth
Record an SMS opt-out
Marks a recipient as opted out on one of your SMS numbers. Use it for
opt-outs you collect yourself (for example keywords like UNSUB or
REVOKE, which the carrier does not recognize). Sends from that number
to the recipient are then refused with `409 recipient_opted_out`.
Source  zernio-python/openapi.yaml:91871
body  application/json SmsOptOutRequest
200  application/json {accountId?: string, phoneNumber?: string, optedOut?: boolean, source?: string enum=["api", "inbound_stop"]}  Recipient is opted out
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteSmsOptOut

```text
DELETE /v1/sms/opt-outs
Security  bearerAuth
Remove an SMS opt-out
Re-subscribes a recipient you opted out with `POST /v1/sms/opt-outs`.
Succeeds as a no-op when the recipient is not opted out.
Source  zernio-python/openapi.yaml:91911
body  application/json SmsOptOutRequest
200  application/json {accountId?: string, phoneNumber?: string, optedOut?: boolean}  Recipient is subscribed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The recipient opted out by texting STOP. Only they can re-subscribe, by texting START.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createSmsSenderId

```text
POST /v1/sms/sender-ids
Security  bearerAuth
Create an alphanumeric sender ID
Registers an alphanumeric sender ID (e.g. `ZERNIO`), a branded `from` for one-way international SMS.
Source  zernio-python/openapi.yaml:91955
body  application/json {senderId: string minLength=3 maxLength=11}
200  application/json {id?: string, senderId?: string, isActive?: boolean}  Sender ID created (or re-activated).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    No payment method on file (code `payment_required`). Sender-ID sends incur carrier fees, so the billing owner needs a card before one can be created.
403    The team is not on usage-based billing, already holds the maximum of 1,000 active sender IDs (code `sender_id_limit_reached`; raisable via support), or had 5 or more sender IDs rejected as brand impersonation in 7 days (code `sender_id_creation_paused`).
409    Billing setup is incomplete for this team (code `billing_setup_incomplete`); contact support.
422    Sender ID rejected: it appears to impersonate a protected brand or institution.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listSmsSenderIds

```text
GET /v1/sms/sender-ids
Security  bearerAuth
List alphanumeric sender IDs
Source  zernio-python/openapi.yaml:92009
200  application/json {senderIds?: array of {id?: string, senderId?: string, isActive?: boolean, createdAt?: ['string', 'null'] format="date-time"}, budget?: {cap?: integer, usedToday?: integer, level?: integer, pendingRequest?: {requestedCap?: integer, level?: integer, requestedAt?: ['string', 'null'] format="date-time"}}}  The team's sender IDs, newest first.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## requestSmsSenderIdLimitIncrease

```text
POST /v1/sms/sender-ids/limit-request
Security  bearerAuth
Request a higher sender ID daily limit
Asks support to raise the team's daily sender-ID message cap.
There is no self-serve raise: the request (desired cap + use case) is
reviewed manually, usually within a business day.
Source  zernio-python/openapi.yaml:92054
body  application/json {requestedCap: integer, reason: string minLength=10 maxLength=2000}
200  application/json {requested?: boolean, requestedCap?: integer}  Request submitted for review.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    A cap-raise request is already awaiting review (code `sender_id_raise_pending`); one at a time.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    Request could not be submitted; retry or contact support.
```

## deleteSmsSenderId

```text
DELETE /v1/sms/sender-ids/{id}
Security  bearerAuth
Delete an alphanumeric sender ID
Deactivates the sender ID so it can no longer send. Re-creating the
same sender ID via `POST /v1/sms/sender-ids` re-activates it.
Source  zernio-python/openapi.yaml:92095
path id  string
200  application/json {deleted?: boolean}  Sender ID deactivated.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Sender ID not found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## startSmsRegistration

```text
POST /v1/sms/registrations
Security  bearerAuth
Start a carrier registration
Starts the US carrier registration that a number needs before SMS delivers: 10DLC (standard company or sole-proprietor) or toll-free verification.
Source  zernio-python/openapi.yaml:92760
body  application/json {registrationType: string enum=["standard_10dlc", "sole_prop_10dlc", "toll_free"], phoneNumbers?: array of string, brand?: {entityType: string enum=["PRIVATE_PROFIT", "PUBLIC_PROFIT", "NON_PROFIT", "GOVERNMENT", "SOLE_PROPRIETOR"], displayName: string, companyName?: string, ein?: string, phone?: string, mobilePhone?: string, street: string, city: string, state: string, postalCode: string, country: string minLength=2 maxLength=2, email?: string format="email", website: string, vertical: string enum=["AGRICULTURE", "COMMUNICATION", "CONSTRUCTION", "EDUCATION", "ENERGY", "ENTERTAINMENT", "FINANCIAL", "GAMBLING", "GOVERNMENT", "HEALTHCARE", "HOSPITALITY", "HUMAN_RESOURCES", "INSURANCE", "LEGAL", "MANUFACTURING", "NGO", "POLITICAL", "POSTAL", "PROFESSIONAL", "REAL_ESTATE", "RETAIL", "TECHNOLOGY", "TRANSPORTATION"], stockSymbol?: string}, campaign?: {usecase: string, subUsecases?: array of string enum=["2FA", "ACCOUNT_NOTIFICATION", "CUSTOMER_CARE", "DELIVERY_NOTIFICATION", "FRAUD_ALERT", "HIGHER_EDUCATION", "MARKETING", "POLLING_VOTING", "PUBLIC_SERVICE_ANNOUNCEMENT", "SECURITY_ALERT"] minItems=2 maxItems=5, description: string minLength=40 maxLength=4096, messageFlow: string minLength=40 maxLength=2048, sample1: string minLength=20, sample2: string minLength=20, helpMessage?: string minLength=20 maxLength=320, optinKeywords: string, optinMessage?: string minLength=20 maxLength=320, optoutKeywords: string, optoutMessage?: string minLength=20 maxLength=320, helpKeywords: string, embeddedLink?: boolean, embeddedPhone?: boolean, numberPool?: boolean, ageGated?: boolean, directLending?: boolean, privacyPolicyLink?: string, termsAndConditionsLink?: string}, messagingBrandName?: string minLength=2 maxLength=60, wizardValues?: object, resubmitRequestId?: string, tollFree?: {businessName: string, corporateWebsite: string format="uri", phoneNumbers: array of string minItems=1, useCase: string, useCaseSummary: string, productionMessageContent: string, optInWorkflow: string maxLength=500, optInWorkflowImageUrls: array of string format="uri" minItems=1, messageVolume: string enum=["10", "100", "1,000", "10,000", "100,000", "250,000", "500,000", "750,000", "1,000,000", "5,000,000", "10,000,000+"], additionalInformation: string, businessAddr1: string, businessAddr2?: string, businessCity: string, businessState: string, businessZip: string, businessContactFirstName: string, businessContactLastName: string, businessContactEmail: string format="email", businessContactPhone: string, businessRegistrationNumber: string, businessRegistrationType: string, businessRegistrationCountry: string, entityType?: string enum=["PRIVATE_PROFIT", "PUBLIC_PROFIT", "NON_PROFIT", "GOVERNMENT", "SOLE_PROPRIETOR"]}}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
200  application/json {registrationId?: string, status?: string enum=["pending"], awaitingOtp?: boolean}  Registration submitted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
422    Carrier registry rejected a field; `param` names it when known.
409    The brand already exists at the carrier and failed identity verification (a rejected registration of yours with the same EIN or legal name); the fix is applied to that brand on reply, a new registration would file and bill a second one.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listSmsRegistrations

```text
GET /v1/sms/registrations
Security  bearerAuth
List carrier registrations
Source  zernio-python/openapi.yaml:92910
query includeDeactivated?  boolean
200  application/json {registrations?: array of {id?: string, registrationType?: string enum=["standard_10dlc", "sole_prop_10dlc", "toll_free"], displayName?: ['string', 'null'], status?: string enum=["pending", "approved", "rejected", "requested", "changes_requested", "deactivated"], brandStatus?: string, campaignStatus?: string, brandId?: ['string', 'null'], campaignId?: ['string', 'null'], declineReason?: ['string', 'null'], tfActionRequiredAt?: ['string', 'null'] format="date-time", phoneNumbers?: array of string, awaitingOtp?: boolean, adminReviewNote?: ['string', 'null'], lastResponseAt?: ['string', 'null'] format="date-time", previouslyRejected?: boolean, lastRejectedAt?: ['string', 'null'] format="date-time", rejectedBeforeSubmission?: boolean, otpExpired?: boolean, reviewRequest?: oneOf(SmsRegistrationReviewRequest, null), trustScore?: ['number', 'null'], throughput?: {label?: string, smsPerMinute?: number, smsPerDay?: number}}}  Registrations, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## preflightSmsRegistration

```text
POST /v1/sms/registrations/preflight
Security  bearerAuth
Pre-check a carrier registration
Dry-run of `POST /v1/sms/registrations` for 10DLC. It returns the findings WITHOUT creating anything.
Source  zernio-python/openapi.yaml:92975
body  application/json {registrationType: string enum=["standard_10dlc", "sole_prop_10dlc"], phoneNumbers?: array of string, brand: object, campaign: object, messagingBrandName?: string minLength=2 maxLength=60}
200  application/json {composed?: {brand?: object, campaign?: object}, advisories?: array of {field?: ['string', 'null'], code?: ['string', 'null'], concern?: string, severity?: string enum=["block", "warn"]}, verdict?: string enum=["pass", "warn", "fail", "unreviewed"], aiUnavailable?: boolean}  Composed payloads + findings.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deactivateSmsRegistration

```text
DELETE /v1/sms/registrations/{id}
Security  bearerAuth
Deactivate a brand/campaign registration
Terminates the campaign with the carrier registry so the recurring monthly campaign fee stops (carriers bill the first 3 months of a campaign regardless). Idempotent.
Source  zernio-python/openapi.yaml:93037
path id  string
200  application/json {status?: string enum=["deactivated"]}  Registration deactivated.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
404    Registration not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getSmsRegistration

```text
GET /v1/sms/registrations/{id}
Security  bearerAuth
Get a carrier registration
Poll this for approval progress after starting a registration.
Source  zernio-python/openapi.yaml:93067
path id  string
200  application/json {id?: string, registrationType?: string enum=["standard_10dlc", "sole_prop_10dlc", "toll_free"], status?: string enum=["pending", "approved", "rejected", "requested", "changes_requested", "deactivated"], brandStatus?: string, campaignStatus?: string, declineReason?: ['string', 'null'], phoneNumbers?: array of string, awaitingOtp?: boolean, adminReviewNote?: ['string', 'null'], reviewRequest?: oneOf(SmsRegistrationReviewRequest, null), campaignContent?: {messageFlow?: string, sample1?: string, sample2?: string}}  Registration
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
404    Registration not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## verifySmsRegistrationOtp

```text
POST /v1/sms/registrations/{id}/verify-otp
Security  bearerAuth
Submit the sole-prop OTP
Completes sole-proprietor 10DLC brand verification by submitting the
one-time PIN texted to the brand's mobile number. On success the
registration continues to campaign creation automatically.
Source  zernio-python/openapi.yaml:93118
path id  string
body  application/json {otpPin: string minLength=4 maxLength=10}
200  application/json {verified?: boolean}  OTP result
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
404    Registration not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## resendSmsRegistrationOtp

```text
POST /v1/sms/registrations/{id}/resend-otp
Security  bearerAuth
Re-send the sole-prop OTP
Re-sends the sole-proprietor verification PIN to the brand's mobile
number. Use it when the original code expired or never arrived. Only
valid while the registration is pending and awaiting its OTP; rate
limited to one send per minute.
Source  zernio-python/openapi.yaml:93158
path id  string
200  application/json {sent?: boolean}  A new code was sent
400    Malformed `id`, or the registration is not awaiting a verification code.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
404    Registration not found
429    A code was sent recently. Wait a minute before requesting another
```

## appealSmsRegistration

```text
POST /v1/sms/registrations/{id}/appeal
Security  bearerAuth
Appeal a rejected campaign
Appeals a rejected 10DLC campaign with the carrier registry. On success the registration returns to `pending`.
Source  zernio-python/openapi.yaml:93190
path id  string
body  application/json {appealReason: string minLength=10 maxLength=2000, messageFlow?: string minLength=40 maxLength=2048, sample1?: string minLength=20, sample2?: string minLength=20}
200  application/json {status?: string enum=["pending"]}  Appeal submitted; the registration is pending again.
400    Malformed `id`, or the registration has no campaign to appeal (fix the brand and re-verify instead).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
404    Registration not found
409    The registration is not rejected, or its campaign is in a state the carriers take no appeal for, such as an expired campaign (code `invalid_resource_state`). Only a campaign the carriers rejected in review can be appealed.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## respondToSmsRegistrationReview

```text
POST /v1/sms/registrations/{id}/respond
Security  bearerAuth
Reply to a change request
Replies to a reviewer change request on a registration in `changes_requested` state. Send a note, hosted document URLs (from `POST /v1/sms/opt-in-proof`), or both, sent together.
Source  zernio-python/openapi.yaml:93242
path id  string
body  application/json {note?: string maxLength=2000, files?: array of string maxItems=5, requestId?: string, answers?: array of {pointId: string, text?: string maxLength=2000, url?: string format="uri", files?: array of string maxItems=5} maxItems=20}
200  application/json {status?: string enum=["requested", "rejected"]}  Reply recorded; the registration is back in review.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller is a team member limited to specific profiles; registrations cover the whole account.
404    Registration not found
409    The registration is not waiting on changes, or `requestId` is no longer the open request (reload it).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadSmsOptInProofFile

```text
POST /v1/sms/opt-in-proof
Security  bearerAuth
Upload opt-in form proof
Hosts a screenshot (or PDF) of your SMS opt-in form and returns its public URL.
Source  zernio-python/openapi.yaml:93311
body  multipart/form-data {file: string format="binary"}
200  application/json {url?: string}  File hosted.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
422    Unsupported file type or file too large
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadSmsOptInProof

```text
POST /v1/sms/registrations/{id}/opt-in-proof
Security  bearerAuth
Upload opt-in form proof for an appeal
Hosts a screenshot (or PDF) of your SMS opt-in form and returns its public URL.
Source  zernio-python/openapi.yaml:93350
path id  string
body  multipart/form-data {file: string format="binary"}
200  application/json {url?: string}  File hosted.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Registration not found
422    Unsupported file type or file too large
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## shareSmsRegistration

```text
POST /v1/sms/registrations/share
Security  bearerAuth
Create a registration share link
Creates a single-use, expiring link (valid 7 days) that lets someone
else (whoever has the legal business details) fill in the carrier
registration form for one of your numbers, without a Zernio login. The
registration is created under your account once the form is submitted.
Source  zernio-python/openapi.yaml:93392
body  application/json {numberId: string}
200  application/json {url?: string, expiresAt?: string format="date-time"}  Share link created.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## enableSmsOnNumber

```text
POST /v1/phone-numbers/{id}/sms
Security  bearerAuth
Enable SMS on a number
Turns on SMS for one of your numbers. Idempotent: re-running re-attempts any carrier-side setup that failed.
Source  zernio-python/openapi.yaml:98279
path id  string
200  application/json {enabled?: boolean, id?: string, phoneNumber?: string, isActive?: boolean, country?: string, smsCapable?: ['boolean', 'null'], mmsCapable?: boolean, domesticOnly?: boolean, notReady?: boolean, pending?: boolean, needsRegistration?: boolean, alreadyRegistered?: boolean, registrationStatus?: ['string', 'null'] enum=["pending", "approved", "rejected", null], reusable?: {registrationId?: string, status?: string}, message?: string}  Result. Check `enabled`: a 200 with `enabled: false` means the number can't do SMS (`smsCapable: false`), isn't ready yet (`notReady: true`) or is waiting on the carrier (`pending: true`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
409    This is a Zernio number that is not active yet or was released, so SMS cannot be enabled on it yet (code invalid_resource_state).
422    This number is hosted by your own carrier (brought via WhatsApp embedded signup), so SMS can't be enabled on it.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## disableSmsOnNumber

```text
DELETE /v1/phone-numbers/{id}/sms
Security  bearerAuth
Disable SMS on a number
Turns off SMS for the number (deactivates its SMS account). The carrier
registration is untouched, so re-enabling later reactivates it,
with no re-registration.
Source  zernio-python/openapi.yaml:98343
path id  string
200  application/json {enabled?: boolean, phoneNumber?: string, disabled?: boolean}  SMS disabled.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## reuseSmsRegistrationForNumber

```text
POST /v1/phone-numbers/{id}/sms/reuse-registration
Security  bearerAuth
Add number to SMS registration
Attaches this number to your existing approved 10DLC campaign instead
of running a fresh registration: the number inherits the campaign's
approval (no new brand or campaign, no extra carrier fee). Enable SMS
on the number first (`POST /v1/phone-numbers/{id}/sms`; its response
tells you whether a reusable registration exists).
Source  zernio-python/openapi.yaml:98375
path id  string
200  application/json {registrationId?: string, status?: string enum=["pending", "approved", "rejected", "requested", "changes_requested", "deactivated"]}  Number added to the existing registration.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
409    No existing SMS registration to reuse for this number
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Reviews](72-reviews.md)

Next · [Version 1 · Sequences](74-sequences.md)
