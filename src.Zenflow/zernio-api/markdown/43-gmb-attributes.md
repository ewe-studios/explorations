# Version 1 · GMB Attributes

The GMB Attributes group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Attributes operation"]
```


```mermaid
flowchart TD
    N0_0["getGmbAttributeMetadata"] --> N0_1["Success 200"]
    N1_0["Other responses for getGmbAttributeMetadata"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getGmbAttributeMetadata

```text
GET /v1/accounts/{accountId}/gmb-attribute-metadata
Security  bearerAuth
Get attribute metadata
Returns metadata about which Google Business Profile attributes are available for
a location or business category. Use this endpoint to discover valid attribute names,
value types, and allowed enum values before reading or writing via gmb-attributes.
Source  zernio-python/openapi.yaml:64474
path accountId  string
query locationId?  string
query categoryName?  string
query regionCode?  string
query languageCode?  string
query pageSize?  integer minimum=1 maximum=200
query pageToken?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, attributeMetadata?: array of {parent?: string, valueType?: string, displayName?: string, groupDisplayName?: string, repeatable?: boolean, deprecated?: boolean, valueMetadata?: array of {value?: string, displayName?: string}}, nextPageToken?: string}  Attribute metadata fetched successfully
400    Invalid request (mixed modes, missing required params, wrong platform, or Google returned 4xx)
401    Access token is invalid or revoked. Reconnect the Google Business Profile account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getGoogleBusinessAttributes

```text
GET /v1/accounts/{accountId}/gmb-attributes
Security  bearerAuth
Get attributes
Returns Google Business Profile location attributes (amenities, services, accessibility, payment types). Available attributes vary by business category.
Source  zernio-python/openapi.yaml:64704
path accountId  string
query locationId?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, attributes?: array of {name?: string, valueType?: string, values?: array of any, repeatedEnumValue?: {setValues?: array of string, unsetValues?: array of string}}}  Attributes fetched successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateGoogleBusinessAttributes

```text
PUT /v1/accounts/{accountId}/gmb-attributes
Security  bearerAuth
Update attributes
Updates location attributes (amenities, services, etc.).
Source  zernio-python/openapi.yaml:64776
path accountId  string
query locationId?  string
body  application/json {attributes: array of {name: string minLength=1, valueType?: string enum=["ATTRIBUTE_VALUE_TYPE_UNSPECIFIED", "BOOL", "ENUM", "URL", "REPEATED_ENUM"], values?: array of any, repeatedEnumValue?: {setValues?: array of string, unsetValues?: array of string}, uriValues?: array of {uri: string format="uri"}}, attributeMask: string minLength=1}
200  application/json {success?: boolean, accountId?: string, locationId?: string, attributes?: array of object}  Attributes updated successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Files](42-files.md)

Next · [Version 1 · GMB Food Menus](44-gmb-food-menus.md)
