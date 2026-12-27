# Version 1 · Content Retention

The Content Retention group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Content Retention operation"]
```


```mermaid
flowchart TD
    N0_0["getContentRetention"] --> N0_1["Success 200"]
    N1_0["Other responses for getContentRetention"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getContentRetention

```text
GET /v1/content-retention
Security  bearerAuth
Get content retention mode
Returns whether your team stores content. `none` is zero content retention: Zernio keeps identifiers and metadata only, and content fields come back as `null` with `contentNotRetained: true`. See the zero content retention guide for what changes.
Source  zernio-python/openapi.yaml:58657
200  application/json ContentRetentionResponse  The team's content retention mode
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateContentRetention

```text
PUT /v1/content-retention
Security  bearerAuth
Turn zero content retention on or off
Sets your team's content retention mode for every member. Only the team owner can change it, with a signed-in session or a full-access API key.
Source  zernio-python/openapi.yaml:58676
body  application/json {mode: string enum=["standard", "none"]}
200  application/json ContentRetentionResponse  The mode now set
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Only the team owner can change the mode, on a signed-in session or a full-access API key (`insufficient_permissions`). Read-only, profile-scoped and restricted API keys and third-party OAuth tokens get 403 too.
409    Invalid resource state (`invalid_resource_state`): a Zernio phone number of the team has a WhatsApp verification in progress. Teams with zero content retention cannot receive the verification code, so finish or cancel it first.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Contacts](32-contacts.md)

Next · [Version 1 · Conversion Audit](34-conversion-audit.md)
