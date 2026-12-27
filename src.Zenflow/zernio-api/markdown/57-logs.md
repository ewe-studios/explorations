# Version 1 · Logs

The Logs group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Logs operation"]
```


```mermaid
flowchart TD
    N0_0["exportLogs"] --> N0_1["Success 200"]
    N1_0["Other responses for exportLogs"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## exportLogs

```text
GET /v1/logs/export
Security  bearerAuth
Export activity logs
Downloads the logs matching the filters as one file, up to 5,000 rows, newest first. `format` picks NDJSON (one JSON log per line, the default), CSV or a JSON array. The response carries `Content-Disposition: attachment` with a `logs-<timestamp>.<ext>` filename.
Source  zernio-python/openapi.yaml:78790
query format?  string enum=["ndjson", "csv", "json"] default="ndjson"
query type?  string default="all"
query status?  string
query platform?  string
query search?  string
query days?  integer default=7 minimum=1 maximum=90
query from?  string format="date-time"
query to?  string format="date-time"
query route?  string
query error?  string
query accountId?  string
query statusCode?  string
query apiKeyId?  string
query includeReadReceipts?  boolean default=false
200  application/x-ndjson string or text/csv string or application/json array of object  The log file, with `Content-Disposition` set to an attachment.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLogFacets

```text
GET /v1/logs/facets
Security  bearerAuth
Count activity logs by field value
Counts the logs of the last `days` days per value of each filter of `GET /v1/logs` (status, type, platform, route, account, error, status code, API key), across every log type, with readable names for the accounts and API keys counted. Use the values to build `GET /v1/logs` filters.
Source  zernio-python/openapi.yaml:78914
query days?  integer default=7 minimum=1 maximum=90
query from?  string format="date-time"
query search?  string
query includeReadReceipts?  boolean default=false
200  application/json {facets: {status: object, type: object, platform: object, route: object, routeTotal: integer, account: object, accountTotal: integer, error: object, errorTotal: integer, statusCode: object, apiKey: object, apiKeyTotal: integer}, accountLabels: object, apiKeyLabels: object}  Log counts per field value
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLogHistogram

```text
GET /v1/logs/histogram
Security  bearerAuth
Count activity logs over time
The logs matching the filters in time buckets of `bucketSeconds`, oldest first, with how many failed.
Source  zernio-python/openapi.yaml:78993
query type?  string default="all"
query status?  string
query platform?  string
query days?  integer default=7 minimum=1 maximum=90
query bucketSeconds?  integer default=3600 minimum=60
query from?  string format="date-time"
query to?  string format="date-time"
query route?  string
query error?  string
query accountId?  string
query statusCode?  string
query apiKeyId?  string
query includeReadReceipts?  boolean default=false
200  application/json {buckets: array of LogHistogramBucket}  Log counts per bucket
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listLogs

```text
GET /v1/logs
Security  bearerAuth
List activity logs
Unified logs endpoint. Returns logs for publishing, connections, webhooks, and messaging.
Filter by type, platform, status, and time range. Logs are retained for 90 days.
Legacy query aliases remain accepted: `account_id` for `accountId`, `request_id` for `requestId`,
`status_code` for `statusCode`, `api_key_id` for `apiKeyId`, and `include_read_receipts` for `includeReadReceipts`.
Source  zernio-python/openapi.yaml:79101
query type?  string enum=["all", "publishing", "connections", "webhooks", "messaging", "workflow_event", "api_request"] default="publishing"
query status?  string enum=["success", "failed", "pending", "skipped", "all"]
query platform?  string enum=["tiktok", "instagram", "whatsapp", "facebook", "youtube", "linkedin", "twitter", "threads", "pinterest", "reddit", "bluesky", "googlebusiness", "googlechat", "telegram", "snapchat", "discord", "slack", "shopify", "wordpress", "wix", "webflow", "webhook", "linkedinads", "metaads", "pinterestads", "tiktokads", "xads", "googleads", "openaiads", "redditads", "microsoftads", "dv360ads", "sms", "phone", "rcs", "imessage", "whopads", "applovinads", "snapchatads", "taboolaads", "outbrainads", "criteoads", "spotifyads", "quoraads", "nextdoorads", "adrollads", "klaviyo", "attentive", "mailchimp", "kit", "customendpoint", "impact", "awin", "hubspot", "salesforce", "gohighlevel", "googleanalytics", "line", "wechat", "googletagmanager", "googlesearchconsole", "stripe", "paddle", "chargebee", "revenuecat", "campaignmanager360", "tradedeskads", "tradedeskdsp", "appleads", "amazonads", "google", "microsoft", "imap", "all"]
query action?  string
query search?  string
query days?  integer default=90 minimum=1 maximum=90
query limit?  integer default=50 minimum=1 maximum=100
query skip?  integer default=0 minimum=0
query accountId?  string
query event?  string
query requestId?  string
query from?  string format="date-time"
query to?  string format="date-time"
query statusCode?  integer
query apiKeyId?  string
query profileId?  string
query includeReadReceipts?  boolean default=false
200  application/json {logs?: array of {type?: string, action?: string, user_id?: string, platform?: string, account_id?: string, profile_id?: string, operation_id?: string, status?: string enum=["success", "failed", "pending", "skipped"], status_code?: integer, error_message?: string, error_code?: string, duration_ms?: integer, endpoint?: string, request_body?: string, response_body?: string, created_at?: string format="date-time", metadata?: string, request_id?: string, api_key_id?: string, method?: string, path?: string, ip_address?: string, user_agent?: string}, pagination?: {total?: integer, limit?: integer, skip?: integer, pages?: integer, hasMore?: boolean}}  Logs retrieved successfully
400    Invalid filter value. Unknown parameters are ignored on this list; the histogram, facets and export routes reject them.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · LinkedIn Mentions](56-linkedin-mentions.md)

Next · [Version 1 · Media](58-media.md)
