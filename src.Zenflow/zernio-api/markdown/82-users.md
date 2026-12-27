# Version 1 · Users

The Users group contains 4 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Users operation"]
```


```mermaid
flowchart TD
    N0_0["listUsers"] --> N0_1["Success 200"]
    N1_0["Other responses for listUsers"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listUsers

```text
GET /v1/users
Security  bearerAuth
List users
Returns all users in the team including roles and profile access. Also returns the currentUserId of the caller.
Source  zernio-python/openapi.yaml:55594
200  application/json {currentUserId?: string, users?: array of {_id?: string, name?: string, email?: string, role?: string, isRoot?: boolean, profileAccess?: array of string, createdAt?: string format="date-time", lastLoginAt?: string format="date-time"}}  Users
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getCurrentUser

```text
GET /v1/users/me
Security  bearerAuth
Get the current user
Returns the user the credential belongs to, in the same shape as one element of `users` in GET /v1/users, plus the workspace the credential acts in. Use it to check who an API key belongs to without listing every user.
Source  zernio-python/openapi.yaml:55654
200  application/json {_id?: string, name?: string, email?: string, image?: ['string', 'null'], role?: ['string', 'null'], isRoot?: boolean, invitedBy?: ['string', 'null'], invitedToProfile?: ['string', 'null'], invitedToProfiles?: array of string, disabledResourceGroups?: array of string, createdAt?: string format="date-time", lastLoginAt?: ['string', 'null'] format="date-time", workspaceId?: ['string', 'null'], workspaceName?: ['string', 'null']}  Current user
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getUser

```text
GET /v1/users/{userId}
Security  bearerAuth
Get user
Returns a single user's details by ID, including name, email, and role.
Source  zernio-python/openapi.yaml:55706
path userId  string
200  application/json {user?: {_id?: string, name?: string, email?: string, role?: string, isRoot?: boolean, profileAccess?: array of string}}  User
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeUser

```text
DELETE /v1/users/{userId}
Security  bearerAuth
Remove member
Removes a member from your team. The member keeps their own login and what they had before joining.
What they added as a member passes to the team owner.
Source  zernio-python/openapi.yaml:55753
path userId  string
200  application/json {message?: string, removedUser?: {id?: string, name?: ['string', 'null'], email?: string}}  Member removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden. The caller is not the owner or an admin, is removing themselves, or uses a restricted key.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503    The member's data could not be moved yet. Nothing was changed. Retry in a minute.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Usage](81-usage.md)

Next · [Version 1 · Validate](83-validate.md)
