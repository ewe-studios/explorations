# Version 1 · LinkedIn Mentions

The LinkedIn Mentions group contains 1 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["LinkedIn Mentions operation"]
```


```mermaid
flowchart TD
    N0_0["getLinkedInMentions"] --> N0_1["Success 200"]
    N1_0["Other responses for getLinkedInMentions"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getLinkedInMentions

```text
GET /v1/accounts/{accountId}/linkedin-mentions
Security  bearerAuth
Resolve LinkedIn mention
Converts a LinkedIn profile or company URL to a URN for @mentions in posts.
Source  zernio-python/openapi.yaml:71332
path accountId  string
query url  string
query displayName?  string
200  application/json {urn?: string, type?: string enum=["person", "organization"], displayName?: string, mentionFormat?: string, vanityName?: string, warning?: string}  URN resolved successfully
400    Invalid request or no organization found (for person mentions)
401    Missing or invalid API key (`missing_credentials` or `invalid_credentials`), or LinkedIn revoked or expired the account's token (`reconnect_required`, reconnect the account).
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The account holds no organization role that can resolve person mentions.
404    Account, person or organization not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  RateLimited  The connected account's upstream platform quota is exhausted. Behavior per platform:
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Ledger](55-ledger.md)

Next · [Version 1 · Logs](57-logs.md)
