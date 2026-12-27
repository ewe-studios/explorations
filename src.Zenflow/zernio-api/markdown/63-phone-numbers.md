# Version 1 · Phone Numbers

The Phone Numbers group contains 31 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Phone Numbers operation"]
```


```mermaid
flowchart TD
    N0_0["listPhoneNumbers"] --> N0_1["Success 200"]
    N1_0["Other responses for listPhoneNumbers"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listPhoneNumbers

```text
GET /v1/phone-numbers
Security  bearerAuth
List phone numbers
List all phone numbers purchased by the authenticated user.
By default, released numbers are excluded. Connected (bring-your-own)
WhatsApp numbers are returned in the separate `connected` array; they
are not billed and have no provisioning lifecycle.
Source  zernio-python/openapi.yaml:94836
query status?  string enum=["provisioning", "verifying", "pending_payment", "pending_regulatory", "regulatory_declined", "active", "suspended", "releasing", "released"]
query profileId?  string
200  application/json {numbers?: array of OwnedPhoneNumber, connected?: array of {accountId?: string, phoneNumber?: ['string', 'null'], displayName?: ['string', 'null'], profileId?: ['string', 'null'], connectedAt?: ['string', 'null'] format="date-time", callingEnabled?: boolean}, imessage?: array of ImessageSenderLifecycle, sandbox?: {phoneNumber?: string, accountId?: ['string', 'null'], template?: {name?: string, language?: string}, isSandbox?: boolean}}  Phone numbers retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPhoneNumber

```text
GET /v1/phone-numbers/{id}
Security  bearerAuth
Get phone number
Retrieve the current status of a purchased phone number. Poll this to track:
Source  zernio-python/openapi.yaml:94929
path id  string
200  application/json {phoneNumber?: {id?: string, phoneNumber?: string, label?: ['string', 'null'] maxLength=64, status?: string enum=["pending_payment", "pending_regulatory", "regulatory_declined", "provisioning", "verifying", "active", "suspended", "releasing", "released"], country?: string, metaPreverifiedId?: string, metaVerificationStatus?: string, onfidoVerificationUrl?: ['string', 'null'], endUserFirstName?: ['string', 'null'], endUserLastName?: ['string', 'null'], regulatoryDeclineReason?: ['string', 'null'], provisionedAt?: string format="date-time", sipTrunkId?: ['string', 'null']}}  Phone number retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## releasePhoneNumber

```text
DELETE /v1/phone-numbers/{id}
Security  bearerAuth
Release phone number
Release a purchased phone number. This will:
1. Disconnect any linked WhatsApp account
2. Decrement the Stripe subscription quantity (or cancel if last number)
3. Release the number from Telnyx
4. Mark the number as released
Source  zernio-python/openapi.yaml:94982
path id  string
200  application/json {message?: string, phoneNumber?: {id?: string, phoneNumber?: string, status?: string, releasedAt?: string format="date-time"}}  Phone number released successfully
400    Phone number is already released or being released
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The number is attached to a SIP trunk (detach it first), or it changed state while a pending order was being cancelled (code invalid_resource_state).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## purchasePhoneNumber

```text
POST /v1/phone-numbers/purchase
Security  bearerAuth
Purchase phone number
Buys a phone number, payment-first. The system provisions a number and auto-assigns it, unless you pass `phoneNumber` to buy one exact number from `GET /v1/phone-numbers/available`.
Source  zernio-python/openapi.yaml:95029
body  application/json {profileId: string, country?: string default="US", numberType?: string enum=["local", "mobile", "national", "toll_free"], areaCode?: string, claimId?: string, phoneNumber?: string, connectWhatsapp?: boolean default=true, wantsSms?: boolean default=false, wantsWhatsapp?: boolean default=false, purchaseIntentId?: string maxLength=100, allowMultiple?: boolean default=false}
200  application/json oneOf({message?: string, checkoutUrl?: string format="uri"}, {message?: string, phoneNumber?: {id?: string, phoneNumber?: string, status?: string, country?: string, provisionedAt?: string format="date-time", metaPreverifiedId?: string, metaVerificationStatus?: string, profileId?: string}}, {status?: string enum=["already_purchased"], numberId?: string, phoneNumber?: string, profileId?: string})  Either a checkout URL (first number) or the provisioned phone number (subsequent numbers).
400    Plan limit reached, profileId required, or country not available
401    Missing or invalid API key.
403    A paid plan is required.
409    The purchase was not made. The code says why:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    The carrier could not take the order just now (code CARRIER_UNAVAILABLE); the number is not taken, retry the same request in a minute.
202  application/json {status?: string enum=["kyc_required"], country?: string, numberType?: string, purchaseIntentId?: string, kycUrl?: string}  Country requires end-user KYC before the number can be ordered.
402    No card on file (usage-based account): code PAYMENT_REQUIRED, add a card, then retry. Balance billing: code insufficient_balance (balance at $0, or below the number's first month while auto top-up cannot refill it) or usage_limit_reached; add funds at `funding_url` (`required_cents` is what the balance must hold), then retry.
422    International numbers require usage-based billing (legacy Stripe users are US-only). Response body code: USAGE_BILLING_REQUIRED.
```

## getPhoneNumberClaim

```text
GET /v1/phone-numbers/claims/{claimId}
Security  bearerAuth
Resolve a number claim
Resolves a `claimId` from a keyless search or purchase into the
selection it carries (country, number type, area and exact number)
priced at today's rate. The dashboard calls it when a person lands
from a `claimUrl`. The number is not held, so buying it can still fail
with 409 PHONE_NUMBER_UNAVAILABLE.
Source  zernio-python/openapi.yaml:95263
path claimId  string
200  application/json {country?: {code?: string, needsKyc?: boolean, monthlyCents?: integer, types?: array of object}, type?: object, area?: {ndc?: string, name?: string, count?: integer}, phoneNumber?: ['string', 'null']}  The claimed selection.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The claim expired (after 7 days), is invalid, or its country or type is no longer sold.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPhoneNumberCountries

```text
GET /v1/phone-numbers/countries
Security  no scheme declared
List offerable number countries
The phone number countries available to purchase. Drives the country picker.
Source  zernio-python/openapi.yaml:95310
200  application/json {countries?: array of {code?: string, tier?: integer enum=[1, 2, 3, 4], monthlyCents?: integer, needsKyc?: boolean, callsAvailable?: boolean, whatsappAvailable?: boolean, smsAvailable?: boolean, outboundCallingAvailable?: boolean, inStock?: boolean, preOrderable?: boolean, types?: array of {numberType?: string enum=["local", "mobile", "national", "toll_free"], tier?: ['integer', 'null'] enum=[1, 2, 3, 4, null], needsKyc?: boolean, monthlyCents?: integer, whatsappAvailable?: boolean, smsAvailable?: boolean, callsAvailable?: boolean, inStock?: boolean, fulfilment?: string enum=["instant", "request"], preOrderable?: boolean}}}  Offerable countries, cheapest first.
```

## searchAvailablePhoneNumbers

```text
GET /v1/phone-numbers/available
Security  anonymous or bearerAuth
Search available numbers
Search the provider's inventory for numbers available to purchase in a country (default US). Optional filters narrow the results.
Source  zernio-python/openapi.yaml:95376
query country?  string default="US"
query numberType?  string enum=["local", "mobile", "national", "toll_free"]
query areaCode?  string
query type?  string
query prefix?  string
query locality?  string
query contains?  string
query sms?  boolean
query limit?  integer default=20 maximum=100
query masked?  boolean
200  application/json {country?: string, numberType?: string, requireSms?: boolean, numbers?: array of {phoneNumber?: string, features?: array of string, locality?: string, bestEffort?: boolean, maskedNumber?: string, numberType?: string, claimId?: string, claimUrl?: string}, masked?: boolean, near?: ['string', 'null'], claimId?: string, claimUrl?: string}  Available numbers.
400    Country not offerable, numberType outside the four offered, or a query parameter this endpoint does not know (the message lists the accepted ones; nothing is silently ignored).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429    Keyless rate limit reached. Retry later or send an API key.
```

## checkPhoneNumberAvailability

```text
GET /v1/phone-numbers/availability
Security  anonymous or bearerAuth
Check country availability
Pre-purchase check, so you can warn BEFORE a customer invests in KYC (regulated review is async, 1-3 days). Call this before starting the KYC form for regulated countries.
Source  zernio-python/openapi.yaml:95446
query country  string
query numberType?  string enum=["local", "mobile", "national", "toll_free"]
query sms?  boolean
200  application/json {country?: string, numberType?: string, available?: boolean, preOrderable?: boolean, addressConstraint?: string enum=["geo", "country", "none"], areas?: array of string, areaOptions?: array of {ndc?: string, name?: string, count?: integer}, soldOutAreas?: array of {ndc?: string, name?: string, preOrderable?: boolean}, areaAvailability?: {inStock?: array of {ndc?: string, name?: string, count?: integer, ndcs?: array of string, aliases?: array of string}, preOrder?: array of {ndc?: string, name?: string, ndcs?: array of string, aliases?: array of string}, outOfStock?: array of {ndc?: string, name?: string, listed?: integer, ndcs?: array of string, aliases?: array of string}}}  Availability + address constraint.
400    Country not offerable, or the inventory provider rejected the lookup (its 4xx status is forwarded as-is).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The inventory provider was unreachable or returned an unclassified error.
```

## getPhoneNumberKycForm

```text
GET /v1/phone-numbers/kyc
Security  bearerAuth
Get KYC form spec
For a Tier 3/4 country, the fields the end customer must provide (Telnyx
regulatory requirements) before a number can be ordered: text, date,
address, or file (document) per requirement.
Source  zernio-python/openapi.yaml:96032
query country  string
query numberType?  string enum=["local", "mobile", "national", "toll_free"]
query profileId?  string
200  application/json {country?: string, numberType?: string, fields?: array of {requirementId?: string, label?: string, kind?: string enum=["text", "date", "address", "file", "action"], description?: ['string', 'null'], example?: ['string', 'null'], localTo?: ['string', 'null']}, reusable?: {available?: boolean, fromPhoneNumber?: string, details?: array of {label?: string, value?: string}, options?: array of {id?: string, fromPhoneNumber?: string, instant?: boolean, details?: array of {label?: string, value?: string, documentId?: string}}}, pendingReview?: boolean}  The KYC form spec.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## submitPhoneNumberKyc

```text
POST /v1/phone-numbers/kyc
Security  bearerAuth
Submit KYC
Submit the end customer's KYC (textual values, uploaded documents, address) for a Tier 3/4 country. Documents are streamed straight to the number provider and are not stored by Zernio.
Source  zernio-python/openapi.yaml:96113
body  application/json {profileId: string, country: string, submissionId?: string, quantity?: integer default=1 minimum=1 maximum=5, reuse?: boolean, reuseOptionId?: string, reuseFrom?: string, areaCode?: string, purchaseIntentId?: string maxLength=100, phoneNumber?: string, preOrder?: boolean, endUserFirstName?: string, endUserLastName?: string, values?: object, documents?: array of oneOf({requirementId: string, filename: string, base64: string}, {requirementId: string, documentId: string, issuedAt?: string format="date"}), address?: {requirementId?: string, country_code?: string, business_name?: string, first_name?: string, last_name?: string, street_address?: string, extended_address?: string, locality?: string, administrative_area?: string, postal_code?: string}}
200  application/json {status?: string enum=["kyc_submitted", "kyc_reused", "kyc_already_submitted"], preOrder?: boolean, phoneNumber?: {id?: string, status?: string, country?: string}, numbers?: array of {id?: string, status?: string, phoneNumber?: string, country?: string}}  KYC submitted (or already submitted); number pending review.
400    Validation error (e.g. address not in-country, file too large), or a country and type that needs no KYC (code invalid_field_value; buy it with POST /v1/phone-numbers/purchase).
409    Conflict. The `code` says which case:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## viewPhoneNumberKycDocument

```text
GET /v1/phone-numbers/kyc/document/{documentId}
Security  bearerAuth
View a KYC document on file
Stream a document backing a reusable verification, so the account holder can see what's on file before reusing it. The ids are the `documentId` values from GET /v1/phone-numbers/kyc `reusable.options[].details[]`.
Source  zernio-python/openapi.yaml:96227
path documentId  string
200  application/pdf string format="binary"  The document, streamed inline.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    No such document for this account.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadPhoneNumberKycDocument

```text
POST /v1/phone-numbers/kyc/upload-document
Security  bearerAuth
Upload a KYC document
Upload ONE document and get back its provider document id, to reference from POST /v1/phone-numbers/kyc via `documents[].documentId`.
Source  zernio-python/openapi.yaml:96259
header X-Filename  string
body  application/octet-stream string format="binary"
200  application/json {documentId?: string}  Document uploaded.
400    Missing X-Filename, empty body, or file too large (over 20MB).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## validatePhoneNumberKycAddress

```text
POST /v1/phone-numbers/kyc/validate-address
Security  bearerAuth
Pre-validate KYC address
Optional early check for the address step of a Tier 4 (end-user identity) registration. It validates a postal address for deliverability BEFORE the full KYC submit, so it can be corrected before any documents are uploaded.
Source  zernio-python/openapi.yaml:96298
body  application/json {country: string minLength=2 maxLength=2, street_address: string, extended_address?: string, locality: string, administrative_area?: string, postal_code: string}
200  application/json {ok?: boolean, skipped?: boolean}  Address is deliverable, or the pre-check was skipped (no region supplied).
400    The country isn't offered, or the address could not be verified. When the
provider returned usable corrections, `details.addressSuggestions` carries
them per field for a one-click "apply suggestion" card. (Flat error
envelope: `error` is the human message; `code`/`param`/`details` are
top-level siblings.)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPhoneNumberKycLink

```text
POST /v1/phone-numbers/kyc/share
Security  bearerAuth
Create a hosted KYC link
Create a single-use, 7-day hosted KYC link that your end customer completes WITHOUT a Zernio login. Useful when the person who holds the ID and address is not your team.
Source  zernio-python/openapi.yaml:96373
body  application/json {profileId: string, country: string minLength=2 maxLength=2, areaCode?: string, purchaseIntentId?: string maxLength=100, language?: string enum=["en", "es", "pt-BR"], branding?: {companyName?: string maxLength=60, logoUrl?: string format="uri", brandColor?: string}, redirect_url?: string format="uri"}
200  application/json {url?: string, token?: string, expiresAt?: string format="date-time"}  Hosted KYC link created.
400    Country does not require KYC (not a regulated country), or `areaCode` has no stock for the chosen `numberType`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createPhoneNumberPortIn

```text
POST /v1/phone-numbers/port-in
Security  bearerAuth
Port numbers in
Submit a port-in for one or more existing numbers from another carrier.
Source  zernio-python/openapi.yaml:96448
body  application/json {phoneNumbers: array of string minItems=1 maxItems=50, endUser: {entityName: string, authPersonName: string, billingPhoneNumber?: string, accountNumber: string, pinPasscode?: string, taxIdentifier?: string maxLength=50, businessIdentifier?: string maxLength=50, streetAddress: string, extendedAddress?: string, locality: string, administrativeArea?: string, postalCode: string, countryCode: string enum=["US", "CA", "GB", "ES", "DE", "FR", "NL", "AU", "BR"] minLength=2 maxLength=2}, loaDocumentId: string, invoiceDocumentId: string, focDatetimeRequested?: string format="date-time", customerReference?: string maxLength=100, portType?: string enum=["full", "partial"] default="full", profileId?: string, requirements?: array of {requirementTypeId: string, fieldValue: string maxLength=1000} maxItems=30}
201  application/json {id?: string, telnyxPortingOrderId?: string, status?: string enum=["draft", "pending", "foc_confirmed", "ported", "exception", "cancelled"], phoneNumbers?: array of string, orders?: array of {id?: string, telnyxPortingOrderId?: string, status?: string, phoneNumbers?: array of string, error?: string}}  Port submitted. Top-level fields mirror the first successfully submitted order; per-order truth (including failures) is in `orders`.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    A number is already provisioned, or already in an in-flight port
422    A number is not portable (reason included), numbers span multiple non-US/CA countries, or every split order failed to submit
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPhoneNumberPortIns

```text
GET /v1/phone-numbers/port-in
Security  bearerAuth
List port-in orders
Your porting orders, newest first (max 50). Poll this for port progress:
pending, confirmed FOC date, exception reason, or ported.
Source  zernio-python/openapi.yaml:96567
200  application/json {orders?: array of {id?: string, status?: string enum=["draft", "pending", "foc_confirmed", "ported", "exception", "cancelled"], telnyxStatusValue?: ['string', 'null'], phoneNumbers?: array of string, fastPortEligible?: ['boolean', 'null'], focDatetimeRequested?: ['string', 'null'] format="date-time", focDatetimeActual?: ['string', 'null'] format="date-time", declineReason?: ['string', 'null'], submittedAt?: ['string', 'null'] format="date-time", portedAt?: ['string', 'null'] format="date-time", createdAt?: string format="date-time"}}  Porting orders
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkPhoneNumberPortability

```text
POST /v1/phone-numbers/port-in/check
Security  anonymous or bearerAuth
Check portability
Pre-flight portability check, BEFORE the user commits to a port order (LOA, invoice, service address). For each number it returns:
Source  zernio-python/openapi.yaml:96608
body  application/json {phoneNumbers: array of string minItems=1 maxItems=50, claimLinks?: boolean}
200  application/json {results?: array of {phoneNumber?: string, portable?: boolean, fastPortable?: boolean, messagingCapable?: ['boolean', 'null'], lineType?: ['string', 'null'], carrierName?: ['string', 'null'], countryCode?: ['string', 'null'], phoneNumberType?: ['string', 'null'], notPortableReason?: ['string', 'null'], claimId?: string, claimUrl?: string}}  Per-number portability.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429    Keyless calls only. The per-IP limit or the shared daily budget is spent; `Retry-After` says when to try again. Send an API key to skip both.
```

## getPhoneNumberPortClaim

```text
GET /v1/phone-numbers/port-in/claims/{claimId}
Security  bearerAuth
Resolve a port claim
Resolves a `claimId` from a keyless portability check into the number
it carries. The dashboard calls it when a person lands from a port
`claimUrl`, to open the port form with that number filled in. It does
not start a port.
Source  zernio-python/openapi.yaml:96696
path claimId  string
200  application/json {phoneNumber?: string, countryCode?: ['string', 'null']}  The claimed number.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The claim expired (after 7 days) or is invalid.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadPhoneNumberPortInDocument

```text
POST /v1/phone-numbers/port-in/documents
Security  bearerAuth
Upload a porting document
Upload ONE porting document and get back its `documentId`.
Source  zernio-python/openapi.yaml:96729
body  multipart/form-data {file: string format="binary", kind?: string}
200  application/json {documentId?: string}  Document uploaded.
400    Missing file, file too large, or unsupported type
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPhoneNumberPortInRequirements

```text
GET /v1/phone-numbers/port-in/requirements
Security  bearerAuth
Country porting requirements
The country-specific information a port-in needs BEYOND the LOA, invoice, and account/address details, such as an ID copy, proof of address, a tax id, or a porting code.
Source  zernio-python/openapi.yaml:96775
query country  string minLength=2 maxLength=2
query numberType?  string enum=["local", "mobile", "national", "toll_free"] default="local"
200  application/json {country?: string, numberType?: string, supported?: boolean, fields?: array of {requirementId?: string, label?: string, kind?: string enum=["text", "date", "address", "file", "action"], description?: string, example?: string, acceptableValues?: array of string}}  Requirement fields for the country/type combination.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
422    Country not supported for port-in
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPhoneNumberPortInOrderRequirements

```text
GET /v1/phone-numbers/port-in/{id}/requirements
Security  bearerAuth
A port-in order's pending requirements
The live requirements on an EXISTING porting order: which are filled,
which are still pending, and which bounced on review
(`requirement-info-exception`). Use it to fix and resubmit a rejected
international port. Same field shape as the country-level requirements
endpoint, plus per-requirement status.
Source  zernio-python/openapi.yaml:96826
path id  string
200  application/json {country?: string, requirements?: array of {requirementId?: string, label?: string, kind?: string enum=["text", "date", "address", "file", "action"], description?: string, example?: string, acceptableValues?: array of string, status?: string, filled?: boolean}}  The order's requirements with statuses.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Porting order not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## cancelPhoneNumberPortIn

```text
DELETE /v1/phone-numbers/port-in/{id}
Security  bearerAuth
Cancel a port-in
Cancel an in-flight port (wrong number, staying with the old carrier).
Only orders that haven't ported can be cancelled; a completed port is a
normal number release instead. The carrier may report `cancel-pending`
briefly while the losing carrier acknowledges; it settles to
`cancelled`.
Source  zernio-python/openapi.yaml:96872
path id  string
200  application/json {id?: string, status?: string enum=["draft", "pending", "foc_confirmed", "ported", "exception", "cancelled"]}  Cancel accepted (idempotent when already cancelled).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Porting order not found
409    Port already completed (release the number instead), or the carrier rejected the cancel (reason included)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## reviewPhoneNumberKycPacket

```text
POST /v1/phone-numbers/kyc/review-packet
Security  bearerAuth
Pre-review a KYC packet
Advisory dry-run of a regulated-KYC packet before submitting.
Source  zernio-python/openapi.yaml:96906
body  application/json {country: string minLength=2 maxLength=2, numberType: string, values?: object, address?: object, docs: array of {requirementId: string, documentId: string, issuedAt?: string format="date"} minItems=1 maxItems=4}
200  application/json {advisories?: array of {requirementId?: string, concern?: string}}  Advisories (empty when the packet looks fine or the review was unavailable).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getPhoneNumberRemediation

```text
GET /v1/phone-numbers/{id}/remediate
Security  bearerAuth
Get declined requirements
For a number in `regulatory_declined`, returns ONLY the requirements the reviewer flagged declined, as a form spec (same shape as the KYC form GET).
Source  zernio-python/openapi.yaml:96964
path id  string
200  application/json {country?: string, numberType?: string, declineReason?: ['string', 'null'], fields?: array of object}  The declined requirements to fix.
400    Number is not awaiting remediation
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## remediatePhoneNumber

```text
POST /v1/phone-numbers/{id}/remediate
Security  bearerAuth
Resubmit a declined number
Submit corrected values/documents for the declined requirement(s). We
PATCH them onto the SAME requirement group and re-submit it for approval;
the number goes `regulatory_declined` → `pending_regulatory`. No new
number and no new billing. Body shape matches the KYC submit (values /
documents / address). Send only the corrected fields.
Source  zernio-python/openapi.yaml:96998
path id  string
body  application/json {values?: object, documents?: array of oneOf({requirementId: string, filename: string, base64: string}, {requirementId: string, documentId: string}), address?: object}
200  application/json {status?: string, phoneNumber?: {id?: string, status?: string}}  Re-submitted for approval.
400    Number is not awaiting remediation / nothing to remediate
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replyToPhoneNumberReviewer

```text
POST /v1/phone-numbers/{id}/remediate/reply
Security  bearerAuth
Reply to the regulatory reviewer
Post a free-text reply (with optional file attachments) to the reviewer on a number awaiting remediation. Use it for asks the structured form can't express (e.g. "is this personal or business?").
Source  zernio-python/openapi.yaml:97047
path id  string
body  application/json {text?: string maxLength=2000, attachments?: array of {filename: string, base64: string} maxItems=5}
200  application/json {posted?: boolean, attachments?: integer}  Reply posted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Couldn't deliver the reply to the reviewer; retry.
```

## respondToPhoneNumberReviewer

```text
POST /v1/phone-numbers/{id}/remediate/respond
Security  bearerAuth
Respond to the regulatory reviewer (message + corrections)
Send a single response to the reviewer on a number awaiting remediation: a free-text message and/or corrected requirement documents, in one call.
Source  zernio-python/openapi.yaml:97104
path id  string
body  application/json {message?: string maxLength=2000, documents?: array of {requirementId: string, filename?: string, base64?: string, documentId?: string, issuedAt?: string format="date"}, address?: object, entityType?: ['string', 'null'] enum=["individual", "business", null], attachments?: array of {filename: string, base64: string} maxItems=5}
200  application/json {status?: string enum=["resubmitted", "replied"], posted?: boolean, phoneNumber?: {id?: string, status?: string}, siblingsResubmitted?: integer}  Response sent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
409    Number's registration is held under our own carrier registration; nothing for you to correct.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Couldn't deliver your response to the reviewer; retry.
```

## createPhoneNumberStockWatch

```text
POST /v1/phone-numbers/stock-watches
Security  bearerAuth
Watch an out-of-stock country
Get notified the first time an out-of-stock country has deliverable numbers again: an email to the account holder plus the `phone_number.stock_available` webhook.
Source  zernio-python/openapi.yaml:97873
body  application/json {country: string minLength=2 maxLength=2, numberType?: string enum=["local", "mobile", "national", "toll_free"], areaCode?: string}
201  application/json allOf(PhoneNumberStockWatch, {preOrderable?: boolean})  Watch created.
200  application/json allOf(PhoneNumberStockWatch, {preOrderable?: boolean})  A watch for this country and type already existed; returned unchanged.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    The country (or the watched area) is in stock right now (buy instead of watching), or the 20-watch limit is reached (code invalid_resource_state).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listPhoneNumberStockWatches

```text
GET /v1/phone-numbers/stock-watches
Security  bearerAuth
List stock watches
Source  zernio-python/openapi.yaml:97935
200  application/json {watches?: array of PhoneNumberStockWatch}  The caller's active watches, oldest first.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deletePhoneNumberStockWatch

```text
DELETE /v1/phone-numbers/stock-watches/{id}
Security  bearerAuth
Stop watching a country
Source  zernio-python/openapi.yaml:97960
path id  string
200  application/json {deleted?: boolean}  Watch deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Stock watch not found (code stock_watch_not_found).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## requestPhoneNumberWhatsAppCode

```text
POST /v1/phone-numbers/{id}/whatsapp/request-code
Security  bearerAuth
Request the WhatsApp verification code for a number
Starts (or restarts) WhatsApp verification of a Zernio-hosted number. Used to connect WhatsApp on a number bought for calls or SMS.
Source  zernio-python/openapi.yaml:98409
path id  string
body?  application/json {method?: string enum=["SMS", "VOICE"]}
200  application/json {message?: string, method?: string enum=["SMS", "VOICE"], alreadyVerified?: boolean, replaced?: boolean, newPhoneNumber?: string}  Code requested, or the number was already verified, or a never-live number was replaced.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    The number cannot be verified for WhatsApp right now. `code` says why:
429    Meta paused verification for this number. `retryAt` says when it lifts.
503    The number is not ready for verification yet, retry shortly.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · OAuth Server](62-oauth-server.md)

Next · [Version 1 · Posts](64-posts.md)
