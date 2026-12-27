# Version 1 · WhatsApp Templates

The WhatsApp Templates group contains 1 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["WhatsApp Templates operation"]
```


```mermaid
flowchart TD
    N0_0["getWhatsAppLibraryTemplate"] --> N0_1["Success 200"]
    N1_0["Other responses for getWhatsAppLibraryTemplate"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getWhatsAppLibraryTemplate

```text
GET /v1/whatsapp/template-library
Security  bearerAuth
Look up a library template
Look up a single pre-approved Template Library template by its exact name, to introspect its structure before importing it.
Source  zernio-python/openapi.yaml:93432
query accountId  string
query name  string
query language?  string
200  application/json {template?: {name?: string, language?: string, category?: string, body?: string, body_params?: array of string, availableLanguages?: array of string, buttons?: array of {type?: string, text?: string}}}  Library template (or null if no exact match)
400    Missing or invalid query params
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · WhatsApp Sandbox](90-whatsapp-sandbox.md)

Next · [Version 1 · Workflows](92-workflows.md)
