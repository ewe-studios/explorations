# Version 1 · Feedback

The Feedback group contains 1 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Feedback operation"]
```


```mermaid
flowchart TD
    N0_0["submitFeedback"] --> N0_1["Success 201, 200"]
    N1_0["Other responses for submitFeedback"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## submitFeedback

```text
POST /v1/feedback
Security  bearerAuth
Submit feedback
Report a bug, a missing feature or a documentation gap. Every submission
is read by the Zernio team. Designed for AI agents: when a call fails in
a way that looks like our bug, or the API lacks something you need, send
one structured report here.
Source  zernio-python/openapi.yaml:57934
body  application/json {type: string enum=["bug", "missing_feature", "docs", "other"], summary: string minLength=1 maxLength=200, details?: string maxLength=5000, endpoint?: string maxLength=300, requestId?: string maxLength=200, expected?: string maxLength=2000, actual?: string maxLength=2000, agent?: {name?: string maxLength=100, model?: string maxLength=100}}
201  application/json FeedbackReceipt  Feedback received
200  application/json FeedbackReceipt  Duplicate of a submission made in the last 24 hours. Returns the original id.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429    More than 20 submissions in the last 24 hours.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Email](40-email.md)

Next · [Version 1 · Files](42-files.md)
