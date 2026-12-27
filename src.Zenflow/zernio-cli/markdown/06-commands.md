# Commands · commerce:get-collection to connections:list-organization-users

This command reference maps version 2 operations to their arguments and remote routes. The generated definitions supply the spellings. A question mark means optional in the operation definition. The parser requires positionals and mandatory query flags. A required body field can also come from the whole body.

**Key insight** A flag can populate a header, a query or a body. Inspect its location before translating a command into a client call.


```mermaid
flowchart TD
    N0_0["Command"] --> N0_1["Positional arguments and flags"] --> N0_2["Operation name"]
```


```mermaid
flowchart TD
    N0_0["Parsed options"] --> N0_1["Header query and body"] --> N0_2["Remote route"]
```

## commerce:get-collection

```text
GET /v2/stores/{accountId}/collections/{collectionId}
getCollection
Get a collection
zernio-cli/src/commands/operations.gen.ts:406
positional accountId
positional collectionId
```

## commerce:get-product

```text
GET /v2/stores/{accountId}/products/{productId}
getProduct
Get a product with its variants
zernio-cli/src/commands/operations.gen.ts:407
positional accountId
positional productId
```

## commerce:get-product-inventory

```text
GET /v2/stores/{accountId}/products/{productId}/inventory
getProductInventory
Stock of each variant of a product at each location
zernio-cli/src/commands/operations.gen.ts:408
positional accountId
positional productId
```

## commerce:get-store

```text
GET /v2/stores/{accountId}
getStore
A connected store, with what it lets us do and where its owner grants the rest
zernio-cli/src/commands/operations.gen.ts:409
positional accountId
```

## commerce:get-store-catalog-sync

```text
GET /v2/stores/{accountId}/catalog-syncs/{syncId}
getStoreCatalogSync
Get a catalog sync with the state of its last run
zernio-cli/src/commands/operations.gen.ts:410
positional accountId
positional syncId
```

## commerce:get-store-customer

```text
GET /v2/stores/{accountId}/customers/{customerId}
getStoreCustomer
Get a customer
zernio-cli/src/commands/operations.gen.ts:411
positional accountId
positional customerId
```

## commerce:get-store-discount

```text
GET /v2/stores/{accountId}/discounts/{discountId}
getStoreDiscount
Get a discount
zernio-cli/src/commands/operations.gen.ts:412
positional accountId
positional discountId
```

## commerce:get-store-draft-order

```text
GET /v2/stores/{accountId}/draft-orders/{draftOrderId}
getStoreDraftOrder
Get a draft order
zernio-cli/src/commands/operations.gen.ts:413
positional accountId
positional draftOrderId
```

## commerce:get-store-menu

```text
GET /v2/stores/{accountId}/menus/{menuId}
getStoreMenu
Get a navigation menu
zernio-cli/src/commands/operations.gen.ts:414
positional accountId
positional menuId
```

## commerce:get-store-metaobject

```text
GET /v2/stores/{accountId}/metaobjects/{metaobjectId}
getStoreMetaobject
Get a metaobject
zernio-cli/src/commands/operations.gen.ts:415
positional accountId
positional metaobjectId
```

## commerce:get-store-order

```text
GET /v2/stores/{accountId}/orders/{orderId}
getStoreOrder
Get an order with its lines, refunds, fulfillments and attribution
zernio-cli/src/commands/operations.gen.ts:416
positional accountId
positional orderId
```

## commerce:get-store-page

```text
GET /v2/stores/{accountId}/pages/{pageId}
getStorePage
Get a content page
zernio-cli/src/commands/operations.gen.ts:417
positional accountId
positional pageId
```

## commerce:list-collection-metafields

```text
GET /v2/stores/{accountId}/collections/{collectionId}/metafields
listCollectionMetafields
The custom fields of a collection
zernio-cli/src/commands/operations.gen.ts:418
positional accountId
positional collectionId
```

## commerce:list-collections

```text
GET /v2/stores/{accountId}/collections
listCollections
The collections of a store, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:419
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--query?  string in query Text the platform searches collections for.
Paged result  --all
```

## commerce:list-product-metafields

```text
GET /v2/stores/{accountId}/products/{productId}/metafields
listProductMetafields
The custom fields of a product
zernio-cli/src/commands/operations.gen.ts:420
positional accountId
positional productId
```

## commerce:list-products

```text
GET /v2/stores/{accountId}/products
listProducts
The products of a store, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:421
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query
--query?  string in query Text the platform searches products for.
--collectionId?  string in query
Paged result  --all
```

## commerce:list-store-catalog-syncs

```text
GET /v2/stores/{accountId}/catalog-syncs
listStoreCatalogSyncs
The Meta catalogs a store keeps in sync, with the state of each last run
zernio-cli/src/commands/operations.gen.ts:422
positional accountId
```

## commerce:list-store-channels

```text
GET /v2/stores/{accountId}/channels
listStoreChannels
The sales channels a store can publish products and collections to
zernio-cli/src/commands/operations.gen.ts:423
positional accountId
```

## commerce:list-store-customers

```text
GET /v2/stores/{accountId}/customers
listStoreCustomers
The customers of a store, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:424
positional accountId
--limit?  number in query Customers per page, 1 to 50. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--email?  string in query
--phone?  string in query
--search?  string in query
Paged result  --all
```

## commerce:list-store-discounts

```text
GET /v2/stores/{accountId}/discounts
listStoreDiscounts
The discounts of a store, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:425
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--query?  string in query Text the platform searches discounts for.
Paged result  --all
```

## commerce:list-store-locations

```text
GET /v2/stores/{accountId}/locations
listStoreLocations
The locations a store keeps stock at
zernio-cli/src/commands/operations.gen.ts:426
positional accountId
```

## commerce:list-store-markets

```text
GET /v2/stores/{accountId}/markets
listStoreMarkets
The markets a store sells in
zernio-cli/src/commands/operations.gen.ts:427
positional accountId
```

## commerce:list-store-menus

```text
GET /v2/stores/{accountId}/menus
listStoreMenus
The navigation menus of a store
zernio-cli/src/commands/operations.gen.ts:428
positional accountId
```

## commerce:list-store-metaobject-definitions

```text
GET /v2/stores/{accountId}/metaobject-definitions
listStoreMetaobjectDefinitions
The metaobject types a store defines, with their fields
zernio-cli/src/commands/operations.gen.ts:429
positional accountId
```

## commerce:list-store-metaobjects

```text
GET /v2/stores/{accountId}/metaobjects
listStoreMetaobjects
The metaobjects of one type, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:430
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--type  string in query The metaobject type, as GET .../metaobject-definitions lists it.
Paged result  --all
```

## commerce:list-store-orders

```text
GET /v2/stores/{accountId}/orders
listStoreOrders
The orders of a store, newest first (newest change first with updatedAfter)
zernio-cli/src/commands/operations.gen.ts:431
positional accountId
--limit?  number in query Orders per page, 1 to 25. Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--createdAfter?  string in query
--createdBefore?  string in query
--updatedAfter?  string in query
--customerId?  string in query
--email?  string in query
--number?  string in query
Paged result  --all
```

## commerce:list-store-pages

```text
GET /v2/stores/{accountId}/pages
listStorePages
The content pages of a store, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:432
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--query?  string in query Text the platform searches pages for.
Paged result  --all
```

## commerce:list-store-price-lists

```text
GET /v2/stores/{accountId}/price-lists
listStorePriceLists
The price lists of a store, each in its own currency
zernio-cli/src/commands/operations.gen.ts:433
positional accountId
```

## commerce:list-store-redirects

```text
GET /v2/stores/{accountId}/redirects
listStoreRedirects
The URL redirects of a store, in the order the platform pages them
zernio-cli/src/commands/operations.gen.ts:434
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--query?  string in query Text the platform searches redirects for.
Paged result  --all
```

## commerce:remove-product-images

```text
DELETE /v2/stores/{accountId}/products/{productId}/images
removeProductImages
Remove images from a product
zernio-cli/src/commands/operations.gen.ts:435
positional accountId
positional productId
--imageIds  string-array in body
Raw body flag --body
```

## commerce:reorder-collection-products

```text
POST /v2/stores/{accountId}/collections/{collectionId}/reorder
reorderCollectionProducts
Move products of a manually sorted collection to 0-based positions
zernio-cli/src/commands/operations.gen.ts:436
positional accountId
positional collectionId
--moves  json in body
Raw body flag --body
```

## commerce:reorder-product-images

```text
POST /v2/stores/{accountId}/products/{productId}/images/reorder
reorderProductImages
Put the images of a product in the given order
zernio-cli/src/commands/operations.gen.ts:437
positional accountId
positional productId
--imageIds  string-array in body
Raw body flag --body
```

## commerce:replace-store-menu

```text
PATCH /v2/stores/{accountId}/menus/{menuId}
replaceStoreMenu
Replace the title and the whole item tree of a menu
zernio-cli/src/commands/operations.gen.ts:438
positional accountId
positional menuId
--title  string in body
--handle?  string in body
--items  json in body The whole item tree; each item nests its own items.
Raw body flag --body
```

## commerce:run-store-catalog-sync

```text
POST /v2/stores/{accountId}/catalog-syncs/{syncId}/run
runStoreCatalogSync
Run a catalog sync now; answers its job
zernio-cli/src/commands/operations.gen.ts:439
positional accountId
positional syncId
--idempotency-key?  string in header
Job operation  --wait
```

## commerce:send-store-draft-order-invoice

```text
POST /v2/stores/{accountId}/draft-orders/{draftOrderId}/invoice
sendStoreDraftOrderInvoice
Email the checkout link of a draft order to the customer
zernio-cli/src/commands/operations.gen.ts:440
positional accountId
positional draftOrderId
--idempotency-key?  string in header
--to?  string in body
--subject?  string in body
--customMessage?  string in body
Raw body flag --body
```

## commerce:set-collection-metafields

```text
PATCH /v2/stores/{accountId}/collections/{collectionId}/metafields
setCollectionMetafields
Write custom fields of a collection, creating or replacing each by namespace and key
zernio-cli/src/commands/operations.gen.ts:441
positional accountId
positional collectionId
--metafields  json in body
Raw body flag --body
```

## commerce:set-product-metafields

```text
PATCH /v2/stores/{accountId}/products/{productId}/metafields
setProductMetafields
Write custom fields of a product, creating or replacing each by namespace and key
zernio-cli/src/commands/operations.gen.ts:442
positional accountId
positional productId
--metafields  json in body
Raw body flag --body
```

## commerce:set-store-discount-state

```text
POST /v2/stores/{accountId}/discounts/{discountId}/state
setStoreDiscountState
Activate a discount or deactivate it
zernio-cli/src/commands/operations.gen.ts:443
positional accountId
positional discountId
--active  boolean in body
Raw body flag --body
```

## commerce:set-store-price-list-prices

```text
PATCH /v2/stores/{accountId}/price-lists/{priceListId}/prices
setStorePriceListPrices
Set fixed prices of variants in a price list
zernio-cli/src/commands/operations.gen.ts:444
positional accountId
positional priceListId
--prices  json in body
Raw body flag --body
```

## commerce:update-collection

```text
PATCH /v2/stores/{accountId}/collections/{collectionId}
updateCollection
Change the fields of a collection
zernio-cli/src/commands/operations.gen.ts:445
positional accountId
positional collectionId
--title?  string in body
--descriptionHtml?  string in body
--handle?  string in body
--sortOrder?  string in body
--seo?  json in body
--image?  json in body
Raw body flag --body
```

## commerce:update-product

```text
PATCH /v2/stores/{accountId}/products/{productId}
updateProduct
Change the fields of a product
zernio-cli/src/commands/operations.gen.ts:446
positional accountId
positional productId
--title?  string in body
--descriptionHtml?  string in body
--handle?  string in body
--vendor?  string in body
--productType?  string in body
--tags?  string-array in body
--seo?  json in body
Raw body flag --body
```

## commerce:update-store-discount

```text
PATCH /v2/stores/{accountId}/discounts/{discountId}
updateStoreDiscount
Change the fields of a discount
zernio-cli/src/commands/operations.gen.ts:447
positional accountId
positional discountId
--title?  string in body
--code?  string in body
--percentage?  number in body
--amount?  json in body
--appliesOnEachItem?  boolean in body
--minimumSubtotal?  json in body
--minimumQuantity?  json in body
--usageLimit?  json in body
--oncePerCustomer?  boolean in body
--startsAt?  string in body
--endsAt?  json in body
Raw body flag --body
```

## commerce:update-store-metaobject

```text
PATCH /v2/stores/{accountId}/metaobjects/{metaobjectId}
updateStoreMetaobject
Write fields of a metaobject and optionally its handle
zernio-cli/src/commands/operations.gen.ts:448
positional accountId
positional metaobjectId
--handle?  string in body
--fields  json in body
Raw body flag --body
```

## commerce:update-store-order

```text
PATCH /v2/stores/{accountId}/orders/{orderId}
updateStoreOrder
Change the shipping address of an order
zernio-cli/src/commands/operations.gen.ts:449
positional accountId
positional orderId
--shippingAddress  json in body
Raw body flag --body
```

## commerce:update-store-page

```text
PATCH /v2/stores/{accountId}/pages/{pageId}
updateStorePage
Change the fields of a content page
zernio-cli/src/commands/operations.gen.ts:450
positional accountId
positional pageId
--title?  string in body
--handle?  string in body
--bodyHtml?  string in body
--isPublished?  boolean in body
Raw body flag --body
```

## commerce:update-store-redirect

```text
PATCH /v2/stores/{accountId}/redirects/{redirectId}
updateStoreRedirect
Change the path or the target of a redirect
zernio-cli/src/commands/operations.gen.ts:451
positional accountId
positional redirectId
--path?  string in body
--target?  string in body
Raw body flag --body
```

## commerce:update-variant-prices

```text
PATCH /v2/stores/{accountId}/products/{productId}/variants
updateVariantPrices
Change the price or compare-at price of variants of a product
zernio-cli/src/commands/operations.gen.ts:452
positional accountId
positional productId
--variants  json in body
Raw body flag --body
```

## commerce:upsert-store-marketing-activity

```text
PATCH /v2/stores/{accountId}/marketing-activities/{remoteId}
upsertStoreMarketingActivity
Create or replace the marketing activity a store shows for your remote id
zernio-cli/src/commands/operations.gen.ts:453
positional accountId
positional remoteId
--title  string in body
--url  string in body
--previewImageUrl?  string in body
--utm?  json in body
--tactic  string in body
--channel  string in body
--status  string in body
--budget?  json in body
--adSpend?  json in body
--startedAt?  string in body
--endedAt?  string in body
Raw body flag --body
```

## commerce:validate-store-order-edit

```text
POST /v2/stores/{accountId}/orders/{orderId}/edits/validations
validateStoreOrderEdit
Preview an order edit: the new lines and totals and what the customer would owe, without editing
zernio-cli/src/commands/operations.gen.ts:454
positional accountId
positional orderId
--add?  json in body Variants to add to the order.
--quantities?  json in body New quantities of existing lines; 0 removes the line.
Raw body flag --body
```

## commerce:validate-store-order-refund

```text
POST /v2/stores/{accountId}/orders/{orderId}/refunds/validations
validateStoreOrderRefund
Preview a refund: what it pays back and to which payment, without refunding
zernio-cli/src/commands/operations.gen.ts:455
positional accountId
positional orderId
--lineItems?  json in body
--shipping?  json in body Refund the full shipping, or an amount of it.
--amount?  json in body
--currency?  string in body
Raw body flag --body
```

## connected-apps:delete

```text
DELETE /v2/connected-apps/{clientId}
deleteConnectedApp
Revoke every token and pending code of an app you authorized
zernio-cli/src/commands/operations.gen.ts:456
positional clientId
```

## connected-apps:list

```text
GET /v2/connected-apps
listConnectedApps
List up to 100 AI assistants and apps you authorized that still hold a live token, most recently active first
zernio-cli/src/commands/operations.gen.ts:457
```

## connections:complete

```text
POST /v2/connections/{connectionId}/complete
completeConnection
Connect the options picked on a connection awaiting selection
zernio-cli/src/commands/operations.gen.ts:458
positional connectionId
--optionIds  string-array in body The ids of the options to connect, from `options` of the connection. One account is connected per option.
Raw body flag --body
```

## connections:connect-imap-mailbox

```text
POST /v2/connections/imap
connectImapMailbox
Connect an IMAP and SMTP mailbox with its password, or check it first with dryRun. A reconnect answers 200. 30 attempts…
zernio-cli/src/commands/operations.gen.ts:459
--profileId  string in body
--email  string in body
--name?  string in body
--password?  string in body The mailbox password, when discovery finds the servers. Or imap.password.
--imap?  json in body
--smtp?  json in body
--identities?  json in body Addresses the mailbox may send from (aliases).
--dryRun?  boolean in body Check the login and the servers, and save nothing.
--allowSelfSignedCertificate?  boolean in body
--reconnectAccountId?  string in body
--googleAppPassword?  boolean in body Gmail with an app password, for a Google mailbox whose admin blocks Google sign-in.
Raw body flag --body
```

## connections:create

```text
POST /v2/connections
createConnection
Connect an account
zernio-cli/src/commands/operations.gen.ts:460
--platform?  string in body
--profileId?  string in body
--apiKey?  string in body
--identifier?  string in body
--appPassword?  string in body
--advertiserId?  string in body
--name?  string in body With fromOrgConnectionId: the account's display name. Defaults to the name the organization has for the mailbox.
--url?  string in body The https URL Zernio POSTs the conversions to. It must resolve to a public address and answer 2xx without redirecting.
--headers?  json in body Headers sent with every request, such as `Authorization: Bearer <token>` or `X-Api-Key`. Stored encrypted. Up to 10.
--signingSecret?  string in body The secret every request is signed with (Standard Webhooks): `whsec_` and 24 to 64 base64 bytes. Required here, since this response does not return a secret.
--accountSid?  string in body
--authToken?  string in body
--programId?  string in body
--eventTypeId?  string in body
--trackerId?  string in body
--partnerId?  string in body
--apiToken?  string in body
--adAccountIds?  string-array in body The ad accounts to connect, up to 25: act_<digits> for metaads, digits for linkedinads. Leave it out to connect every ad account the login reaches. Not accepted for pinterestads.
--outbrainMarketerId?  string in body
--criteoPartnerId?  string in body
--accessToken?  string in body An Admin API access token of the store, to connect at once.
--spotifyConnectionId?  string in body
--quoraAccountId?  string in body
--nextdoorPixelId?  string in body
--advertisableEid?  string in body
--pixelEid?  string in body
--taboolaAccountId?  string in body
--clientId?  string in body
--clientSecret?  string in body
--channelId?  string in body
--channelSecret?  string in body
--appId?  string in body
--appSecret?  string in body
--displayName?  string in body
--chatId?  string in body The chat or channel id (-100...) or @username of a channel or group where the Zernio bot is an admin.
--eventKey?  string in body
--campaignApiKey?  string in body
--accountId?  string in body The posting account whose login the ads connection uses: Facebook or Instagram for metaads, LinkedIn for linkedinads, Pinterest for pinterestads. Required when the profile has several and none of them already carries its ads connection.
--reportKey?  string in body
--reconnectAccountId?  string in body A mailbox account of the profile to connect again. A Google or Microsoft mailbox opens its provider sign-in at once.
--site?  string in body
--redirectUrl?  string in body Where the user lands after the platform login, with `connected`, `accountId` and `username`, or `error` and `error_message`, added to it.
--scopes?  string-array in body The areas to ask for. Required for google and microsoft; leave it out elsewhere to ask for every permission.
--oauthAppId?  string in body One of your own OAuth apps for this platform. The login runs on it, under your brand, with the scope areas the app enables, and the account keeps using it. Not for ads, Instagram through Facebook Login or WhatsApp by login.
--fromAccountId?  string in body Google Business only: a Google Business account of the team whose Google login manages the location. The new account is connected at once from that login, with no redirect.
--locationId?  string in body With fromAccountId: the location to connect, an id GET /v2/accounts/{fromAccountId}/destinations lists.
--googleAccountId?  string in body With fromAccountId: the googleAccountId the destination list gave the location. Without it every Google account of the login is searched.
--fromOrgConnectionId?  string in body Google and Microsoft only: an active organization connection of the team on this profile and platform. The mailbox connects at once from the admin's grant, with no login.
--email?  string in body With fromOrgConnectionId: the mailbox to add, an address in the organization that its allowlist lets in.
--wabaId?  string in body
--phoneNumberId?  string in body
--pin?  string in body
--code?  string in body WhatsApp only: the code Meta's JavaScript SDK hands back when the user finishes Embedded Signup on your page (launched with the appId and configId of GET /v2/connections/whatsapp/sdk-config). The number connects at once.
--isCoexistence?  boolean in body With code: true when the user kept the number on the WhatsApp Business app.
--expectedPhoneNumber?  string in body With code: the number the user meant to connect, checked before anything is written.
--loginMethod?  string in body Instagram only: facebook_login opens the Facebook login and ends awaiting_selection with the Instagram professional accounts linked to its Pages, to complete with the ones picked. Defaults to instagram_login. An account connected through F…
--region?  string in body Amazon Ads only: the region whose consent page the login opens on. Defaults to NA.
--access?  string in body Amazon Ads only: ads_read stores the connection read-only, and Zernio refuses every ad write on it. Defaults to ads.
--environment?  string in body Salesforce only: the org to sign in to. Defaults to production.
--siteUrl?  string in body
--username?  string in body
--applicationPassword?  string in body
--siteToken?  string in body
--shop?  string in body The store domain, your-store.myshopify.com.
--loginMode?  string in body Meta Ads only: opens Facebook Login for Business, with its own business token. Left out, Meta Ads connects at once from the Facebook or Instagram account of the profile.
--pageId?  string in body With loginMode business: the Facebook Page the connection uses.
--permissionLevel?  string in body With loginMode business: advertise asks to manage campaigns only, without full control of the ad accounts. Defaults to full.
--identityProvider?  string in body Microsoft Ads only: google opens the login for users who sign in to Microsoft Advertising with Google. Defaults to microsoft.
--pixelId?  string in body
Raw body flag --body
```

## connections:create-code

```text
POST /v2/connections/{connectionId}/code
createConnectionCode
Connect the account of a login you intercepted yourself, from the authorization code and state its redirect carried
zernio-cli/src/commands/operations.gen.ts:461
positional connectionId
--code  string in body The authorization code the platform added to the redirect of authUrl, for a login you intercept yourself (a native app or a web view).
--state  string in body The state the platform returned on that same redirect, unchanged (on X it carries the PKCE verifier).
Raw body flag --body
```

## connections:create-domain

```text
POST /v2/connections/domains
createConnectionDomain
Add the domain your connect links open on; it answers the DNS records to add, then POST /connections/domains/{domainId}…
zernio-cli/src/commands/operations.gen.ts:462
--hostname  string in body The subdomain your users open connect links on, such as connect.example.com.
Raw body flag --body
```

## connections:create-domain-check

```text
POST /v2/connections/domains/{domainId}/checks
createConnectionDomainCheck
Check the DNS records of a connect domain now and answer its new status
zernio-cli/src/commands/operations.gen.ts:463
positional domainId
```

## connections:create-invite

```text
POST /v2/connections/invites
createConnectionInvite
Create a link for someone else to connect their account to a profile
zernio-cli/src/commands/operations.gen.ts:464
--profileId  string in body
--platform  string in body
--accountId?  string in body An account of the platform on the profile, to reconnect it instead of adding one.
--loginMethod?  string in body Instagram only: the login the invited person goes through.
--expiresInDays?  number in body
Raw body flag --body
```

## connections:create-oauth-app

```text
POST /v2/connections/oauth-apps
createOAuthApp
Add your own app on a platform
zernio-cli/src/commands/operations.gen.ts:465
--label  string in body
--clientSecret  string in body
--metaAppId?  string in body
--metaAppSecret?  string in body
--slackSigningSecret?  string in body
--scopeAreas?  string-array in body
--callbackOnConnectDomain?  boolean in body Put the OAuth callback on your active connect domain, so the provider can verify your brand. Defaults to false. Allow the new redirectUri in the provider console first, since the keys are checked against it.
--platform  string in body
--clientId  string in body
Raw body flag --body
```

## connections:create-oauth-app-check

```text
POST /v2/connections/oauth-apps/{appId}/checks
createOAuthAppCheck
Check the keys of one of your own apps live at its platform
zernio-cli/src/commands/operations.gen.ts:466
positional appId
```

## connections:create-organization

```text
POST /v2/connections/organizations
createConnectionOrganization
Start an organization connection; its setup says what the admin does once, then mailboxes connect from it with no login
zernio-cli/src/commands/operations.gen.ts:467
--provider?  string in body
--profileId?  string in body The profile the mailboxes added from the organization join.
--scopes?  string-array in body The areas every mailbox of the organization opens to Zernio.
--allowedEmails?  string-array in body Addresses or @domain entries that may be added as mailboxes. Leave it out to allow every mailbox of the organization.
--domain?  string in body The Google Workspace primary domain.
--adminEmail?  string in body A super admin of the domain, needed to list its users.
--redirectUrl?  string in body Where the admin lands after the consent, with orgConnectionId and status added to it.
Raw body flag --body
```

## connections:create-organization-check

```text
POST /v2/connections/organizations/{orgConnectionId}/checks
createConnectionOrganizationCheck
Check the admin's grant now and activate the organization connection; 409 org_grant_incomplete says what is missing
zernio-cli/src/commands/operations.gen.ts:468
positional orgConnectionId
--email?  string in body Google only: any mailbox in the delegated domain, to check the delegation with.
Raw body flag --body
```

## connections:delete-domain

```text
DELETE /v2/connections/domains/{domainId}
deleteConnectionDomain
Remove a connect domain; new connect links open on Zernio again
zernio-cli/src/commands/operations.gen.ts:469
positional domainId
```

## connections:delete-invite

```text
DELETE /v2/connections/invites/{inviteId}
deleteConnectionInvite
Revoke an invite link nobody has used yet
zernio-cli/src/commands/operations.gen.ts:470
positional inviteId
```

## connections:delete-oauth-app

```text
DELETE /v2/connections/oauth-apps/{appId}
deleteOAuthApp
Remove one of your own apps, disconnecting the accounts connected through it
zernio-cli/src/commands/operations.gen.ts:471
positional appId
--confirm?  boolean in query Required when accounts are connected through the app: they are disconnected. Without it the answer is 409 with the number of accounts.
```

## connections:delete-organization

```text
DELETE /v2/connections/organizations/{orgConnectionId}
deleteConnectionOrganization
Remove an organization connection; the mailboxes added from it stop getting tokens
zernio-cli/src/commands/operations.gen.ts:472
positional orgConnectionId
```

## connections:discover-imap-settings

```text
POST /v2/connections/imap/discovery
discoverImapSettings
The mail servers, provider and setup steps for an address, before anyone types a password. Gmail and Microsoft addresse…
zernio-cli/src/commands/operations.gen.ts:473
--email  string in body
Raw body flag --body
```

## connections:get

```text
GET /v2/connections/{connectionId}
getConnection
Get the state of a connection
zernio-cli/src/commands/operations.gen.ts:474
positional connectionId
```

## connections:get-domain

```text
GET /v2/connections/domains/{domainId}
getConnectionDomain
Get a connect domain with its status and DNS records
zernio-cli/src/commands/operations.gen.ts:475
positional domainId
```

## connections:get-invite

```text
GET /v2/connections/invites/{inviteId}
getConnectionInvite
Get an invite link and whether it was used
zernio-cli/src/commands/operations.gen.ts:476
positional inviteId
```

## connections:get-oauth-app

```text
GET /v2/connections/oauth-apps/{appId}
getOAuthApp
Get one of your own apps
zernio-cli/src/commands/operations.gen.ts:477
positional appId
```

## connections:get-organization

```text
GET /v2/connections/organizations/{orgConnectionId}
getConnectionOrganization
Get an organization connection with its status and setup
zernio-cli/src/commands/operations.gen.ts:478
positional orgConnectionId
```

## connections:get-settings

```text
GET /v2/connections/settings
getConnectionSettings
Get the settings of the hosted connect flow
zernio-cli/src/commands/operations.gen.ts:479
```

## connections:get-we-chat-ip-allowlist

```text
GET /v2/connections/wechat/ip-allowlist
getWeChatIpAllowlist
The addresses to add to the IP allowlist of a WeChat official account before connecting it with its App ID and secret
zernio-cli/src/commands/operations.gen.ts:480
```

## connections:get-whatsapp-sdk-config

```text
GET /v2/connections/whatsapp/sdk-config
getWhatsAppSdkConfig
The Meta app id and Embedded Signup configuration id to run WhatsApp Embedded Signup on your own page, then send its co…
zernio-cli/src/commands/operations.gen.ts:481
```

## connections:list-domains

```text
GET /v2/connections/domains
listConnectionDomains
List the domains your connect links open on, under your brand
zernio-cli/src/commands/operations.gen.ts:482
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## connections:list-invites

```text
GET /v2/connections/invites
listConnectionInvites
List the links you sent for someone else to connect their account
zernio-cli/src/commands/operations.gen.ts:483
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
Paged result  --all
```

## connections:list-oauth-apps

```text
GET /v2/connections/oauth-apps
listOAuthApps
List your own apps used to connect accounts under your brand
zernio-cli/src/commands/operations.gen.ts:484
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## connections:list-organization-users

```text
GET /v2/connections/organizations/{orgConnectionId}/users
listConnectionOrganizationUsers
List the users of an active organization, live, with which the allowlist lets in and which are added
zernio-cli/src/commands/operations.gen.ts:485
positional orgConnectionId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · business-agent:test-message to commerce:edit-store-order](05-commands.md)

Next · [Commands · connections:list-organizations to creators:list-campaign-submissions](07-commands.md)
