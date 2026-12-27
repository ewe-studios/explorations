# Version 1 · Ledger

The Ledger group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Ledger operation"]
```


```mermaid
flowchart TD
    N0_0["getLedgerBalances"] --> N0_1["Success 200"]
    N1_0["Other responses for getLedgerBalances"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getLedgerBalances

```text
GET /v1/ledger/balances
Security  bearerAuth
Get ledger balances
Returns the balance of each bucket (for example accruing, owed, payable) for one ledger scope.
Source  zernio-python/openapi.yaml:46704
query scopeType  string
query scopeId  string
query currency?  string default="usd"
200  application/json {scopeType?: string, scopeId?: string, currency?: string, balances?: object}  Balances per bucket in cents
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listLedgerEntries

```text
GET /v1/ledger/entries
Security  bearerAuth
List ledger entries
Lists ledger entries for your team, newest first.
Source  zernio-python/openapi.yaml:46753
query scopeType?  string
query scopeId?  string
query kind?  string enum=["accrual", "approval", "hold_release", "adjustment", "settling", "settlement", "reversal", "topup", "transfer", "fee", "usage", "grant"]
query referenceType?  string
query referenceId?  string
query limit?  integer default=50 minimum=1 maximum=200
query skip?  integer default=0 minimum=0
200  application/json {entries?: array of {id?: string, kind?: string enum=["accrual", "approval", "hold_release", "adjustment", "settling", "settlement", "reversal", "topup", "transfer", "fee", "usage", "grant"], amountCents?: integer, debit?: LedgerAccountSide, credit?: LedgerAccountSide, holdUntil?: ['string', 'null'] format="date-time", releasedByEntryId?: ['string', 'null'], referenceType?: ['string', 'null'], referenceId?: ['string', 'null'], reversesEntryId?: ['string', 'null'], cause?: string, actor?: string, createdAt?: string format="date-time"}, pagination?: {total?: integer, limit?: integer, skip?: integer}}  Ledger entries
400  BadRequest  Invalid request
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Lead Gen](54-lead-gen.md)

Next · [Version 1 · LinkedIn Mentions](56-linkedin-mentions.md)
