# Version 1 · Products

The Products group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Products operation"]
```


```mermaid
flowchart TD
    N0_0["listProducts"] --> N0_1["Success 200"]
    N1_0["Other responses for listProducts"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listProducts

```text
GET /v1/accounts/{accountId}/products
Security  bearerAuth
Deprecated  true
List products
Lists the products on the connected store in the platform's default order, each with its variants, options and images.
Source  zernio-python/openapi.yaml:141334
path accountId  string
query limit?  integer default=20 minimum=1 maximum=50
query cursor?  string
query status?  string enum=["active", "draft", "archived"]
query query?  string maxLength=500
200  application/json {platform?: string enum=["shopify"], products?: array of Product, nextCursor?: ['string', 'null']}  Products listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). The store lacks the product scopes or the token was revoked; reconnect the Shopify account.
404    Account not found or not accessible (code account_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by Shopify. Retry later.
```

## getProduct

```text
GET /v1/accounts/{accountId}/products/{productId}
Security  bearerAuth
Deprecated  true
Get a product
Fetches a single product with its variants, options and images.
`productId` is the platform's numeric product id from
`GET /v1/accounts/{accountId}/products`, not a Zernio id.
Source  zernio-python/openapi.yaml:141385
path accountId  string
path productId  string
200  application/json {platform?: string enum=["shopify"], product?: Product}  Product fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). The store lacks the product scopes or the token was revoked; reconnect the Shopify account.
404    Account not found or not accessible (code account_not_found), or product not found (code product_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by Shopify. Retry later.
```

## updateProduct

```text
PATCH /v1/accounts/{accountId}/products/{productId}
Security  bearerAuth
Deprecated  true
Update a product
Partial-updates a product. Responds with the product as it is after the update.
Source  zernio-python/openapi.yaml:141423
path accountId  string
path productId  string
body  application/json {title?: string minLength=1, descriptionHtml?: string, handle?: string minLength=1, vendor?: string, productType?: string, tags?: array of string, status?: string enum=["active", "draft", "archived"], seo?: {title?: string, description?: string}, variants?: array of {id: string, price?: oneOf(number minimum=0, string), compareAtPrice?: oneOf(number minimum=0, string, null)} minItems=1 maxItems=100}
200  application/json {platform?: string enum=["shopify"], product?: Product}  Product updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). The store lacks the product scopes or the token was revoked; reconnect the Shopify account.
404    Account not found or not accessible (code account_not_found), or product not found (code product_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by Shopify. Retry later.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Product Catalogs](65-product-catalogs.md)

Next · [Version 1 · Profiles](67-profiles.md)
