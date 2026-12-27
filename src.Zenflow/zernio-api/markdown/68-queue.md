# Version 1 · Queue

The Queue group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Queue operation"]
```


```mermaid
flowchart TD
    N0_0["listQueueSlots"] --> N0_1["Success 200"]
    N1_0["Other responses for listQueueSlots"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listQueueSlots

```text
GET /v1/queue/slots
Security  bearerAuth
List schedules
Returns queue schedules for a profile. Use all=true for all queues, or queueId for a specific one. Defaults to the default queue.
Source  zernio-python/openapi.yaml:77361
query profileId  string
query queueId?  string
query all?  string enum=["true", "false"]
200  application/json oneOf(QueueSlotsResponse, {queues?: array of QueueSchedule, count?: integer})  Queue schedule(s) retrieved
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createQueueSlot

```text
POST /v1/queue/slots
Security  bearerAuth
Create schedule
Create an additional queue for a profile. The first queue created becomes the default.
Subsequent queues are non-default unless explicitly set.
Source  zernio-python/openapi.yaml:77445
body  application/json {profileId: string, name: string, timezone: string, slots: array of QueueSlot, active?: boolean default=true}
201  application/json {success?: boolean, schedule?: QueueSchedule, nextSlots?: array of string format="date-time"}  Queue created
400    Invalid request or validation error
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateQueueSlot

```text
PUT /v1/queue/slots
Security  bearerAuth
Update schedule
Create a new queue or update an existing one. Without queueId, creates/updates the default queue. With queueId, updates a specific queue. With setAsDefault=true, makes this queue the default for the profile.
Source  zernio-python/openapi.yaml:77502
body  application/json {profileId: string, queueId?: string, name?: string, timezone: string, slots: array of QueueSlot, active?: boolean default=true, setAsDefault?: boolean, reshuffleExisting?: boolean default=false}
200  application/json QueueUpdateResponse  Queue schedule updated
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteQueueSlot

```text
DELETE /v1/queue/slots
Security  bearerAuth
Delete schedule
Delete a queue from a profile. Pass queueId to delete a specific queue;
omit it to delete all queues for the profile.
If deleting the default queue, another queue will be promoted to default.
Source  zernio-python/openapi.yaml:77579
query profileId  string
query queueId?  string
200  application/json QueueDeleteResponse  Queue schedule deleted
400    Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile or queue not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## previewQueue

```text
GET /v1/queue/preview
Security  bearerAuth
Preview upcoming slots
Returns the next N upcoming queue slot times for a profile as ISO datetime strings.
Source  zernio-python/openapi.yaml:77616
query profileId  string
query queueId?  string
query count?  integer default=20 minimum=1 maximum=100
200  application/json QueuePreviewResponse  Queue slots preview
400    Invalid parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile or queue schedule not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getNextQueueSlot

```text
GET /v1/queue/next-slot
Security  bearerAuth
Get next available slot
Returns the next available queue slot for preview purposes. To create a queue post, use POST /v1/posts with queuedFromProfile instead of scheduledFor.
Source  zernio-python/openapi.yaml:77663
query profileId  string
query queueId?  string
200  application/json QueueNextSlotResponse  Next available slot
400    Invalid parameters or inactive queue
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Profile or queue schedule not found, or no available slots
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Profiles](67-profiles.md)

Next · [Version 1 · RCS](69-rcs.md)
