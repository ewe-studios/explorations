# Version 1 · GMB Media

The GMB Media group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Media operation"]
```


```mermaid
flowchart TD
    N0_0["listGoogleBusinessMedia"] --> N0_1["Success 200"]
    N1_0["Other responses for listGoogleBusinessMedia"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listGoogleBusinessMedia

```text
GET /v1/accounts/{accountId}/gmb-media
Security  bearerAuth
List media
Lists media items (photos) for a Google Business Profile location.
Returns photo URLs, descriptions, categories, and metadata.
Source  zernio-python/openapi.yaml:64287
path accountId  string
query locationId?  string
query pageSize?  integer default=100 minimum=1 maximum=100
query pageToken?  string
200  application/json {success?: boolean, accountId?: string, locationId?: string, mediaItems?: array of {name?: string, mediaFormat?: string enum=["PHOTO", "VIDEO"], sourceUrl?: string, googleUrl?: string, thumbnailUrl?: string, description?: string, createTime?: string format="date-time", locationAssociation?: {category?: string}}, nextPageToken?: string, totalMediaItemsCount?: integer}  Media items fetched successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createGoogleBusinessMedia

```text
POST /v1/accounts/{accountId}/gmb-media
Security  bearerAuth
Upload photo
Creates a media item (photo) for a location from a publicly accessible URL.
Source  zernio-python/openapi.yaml:64358
path accountId  string
query locationId?  string
body  application/json {sourceUrl: string format="uri", mediaFormat?: string enum=["PHOTO", "VIDEO"] default="PHOTO", description?: string minLength=1, category?: string enum=["CATEGORY_UNSPECIFIED", "COVER", "PROFILE", "LOGO", "EXTERIOR", "INTERIOR", "PRODUCT", "FOOD_AND_DRINK", "MENU", "COMMON_AREA", "ROOMS", "TEAMS", "AT_WORK", "ADDITIONAL"]}
200  application/json {success?: boolean, name?: string, mediaFormat?: string, googleUrl?: string}  Media created successfully
400    Invalid request or unsupported media format
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteGoogleBusinessMedia

```text
DELETE /v1/accounts/{accountId}/gmb-media
Security  bearerAuth
Delete photo
Deletes a photo or media item from a Google Business Profile location.
Source  zernio-python/openapi.yaml:64424
path accountId  string
query locationId?  string
query mediaId  string
200  application/json {success?: boolean, deleted?: boolean, mediaId?: string}  Media deleted successfully
400    Invalid request
401    Unauthorized
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Location Details](45-gmb-location-details.md)

Next · [Version 1 · GMB Place Actions](47-gmb-place-actions.md)
