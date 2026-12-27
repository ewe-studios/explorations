# Version 1 · Ad Library

The Ad Library group contains 1 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ad Library operation"]
```


```mermaid
flowchart TD
    N0_0["searchAdLibrary"] --> N0_1["Success 200"]
    N1_0["Other responses for searchAdLibrary"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## searchAdLibrary

```text
GET /v1/ads/library
Security  bearerAuth
Search the public Ad Library
Searches Meta's or LinkedIn's public Ad Library to see what ads other advertisers run, for competitor and market research.
Source  zernio-python/openapi.yaml:128919
query platform?  string enum=["meta", "linkedin"]
query accountId?  string
query q?  string maxLength=100
query pageIds?  string
query advertiser?  string maxLength=100
query countries?  string
query adType?  string enum=["ALL", "POLITICAL_AND_ISSUE_ADS", "HOUSING_ADS", "EMPLOYMENT_ADS", "FINANCIAL_PRODUCTS_AND_SERVICES_ADS"] default="ALL"
query status?  string enum=["ACTIVE", "INACTIVE", "ALL"] default="ACTIVE"
query platforms?  string
query mediaType?  string enum=["ALL", "IMAGE", "MEME", "VIDEO", "NONE"]
query languages?  string
query since?  string format="date"
query until?  string format="date"
query searchType?  string enum=["KEYWORD_UNORDERED", "KEYWORD_EXACT_PHRASE"] default="KEYWORD_UNORDERED"
query fields?  string
query includeMedia?  boolean default=false
query limit?  integer default=25 minimum=1 maximum=100
query after?  string
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
200  application/json {platform: string enum=["meta", "linkedin"], data: array of object, paging: {after?: ['string', 'null'], total?: integer}}  Archived ads (raw platform shape)
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing), or `payment_required`: the billing owner has no payment method on file and no legacy paid plan. Searches are free; the card keeps the shared archive quota for real accounts.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
501    Only supported on Meta and LinkedIn accounts
503    Meta's Ad Library is unavailable on Zernio's side (`PLATFORM_DISABLED`); LinkedIn searches are unaffected.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ad Insights](15-ad-insights.md)

Next · [Version 1 · Ad Rules](17-ad-rules.md)
