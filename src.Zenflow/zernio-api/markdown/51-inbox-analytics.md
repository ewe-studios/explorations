# Version 1 · Inbox Analytics

The Inbox Analytics group contains 7 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Inbox Analytics operation"]
```


```mermaid
flowchart TD
    N0_0["getInboxVolume"] --> N0_1["Success 200"]
    N1_0["Other responses for getInboxVolume"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getInboxVolume

```text
GET /v1/analytics/inbox/volume
Security  bearerAuth
Get inbox messaging volume
Daily inbox messaging volume + breakdowns. Folds the raw messaging
events into three projections so the client can render the volume
chart, KPI strip, and per-platform stacked bar from a single call.
Max date range is 365 days.
Source  zernio-python/openapi.yaml:50421
query fromDate  string format="date"
query toDate?  string format="date"
query profileId?  string
query platform?  string
query accountId?  string
query source?  string
200  application/json {success?: boolean, from?: string format="date", to?: ['string', 'null'] format="date", summary?: {received?: integer, sent?: integer, read?: integer, failed?: integer, uniqueConversations?: integer}, timeseries?: array of {date?: string format="date", sent?: integer, received?: integer, read?: integer, failed?: integer}, byPlatform?: array of {platform?: string, sent?: integer, received?: integer, read?: integer, failed?: integer}}  Volume breakdown
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getInboxHeatmap

```text
GET /v1/analytics/inbox/heatmap
Security  bearerAuth
Get day × hour heatmap
Day-of-week × hour-of-day breakdown of inbox messages. Buckets are
sparse: only cells with at least one event are returned; clients
zero-fill the rest to render the full 7×24 grid. The `dow` field
follows ClickHouse's `toDayOfWeek` convention (1 = Monday … 7 =
Sunday). Max date range is 365 days.
Source  zernio-python/openapi.yaml:50517
query fromDate  string format="date"
query toDate?  string format="date"
query profileId?  string
query platform?  string
query accountId?  string
query source?  string
query action?  string enum=["message.received", "message.sent", "message.read", "all"]
200  application/json {success?: boolean, from?: string format="date", to?: ['string', 'null'] format="date", buckets?: array of {dow?: integer minimum=1 maximum=7, hour?: integer minimum=0 maximum=23, received?: integer, sent?: integer, read?: integer}}  Heatmap buckets
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getInboxSourceBreakdown

```text
GET /v1/analytics/inbox/source-breakdown
Security  bearerAuth
Get inbox source breakdown
Breakdown of inbox messages by their lineage source (the
`metadata.source` field set at ingest time: human / workflow /
sequence / broadcast / comment_automation / api / contact /
platform). Each source row also carries a per-platform sub-split.
Max date range is 365 days.
Source  zernio-python/openapi.yaml:50596
query fromDate  string format="date"
query toDate?  string format="date"
query profileId?  string
query platform?  string
query accountId?  string
200  application/json {success?: boolean, from?: string format="date", to?: ['string', 'null'] format="date", sources?: array of {source?: string, received?: integer, sent?: integer, read?: integer, byPlatform?: array of {platform?: string, received?: integer, sent?: integer, read?: integer}}}  Source breakdown
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getInboxResponseTime

```text
GET /v1/analytics/inbox/response-time
Security  bearerAuth
Get inbox response-time stats
Time-to-first-response stats. Pairs each received message with the
next sent message in the same conversation and reports the delta
as both summary statistics and a fixed-bucket histogram suited
for the analytics page's TTR chart.
Source  zernio-python/openapi.yaml:50676
query fromDate  string format="date"
query toDate?  string format="date"
query profileId?  string
query platform?  string
query accountId?  string
200  application/json {success?: boolean, from?: string format="date", to?: ['string', 'null'] format="date", summary?: {sampleSize?: integer, medianSeconds?: integer, p90Seconds?: integer, p99Seconds?: integer, meanSeconds?: integer, fastestSeconds?: integer, slowestSeconds?: integer}, histogram?: array of {bucket?: string, lowerSeconds?: integer, upperSeconds?: ['integer', 'null'], count?: integer}}  Response-time summary + histogram
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getInboxTopAccounts

```text
GET /v1/analytics/inbox/top-accounts
Security  bearerAuth
Get top accounts by inbox volume
Leaderboard of accounts by inbox message volume. Max date range is 365 days.
Source  zernio-python/openapi.yaml:50763
query fromDate  string format="date"
query toDate?  string format="date"
query profileId?  string
query platform?  string
query source?  string
query limit?  integer default=10 minimum=1 maximum=50
200  application/json {success?: boolean, from?: string format="date", to?: ['string', 'null'] format="date", accounts?: array of {accountId?: string, platform?: string, displayName?: string, username?: string, received?: integer, sent?: integer, total?: integer, conversations?: integer, medianResponseSeconds?: integer, repliedCount?: integer}}  Top accounts leaderboard
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## listInboxConversationAnalytics

```text
GET /v1/analytics/inbox/conversations
Security  bearerAuth
List conversation analytics
Per-conversation listing with per-row totals + first/last message
timestamps. The inbox analog of GET /v1/analytics (posts listing):
same filter shape, same pagination, same sort/order semantics.
Use as the entry point for the per-conversation analytics drawer
at /v1/analytics/inbox/conversations/{conversationId}.
Source  zernio-python/openapi.yaml:50843
query fromDate  string format="date"
query toDate?  string format="date"
query profileId?  string
query platform?  string
query accountId?  string
query source?  string
query limit?  integer default=50 minimum=1 maximum=100
query page?  integer default=1 minimum=1
query sortBy?  string enum=["lastMessageAt", "firstMessageAt", "totalMessages", "received", "sent", "read", "failed"] default="lastMessageAt"
query order?  string enum=["asc", "desc"] default="desc"
200  application/json {success?: boolean, from?: string format="date", to?: ['string', 'null'] format="date", items?: array of {conversationId?: string, mongoId?: ['string', 'null'], accountId?: string, platform?: string, participantName?: ['string', 'null'], participantUsername?: ['string', 'null'], participantPicture?: ['string', 'null'], lastMessage?: ['string', 'null'], totalMessages?: integer, received?: integer, sent?: integer, read?: integer, failed?: integer, firstMessageAt?: string format="date-time", lastMessageAt?: string format="date-time"}, pagination?: {page?: integer, limit?: integer, total?: integer, totalPages?: integer, hasMore?: boolean}}  Paginated conversation analytics list
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## getInboxConversationAnalytics

```text
GET /v1/analytics/inbox/conversations/{conversationId}
Security  bearerAuth
Get conversation analytics
Per-conversation inbox analytics. The inbox analog of
/v1/analytics/post-timeline: one conversation, daily totals,
source mix.
Source  zernio-python/openapi.yaml:50953
path conversationId  string
query fromDate  string format="date"
query toDate?  string format="date"
200  application/json {success?: boolean, conversationId?: string, mongoId?: string, platform?: ['string', 'null'], from?: string format="date", to?: ['string', 'null'] format="date", summary?: {received?: integer, sent?: integer, read?: integer, failed?: integer, totalMessages?: integer, firstMessageAt?: ['string', 'null'] format="date-time", lastMessageAt?: ['string', 'null'] format="date-time"}, timeseries?: array of {date?: string format="date", sent?: integer, received?: integer, read?: integer, failed?: integer}, bySource?: array of {source?: string, count?: integer}}  Per-conversation analytics
400    Validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Conversation not found or not owned by the caller's team
500    Internal server error
429  AnalyticsRateLimited  A limit on your request rate was reached. `details.scope` says which one:
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · GMB Verifications](50-gmb-verifications.md)

Next · [Version 1 · Instagram](52-instagram.md)
