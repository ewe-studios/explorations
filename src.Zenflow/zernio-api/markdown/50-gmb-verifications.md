# Version 1 · GMB Verifications

The GMB Verifications group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Verifications operation"]
```


```mermaid
flowchart TD
    N0_0["getGoogleBusinessVerifications"] --> N0_1["Success 200"]
    N1_0["Other responses for getGoogleBusinessVerifications"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getGoogleBusinessVerifications

```text
GET /v1/accounts/{accountId}/gmb-verifications
Security  bearerAuth
Get verification state
Returns the location's Voice of Merchant state plus its verification history. `voiceOfMerchantState.hasVoiceOfMerchant` tells you whether the listing is verified and published; when it is false, `verify` reports whether a verification is already pending. Each entry in `verifications` has a `state` of PENDING, COMPLETED, or FAILED.
Source  zernio-python/openapi.yaml:63221
path accountId  string
query locationId?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, voiceOfMerchantState?: {hasVoiceOfMerchant?: boolean, hasBusinessAuthority?: boolean, verify?: {hasPendingVerification?: boolean}}, verifications?: array of {name?: string, method?: string enum=["ADDRESS", "EMAIL", "PHONE_CALL", "SMS", "AUTO", "VETTED_PARTNER"], state?: string enum=["PENDING", "COMPLETED", "FAILED"], createTime?: string format="date-time"}}  Verification state fetched successfully
400    Not a Google Business Profile account or missing location
401    Unauthorized or token invalid
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## startGoogleBusinessVerification

```text
POST /v1/accounts/{accountId}/gmb-verifications
Security  bearerAuth
Start a verification
Starts a verification for the location. This is a mutating action: depending on `method`, Google mails a postcard, places a call, or sends an SMS/email to the business. Submit the resulting code with POST /gmb-verifications/{verificationId}/complete. Use POST /gmb-verifications/options first to discover which methods are eligible.
Source  zernio-python/openapi.yaml:63306
path accountId  string
query locationId?  string
body  application/json {method: string enum=["ADDRESS", "EMAIL", "PHONE_CALL", "SMS", "AUTO", "VETTED_PARTNER"], languageCode?: string, phoneNumber?: string, emailAddress?: string, mailerContact?: anyOf(string, object), context?: object}
200  application/json {success?: boolean, accountId?: string, locationId?: string, verification?: {name?: string, method?: string enum=["ADDRESS", "EMAIL", "PHONE_CALL", "SMS", "AUTO", "VETTED_PARTNER"], state?: string enum=["PENDING", "COMPLETED", "FAILED"], createTime?: string format="date-time"}}  Verification started
400    Invalid request (e.g. wrong field for the chosen method, or Google rejected it)
401    Unauthorized or token invalid
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## fetchGoogleBusinessVerificationOptions

```text
POST /v1/accounts/{accountId}/gmb-verifications/options
Security  bearerAuth
Fetch verification options
Reports the verification methods Google currently offers for the location. Non-mutating (nothing is sent to the business). `languageCode` is required; service-area ("CUSTOMER_LOCATION_ONLY") businesses also require `context.address`, otherwise Google returns 400.
Source  zernio-python/openapi.yaml:63383
path accountId  string
query locationId?  string minLength=1
body  application/json {languageCode: string, context?: object}
200  application/json {success?: boolean, accountId?: string, locationId?: string, options?: array of {verificationMethod?: string enum=["ADDRESS", "EMAIL", "PHONE_CALL", "SMS", "AUTO", "VETTED_PARTNER"], phoneNumber?: string}}  Verification options fetched
400    Invalid request (e.g. missing service business context, or missing languageCode)
401    Unauthorized or token invalid
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## completeGoogleBusinessVerification

```text
POST /v1/accounts/{accountId}/gmb-verifications/{verificationId}/complete
Security  bearerAuth
Complete a verification
Completes a PENDING verification by submitting the PIN/code Google sent the business (postcard code, SMS PIN, etc.). On success the verification moves to COMPLETED.
Source  zernio-python/openapi.yaml:63453
path accountId  string
path verificationId  string
query locationId?  string minLength=1
body  application/json {pin: string}
200  application/json {success?: boolean, accountId?: string, locationId?: string, verification?: {name?: string, method?: string enum=["ADDRESS", "EMAIL", "PHONE_CALL", "SMS", "AUTO", "VETTED_PARTNER"], state?: string enum=["PENDING", "COMPLETED", "FAILED"], createTime?: string format="date-time"}}  Verification completed
400    Invalid request (e.g. wrong PIN or verification not pending)
401    Unauthorized or token invalid
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Services](49-gmb-services.md)

Next · [Version 1 · Inbox Analytics](51-inbox-analytics.md)
