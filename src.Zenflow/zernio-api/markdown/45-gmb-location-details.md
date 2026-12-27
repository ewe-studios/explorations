# Version 1 · GMB Location Details

The GMB Location Details group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["GMB Location Details operation"]
```


```mermaid
flowchart TD
    N0_0["getGoogleBusinessLocationDetails"] --> N0_1["Success 200"]
    N1_0["Other responses for getGoogleBusinessLocationDetails"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getGoogleBusinessLocationDetails

```text
GET /v1/accounts/{accountId}/gmb-location-details
Security  bearerAuth
Get location details
Returns detailed Google Business Profile location info (hours, description, phone, website, categories, services). Use readMask to request specific fields.
Source  zernio-python/openapi.yaml:63717
path accountId  string
query locationId?  string
query readMask?  string
200  application/json {success: boolean, accountId: string, locationId: string, location: {name?: ['string', 'null'], placeId?: ['string', 'null'], reviewUrl?: ['string', 'null'], mapsUri?: ['string', 'null'], isVerified?: boolean}, title?: string, regularHours?: {periods?: array of {openDay?: string enum=["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"], openTime?: string, closeDay?: string, closeTime?: string}}, specialHours?: {specialHourPeriods?: array of {startDate?: {year?: integer, month?: integer, day?: integer}, endDate?: {year?: integer, month?: integer, day?: integer}, openTime?: string, closeTime?: string, closed?: boolean}}, profile?: {description?: string}, websiteUri?: string, phoneNumbers?: {primaryPhone?: string, additionalPhones?: array of string}, categories?: {primaryCategory?: {name?: string, displayName?: string, serviceTypes?: array of {serviceTypeId?: string, displayName?: string}, moreHoursTypes?: array of {hoursTypeId?: string, displayName?: string, localizedDisplayName?: string}}, additionalCategories?: array of {name?: string, displayName?: string, serviceTypes?: array of {serviceTypeId?: string, displayName?: string}, moreHoursTypes?: array of {hoursTypeId?: string, displayName?: string, localizedDisplayName?: string}}}, serviceItems?: array of {structuredServiceItem?: {serviceTypeId?: string, description?: string}, freeFormServiceItem?: {category?: string, label?: {displayName?: string, description?: string, languageCode?: string}}, price?: {currencyCode?: string, units?: string, nanos?: integer}}, name?: string, latlng?: {latitude?: number, longitude?: number}, storefrontAddress?: {regionCode?: string, languageCode?: string, postalCode?: string, sortingCode?: string, administrativeArea?: string, locality?: string, sublocality?: string, addressLines?: array of string, recipients?: array of string, organization?: string, revision?: integer}, serviceArea?: {businessType?: string enum=["BUSINESS_TYPE_UNSPECIFIED", "CUSTOMER_LOCATION_ONLY", "CUSTOMER_AND_BUSINESS_LOCATION"], regionCode?: string, places?: {placeInfos?: array of {placeId?: string, placeName?: string}}}, openInfo?: {status?: string enum=["OPEN_FOR_BUSINESS_UNSPECIFIED", "OPEN", "CLOSED_PERMANENTLY", "CLOSED_TEMPORARILY"], canReopen?: boolean, openingDate?: {year?: integer, month?: integer, day?: integer}}, metadata?: {placeId?: string, mapsUri?: string, newReviewUri?: string, hasVoiceOfMerchant?: boolean, hasGoogleUpdated?: boolean, hasPendingEdits?: boolean, canDelete?: boolean, canModifyServiceList?: boolean, canHaveFoodMenus?: boolean, canOperateHealthData?: boolean, canOperateLodgingData?: boolean, isParticularlyPersonalPlace?: boolean, duplicateLocation?: string}, moreHours?: array of {hoursTypeId?: string, periods?: array of {openDay?: string, openTime?: {hours?: integer, minutes?: integer}, closeDay?: string, closeTime?: {hours?: integer, minutes?: integer}}}, storeCode?: string, languageCode?: string, labels?: array of string, relationshipData?: {parentLocation?: {placeId?: string, relationType?: string}, childrenLocations?: array of {placeId?: string, relationType?: string}, parentChain?: string}, adWordsLocationExtensions?: {adPhone?: string}}  Location details fetched successfully
400    Invalid request. Most commonly raised when the readMask query
includes a value that is not a valid Google Business Information
field (e.g. `location`, which is a response-only derived field).
401    Unauthorized or token expired
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateGoogleBusinessLocationDetails

```text
PUT /v1/accounts/{accountId}/gmb-location-details
Security  bearerAuth
Update location details
Updates Google Business Profile location details. The updateMask field is required and specifies which fields to update.
This endpoint proxies Google's Business Information API locations.patch, so any valid updateMask field is supported.
Common fields: regularHours, specialHours, profile.description, websiteUri, phoneNumbers, categories, serviceItems.
Source  zernio-python/openapi.yaml:64010
path accountId  string
query locationId?  string
body  application/json {updateMask: string, regularHours?: {periods?: array of {openDay?: string, openTime?: string, closeDay?: string, closeTime?: string}}, specialHours?: {specialHourPeriods?: array of {startDate?: {year?: integer, month?: integer, day?: integer}, endDate?: {year?: integer, month?: integer, day?: integer}, openTime?: string, closeTime?: string, closed?: boolean}}, profile?: {description?: string}, websiteUri?: string, phoneNumbers?: {primaryPhone?: string, additionalPhones?: array of string}, categories?: {primaryCategory?: {name?: string}, additionalCategories?: array of {name?: string}}, serviceItems?: array of {structuredServiceItem?: {serviceTypeId?: string, description?: string}, freeFormServiceItem?: {category?: string, label?: {displayName?: string, languageCode?: string}}, price?: {currencyCode?: string, units?: string, nanos?: integer}}, title?: string, storeCode?: string, labels?: array of string, storefrontAddress?: {regionCode?: string, languageCode?: string, postalCode?: string, administrativeArea?: string, locality?: string, addressLines?: array of string}, serviceArea?: {businessType?: string enum=["CUSTOMER_LOCATION_ONLY", "CUSTOMER_AND_BUSINESS_LOCATION"], places?: {placeInfos?: array of {placeName?: string, placeId?: string}}, regionCode?: string}, openInfo?: {status?: string enum=["OPEN", "CLOSED_PERMANENTLY", "CLOSED_TEMPORARILY"], openingDate?: {year?: integer, month?: integer, day?: integer}}, moreHours?: array of {hoursTypeId?: string, periods?: array of {openDay?: string, openTime?: string, closeDay?: string, closeTime?: string}}, latlng?: {latitude?: number, longitude?: number}, adWordsLocationExtensions?: {adPhone?: string}}
200  application/json {success?: boolean, accountId?: string, locationId?: string}  Location updated successfully
400    Invalid request or missing updateMask
401    Unauthorized or token expired
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Food Menus](44-gmb-food-menus.md)

Next · [Version 1 · GMB Media](46-gmb-media.md)
