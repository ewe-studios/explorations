# Version 1 · Profiles

The Profiles group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Profiles operation"]
```


```mermaid
flowchart TD
    N0_0["listProfiles"] --> N0_1["Success 200"]
    N1_0["Other responses for listProfiles"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listProfiles

```text
GET /v1/profiles
Security  bearerAuth
List profiles
Returns profiles sorted default-first, then by creation date. Filter with name or externalId (exact match) and paginate with limit/skip; without those params the full list is returned unchanged. Use includeOverLimit=true to include profiles that exceed the plan limit.
Source  zernio-python/openapi.yaml:55820
query includeOverLimit?  boolean default=false
query name?  string
query externalId?  string
query limit?  integer minimum=1 maximum=1000
query skip?  integer minimum=0
200  application/json ProfilesListResponse  Profiles
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createProfile

```text
POST /v1/profiles
Security  bearerAuth
Create profile
Creates a new profile with a name, optional description, and color.
Source  zernio-python/openapi.yaml:55879
header Idempotency-Key?  string maxLength=255
body  application/json {name: string, description?: string, color?: string, timezone?: string, externalId?: string minLength=1 maxLength=255, contentRetention?: string enum=["standard", "none"], maxOutboundCallsPerHour?: integer minimum=1, maxDailyCallSpendUsd?: number, maxForwardedMinutesPerDay?: integer minimum=1}
201  application/json ProfileCreateResponse  Created
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  PaymentRequired  Payment method or enterprise contract required: the authenticated account hit a billing gate before the connection could proceed. Switch on `reason` to render the right prompt:
403    A legacy plan’s profile limit returns 403 with `details.resource` set to `profiles` and no `code`. After the transition, a profile-scoped key without `canCreateProfiles` receives 403 `insufficient_permissions`. For this permission denial, `message` and `error` contain the same explanation, `code` is `insufficient_permissions`, and `docUrl` links to the profile creation guide.
409    A profile with this name (code: profile_name_conflict) or this externalId (code: profile_external_id_conflict) already exists; details.existingProfileId carries the id of the existing profile. Also returned with code idempotency_conflict and Retry-After while a request with the same Idempotency-Key is still processing.
422  IdempotencyKeyReused  Idempotency-Key reused with a different request
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getProfile

```text
GET /v1/profiles/{profileId}
Security  bearerAuth
Get profile
Returns a single profile by ID, including its name, color, and default status.
Source  zernio-python/openapi.yaml:55956
path profileId  string
200  application/json ProfileGetResponse  Profile
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateProfile

```text
PUT /v1/profiles/{profileId}
Security  bearerAuth
Update profile
Updates a profile's name, description, color, default timezone, externalId, default status, zero content retention, or call limits.
Source  zernio-python/openapi.yaml:55989
path profileId  string
body  application/json {name?: string minLength=1, description?: ['string', 'null'], color?: string, timezone?: ['string', 'null'], externalId?: ['string', 'null'] minLength=1 maxLength=255, isDefault?: boolean, contentRetention?: string enum=["standard", "none"], maxOutboundCallsPerHour?: ['integer', 'null'] minimum=1, maxDailyCallSpendUsd?: ['number', 'null'], maxForwardedMinutesPerDay?: ['integer', 'null'] minimum=1}
200  application/json ProfileUpdateResponse  Updated
400    Invalid request, including an unknown timezone or a body that carries none of name, description, color, timezone, externalId or isDefault (code: missing_required_field).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
403    Only the team owner can change contentRetention, with a session or a full-access key.
409    A profile with this name (code: profile_name_conflict) or this externalId (code: profile_external_id_conflict) already exists, or contentRetention cannot change now: the whole team uses zero content retention, or a Zernio number of this profile has a WhatsApp verification in progress.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteProfile

```text
DELETE /v1/profiles/{profileId}
Security  bearerAuth
Delete profile
Permanently deletes a profile. Active connected accounts block deletion (returns 400) - disconnect them first. Any remaining disconnected accounts and provisioned WhatsApp numbers are moved to another of your profiles (a new one is created only if needed), never deleted.
Source  zernio-python/openapi.yaml:56050
path profileId  string
200  application/json ProfileDeleteResponse  Deleted
400    Profile has active connected accounts; disconnect them first
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Forbidden.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getProfileLimits

```text
GET /v1/profiles/{profileId}/limits
Security  bearerAuth
Get profile call limits
Returns every voice call limit that applies to calls on this profile's numbers: the profile's own limits (set with `maxOutboundCallsPerHour`, `maxDailyCallSpendUsd` and `maxForwardedMinutesPerDay` on the profile) and the team limits they sit inside.
Source  zernio-python/openapi.yaml:56082
path profileId  string
200  application/json ProfileCallLimitsResponse  Limits and usage
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The API key or user cannot access this profile.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Products](66-products.md)

Next · [Version 1 · Queue](68-queue.md)
