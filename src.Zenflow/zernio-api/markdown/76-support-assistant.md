# Version 1 · Support Assistant

The Support Assistant group contains 3 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Support Assistant operation"]
```


```mermaid
flowchart TD
    N0_0["listSupportAnswers"] --> N0_1["Success 200"]
    N1_0["Other responses for listSupportAnswers"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listSupportAnswers

```text
GET /v1/support/runs
Security  bearerAuth
List a thread's support answers
Lists the runs of one thread that your team started, with each question and its answer, oldest first.
Source  zernio-python/openapi.yaml:101334
query threadId  string
query limit?  integer default=20 minimum=1 maximum=50
query cursor?  string
200  application/json {runs: array of SupportRun, nextCursor: ['string', 'null']}  The thread's runs, oldest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: not an unrestricted API key, or a read-only, restricted or profile-scoped user.
404    Code `support_thread_not_found`: no run in this thread was started by your team, or its runs are older than 90 days.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## askSupportQuestion

```text
POST /v1/support/runs
Security  bearerAuth
Ask a support question
Asks the Zernio Support Assistant a question about your workspace. Each question starts a run that answers asynchronously.
Source  zernio-python/openapi.yaml:101369
header Idempotency-Key?  string maxLength=255
body  application/json {message: string minLength=1 maxLength=10000, threadId?: string, context?: {postId?: string, accountId?: string, profileId?: string, requestId?: string maxLength=128}, maxCostUsd?: number default=3 minimum=0.5 maximum=3}
202  application/json {runId: string, threadId: string, status: string enum=["queued"], pollAfterSeconds: integer}  Run accepted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402    A card is required (code `payment_method_required`), the last payment failed (code `payment_required`), or, on balance billing, the balance is at $0 (code `insufficient_balance` or `usage_limit_reached`, with `funding_url` to add funds). Fix it in Billing.
403    Code `insufficient_permissions`: the credential is not an unrestricted API key, or the user is read-only, restricted or profile-scoped.
404    Code `support_thread_not_found` (`threadId`), `post_not_found`, `account_not_found` or `profile_not_found` (`context.*`).
409    Code `support_run_in_progress`: the thread already has a run queued or running, so poll it first. Code `billing_setup_incomplete`: no billing customer to attach a card to, contact support. Also returned while a request with the same Idempotency-Key is still processing.
422    Code `usage_billing_required`: the Support Assistant needs a usage-based plan. Also returned when an Idempotency-Key is reused with a different request.
429    Code `support_active_runs_limit`: 3 runs are already active, retry when one finishes. Code `support_monthly_cap_exceeded`: this run could take the account past $100 for the UTC month; `Retry-After` runs until the next month starts, which can be weeks.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getSupportAnswer

```text
GET /v1/support/runs/{runId}
Security  bearerAuth
Get a support answer
Returns a run started by your team, with the answer once it is ready.
Source  zernio-python/openapi.yaml:101475
path runId  string
200  application/json SupportRun  The run
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Code `insufficient_permissions`: not an unrestricted API key, or a read-only, restricted or profile-scoped user.
404    Code `support_run_not_found`: no such run, or it was not started by your team.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Slack](75-slack.md)

Next · [Version 1 · Tracking Tags](77-tracking-tags.md)
