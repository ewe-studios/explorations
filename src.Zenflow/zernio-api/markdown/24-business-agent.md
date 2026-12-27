# Version 1 · Business Agent

The Business Agent group contains 55 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Business Agent operation"]
```


```mermaid
flowchart TD
    N0_0["getBusinessAgentStatus"] --> N0_1["Success 200"]
    N1_0["Other responses for getBusinessAgentStatus"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getBusinessAgentStatus

```text
GET /v1/accounts/{accountId}/business-agent
Security  bearerAuth
Get agent setup status
One read that says where the merchant is with the Meta Business Agent. It reports:
Source  zernio-python/openapi.yaml:137600
path accountId  string
200  application/json BusinessAgentStatus  Setup status
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## onboardBusinessAgent

```text
POST /v1/accounts/{accountId}/business-agent/onboard
Security  bearerAuth
Create the agent
Creates the Meta Business Agent on the number and schedules Meta's data preparation.
Source  zernio-python/openapi.yaml:137638
path accountId  string
201  application/json {agentId: string}  Agent created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409    Meta rejected the state change (code business_agent_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentSettings

```text
GET /v1/accounts/{accountId}/business-agent/settings
Security  bearerAuth
List agent settings
Settings of every agent configured on the number (normally one). Pass `agentId` to read one.
Source  zernio-python/openapi.yaml:137684
path accountId  string
query agentId?  string
200  application/json {settings: array of BusinessAgentSettings}  Settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentSettings

```text
PATCH /v1/accounts/{accountId}/business-agent/settings
Security  bearerAuth
Update agent settings
Partial update: fields you omit keep their value.
Source  zernio-python/openapi.yaml:137714
path accountId  string
query agentId?  string
body  application/json {rollout?: {enabled: boolean}, handoff?: {enabled: boolean, message?: string maxLength=1024, message_selection?: string enum=["DEFAULT", "AGENT", "CUSTOM"]}, followup?: {enabled: boolean, followup_interval_in_seconds?: integer enum=[0, 300, 900, 1800, 3600, 7200, 28800, 86400], message?: string maxLength=1024}, ai_audience?: string enum=["EVERYONE", "ALLOWLISTED_ONLY"], never_say_phrases?: array of string}
200  application/json BusinessAgentSettings  Updated settings
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentAllowlist

```text
GET /v1/accounts/{accountId}/business-agent/allowlist
Security  bearerAuth
List allowlisted consumers
Consumers the agent answers while `ai_audience` is ALLOWLISTED_ONLY.
Source  zernio-python/openapi.yaml:137776
path accountId  string
200  application/json {entries: array of BusinessAgentAllowlistEntry}  Allowlist
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addBusinessAgentAllowlistEntry

```text
POST /v1/accounts/{accountId}/business-agent/allowlist
Security  bearerAuth
Allowlist a consumer
One E.164 number per call. Not idempotent.
Source  zernio-python/openapi.yaml:137805
path accountId  string
body  application/json {consumer_phone_number: string}
201  application/json BusinessAgentAllowlistEntry  Entry added
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## removeBusinessAgentAllowlistEntry

```text
DELETE /v1/accounts/{accountId}/business-agent/allowlist/{entryId}
Security  bearerAuth
Remove an allowlisted consumer
Source  zernio-python/openapi.yaml:137838
path accountId  string
path entryId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentBusinessInformation

```text
GET /v1/accounts/{accountId}/business-agent/business-information
Security  bearerAuth
Get business information
Payment methods, return policy, how to buy, shipping, description and contact details the agent answers from. Empty values until configured.
Source  zernio-python/openapi.yaml:137858
path accountId  string
200  application/json BusinessAgentBusinessInformation  Business information
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replaceBusinessAgentBusinessInformation

```text
PUT /v1/accounts/{accountId}/business-agent/business-information
Security  bearerAuth
Replace business information
Full replacement: every field you send overwrites the stored value; fields you omit are cleared.
Source  zernio-python/openapi.yaml:137881
path accountId  string
body  application/json BusinessAgentBusinessInformation
200  application/json BusinessAgentBusinessInformation  Stored business information
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## resetBusinessAgentBusinessInformation

```text
DELETE /v1/accounts/{accountId}/business-agent/business-information
Security  bearerAuth
Reset business information
Source  zernio-python/openapi.yaml:137909
path accountId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentFaqs

```text
GET /v1/accounts/{accountId}/business-agent/faqs
Security  bearerAuth
List FAQs
Source  zernio-python/openapi.yaml:137928
path accountId  string
200  application/json {faqs: array of BusinessAgentFaq}  FAQs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBusinessAgentFaq

```text
POST /v1/accounts/{accountId}/business-agent/faqs
Security  bearerAuth
Create a FAQ
One specific question per entry; beyond a few hundred entries retrieval quality drops. Not idempotent.
Source  zernio-python/openapi.yaml:137956
path accountId  string
body  application/json BusinessAgentFaqInput
201  application/json BusinessAgentFaq  FAQ created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409    Meta rejected the entry (code business_agent_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentFaq

```text
GET /v1/accounts/{accountId}/business-agent/faqs/{faqId}
Security  bearerAuth
Get a FAQ
Source  zernio-python/openapi.yaml:137991
path accountId  string
path faqId  string
200  application/json BusinessAgentFaq  FAQ
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentFaq

```text
PUT /v1/accounts/{accountId}/business-agent/faqs/{faqId}
Security  bearerAuth
Update a FAQ
Source  zernio-python/openapi.yaml:138014
path accountId  string
path faqId  string
body  application/json BusinessAgentFaqInput
200  application/json BusinessAgentFaq  FAQ updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentFaq

```text
DELETE /v1/accounts/{accountId}/business-agent/faqs/{faqId}
Security  bearerAuth
Delete a FAQ
Source  zernio-python/openapi.yaml:138042
path accountId  string
path faqId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentWebsites

```text
GET /v1/accounts/{accountId}/business-agent/websites
Security  bearerAuth
List crawled websites
Source  zernio-python/openapi.yaml:138062
path accountId  string
200  application/json {websites: array of BusinessAgentWebsite}  Websites
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## addBusinessAgentWebsite

```text
POST /v1/accounts/{accountId}/business-agent/websites
Security  bearerAuth
Add a website to crawl
Meta crawls the site into the agent knowledge and recrawls it periodically; check `crawl_status` and `crawl_error` on read. Not idempotent.
Source  zernio-python/openapi.yaml:138090
path accountId  string
body  application/json BusinessAgentWebsiteInput
201  application/json BusinessAgentWebsite  Website added
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentWebsite

```text
GET /v1/accounts/{accountId}/business-agent/websites/{websiteId}
Security  bearerAuth
Get a crawled website
Source  zernio-python/openapi.yaml:138119
path accountId  string
path websiteId  string
200  application/json BusinessAgentWebsite  Website
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentWebsite

```text
PUT /v1/accounts/{accountId}/business-agent/websites/{websiteId}
Security  bearerAuth
Update a crawled website
Source  zernio-python/openapi.yaml:138142
path accountId  string
path websiteId  string
body  application/json BusinessAgentWebsiteInput
200  application/json BusinessAgentWebsite  Website updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentWebsite

```text
DELETE /v1/accounts/{accountId}/business-agent/websites/{websiteId}
Security  bearerAuth
Remove a crawled website
Source  zernio-python/openapi.yaml:138170
path accountId  string
path websiteId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentFiles

```text
GET /v1/accounts/{accountId}/business-agent/files
Security  bearerAuth
List knowledge files
Source  zernio-python/openapi.yaml:138190
path accountId  string
200  application/json {files: array of BusinessAgentKnowledgeFile}  Files
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## uploadBusinessAgentFile

```text
POST /v1/accounts/{accountId}/business-agent/files
Security  bearerAuth
Upload a knowledge file
Uploads a knowledge file. Not idempotent.
Source  zernio-python/openapi.yaml:138218
path accountId  string
body  application/json {url: string format="uri", fileName?: string} or multipart/form-data {file: string format="binary", fileName?: string}
201  application/json BusinessAgentKnowledgeFile  File uploaded
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
413    File larger than 100 MB (code payload_too_large). A multipart body above the request limit is rejected by the host before the route runs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentFile

```text
GET /v1/accounts/{accountId}/business-agent/files/{fileId}
Security  bearerAuth
Get a knowledge file
Source  zernio-python/openapi.yaml:138268
path accountId  string
path fileId  string
200  application/json BusinessAgentKnowledgeFile  File
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentFile

```text
DELETE /v1/accounts/{accountId}/business-agent/files/{fileId}
Security  bearerAuth
Delete a knowledge file
Source  zernio-python/openapi.yaml:138291
path accountId  string
path fileId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentSkills

```text
GET /v1/accounts/{accountId}/business-agent/skills
Security  bearerAuth
List skills
Source  zernio-python/openapi.yaml:138311
path accountId  string
200  application/json {skills: array of BusinessAgentSkill}  Skills
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBusinessAgentSkill

```text
POST /v1/accounts/{accountId}/business-agent/skills
Security  bearerAuth
Create a skill
Behavioral instructions in the brand voice. Reads back `pending_review` until Meta content review passes it. Not idempotent.
Source  zernio-python/openapi.yaml:138339
path accountId  string
body  application/json BusinessAgentSkillInput
201  application/json BusinessAgentSkill  Skill created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentSkill

```text
GET /v1/accounts/{accountId}/business-agent/skills/{skillId}
Security  bearerAuth
Get a skill
Source  zernio-python/openapi.yaml:138368
path accountId  string
path skillId  string
200  application/json BusinessAgentSkill  Skill
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentSkill

```text
PUT /v1/accounts/{accountId}/business-agent/skills/{skillId}
Security  bearerAuth
Update a skill
Source  zernio-python/openapi.yaml:138391
path accountId  string
path skillId  string
body  application/json BusinessAgentSkillInput
200  application/json BusinessAgentSkill  Skill updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentSkill

```text
DELETE /v1/accounts/{accountId}/business-agent/skills/{skillId}
Security  bearerAuth
Delete a skill
Source  zernio-python/openapi.yaml:138419
path accountId  string
path skillId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentUiSkills

```text
GET /v1/accounts/{accountId}/business-agent/ui-skills
Security  bearerAuth
List UI skills
Cursor paged; follow `paging.cursors.after` until `paging.next` is absent.
Source  zernio-python/openapi.yaml:138439
path accountId  string
query before?  string
query after?  string
query limit?  integer minimum=1 maximum=100
200  application/json {uiSkills: array of BusinessAgentUiSkill, paging?: object}  UI skills
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBusinessAgentUiSkill

```text
POST /v1/accounts/{accountId}/business-agent/ui-skills
Security  bearerAuth
Create a UI skill
Tells the agent when to send a rich component (CTA URL button, image, carousel, list, reply buttons, location, Flow) and what to put in it. Not idempotent.
Source  zernio-python/openapi.yaml:138472
path accountId  string
body  application/json BusinessAgentUiSkillInput
201  application/json BusinessAgentUiSkill  UI skill created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentUiSkill

```text
GET /v1/accounts/{accountId}/business-agent/ui-skills/{uiSkillId}
Security  bearerAuth
Get a UI skill
Source  zernio-python/openapi.yaml:138501
path accountId  string
path uiSkillId  string
200  application/json BusinessAgentUiSkill  UI skill
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentUiSkill

```text
PUT /v1/accounts/{accountId}/business-agent/ui-skills/{uiSkillId}
Security  bearerAuth
Update a UI skill
Source  zernio-python/openapi.yaml:138524
path accountId  string
path uiSkillId  string
body  application/json BusinessAgentUiSkillInput
200  application/json BusinessAgentUiSkill  UI skill updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentUiSkill

```text
DELETE /v1/accounts/{accountId}/business-agent/ui-skills/{uiSkillId}
Security  bearerAuth
Delete a UI skill
Source  zernio-python/openapi.yaml:138552
path accountId  string
path uiSkillId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentConnectors

```text
GET /v1/accounts/{accountId}/business-agent/connectors
Security  bearerAuth
List connectors
External APIs the agent may call. `connection_status` says whether Meta can currently reach each one.
Source  zernio-python/openapi.yaml:138572
path accountId  string
200  application/json {connectors: array of BusinessAgentConnector}  Connectors
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBusinessAgentConnector

```text
POST /v1/accounts/{accountId}/business-agent/connectors
Security  bearerAuth
Create a connector
Base URL plus how to authenticate (OAuth client credentials, API key or none). Names are unique per number. Not idempotent.
Source  zernio-python/openapi.yaml:138601
path accountId  string
body  application/json BusinessAgentConnectorInput
201  application/json BusinessAgentConnector  Connector created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409    A connector with that name already exists (code business_agent_conflict).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentConnector

```text
GET /v1/accounts/{accountId}/business-agent/connectors/{connectorId}
Security  bearerAuth
Get a connector
Source  zernio-python/openapi.yaml:138636
path accountId  string
path connectorId  string
200  application/json BusinessAgentConnector  Connector
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentConnector

```text
PUT /v1/accounts/{accountId}/business-agent/connectors/{connectorId}
Security  bearerAuth
Update a connector
Source  zernio-python/openapi.yaml:138659
path accountId  string
path connectorId  string
body  application/json BusinessAgentConnectorInput
200  application/json BusinessAgentConnector  Connector updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentConnector

```text
DELETE /v1/accounts/{accountId}/business-agent/connectors/{connectorId}
Security  bearerAuth
Delete a connector
Source  zernio-python/openapi.yaml:138687
path accountId  string
path connectorId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## setBusinessAgentConnectorCredentials

```text
POST /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/credentials
Security  bearerAuth
Set connector credentials
Set or rotate the connector's credentials in place: `kind: api_key`, `kind: oauth`
(client credentials) or `kind: certificate` (mTLS client certificate). Meta has no call
that removes a credential layer; change the connector's `auth_type` or delete it instead.
Source  zernio-python/openapi.yaml:138707
path accountId  string
path connectorId  string
body  application/json oneOf({kind: string enum=["api_key"], api_key_config: BusinessAgentApiKeyConfig}, {kind: string enum=["oauth"], oauth_config: BusinessAgentOAuthClientCredentials}, {kind: string enum=["certificate"], client_certificate: string, client_key: string, ca_certificate?: string})
200  application/json BusinessAgentConnector  Connector with the new credential metadata
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## refreshBusinessAgentConnectorTools

```text
POST /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/refresh-tools
Security  bearerAuth
Refresh MCP connector tools
Re-discovers the tools of an MCP connector. A failed discovery keeps the previous tool set and reports an ERROR sync status inside a 200.
Source  zernio-python/openapi.yaml:138758
path accountId  string
path connectorId  string
200  application/json BusinessAgentConnector  Connector with updated tool sync metadata
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentConnectorLogs

```text
GET /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/logs
Security  bearerAuth
Get connector failure logs
Third-party failures over the last 7 days (window at most 7 days, default the last 24 hours). Each entry carries `failure_code_name` and `error_message`.
Source  zernio-python/openapi.yaml:138783
path accountId  string
path connectorId  string
query startTime?  integer
query endTime?  integer
query limit?  integer minimum=1 maximum=1000
query toolId?  string
query includeStats?  boolean
query summaryOnly?  boolean
query topN?  integer minimum=1 maximum=50
200  application/json {data?: array of object, stats?: object}  Logs
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listBusinessAgentConnectorTools

```text
GET /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/tools
Security  bearerAuth
List connector tools
Source  zernio-python/openapi.yaml:138819
path accountId  string
path connectorId  string
200  application/json {tools: array of BusinessAgentConnectorTool}  Tools
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createBusinessAgentConnectorTool

```text
POST /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/tools
Security  bearerAuth
Create a connector tool
One operation on the connector, with the request definition Meta uses to build the outbound call from the conversation. Type the body params explicitly. Not idempotent.
Source  zernio-python/openapi.yaml:138848
path accountId  string
path connectorId  string
body  application/json BusinessAgentConnectorToolInput
201  application/json BusinessAgentConnectorTool  Tool created
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentConnectorTool

```text
GET /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{toolId}
Security  bearerAuth
Get a connector tool
Source  zernio-python/openapi.yaml:138878
path accountId  string
path connectorId  string
path toolId  string
200  application/json BusinessAgentConnectorTool  Tool
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateBusinessAgentConnectorTool

```text
PUT /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{toolId}
Security  bearerAuth
Update a connector tool
Source  zernio-python/openapi.yaml:138902
path accountId  string
path connectorId  string
path toolId  string
body  application/json BusinessAgentConnectorToolInput
200  application/json BusinessAgentConnectorTool  Tool updated
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteBusinessAgentConnectorTool

```text
DELETE /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{toolId}
Security  bearerAuth
Delete a connector tool
Source  zernio-python/openapi.yaml:138931
path accountId  string
path connectorId  string
path toolId  string
200  application/json {success: boolean}  Deleted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## runBusinessAgentConnectorTool

```text
POST /v1/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{toolId}/run
Security  bearerAuth
Run a connector tool once
Executes the tool against the merchant API and returns the raw upstream result, to check a connector before the agent relies on it.
Source  zernio-python/openapi.yaml:138952
path accountId  string
path connectorId  string
path toolId  string
body  application/json {input: string}
200  application/json {output?: string, status?: string}  Tool result
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentBudget

```text
GET /v1/accounts/{accountId}/business-agent/budget
Security  bearerAuth
Get usage budgets
Caps over rolling windows for the Business Manager that owns the number. An empty list means unlimited.
Source  zernio-python/openapi.yaml:138991
path accountId  string
200  application/json {budgets: array of BusinessAgentBudget}  Budgets
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## replaceBusinessAgentBudget

```text
PUT /v1/accounts/{accountId}/business-agent/budget
Security  bearerAuth
Replace usage budgets
The full desired set: budgets left out are removed, an empty list returns to unlimited. Pass `budget_id` to edit one in place. When a cap is hit the agent finishes its turn, stops answering and hands the thread to a human until the window rolls over.
Source  zernio-python/openapi.yaml:139020
path accountId  string
body  application/json {budgets: array of BusinessAgentBudget}
200  application/json {budgets: array of BusinessAgentBudget}  Budgets after the update
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## sendBusinessAgentTestMessage

```text
POST /v1/accounts/{accountId}/business-agent/test-messages
Security  bearerAuth
Send a test message
Runs the message through the full agent pipeline in Meta sandbox with no WhatsApp user and no token billing. Pass back `conversationId` to continue a thread. Meta rate-limits it per number per hour.
Source  zernio-python/openapi.yaml:139061
path accountId  string
body  application/json {message: string maxLength=4096, conversationId?: string}
200  application/json BusinessAgentTestMessageResponse  Agent reply
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429    Meta hourly test-message limit reached (code rate_limited, Retry-After when known).
```

## sendBusinessAgentEvent

```text
POST /v1/accounts/{accountId}/business-agent/events
Security  bearerAuth
Send a business event
Tell the agent something happened in your systems (order shipped, document verified) so it messages the consumer about it. The consumer must already have a conversation with the number. Answers 202 with the event id; poll it for the outcome.
Source  zernio-python/openapi.yaml:139095
path accountId  string
body  application/json {to: string, type: string maxLength=256, description: string maxLength=1024, payload: string maxLength=4096}
202  application/json {status: string, agent_event_id?: string}  Event accepted
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getBusinessAgentEvent

```text
GET /v1/accounts/{accountId}/business-agent/events/{eventId}
Security  bearerAuth
Get a business event status
Source  zernio-python/openapi.yaml:139136
path accountId  string
path eventId  string
200  application/json BusinessAgentEventStatus  Event status
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequired  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## readBusinessAgentEvals

```text
GET /v1/accounts/{accountId}/business-agent/evals
Security  bearerAuth
Read evaluation data
Without query parameters, lists the evaluation scenarios (`eval_cases`). With `jobId`,
polls a run started with POST. With `summaryIds`, returns the aggregated insight reports.
With `evalIds`, returns per-conversation evaluation details. One of the three at a time.
Source  zernio-python/openapi.yaml:139160
path accountId  string
query jobId?  string
query summaryIds?  string
query evalIds?  string
200  application/json object  Evaluation data as Meta returns it for the selected read
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## startBusinessAgentEvalRun

```text
POST /v1/accounts/{accountId}/business-agent/evals
Security  bearerAuth
Start an evaluation run
Simulates the given scenarios against the agent and scores them. Answers 202 with a `job_id` to poll with GET.
Source  zernio-python/openapi.yaml:139189
path accountId  string
body  application/json {evalCaseIds: array of string minItems=1 maxItems=100}
202  application/json {job_id: string, status: string}  Run started
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  BusinessAgentForbidden  Inbox access required (legacy plans need the Inbox add-on), the WhatsApp token lacks the Business Agent permissions (code reconnect_required), or the merchant has not accepted the Meta Business Agent terms in WhatsApp Manager (code business_agent_terms_not_accepted).
404  BusinessAgentNotFound  Account not found, or no agent exists on the number yet or the referenced item does not exist (code business_agent_not_found).
409  AccountConnectionRequiredOrParked  The account exists but is inactive or needs reconnection. Reconnect it, then read GET /v1/accounts for its current account ID before retrying. Code: ads_connection_required.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Broadcasts](23-broadcasts.md)

Next · [Version 1 · CRM](25-crm.md)
