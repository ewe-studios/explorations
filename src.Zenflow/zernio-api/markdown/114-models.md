# Version 1 models · CommentAutomationQuickReply to ConversionAuditMonitor

These named models expand the types in the version 1 operation reference. Read a question mark after a field as optional. An explicit null type permits a supplied null value.

**Key insight** Omission and null can have different effects on a partial update. Read the operation before using a response model as a request.


```mermaid
flowchart TD
    N0_0["Operation"] --> N0_1["Named model"] --> N0_2["Fields and nested models"]
```


```mermaid
flowchart TD
    N0_0["Present field"] --> N0_1["Check type and constraints"]
    N1_0["Omitted field"] --> N1_1["Check optional marker"]
```

## CommentAutomationQuickReply

```text
zernio-python/openapi.yaml:8792
{title: string maxLength=20,
  payload: string,
  imageUrl?: string format="uri"}
```

## CommentAutomationRepeatPolicy

```text
zernio-python/openapi.yaml:8705
{mode: string enum=["once",
  "every_comment"] default="once",
  cooldownHours?: integer minimum=1 maximum=8760}
```

## CommentAutomationSendCheckoutAction

```text
zernio-python/openapi.yaml:8716
{storeAccountId: string,
  productId: string,
  variantId?: string,
  quantity?: integer default=1 minimum=1 maximum=99,
  buttonLabel?: string maxLength=20}
```

## CommentAutomationStats

```text
zernio-python/openapi.yaml:8799
{triggered?: integer,
  dmsSent?: integer,
  dmsFailed?: integer,
  uniqueContacts?: integer,
  trackedSends?: integer,
  linkClicks?: integer,
  uniqueClicks?: integer,
  delivered?: integer,
  read?: integer,
  audienceSkipped?: integer,
  followGateSent?: integer,
  followGatePassed?: integer,
  followGateFailed?: integer}
```

## CommentAutomationTemplate

```text
zernio-python/openapi.yaml:8862
{type: string enum=["generic"],
  imageAspectRatio?: string enum=["horizontal",
  "square"],
  elements: array of CommentAutomationTemplateElement minItems=1 maxItems=10}
```

## CommentAutomationTemplateElement

```text
zernio-python/openapi.yaml:8882
{title: string maxLength=80,
  subtitle?: string maxLength=80,
  imageUrl?: string format="uri",
  buttons?: array of {type: string enum=["url",
  "postback"],
  title: string maxLength=20,
  url?: string format="uri",
  payload?: string} maxItems=3}
```

## CommerceAddress

```text
zernio-python/openapi.yaml:30467
{firstName?: ['string',
  'null'],
  lastName?: ['string',
  'null'],
  company?: ['string',
  'null'],
  phone?: ['string',
  'null'],
  line1?: ['string',
  'null'],
  line2?: ['string',
  'null'],
  city?: ['string',
  'null'],
  region?: ['string',
  'null'],
  postalCode?: ['string',
  'null'],
  countryCode?: ['string',
  'null']}
```

## CommerceCapability

```text
zernio-python/openapi.yaml:30232
string enum=["products.read",
  "products.create",
  "products.update",
  "products.status",
  "products.price",
  "products.variants",
  "products.images",
  "products.images_remove",
  "collections.read",
  "collections.write",
  "collections.metafields",
  "metafields.read",
  "metafields.write",
  "pages.read",
  "pages.write",
  "inventory.read",
  "inventory.write",
  "channels.read",
  "channels.write",
  "discounts.read",
  "discounts.write",
  "discounts.codes",
  "navigation.read",
  "navigation.write",
  "metaobjects.read",
  "metaobjects.write",
  "markets.read",
  "markets.write",
  "marketing.write",
  "orders.read",
  "orders.refund",
  "orders.cancel",
  "customers.read",
  "orders.edit",
  "draft_orders.read",
  "draft_orders.write"]
```

## CommerceCatalogSync

```text
zernio-python/openapi.yaml:31129
{id?: string,
  accountId?: string,
  catalogPlatform?: string enum=["meta"],
  catalogAccountId?: string,
  catalogId?: string,
  runStatus?: string enum=["pending",
  "running",
  "succeeded",
  "failed"],
  lastRunStartedAt?: ['string',
  'null'] format="date-time",
  lastRunFinishedAt?: ['string',
  'null'] format="date-time",
  lastError?: ['string',
  'null'],
  itemsSent?: integer,
  itemsSkipped?: integer,
  itemsDeleted?: integer,
  createdAt?: string format="date-time"}
```

## CommerceChannel

```text
zernio-python/openapi.yaml:30297
{id?: string,
  name?: string}
```

## CommerceCollection

```text
zernio-python/openapi.yaml:31106
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify",
  "woocommerce"],
  title?: string,
  handle?: ['string',
  'null'],
  descriptionHtml?: ['string',
  'null'],
  image?: oneOf(CommerceImage,
  null),
  sortOrder?: string enum=["manual",
  "best_selling",
  "alpha_asc",
  "alpha_desc",
  "price_asc",
  "price_desc",
  "created",
  "created_desc",
  "most_relevant"],
  productCount?: ['integer',
  'null'],
  seo?: {title?: ['string',
  'null'],
  description?: ['string',
  'null']},
  updatedAt?: ['string',
  'null'] format="date-time",
  platformData?: ['object',
  'null']}
```

## CommerceCustomer

```text
zernio-python/openapi.yaml:30388
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify",
  "woocommerce"],
  firstName?: ['string',
  'null'],
  lastName?: ['string',
  'null'],
  email?: ['string',
  'null'],
  phone?: ['string',
  'null'],
  ordersCount?: integer,
  totalSpent?: CommerceMoney,
  tags?: array of string,
  note?: ['string',
  'null'],
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time",
  defaultAddress?: oneOf(CommerceAddress,
  null)}
```

## CommerceDiscount

```text
zernio-python/openapi.yaml:30628
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify"],
  title?: string,
  method?: string enum=["code",
  "automatic"],
  type?: string enum=["percentage",
  "fixed_amount",
  "free_shipping",
  "buy_x_get_y",
  "app"],
  codes?: array of string,
  codeCount?: ['integer',
  'null'],
  value?: oneOf({type?: string enum=["percentage"],
  percentage?: number},
  {type?: string enum=["fixed_amount"],
  amount?: CommerceMoney,
  appliesOnEachItem?: boolean},
  null),
  appliesTo?: {type?: string enum=["all",
  "products",
  "collections"],
  productIds?: array of string,
  variantIds?: array of string,
  collectionIds?: array of string},
  minimum?: {type?: string enum=["subtotal",
  "quantity"],
  amount?: CommerceMoney,
  quantity?: integer},
  usageLimit?: ['integer',
  'null'],
  oncePerCustomer?: boolean,
  limitedToCustomers?: boolean,
  usageCount?: integer,
  startsAt?: string format="date-time",
  endsAt?: ['string',
  'null'] format="date-time",
  status?: string enum=["active",
  "scheduled",
  "expired"],
  platformStatus?: string,
  summary?: string,
  platformData?: ['object',
  'null']}
```

## CommerceDraftOrder

```text
zernio-python/openapi.yaml:30425
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify",
  "woocommerce"],
  name?: string,
  status?: string enum=["open",
  "invoice_sent",
  "completed"],
  invoiceUrl?: ['string',
  'null'],
  invoiceSentAt?: ['string',
  'null'] format="date-time",
  email?: ['string',
  'null'],
  customerId?: ['string',
  'null'],
  note?: ['string',
  'null'],
  tags?: array of string,
  currency?: string,
  subtotal?: CommerceMoney,
  discountTotal?: CommerceMoney,
  shippingTotal?: CommerceMoney,
  taxTotal?: CommerceMoney,
  total?: CommerceMoney,
  lineItems?: array of {id?: string,
  productId?: ['string',
  'null'],
  variantId?: ['string',
  'null'],
  title?: string,
  variantTitle?: ['string',
  'null'],
  sku?: ['string',
  'null'],
  quantity?: integer,
  unitPrice?: CommerceMoney,
  total?: CommerceMoney},
  shippingAddress?: oneOf(CommerceAddress,
  null),
  orderId?: ['string',
  'null'],
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time",
  completedAt?: ['string',
  'null'] format="date-time"}
```

## CommerceImage

```text
zernio-python/openapi.yaml:30236
{id?: ['string',
  'null'],
  url?: string,
  altText?: ['string',
  'null']}
```

## CommerceInventoryItem

```text
zernio-python/openapi.yaml:30280
{productId?: string,
  variantId?: string,
  sku?: ['string',
  'null'],
  tracked?: boolean,
  levels?: array of {locationId?: string,
  available?: ['integer',
  'null'],
  onHand?: ['integer',
  'null'],
  committed?: ['integer',
  'null'],
  incoming?: ['integer',
  'null']}}
```

## CommerceLocation

```text
zernio-python/openapi.yaml:30263
{id?: string,
  name?: string,
  isActive?: boolean,
  fulfillsOnlineOrders?: boolean,
  address?: {line1?: ['string',
  'null'],
  line2?: ['string',
  'null'],
  city?: ['string',
  'null'],
  region?: ['string',
  'null'],
  postalCode?: ['string',
  'null'],
  countryCode?: ['string',
  'null'],
  phone?: ['string',
  'null']}}
```

## CommerceMarket

```text
zernio-python/openapi.yaml:30736
{id?: string,
  name?: string,
  handle?: string,
  status?: string enum=["active",
  "draft"],
  type?: string}
```

## CommerceMenu

```text
zernio-python/openapi.yaml:30699
{id?: string,
  handle?: string,
  title?: string,
  items?: array of CommerceMenuItem}
```

## CommerceMenuItem

```text
zernio-python/openapi.yaml:30681
{id?: ['string',
  'null'],
  title?: string,
  type?: string enum=["frontpage",
  "collection",
  "collections",
  "product",
  "catalog",
  "page",
  "blog",
  "article",
  "search",
  "shop_policy",
  "http",
  "metaobject",
  "customer_account_page"],
  url?: ['string',
  'null'],
  resourceId?: ['string',
  'null'],
  items?: array of CommerceMenuItem}
```

## CommerceMenuItemInput

```text
zernio-python/openapi.yaml:30690
{title: string,
  type: string enum=["frontpage",
  "collection",
  "collections",
  "product",
  "catalog",
  "page",
  "blog",
  "article",
  "search",
  "shop_policy",
  "http",
  "metaobject",
  "customer_account_page"],
  url?: string,
  resourceId?: string,
  items?: array of CommerceMenuItemInput maxItems=100}
```

## CommerceMessageRef

```text
zernio-python/openapi.yaml:8740
oneOf({type: string enum=["product"],
  storeAccountId: string,
  productId?: string,
  productIds?: array of string minItems=1 maxItems=10,
  variantId?: string,
  quantity?: integer minimum=1 maximum=99,
  createCheckout?: boolean,
  headerText?: string maxLength=60,
  sectionTitle?: string maxLength=24,
  ctaLabel?: string maxLength=20,
  catalogId?: string,
  preferNativeCatalog?: boolean default=true},
  {type: string enum=["cart"],
  storeAccountId: string,
  cartId: string,
  ctaLabel?: string maxLength=20},
  {type: string enum=["checkout"],
  storeAccountId: string,
  cartId?: string,
  checkoutId?: string,
  checkoutUrl?: string format="uri",
  title?: string maxLength=80,
  subtitle?: string maxLength=80,
  imageUrl?: string format="uri",
  ctaLabel?: string maxLength=20})
```

## CommerceMetafield

```text
zernio-python/openapi.yaml:30242
{namespace: string,
  key: string,
  type: string,
  value: string}
```

## CommerceMetaobject

```text
zernio-python/openapi.yaml:30721
{id?: string,
  type?: string,
  handle?: string,
  displayName?: string,
  fields?: array of {key?: string,
  type?: string,
  value?: ['string',
  'null']}}
```

## CommerceMetaobjectDefinition

```text
zernio-python/openapi.yaml:30706
{id?: string,
  type?: string,
  name?: string,
  fields?: array of {key?: string,
  name?: string,
  type?: string,
  required?: boolean}}
```

## CommerceMoney

```text
zernio-python/openapi.yaml:30225
{amount: string,
  currency: string}
```

## CommerceOrder

```text
zernio-python/openapi.yaml:30534
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify",
  "woocommerce"],
  number?: string,
  status?: CommerceOrderStatus,
  platformStatus?: string,
  paymentStatus?: oneOf(string enum=["pending",
  "authorized",
  "partially_paid",
  "paid",
  "partially_refunded",
  "refunded",
  "voided",
  "failed"],
  null),
  platformPaymentStatus?: ['string',
  'null'],
  currency?: string,
  taxesIncluded?: boolean,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time",
  paidAt?: ['string',
  'null'] format="date-time",
  cancelledAt?: ['string',
  'null'] format="date-time",
  cancelReason?: ['string',
  'null'],
  subtotal?: CommerceMoney,
  discountTotal?: CommerceMoney,
  shippingTotal?: CommerceMoney,
  taxTotal?: CommerceMoney,
  total?: CommerceMoney,
  refundedTotal?: CommerceMoney,
  discountCodes?: array of string,
  paymentMethods?: array of string,
  customer?: {id?: ['string',
  'null'],
  email?: ['string',
  'null'],
  phone?: ['string',
  'null'],
  firstName?: ['string',
  'null'],
  lastName?: ['string',
  'null']},
  billingAddress?: oneOf(CommerceAddress,
  null),
  shippingAddress?: oneOf(CommerceAddress,
  null),
  buyerNote?: ['string',
  'null'],
  attribution?: CommerceOrderAttribution,
  lineItems?: array of {id?: string,
  productId?: ['string',
  'null'],
  variantId?: ['string',
  'null'],
  sku?: ['string',
  'null'],
  title?: string,
  variantTitle?: ['string',
  'null'],
  quantity?: integer,
  unitPrice?: CommerceMoney,
  subtotal?: CommerceMoney,
  discountTotal?: CommerceMoney,
  total?: CommerceMoney,
  taxLines?: array of CommerceTaxLine},
  shippingLines?: array of CommerceOrderChargeLine,
  feeLines?: array of CommerceOrderChargeLine,
  taxLines?: array of CommerceTaxLine,
  refunds?: array of CommerceOrderRefund,
  fulfillments?: array of {id?: string,
  carrierName?: ['string',
  'null'],
  trackingNumber?: ['string',
  'null'],
  trackingUrl?: ['string',
  'null'],
  deliveryStatus?: ['string',
  'null'] enum=["pending",
  "in_transit",
  "delayed",
  "out_for_delivery",
  "ready_for_pickup",
  "attempted_delivery",
  "delivered",
  "failed",
  "cancelled",
  null],
  platformDeliveryStatus?: ['string',
  'null'],
  estimatedDeliveryAt?: ['string',
  'null'] format="date-time",
  inTransitAt?: ['string',
  'null'] format="date-time",
  deliveredAt?: ['string',
  'null'] format="date-time"},
  platformData?: ['object',
  'null']}
```

## CommerceOrderAttribution

```text
zernio-python/openapi.yaml:30509
{ready?: boolean,
  firstVisit?: oneOf(CommerceOrderVisit,
  null),
  lastVisit?: oneOf(CommerceOrderVisit,
  null),
  customAttributes?: array of {key?: string,
  value?: string}}
```

## CommerceOrderChargeLine

```text
zernio-python/openapi.yaml:30480
{id?: string,
  title?: string,
  amount?: CommerceMoney,
  discountTotal?: CommerceMoney,
  taxLines?: array of CommerceTaxLine}
```

## CommerceOrderEditPreview

```text
zernio-python/openapi.yaml:30408
{subtotal?: CommerceMoney,
  total?: CommerceMoney,
  outstanding?: CommerceMoney,
  lineItems?: array of {lineItemId?: ['string',
  'null'],
  variantId?: ['string',
  'null'],
  title?: string,
  quantity?: integer,
  unitPrice?: CommerceMoney}}
```

## CommerceOrderRefund

```text
zernio-python/openapi.yaml:30312
{id?: string,
  createdAt?: ['string',
  'null'] format="date-time",
  note?: ['string',
  'null'],
  amount?: CommerceMoney,
  lineItems?: array of {lineItemId?: string,
  quantity?: integer,
  amount?: CommerceMoney}}
```

## CommerceOrderStatus

```text
zernio-python/openapi.yaml:30302
string enum=["pending_payment",
  "on_hold",
  "awaiting_fulfillment",
  "partially_fulfilled",
  "in_transit",
  "delivered",
  "completed",
  "cancelled"]
```

## CommerceOrderVisit

```text
zernio-python/openapi.yaml:30489
{occurredAt?: ['string',
  'null'] format="date-time",
  landingUrl?: ['string',
  'null'],
  referrerUrl?: ['string',
  'null'],
  source?: ['string',
  'null'],
  sourceType?: ['string',
  'null'],
  utm?: {source?: ['string',
  'null'],
  medium?: ['string',
  'null'],
  campaign?: ['string',
  'null'],
  term?: ['string',
  'null'],
  content?: ['string',
  'null']}}
```

## CommercePage

```text
zernio-python/openapi.yaml:30250
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify"],
  title?: string,
  handle?: string,
  bodyHtml?: string,
  isPublished?: boolean,
  publishedAt?: ['string',
  'null'] format="date-time",
  createdAt?: ['string',
  'null'] format="date-time",
  updatedAt?: ['string',
  'null'] format="date-time"}
```

## CommercePriceList

```text
zernio-python/openapi.yaml:30744
{id?: string,
  name?: string,
  currency?: string}
```

## CommerceProduct

```text
zernio-python/openapi.yaml:30799
{id?: string,
  accountId?: string,
  platform?: string enum=["shopify"],
  title?: string,
  descriptionHtml?: ['string',
  'null'],
  handle?: ['string',
  'null'],
  vendor?: ['string',
  'null'],
  productType?: ['string',
  'null'],
  tags?: array of string,
  status?: CommerceProductStatus,
  platformStatus?: string,
  featuredImage?: oneOf(CommerceImage,
  null),
  images?: array of CommerceImage,
  options?: array of {name?: string,
  values?: array of string},
  variants?: array of CommerceVariant,
  totalInventory?: ['integer',
  'null'],
  url?: ['string',
  'null'],
  seo?: {title?: ['string',
  'null'],
  description?: ['string',
  'null']},
  createdAt?: ['string',
  'null'] format="date-time",
  updatedAt?: ['string',
  'null'] format="date-time",
  publishedAt?: ['string',
  'null'] format="date-time",
  platformData?: ['object',
  'null']}
```

## CommerceProductStatus

```text
zernio-python/openapi.yaml:30772
string enum=["active",
  "draft",
  "pending_review",
  "rejected",
  "inactive",
  "archived",
  "deleted"]
```

## CommerceRedirect

```text
zernio-python/openapi.yaml:30675
{id?: string,
  path?: string,
  target?: string}
```

## CommerceRefundPreview

```text
zernio-python/openapi.yaml:30362
{amount?: CommerceMoney,
  maximumRefundable?: CommerceMoney,
  subtotal?: CommerceMoney,
  tax?: CommerceMoney,
  shipping?: CommerceMoney,
  lineItems?: array of {lineItemId?: string,
  quantity?: integer,
  restock?: string enum=["none",
  "restock"],
  amount?: CommerceMoney},
  transactions?: array of {gateway?: ['string',
  'null'],
  amount?: CommerceMoney}}
```

## CommerceRefundRequest

```text
zernio-python/openapi.yaml:30327
{accountId: string,
  lineItems?: array of {lineItemId: string,
  quantity: integer minimum=1,
  restock?: boolean default=false} maxItems=250,
  shipping?: oneOf({full: boolean},
  {amount: string}),
  amount?: string,
  currency?: string}
```

## CommerceStore

```text
zernio-python/openapi.yaml:30750
{accountId: string,
  platform: string enum=["shopify",
  "woocommerce"],
  name: string,
  domain: string,
  url: ['string',
  'null'],
  currency: string,
  country: ['string',
  'null'],
  timezone: ['string',
  'null'],
  capabilities: array of CommerceCapability,
  missingCapabilities: array of CommerceCapability,
  grantPermissionsUrl: ['string',
  'null']}
```

## CommerceTaxLine

```text
zernio-python/openapi.yaml:30306
{title?: string,
  ratePercent?: ['number',
  'null'],
  amount?: CommerceMoney}
```

## CommerceVariant

```text
zernio-python/openapi.yaml:30776
{id?: string,
  title?: string,
  sku?: ['string',
  'null'],
  barcode?: ['string',
  'null'],
  price?: CommerceMoney,
  compareAtPrice?: oneOf(CommerceMoney,
  null),
  inventoryQuantity?: ['integer',
  'null'],
  availableForSale?: ['boolean',
  'null'],
  options?: array of {name?: string,
  value?: string}}
```

## ConnectCustomDomain

```text
zernio-python/openapi.yaml:6077
{id: string,
  hostname: string,
  zone: string,
  status: string enum=["pending",
  "active",
  "failed"],
  connectEnabled: boolean,
  ownershipVerified: boolean,
  records: array of {type: string enum=["CNAME",
  "TXT"],
  name: string,
  host: string,
  value: string},
  activatedAt: ['string',
  'null'] format="date-time",
  createdAt: string format="date-time"}
```

## ConnectHandoff

```text
zernio-python/openapi.yaml:5983
{id?: string format="uuid",
  status?: string enum=["waiting",
  "opened",
  "connected",
  "failed",
  "expired"],
  platform?: string,
  accounts?: array of {id?: string,
  profileId?: string,
  username?: string},
  error?: {code?: string,
  message?: ['string',
  'null'],
  details?: object}}
```

## ConnectHandoffLink

```text
zernio-python/openapi.yaml:5976
{id?: string format="uuid",
  url?: string format="uri",
  expiresAt?: string format="date-time"}
```

## ConnectWelcomeScreen

```text
zernio-python/openapi.yaml:6156
{showByDefault?: boolean,
  brandName?: ['string',
  'null'],
  logoUrl?: ['string',
  'null'],
  theme?: ['object',
  'null']}
```

## ConnectedApp

```text
zernio-python/openapi.yaml:22229
{clientId?: string,
  clientName?: string,
  logoUri?: ['string',
  'null'] format="uri",
  redirectHost?: ['string',
  'null'],
  scopes?: array of string,
  authorizedAt?: ['string',
  'null'] format="date-time",
  lastUsedAt?: ['string',
  'null'] format="date-time",
  tokenCount?: integer,
  workspaces?: array of {id?: string,
  name?: string}}
```

## ConnectedMessagingAccount

```text
zernio-python/openapi.yaml:5515
{accountId?: string,
  platform?: string enum=["line",
  "wechat"],
  username?: string,
  displayName?: string,
  isActive?: boolean}
```

## ConsentDrop

```text
zernio-python/openapi.yaml:29729
{eventIndex?: integer,
  eventId?: string,
  reason?: string enum=["consent_denied",
  "consent_missing",
  "click_expired",
  "braid_one_per_click"]}
```

## ContentRetentionResponse

```text
zernio-python/openapi.yaml:9765
{mode: string enum=["standard",
  "none"],
  profileIds?: array of string}
```

## ConversationAdAttribution

```text
zernio-python/openapi.yaml:13509
{adId: ['string',
  'null'],
  name: ['string',
  'null'],
  synced: boolean,
  campaignId: ['string',
  'null'],
  campaignName: ['string',
  'null'],
  adSetId: ['string',
  'null'],
  adSetName: ['string',
  'null'],
  adAccountId: ['string',
  'null'],
  adAccountName: ['string',
  'null'],
  platformPostId: ['string',
  'null'],
  isExternal: ['boolean',
  'null']}
```

## ConversionAction

```text
zernio-python/openapi.yaml:30010
{id: string,
  name: string,
  type: string,
  status: string,
  category: string,
  origin?: string,
  primaryForGoal?: boolean,
  defaultValue?: number,
  defaultCurrency?: string,
  alwaysUseDefaultValue?: boolean,
  countingType?: string,
  clickThroughLookbackWindowDays?: integer,
  viewThroughLookbackWindowDays?: integer,
  tagSnippets: array of {type: string,
  pageFormat?: string,
  globalSiteTag?: string,
  eventSnippet?: string}}
```

## ConversionAuditAnswer

```text
zernio-python/openapi.yaml:2796
{report: ConversionAuditReport,
  networks: array of {key: string,
  name: string,
  setup: string enum=["verified",
  "likely",
  "possible",
  "not-visible",
  "not-firing",
  "configured",
  "missing"],
  leakPct: ['integer',
  'null'],
  loadedBy: ['string',
  'null'] enum=["zernio-tag",
  null]},
  topFixes: array of {title: string,
  why: string,
  points: ['integer',
  'null'],
  compliance: boolean} maxItems=3,
  fixPrompt: string,
  publicReport: oneOf({url: string format="uri",
  scannedAt: string format="date-time"},
  null)}
```

## ConversionAuditMonitor

```text
zernio-python/openapi.yaml:2768
{id: string,
  host: string,
  reportUrl: string,
  score: ['integer',
  'null'],
  grade: ['string',
  'null'],
  scoreHistory: array of {at: string format="date-time",
  score: integer},
  createdAt: string format="date-time",
  lastCheckedAt: ['string',
  'null'] format="date-time",
  nextCheckAt: string format="date-time",
  lastAlertedAt: ['string',
  'null'] format="date-time"}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · BusinessAgentConnectorTool to CommentAutomationLog](113-models.md)

Next · [Version 1 models · ConversionAuditMonitorAnswer to DmButton](115-models.md)
