# Version 1 · CRM

The CRM group contains 9 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["CRM operation"]
```


```mermaid
flowchart TD
    N0_0["searchCrmContacts"] --> N0_1["Success 200"]
    N1_0["Other responses for searchCrmContacts"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## searchCrmContacts

```text
GET /v1/crm/{accountId}/contacts/search
Security  bearerAuth
Search CRM contacts
Find people in the connected CRM by free text, email or phone. Send exactly one of `q`, `email` or `phone`.
Source  zernio-python/openapi.yaml:75017
path accountId  string
query q?  string minLength=2 maxLength=200
query email?  string format="email"
query phone?  string
query properties?  string
query includeRaw?  boolean default=false
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {contacts: array of CrmContact, nextCursor: ['string', 'null']}  Matching contacts, one page.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## createCrmContact

```text
POST /v1/crm/{accountId}/contacts
Security  bearerAuth
Create a CRM contact
Create a person in the connected CRM. HubSpot creates a contact. Salesforce creates a Lead or a Contact: `createAs`, else the connection's `createAs` setting (default `lead`).
Source  zernio-python/openapi.yaml:75097
path accountId  string
body  application/json allOf(CrmContactInput, {createAs?: string enum=["lead", "contact"]})
201  application/json {contact: CrmContact}  The created contact, read back from the CRM.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  CrmConflict  `crm_duplicate_record`: the CRM refused a duplicate (HubSpot: the email belongs to another contact; Salesforce: a duplicate rule; LeadConnector: a location that does not allow duplicate contacts). `details.existingId` is the existing record when the CRM names it.
422  CrmValidationFailed  The CRM refused the values: a validation rule, a required field, a bad picklist value or an unknown field. Code `crm_validation_failed`; `details.errors` lists the CRM's own errors, each with `code`, `message` and the `fields` at fault when the CRM names them.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## getCrmContact

```text
GET /v1/crm/{accountId}/contacts/{contactId}
Security  bearerAuth
Get a CRM contact
Read one person from the connected CRM. On Salesforce the id can be a Contact (`003...`) or a Lead (`00Q...`).
Source  zernio-python/openapi.yaml:75164
path accountId  string
path contactId  string
query properties?  string
query includeRaw?  boolean default=false
200  application/json {contact: CrmContact}  The contact.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## updateCrmContact

```text
PATCH /v1/crm/{accountId}/contacts/{contactId}
Security  bearerAuth
Update a CRM contact
Change fields on a person in the connected CRM. Send only what changes; `null` clears a field. Native fields go in `properties`.
Source  zernio-python/openapi.yaml:75203
path accountId  string
path contactId  string
body  application/json CrmContactInput
200  application/json {contact: CrmContact}  The updated contact, read back from the CRM.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  CrmConflict  `crm_duplicate_record`: the CRM refused a duplicate (HubSpot: the email belongs to another contact; Salesforce: a duplicate rule; LeadConnector: a location that does not allow duplicate contacts). `details.existingId` is the existing record when the CRM names it.
422  CrmValidationFailed  The CRM refused the values: a validation rule, a required field, a bad picklist value or an unknown field. Code `crm_validation_failed`; `details.errors` lists the CRM's own errors, each with `code`, `message` and the `fields` at fault when the CRM names them.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## createCrmActivity

```text
POST /v1/crm/{accountId}/contacts/{contactId}/activities
Security  bearerAuth
Log a CRM activity
Log something that happened with a person on their CRM record.
Source  zernio-python/openapi.yaml:75255
path accountId  string
path contactId  string
body  application/json {body: string minLength=1 maxLength=30000, subject?: string maxLength=255, channel?: string enum=["whatsapp", "sms", "email", "call", "meeting", "instagram", "messenger", "telegram", "other"] default="other", direction?: string enum=["inbound", "outbound"], occurredAt?: string format="date-time"}
201  application/json {activity: CrmActivity}  The logged activity.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
422  CrmValidationFailed  The CRM refused the values: a validation rule, a required field, a bad picklist value or an unknown field. Code `crm_validation_failed`; `details.errors` lists the CRM's own errors, each with `code`, `message` and the `fields` at fault when the CRM names them.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## listCrmDeals

```text
GET /v1/crm/{accountId}/deals
Security  bearerAuth
List CRM deals
List deals (HubSpot) or Opportunities (Salesforce), most recently changed first, or a LeadConnector location's opportunities in LeadConnector's own order.
Source  zernio-python/openapi.yaml:75335
path accountId  string
query stage?  string maxLength=100
query updatedSince?  string format="date-time"
query properties?  string
query includeRaw?  boolean default=false
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {deals: array of CrmDeal, nextCursor: ['string', 'null']}  One page of deals.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## getCrmDeal

```text
GET /v1/crm/{accountId}/deals/{dealId}
Security  bearerAuth
Get a CRM deal
Read one deal (HubSpot), Opportunity (Salesforce) or opportunity (LeadConnector) with its contacts.
Source  zernio-python/openapi.yaml:75392
path accountId  string
path dealId  string
query properties?  string
query includeRaw?  boolean default=false
200  application/json {deal: CrmDeal}  The deal.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## updateCrmDeal

```text
PATCH /v1/crm/{accountId}/deals/{dealId}
Security  bearerAuth
Update a CRM deal
Move a deal to another stage, or change its amount, close date, owner or native fields. Send only what changes.
Source  zernio-python/openapi.yaml:75431
path accountId  string
path dealId  string
body  application/json {name?: string maxLength=120, stage?: string maxLength=100, amount?: ['number', 'null'], currency?: string, closeDate?: ['string', 'null'] format="date", ownerId?: string, properties?: CrmNativeProperties}
200  application/json {deal: CrmDeal}  The updated deal, read back from the CRM.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
422  CrmValidationFailed  The CRM refused the values: a validation rule, a required field, a bad picklist value or an unknown field. Code `crm_validation_failed`; `details.errors` lists the CRM's own errors, each with `code`, `message` and the `fields` at fault when the CRM names them.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## listCrmOwners

```text
GET /v1/crm/{accountId}/owners
Security  bearerAuth
List CRM owners
List the users records can be assigned to: HubSpot owners, active standard Salesforce users, or the LeadConnector location's users. Use an `id` as `ownerId` on contacts and deals.
Source  zernio-python/openapi.yaml:75508
path accountId  string
query includeRaw?  boolean default=false
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {owners: array of CrmOwner, nextCursor: ['string', 'null']}  One page of owners.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  CrmForbidden  `crm_scope_missing`: the connection did not grant a scope this call needs (`details.scope`), typically a HubSpot optional scope added after the portal connected, or a LeadConnector scope (such as `users.readonly`) added after the location installed the app. Reconnect the CRM and approve it; the account id stays the same.
404  CrmNotFound  `account_not_found`: the accountId is not a CRM account you can access. `crm_record_not_found`: the CRM has no record with this id (deleted, merged, or another object type).
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
429  CrmRateLimited  Zernio paces every connection inside its CRM limits (HubSpot per portal, Salesforce per org, LeadConnector per location, shared with the conversation sync). Code `rate_limited`; wait for `Retry-After` seconds.
502  UpstreamFailure  The platform returned a server error.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Business Agent](24-business-agent.md)

Next · [Version 1 · Calendar](26-calendar.md)
