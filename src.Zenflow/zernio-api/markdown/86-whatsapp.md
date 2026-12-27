# Version 1 · WhatsApp

The WhatsApp group contains 49 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["WhatsApp operation"]
```


```mermaid
flowchart TD
    N0_0["registerWhatsAppNumber"] --> N0_1["Success 200"]
    N1_0["Other responses for registerWhatsAppNumber"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## registerWhatsAppNumber

```text
POST /v1/accounts/{accountId}/whatsapp/register
Security  bearerAuth
Register a connected WhatsApp number on the Cloud API
Re-runs Meta's Cloud API registration for a WhatsApp account that is already connected.
Source  zernio-python/openapi.yaml:56873
path accountId  string
body?  application/json {pin?: string}
200  application/json {registered?: boolean, accountId?: string, phoneNumberId?: string}  Number registered on the WhatsApp Cloud API
400  BadRequest  Invalid request
401    Invalid or expired credentials
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    WhatsApp account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Meta rejected the registration (e.g. PIN mismatch), or the number cannot be registered through the API.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## requestWhatsAppVerificationCode

```text
POST /v1/accounts/{accountId}/whatsapp/request-code
Security  bearerAuth
Request a Meta re-verification code for a BYO WhatsApp number
Requests a new OTP from Meta for a bring-your-own WhatsApp number (its own WABA, migrated off another BSP) that Meta demoted to re-verification.
Source  zernio-python/openapi.yaml:56934
path accountId  string
body?  application/json {method?: string enum=["SMS", "VOICE"] default="SMS", language?: string default="en_US"}
200  application/json {requested?: boolean, alreadyActive?: boolean, method?: string, accountId?: string, phoneNumberId?: string}  Code requested, or the number was already CONNECTED with a current verification and no code was needed.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409    Meta already reports this number as VERIFIED. Call POST /v1/accounts/{accountId}/whatsapp/register instead.
422    The account has no phone number bound yet, it runs in coexistence with the WhatsApp Business app, or Meta rejected the code request.
429    Our own 10-minute-per-account cooldown is active, or Meta has escalated to a multi-hour lockout after repeated attempts.
503    Meta could not dispatch a code for this number yet. Retry shortly.
```

## verifyWhatsAppNumber

```text
POST /v1/accounts/{accountId}/whatsapp/verify-code
Security  bearerAuth
Verify the Meta re-verification code for a BYO WhatsApp number
Submits the OTP Meta sent in response to POST /v1/accounts/{accountId}/whatsapp/request-code.
This only verifies the number with Meta; it does not register it on the Cloud API.
Call POST /v1/accounts/{accountId}/whatsapp/register afterward to complete activation.
Source  zernio-python/openapi.yaml:57020
path accountId  string
body  application/json {code: string}
200  application/json {verified?: boolean, accountId?: string, phoneNumberId?: string}  Number verified with Meta
400    The code is malformed, or Meta rejected it as wrong or expired.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    The account has no phone number bound to it yet.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppMedia

```text
GET /v1/whatsapp/media/{mediaId}
Security  bearerAuth
Download WhatsApp media
Streams the binary for a WhatsApp attachment. This is the endpoint the `url` on a WhatsApp `attachments[]` entry points at, in both the `message.received` webhook and the List messages response.
Source  zernio-python/openapi.yaml:84180
path mediaId  string
query accountId  string
200  application/octet-stream string format="binary"  The media binary, streamed with its original content type.
400    Media is no longer available on WhatsApp servers (expired or deleted by Meta). Permanent, do not retry.
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    Account not found, not accessible to the caller, or the media does not belong to it.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta could not be reached or returned an unexpected error.
```

## getWhatsAppTemplates

```text
GET /v1/whatsapp/templates
Security  bearerAuth
List templates
List message templates for the WhatsApp Business Account (WABA) associated with the given account.
Templates are fetched directly from the WhatsApp Cloud API. One entry per **name + language**:
a multi-language template appears once per language, each with its own Meta `id`.
Source  zernio-python/openapi.yaml:88588
query accountId  string
query name?  string
query language?  string
query status?  string enum=["APPROVED", "REJECTED", "PENDING", "PAUSED", "DISABLED", "IN_APPEAL", "PENDING_DELETION"]
200  application/json {success?: boolean, templates?: array of {id?: string, name?: string, status?: string enum=["APPROVED", "PENDING", "REJECTED"], category?: string enum=["AUTHENTICATION", "MARKETING", "UTILITY"], language?: string, message_send_ttl_seconds?: integer, components?: array of object}}  Templates retrieved successfully
400    accountId is required or WABA ID not found
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429    Meta is rate-limiting this WhatsApp Business Account (#80008), even though Meta itself answers HTTP 400. Retry after the `Retry-After` delay.
```

## createWhatsAppTemplate

```text
POST /v1/whatsapp/templates
Security  bearerAuth
Create template
Create a new message template. Supports two modes:
Source  zernio-python/openapi.yaml:88671
body  application/json {accountId: string, name: string, category: string enum=["AUTHENTICATION", "MARKETING", "UTILITY"], language: string, parameter_format?: string enum=["POSITIONAL", "NAMED", "positional", "named"], components?: array of WhatsAppTemplateComponent minItems=1, library_template_name?: string, library_template_body_inputs?: object, library_template_button_inputs?: array of {type?: string enum=["quick_reply", "url", "phone_number"], url?: {base_url?: string}, phone_number?: string}, message_send_ttl_seconds?: integer}
200  application/json {success?: boolean, template?: {id?: string, name?: string, status?: string, category?: string, language?: string, message_send_ttl_seconds?: integer}}  Template created (pre-approved for library templates, pending review for custom)
400    Validation error (invalid name format, missing fields, invalid category)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The shared WhatsApp sandbox account: its templates are read-only.
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## getWhatsAppTemplate

```text
GET /v1/whatsapp/templates/{templateName}
Security  bearerAuth
Get template
Retrieve one message template variant by name.
Source  zernio-python/openapi.yaml:88828
path templateName  string
query accountId  string
query language?  string
200  application/json {success?: boolean, template?: {id?: string, name?: string, status?: string, category?: string, language?: string, components?: array of object, message_send_ttl_seconds?: integer, rejected_reason?: string, quality_score?: object}}  Template retrieved successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found, or no template with that name (and language, when given). details.languages lists the family's languages when the name exists (code template_not_found).
409    The template name exists in several languages and no language was given (code ambiguous_template). details.languages lists them.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## updateWhatsAppTemplate

```text
PATCH /v1/whatsapp/templates/{templateName}
Security  bearerAuth
Update template
Update one variant's components and/or its message_send_ttl_seconds. Name, language and category cannot change after creation.
Source  zernio-python/openapi.yaml:88918
path templateName  string
body  application/json {accountId: string, language?: string, components?: array of WhatsAppTemplateComponent minItems=1, message_send_ttl_seconds?: integer}
200  application/json {success?: boolean, template?: {id?: string, name?: string, language?: string, status?: string}}  Template updated successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The shared WhatsApp sandbox account: its templates are read-only.
404    Account not found, or no template with that name (and language, when given) (code template_not_found).
409    The template name exists in several languages and no language was given (code ambiguous_template). details.languages lists them.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the update or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## deleteWhatsAppTemplate

```text
DELETE /v1/whatsapp/templates/{templateName}
Security  bearerAuth
Delete template
Permanently delete a message template.
Source  zernio-python/openapi.yaml:89044
path templateName  string
query accountId  string
query language?  string
200  application/json {success?: boolean, scope?: string enum=["all_languages", "language"], language?: string, message?: string}  Template deleted successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The shared WhatsApp sandbox account: its templates are read-only.
404    Account not found, or (with language) no such variant (code template_not_found).
409    Only with language: a bare code (es) matched several regional variants (es_ES, es_MX), so nothing was deleted (code ambiguous_template). Without language there is no 409: the whole family is deleted.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## getWhatsAppTemplateById

```text
GET /v1/whatsapp/templates/id/{templateId}
Security  bearerAuth
Get template by id
Retrieve one template variant by its Meta id, the id every variant of a family has on its own
and the one the `whatsapp.template.status_updated` webhook carries.
Source  zernio-python/openapi.yaml:89117
path templateId  string
query accountId  string
200  application/json {success?: boolean, template?: {id?: string, name?: string, status?: string, category?: string, language?: string, components?: array of object, message_send_ttl_seconds?: integer, rejected_reason?: string, quality_score?: object}}  Template retrieved successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request (including an id the account cannot access) or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## updateWhatsAppTemplateById

```text
PATCH /v1/whatsapp/templates/id/{templateId}
Security  bearerAuth
Update template by id
Update one variant's components and/or its message_send_ttl_seconds by its Meta id. Name, language and category cannot change.
Source  zernio-python/openapi.yaml:89173
path templateId  string
body  application/json {accountId: string, components?: array of WhatsAppTemplateComponent minItems=1, message_send_ttl_seconds?: integer}
200  application/json {success?: boolean, template?: {id?: string, name?: string, language?: string, status?: string}}  Template updated successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The shared WhatsApp sandbox account: its templates are read-only.
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the update (including an id the account cannot access) or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## deleteWhatsAppTemplateById

```text
DELETE /v1/whatsapp/templates/id/{templateId}
Security  bearerAuth
Delete template by id
Delete one language variant by its Meta id. Other languages of the same name are untouched.
The name cannot be reused for 30 days once its last variant is deleted.
Source  zernio-python/openapi.yaml:89261
path templateId  string
query accountId  string
200  application/json {success?: boolean, scope?: string enum=["language"], language?: string, message?: string}  Variant deleted successfully
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The shared WhatsApp sandbox account: its templates are read-only.
404    Account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Meta rejected the request (including an id the account cannot access) or was unreachable. Meta 4xx statuses are forwarded as-is.
```

## listWhatsAppCatalogs

```text
GET /v1/whatsapp/catalogs
Security  bearerAuth
List the catalogs linked to a WhatsApp number
Lists the Meta Commerce catalogs connected to the number's WhatsApp Business Account.
Source  zernio-python/openapi.yaml:93485
query accountId  string
query catalogAccountId?  string
200  application/json {wabaId?: string, catalogs?: array of {id?: string, name?: string}}  Linked catalogs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## linkWhatsAppCatalog

```text
POST /v1/whatsapp/catalogs
Security  bearerAuth
Link a catalog to a WhatsApp number
Connects a Meta Commerce catalog (owned by the same business portfolio as the WhatsApp Business Account) to the number's WABA. The WhatsApp connection's own token cannot do this, so it needs `catalogAccountId` naming a facebook, instagram or metaads account whose Meta login carries catalog_management.
Source  zernio-python/openapi.yaml:93523
body  application/json {accountId: string, catalogAccountId?: string, catalogId: string}
201  application/json {wabaId?: string, catalogs?: array of {id?: string, name?: string}}  Linked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## unlinkWhatsAppCatalog

```text
DELETE /v1/whatsapp/catalogs
Security  bearerAuth
Unlink a catalog from a WhatsApp number
Source  zernio-python/openapi.yaml:93562
query accountId  string
query catalogAccountId?  string
query catalogId  string
200  application/json {success?: boolean, wabaId?: string, catalogId?: string}  Unlinked
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppCommerceSettings

```text
GET /v1/whatsapp/commerce-settings
Security  bearerAuth
Get a number's commerce settings
Whether the linked catalog is shown on the business profile (`isCatalogVisible`) and whether customers can build a cart (`isCartEnabled`).
Source  zernio-python/openapi.yaml:93588
query accountId  string
query catalogAccountId?  string
200  application/json {settings?: WhatsAppCommerceSettings}  Commerce settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppCommerceSettings

```text
PUT /v1/whatsapp/commerce-settings
Security  bearerAuth
Update a number's commerce settings
Source  zernio-python/openapi.yaml:93616
body  application/json {accountId: string, catalogAccountId?: string, isCartEnabled?: boolean, isCatalogVisible?: boolean}
200  application/json {settings?: WhatsAppCommerceSettings}  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CatalogPermissionDenied  The Meta login behind the account lacks catalog_management (code insufficient_permissions). The permission is pending Meta App Review: until it is approved, Meta grants it only to people with a role on Zernio's Meta app, so neither reconnecting nor passing catalogAccountId adds it for your connections.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppConversationalAutomation

```text
GET /v1/whatsapp/conversational-automation
Security  bearerAuth
Get ice breakers and commands
Read the number's conversational automation (Meta's `conversational_automation`): ice breaker prompts, slash commands and the welcome-message flag. A number with none set returns the empty configuration.
Source  zernio-python/openapi.yaml:93653
query accountId  string
200  application/json {data?: WhatsAppConversationalAutomation}  Current configuration
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setWhatsAppConversationalAutomation

```text
POST /v1/whatsapp/conversational-automation
Security  bearerAuth
Set ice breakers and commands
Set ice breaker prompts (up to 3, 80 characters each), slash commands (up to 30) and the welcome-message flag on the number. Only the fields you send are changed. A tapped prompt arrives as a normal `message.received` carrying its text.
Source  zernio-python/openapi.yaml:93683
body  application/json allOf({accountId: string}, WhatsAppConversationalAutomation)
200  application/json {success?: boolean}  Configuration updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWhatsAppConversationalAutomation

```text
DELETE /v1/whatsapp/conversational-automation
Security  bearerAuth
Clear ice breakers and commands
Remove every prompt and command and turn the welcome message off.
Source  zernio-python/openapi.yaml:93724
query accountId  string
200  application/json {success?: boolean}  Configuration cleared
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppBusinessProfile

```text
GET /v1/whatsapp/business-profile
Security  bearerAuth
Get business profile
Retrieve the WhatsApp Business profile for the account (about, address, description, email, websites, etc.).
Source  zernio-python/openapi.yaml:93756
query accountId  string
200  application/json {success?: boolean, businessProfile?: {about?: string, address?: string, description?: string, email?: string, profilePictureUrl?: string format="uri", websites?: array of string maxItems=2, vertical?: string}}  Business profile retrieved successfully
400    accountId is required or phone number ID not found
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppBusinessProfile

```text
POST /v1/whatsapp/business-profile
Security  bearerAuth
Update business profile
Update the WhatsApp Business profile. All fields are optional; only provided fields will be updated.
Constraints: about max 139 chars, description max 512 chars, max 2 websites.
Source  zernio-python/openapi.yaml:93802
body  application/json {accountId: string, about?: string maxLength=139, address?: string, description?: string maxLength=512, email?: string format="email", websites?: array of string format="uri" maxItems=2, vertical?: string, profilePictureHandle?: string}
200  application/json {success?: boolean, message?: string}  Business profile updated successfully
400    Validation error (field too long, too many websites, etc.)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadWhatsAppProfilePhoto

```text
POST /v1/whatsapp/business-profile/photo
Security  bearerAuth
Upload profile picture
Upload a new profile picture for the WhatsApp Business Profile.
Uses Meta's resumable upload API under the hood: creates an upload session,
uploads the image bytes, then updates the business profile with the resulting handle.
Source  zernio-python/openapi.yaml:93879
body  multipart/form-data {accountId: string, file: string format="binary"} or application/json {accountId: string, url: string format="uri"}
200  application/json {success?: boolean, message?: string}  Profile picture updated successfully
400    Invalid file type/URL, file too large, or missing parameters
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
422    Profile photo is locked for WhatsApp coexistence numbers (manage it in the WhatsApp Business app)
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppDisplayName

```text
GET /v1/whatsapp/business-profile/display-name
Security  bearerAuth
Get display name status
Fetch the current display name and its Meta review status for a WhatsApp Business account.
Display name changes require Meta approval and can take 1-3 business days.
Source  zernio-python/openapi.yaml:93943
query accountId  string
200  application/json {success?: boolean, displayName?: {name?: string, status?: string enum=["APPROVED", "PENDING_REVIEW", "DECLINED", "NONE"], phoneNumber?: string}}  Display name info retrieved
400    accountId is required
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found or accountId is not a valid ObjectId
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppDisplayName

```text
POST /v1/whatsapp/business-profile/display-name
Security  bearerAuth
Request display name change
Submit a display name change request for the WhatsApp Business account.
The new name must follow WhatsApp naming guidelines (3-512 characters, must represent your business).
Changes require Meta review and approval, which typically takes 1-3 business days.
Source  zernio-python/openapi.yaml:93986
body  application/json {accountId: string, displayName: string minLength=3 maxLength=512}
200  application/json {success?: boolean, message?: string, displayName?: {name?: string, status?: string enum=["PENDING_REVIEW"]}}  Display name change submitted for review
400    Invalid display name (too short, too long, or missing)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsappBusinessUsername

```text
GET /v1/whatsapp/business-profile/username
Security  bearerAuth
Get business username
Fetch the current WhatsApp Business username and its approval status.
Username status can be `approved` (active), `reserved` (pending activation), or `none` (no username set).
If Meta has not granted username management for the WhatsApp Business Account, the API returns the
standard error envelope with code `insufficient_permissions`.
Source  zernio-python/openapi.yaml:94041
query accountId  string
200  application/json {success?: boolean, username?: ['string', 'null'], status?: string enum=["approved", "reserved", "none"]}  Business username retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta has not granted username management for this WhatsApp Business Account (code insufficient_permissions)
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setWhatsappBusinessUsername

```text
POST /v1/whatsapp/business-profile/username
Security  bearerAuth
Set business username
Claim or transfer a WhatsApp Business username for the account.
Source  zernio-python/openapi.yaml:94083
body  application/json {accountId: string, username: string minLength=3 maxLength=35, transferAction?: string enum=["none", "force_transfer"] default="none"}
200  application/json {success?: boolean, username?: string, status?: string enum=["approved", "reserved", "none"]}  Username claimed successfully
400    Validation error or username unavailable (see error code in response)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta has not granted username management for this WhatsApp Business Account (code insufficient_permissions)
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWhatsappBusinessUsername

```text
DELETE /v1/whatsapp/business-profile/username
Security  bearerAuth
Delete business username
Release the currently claimed WhatsApp Business username from the account.
After deletion the username becomes available for other accounts to claim.
Source  zernio-python/openapi.yaml:94168
body  application/json {accountId: string}
200  application/json {success?: boolean}  Username deleted successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Meta has not granted username management for this WhatsApp Business Account (code insufficient_permissions)
404    WhatsApp account not found
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsappBusinessUsernameSuggestions

```text
GET /v1/whatsapp/business-profile/username/suggestions
Security  bearerAuth
Get username suggestions
Retrieve a list of available WhatsApp Business username suggestions based on the account's
business profile name. Use these to help users discover valid, unclaimed usernames.
Source  zernio-python/openapi.yaml:94211
query accountId  string
200  application/json {success?: boolean, suggestions?: array of string}  Username suggestions retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppBlockStatus

```text
GET /v1/whatsapp/block-users/status
Security  bearerAuth
Check if a user is blocked
Definitive blocked-state lookup for a single contact. Meta exposes no
membership endpoint, so this reads Zernio's blocklist mirror (kept in
sync by the block/unblock endpoints; the first call per account
backfills the mirror from Meta's full list). Constant-time regardless
of blocklist size.
Source  zernio-python/openapi.yaml:94439
query accountId  string
query user  string
200  application/json {blocked?: boolean}  Blocked state
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
```

## getWhatsAppBlockedUsers

```text
GET /v1/whatsapp/block-users
Security  bearerAuth
List blocked users
List the WhatsApp users blocked on this number. Cursor-paginated; pass
`nextCursor` back as `after` to fetch the next page. The blocklist holds
up to 64,000 users.
Source  zernio-python/openapi.yaml:94477
query accountId  string
query limit?  integer minimum=1 maximum=100
query after?  string
200  application/json {blockedUsers?: array of {waId?: string}, nextCursor?: ['string', 'null']}  Blocked users
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## blockWhatsAppUsers

```text
POST /v1/whatsapp/block-users
Security  bearerAuth
Block users
Block one or more WhatsApp users on this number. Blocked users cannot message your number or see that you are online, and your sends to them return an error.
Source  zernio-python/openapi.yaml:94514
body  application/json {accountId: string, users: array of string minItems=1 maxItems=1000}
200  application/json {blocked?: array of {input?: string, waId?: string}, failed?: array of {input?: string, errors?: array of string}}  Per-user results
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## unblockWhatsAppUsers

```text
DELETE /v1/whatsapp/block-users
Security  bearerAuth
Unblock users
Unblock one or more previously blocked WhatsApp users on this number.
Up to 1,000 users per request; per-user failures are reported in
`failed` without failing the rest of the batch.
Source  zernio-python/openapi.yaml:94577
body  application/json {accountId: string, users: array of string minItems=1 maxItems=1000}
200  application/json {unblocked?: array of {input?: string, waId?: string}, failed?: array of {input?: string, errors?: array of string}}  Per-user results
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWhatsAppAccountEvents

```text
GET /v1/whatsapp/account-events
Security  bearerAuth
List account notifications
Returns Meta-originated events recorded for a WhatsApp account, newest first:
Source  zernio-python/openapi.yaml:94636
query accountId  string
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {events?: array of {id?: string, accountId?: string, type?: string, severity?: string enum=["info", "success", "warning", "critical"], title?: string, detail?: ['string', 'null'], createdAt?: string format="date-time"}}  Recorded events, newest first
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppDataset

```text
GET /v1/whatsapp/dataset
Security  bearerAuth
Get CTWA conversions dataset
Returns the Meta Click-to-WhatsApp conversions dataset currently linked
to the WhatsApp account, if one has been provisioned. Reads only from
the stored `metadata.metaCapiDatasetId`, never hits Meta, never
creates a dataset. Use this to detect whether `POST /v1/whatsapp/conversions`
is configured for an account.
Source  zernio-python/openapi.yaml:94684
query accountId  string
200  application/json {datasetId?: ['string', 'null']}  Dataset lookup
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWhatsAppDataset

```text
POST /v1/whatsapp/dataset
Security  bearerAuth
Provision CTWA dataset
Creates (or fetches, if one already exists) the Meta dataset that
Click-to-WhatsApp ad events are reported against via the Conversions
API, and persists its ID on the account as `metadata.metaCapiDatasetId`.
Source  zernio-python/openapi.yaml:94717
body  application/json {accountId: string}
200  application/json {datasetId?: string, created?: boolean}  Dataset provisioned (or already present)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  InboxRequired  The account has no Inbox access (`code` is `INBOX_REQUIRED`): legacy plans need the Inbox add-on, usage-based plans include it. `trialAvailable` says whether a free trial can be started.
404    WhatsApp account not found
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
422    Account is missing `whatsapp_business_manage_events`. Reconnect required
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Upstream Meta failure during provisioning
```

## listWhatsAppGroupChats

```text
GET /v1/whatsapp/wa-groups
Security  bearerAuth
List active groups
List active WhatsApp group chats for a business phone number.
These are actual WhatsApp group conversations on the platform.
Source  zernio-python/openapi.yaml:98986
query accountId  string
query limit?  integer default=25 maximum=1024
query after?  string
200  application/json {groups?: array of {id?: string, subject?: string, createdAt?: string}, paging?: {cursors?: {after?: string, before?: string}}}  List of active groups
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWhatsAppGroupChat

```text
POST /v1/whatsapp/wa-groups
Security  bearerAuth
Create group
Create a new WhatsApp group chat. Returns the group ID and optionally an invite link.
Source  zernio-python/openapi.yaml:99033
body  application/json {accountId: string, subject: string maxLength=128, description?: string maxLength=2048, joinApprovalMode?: string enum=["approval_required", "auto_approve"]}
201  application/json {success?: boolean, group?: {groupId?: string, inviteLink?: string}}  Group created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWhatsAppGroupChat

```text
GET /v1/whatsapp/wa-groups/{groupId}
Security  bearerAuth
Get group info
Retrieve metadata about a WhatsApp group including subject, description,
participants, and settings.
Source  zernio-python/openapi.yaml:99082
path groupId  string
query accountId  string
200  application/json {success?: boolean, group?: {id?: string, subject?: string, description?: string, joinApprovalMode?: string, participants?: array of {user?: string, admin?: string}, participantCount?: integer, createdAt?: integer, isSuspended?: boolean}}  Group info
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWhatsAppGroupChat

```text
POST /v1/whatsapp/wa-groups/{groupId}
Security  bearerAuth
Update group settings
Update the subject, description, or join approval mode of a WhatsApp group.
Source  zernio-python/openapi.yaml:99131
path groupId  string
query accountId  string
body  application/json {subject?: string maxLength=128, description?: string maxLength=2048, joinApprovalMode?: string enum=["approval_required", "auto_approve"]}
200  application/json {success?: boolean, message?: string}  Group updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWhatsAppGroupChat

```text
DELETE /v1/whatsapp/wa-groups/{groupId}
Security  bearerAuth
Delete group
Delete a WhatsApp group and remove all participants.
Source  zernio-python/openapi.yaml:99173
path groupId  string
query accountId  string
200  application/json {success?: boolean, message?: string}  Group deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addWhatsAppGroupParticipants

```text
POST /v1/whatsapp/wa-groups/{groupId}/participants
Security  bearerAuth
Add participants
Add participants to a WhatsApp group. Maximum 8 participants per request. A group holds at most 8 participants in total (a Meta limit), so later requests cannot grow a group past 8. Meta documents groups as invite-only, so people normally join through the group's invite link.
Source  zernio-python/openapi.yaml:99207
path groupId  string
query accountId  string
body  application/json {phoneNumbers: array of string maxItems=8}
200  application/json {success?: boolean, message?: string}  Participants added
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeWhatsAppGroupParticipants

```text
DELETE /v1/whatsapp/wa-groups/{groupId}/participants
Security  bearerAuth
Remove participants
Remove participants from a WhatsApp group.
Source  zernio-python/openapi.yaml:99251
path groupId  string
query accountId  string
body  application/json {phoneNumbers: array of string}
200  application/json {success?: boolean, message?: string}  Participants removed
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWhatsAppGroupInviteLink

```text
POST /v1/whatsapp/wa-groups/{groupId}/invite-link
Security  bearerAuth
Create invite link
Create a new invite link for a WhatsApp group. The previous link is revoked.
Source  zernio-python/openapi.yaml:99296
path groupId  string
query accountId  string
200  application/json {success?: boolean, inviteLink?: string}  Invite link created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWhatsAppGroupJoinRequests

```text
GET /v1/whatsapp/wa-groups/{groupId}/join-requests
Security  bearerAuth
List join requests
List pending join requests for a WhatsApp group (only for groups with approval_required mode).
Source  zernio-python/openapi.yaml:99329
path groupId  string
query accountId  string
200  application/json {success?: boolean, joinRequests?: array of {user?: string, timestamp?: integer}}  Join requests
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## approveWhatsAppGroupJoinRequests

```text
POST /v1/whatsapp/wa-groups/{groupId}/join-requests
Security  bearerAuth
Approve join requests
Approve pending join requests for a WhatsApp group.
Source  zernio-python/openapi.yaml:99366
path groupId  string
query accountId  string
body  application/json {phoneNumbers: array of string}
200  application/json {success?: boolean, message?: string}  Requests approved
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## rejectWhatsAppGroupJoinRequests

```text
DELETE /v1/whatsapp/wa-groups/{groupId}/join-requests
Security  bearerAuth
Reject join requests
Reject pending join requests for a WhatsApp group.
Source  zernio-python/openapi.yaml:99409
path groupId  string
query accountId  string
body  application/json {phoneNumbers: array of string}
200  application/json {success?: boolean, message?: string}  Requests rejected
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listWhatsAppConversions

```text
GET /v1/whatsapp/conversions
Security  bearerAuth
List conversion events
Returns the most recent conversion events sent through `POST /v1/whatsapp/conversions` for the given WhatsApp account.
Source  zernio-python/openapi.yaml:136608
query accountId  string
query limit?  integer default=50 minimum=1 maximum=200
200  application/json {events?: array of {timestamp?: string format="date-time", eventName?: string, eventId?: ['string', 'null'], hasClickId?: ['boolean', 'null'], conversationId?: ['string', 'null'], eventsReceived?: ['integer', 'null'], eventsFailed?: ['integer', 'null'], traceId?: ['string', 'null'], durationMs?: ['integer', 'null']}}  Recent conversion events
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    WhatsApp account not found.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendWhatsAppConversion

```text
POST /v1/whatsapp/conversions
Security  bearerAuth
Send WhatsApp conversion event
Forward a WhatsApp Business Messaging conversion event to Meta's Conversions API with `action_source = business_messaging` and `messaging_channel = whatsapp`.
Source  zernio-python/openapi.yaml:136690
header Idempotency-Key?  string maxLength=255
body  application/json {accountId: string minLength=1, eventName: string enum=["LeadSubmitted", "QualifiedLead", "Purchase", "AddToCart", "InitiateCheckout", "ViewContent", "OrderCreated", "OrderCanceled", "OrderReturned"], eventTime?: number, eventId: string minLength=1, conversationId?: string minLength=1, phoneE164?: string minLength=1, pageId?: string, value?: number, currency?: string minLength=3 maxLength=3, contentIds?: array of string, email?: string format="email", externalId?: string, testCode?: string}
200  application/json {platform?: string enum=["metaads"], eventsReceived?: integer, eventsFailed?: integer, failures?: array of {eventIndex?: integer, eventId?: string, message?: string, code?: oneOf(string, integer), platformError?: object}, traceId?: string, platformMessages?: array of string, testCode?: ['string', 'null']}  Event submitted to Meta. Inspect `eventsFailed` and `failures[]`
to detect partial failures. A 200 does not mean Meta accepted the
event; the status reflects "request reached Meta" only.
400    Invalid body, including a `test_event_code` that is not a non-empty string, or `testCode` and `test_event_code` with different values (`param: test_event_code`).
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Conversation not found.
409  IdempotencyKeyInFlightOrParked  Same Idempotency-Key still processing; retry after a short backoff
422    Configuration missing (no `metaCapiDatasetId` on the account, set
it via POST /v1/whatsapp/dataset) OR the resolved conversation has
no captured `ctwa_clid`, OR the `Idempotency-Key` was reused with a
different body.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Voice](85-voice.md)

Next · [Version 1 · WhatsApp Calling](87-whatsapp-calling.md)
