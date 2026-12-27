# Version 1 · GMB Food Menus

The GMB Food Menus group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Food Menus operation"]
```


```mermaid
flowchart TD
    N0_0["getGoogleBusinessFoodMenus"] --> N0_1["Success 200"]
    N1_0["Other responses for getGoogleBusinessFoodMenus"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getGoogleBusinessFoodMenus

```text
GET /v1/accounts/{accountId}/gmb-food-menus
Security  bearerAuth
Get food menus
Returns food menus for a Google Business Profile location including sections, items, pricing, and dietary info. Only for locations with food menu support.
Source  zernio-python/openapi.yaml:63526
path accountId  string
query locationId?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, name?: string, menus?: array of FoodMenu}  Food menus fetched successfully
400    Invalid request - not a Google Business Profile account or missing location
401    Missing or invalid API key (`missing_credentials` / `invalid_credentials`), or the Google Business Profile token is no longer valid (`invalid_credentials`): reconnect the account.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Permission denied for this location.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to fetch food menus
```

## updateGoogleBusinessFoodMenus

```text
PUT /v1/accounts/{accountId}/gmb-food-menus
Security  bearerAuth
Update food menus
Updates food menus for a Google Business Profile location. Send the full menus array. Use updateMask for partial updates.
Source  zernio-python/openapi.yaml:63617
path accountId  string
query locationId?  string
body  application/json {menus: array of FoodMenu, updateMask?: string}
200  application/json {success?: boolean, accountId?: string, locationId?: string, name?: string, menus?: array of FoodMenu}  Food menus updated successfully
400    Invalid request
401    Unauthorized or token expired
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Permission denied for this location.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Failed to update food menus
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Attributes](43-gmb-attributes.md)

Next · [Version 1 · GMB Location Details](45-gmb-location-details.md)
