# Version 1 · Invites

The Invites group contains 1 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Invites operation"]
```


```mermaid
flowchart TD
    N0_0["createInviteToken"] --> N0_1["Success 201"]
    N1_0["Other responses for createInviteToken"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## createInviteToken

```text
POST /v1/invite/tokens
Security  bearerAuth
Create invite token
Generate a secure invite link to grant team members access to your profiles.
Invites expire after 7 days and are single-use.
Source  zernio-python/openapi.yaml:58980
body  application/json {scope: string enum=["all", "profiles"], profileIds?: array of string, role?: string enum=["admin", "member", "billing_admin", "viewer", "approver"] default="member", disabledResourceGroups?: array of string enum=["publishing", "engagement", "messages", "contacts", "analytics", "ads", "telephony", "accounts", "billing", "webhooks", "commerce"], readOnly?: boolean}
201  application/json {token?: string, scope?: string, invitedProfileIds?: array of string, disabledResourceGroups?: array of string, expiresAt?: string format="date-time", createdAt?: string format="date-time", inviteUrl?: string format="uri"}  Invite token created
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409    The key belongs to a Personal workspace. Invite the first teammate from the dashboard, which turns it into a team workspace.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Instagram](52-instagram.md)

Next · [Version 1 · Lead Gen](54-lead-gen.md)
