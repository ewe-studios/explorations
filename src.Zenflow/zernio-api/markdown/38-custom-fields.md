# Version 1 · Custom Fields

The Custom Fields group contains 6 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Custom Fields operation"]
```


```mermaid
flowchart TD
    N0_0["setContactFieldValue"] --> N0_1["Success 200"]
    N1_0["Other responses for setContactFieldValue"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## setContactFieldValue

```text
PUT /v1/contacts/{contactId}/fields/{slug}
Security  bearerAuth
Set custom field value
Set or overwrite a custom field value on a contact. The value type must match the field definition.
Source  zernio-python/openapi.yaml:100663
path contactId  string
path slug  string
body  application/json {value: any}
200    Field value set
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## clearContactFieldValue

```text
DELETE /v1/contacts/{contactId}/fields/{slug}
Security  bearerAuth
Clear custom field value
Remove a custom field value from a contact. The field definition is not affected.
Source  zernio-python/openapi.yaml:100689
path contactId  string
path slug  string
200    Field value cleared
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listCustomFields

```text
GET /v1/custom-fields
Security  bearerAuth
List custom field definitions
Returns all custom field definitions. Optionally filter by profile.
Source  zernio-python/openapi.yaml:100710
query profileId?  string
200  application/json {success?: boolean, fields?: array of {id?: string, name?: string, slug?: string, type?: string enum=["text", "number", "date", "boolean", "select"], options?: array of string, createdAt?: string format="date-time"}}  List of custom field definitions
400    Invalid profileId format
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createCustomField

```text
POST /v1/custom-fields
Security  bearerAuth
Create custom field
Create a new custom field definition. Supported types are text, number, date, boolean, and select.
Source  zernio-python/openapi.yaml:100744
body  application/json {profileId: string, name: string, slug?: string, type: string enum=["text", "number", "date", "boolean", "select"], options?: array of string}
200  application/json {success?: boolean, field?: {id?: string, name?: string, slug?: string, type?: string enum=["text", "number", "date", "boolean", "select"], options?: array of string, createdAt?: string format="date-time"}}  Custom field created
400    Invalid request body
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
409    Duplicate slug
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateCustomField

```text
PATCH /v1/custom-fields/{fieldId}
Security  bearerAuth
Update custom field
Update a custom field definition. The field type cannot be changed after creation.
Source  zernio-python/openapi.yaml:100790
path fieldId  string
body  application/json {name?: string, options?: array of string}
200  application/json {success?: boolean, field?: {id?: string, name?: string, slug?: string, type?: string, options?: array of string}}  Custom field updated
400    Invalid fieldId or request body
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteCustomField

```text
DELETE /v1/custom-fields/{fieldId}
Security  bearerAuth
Delete custom field
Delete a custom field definition and remove its values from all contacts.
Source  zernio-python/openapi.yaml:100831
path fieldId  string
200    Custom field deleted
400    Invalid fieldId format
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Creator Portal](37-creator-portal.md)

Next · [Version 1 · Discord](39-discord.md)
