# Commands · blogs:list to business-agent:list-websites

This command reference maps version 2 operations to their arguments and remote routes. The generated definitions supply the spellings. A question mark means optional in the operation definition. The parser requires positionals and mandatory query flags. A required body field can also come from the whole body.

**Key insight** A flag can populate a header, a query or a body. Inspect its location before translating a command into a client call.


```mermaid
flowchart TD
    N0_0["Command"] --> N0_1["Positional arguments and flags"] --> N0_2["Operation name"]
```


```mermaid
flowchart TD
    N0_0["Parsed options"] --> N0_1["Header query and body"] --> N0_2["Remote route"]
```

## blogs:list

```text
GET /v2/blogs
listBlogs
List the blogs of a connected Shopify, WordPress, Wix or Webflow account, read live from the platform
zernio-cli/src/commands/operations.gen.ts:246
--accountId  string in query The connected account whose blogs to list. A WordPress or Wix account has one blog.
--limit?  number in query Rows per page, 1 to 50. Defaults to 20.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## blogs:list-articles

```text
GET /v2/blogs/{blogId}/articles
listBlogArticles
List the articles of a blog, newest first, read live from the platform
zernio-cli/src/commands/operations.gen.ts:247
positional blogId
--limit?  number in query Rows per page, 1 to 50. Defaults to 20.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--handle?  string in query Only the article with this handle (slug).
Paged result  --all
```

## blogs:update

```text
PATCH /v2/blogs/{blogId}
updateBlog
Change the title or handle of a blog on a connected Shopify store
zernio-cli/src/commands/operations.gen.ts:248
positional blogId
--title?  string in body
--handle?  string in body
Raw body flag --body
```

## blogs:update-article

```text
PATCH /v2/blogs/{blogId}/articles/{articleId}
updateBlogArticle
Change the fields of an article
zernio-cli/src/commands/operations.gen.ts:249
positional blogId
positional articleId
--title?  string in body
--bodyHtml?  string in body
--handle?  string in body
--tags?  string-array in body
--author?  string in body
--excerpt?  string in body
--image?  json in body
--seo?  json in body
--isPublished?  boolean in body
--publishDate?  string in body
--fieldData?  json in body
Raw body flag --body
```

## branded-calling:add-identity-numbers

```text
POST /v2/branded-calling/identities/{identityId}/numbers
addBrandedCallingIdentityNumbers
Brand up to 15 of your numbers with the identity. Needs the signature of the letter of authorization
zernio-cli/src/commands/operations.gen.ts:250
positional identityId
--phoneNumberIds  string-array in body
--signature  json in body
Raw body flag --body
```

## branded-calling:check-identity

```text
POST /v2/branded-calling/identity-checks
checkBrandedCallingIdentity
Check an identity before creating it: call reasons, logo and business details the carrier would refuse
zernio-cli/src/commands/operations.gen.ts:251
--businessId  string in body The business the identity calls for, from POST /branded-calling/businesses.
--displayName  string in body What the called person sees, up to 35 characters, no emoji.
--callReasons  string-array in body From GET /branded-calling/call-reasons.
--logoUrl?  string in body
--authorizer  json in body
--references  json in body
Raw body flag --body
```

## branded-calling:create-business

```text
POST /v2/branded-calling/businesses
createBrandedCallingBusiness
Register a business that will show its name on calls. It reaches the carrier with its first caller identity
zernio-cli/src/commands/operations.gen.ts:252
--idempotency-key?  string in header
--legalName  string in body
--doingBusinessAs  string in body
--organizationType  string in body
--organizationLegalType  string in body
--countryCode  string in body
--jurisdictionOfIncorporation  string in body
--website  string in body
--fein  string in body The tax id. Only its last 4 digits are shown back.
--industry  string in body
--numberOfEmployees  string in body
--organizationContact  json in body
--billingContact  json in body
--physicalAddress  json in body
--billingAddress  json in body
Raw body flag --body
```

## branded-calling:create-identity

```text
POST /v2/branded-calling/identities
createBrandedCallingIdentity
Create a caller identity: the name, logo and call reasons people see. Billed monthly once the carrier verifies it
zernio-cli/src/commands/operations.gen.ts:253
--idempotency-key?  string in header
--businessId  string in body The business the identity calls for, from POST /branded-calling/businesses.
--displayName  string in body What the called person sees, up to 35 characters, no emoji.
--callReasons  string-array in body From GET /branded-calling/call-reasons.
--logoUrl?  string in body
--authorizer  json in body
--references  json in body
Raw body flag --body
```

## branded-calling:create-link

```text
POST /v2/branded-calling/links
createBrandedCallingLink
A hosted form for your end customer to fill in their business and identity, optionally starting from one of yours
zernio-cli/src/commands/operations.gen.ts:254
--businessId?  string in body
--identityId?  string in body
Raw body flag --body
```

## branded-calling:delete-business

```text
DELETE /v2/branded-calling/businesses/{businessId}
deleteBrandedCallingBusiness
Delete a business that has no caller identities left
zernio-cli/src/commands/operations.gen.ts:255
positional businessId
```

## branded-calling:delete-identity

```text
DELETE /v2/branded-calling/identities/{identityId}
deleteBrandedCallingIdentity
Delete a caller identity. Its numbers stop showing the brand
zernio-cli/src/commands/operations.gen.ts:256
positional identityId
```

## branded-calling:get-business

```text
GET /v2/branded-calling/businesses/{businessId}
getBrandedCallingBusiness
A business registered for branded calling
zernio-cli/src/commands/operations.gen.ts:257
positional businessId
```

## branded-calling:get-identity

```text
GET /v2/branded-calling/identities/{identityId}
getBrandedCallingIdentity
A caller identity with its review status and numbers
zernio-cli/src/commands/operations.gen.ts:258
positional identityId
```

## branded-calling:list-businesses

```text
GET /v2/branded-calling/businesses
listBrandedCallingBusinesses
The businesses you registered for branded calling
zernio-cli/src/commands/operations.gen.ts:259
```

## branded-calling:list-call-reasons

```text
GET /v2/branded-calling/call-reasons
listBrandedCallingCallReasons
The call reasons an identity can show, as the carrier lists them
zernio-cli/src/commands/operations.gen.ts:260
```

## branded-calling:list-identities

```text
GET /v2/branded-calling/identities
listBrandedCallingIdentities
Your caller identities with their review status and numbers
zernio-cli/src/commands/operations.gen.ts:261
```

## branded-calling:list-identity-numbers

```text
GET /v2/branded-calling/identities/{identityId}/numbers
listBrandedCallingIdentityNumbers
The numbers a caller identity brands, with their carrier status
zernio-cli/src/commands/operations.gen.ts:262
positional identityId
```

## branded-calling:remove-identity-numbers

```text
DELETE /v2/branded-calling/identities/{identityId}/numbers
removeBrandedCallingIdentityNumbers
Stop branding numbers with the identity
zernio-cli/src/commands/operations.gen.ts:263
positional identityId
--phoneNumbers  string in query The numbers to remove, comma-separated E.164.
```

## branded-calling:send-email-verification

```text
POST /v2/branded-calling/identities/{identityId}/email-verification
sendBrandedCallingEmailVerification
Send the authorizer a new code to confirm their e-mail
zernio-cli/src/commands/operations.gen.ts:264
positional identityId
```

## branded-calling:update-identity

```text
PATCH /v2/branded-calling/identities/{identityId}
updateBrandedCallingIdentity
Change a caller identity or answer the reviewer. Fields left out keep their value
zernio-cli/src/commands/operations.gen.ts:265
positional identityId
--displayName?  string in body What the called person sees, up to 35 characters, no emoji.
--callReasons?  string-array in body From GET /branded-calling/call-reasons.
--logoUrl?  string in body
--authorizer?  json in body
--references?  json in body
--reviewAnswers?  json in body
--reviewNote?  string in body
Raw body flag --body
```

## branded-calling:verify-email

```text
POST /v2/branded-calling/identities/{identityId}/email-verification/verify
verifyBrandedCallingEmail
Confirm the authorizer's e-mail with the 6-digit code. The identity then goes to review
zernio-cli/src/commands/operations.gen.ts:266
positional identityId
--code  string in body
Raw body flag --body
```

## broadcasts:add-recipients

```text
POST /v2/broadcasts/{broadcastId}/recipients
addBroadcastRecipients
Add recipients to a broadcast
zernio-cli/src/commands/operations.gen.ts:267
positional broadcastId
--contactIds?  string-array in body
--phones?  string-array in body
Raw body flag --body
```

## broadcasts:cancel

```text
POST /v2/broadcasts/{broadcastId}/cancel
cancelBroadcast
Cancel a scheduled or sending broadcast
zernio-cli/src/commands/operations.gen.ts:268
positional broadcastId
```

## broadcasts:create

```text
POST /v2/broadcasts
createBroadcast
Create a broadcast, optionally with its recipients, and send it now or schedule it in the same call
zernio-cli/src/commands/operations.gen.ts:269
--idempotency-key?  string in header
--profileId  string in body
--accountId  string in body The account it sends from. It must be on profileId.
--platform  string in body
--name  string in body
--description?  string in body
--message?  json in body
--template?  json in body
--segmentFilters?  json in body
--recipients?  json in body Up to 1,000 recipients added before it sends. A segment or a longer list goes through recipient-imports.
--send?  boolean in body Start sending now: answers 202 with the send job in job, and a Location to it.
--scheduledAt?  string in body Schedule it instead of sending now.
Raw body flag --body
Job operation  --wait
```

## broadcasts:create-recipient-import

```text
POST /v2/broadcasts/{broadcastId}/recipient-imports
createBroadcastRecipientImport
Add a segment or a long list of recipients to a broadcast
zernio-cli/src/commands/operations.gen.ts:270
positional broadcastId
--idempotency-key?  string in header
--useSegment?  boolean in body
--contactIds?  string-array in body
--phones?  string-array in body
Raw body flag --body
Job operation  --wait
```

## broadcasts:delete

```text
DELETE /v2/broadcasts/{broadcastId}
deleteBroadcast
Delete a draft broadcast and its recipients
zernio-cli/src/commands/operations.gen.ts:271
positional broadcastId
```

## broadcasts:get

```text
GET /v2/broadcasts/{broadcastId}
getBroadcast
Get a broadcast with its delivery counters
zernio-cli/src/commands/operations.gen.ts:272
positional broadcastId
```

## broadcasts:list

```text
GET /v2/broadcasts
listBroadcasts
List the team's broadcasts, newest first
zernio-cli/src/commands/operations.gen.ts:273
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
--status?  string in query
--platform?  string in query Broadcasts sent from accounts of this platform, those of accounts disconnected since included.
Paged result  --all
```

## broadcasts:list-recipients

```text
GET /v2/broadcasts/{broadcastId}/recipients
listBroadcastRecipients
The recipients of a broadcast with their delivery state, ordered by contact, and the broadcast's counters
zernio-cli/src/commands/operations.gen.ts:274
positional broadcastId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query
Paged result  --all
```

## broadcasts:schedule

```text
POST /v2/broadcasts/{broadcastId}/schedule
scheduleBroadcast
Schedule a draft broadcast, or move a scheduled one
zernio-cli/src/commands/operations.gen.ts:275
positional broadcastId
--scheduledAt  string in body
Raw body flag --body
```

## broadcasts:send

```text
POST /v2/broadcasts/{broadcastId}/send
sendBroadcast
Start sending a broadcast
zernio-cli/src/commands/operations.gen.ts:276
positional broadcastId
--idempotency-key?  string in header
Job operation  --wait
```

## broadcasts:update

```text
PATCH /v2/broadcasts/{broadcastId}
updateBroadcast
Change a draft or scheduled broadcast
zernio-cli/src/commands/operations.gen.ts:277
positional broadcastId
--name?  string in body
--description?  string in body
--message?  json in body
--template?  json in body
--segmentFilters?  json in body
Raw body flag --body
```

## business-agent:create-allowlist-entry

```text
POST /v2/accounts/{accountId}/business-agent/allowlist
createBusinessAgentAllowlistEntry
Add to the allowlisted consumers of the business agent
zernio-cli/src/commands/operations.gen.ts:278
positional accountId
--idempotency-key?  string in header
--consumer_phone_number  string in body
Raw body flag --body
```

## business-agent:create-connector

```text
POST /v2/accounts/{accountId}/business-agent/connectors
createBusinessAgentConnector
Add to the connectors of the business agent
zernio-cli/src/commands/operations.gen.ts:279
positional accountId
--idempotency-key?  string in header
--name  string in body
--description?  string in body
--base_url  string in body
--connector_protocol?  string in body
--auth_type  string in body
--auth_config?  json in body
--user_auth_injection_config?  json in body
--requires_certificate?  boolean in body
Raw body flag --body
```

## business-agent:create-connector-credentials

```text
POST /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/credentials
createBusinessAgentConnectorCredentials
Set or rotate the API key, OAuth client or certificate a connector authenticates with
zernio-cli/src/commands/operations.gen.ts:280
positional accountId
positional connectorId
--kind?  string in body
--api_key_config?  json in body
--oauth_config?  json in body
--client_certificate?  string in body
--client_key?  string in body
--ca_certificate?  string in body
Raw body flag --body
```

## business-agent:create-connector-tool

```text
POST /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tools
createBusinessAgentConnectorTool
Add to the tools of a connector of the business agent
zernio-cli/src/commands/operations.gen.ts:281
positional accountId
positional connectorId
--idempotency-key?  string in header
--name  string in body
--description  string in body
--request_definition  json in body
--user_auth_required?  boolean in body
--user_auth_action_config?  json in body
--transformation_spec?  json in body
Raw body flag --body
```

## business-agent:create-connector-tool-refresh

```text
POST /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tool-refreshes
createBusinessAgentConnectorToolRefresh
Ask Meta to read the tools of a connector again
zernio-cli/src/commands/operations.gen.ts:282
positional accountId
positional connectorId
```

## business-agent:create-connector-tool-run

```text
POST /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{itemId}/runs
createBusinessAgentConnectorToolRun
Run a tool of a connector once with a test input
zernio-cli/src/commands/operations.gen.ts:283
positional accountId
positional connectorId
positional itemId
--input  string in body
Raw body flag --body
```

## business-agent:create-eval-run

```text
POST /v2/accounts/{accountId}/business-agent/eval-runs
createBusinessAgentEvalRun
Start an evaluation run over some cases; Meta answers a job to read later
zernio-cli/src/commands/operations.gen.ts:284
positional accountId
--idempotency-key?  string in header
--evalCaseIds  string-array in body
Raw body flag --body
Job operation  --wait
```

## business-agent:create-event

```text
POST /v2/accounts/{accountId}/business-agent/events
createBusinessAgentEvent
Tell the business agent about an event of a customer who already talks to the number; Meta processes it later
zernio-cli/src/commands/operations.gen.ts:285
positional accountId
--idempotency-key?  string in header
--to  string in body
--type  string in body
--description  string in body
--payload  string in body
Raw body flag --body
Job operation  --wait
```

## business-agent:create-faq

```text
POST /v2/accounts/{accountId}/business-agent/faqs
createBusinessAgentFaq
Add to the FAQs of the business agent
zernio-cli/src/commands/operations.gen.ts:286
positional accountId
--idempotency-key?  string in header
--question  string in body
--answer  string in body
--metadata?  json in body
Raw body flag --body
```

## business-agent:create-file

```text
POST /v2/accounts/{accountId}/business-agent/files
createBusinessAgentFile
Add to the knowledge files of the business agent
zernio-cli/src/commands/operations.gen.ts:287
positional accountId
--idempotency-key?  string in header
--url  string in body
--fileName?  string in body
Raw body flag --body
```

## business-agent:create-onboarding

```text
POST /v2/accounts/{accountId}/business-agent/onboarding
createBusinessAgentOnboarding
Create the Meta Business Agent of an eligible WhatsApp number
zernio-cli/src/commands/operations.gen.ts:288
positional accountId
--idempotency-key?  string in header
```

## business-agent:create-skill

```text
POST /v2/accounts/{accountId}/business-agent/skills
createBusinessAgentSkill
Add to the skills of the business agent
zernio-cli/src/commands/operations.gen.ts:289
positional accountId
--idempotency-key?  string in header
--title?  string in body
--description?  string in body
--skill  string in body
Raw body flag --body
```

## business-agent:create-ui-skill

```text
POST /v2/accounts/{accountId}/business-agent/ui-skills
createBusinessAgentUiSkill
Add to the UI skills of the business agent
zernio-cli/src/commands/operations.gen.ts:290
positional accountId
--idempotency-key?  string in header
--title?  string in body
--component_type  string in body
--status  string in body
--instruction  string in body
--flow_id?  number in body
Raw body flag --body
```

## business-agent:create-website

```text
POST /v2/accounts/{accountId}/business-agent/websites
createBusinessAgentWebsite
Add to the websites of the business agent
zernio-cli/src/commands/operations.gen.ts:291
positional accountId
--idempotency-key?  string in header
--url  string in body
--included_sub_domains?  string-array in body
--included_url_patterns?  string-array in body
--excluded_sub_domains?  string-array in body
--excluded_url_patterns?  string-array in body
--single_urls?  string-array in body
Raw body flag --body
```

## business-agent:delete-allowlist-entry

```text
DELETE /v2/accounts/{accountId}/business-agent/allowlist/{itemId}
deleteBusinessAgentAllowlistEntry
Remove one of the allowlisted consumers of the business agent
zernio-cli/src/commands/operations.gen.ts:292
positional accountId
positional itemId
```

## business-agent:delete-connector

```text
DELETE /v2/accounts/{accountId}/business-agent/connectors/{itemId}
deleteBusinessAgentConnector
Remove one of the connectors of the business agent
zernio-cli/src/commands/operations.gen.ts:293
positional accountId
positional itemId
```

## business-agent:delete-connector-tool

```text
DELETE /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{itemId}
deleteBusinessAgentConnectorTool
Remove one of the tools of a connector of the business agent
zernio-cli/src/commands/operations.gen.ts:294
positional accountId
positional connectorId
positional itemId
```

## business-agent:delete-faq

```text
DELETE /v2/accounts/{accountId}/business-agent/faqs/{itemId}
deleteBusinessAgentFaq
Remove one of the FAQs of the business agent
zernio-cli/src/commands/operations.gen.ts:295
positional accountId
positional itemId
```

## business-agent:delete-file

```text
DELETE /v2/accounts/{accountId}/business-agent/files/{itemId}
deleteBusinessAgentFile
Remove one of the knowledge files of the business agent
zernio-cli/src/commands/operations.gen.ts:296
positional accountId
positional itemId
```

## business-agent:delete-information

```text
DELETE /v2/accounts/{accountId}/business-agent/business-information
deleteBusinessAgentBusinessInformation
Clear the business information of the business agent
zernio-cli/src/commands/operations.gen.ts:297
positional accountId
```

## business-agent:delete-skill

```text
DELETE /v2/accounts/{accountId}/business-agent/skills/{itemId}
deleteBusinessAgentSkill
Remove one of the skills of the business agent
zernio-cli/src/commands/operations.gen.ts:298
positional accountId
positional itemId
```

## business-agent:delete-ui-skill

```text
DELETE /v2/accounts/{accountId}/business-agent/ui-skills/{itemId}
deleteBusinessAgentUiSkill
Remove one of the UI skills of the business agent
zernio-cli/src/commands/operations.gen.ts:299
positional accountId
positional itemId
```

## business-agent:delete-website

```text
DELETE /v2/accounts/{accountId}/business-agent/websites/{itemId}
deleteBusinessAgentWebsite
Remove one of the websites of the business agent
zernio-cli/src/commands/operations.gen.ts:300
positional accountId
positional itemId
```

## business-agent:get

```text
GET /v2/accounts/{accountId}/business-agent
getBusinessAgent
Where a WhatsApp number is in the Meta Business Agent setup: eligibility, terms, agent and settings
zernio-cli/src/commands/operations.gen.ts:301
positional accountId
```

## business-agent:get-budget

```text
GET /v2/accounts/{accountId}/business-agent/budget
getBusinessAgentBudget
Get the token and AI turn budgets of the business agent
zernio-cli/src/commands/operations.gen.ts:302
positional accountId
```

## business-agent:get-connector

```text
GET /v2/accounts/{accountId}/business-agent/connectors/{itemId}
getBusinessAgentConnector
Get one of the connectors of the business agent
zernio-cli/src/commands/operations.gen.ts:303
positional accountId
positional itemId
```

## business-agent:get-connector-logs

```text
GET /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/logs
getBusinessAgentConnectorLogs
Read the failed calls of a connector in the last 7 days, with stats
zernio-cli/src/commands/operations.gen.ts:304
positional accountId
positional connectorId
--startTime?  number in query
--endTime?  number in query
--limit?  number in query
--toolId?  string in query
--includeStats?  boolean in query
--summaryOnly?  boolean in query
--topN?  number in query
```

## business-agent:get-connector-tool

```text
GET /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{itemId}
getBusinessAgentConnectorTool
Get one of the tools of a connector of the business agent
zernio-cli/src/commands/operations.gen.ts:305
positional accountId
positional connectorId
positional itemId
```

## business-agent:get-eval-run

```text
GET /v2/accounts/{accountId}/business-agent/eval-runs/{jobId}
getBusinessAgentEvalRun
Read the state and results of an evaluation run
zernio-cli/src/commands/operations.gen.ts:306
positional accountId
positional jobId
```

## business-agent:get-event

```text
GET /v2/accounts/{accountId}/business-agent/events/{eventId}
getBusinessAgentEvent
Read whether Meta has processed an event
zernio-cli/src/commands/operations.gen.ts:307
positional accountId
positional eventId
```

## business-agent:get-faq

```text
GET /v2/accounts/{accountId}/business-agent/faqs/{itemId}
getBusinessAgentFaq
Get one of the FAQs of the business agent
zernio-cli/src/commands/operations.gen.ts:308
positional accountId
positional itemId
```

## business-agent:get-file

```text
GET /v2/accounts/{accountId}/business-agent/files/{itemId}
getBusinessAgentFile
Get one of the knowledge files of the business agent
zernio-cli/src/commands/operations.gen.ts:309
positional accountId
positional itemId
```

## business-agent:get-information

```text
GET /v2/accounts/{accountId}/business-agent/business-information
getBusinessAgentBusinessInformation
Get what the business agent knows about payments, returns, delivery and contact
zernio-cli/src/commands/operations.gen.ts:310
positional accountId
```

## business-agent:get-settings

```text
GET /v2/accounts/{accountId}/business-agent/settings
getBusinessAgentSettings
Get the rollout, handoff, follow-up and audience settings of the business agent
zernio-cli/src/commands/operations.gen.ts:311
positional accountId
--agentId?  string in query
```

## business-agent:get-skill

```text
GET /v2/accounts/{accountId}/business-agent/skills/{itemId}
getBusinessAgentSkill
Get one of the skills of the business agent
zernio-cli/src/commands/operations.gen.ts:312
positional accountId
positional itemId
```

## business-agent:get-ui-skill

```text
GET /v2/accounts/{accountId}/business-agent/ui-skills/{itemId}
getBusinessAgentUiSkill
Get one of the UI skills of the business agent
zernio-cli/src/commands/operations.gen.ts:313
positional accountId
positional itemId
```

## business-agent:get-website

```text
GET /v2/accounts/{accountId}/business-agent/websites/{itemId}
getBusinessAgentWebsite
Get one of the websites of the business agent
zernio-cli/src/commands/operations.gen.ts:314
positional accountId
positional itemId
```

## business-agent:list-allowlist

```text
GET /v2/accounts/{accountId}/business-agent/allowlist
listBusinessAgentAllowlist
List the allowlisted consumers of the business agent
zernio-cli/src/commands/operations.gen.ts:315
positional accountId
```

## business-agent:list-connector-tools

```text
GET /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tools
listBusinessAgentConnectorTools
List the tools of a connector of the business agent
zernio-cli/src/commands/operations.gen.ts:316
positional accountId
positional connectorId
```

## business-agent:list-connectors

```text
GET /v2/accounts/{accountId}/business-agent/connectors
listBusinessAgentConnectors
List the connectors of the business agent
zernio-cli/src/commands/operations.gen.ts:317
positional accountId
```

## business-agent:list-eval-cases

```text
GET /v2/accounts/{accountId}/business-agent/eval-cases
listBusinessAgentEvalCases
List the evaluation cases Meta keeps for the business agent
zernio-cli/src/commands/operations.gen.ts:318
positional accountId
```

## business-agent:list-eval-summaries

```text
GET /v2/accounts/{accountId}/business-agent/eval-summaries
listBusinessAgentEvalSummaries
Read the summaries of evaluation runs by id
zernio-cli/src/commands/operations.gen.ts:319
positional accountId
--ids  string in query Comma separated ids, up to 100.
```

## business-agent:list-evaluations

```text
GET /v2/accounts/{accountId}/business-agent/evaluations
listBusinessAgentEvaluations
Read single evaluations by id, with the agent answer and the grade
zernio-cli/src/commands/operations.gen.ts:320
positional accountId
--ids  string in query Comma separated ids, up to 100.
```

## business-agent:list-faqs

```text
GET /v2/accounts/{accountId}/business-agent/faqs
listBusinessAgentFaqs
List the FAQs of the business agent
zernio-cli/src/commands/operations.gen.ts:321
positional accountId
```

## business-agent:list-files

```text
GET /v2/accounts/{accountId}/business-agent/files
listBusinessAgentFiles
List the knowledge files of the business agent
zernio-cli/src/commands/operations.gen.ts:322
positional accountId
```

## business-agent:list-skills

```text
GET /v2/accounts/{accountId}/business-agent/skills
listBusinessAgentSkills
List the skills of the business agent
zernio-cli/src/commands/operations.gen.ts:323
positional accountId
```

## business-agent:list-ui-skills

```text
GET /v2/accounts/{accountId}/business-agent/ui-skills
listBusinessAgentUiSkills
List the UI skills of the business agent
zernio-cli/src/commands/operations.gen.ts:324
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## business-agent:list-websites

```text
GET /v2/accounts/{accountId}/business-agent/websites
listBusinessAgentWebsites
List the websites of the business agent
zernio-cli/src/commands/operations.gen.ts:325
positional accountId
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · ads:update-audience to blogs:get-article](03-commands.md)

Next · [Commands · business-agent:test-message to commerce:edit-store-order](05-commands.md)
