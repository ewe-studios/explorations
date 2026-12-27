# Version 1 · GMB Place Actions

The GMB Place Actions group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Place Actions operation"]
```


```mermaid
flowchart TD
    N0_0["listGoogleBusinessPlaceActions"] --> N0_1["Success 200"]
    N1_0["Other responses for listGoogleBusinessPlaceActions"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listGoogleBusinessPlaceActions

```text
GET /v1/accounts/{accountId}/gmb-place-actions
Security  bearerAuth
List action links
Lists place action links for a Google Business Profile location.
Source  zernio-python/openapi.yaml:64869
path accountId  string
query locationId?  string
query pageSize?  integer default=100 minimum=1 maximum=100
query pageToken?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, placeActionLinks?: array of {name?: string, uri?: string, placeActionType?: string, createTime?: string format="date-time", updateTime?: string format="date-time"}, nextPageToken?: string}  Place actions fetched successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createGoogleBusinessPlaceAction

```text
POST /v1/accounts/{accountId}/gmb-place-actions
Security  bearerAuth
Create action link
Creates a place action link for a location.
Source  zernio-python/openapi.yaml:64941
path accountId  string
query locationId?  string
body  application/json {uri: string format="uri", placeActionType: string enum=["APPOINTMENT", "ONLINE_APPOINTMENT", "DINING_RESERVATION", "FOOD_ORDERING", "FOOD_DELIVERY", "FOOD_TAKEOUT", "SHOP_ONLINE"]}
200  application/json {success?: boolean, name?: string, uri?: string, placeActionType?: string}  Place action created successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteGoogleBusinessPlaceAction

```text
DELETE /v1/accounts/{accountId}/gmb-place-actions
Security  bearerAuth
Delete action link
Deletes a place action link (e.g. booking or ordering URL) from a Google Business Profile location.
Source  zernio-python/openapi.yaml:65004
path accountId  string
query locationId?  string
query name  string
200  application/json {success?: boolean, deleted?: boolean, name?: string}  Place action deleted successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateGoogleBusinessPlaceAction

```text
PATCH /v1/accounts/{accountId}/gmb-place-actions
Security  bearerAuth
Update action link
Updates a place action link (change URL or action type).
Only the fields included in the request body will be updated.
Source  zernio-python/openapi.yaml:65052
path accountId  string
query locationId?  string
body  application/json {name: string, uri?: string format="uri", placeActionType?: string enum=["APPOINTMENT", "ONLINE_APPOINTMENT", "DINING_RESERVATION", "FOOD_ORDERING", "FOOD_DELIVERY", "FOOD_TAKEOUT", "SHOP_ONLINE"]}
200  application/json {success?: boolean, name?: string, uri?: string, placeActionType?: string}  Place action updated successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Media](46-gmb-media.md)

Next · [Version 1 · GMB Reviews](48-gmb-reviews.md)
