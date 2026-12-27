# Version 1 · GMB Services

The GMB Services group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Services operation"]
```


```mermaid
flowchart TD
    N0_0["getGoogleBusinessServices"] --> N0_1["Success 200"]
    N1_0["Other responses for getGoogleBusinessServices"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getGoogleBusinessServices

```text
GET /v1/accounts/{accountId}/gmb-services
Security  bearerAuth
Get services
Gets the services offered by a Google Business Profile location.
Returns an array of service items (structured or free-form with optional price).
Source  zernio-python/openapi.yaml:65122
path accountId  string
query locationId?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, services?: array of {structuredServiceItem?: {serviceTypeId?: string, description?: string}, freeFormServiceItem?: {category?: string, label?: {displayName?: string, description?: string}}, price?: {currencyCode?: string, units?: string, nanos?: integer}}}  Services fetched successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateGoogleBusinessServices

```text
PUT /v1/accounts/{accountId}/gmb-services
Security  bearerAuth
Replace services
Replaces the entire service list for a location.
Google's API requires full replacement; individual item updates are not supported.
Each service can be structured (using a predefined serviceTypeId) or free-form (custom label).
Source  zernio-python/openapi.yaml:65192
path accountId  string
query locationId?  string
body  application/json {serviceItems: array of {structuredServiceItem?: {serviceTypeId: string minLength=1, description?: string}, freeFormServiceItem?: {category: string minLength=1, label: {displayName: string minLength=1, description?: string, languageCode?: string}}, price?: {currencyCode?: string minLength=1, units?: string minLength=1, nanos?: integer}}}
200  application/json {success?: boolean, services?: array of object}  Services updated successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Reviews](48-gmb-reviews.md)

Next · [Version 1 · GMB Verifications](50-gmb-verifications.md)
