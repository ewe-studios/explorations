# Version 1 · WhatsApp Phone Numbers

The WhatsApp Phone Numbers group contains 17 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["WhatsApp Phone Numbers operation"]
```


```mermaid
flowchart TD
    N0_0["getWhatsAppNumberInfo"] --> N0_1["Success 200"]
    N1_0["Other responses for getWhatsAppNumberInfo"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getWhatsAppNumberInfo

```text
GET /v1/whatsapp/number-info
Security  bearerAuth
Get number status
Live snapshot of a connected number straight from Meta.
Source  zernio-python/openapi.yaml:94253
query accountId  string
200  application/json {phone?: {display_phone_number?: string, verified_name?: string, name_status?: string, quality_rating?: string, messaging_limit_tier?: string, throughput?: {level?: string}, status?: string, is_official_business_account?: boolean, platform_type?: string, health_status?: object}, waba?: {name?: string, business_verification_status?: string, timezone_id?: string, currency?: ['string', 'null'], health_status?: object}}  Number + WABA status
400    Phone number ID not found on account
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppPricingAnalytics

```text
GET /v1/whatsapp/pricing-analytics
Security  bearerAuth
Get pricing analytics
Message volume and approximate cost for one connected WhatsApp number. Read live from Meta's `pricing_analytics` on the WhatsApp Business Account and scoped to that account's phone number.
Source  zernio-python/openapi.yaml:94326
query accountId  string
query start  string format="date-time"
query end  string format="date-time"
query granularity  string enum=["HALF_HOUR", "DAILY", "MONTHLY"]
query dimensions?  string
query metricTypes?  string
query pricingTypes?  string
query pricingCategories?  string
query countryCodes?  string
200  application/json {accountId: string, phoneNumber: string, granularity: string enum=["HALF_HOUR", "DAILY", "MONTHLY"], start: string format="date-time", end: string format="date-time", currency: ['string', 'null'], dataPoints: array of {start: string format="date-time", end: string format="date-time", phoneNumber: ['string', 'null'], country: ['string', 'null'], tier: ['string', 'null'], pricingType: ['string', 'null'], pricingCategory: ['string', 'null'], volume: ['integer', 'null'], cost: ['number', 'null']}}  Pricing data points for the range
400    Invalid query, or Meta refused it. Retrying the same query fails the same way.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppPhoneNumbers

```text
GET /v1/whatsapp/phone-numbers
Security  bearerAuth
Deprecated  true
List phone numbers
Deprecated alias of `/v1/phone-numbers`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:95567
query status?  string enum=["provisioning", "verifying", "pending_payment", "pending_regulatory", "regulatory_declined", "active", "suspended", "releasing", "released"]
query profileId?  string
200  application/json {numbers?: array of OwnedPhoneNumber, connected?: array of {accountId?: string, phoneNumber?: ['string', 'null'], displayName?: ['string', 'null'], profileId?: ['string', 'null'], connectedAt?: ['string', 'null'] format="date-time", callingEnabled?: boolean}, imessage?: array of ImessageSenderLifecycle, sandbox?: {phoneNumber?: string, accountId?: ['string', 'null'], template?: {name?: string, language?: string}, isSandbox?: boolean}}  Phone numbers retrieved successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## purchaseWhatsAppPhoneNumber

```text
POST /v1/whatsapp/phone-numbers/purchase
Security  bearerAuth
Deprecated  true
Purchase phone number
Deprecated alias of `/v1/phone-numbers/purchase`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:95665
body  application/json {profileId: string, country?: string default="US", phoneNumber?: string, purchaseIntentId?: string maxLength=100, allowMultiple?: boolean default=false}
200  application/json oneOf({message?: string, checkoutUrl?: string format="uri"}, {message?: string, phoneNumber?: {id?: string, phoneNumber?: string, status?: string, country?: string, provisionedAt?: string format="date-time", metaPreverifiedId?: string, metaVerificationStatus?: string}}, {status?: string enum=["already_purchased"], numberId?: string, phoneNumber?: string})  Either a checkout URL (first number) or the provisioned phone number (subsequent numbers).
400    Plan limit reached, profileId required, or country not available
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
403    A paid plan is required.
409    Conflict: duplicate-purchase protection, or no deliverable inventory for the request. Codes:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    The carrier could not take the order just now (code CARRIER_UNAVAILABLE); the number is not taken, retry the same request in a minute.
202  application/json {status?: string enum=["kyc_required"], country?: string, numberType?: string, purchaseIntentId?: string, kycUrl?: string}  Country requires end-user KYC before the number can be ordered.
402    No card on file (usage-based account): code PAYMENT_REQUIRED, add a card, then retry. Balance billing: code insufficient_balance (balance at $0, or below the numbers' first month while auto top-up cannot refill it) or usage_limit_reached; add funds at `funding_url` (`required_cents` is what the balance must hold), then retry.
422    International numbers require usage-based billing (legacy Stripe users are US-only). Response body code: USAGE_BILLING_REQUIRED.
```

## listWhatsAppNumberCountries

```text
GET /v1/whatsapp/phone-numbers/countries
Security  bearerAuth
Deprecated  true
List offerable number countries
Deprecated alias of `/v1/phone-numbers/countries`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:95827
200  application/json {countries?: array of {code?: string, tier?: integer enum=[1, 2, 3, 4], monthlyCents?: integer, needsKyc?: boolean, outboundCallingAvailable?: boolean}}  Offerable countries, cheapest first.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
```

## searchAvailableWhatsAppNumbers

```text
GET /v1/whatsapp/phone-numbers/available
Security  bearerAuth
Deprecated  true
Search available numbers
Deprecated alias of `/v1/phone-numbers/available`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:95865
query country?  string default="US"
query numberType?  string enum=["local", "mobile", "national", "toll_free"]
query areaCode?  string
query type?  string
query prefix?  string
query locality?  string
query contains?  string
query limit?  integer default=20 maximum=100
200  application/json {country?: string, numberType?: string, numbers?: array of {phoneNumber?: string, locality?: string, bestEffort?: boolean}}  Available numbers.
400    Country not offerable, numberType outside the four offered, or a query parameter this endpoint does not know (the message lists the accepted ones; nothing is silently ignored).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## checkWhatsAppNumberAvailability

```text
GET /v1/whatsapp/phone-numbers/availability
Security  bearerAuth
Deprecated  true
Check country availability
Deprecated alias of `/v1/phone-numbers/availability`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:95915
query country  string
query numberType?  string enum=["local", "mobile", "national", "toll_free"]
query sms?  boolean
200  application/json {country?: string, numberType?: string, available?: boolean, preOrderable?: boolean, addressConstraint?: string enum=["geo", "country", "none"], areas?: array of string, areaOptions?: array of {ndc?: string, name?: string, count?: integer}, soldOutAreas?: array of {ndc?: string, name?: string, preOrderable?: boolean}, areaAvailability?: {inStock?: array of {ndc?: string, name?: string, count?: integer, ndcs?: array of string, aliases?: array of string}, preOrder?: array of {ndc?: string, name?: string, ndcs?: array of string, aliases?: array of string}, outOfStock?: array of {ndc?: string, name?: string, listed?: integer, ndcs?: array of string, aliases?: array of string}}}  Availability + address constraint.
400    Country not offerable, or the inventory provider rejected the lookup (its 4xx status is forwarded as-is).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    The inventory provider was unreachable or returned an unclassified error.
```

## getWhatsAppNumberKycForm

```text
GET /v1/whatsapp/phone-numbers/kyc
Security  bearerAuth
Deprecated  true
Get KYC form spec
Deprecated alias of `/v1/phone-numbers/kyc`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:97190
query country  string
query profileId?  string
200  application/json {country?: string, numberType?: string, fields?: array of {requirementId?: string, label?: string, kind?: string enum=["text", "date", "address", "file", "action"], description?: ['string', 'null'], example?: ['string', 'null'], localTo?: ['string', 'null'], audience?: ['string', 'null'] enum=["business", "individual", null]}, reusable?: {available?: boolean, fromPhoneNumber?: string, details?: array of {label?: string, value?: string}, options?: array of {id?: string, fromPhoneNumber?: string, instant?: boolean, details?: array of {label?: string, value?: string, documentId?: string}}}, pendingReview?: boolean}  The KYC form spec.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    API key does not have access to this profile.
404    Profile not found or access denied.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## submitWhatsAppNumberKyc

```text
POST /v1/whatsapp/phone-numbers/kyc
Security  bearerAuth
Deprecated  true
Submit KYC
Deprecated alias of `/v1/phone-numbers/kyc`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:97275
body  application/json {profileId: string, country: string, submissionId?: string, quantity?: integer default=1 minimum=1 maximum=5, reuse?: boolean, reuseOptionId?: string, reuseFrom?: string, areaCode?: string, purchaseIntentId?: string maxLength=100, phoneNumber?: string, preOrder?: boolean, endUserFirstName?: string, endUserLastName?: string, values?: object, documents?: array of oneOf({requirementId: string, filename: string, base64: string}, {requirementId: string, documentId: string}), address?: {requirementId?: string, country_code?: string, business_name?: string, first_name?: string, last_name?: string, street_address?: string, extended_address?: string, locality?: string, administrative_area?: string, postal_code?: string}}
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
200  application/json {status?: string enum=["kyc_submitted", "kyc_reused", "kyc_already_submitted"], preOrder?: boolean, phoneNumber?: {id?: string, status?: string, country?: string}, numbers?: array of {id?: string, status?: string, phoneNumber?: string, country?: string}}  KYC submitted (or already submitted); number pending review.
400    Validation error (e.g. address not in-country, file too large), or a country and type that needs no KYC (code invalid_field_value; buy it with POST /v1/phone-numbers/purchase).
409    A conflict on the KYC order. The `code` says why:
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## uploadWhatsAppNumberKycDocument

```text
POST /v1/whatsapp/phone-numbers/kyc/upload-document
Security  bearerAuth
Deprecated  true
Upload a KYC document
Deprecated alias of `/v1/phone-numbers/kyc/upload-document`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:97393
header X-Filename  string
body  application/octet-stream string format="binary"
200  application/json {documentId?: string}  Document uploaded.
400    Missing X-Filename, empty body, or file too large (over 20MB).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## validateWhatsAppNumberKycAddress

```text
POST /v1/whatsapp/phone-numbers/kyc/validate-address
Security  bearerAuth
Deprecated  true
Pre-validate KYC address
Deprecated alias of `/v1/phone-numbers/kyc/validate-address`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:97437
body  application/json {country: string minLength=2 maxLength=2, street_address: string, extended_address?: string, locality: string, administrative_area?: string, postal_code: string}
200  application/json {ok?: boolean, skipped?: boolean}  Address is deliverable, or the pre-check was skipped (no region supplied).
400    The country isn't offered, or the address could not be verified. When the
provider returned usable corrections, `details.addressSuggestions` carries
them per field for a one-click "apply suggestion" card. (Flat error
envelope: `error` is the human message; `code`/`param`/`details` are
top-level siblings.)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWhatsAppNumberKycLink

```text
POST /v1/whatsapp/phone-numbers/kyc/share
Security  bearerAuth
Deprecated  true
Create a hosted KYC link
Deprecated alias of `/v1/phone-numbers/kyc/share`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:97514
body  application/json {profileId: string, country: string minLength=2 maxLength=2, areaCode?: string, purchaseIntentId?: string maxLength=100, language?: string enum=["en", "es", "pt-BR"], branding?: {companyName?: string maxLength=60, logoUrl?: string format="uri", brandColor?: string}, redirect_url?: string format="uri"}
200  application/json {url?: string, token?: string, expiresAt?: string format="date-time"}  Hosted KYC link created.
400    Country does not require KYC (not a regulated country), or `areaCode` has no stock for the chosen `numberType`.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  BalanceRequired  Balance billing only. The balance is at or below $0 and auto top-up could not lift it, so new pay-per-use is refused.
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## moveWhatsAppNumberToProfile

```text
PATCH /v1/whatsapp/phone-numbers/{id}/profile
Security  bearerAuth
Move a number to another profile
Move a provisioned number to a different profile.
Source  zernio-python/openapi.yaml:97587
path id  string
body  application/json {profileId: string}
200  application/json {message?: string, profileId?: string, movedPlatforms?: array of string}  Number moved, or already on that profile.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    No access to the source or destination profile, or the team has no inbox access.
404    Number not found, or the destination profile does not exist.
409    The number cannot move, for example because the same number is already connected on the destination profile.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppNumberRemediation

```text
GET /v1/whatsapp/phone-numbers/{id}/remediate
Security  bearerAuth
Deprecated  true
Get declined requirements
Deprecated alias of `/v1/phone-numbers/{id}/remediate`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:97648
path id  string
200  application/json {country?: string, numberType?: string, declineReason?: ['string', 'null'], fields?: array of object}  The declined requirements to fix.
400    Number is not awaiting remediation
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## remediateWhatsAppNumber

```text
POST /v1/whatsapp/phone-numbers/{id}/remediate
Security  bearerAuth
Deprecated  true
Resubmit a declined number
Deprecated alias of `/v1/phone-numbers/{id}/remediate`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:97685
path id  string
body  application/json {values?: object, documents?: array of oneOf({requirementId: string, filename: string, base64: string}, {requirementId: string, documentId: string}), address?: object}
200  application/json {status?: string, phoneNumber?: {id?: string, status?: string}}  Re-submitted for approval.
400    Number is not awaiting remediation / nothing to remediate
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404    Number not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getWhatsAppPhoneNumber

```text
GET /v1/whatsapp/phone-numbers/{phoneNumberId}
Security  bearerAuth
Deprecated  true
Get phone number
Deprecated alias of `/v1/phone-numbers/{id}`; same contract. New integrations should use that path.
Source  zernio-python/openapi.yaml:98735
path phoneNumberId  string
200  application/json {phoneNumber?: {id?: string, phoneNumber?: string, label?: ['string', 'null'] maxLength=64, status?: string enum=["pending_payment", "pending_regulatory", "regulatory_declined", "provisioning", "verifying", "active", "suspended", "releasing", "released"], country?: string, metaPreverifiedId?: string, metaVerificationStatus?: string, onfidoVerificationUrl?: ['string', 'null'], endUserFirstName?: ['string', 'null'], endUserLastName?: ['string', 'null'], regulatoryDeclineReason?: ['string', 'null'], provisionedAt?: string format="date-time", sipTrunkId?: ['string', 'null']}}  Phone number retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key is scoped to profiles that do not include this number.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## releaseWhatsAppPhoneNumber

```text
DELETE /v1/whatsapp/phone-numbers/{phoneNumberId}
Security  bearerAuth
Deprecated  true
Release phone number
Deprecated alias of `/v1/phone-numbers/{id}`; same contract. New
integrations should use that path.
Source  zernio-python/openapi.yaml:98791
path phoneNumberId  string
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

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · WhatsApp Flows](88-whatsapp-flows.md)

Next · [Version 1 · WhatsApp Sandbox](90-whatsapp-sandbox.md)
