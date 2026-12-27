# Version 1 · Blogs

The Blogs group contains 10 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Blogs operation"]
```


```mermaid
flowchart TD
    N0_0["listBlogs"] --> N0_1["Success 200"]
    N1_0["Other responses for listBlogs"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listBlogs

```text
GET /v1/accounts/{accountId}/blogs
Security  bearerAuth
List blogs
Lists blogs on the connected account. Supported on Shopify (`shopify`), WordPress (`wordpress`), Wix (`wix`) and Webflow (`webflow`).
Source  zernio-python/openapi.yaml:140805
path accountId  string
query limit?  integer default=20 minimum=1 maximum=50
query cursor?  string
200  application/json {platform?: string enum=["shopify", "wordpress", "wix", "webflow"], blogs?: array of Blog, nextCursor?: ['string', 'null']}  Blogs listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found).
405    Platform does not support listing blogs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error.
```

## createBlog

```text
POST /v1/accounts/{accountId}/blogs
Security  bearerAuth
Create a blog
Creates a blog on the connected store. The platform generates the URL
`handle` from the title when omitted.
Source  zernio-python/openapi.yaml:140853
path accountId  string
body  application/json {title: string minLength=1, handle?: string minLength=1}
201  application/json {platform?: string enum=["shopify"], blog?: Blog}  Blog created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the Shopify account to restore access.
404    Account not found or not accessible (code account_not_found).
405    Platform does not support creating blogs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by Shopify. Retry later.
```

## getBlog

```text
GET /v1/accounts/{accountId}/blogs/{blogId}
Security  bearerAuth
Get a blog
Fetches a single blog. Use the platform-native `blogId` returned by
`GET /v1/accounts/{accountId}/blogs`: a Shopify numeric blog id, the
WordPress.com numeric site id, or `1` for a self-hosted WordPress or a
Wix site. That `1` is scoped to its connected account.
Source  zernio-python/openapi.yaml:140900
path accountId  string
path blogId  string
200  application/json {platform?: string enum=["shopify", "wordpress", "wix", "webflow"], blog?: Blog}  Blog fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found), or blog not found (code blog_not_found).
405    Platform does not support fetching a blog.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error.
```

## updateBlog

```text
PATCH /v1/accounts/{accountId}/blogs/{blogId}
Security  bearerAuth
Update a blog
Partial-updates a blog. Send any subset of `title` and `handle`; at
least one field is required (an empty body returns 400).
Source  zernio-python/openapi.yaml:140937
path accountId  string
path blogId  string
body  application/json {title?: string minLength=1, handle?: string minLength=1}
200  application/json {platform?: string enum=["shopify"], blog?: Blog}  Blog updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the Shopify account to restore access.
404    Account not found or not accessible (code account_not_found), or blog not found (code blog_not_found).
405    Platform does not support updating a blog.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by Shopify. Retry later.
```

## deleteBlog

```text
DELETE /v1/accounts/{accountId}/blogs/{blogId}
Security  bearerAuth
Delete a blog
Deletes the blog AND every article in it. The delete happens on the
platform and is permanent; Zernio stores nothing to restore it from.
Source  zernio-python/openapi.yaml:140984
path accountId  string
path blogId  string
204    Blog deleted (no content).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the Shopify account to restore access.
404    Account not found or not accessible (code account_not_found), or blog not found (code blog_not_found).
405    Platform does not support deleting a blog.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited, either by Zernio or by Shopify. Retry later.
```

## listBlogArticles

```text
GET /v1/accounts/{accountId}/blogs/{blogId}/articles
Security  bearerAuth
List blog articles
Lists the articles of a blog. Supported on Shopify (`shopify`), WordPress (`wordpress`), Wix (`wix`) and Webflow (`webflow`).
Source  zernio-python/openapi.yaml:141014
path accountId  string
path blogId  string
query limit?  integer default=20 minimum=1 maximum=50
query cursor?  string
query handle?  string minLength=1 maxLength=255
200  application/json {platform?: string enum=["shopify", "wordpress", "wix", "webflow"], articles?: array of BlogArticle, nextCursor?: ['string', 'null']}  Articles listed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found), or blog not found (code blog_not_found).
405    Platform does not support listing articles.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error.
```

## createBlogArticle

```text
POST /v1/accounts/{accountId}/blogs/{blogId}/articles
Security  bearerAuth
Create a blog article
Creates an article on the blog. Supported on Shopify (`shopify`), WordPress (`wordpress`), Wix (`wix`) and Webflow (`webflow`).
Source  zernio-python/openapi.yaml:141070
path accountId  string
path blogId  string
header Idempotency-Key?  string maxLength=255
body  application/json {title: string minLength=1, bodyHtml?: string, handle?: string, tags?: array of string minLength=1 maxItems=100, author?: string, excerpt?: string, image?: {url: string format="uri", altText?: string}, seo?: {title?: string, description?: string}, isPublished?: boolean, publishDate?: string format="date-time", fieldData?: object}
201  application/json {platform?: string enum=["shopify", "wordpress", "wix", "webflow"], article?: BlogArticle}  Article created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found), or blog not found (code blog_not_found).
405    Platform does not support creating articles.
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error. Article mutations are not blindly retried.
```

## getBlogArticle

```text
GET /v1/accounts/{accountId}/blogs/{blogId}/articles/{articleId}
Security  bearerAuth
Get a blog article
Fetches a single article. An article addressed through a blog it does
not belong to is a 404 (code blog_article_not_found).
Source  zernio-python/openapi.yaml:141177
path accountId  string
path blogId  string
path articleId  string
200  application/json {platform?: string enum=["shopify", "wordpress", "wix", "webflow"], article?: BlogArticle}  Article fetched
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found), blog not found (code blog_not_found), or article not found (code blog_article_not_found).
405    Platform does not support fetching an article.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error.
```

## updateBlogArticle

```text
PATCH /v1/accounts/{accountId}/blogs/{blogId}/articles/{articleId}
Security  bearerAuth
Update a blog article
Partial-updates an article. Supported on Shopify (`shopify`), WordPress (`wordpress`), Wix (`wix`) and Webflow (`webflow`).
Source  zernio-python/openapi.yaml:141217
path accountId  string
path blogId  string
path articleId  string
body  application/json {title?: string minLength=1, bodyHtml?: string, handle?: string, tags?: array of string minLength=1 maxItems=100, author?: string, excerpt?: string, image?: {url: string format="uri", altText?: string}, seo?: {title?: string, description?: string}, isPublished?: boolean, publishDate?: string format="date-time", fieldData?: object}
200  application/json {platform?: string enum=["shopify", "wordpress", "wix", "webflow"], article?: BlogArticle}  Article updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found), blog not found (code blog_not_found), or article not found (code blog_article_not_found).
405    Platform does not support updating an article.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error. Article mutations are not blindly retried.
```

## deleteBlogArticle

```text
DELETE /v1/accounts/{accountId}/blogs/{blogId}/articles/{articleId}
Security  bearerAuth
Delete a blog article
Deletes the article. The delete happens on the platform and is permanent; Zernio stores nothing to restore it from.
Source  zernio-python/openapi.yaml:141299
path accountId  string
path blogId  string
path articleId  string
204    Article deleted (no content).
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The platform rejected the request (code insufficient_permissions); reconnect the account or restore the WordPress user capabilities.
404    Account not found or not accessible (code account_not_found), blog not found (code blog_not_found), or article not found (code blog_article_not_found).
405    Platform does not support deleting an article.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Rate limited by Zernio or the connected platform. Retry later.
502    The connected platform returned an unclassified upstream error. Article deletion is not blindly retried.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Automations](20-automations.md)

Next · [Version 1 · Branded Calling](22-branded-calling.md)
