# Version 1 · Lead Gen

The Lead Gen group contains 12 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Lead Gen operation"]
```


```mermaid
flowchart TD
    N0_0["listLeads"] --> N0_1["Success 200"]
    N1_0["Other responses for listLeads"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## listLeads

```text
GET /v1/ads/leads
Security  bearerAuth
List submitted leads
Lists the leads submitted through your Meta, Google or LinkedIn lead forms, newest first.
Source  zernio-python/openapi.yaml:127255
query formId?  string
query accountId?  string
query accountIds?  string
query status?  string
query campaignId?  string
query platform?  string enum=["meta", "google", "linkedin", "web"]
query q?  string maxLength=200
query adAccountId?  string
query limit?  integer default=25 minimum=1 maximum=100
query since?  integer minimum=1 maximum=253402300799
query cursor?  string
200  application/json {status?: string, leads?: array of AdLead, pagination?: {hasMore?: boolean, cursor?: ['string', 'null']}, meta?: {lastCheckedAt?: ['string', 'null'] format="date-time", lastUpdated?: string format="date-time", contentNotRetained?: boolean}}  Lead list.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
503  TemporarilyUnavailable  An upstream service or database is temporarily unavailable. Retry after the indicated delay. A timed-out write may have completed upstream; check its outcome before resubmitting.
502  UpstreamFailure  The platform returned a server error.
```

## countLeads

```text
GET /v1/ads/leads/counts
Security  bearerAuth
Count leads by status
Counts your team's stored Meta leads per status, for a status filter or a "new leads" badge.
Source  zernio-python/openapi.yaml:127333
query accountId?  string
query campaignId?  string
200  application/json {status?: string, counts?: {new?: integer, contacted?: integer, unreachable?: integer, qualified?: integer, converted?: integer, disqualified?: integer}, total?: integer}  Lead counts.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateLead

```text
PATCH /v1/ads/leads/{id}
Security  bearerAuth
Update a lead's status
Sets the status of a lead (and optionally its value) so you can track it from lead to sale.
Source  zernio-python/openapi.yaml:127375
path id  string
body  application/json {status: string enum=["new", "contacted", "unreachable", "qualified", "converted", "disqualified"], value?: number minimum=0, currency?: string, accountId?: string}
200  application/json {status?: string, lead?: AdLead}  The updated lead.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404    Lead not found or not accessible.
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteLead

```text
DELETE /v1/ads/leads/{id}
Security  bearerAuth
Delete a Meta lead
Permanently erases one Meta lead from Zernio, with its answers, consent responses and status, and asks Meta to delete it too. Use it for a data erasure request.
Source  zernio-python/openapi.yaml:127425
path id  string
query accountId?  string
200  application/json {status: string, deleted: {id: string, leadgenId: string}, metaDeletion: string enum=["deleted", "not_found", "kept", "failed"], metaError?: string}  The lead was erased from Zernio.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404    Lead not found or not accessible.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createLead

```text
POST /v1/leads
Security  bearerAuth
Create a lead from your own form
Stores a lead from a form on your own site or app, posted by your backend. It joins the leads from ad networks: it is listed on `GET /v1/ads/leads` (`platform: web`), fires `lead.received`, starts lead workflows, and moves through statuses with `PATCH /v1/ads/leads/{id}`.
Source  zernio-python/openapi.yaml:127476
body  application/json {profileId: string, email?: string format="email", phone?: string, fields?: object, formId?: string maxLength=200, formName?: string maxLength=200, leadId?: string maxLength=128, submittedAt?: string format="date-time", sourceUrl?: string format="uri", visitorId?: string, clickIds?: object, utm?: object}
201  application/json {lead?: AdLead, created?: boolean}  The lead was created.
200  application/json {lead?: AdLead, created?: boolean}  A lead with this `leadId` was already stored: it is returned unchanged.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404    The profile is not reachable with this key (`profile_not_found`).
409  AccountParked  The account is parked (code `account_parked`, `details.accountId` names it). A parked account stays connected and its history stays readable, but Zernio makes no platform calls for it except refreshing its login token, so a call that needs the platform is refused.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listLeadForms

```text
GET /v1/ads/lead-forms
Security  bearerAuth
List lead forms
Lists the lead forms on a Facebook Page or LinkedIn Company Page.
Source  zernio-python/openapi.yaml:127551
query accountId  string
query adAccountId?  string
query pageId?  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
200  application/json {status?: string, forms?: array of object, pagination?: {hasMore?: boolean, cursor?: ['string', 'null']}, meta?: LeadFormMeta}  Forms list.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
403    Ads access required (included on usage-based plans; on a legacy plan, switch to usage-based billing).
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createLeadForm

```text
POST /v1/ads/lead-forms
Security  bearerAuth
Create a lead form
Creates a lead form on a Facebook Page or LinkedIn Company Page to collect contact details from ads.
Source  zernio-python/openapi.yaml:127589
body  application/json {stage?: boolean, accountId: string, pageId?: string, name: string maxLength=200, questions?: array of {type: string, key?: string, label?: string, options?: array of {key?: string, value?: string}, inline_context?: string} minItems=1, privacyPolicyUrl: string format="uri", privacyPolicyLinkText?: string maxLength=70, followUpActionUrl?: string format="uri", locale?: string, thankYouTitle?: string, thankYouBody?: string, thankYouButtonText?: string, thankYouButtonType?: string, thankYouWebsiteUrl?: string format="uri", isOptimizedForQuality?: boolean, platformSpecificData?: oneOf({questions: array of {type: string, key?: string, label?: string, options?: array of {key?: string, value?: string}, inline_context?: string} minItems=1, privacyPolicyLinkText?: string maxLength=70, followUpActionUrl?: string format="uri", locale?: string, thankYouTitle?: string, thankYouBody?: string, thankYouButtonText?: string, thankYouButtonType?: string, businessPhoneNumber?: string, countryCode?: string, thankYouWebsiteUrl?: string format="uri", thankYouEnableMessenger?: boolean default=false, isOptimizedForQuality?: boolean, isPhoneSmsVerifyEnabled?: boolean default=false, shouldEnforceWorkEmail?: boolean default=false, blockDisplayForNonTargetedViewer?: boolean, questionPageCustomHeadline?: string, contextCard?: {title?: string, content?: array of string, style?: string enum=["LIST_STYLE", "PARAGRAPH_STYLE"], buttonText?: string, coverPhoto?: string format="uri"}, customDisclaimer?: {title: string, body: string, checkboxes: array of {key: string, text: string, isRequired?: boolean default=false, isCheckedByDefault?: boolean default=false} minItems=1}}, {adAccountId: string, headline: string maxLength=255, description: string maxLength=1500, state?: string enum=["DRAFT", "PUBLISHED"], locale?: {country?: string, language?: string}, consents?: array of {description: string, required?: boolean default=false}, questions: array of oneOf({kind: string enum=["text"], name: string, question: string, required?: boolean, responseEditable?: boolean, maxResponseLength?: integer}, {kind: string enum=["multipleChoice"], name: string, question: string, required?: boolean, responseEditable?: boolean, choices: array of {id: integer, text: string} minItems=1}) minItems=1})}
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {status?: string, form?: {id?: string, name?: string}, meta?: LeadFormMeta}  Created form.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409    The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
403    Forbidden. One of:
422    Meta rejected the lead form. Code 3 is Meta's generic app-capability error and does not name a field; when the request set isPhoneSmsVerifyEnabled, the response names that field as the one to drop first.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getLeadForm

```text
GET /v1/ads/lead-forms/{formId}
Security  bearerAuth
Get a lead form
Shows a lead form in full, including its questions and thank-you page.
Source  zernio-python/openapi.yaml:127813
path formId  string
query accountId  string
query pageId?  string
query fields?  string maxLength=2000
200  application/json {status?: string, form?: anyOf(MetaLeadForm, LinkedInLeadForm)}  Form metadata. Meta forms follow MetaLeadForm; LinkedIn forms return LinkedIn's own adForm shape.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
404    No lead form with that id on the Page this account manages.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## archiveLeadForm

```text
DELETE /v1/ads/lead-forms/{formId}
Security  bearerAuth
Archive a lead form
Archives a lead form so it can no longer be used (neither Meta nor LinkedIn allows deleting one).
Source  zernio-python/openapi.yaml:127863
query stage?  boolean
path formId  string
query accountId  string
query pageId?  string
202  application/json {change: StagedAdChange}  Sent with `stage: true`. The change was validated and stored, and nothing was written to the ad network.
200  application/json {status?: string, formId?: string, archived?: boolean}  Archived.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409    The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
403  AdAccountNotSelected  Code `ad_account_not_selected`. The connection has selected ad accounts (its ad-account scope, set with the dashboard picker or GET /v1/connect/{platform}/ads with adAccountIds) and the targeted ad account is not among them. The connection may not act on it, even though its token can reach it.
404    No lead form with that id on the Page this account manages.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## listFormLeads

```text
GET /v1/ads/lead-forms/{formId}/leads
Security  bearerAuth
List leads for a single form
Lists the leads submitted through one Meta lead form.
Source  zernio-python/openapi.yaml:127920
path formId  string
query accountId  string
query pageId?  string
query limit?  integer default=25 minimum=1 maximum=100
query cursor?  string
query since?  integer
409  AccountDisconnected  The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
404  AccountUnavailable  The account or requested resource was not found or is not accessible. An account ID may have been disconnected and removed. Read GET /v1/accounts for current account IDs.
200  application/json {status?: string, leads?: array of {id?: string, leadId?: string, status?: string, createdTime?: ['string', 'null'], adId?: ['string', 'null'], formId?: string, fields?: object, fieldData?: array of object, consents?: AdLeadConsents, publisherPlatform?: ['string', 'null'] enum=["facebook", "instagram", null]}, pagination?: {hasMore?: boolean, cursor?: ['string', 'null']}, meta?: {platform?: string, accountId?: string, formId?: string, source?: string enum=["persisted", "live"], lastCheckedAt?: ['string', 'null'] format="date-time", lastUpdated?: string format="date-time"}}  Leads for the form.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createTestLead

```text
POST /v1/ads/lead-forms/{formId}/test-leads
Security  bearerAuth
Create a test lead
Submits a test lead to a Meta lead form so you can check your lead retrieval without running ads.
Source  zernio-python/openapi.yaml:128036
path formId  string
body  application/json {accountId: string, fieldData: array of {name: string, values: array of string minItems=1} minItems=1}
200  application/json {status?: string, testLead?: {id?: string}, meta?: LeadFormMeta}  Test lead created.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409    The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteTestLead

```text
DELETE /v1/ads/lead-forms/{formId}/test-leads
Security  bearerAuth
Delete a test lead
Deletes the test lead on a Meta lead form so you can submit a new one (Meta allows only one at a time).
Source  zernio-python/openapi.yaml:128108
path formId  string
query accountId  string
query leadId?  string
200  application/json {status?: string, deleted?: array of string}  Test lead deleted.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
409    The account exists but is disconnected (deactivated, or flagged as needing reconnection). Code `account_disconnected`.
404    The form has no test lead.
403  AdsAccessRequired  Ads access required (code `ads_addon_required`). Included on usage-based plans; on a legacy plan, switch to usage-based billing.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Invites](53-invites.md)

Next · [Version 1 · Ledger](55-ledger.md)
