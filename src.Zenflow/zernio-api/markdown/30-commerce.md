# Version 1 · Commerce

The Commerce group contains 85 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Commerce operation"]
```


```mermaid
flowchart TD
    N0_0["getCommerceStore"] --> N0_1["Success 200"]
    N1_0["Other responses for getCommerceStore"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getCommerceStore

```text
GET /v1/commerce/store
Security  bearerAuth
Get a store
Returns the connected store with its currency, country, time zone and the `capabilities` it supports, so an integration can tell up front which Commerce operations the store serves.
Source  zernio-python/openapi.yaml:141519
query accountId  string
200  application/json {store?: CommerceStore}  Store fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found or not accessible (code account_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceOrders

```text
GET /v1/commerce/orders
Security  bearerAuth
List orders
The store's orders in one format for every platform, with what an invoice needs. Needs orders.read.
Source  zernio-python/openapi.yaml:141557
query accountId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
query createdAfter?  string format="date-time"
query createdBefore?  string format="date-time"
query updatedAfter?  string format="date-time"
query customerId?  string
query email?  string
query number?  string
200  application/json {orders?: array of CommerceOrder, nextCursor?: ['string', 'null']}  Orders listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted orders.read, or the platform has not yet approved Zernio's access to order and customer data (code insufficient_permissions; the message says which). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve orders.read.
404    Account not found (code account_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceOrder

```text
GET /v1/commerce/orders/{orderId}
Security  bearerAuth
Get an order
One order with every line item, tax line and refund. Needs orders.read.
Source  zernio-python/openapi.yaml:141691
path orderId  string
query accountId  string
200  application/json {order?: CommerceOrder}  The order
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted orders.read, or the platform has not yet approved Zernio's access to order and customer data (code insufficient_permissions; the message says which). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve orders.read.
404    Account not found (code account_not_found) or order not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceOrder

```text
PATCH /v1/commerce/orders/{orderId}
Security  bearerAuth
Update an order's shipping address
Replaces the order's shipping address, for a buyer who asks to fix it before the order ships. Needs orders.update. Items and quantities change through POST /v1/commerce/orders/{orderId}/edits.
Source  zernio-python/openapi.yaml:141754
path orderId  string
body  application/json {accountId: string, shippingAddress: {firstName?: ['string', 'null'], lastName?: ['string', 'null'], company?: ['string', 'null'], phone?: ['string', 'null'], line1?: ['string', 'null'], line2?: ['string', 'null'], city?: ['string', 'null'], region?: ['string', 'null'], postalCode?: ['string', 'null'], countryCode: string}}
200  application/json {order?: CommerceOrder}  The order with its new shipping address
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted orders.update (code insufficient_permissions). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or order not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceRefund

```text
POST /v1/commerce/orders/{orderId}/refunds
Security  bearerAuth
Refund an order
Refunds line items, shipping or an amount of money to the buyer's original payment methods. Needs orders.refund.
Source  zernio-python/openapi.yaml:141837
path orderId  string
header Idempotency-Key?  string maxLength=255
body  application/json allOf(CommerceRefundRequest, {note?: string maxLength=1000, notifyCustomer?: boolean default=false, validateOnly?: boolean default=false})
200  application/json {validateOnly?: boolean, refund?: CommerceRefundPreview}  validateOnly: the refund the platform would make
201  application/json {refund?: CommerceOrderRefund, order?: CommerceOrder}  Refund created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted orders.refund, or the platform has not yet approved Zernio's access to order and customer data (code insufficient_permissions; the message says which). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or order not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceOrderEdit

```text
POST /v1/commerce/orders/{orderId}/edits
Security  bearerAuth
Edit an order
Adds products to an order and changes or removes its lines. Needs orders.edit.
Source  zernio-python/openapi.yaml:141927
path orderId  string
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string, add?: array of {variantId: string, quantity: integer minimum=1} maxItems=50, quantities?: array of {lineItemId: string, quantity: integer minimum=0, restock?: boolean default=true} maxItems=100, notifyCustomer?: boolean default=false, staffNote?: string maxLength=255, validateOnly?: boolean default=false}
200  application/json {validateOnly?: boolean, order?: CommerceOrder, edit?: CommerceOrderEditPreview}  The edit, applied (with the updated order) or previewed (validateOnly)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted orders.edit (code insufficient_permissions). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or order or line item not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## cancelCommerceOrder

```text
POST /v1/commerce/orders/{orderId}/cancel
Security  bearerAuth
Cancel an order
Cancels an order, by default refunding it to the original payment methods and restocking it. Needs orders.cancel.
Source  zernio-python/openapi.yaml:142028
path orderId  string
body  application/json {accountId: string, reason: string enum=["customer", "declined", "fraud", "inventory", "staff", "other"], refund?: boolean default=true, restock?: boolean default=true, notifyCustomer?: boolean default=false, staffNote?: string maxLength=255}
200  application/json {order?: CommerceOrder, cancelled?: boolean}  Order cancelled
202  application/json {order?: CommerceOrder, cancelled?: boolean}  Still cancelling: the order webhook reports when it is done
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted orders.cancel, or the platform has not yet approved Zernio's access to order and customer data (code insufficient_permissions; the message says which). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or order not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceDraftOrder

```text
POST /v1/commerce/draft-orders
Security  bearerAuth
Create a draft order
Creates a draft order for a customer, for a replacement, a phone order or a custom quote. Needs draft_orders.write.
Source  zernio-python/openapi.yaml:142108
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string, customerId?: string, email?: string format="email", lineItems: array of {variantId?: string, title?: string, price?: string, quantity: integer minimum=1, taxable?: boolean default=true, requiresShipping?: boolean default=true} minItems=1 maxItems=250, discount?: {type: string enum=["percentage", "fixed"], value: number, title?: string}, shipping?: {title: string, price: string}, shippingAddress?: {firstName?: string, lastName?: string, company?: string, phone?: string, line1?: string, line2?: string, city?: string, region?: string, postalCode?: string, countryCode: string}, note?: string maxLength=5000, tags?: array of string}
201  application/json {draftOrder?: CommerceDraftOrder}  Draft order created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted draft_orders.write (code insufficient_permissions). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or store not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceDraftOrder

```text
GET /v1/commerce/draft-orders/{draftOrderId}
Security  bearerAuth
Get a draft order
One draft order with its status, checkout link and, once paid, the order it became. Needs draft_orders.read.
Source  zernio-python/openapi.yaml:142223
path draftOrderId  string
query accountId  string
200  application/json {draftOrder?: CommerceDraftOrder}  The draft order
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted draft_orders.read (code insufficient_permissions). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or draft order not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## sendCommerceDraftOrderInvoice

```text
POST /v1/commerce/draft-orders/{draftOrderId}/invoice
Security  bearerAuth
Send a draft order invoice
Emails the buyer the draft's checkout link. The draft becomes an order when they pay. Needs draft_orders.write.
Source  zernio-python/openapi.yaml:142283
path draftOrderId  string
body  application/json {accountId: string, to?: string format="email", subject?: string maxLength=255, customMessage?: string maxLength=5000}
200  application/json {draftOrder?: CommerceDraftOrder}  Invoice sent
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted draft_orders.write (code insufficient_permissions). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or draft order not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceCustomers

```text
GET /v1/commerce/customers
Security  bearerAuth
List customers
The store's customers, most recently updated first. Needs customers.read.
Source  zernio-python/openapi.yaml:142349
query accountId  string
query limit?  integer default=20 minimum=1 maximum=50
query cursor?  string
query email?  string
query phone?  string
query search?  string
200  application/json {customers?: array of CommerceCustomer, nextCursor?: ['string', 'null']}  Customers listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted customers.read, or the platform has not yet approved Zernio's access to order and customer data (code insufficient_permissions; the message says which). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or store not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceCustomer

```text
GET /v1/commerce/customers/{customerId}
Security  bearerAuth
Get a customer
One customer with their order count, total spent and default address. Needs customers.read.
Source  zernio-python/openapi.yaml:142439
path customerId  string
query accountId  string
200  application/json {customer?: CommerceCustomer}  The customer
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted customers.read, or the platform has not yet approved Zernio's access to order and customer data (code insufficient_permissions; the message says which). GET /v1/commerce/store returns grantPermissionsUrl for the store owner to approve it.
404    Account not found (code account_not_found) or customer not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceProducts

```text
GET /v1/commerce/products
Security  bearerAuth
List products
Lists the store's products with their variants, options and images.
Source  zernio-python/openapi.yaml:142499
query accountId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
query status?  CommerceProductStatus
query query?  string maxLength=500
query collectionId?  string
200  application/json {products?: array of CommerceProduct, nextCursor?: ['string', 'null']}  Products listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). A Shopify store connected before product access was added must be reconnected through GET /v1/connect/shopify.
404    Account not found or not accessible (code account_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceProduct

```text
POST /v1/commerce/products
Security  bearerAuth
Create a product
Creates a product with its options and variants.
Source  zernio-python/openapi.yaml:142540
body  application/json {accountId: string, title: string minLength=1, descriptionHtml?: string, handle?: string minLength=1, vendor?: string, productType?: string, tags?: array of string, seo?: {title?: string, description?: string}, status?: string enum=["draft", "active"] default="draft", images?: array of {url: string format="uri", altText?: string} maxItems=20, options?: array of {name: string, values: array of string minItems=1} maxItems=3, variants: array of {sku?: string, price: oneOf(number minimum=0, string), compareAtPrice?: oneOf(number minimum=0, string, null), options?: array of {name: string, value: string}} minItems=1 maxItems=100}
201  application/json {product?: CommerceProduct}  Product created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found or not accessible (code account_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## changeCommerceProductState

```text
POST /v1/commerce/products/state
Security  bearerAuth
Activate, deactivate, archive or delete products
Applies one action to up to 50 products and reports each product's
outcome, so one failure does not abort the rest. On Shopify,
`deactivate` sets the product to draft and `delete` is permanent.
Source  zernio-python/openapi.yaml:142640
body  application/json {accountId: string, productIds: array of string minItems=1 maxItems=50, action: string enum=["activate", "deactivate", "archive", "delete"]}
200  application/json {action?: string enum=["activate", "deactivate", "archive", "delete"], succeeded?: array of string, failed?: array of {productId?: string, message?: string}}  Action applied
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found or not accessible (code account_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceProduct

```text
GET /v1/commerce/products/{productId}
Security  bearerAuth
Get a product
One product with all its variants, options and images. Needs products.read. 404 product_not_found when the id does not exist in the store.
Source  zernio-python/openapi.yaml:142690
path productId  string
query accountId  string
200  application/json {product?: CommerceProduct}  Product fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found (code account_not_found) or product not found (code product_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceProduct

```text
PATCH /v1/commerce/products/{productId}
Security  bearerAuth
Update a product
Partial-updates the product's own fields; at least one besides
`accountId` is required. `tags` replaces the full list. Change prices
with `POST /v1/commerce/products/{productId}/price` and status with
`POST /v1/commerce/products/state`.
Source  zernio-python/openapi.yaml:142719
path productId  string
body  application/json {accountId: string, title?: string minLength=1, descriptionHtml?: string, handle?: string minLength=1, vendor?: string, productType?: string, tags?: array of string, seo?: {title?: string, description?: string}}
200  application/json {product?: CommerceProduct}  Product updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found (code account_not_found) or product not found (code product_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceProductPrices

```text
POST /v1/commerce/products/{productId}/price
Security  bearerAuth
Update variant prices
Sets the price and/or compare-at price of the listed variants. Other
variants are untouched. Amounts are in the store currency; send
`compareAtPrice: null` to remove a strike-through price.
Source  zernio-python/openapi.yaml:142773
path productId  string
body  application/json {accountId: string, variants: array of {id: string, price?: oneOf(number minimum=0, string), compareAtPrice?: oneOf(number minimum=0, string, null)} minItems=1 maxItems=100}
200  application/json {product?: CommerceProduct}  Prices updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found (code account_not_found) or product not found (code product_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceCollections

```text
GET /v1/commerce/collections
Security  bearerAuth
List collections
Lists the store's product collections. Cursor-paginated like products.
List a collection's products with `GET /v1/commerce/products?collectionId=...`.
Source  zernio-python/openapi.yaml:142834
query accountId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
query query?  string maxLength=500
200  application/json {collections?: array of CommerceCollection, nextCursor?: ['string', 'null']}  Collections listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found (code account_not_found) or collection not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceCollection

```text
POST /v1/commerce/collections
Security  bearerAuth
Create a collection
Creates a collection, optionally with hand-picked products. On Shopify
the collection starts unpublished from the online store; publish it
from the Shopify admin.
Source  zernio-python/openapi.yaml:142870
body  application/json {accountId: string, title: string minLength=1, descriptionHtml?: string, handle?: string minLength=1, sortOrder?: string enum=["manual", "best_selling", "alpha_asc", "alpha_desc", "price_asc", "price_desc", "created", "created_desc", "most_relevant"], seo?: {title?: string, description?: string}, image?: {url: string format="uri", altText?: string}, productIds?: array of string maxItems=250}
201  application/json {collection?: CommerceCollection}  Collection created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found (code account_not_found) or collection not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceCollection

```text
GET /v1/commerce/collections/{collectionId}
Security  bearerAuth
Get a collection
One collection (a category on WooCommerce) with its image, sort order and product count. List its products with GET /v1/commerce/products?collectionId=. Needs collections.read.
Source  zernio-python/openapi.yaml:142926
path collectionId  string
query accountId  string
200  application/json {collection?: CommerceCollection}  Collection fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found (code account_not_found) or collection not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceCollection

```text
PATCH /v1/commerce/collections/{collectionId}
Security  bearerAuth
Update a collection
Partial update; at least one field besides accountId is required. Change membership with POST /v1/commerce/collections/{collectionId}/products.
Source  zernio-python/openapi.yaml:142955
path collectionId  string
body  application/json {accountId: string, title?: string minLength=1, descriptionHtml?: string, handle?: string minLength=1, sortOrder?: string enum=["manual", "best_selling", "alpha_asc", "alpha_desc", "price_asc", "price_desc", "created", "created_desc", "most_relevant"], seo?: {title?: string, description?: string}, image?: {url: string format="uri", altText?: string}}
200  application/json {collection?: CommerceCollection}  Collection updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found (code account_not_found) or collection not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceCollection

```text
DELETE /v1/commerce/collections/{collectionId}
Security  bearerAuth
Delete a collection
Deletes the collection. Its products are not affected.
Source  zernio-python/openapi.yaml:143007
path collectionId  string
query accountId  string
200  application/json {deleted?: boolean, collectionId?: string}  Collection deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found (code account_not_found) or collection not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## changeCommerceCollectionProducts

```text
POST /v1/commerce/collections/{collectionId}/products
Security  bearerAuth
Add or remove products in a collection
Adds and/or removes hand-picked products. Products a collection
includes through its own rules are not affected. `pending` is true
when the platform finishes the change in the background; the product
count then catches up a few seconds later.
Source  zernio-python/openapi.yaml:143039
path collectionId  string
body  application/json {accountId: string, add?: array of string maxItems=250, remove?: array of string maxItems=250}
200  application/json {collection?: CommerceCollection, pending?: boolean}  Membership changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions). Reconnect the store.
404    Account not found (code account_not_found) or collection not found (code resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceProductVariants

```text
POST /v1/commerce/products/{productId}/variants
Security  bearerAuth
Add variants
Adds variants to a product. Each variant names a value for every product option (create options first with POST .../options). A product's placeholder default variant is replaced when real ones arrive.
Source  zernio-python/openapi.yaml:143086
path productId  string
body  application/json {accountId: string, variants: array of {sku?: string, price: oneOf(number minimum=0, string), compareAtPrice?: oneOf(number minimum=0, string, null), options?: array of {name?: string, value?: string}} minItems=1 maxItems=100}
200  application/json {product?: CommerceProduct}  Product after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceProductVariants

```text
DELETE /v1/commerce/products/{productId}/variants
Security  bearerAuth
Delete variants
Deletes the variants in `variantIds` (comma-separated, up to 100) and returns the updated product. A product keeps at least one variant, so deleting every variant is refused by the platform. Needs products.variants.
Source  zernio-python/openapi.yaml:143149
path productId  string
query accountId  string
query variantIds  string
200  application/json {product?: CommerceProduct}  Product after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceProductOptions

```text
POST /v1/commerce/products/{productId}/options
Security  bearerAuth
Add options
Adds option axes (e.g. Size, Color) and their values. With createVariants true the platform creates a variant for every new combination; otherwise existing variants take the first value.
Source  zernio-python/openapi.yaml:143181
path productId  string
body  application/json {accountId: string, options: array of {name: string, values: array of string minItems=1} minItems=1 maxItems=3, createVariants?: boolean default=false}
200  application/json {product?: CommerceProduct}  Product after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceProductOptions

```text
DELETE /v1/commerce/products/{productId}/options
Security  bearerAuth
Delete options
Deletes options by name, with the variants that depended on them.
Source  zernio-python/openapi.yaml:143230
path productId  string
query accountId  string
query names  string
200  application/json {product?: CommerceProduct}  Product after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## addCommerceProductImages

```text
POST /v1/commerce/products/{productId}/images
Security  bearerAuth
Add images
Adds images from public URLs. The platform fetches them, so they can appear on the product a few seconds after the call returns.
Source  zernio-python/openapi.yaml:143263
path productId  string
body  application/json {accountId: string, images: array of {url: string format="uri", altText?: string} minItems=1 maxItems=20}
200  application/json {product?: CommerceProduct}  Product after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## removeCommerceProductImages

```text
DELETE /v1/commerce/products/{productId}/images
Security  bearerAuth
Remove images
Removes images from the product by image id (the `id` on each image). The file stays in the store's media library. Needs the products.images_remove capability.
Source  zernio-python/openapi.yaml:143311
path productId  string
query accountId  string
query imageIds  string
200  application/json {product?: CommerceProduct}  Product after the change
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## reorderCommerceProductImages

```text
POST /v1/commerce/products/{productId}/images/reorder
Security  bearerAuth
Reorder images
Puts the product's images in the given order; the first becomes the featured image. `pending` is true while the platform finishes in the background.
Source  zernio-python/openapi.yaml:143344
path productId  string
body  application/json {accountId: string, imageIds: array of string minItems=1 maxItems=250}
200  application/json {pending?: boolean}  Reorder accepted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## duplicateCommerceProduct

```text
POST /v1/commerce/products/{productId}/duplicate
Security  bearerAuth
Duplicate a product
Copies a product with its options, variants and (by default) images. The copy starts as a draft.
Source  zernio-python/openapi.yaml:143385
path productId  string
body  application/json {accountId: string, title: string minLength=1, status?: string enum=["draft", "active"] default="draft", includeImages?: boolean default=true}
201  application/json {product?: CommerceProduct}  Product duplicated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceProductMetafields

```text
GET /v1/commerce/products/{productId}/metafields
Security  bearerAuth
List product metafields
The product's custom fields (metafields on Shopify, public meta on WooCommerce) as namespace, key, type and value. Needs metafields.read.
Source  zernio-python/openapi.yaml:143428
path productId  string
query accountId  string
200  application/json {metafields?: array of CommerceMetafield}  Metafields listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## setCommerceProductMetafields

```text
PUT /v1/commerce/products/{productId}/metafields
Security  bearerAuth
Set product metafields
Creates or updates custom fields by namespace and key.
Source  zernio-python/openapi.yaml:143457
path productId  string
body  application/json {accountId: string, metafields: array of CommerceMetafield minItems=1 maxItems=25}
200  application/json {metafields?: array of CommerceMetafield}  Metafields set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceProductMetafields

```text
DELETE /v1/commerce/products/{productId}/metafields
Security  bearerAuth
Delete product metafields
Deletes the product custom fields named in `keys` (comma-separated `namespace.key`, up to 25) and returns how many were deleted. Needs metafields.write.
Source  zernio-python/openapi.yaml:143500
path productId  string
query accountId  string
query keys  string
200  application/json {deleted?: integer}  Metafields deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## changeCommerceProductChannels

```text
POST /v1/commerce/products/{productId}/channels
Security  bearerAuth
Publish or unpublish a product
Publishes to and/or unpublishes from sales channels (the online store, Shop, POS and others). List channels with GET /v1/commerce/channels.
Source  zernio-python/openapi.yaml:143532
path productId  string
body  application/json {accountId: string, publish?: array of string maxItems=20, unpublish?: array of string maxItems=20}
200  application/json {productId?: string, published?: array of string, unpublished?: array of string}  Publication changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceCollectionMetafields

```text
GET /v1/commerce/collections/{collectionId}/metafields
Security  bearerAuth
List collection metafields
The collection's metafields as namespace, key, type and value. Needs collections.metafields: WooCommerce keeps custom fields on products only and answers 400 platform_not_supported.
Source  zernio-python/openapi.yaml:143576
path collectionId  string
query accountId  string
200  application/json {metafields?: array of CommerceMetafield}  Metafields listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## setCommerceCollectionMetafields

```text
PUT /v1/commerce/collections/{collectionId}/metafields
Security  bearerAuth
Set collection metafields
Creates or updates custom fields by namespace and key. Needs collections.metafields: WooCommerce keeps custom fields on products only and answers 400 platform_not_supported.
Source  zernio-python/openapi.yaml:143605
path collectionId  string
body  application/json {accountId: string, metafields: array of CommerceMetafield minItems=1 maxItems=25}
200  application/json {metafields?: array of CommerceMetafield}  Metafields set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceCollectionMetafields

```text
DELETE /v1/commerce/collections/{collectionId}/metafields
Security  bearerAuth
Delete collection metafields
Deletes the collection metafields named in `keys` (comma-separated `namespace.key`, up to 25). Needs collections.metafields: WooCommerce answers 400 platform_not_supported.
Source  zernio-python/openapi.yaml:143648
path collectionId  string
query accountId  string
query keys  string
200  application/json {deleted?: integer}  Metafields deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## changeCommerceCollectionChannels

```text
POST /v1/commerce/collections/{collectionId}/channels
Security  bearerAuth
Publish or unpublish a collection
Publishes to and/or unpublishes from sales channels (the online store, Shop, POS and others). List channels with GET /v1/commerce/channels.
Source  zernio-python/openapi.yaml:143680
path collectionId  string
body  application/json {accountId: string, publish?: array of string maxItems=20, unpublish?: array of string maxItems=20}
200  application/json {collectionId?: string, published?: array of string, unpublished?: array of string}  Publication changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## changeCommerceProductTags

```text
POST /v1/commerce/products/tags
Security  bearerAuth
Add or remove tags in bulk
Adds and/or removes tags on up to 50 products and reports each product's outcome.
Source  zernio-python/openapi.yaml:143724
body  application/json {accountId: string, productIds: array of string minItems=1 maxItems=50, add?: array of string maxItems=50, remove?: array of string maxItems=50}
200  application/json {succeeded?: array of string, failed?: array of {id?: string, message?: string}}  Tags changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## reorderCommerceCollectionProducts

```text
POST /v1/commerce/collections/{collectionId}/reorder
Security  bearerAuth
Reorder products in a collection
Moves products to new 0-based positions. Only for collections sorted `manual`.
Source  zernio-python/openapi.yaml:143772
path collectionId  string
body  application/json {accountId: string, moves: array of {productId: string, position: integer minimum=0} minItems=1 maxItems=250}
200  application/json {pending?: boolean}  Reorder accepted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommercePages

```text
GET /v1/commerce/pages
Security  bearerAuth
List pages
The store's content pages (Shopify online store pages, WordPress pages), cursor-paginated with `limit`, `cursor` and an optional `query`. Needs pages.read.
Source  zernio-python/openapi.yaml:143822
query accountId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
query query?  string maxLength=500
200  application/json {pages?: array of CommercePage, nextCursor?: ['string', 'null']}  Pages listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommercePage

```text
POST /v1/commerce/pages
Security  bearerAuth
Create a page
Creates a content page from `title`, optional `handle`, `bodyHtml` and `isPublished`, and returns it with status 201. Needs pages.write.
Source  zernio-python/openapi.yaml:143854
body  application/json {accountId: string, title: string minLength=1, handle?: string, bodyHtml?: string, isPublished?: boolean}
201  application/json {page?: CommercePage}  Page created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommercePage

```text
GET /v1/commerce/pages/{pageId}
Security  bearerAuth
Get a page
One content page with its body. Needs pages.read.
Source  zernio-python/openapi.yaml:143895
path pageId  string
query accountId  string
200  application/json {page?: CommercePage}  Page fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommercePage

```text
PATCH /v1/commerce/pages/{pageId}
Security  bearerAuth
Update a page
Updates the fields you pass (`title`, `handle`, `bodyHtml`, `isPublished`) and returns the page. Needs pages.write.
Source  zernio-python/openapi.yaml:143924
path pageId  string
body  application/json {accountId: string, title?: string minLength=1, handle?: string, bodyHtml?: string, isPublished?: boolean}
200  application/json {page?: CommercePage}  Page updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommercePage

```text
DELETE /v1/commerce/pages/{pageId}
Security  bearerAuth
Delete a page
Deletes the page from the store. This cannot be undone. Needs pages.write.
Source  zernio-python/openapi.yaml:143965
path pageId  string
query accountId  string
200  application/json {deleted?: boolean, pageId?: string}  Page deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceLocations

```text
GET /v1/commerce/locations
Security  bearerAuth
List locations
The store's stock locations (warehouses, shops).
Source  zernio-python/openapi.yaml:143997
query accountId  string
200  application/json {locations?: array of CommerceLocation}  Locations listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceInventory

```text
GET /v1/commerce/inventory
Security  bearerAuth
Get a product's stock
Stock per variant and location: available, on hand, committed to orders and incoming.
Source  zernio-python/openapi.yaml:144028
query accountId  string
query productId  string
200  application/json {inventory?: array of CommerceInventoryItem}  Stock fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## changeCommerceInventory

```text
POST /v1/commerce/products/{productId}/inventory
Security  bearerAuth
Set or adjust stock
`set` makes `quantity` the new available count; `adjust` adds `quantity` (negative to subtract). The variant must be stocked at the location. Answers the product's stock after the change.
Source  zernio-python/openapi.yaml:144060
path productId  string
body  application/json {accountId: string, mode?: string enum=["set", "adjust"] default="set", changes: array of {variantId: string, locationId: string, quantity: integer} minItems=1 maxItems=250}
200  application/json {inventory?: array of CommerceInventoryItem}  Stock changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceChannels

```text
GET /v1/commerce/channels
Security  bearerAuth
List sales channels
Where products and collections can be published: the online store, Shop, POS and installed channel apps.
Source  zernio-python/openapi.yaml:144112
query accountId  string
200  application/json {channels?: array of CommerceChannel}  Channels listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceDiscounts

```text
GET /v1/commerce/discounts
Security  bearerAuth
List discounts
The store's discounts (Shopify code and automatic discounts, WooCommerce coupons), cursor-paginated with `limit`, `cursor` and an optional `query`. Each discount lists its first 10 codes; `codeCount` has the total. Needs discounts.read.
Source  zernio-python/openapi.yaml:144143
query accountId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
query query?  string maxLength=500
200  application/json {discounts?: array of CommerceDiscount, nextCursor?: ['string', 'null']}  Discounts listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceDiscount

```text
POST /v1/commerce/discounts
Security  bearerAuth
Create a discount
Creates a code discount (buyers enter a code) or an automatic one (applied at checkout), as a percentage, a fixed amount or free shipping. It applies to every product unless productIds or collectionIds narrow it.
Source  zernio-python/openapi.yaml:144175
body  application/json {accountId: string, title: string minLength=1, method: string enum=["code", "automatic"], type: string enum=["percentage", "fixed_amount", "free_shipping"], code?: string, percentage?: number maximum=100, amount?: string, appliesOnEachItem?: boolean, minimumSubtotal?: ['string', 'null'], minimumQuantity?: ['integer', 'null'] minimum=1, usageLimit?: ['integer', 'null'] minimum=1, oncePerCustomer?: boolean, startsAt?: string format="date-time", endsAt?: ['string', 'null'] format="date-time", productIds?: array of string maxItems=100, collectionIds?: array of string maxItems=100, customerIds?: array of string maxItems=100}
201  application/json {discount?: CommerceDiscount}  Discount created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceDiscount

```text
GET /v1/commerce/discounts/{discountId}
Security  bearerAuth
Get a discount
One discount with its value, targets, minimum, usage and schedule. Needs discounts.read.
Source  zernio-python/openapi.yaml:144231
path discountId  string
query accountId  string
200  application/json {discount?: CommerceDiscount}  Discount fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceDiscount

```text
PATCH /v1/commerce/discounts/{discountId}
Security  bearerAuth
Update a discount
Changes a percentage, fixed-amount or free-shipping discount. Buy-X-get-Y and app discounts are read-only here.
Source  zernio-python/openapi.yaml:144260
path discountId  string
body  application/json {accountId: string, title?: string, code?: string, percentage?: number maximum=100, amount?: string, appliesOnEachItem?: boolean, minimumSubtotal?: ['string', 'null'], minimumQuantity?: ['integer', 'null'] minimum=1, usageLimit?: ['integer', 'null'] minimum=1, oncePerCustomer?: boolean, startsAt?: string format="date-time", endsAt?: ['string', 'null'] format="date-time"}
200  application/json {discount?: CommerceDiscount}  Discount updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceDiscount

```text
DELETE /v1/commerce/discounts/{discountId}
Security  bearerAuth
Delete a discount
Deletes the discount; its codes stop working at checkout. This cannot be undone. Needs discounts.write.
Source  zernio-python/openapi.yaml:144309
path discountId  string
query accountId  string
200  application/json {deleted?: boolean, discountId?: string}  Discount deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## setCommerceDiscountActive

```text
POST /v1/commerce/discounts/{discountId}/state
Security  bearerAuth
Activate or deactivate a discount
Deactivating ends the discount now; activating starts it now.
Source  zernio-python/openapi.yaml:144341
path discountId  string
body  application/json {accountId: string, active: boolean}
200  application/json {discount?: CommerceDiscount}  Discount state changed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## addCommerceDiscountCodes

```text
POST /v1/commerce/discounts/{discountId}/codes
Security  bearerAuth
Add codes to a discount
Adds up to 250 more codes to a code discount, for example one per influencer. The platform adds them in the background. Needs discounts.codes, which WooCommerce stores do not have.
Source  zernio-python/openapi.yaml:144382
path discountId  string
body  application/json {accountId: string, codes: array of string minItems=1 maxItems=250}
202  application/json {pending?: boolean}  Codes queued
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceRedirects

```text
GET /v1/commerce/redirects
Security  bearerAuth
List URL redirects
The store's URL redirects (old path to new target), cursor-paginated with `limit`, `cursor` and an optional `query` on the path. Shopify only. Needs navigation.read.
Source  zernio-python/openapi.yaml:144423
query accountId  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
query query?  string maxLength=500
200  application/json {redirects?: array of CommerceRedirect, nextCursor?: ['string', 'null']}  Redirects listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceRedirect

```text
POST /v1/commerce/redirects
Security  bearerAuth
Create a URL redirect
Creates a redirect from `path` (starting with `/`) to `target` (a path or a full URL) and returns it with status 201. Shopify only. Needs navigation.write.
Source  zernio-python/openapi.yaml:144455
body  application/json {accountId: string, path: string, target: string}
201  application/json {redirect?: CommerceRedirect}  Redirect created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceRedirect

```text
PATCH /v1/commerce/redirects/{redirectId}
Security  bearerAuth
Update a URL redirect
Changes the redirect's `path` and/or `target`. Shopify only. Needs navigation.write.
Source  zernio-python/openapi.yaml:144494
path redirectId  string
body  application/json {accountId: string, path?: string, target?: string}
200  application/json {redirect?: CommerceRedirect}  Redirect updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceRedirect

```text
DELETE /v1/commerce/redirects/{redirectId}
Security  bearerAuth
Delete a URL redirect
Deletes the redirect; the old path answers 404 again. Shopify only. Needs navigation.write.
Source  zernio-python/openapi.yaml:144533
path redirectId  string
query accountId  string
200  application/json {deleted?: boolean, redirectId?: string}  Redirect deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceMenus

```text
GET /v1/commerce/menus
Security  bearerAuth
List navigation menus
The store's navigation menus with their items. Shopify only. Needs navigation.read.
Source  zernio-python/openapi.yaml:144565
query accountId  string
200  application/json {menus?: array of CommerceMenu}  Menus listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceMenu

```text
POST /v1/commerce/menus
Security  bearerAuth
Create a navigation menu
Creates a navigation menu from `title`, `handle` and up to 100 `items`, and returns it with status 201. Shopify only. Needs navigation.write.
Source  zernio-python/openapi.yaml:144593
body  application/json {accountId: string, title: string, handle: string, items: array of CommerceMenuItemInput maxItems=100}
201  application/json {menu?: CommerceMenu}  Menu created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceMenu

```text
GET /v1/commerce/menus/{menuId}
Security  bearerAuth
Get a navigation menu
One navigation menu with its nested items. Shopify only. Needs navigation.read.
Source  zernio-python/openapi.yaml:144636
path menuId  string
query accountId  string
200  application/json {menu?: CommerceMenu}  Menu fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceMenu

```text
PUT /v1/commerce/menus/{menuId}
Security  bearerAuth
Replace a navigation menu
Replaces the title and the whole item tree.
Source  zernio-python/openapi.yaml:144665
path menuId  string
body  application/json {accountId: string, title: string, handle?: string, items: array of CommerceMenuItemInput maxItems=100}
200  application/json {menu?: CommerceMenu}  Menu updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceMenu

```text
DELETE /v1/commerce/menus/{menuId}
Security  bearerAuth
Delete a navigation menu
Deletes the navigation menu. Shopify only. Needs navigation.write.
Source  zernio-python/openapi.yaml:144709
path menuId  string
query accountId  string
200  application/json {deleted?: boolean, menuId?: string}  Menu deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceMetaobjectDefinitions

```text
GET /v1/commerce/metaobject-definitions
Security  bearerAuth
List metaobject definitions
The custom content types defined on the store and their fields.
Source  zernio-python/openapi.yaml:144741
query accountId  string
200  application/json {definitions?: array of CommerceMetaobjectDefinition}  Definitions listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceMetaobjects

```text
GET /v1/commerce/metaobjects
Security  bearerAuth
List metaobjects of a type
The metaobjects of one `type` (a definition handle from GET /v1/commerce/metaobject-definitions), cursor-paginated with `limit` and `cursor`. Shopify only. Needs metaobjects.read.
Source  zernio-python/openapi.yaml:144772
query accountId  string
query type  string
query limit?  integer default=20 minimum=1 maximum=100
query cursor?  string
200  application/json {metaobjects?: array of CommerceMetaobject, nextCursor?: ['string', 'null']}  Metaobjects listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## createCommerceMetaobject

```text
POST /v1/commerce/metaobjects
Security  bearerAuth
Create a metaobject
Creates a metaobject of `type` with its `fields` (key and string value, up to 100) and an optional `handle`, and returns it with status 201. Shopify only. Needs metaobjects.write.
Source  zernio-python/openapi.yaml:144804
body  application/json {accountId: string, type: string, handle?: string, fields: array of {key: string, value: string} minItems=1 maxItems=100}
201  application/json {metaobject?: CommerceMetaobject}  Metaobject created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## getCommerceMetaobject

```text
GET /v1/commerce/metaobjects/{metaobjectId}
Security  bearerAuth
Get a metaobject
One metaobject with its fields. Shopify only. Needs metaobjects.read.
Source  zernio-python/openapi.yaml:144853
path metaobjectId  string
query accountId  string
200  application/json {metaobject?: CommerceMetaobject}  Metaobject fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## updateCommerceMetaobject

```text
PATCH /v1/commerce/metaobjects/{metaobjectId}
Security  bearerAuth
Update a metaobject
Sets the given field values; fields left out keep theirs.
Source  zernio-python/openapi.yaml:144882
path metaobjectId  string
body  application/json {accountId: string, handle?: string, fields: array of {key: string, value: string} minItems=1 maxItems=100}
200  application/json {metaobject?: CommerceMetaobject}  Metaobject updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceMetaobject

```text
DELETE /v1/commerce/metaobjects/{metaobjectId}
Security  bearerAuth
Delete a metaobject
Deletes the metaobject. References to it from metafields stop resolving. Shopify only. Needs metaobjects.write.
Source  zernio-python/openapi.yaml:144931
path metaobjectId  string
query accountId  string
200  application/json {deleted?: boolean, metaobjectId?: string}  Metaobject deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceMarkets

```text
GET /v1/commerce/markets
Security  bearerAuth
List markets
The regions the store sells to, each with its own currency and pricing.
Source  zernio-python/openapi.yaml:144963
query accountId  string
200  application/json {markets?: array of CommerceMarket}  Markets listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommercePriceLists

```text
GET /v1/commerce/price-lists
Security  bearerAuth
List price lists
Price lists hold fixed prices per variant for a market.
Source  zernio-python/openapi.yaml:144994
query accountId  string
200  application/json {priceLists?: array of CommercePriceList}  Price lists listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## setCommercePriceListPrices

```text
PUT /v1/commerce/price-lists/{priceListId}/prices
Security  bearerAuth
Set fixed prices
Sets fixed prices for variants in the price list's currency, overriding the converted price in that market.
Source  zernio-python/openapi.yaml:145025
path priceListId  string
body  application/json {accountId: string, prices: array of {variantId: string, price: string, compareAtPrice?: ['string', 'null']} minItems=1 maxItems=250}
200  application/json {priceListId?: string, updated?: integer}  Prices set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommercePriceListPrices

```text
DELETE /v1/commerce/price-lists/{priceListId}/prices
Security  bearerAuth
Remove fixed prices
The variants go back to the market's converted price.
Source  zernio-python/openapi.yaml:145075
path priceListId  string
query accountId  string
query variantIds  string
200  application/json {priceListId?: string, deleted?: integer}  Prices removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## upsertCommerceMarketingActivity

```text
PUT /v1/commerce/marketing-activities
Security  bearerAuth
Record a marketing activity
Creates or updates (by `remoteId`) an activity in the store's Marketing section, so the merchant sees a post, ad or message you ran for them, with its link and UTM parameters for attribution. Use your own id (for example the Zernio post or ad id) as `remoteId`.
Source  zernio-python/openapi.yaml:145109
body  application/json {accountId: string, remoteId: string maxLength=255, title: string, url: string format="uri", previewImageUrl?: string format="uri", utm?: {campaign: string, source: string, medium: string}, tactic: string enum=["ad", "post", "message", "newsletter", "link", "affiliate", "retargeting", "loyalty", "seo"], channel: string enum=["social", "search", "display", "email", "referral"], status: string enum=["active", "inactive", "paused", "scheduled"], budget?: {type: string enum=["daily", "lifetime"], amount: string}, adSpend?: string, startedAt?: string format="date-time", endedAt?: string format="date-time"}
200  application/json {marketingActivity?: {id?: string, remoteId?: string}}  Activity recorded
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## deleteCommerceMarketingActivity

```text
DELETE /v1/commerce/marketing-activities/{remoteId}
Security  bearerAuth
Delete a marketing activity
Deletes the marketing activity you created with PUT /v1/commerce/marketing-activities, identified by the `remoteId` you gave it. Shopify only. Needs marketing.write.
Source  zernio-python/openapi.yaml:145174
path remoteId  string
query accountId  string
200  application/json {deleted?: boolean, remoteId?: string}  Activity deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## addCommerceMarketingEngagement

```text
POST /v1/commerce/marketing-activities/{remoteId}/engagements
Security  bearerAuth
Report daily engagement
Reports one day's numbers for an activity (UTC day), shown next to it in the store's Marketing section.
Source  zernio-python/openapi.yaml:145206
path remoteId  string
body  application/json {accountId: string, date: string format="date", impressions?: integer minimum=0, views?: integer minimum=0, clicks?: integer minimum=0, shares?: integer minimum=0, likes?: integer minimum=0, comments?: integer minimum=0, adSpend?: string}
201  application/json {remoteId?: string, recorded?: boolean}  Engagement recorded
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The store has not granted this permission, or the token was revoked (code insufficient_permissions). Reconnect the store to grant the latest permissions; GET /v1/commerce/store lists what the current grant allows.
404    Account not found (code account_not_found) or the resource was not found (code product_not_found or resource_not_found).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by the platform. Retry later.
```

## listCommerceCatalogSyncs

```text
GET /v1/commerce/catalog-syncs
Security  bearerAuth
List catalog syncs
The ad-platform catalogs this store is kept in sync with.
Source  zernio-python/openapi.yaml:145255
query accountId  string
200  application/json {catalogSyncs?: array of CommerceCatalogSync}  Catalog syncs listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found or not accessible (code account_not_found).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCommerceCatalogSync

```text
POST /v1/commerce/catalog-syncs
Security  bearerAuth
Sync a store into a Meta catalog
Keeps a Meta product catalog in sync with the store, for catalog ads (`goal: catalog_sales`) and Shops.
Source  zernio-python/openapi.yaml:145284
body  application/json {accountId: string, catalogAccountId: string, catalogId: string}
202  application/json {catalogSync?: CommerceCatalogSync}  Sync created; the first run is queued
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The Meta login cannot manage the catalog (code insufficient_permissions).
404    Account or catalog not found (code account_not_found or resource_not_found).
409    The store already syncs to that catalog (code catalog_sync_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCommerceCatalogSync

```text
GET /v1/commerce/catalog-syncs/{syncId}
Security  bearerAuth
Get a catalog sync
One catalog sync with the status and counts of its last run (`itemsSent`, `itemsSkipped`, `itemsDeleted`, `lastError`). Poll it after POST /v1/commerce/catalog-syncs/{syncId}/run to follow a run.
Source  zernio-python/openapi.yaml:145342
path syncId  string
200  application/json {catalogSync?: CommerceCatalogSync}  Catalog sync fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Catalog sync not found (code resource_not_found).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteCommerceCatalogSync

```text
DELETE /v1/commerce/catalog-syncs/{syncId}
Security  bearerAuth
Stop a catalog sync
Stops syncing. Items already in the catalog stay there.
Source  zernio-python/openapi.yaml:145369
path syncId  string
200  application/json {deleted?: boolean, syncId?: string}  Catalog sync stopped
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Catalog sync not found (code resource_not_found).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## runCommerceCatalogSync

```text
POST /v1/commerce/catalog-syncs/{syncId}/run
Security  bearerAuth
Run a catalog sync now
Queues a full run. Poll GET /v1/commerce/catalog-syncs/{syncId} for the outcome.
Source  zernio-python/openapi.yaml:145399
path syncId  string
202  application/json {catalogSync?: CommerceCatalogSync}  Run queued
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Catalog sync not found (code resource_not_found).
409    A run is already in progress (code catalog_sync_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Comment Automations](29-comment-automations.md)

Next · [Version 1 · Connected Apps](31-connected-apps.md)
