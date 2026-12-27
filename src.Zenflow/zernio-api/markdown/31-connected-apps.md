# Version 1 · Connected Apps

The Connected Apps group contains 2 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Connected Apps operation"]
```


```mermaid
flowchart TD
    N0_0["listConnectedApps"] --> N0_1["Success 200"]
    N1_0["Other responses for listConnectedApps"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listConnectedApps

```text
GET /v1/me/connected-apps
Security  bearerAuth
List connected apps
Returns the OAuth clients (third-party apps, AI assistants and MCP connectors) the
authenticated user has authorized and that still hold a live token.
Source  zernio-python/openapi.yaml:58721
200  application/json {connectedApps?: array of ConnectedApp}  Connected apps
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## revokeConnectedApp

```text
DELETE /v1/me/connected-apps/{clientId}
Security  bearerAuth
Revoke connected app
Ends an app's access: invalidates the client's pending authorization codes and
revokes every live token it holds for the authenticated user. Takes effect on
the app's next request.
Source  zernio-python/openapi.yaml:58760
path clientId  string minLength=1 maxLength=200
200  application/json {revoked?: boolean, clientId?: string, revokedTokens?: integer, invalidatedCodes?: integer}  Revoked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    The authenticated user has never authorized this client. Error code: oauth_client_not_found.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Commerce](30-commerce.md)

Next · [Version 1 · Contacts](32-contacts.md)
