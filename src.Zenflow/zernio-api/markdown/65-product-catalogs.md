# Version 1 · Product Catalogs

The Product Catalogs group contains 19 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Product Catalogs operation"]
```


```mermaid
flowchart TD
    N0_0["listAdCatalogs"] --> N0_1["Success 200"]
    N1_0["Other responses for listAdCatalogs"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listAdCatalogs

```text
GET /v1/ads/catalogs
Security  bearerAuth
List Meta product catalogs
Lists the Meta product catalogs a business portfolio owns or has been shared, for catalog and shopping ads.
Source  zernio-python/openapi.yaml:129335
query accountId  string
query catalogAccountId?  string
query adAccountId?  string
query businessId?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {businessId?: string, catalogs?: array of MetaProductCatalog}  Catalogs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdCatalog

```text
POST /v1/ads/catalogs
Security  bearerAuth
Create a Meta product catalog
Creates a Meta product catalog that can power catalog ads, Instagram and Facebook Shops, and a WhatsApp Business catalog.
Source  zernio-python/openapi.yaml:129387
body  application/json {accountId: string, catalogAccountId?: string, adAccountId?: string, businessId?: string, name: string maxLength=100, vertical?: string enum=["commerce", "adoptable_pets", "apps_and_software", "articles_and_publications", "destinations", "flights", "generic", "home_listings", "hotels", "local_service_businesses", "media_titles", "offer_items", "offline_commerce", "services", "transactable_items", "vehicles", "local_service_business"] default="commerce"}
201  application/json {catalog?: MetaProductCatalog}  Catalog created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdCatalog

```text
GET /v1/ads/catalogs/{catalogId}
Security  bearerAuth
Get a product catalog
Shows one Meta product catalog and its details.
Source  zernio-python/openapi.yaml:129435
path catalogId  string
query accountId  string
query catalogAccountId?  string
200  application/json {catalog?: MetaProductCatalog}  Catalog
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAdCatalog

```text
DELETE /v1/ads/catalogs/{catalogId}
Security  bearerAuth
Delete a product catalog
Deletes a Meta product catalog and all its products, removing it from any ads or WhatsApp numbers that use it.
Source  zernio-python/openapi.yaml:129465
path catalogId  string
query accountId  string
query catalogAccountId?  string
200  application/json {success?: boolean, catalogId?: string}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdCatalogProducts

```text
GET /v1/ads/catalogs/{catalogId}/products
Security  bearerAuth
List a catalog's products
Lists the products in a Meta catalog, or looks one up by your own SKU.
Source  zernio-python/openapi.yaml:129496
path catalogId  string
query accountId  string
query catalogAccountId?  string
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
query retailerId?  string
200  application/json {products?: array of MetaCatalogProduct, nextCursor?: ['string', 'null']}  Products
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdCatalogProduct

```text
POST /v1/ads/catalogs/{catalogId}/products
Security  bearerAuth
Add a product to a catalog
Adds a single product to a Meta catalog, keyed by your own SKU for later lookups and updates.
Source  zernio-python/openapi.yaml:129534
path catalogId  string
body  application/json {accountId: string, catalogAccountId?: string, product: allOf(MetaCatalogProductInput, object)}
201  application/json {product?: MetaCatalogProduct}  Product created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## batchAdCatalogProducts

```text
POST /v1/ads/catalogs/{catalogId}/products/batch
Security  bearerAuth
Create, update or delete products in bulk
Creates, updates or deletes up to 5,000 catalog products in one request, processed in the background by Meta.
Source  zernio-python/openapi.yaml:129580
path catalogId  string
body  application/json {accountId: string, catalogAccountId?: string, requests: array of {method: string enum=["CREATE", "UPDATE", "DELETE"], product: allOf(MetaCatalogProductInput, object)} minItems=1 maxItems=5000}
202  application/json {handles?: array of string, statusUrl?: string}  Accepted by Meta
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdCatalogBatch

```text
GET /v1/ads/catalogs/{catalogId}/batches/{handle}
Security  bearerAuth
Get a bulk request's status
Shows whether a bulk catalog product request has finished, with any per-product errors.
Source  zernio-python/openapi.yaml:129636
path catalogId  string
path handle  string
query accountId  string
query catalogAccountId?  string
200  application/json {batch?: {handle?: string, status?: string, errorsTotalCount?: integer, errors?: array of {retailerId?: ['string', 'null'], message?: string}}}  Batch status
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getAdCatalogProduct

```text
GET /v1/ads/catalogs/{catalogId}/products/{productId}
Security  bearerAuth
Get a product
Shows one product from a Meta catalog.
Source  zernio-python/openapi.yaml:129680
path catalogId  string
path productId  string
query accountId  string
query catalogAccountId?  string
200  application/json {product?: MetaCatalogProduct}  Product
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdCatalogProduct

```text
PUT /v1/ads/catalogs/{catalogId}/products/{productId}
Security  bearerAuth
Update a product
Changes some fields of a catalog product, such as its price or image, leaving the rest as they are.
Source  zernio-python/openapi.yaml:129711
path catalogId  string
path productId  string
body  application/json {accountId: string, catalogAccountId?: string, product: MetaCatalogProductInput}
200  application/json {product?: MetaCatalogProduct}  Product updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAdCatalogProduct

```text
DELETE /v1/ads/catalogs/{catalogId}/products/{productId}
Security  bearerAuth
Delete a product
Removes one product from a Meta catalog.
Source  zernio-python/openapi.yaml:129754
path catalogId  string
path productId  string
query accountId  string
query catalogAccountId?  string
200  application/json {success?: boolean, productId?: string}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdCatalogFeeds

```text
GET /v1/ads/catalogs/{catalogId}/feeds
Security  bearerAuth
List a catalog's product feeds
Lists the product feeds that keep a Meta catalog filled from your product files.
Source  zernio-python/openapi.yaml:129784
path catalogId  string
query accountId  string
query catalogAccountId?  string
200  application/json {feeds?: array of MetaProductFeed}  Feeds
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdCatalogFeed

```text
POST /v1/ads/catalogs/{catalogId}/feeds
Security  bearerAuth
Create a product feed
Creates a product feed that imports a CSV, TSV or XML product file into a Meta catalog, on a schedule or on demand.
Source  zernio-python/openapi.yaml:129816
path catalogId  string
body  application/json {accountId: string, catalogAccountId?: string, name: string maxLength=100, schedule?: {interval: string enum=["HOURLY", "DAILY", "WEEKLY"], url: string format="uri", hour?: integer minimum=0 maximum=23, dayOfWeek?: string enum=["SUNDAY", "MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY"]}}
201  application/json {feed?: MetaProductFeed}  Feed created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdCatalogFeedUploads

```text
GET /v1/ads/catalogs/{catalogId}/feeds/{feedId}/uploads
Security  bearerAuth
List a feed's uploads
Lists a product feed's past file imports so you can check how each one went.
Source  zernio-python/openapi.yaml:129867
path catalogId  string
path feedId  string
query accountId  string
query catalogAccountId?  string
200  application/json {uploads?: array of MetaFeedUpload}  Uploads, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdCatalogFeedUpload

```text
POST /v1/ads/catalogs/{catalogId}/feeds/{feedId}/uploads
Security  bearerAuth
Fetch a feed file now
Asks Meta to import a product file into a feed right away instead of waiting for its schedule.
Source  zernio-python/openapi.yaml:129900
path catalogId  string
path feedId  string
body  application/json {accountId: string, catalogAccountId?: string, url: string format="uri"}
202  application/json {upload?: {id?: string}}  Fetch started
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listAdCatalogProductSets

```text
GET /v1/ads/catalogs/{catalogId}/product-sets
Security  bearerAuth
List a catalog's product sets
Lists a Meta catalog's product sets, the groups of products a catalog ad promotes.
Source  zernio-python/openapi.yaml:129944
path catalogId  string
query accountId  string
query catalogAccountId?  string
200  application/json {productSets?: array of {id?: string, name?: string, productCount?: integer}}  Product sets
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createAdCatalogProductSet

```text
POST /v1/ads/catalogs/{catalogId}/product-sets
Security  bearerAuth
Create a product set
Creates a product set, a filtered group of catalog products (by SKU, brand and so on) to promote in catalog ads.
Source  zernio-python/openapi.yaml:129984
path catalogId  string
body  application/json {accountId: string, catalogAccountId?: string, name: string maxLength=100, filter: object}
201  application/json {productSet?: MetaProductSet}  Product set created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateAdCatalogProductSet

```text
PUT /v1/ads/catalogs/{catalogId}/product-sets/{productSetId}
Security  bearerAuth
Update a product set
Changes a product set's name or the filter that decides which products it includes.
Source  zernio-python/openapi.yaml:130028
path catalogId  string
path productSetId  string
body  application/json {accountId: string, catalogAccountId?: string, name?: string maxLength=100, filter?: object}
200  application/json {productSet?: MetaProductSet}  Product set updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteAdCatalogProductSet

```text
DELETE /v1/ads/catalogs/{catalogId}/product-sets/{productSetId}
Security  bearerAuth
Delete a product set
Deletes a product set from a Meta catalog.
Source  zernio-python/openapi.yaml:130070
path catalogId  string
path productSetId  string
query accountId  string
query catalogAccountId?  string
200  application/json {success?: boolean, productSetId?: string}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Posts](64-posts.md)

Next · [Version 1 · Products](66-products.md)
