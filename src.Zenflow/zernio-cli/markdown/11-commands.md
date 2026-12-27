# Commands · queues:delete-queues to tracking:get-tag-diagnostics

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

## queues:delete-queues

```text
DELETE /v2/profiles/{profileId}/queues
deleteQueues
Delete every queue of a profile, keeping their posts at their times
zernio-cli/src/commands/operations.gen.ts:806
positional profileId
--idempotency-key?  string in header
Job operation  --wait
```

## queues:get

```text
GET /v2/profiles/{profileId}/queues/{queueId}
getQueue
Get a queue
zernio-cli/src/commands/operations.gen.ts:807
positional profileId
positional queueId
```

## queues:get-next-slot

```text
GET /v2/profiles/{profileId}/queues/{queueId}/slots/next
getNextQueueSlot
Get the next free slot of a queue
zernio-cli/src/commands/operations.gen.ts:808
positional profileId
positional queueId
```

## queues:list

```text
GET /v2/profiles/{profileId}/queues
listQueues
List the queues of a profile
zernio-cli/src/commands/operations.gen.ts:809
positional profileId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## queues:list-slots

```text
GET /v2/profiles/{profileId}/queues/{queueId}/slots
listQueueSlots
Preview the upcoming slots of a queue
zernio-cli/src/commands/operations.gen.ts:810
positional profileId
positional queueId
--count?  number in query
```

## queues:update

```text
PATCH /v2/profiles/{profileId}/queues/{queueId}
updateQueue
Update a queue
zernio-cli/src/commands/operations.gen.ts:811
positional profileId
positional queueId
--name?  string in body
--description?  json in body
--timezone?  string in body
--slots?  json in body
--active?  boolean in body
--isDefault?  boolean in body
Raw body flag --body
```

## rcs:add-test-device

```text
POST /v2/channels/rcs/agents/{agentId}/test-devices
addRcsTestDevice
Add a test phone once the agent exists at the carriers. T-Mobile and AT&T numbers are refused
zernio-cli/src/commands/operations.gen.ts:812
positional agentId
--phoneNumber  string in body
Raw body flag --body
```

## rcs:check-capabilities

```text
POST /v2/channels/rcs/agents/{agentId}/capability-checks
checkRcsCapabilities
Which recipients can receive RCS from the agent, and which rich features their phones support
zernio-cli/src/commands/operations.gen.ts:813
positional agentId
--numbers  string-array in body
Raw body flag --body
```

## rcs:create-agent

```text
POST /v2/channels/rcs/agents
createRcsAgent
Request an RCS agent for a profile. Our team reviews it before anything reaches the carriers or is billed
zernio-cli/src/commands/operations.gen.ts:814
--idempotency-key?  string in header
--displayName  string in body
--useCase  string in body
--profile  json in body
--profileId  string in body
--brandId?  string in body A brand you registered before (GET /channels/rcs/brands). Send this or brand.
--brand?  json in body The company behind the agent, registered with it. Send this or brandId.
--smsFallbackFrom?  string in body One of your SMS numbers that carries the message when the recipient cannot receive RCS.
Raw body flag --body
```

## rcs:deactivate-agent

```text
DELETE /v2/channels/rcs/agents/{agentId}
deactivateRcsAgent
Deactivate an agent: monthly billing stops and its RCS account closes
zernio-cli/src/commands/operations.gen.ts:815
positional agentId
```

## rcs:get-agent

```text
GET /v2/channels/rcs/agents/{agentId}
getRcsAgent
An RCS agent with its review and carrier status
zernio-cli/src/commands/operations.gen.ts:816
positional agentId
```

## rcs:list-agents

```text
GET /v2/channels/rcs/agents
listRcsAgents
Your RCS agents with their review and carrier status
zernio-cli/src/commands/operations.gen.ts:817
--includeClosed?  boolean in query Also return deactivated and rejected agents.
```

## rcs:list-brands

```text
GET /v2/channels/rcs/brands
listRcsBrands
The companies you registered for RCS, to reuse for a new agent
zernio-cli/src/commands/operations.gen.ts:818
```

## rcs:list-test-devices

```text
GET /v2/channels/rcs/agents/{agentId}/test-devices
listRcsTestDevices
The phones that can receive messages from the agent before it is live
zernio-cli/src/commands/operations.gen.ts:819
positional agentId
```

## rcs:remove-test-device

```text
DELETE /v2/channels/rcs/agents/{agentId}/test-devices/{testDeviceId}
removeRcsTestDevice
Remove a test phone
zernio-cli/src/commands/operations.gen.ts:820
positional agentId
positional testDeviceId
```

## rcs:request-agent-launch

```text
POST /v2/channels/rcs/agents/{agentId}/launch-requests
requestRcsAgentLaunch
Send the carrier launch filing: what the agent sends, how people opt in, and a test video
zernio-cli/src/commands/operations.gen.ts:821
positional agentId
--companyOverview  string in body
--agentOverview  string in body
--interactions  json in body
--messageExamples  string-array in body
--consent  json in body
--testVideoUrl  string in body
--additionalInformation?  string in body
Raw body flag --body
```

## rcs:update-agent

```text
PATCH /v2/channels/rcs/agents/{agentId}
updateRcsAgent
Change an agent before it is filed with the carriers. After that, only smsFallbackFrom can change
zernio-cli/src/commands/operations.gen.ts:822
positional agentId
--displayName?  string in body
--useCase?  string in body
--profile?  json in body
--brand?  json in body
--smsFallbackFrom?  json in body
Raw body flag --body
```

## rcs:upload-asset

```text
POST /v2/channels/rcs/assets
uploadRcsAsset
Turn an image into an agent logo (224x224) or banner (1440x448) the carriers accept, and get its URL
zernio-cli/src/commands/operations.gen.ts:823
--kind  string in body
--imageUrl  string in body A public JPEG or PNG up to 5 MB. It is cropped and compressed to the carrier rules.
Raw body flag --body
```

## reviews:delete-reply

```text
DELETE /v2/reviews/{reviewId}/replies
deleteReviewReply
Delete the reply of a Google Business review (Facebook lets no app delete one)
zernio-cli/src/commands/operations.gen.ts:824
positional reviewId
```

## reviews:get

```text
GET /v2/reviews/{reviewId}
getReview
Get a review of a Google Business location or a Facebook page
zernio-cli/src/commands/operations.gen.ts:825
positional reviewId
```

## reviews:list

```text
GET /v2/reviews
listReviews
List the reviews of Google Business locations and Facebook pages
zernio-cli/src/commands/operations.gen.ts:826
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId?  string in query One Google Business or Facebook account, or up to 25 comma separated. locations takes exactly one.
--locations?  string in query Google Business locations to list besides the account's own, as accounts/{accountId}/locations/{locationId}, comma separated, up to 50. Needs accountId of a Google Business account, whose Google user must manage them: each new location is …
--profileId?  string in query
--minRating?  number in query
--maxRating?  number in query
--hasReply?  boolean in query
--platform?  string in query
--recommendation?  string in query Facebook reviews that recommend the page, or not. Leaves out Google reviews.
--include?  string in query total adds pagination.total with the filters of the list, counted on the first page and carried by the cursor. summary adds the rating counts of the scope, on the first page only.
Paged result  --all
```

## reviews:reply

```text
POST /v2/reviews/{reviewId}/replies
createReviewReply
Reply to a review, or replace the reply it has
zernio-cli/src/commands/operations.gen.ts:827
positional reviewId
--text  string in body The reply. Google caps replies near 4,096 characters, so the limit is 4000.
Raw body flag --body
```

## sms:appeal-registration

```text
POST /v2/channels/sms/registrations/{registrationId}/appeals
appealSmsRegistration
Appeal a campaign the carriers rejected in review, with the fixed opt-in flow and sample messages when they caused the …
zernio-cli/src/commands/operations.gen.ts:828
positional registrationId
--appealReason  string in body
--messageFlow?  string in body
--sample1?  string in body
--sample2?  string in body
Raw body flag --body
```

## sms:check-registration

```text
POST /v2/channels/sms/registration-checks
checkSmsRegistration
Check a 10DLC brand and campaign before you register it: what carrier reviewers would reject, without filing or saving …
zernio-cli/src/commands/operations.gen.ts:829
--registrationType  string in body
--phoneNumbers?  string-array in body
--brand  json in body
--campaign  json in body
--messagingBrandName?  string in body
Raw body flag --body
```

## sms:create-registration

```text
POST /v2/channels/sms/registrations
createSmsRegistration
Register a 10DLC brand and campaign, or verify toll-free numbers. A 10DLC registration waits for our review before anyt…
zernio-cli/src/commands/operations.gen.ts:830
--idempotency-key?  string in header
--registrationType  string in body
--phoneNumbers?  string-array in body
--brand?  json in body
--campaign?  json in body
--tollFree?  json in body
--wizardValues?  json in body
--resubmitRequestId?  string in body
--messagingBrandName?  string in body
--submitTimezone?  string in body The IANA time zone of the person who filled in the registration, such as America/Chicago.
Raw body flag --body
```

## sms:create-registration-link

```text
POST /v2/channels/sms/registration-links
createSmsRegistrationLink
A single-use link to the 10DLC registration form for one of your numbers, for someone without a Zernio login who has th…
zernio-cli/src/commands/operations.gen.ts:831
--numberId  string in body
Raw body flag --body
```

## sms:create-sender-id

```text
POST /v2/channels/sms/sender-ids
createSmsSenderId
Create a branded sender (like ZERNIO) for one-way international SMS. It cannot reach the US, Canada or Puerto Rico, and…
zernio-cli/src/commands/operations.gen.ts:832
--senderId  string in body
Raw body flag --body
```

## sms:deactivate-registration

```text
DELETE /v2/channels/sms/registrations/{registrationId}
deactivateSmsRegistration
Deactivate a registration: the campaign closes at the carriers and its monthly fee stops. This cannot be undone. Its nu…
zernio-cli/src/commands/operations.gen.ts:833
positional registrationId
```

## sms:delete-sender-id

```text
DELETE /v2/channels/sms/sender-ids/{accountId}
deleteSmsSenderId
Deactivate a sender ID. Delivery receipts of messages already sent still arrive
zernio-cli/src/commands/operations.gen.ts:834
positional accountId
```

## sms:get-registration

```text
GET /v2/channels/sms/registrations/{registrationId}
getSmsRegistration
A registration with its status, the change request of our reviewers, and the content of a rejected campaign
zernio-cli/src/commands/operations.gen.ts:835
positional registrationId
```

## sms:host-opt-in-proof

```text
POST /v2/channels/sms/opt-in-proofs
hostSmsOptInProof
Host a screenshot of your SMS opt-in form and get a permanent public URL to put in a registration or a review response
zernio-cli/src/commands/operations.gen.ts:836
--imageUrl  string in body A public JPEG or PNG under 4 MB, such as a screenshot of the opt-in form.
Raw body flag --body
```

## sms:list-carrier-opt-outs

```text
GET /v2/channels/sms/carrier-opt-outs
listSmsCarrierOptOuts
The carrier's own STOP list of one SMS number, read live: it can hold opt-outs our inbox never saw
zernio-cli/src/commands/operations.gen.ts:837
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId  string in query The SMS number account. A sender ID has no list.
Paged result  --all
```

## sms:list-registrations

```text
GET /v2/channels/sms/registrations
listSmsRegistrations
Your 10DLC and toll-free registrations with their review and carrier status, newest first
zernio-cli/src/commands/operations.gen.ts:838
--includeDeactivated?  boolean in query Also return deactivated registrations.
```

## sms:list-sender-ids

```text
GET /v2/channels/sms/sender-ids
listSmsSenderIds
Your alphanumeric sender IDs and the daily message budget they share
zernio-cli/src/commands/operations.gen.ts:839
```

## sms:lookup-number

```text
GET /v2/channels/sms/lookups
lookupSmsNumber
The carrier and line type of a phone number, and whether it can receive SMS
zernio-cli/src/commands/operations.gen.ts:840
--number  string in query The phone number, E.164 or national.
```

## sms:request-sender-id-limit

```text
POST /v2/channels/sms/sender-id-limit-requests
requestSmsSenderIdLimit
Ask for a higher daily sender ID message budget. Our team reviews it
zernio-cli/src/commands/operations.gen.ts:841
--requestedCap  number in body
--reason  string in body
Raw body flag --body
```

## sms:resend-registration-code

```text
POST /v2/channels/sms/registrations/{registrationId}/verification-code
resendSmsRegistrationCode
Text the sole proprietor verification code again. Wait a minute between requests
zernio-cli/src/commands/operations.gen.ts:842
positional registrationId
```

## sms:respond-to-registration-review

```text
POST /v2/channels/sms/registrations/{registrationId}/responses
respondToSmsRegistrationReview
Answer the change request of our reviewers: a note, files uploaded as media, and one answer per point. The registration…
zernio-cli/src/commands/operations.gen.ts:843
positional registrationId
--note?  string in body
--files?  string-array in body
--answers?  json in body
--requestId?  string in body
Raw body flag --body
```

## sms:verify-registration-code

```text
POST /v2/channels/sms/registrations/{registrationId}/verification-code/verify
verifySmsRegistrationCode
Verify a sole proprietor with the code texted to their mobile number
zernio-cli/src/commands/operations.gen.ts:844
positional registrationId
--otpPin  string in body
Raw body flag --body
```

## support:create-run

```text
POST /v2/support/runs
createSupportRun
Ask the support assistant a question, answered by a job; read the answer at the returned run
zernio-cli/src/commands/operations.gen.ts:845
--idempotency-key?  string in header
--message  string in body
--threadId?  string in body
--context?  json in body
--maxCostUsd?  number in body
Raw body flag --body
Job operation  --wait
```

## support:get-run

```text
GET /v2/support/runs/{runId}
getSupportRun
Get a support assistant run and its answer
zernio-cli/src/commands/operations.gen.ts:846
positional runId
```

## support:list-runs

```text
GET /v2/support/runs
listSupportRuns
List the support assistant runs of a thread, oldest first
zernio-cli/src/commands/operations.gen.ts:847
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--threadId  string in query
Paged result  --all
```

## team:list-members

```text
GET /v2/team/members
listTeamMembers
List the members of the team
zernio-cli/src/commands/operations.gen.ts:848
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## tracking:assign-tag-user

```text
PATCH /v2/tracking/tags/{tagId}/users/{userId}
assignTrackingTagUser
Give a user of the pixel's business these tasks on a Meta pixel, replacing the tasks it had. Meta has no way to remove …
zernio-cli/src/commands/operations.gen.ts:849
positional tagId
positional userId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--tasks  string-array in body
Raw body flag --body
```

## tracking:create-conversion-action

```text
POST /v2/tracking/conversion-actions
createTrackingConversionAction
Create a Google Ads conversion action: WEBPAGE for a site tag, UPLOAD_CLICKS for the conversions sent through Zernio
zernio-cli/src/commands/operations.gen.ts:850
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--adAccountId  string in body A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name  string in body
--type  string in body
--category?  string in body
--countingType?  string in body
--defaultValue?  number in body
--defaultCurrency?  string in body
--alwaysUseDefaultValue?  boolean in body
--clickThroughLookbackWindowDays?  number in body
--viewThroughLookbackWindowDays?  number in body
--primaryForGoal?  boolean in body
Raw body flag --body
Job operation  --wait
```

## tracking:create-conversion-adjustments

```text
POST /v2/tracking/conversions/adjustments
createConversionAdjustments
Retract, restate or enhance conversions already sent to a destination, answered with the changes the platform refused b…
zernio-cli/src/commands/operations.gen.ts:851
--accountId  string in body A Google Ads or Microsoft Ads account (or another destination that takes adjustments). Others answer 422.
--destinationId  string in body The conversion action or offline conversion goal the original conversions were sent to, as GET /v2/tracking/destinations returns it.
--adjustments  json in body 1 to 2000 changes to conversions already sent: RETRACTION removes one, RESTATEMENT replaces its value (restatementValue), ENHANCEMENT adds user data (user). Each names the original by orderId, or by gclid or msclkid with conversionTime.
Raw body flag --body
```

## tracking:create-conversion-audit

```text
POST /v2/tracking/audits
createConversionAudit
Scan a website's homepage for conversion tracking, answered by a job: each ad network's browser pixel and server path, …
zernio-cli/src/commands/operations.gen.ts:852
--idempotency-key?  string in header
--url  string in body The website, like https://example.com; its homepage is scanned.
Raw body flag --body
Job operation  --wait
```

## tracking:create-conversion-audit-monitor

```text
POST /v2/tracking/audit-monitors
createConversionAuditMonitor
Watch a domain: rescan it daily and email you when its tracking breaks. Watching it again answers 200 with the same mon…
zernio-cli/src/commands/operations.gen.ts:853
--url  string in body The domain or a URL on it.
Raw body flag --body
```

## tracking:create-conversions

```text
POST /v2/tracking/conversions
createConversions
Send conversion events through an ads account to one of its destinations, or through a WhatsApp account to its Meta dat…
zernio-cli/src/commands/operations.gen.ts:854
--accountId  string in body An ads account (Meta, Google Ads and every other conversion destination) or a WhatsApp account.
--destinationId?  string in body Required for an ads account: the pixel, dataset or conversion action, as on POST /v1/ads/conversions. Refused for a WhatsApp account, which sends to the Meta dataset set on it.
--events  json in body An ads account takes 1 to 1000 conversion events. A WhatsApp account takes 1 to 100 business messaging events, each naming a conversationId or a phoneE164. An event whose conversation has no click id needs pageId and a customer phone or em…
--testCode?  string in body The platform's test event code: the events reach its test tools and are not recorded.
--consent?  json in body The consent of every event that carries none. Where consent comes first (EEA, UK, Switzerland: for a WhatsApp event, the country of the customer phone), an event without adUserData granted is listed in drops and not sent, except to Google …
Raw body flag --body
```

## tracking:create-custom-conversion

```text
POST /v2/tracking/custom-conversions
createTrackingCustomConversion
Create a custom conversion on a Meta ad account, or answer the active one with the same name on the same pixel
zernio-cli/src/commands/operations.gen.ts:855
--adAccountId  string in body A Zernio Meta ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name  string in body
--pixelId  string in body The pixel whose events the rule matches, as GET /v2/tracking/destinations returns it.
--customEventType  string in body The standard event the conversion counts as, such as PURCHASE, LEAD or OTHER.
--rule  json in body Meta rule matched against pixel events, such as {"url":{"i_contains":"thank-you"}}.
--defaultConversionValue?  number in body
Raw body flag --body
```

## tracking:create-custom-goal

```text
POST /v2/tracking/custom-goals
createTrackingCustomGoal
Create a custom conversion goal on a Google Ads ad account from some of its conversion actions
zernio-cli/src/commands/operations.gen.ts:856
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--adAccountId  string in body A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name  string in body
--conversionActionIds  string-array in body
Raw body flag --body
Job operation  --wait
```

## tracking:create-destination

```text
POST /v2/tracking/destinations
createTrackingDestination
Create a conversion destination on a Google Ads or LinkedIn ad account, or get or create the Meta dataset of a WhatsApp…
zernio-cli/src/commands/operations.gen.ts:857
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--adAccountId?  string in body Creates a Google Ads conversion action or a LinkedIn conversion rule on this ad account. Other platforms answer 422.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--accountId?  string in body Gets or creates the Meta dataset of this WhatsApp account. Takes no other field.
--name?  string in body
--type?  string in body A unified event name (Purchase, Lead...) or the platform enum. Google: the conversion action category.
--attributionType?  string in body
--postClickAttributionWindowSize?  json in body
--viewThroughAttributionWindowSize?  json in body
--valueType?  string in body
--autoAssociationType?  string in body
--countingType?  string in body Google only.
--primaryForGoal?  boolean in body Google only.
--value?  json in body
Raw body flag --body
Job operation  --wait
```

## tracking:create-events

```text
POST /v2/tracking/events
createTrackingEvents
Send events of a profile to its forwarding rules or to the destinations named, through the consent gate; queued by defa…
zernio-cli/src/commands/operations.gen.ts:858
--idempotency-key?  string in header
--profileId  string in body The profile the events belong to.
--events  json in body
--destinations?  json in body Send to these destinations instead of the profile's forwarding rules.
--consent?  json in body The consent of every event that carries none. Where consent comes first (EEA, UK, Switzerland), an event without adUserData granted is not sent.
--testCode?  string in body The platform's test event code: the events go to its test tools at once and are not stored.
--mode?  string in body Send now and answer each destination's outcome, for up to 50 events. By default the events are queued.
Raw body flag --body
Job operation  --wait
```

## tracking:create-forwarding-rule

```text
POST /v2/tracking/forwarding-rules
createForwardingRule
Forward a profile's events to a destination of one of its ad, analytics or CRM accounts, checking the destination and i…
zernio-cli/src/commands/operations.gen.ts:859
--profileId  string in body The profile whose events the rule forwards.
--accountId  string in body
--destinationId  string in body
--eventNames?  string-array in body
--sources?  string-array in body
--eventNameMap?  json in body
--valueOverride?  json in body
--valueCondition?  json in body
--eventValues?  json in body
--apiSecret?  string in body
Raw body flag --body
```

## tracking:create-link

```text
POST /v2/tracking/links
createTrackingLink
Create a tracking link on a site: a short link that records each click and splits traffic across up to 10 destinations …
zernio-cli/src/commands/operations.gen.ts:860
--idempotency-key?  string in header
--siteId  string in body
--name  string in body
--destinations  json in body
--campaign?  json in body
Raw body flag --body
```

## tracking:create-site

```text
POST /v2/tracking/sites
createTrackingSite
Track a website: from its URL (a snippet to paste) or from a connected store or Tag Manager container (installed for yo…
zernio-cli/src/commands/operations.gen.ts:861
--idempotency-key?  string in header
--profileId?  string in body
--storeAccountId?  string in body
--url?  string in body
--tagManagerContainer?  string in body
Raw body flag --body
```

## tracking:create-tag

```text
POST /v2/tracking/tags
createTrackingTag
Create a tracking tag on an ad account. Meta, TikTok, Pinterest and OpenAI create a new tag on every call, so a retry m…
zernio-cli/src/commands/operations.gen.ts:862
--adAccountId  string in body A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name  string in body
--defaultEventType?  string in body OpenAI only: also creates a standard conversion event of this type wired to the new pixel.
--automaticMatchingFields?  string-array in body Customer data fields matched automatically from creation, where the platform takes them (400 elsewhere).
Raw body flag --body
```

## tracking:create-tag-event

```text
POST /v2/tracking/tags/{tagId}/events
createTrackingTagEvent
Create a conversion event on a tag; a field the platform does not store answers 400, and a retry may create a second ev…
zernio-cli/src/commands/operations.gen.ts:863
positional tagId
--name  string in body
--type?  string in body
--siteEvent?  string in body
--enabled?  boolean in body
--defaultValue?  number in body
--currency?  string in body
--clickWindowDays?  number in body
--viewWindowDays?  number in body
--urlContains?  string in body
--alwaysUseDefaultValue?  boolean in body
--primary?  boolean in body
--countingType?  string in body
--adAccountId  string in body A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Raw body flag --body
```

## tracking:delete-conversion-action

```text
DELETE /v2/tracking/conversion-actions/{actionId}
deleteTrackingConversionAction
Remove a Google Ads conversion action. Google keeps it as REMOVED with its history; PATCH status ENABLED brings it back
zernio-cli/src/commands/operations.gen.ts:864
positional actionId
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## tracking:delete-conversion-audit-monitor

```text
DELETE /v2/tracking/audit-monitors/{monitorId}
deleteConversionAuditMonitor
Stop watching a domain
zernio-cli/src/commands/operations.gen.ts:865
positional monitorId
```

## tracking:delete-custom-conversion

```text
DELETE /v2/tracking/custom-conversions/{customConversionId}
deleteTrackingCustomConversion
Archive a custom conversion, which is how Meta deletes one; an archived one answers 204 again
zernio-cli/src/commands/operations.gen.ts:866
positional customConversionId
--adAccountId  string in query A Zernio Meta ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:delete-custom-goal

```text
DELETE /v2/tracking/custom-goals/{goalId}
deleteTrackingCustomGoal
Remove a custom conversion goal
zernio-cli/src/commands/operations.gen.ts:867
positional goalId
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## tracking:delete-destination

```text
DELETE /v2/tracking/destinations/{destinationId}
deleteTrackingDestination
Switch off a LinkedIn conversion rule, which LinkedIn keeps as inactive since it deletes none
zernio-cli/src/commands/operations.gen.ts:868
positional destinationId
--adAccountId  string in query The LinkedIn ad account the conversion rule belongs to.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## tracking:delete-event

```text
DELETE /v2/tracking/events/{eventId}
deleteTrackingEvent
Retract a stored event, in Zernio and at the destinations that take adjustments
zernio-cli/src/commands/operations.gen.ts:869
positional eventId
--profileId  string in query The profile the events belong to.
```

## tracking:delete-forwarding-rule

```text
DELETE /v2/tracking/forwarding-rules/{ruleId}
deleteForwardingRule
Stop forwarding events with this rule
zernio-cli/src/commands/operations.gen.ts:870
positional ruleId
```

## tracking:delete-link

```text
DELETE /v2/tracking/links/{linkId}
deleteTrackingLink
Delete a tracking link: its share URL and postback URL stop working
zernio-cli/src/commands/operations.gen.ts:871
positional linkId
```

## tracking:delete-site

```text
DELETE /v2/tracking/sites/{siteId}
deleteTrackingSite
Stop tracking a website: removes its installed tag and its tracking links
zernio-cli/src/commands/operations.gen.ts:872
positional siteId
```

## tracking:delete-tag-event

```text
DELETE /v2/tracking/tags/{tagId}/events/{eventId}
deleteTrackingTagEvent
Delete a conversion event of a tag, or archive or disable it where that is all the platform does, as state says
zernio-cli/src/commands/operations.gen.ts:873
positional tagId
positional eventId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:get-conversion-audit

```text
GET /v2/tracking/audits/{host}
getConversionAudit
The latest stored conversion tracking audit of a website's homepage: its score, each ad network's setup and leak, the t…
zernio-cli/src/commands/operations.gen.ts:874
positional host
```

## tracking:get-custom-conversion

```text
GET /v2/tracking/custom-conversions/{customConversionId}
getTrackingCustomConversion
Get a custom conversion of a Meta ad account
zernio-cli/src/commands/operations.gen.ts:875
positional customConversionId
--adAccountId  string in query A Zernio Meta ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:get-destination

```text
GET /v2/tracking/destinations/{destinationId}
getTrackingDestination
Read one LinkedIn conversion rule live from LinkedIn
zernio-cli/src/commands/operations.gen.ts:876
positional destinationId
--adAccountId  string in query The LinkedIn ad account the conversion rule belongs to.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:get-event

```text
GET /v2/tracking/events/{eventId}
getTrackingEvent
Read a stored event with its deliveries, the touches before it and what the same person did after
zernio-cli/src/commands/operations.gen.ts:877
positional eventId
--profileId  string in query The profile the events belong to.
```

## tracking:get-forwarding-rule

```text
GET /v2/tracking/forwarding-rules/{ruleId}
getForwardingRule
Read a forwarding rule
zernio-cli/src/commands/operations.gen.ts:878
positional ruleId
```

## tracking:get-link

```text
GET /v2/tracking/links/{linkId}
getTrackingLink
Read a tracking link: its destinations, share URL and postback URL
zernio-cli/src/commands/operations.gen.ts:879
positional linkId
```

## tracking:get-link-stats

```text
GET /v2/tracking/links/{linkId}/stats
getTrackingLinkStats
A link's clicks, conversions and revenue over up to 90 days, and its clicks per destination (the split test result)
zernio-cli/src/commands/operations.gen.ts:880
positional linkId
--fromDate  string in query
--toDate  string in query
```

## tracking:get-site

```text
GET /v2/tracking/sites/{siteId}
getTrackingSite
Read a tracked website, its install checks and its proxy secret
zernio-cli/src/commands/operations.gen.ts:881
positional siteId
```

## tracking:get-site-dns-setup

```text
GET /v2/tracking/sites/{siteId}/dns-setup
getTrackingSiteDnsSetup
Whether the site's DNS provider can add the custom hostname record in one click, and the link that does it
zernio-cli/src/commands/operations.gen.ts:882
positional siteId
```

## tracking:get-tag

```text
GET /v2/tracking/tags/{tagId}
getTrackingTag
Get a tracking tag with the snippet to put on the site
zernio-cli/src/commands/operations.gen.ts:883
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:get-tag-audit

```text
GET /v2/tracking/tags/{tagId}/audit
getTrackingTagAudit
Audit a Meta pixel (dataset) as Events Manager sees it over the last 7 days: each event's volume, server share, match q…
zernio-cli/src/commands/operations.gen.ts:884
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:get-tag-diagnostics

```text
GET /v2/tracking/tags/{tagId}/diagnostics
getTrackingTagDiagnostics
Read the health checks Meta runs on a pixel, live
zernio-cli/src/commands/operations.gen.ts:885
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · metrics:query-google-ads to queues:delete-queue](10-commands.md)

Next · [Commands · tracking:get-tag-install to whatsapp:get-group](12-commands.md)
