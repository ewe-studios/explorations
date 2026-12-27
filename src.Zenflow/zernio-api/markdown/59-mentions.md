# Version 1 · Mentions

The Mentions group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Mentions operation"]
```


```mermaid
flowchart TD
    N0_0["listInboxMentions"] --> N0_1["Success 200"]
    N1_0["Other responses for listInboxMentions"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listInboxMentions

```text
GET /v1/inbox/mentions
Security  bearerAuth
List mentions
Returns mentions of your connected accounts from the last 7 days. Requires Inbox access (the Inbox add-on on legacy plans; usage-based plans include it).
Source  zernio-python/openapi.yaml:88039
query accountId?  string
query profileId?  string
query sortOrder?  string enum=["asc", "desc"] default="desc"
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {data?: array of {id?: string, platform?: string enum=["linkedin", "instagram", "facebook"], type?: ['string', 'null'] enum=["caption", "post", "comment", null], mediaId?: ['string', 'null'], postId?: ['string', 'null'], commentId?: ['string', 'null'], accountId?: string, accountUsername?: string, content?: ['string', 'null'], contentNotRetained?: boolean, permalink?: ['string', 'null'], authorUrn?: ['string', 'null'], authorName?: ['string', 'null'], authorUsername?: ['string', 'null'], authorPicture?: ['string', 'null'], organizationalEntity?: string, publishedAt?: string format="date-time", createdAt?: string format="date-time"}, pagination?: {hasMore?: boolean, cursor?: ['string', 'null']}, meta?: {total?: integer, sortOrder?: string enum=["asc", "desc"]}}  Paginated list of mentions
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replyToMention

```text
POST /v1/inbox/mentions/reply
Security  bearerAuth
Reply to a mention
Reply to a mention of the connected account. Supported on Instagram only.
Source  zernio-python/openapi.yaml:88174
body  application/json {accountId: string, mediaId: string, commentId?: string, message: string}
200  application/json {success?: boolean, id?: string}  Reply posted
400    Platform does not support replying to mentions (code: platform_not_supported), or missing mediaId/message.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Inbox add-on required (legacy plans only; usage-based plans include the Inbox)
404    Account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Instagram was unreachable or returned an unclassified error. Instagram 4xx statuses are forwarded as-is.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Media](58-media.md)

Next · [Version 1 · Messaging Ads](60-messaging-ads.md)
