# Version 1 · API Keys

The API Keys group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["API Keys operation"]
```


```mermaid
flowchart TD
    N0_0["verifyCredential"] --> N0_1["Success 200"]
    N1_0["Other responses for verifyCredential"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## verifyCredential

```text
GET /v1/auth/verify
Security  bearerAuth
Verify credential
Checks whether the bearer credential on this request is valid, without reading any data. Accepts an API key or an OAuth access token.
Source  zernio-python/openapi.yaml:57881
200  application/json {valid?: boolean, userId?: string, name?: ['string', 'null'], email?: ['string', 'null'], authType?: string enum=["api_key", "oauth", "session"], scope?: ['string', 'null'], audience?: ['string', 'null'], clientId?: ['string', 'null'], workspaceId?: ['string', 'null']}  Credential is valid
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listApiKeys

```text
GET /v1/api-keys
Security  bearerAuth
List keys
Returns API keys with a preview only, not the full key value. By default revoked keys are omitted; pass `includeRevoked=true`, `status=revoked`, or `status=all` to include them.
Source  zernio-python/openapi.yaml:58038
query status?  string enum=["active", "revoked", "all"]
query includeRevoked?  boolean default=false
200  application/json {apiKeys?: array of ApiKey}  API keys
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createApiKey

```text
POST /v1/api-keys
Security  bearerAuth
Create key
Creates a new API key with an optional expiry. The full key value is only returned once in the response.
Source  zernio-python/openapi.yaml:58101
body  application/json {name: string, expiresIn?: integer, scope?: string enum=["full", "profiles"] default="full", profileIds?: array of string, canCreateProfiles?: boolean default=false, permission?: string enum=["read-write", "read"] default="read-write", disabledResourceGroups?: array of string enum=["publishing", "engagement", "messages", "contacts", "analytics", "ads", "telephony", "accounts", "billing", "webhooks", "commerce", "creator_campaigns", "money", "calendar", "files"]}
201  application/json {message?: string, apiKey?: ApiKey}  Created
400    Invalid request (missing name, invalid scope/permission, or missing profileIds when scope is 'profiles')
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteApiKey

```text
DELETE /v1/api-keys/{keyId}
Security  bearerAuth
Delete key
Permanently deletes an API key (active or already revoked). Deleting an active key revokes it immediately before removing it. Pass `revokeOnly=true` to revoke an active key while keeping its revocation record.
Source  zernio-python/openapi.yaml:58186
path keyId  string
query revokeOnly?  boolean default=false
200  application/json {message?: string}  Deleted permanently, or revoked when `revokeOnly=true`
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Webhooks](05-webhooks.md)

Next · [Version 1 · Account Groups](07-account-groups.md)
