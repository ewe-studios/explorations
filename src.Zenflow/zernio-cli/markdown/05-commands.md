# Commands · business-agent:test-message to commerce:edit-store-order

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

## business-agent:test-message

```text
POST /v2/accounts/{accountId}/business-agent/test-messages
createBusinessAgentTestMessage
Send the business agent a test message and read its answer, without a real customer
zernio-cli/src/commands/operations.gen.ts:326
positional accountId
--message  string in body
--conversationId?  string in body
Raw body flag --body
```

## business-agent:update-budget

```text
PATCH /v2/accounts/{accountId}/business-agent/budget
updateBusinessAgentBudget
Replace the budgets of the business agent: budgets left out are removed, an empty list means unlimited
zernio-cli/src/commands/operations.gen.ts:327
positional accountId
--budgets  json in body
Raw body flag --body
```

## business-agent:update-connector

```text
PATCH /v2/accounts/{accountId}/business-agent/connectors/{itemId}
updateBusinessAgentConnector
Replace one of the connectors of the business agent with the body given
zernio-cli/src/commands/operations.gen.ts:328
positional accountId
positional itemId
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

## business-agent:update-connector-tool

```text
PATCH /v2/accounts/{accountId}/business-agent/connectors/{connectorId}/tools/{itemId}
updateBusinessAgentConnectorTool
Replace one of the tools of a connector of the business agent with the body given
zernio-cli/src/commands/operations.gen.ts:329
positional accountId
positional connectorId
positional itemId
--name  string in body
--description  string in body
--request_definition  json in body
--user_auth_required?  boolean in body
--user_auth_action_config?  json in body
--transformation_spec?  json in body
Raw body flag --body
```

## business-agent:update-faq

```text
PATCH /v2/accounts/{accountId}/business-agent/faqs/{itemId}
updateBusinessAgentFaq
Replace one of the FAQs of the business agent with the body given
zernio-cli/src/commands/operations.gen.ts:330
positional accountId
positional itemId
--question  string in body
--answer  string in body
--metadata?  json in body
Raw body flag --body
```

## business-agent:update-information

```text
PATCH /v2/accounts/{accountId}/business-agent/business-information
updateBusinessAgentBusinessInformation
Replace the business information of the business agent: fields left out are cleared
zernio-cli/src/commands/operations.gen.ts:331
positional accountId
--payment_method?  string in body
--return_policy?  string in body
--purchase_info?  string in body
--delivery_and_shipping?  string in body
--business_description?  string in body
--contact_info?  json in body
Raw body flag --body
```

## business-agent:update-settings

```text
PATCH /v2/accounts/{accountId}/business-agent/settings
updateBusinessAgentSettings
Change settings of the business agent; fields left out keep their value
zernio-cli/src/commands/operations.gen.ts:332
positional accountId
--agentId?  string in query
--rollout?  json in body
--handoff?  json in body
--followup?  json in body
--ai_audience?  string in body
--never_say_phrases?  string-array in body
Raw body flag --body
```

## business-agent:update-skill

```text
PATCH /v2/accounts/{accountId}/business-agent/skills/{itemId}
updateBusinessAgentSkill
Replace one of the skills of the business agent with the body given
zernio-cli/src/commands/operations.gen.ts:333
positional accountId
positional itemId
--title?  string in body
--description?  string in body
--skill  string in body
Raw body flag --body
```

## business-agent:update-ui-skill

```text
PATCH /v2/accounts/{accountId}/business-agent/ui-skills/{itemId}
updateBusinessAgentUiSkill
Replace one of the UI skills of the business agent with the body given
zernio-cli/src/commands/operations.gen.ts:334
positional accountId
positional itemId
--title?  string in body
--component_type  string in body
--status  string in body
--instruction  string in body
--flow_id?  number in body
Raw body flag --body
```

## business-agent:update-website

```text
PATCH /v2/accounts/{accountId}/business-agent/websites/{itemId}
updateBusinessAgentWebsite
Replace one of the websites of the business agent with the body given
zernio-cli/src/commands/operations.gen.ts:335
positional accountId
positional itemId
--url  string in body
--included_sub_domains?  string-array in body
--included_url_patterns?  string-array in body
--excluded_sub_domains?  string-array in body
--excluded_url_patterns?  string-array in body
--single_urls?  string-array in body
Raw body flag --body
```

## calendar-events:create

```text
POST /v2/calendars/events
createCalendarEvent
Create an event on a connected calendar
zernio-cli/src/commands/operations.gen.ts:336
--idempotency-key?  string in header
--title  string in body
--description?  string in body
--location?  string in body
--start  json in body
--end  json in body
--allDay?  boolean in body
--timezone?  string in body
--participants?  json in body
--recurrence?  string-array in body
--reminders?  json in body
--conferencing?  json in body
--busy?  boolean in body
--visibility?  string in body
--metadata?  json in body
--notifyParticipants?  string in body
--accountId  string in body
--calendarId?  string in body
Raw body flag --body
```

## calendar-events:delete

```text
DELETE /v2/calendars/events/{eventId}
deleteCalendarEvent
Delete an event of a connected calendar
zernio-cli/src/commands/operations.gen.ts:337
positional eventId
--accountId  string in query
--timezone?  string in query
--calendarId?  string in query
--notifyParticipants?  string in query
```

## calendar-events:get

```text
GET /v2/calendars/events/{eventId}
getCalendarEvent
Get an event of a connected calendar
zernio-cli/src/commands/operations.gen.ts:338
positional eventId
--accountId  string in query
--timezone?  string in query
--calendarId?  string in query
```

## calendar-events:list

```text
GET /v2/calendars/events
listCalendarEvents
List the events of a connected calendar
zernio-cli/src/commands/operations.gen.ts:339
--accountId  string in query
--calendarId?  string in query
--from  string in query
--to  string in query
--title?  string in query
--location?  string in query
--showCancelled?  boolean in query
--expandRecurring?  boolean in query
--icalUid?  string in query
--sortOrder?  string in query
--cursor?  string in query
--limit?  number in query
--timezone?  string in query
Paged result  --all
```

## calendar-events:list-instances

```text
GET /v2/calendars/events/{eventId}/instances
listCalendarEventInstances
List the occurrences of a recurring event
zernio-cli/src/commands/operations.gen.ts:340
positional eventId
--accountId  string in query
--timezone?  string in query
--calendarId?  string in query
--from  string in query
--to  string in query
--cursor?  string in query
--limit?  number in query
Paged result  --all
```

## calendar-events:rsvp

```text
POST /v2/calendars/events/{eventId}/rsvps
createCalendarEventRsvp
Answer an event invitation as the connected mailbox
zernio-cli/src/commands/operations.gen.ts:341
positional eventId
--idempotency-key?  string in header
--accountId  string in body
--calendarId?  string in body
--status  string in body
--comment?  string in body
--sendResponse?  boolean in body
Raw body flag --body
```

## calendar-events:update

```text
PATCH /v2/calendars/events/{eventId}
updateCalendarEvent
Update an event of a connected calendar
zernio-cli/src/commands/operations.gen.ts:342
positional eventId
--title?  string in body
--description?  string in body
--location?  string in body
--start?  json in body
--end?  json in body
--allDay?  boolean in body
--timezone?  string in body
--participants?  json in body
--recurrence?  string-array in body
--reminders?  json in body
--conferencing?  string in body
--busy?  boolean in body
--visibility?  string in body
--metadata?  json in body
--notifyParticipants?  string in body
--accountId  string in body
--calendarId?  string in body
Raw body flag --body
```

## calendars:create-availability-query

```text
POST /v2/calendars/availability-queries
createCalendarAvailabilityQuery
Find meeting slots that suit every participant
zernio-cli/src/commands/operations.gen.ts:343
--participants  json in body
--from  string in body
--to  string in body
--durationMinutes  number in body
--intervalMinutes?  number in body
--roundTo?  number in body
--buffer?  json in body
--defaultOpenHours?  json in body
--method?  string in body
Raw body flag --body
```

## calendars:create-free-busy-query

```text
POST /v2/calendars/free-busy-queries
createCalendarFreeBusyQuery
Read the busy time of up to ten connected accounts
zernio-cli/src/commands/operations.gen.ts:344
--accountIds?  string-array in body
--accounts?  json in body
--from  string in body
--to  string in body
Raw body flag --body
```

## calendars:list

```text
GET /v2/calendars
listCalendars
List the calendars of a connected Google or Microsoft account
zernio-cli/src/commands/operations.gen.ts:345
--accountId  string in query
--timezone?  string in query
```

## calls:create

```text
POST /v2/calls
createCall
Dial a phone number from one of the team's voice numbers and bridge it to the forward destination
zernio-cli/src/commands/operations.gen.ts:346
--idempotency-key?  string in header
--to  string in body
--fromNumber?  string in body
--forwardTo?  string in body tel:, sip: or wss:// destination for this call instead of the number's.
--greeting?  string in body
--recordOverride?  boolean in body
--transcribeOverride?  boolean in body
--transcriptionLanguage?  string in body auto, en or es.
--amd?  boolean in body
--voicemailDropMessage?  string in body
--ringTimeoutSeconds?  number in body
Raw body flag --body
```

## calls:create-browser-session

```text
POST /v2/calls/browser-sessions
createBrowserCallSession
A WebRTC token for a browser softphone that places calls, valid for one hour; dial with its credentialId once the brows…
zernio-cli/src/commands/operations.gen.ts:347
```

## calls:create-inbound-browser-session

```text
POST /v2/calls/inbound-browser-sessions
createInboundBrowserSession
A WebRTC token that rings a browser for the calls to one number, or enabled false when that number does not ring in the…
zernio-cli/src/commands/operations.gen.ts:348
--phoneNumberId  string in body The number whose calls ring in this browser.
Raw body flag --body
```

## calls:create-permission-request

```text
POST /v2/calls/permission-requests
createCallPermissionRequest
Ask a WhatsApp user for permission to call them: they get a prompt in WhatsApp to allow calls (POST /v1/whatsapp/calls …
zernio-cli/src/commands/operations.gen.ts:349
--idempotency-key?  string in header
--accountId  string in body The connected WhatsApp account whose number calls.
--to  string in body The WhatsApp user to call, in E.164.
--bodyText?  string in body Text shown with the prompt. A default text is sent when it is empty.
Raw body flag --body
```

## calls:create-whatsapp

```text
POST /v2/calls/whatsapp
createWhatsAppCall
Call a WhatsApp user from a WhatsApp number with calling enabled, and bridge the call to the forward destination. A use…
zernio-cli/src/commands/operations.gen.ts:350
--idempotency-key?  string in header
--accountId  string in body The connected WhatsApp account whose number calls.
--to  string in body The WhatsApp user to call, in E.164.
--forwardTo?  string in body tel:, sip: or wss:// destination for this call instead of the number's.
--recordOverride?  boolean in body Record this call or not, instead of the number's setting.
Raw body flag --body
```

## calls:dial-from-browser-session

```text
POST /v2/calls/browser-sessions/{credentialId}/dials
dialFromBrowserSession
Call a phone number from the browser softphone of a session: the browser rings first, and the number is dialed and brid…
zernio-cli/src/commands/operations.gen.ts:351
positional credentialId
--idempotency-key?  string in header
--to  string in body
--fromNumber?  string in body
--recordOverride?  boolean in body Record this call or not, instead of the number's setting.
--ringTimeoutSeconds?  number in body 5 to 120 seconds of ringing at the dialed number.
Raw body flag --body
```

## calls:end

```text
POST /v2/calls/{callId}/end
endCall
Hang up a call in progress; a call already over answers its status
zernio-cli/src/commands/operations.gen.ts:352
positional callId
```

## calls:estimate

```text
GET /v2/calls/estimate
estimateCall
What a phone call would cost, through the Voice API or a SIP trunk, before dialing it
zernio-cli/src/commands/operations.gen.ts:353
--to  string in query
--from?  string in query Caller ID: one of the team's numbers, or any number to price its band.
--fromNumberId?  string in query Caller ID by the id of one of the team's numbers.
--trunkId?  string in query Price a call through this SIP trunk, priced from a number attached to it when no caller ID is given.
--via?  string in query trunk when the caller ID is on a SIP trunk, else voice.
--forwardTo?  string in query tel:, sip: or wss:// destination of the bridged leg instead of the number's; Voice API only.
--minutes?  number in query 1 to 120, default 1.
--recording?  boolean in query
--transcription?  boolean in query
```

## calls:estimate-whatsapp

```text
GET /v2/calls/whatsapp/estimate
estimateWhatsAppCall
What a WhatsApp call would cost, before calling: what Zernio bills and what Meta bills on the WhatsApp account
zernio-cli/src/commands/operations.gen.ts:354
--accountId  string in query The connected WhatsApp account whose number calls.
--to  string in query The WhatsApp user to call, in E.164.
--minutes?  number in query 1 to 120, default 1.
--recording?  boolean in query true adds the recording surcharge.
```

## calls:get

```text
GET /v2/calls/{callId}
getCall
Get a call with its transcript
zernio-cli/src/commands/operations.gen.ts:355
positional callId
```

## calls:get-permissions

```text
GET /v2/calls/permissions
getCallPermissions
Whether a WhatsApp number may call a user now, and whether it may ask them for permission, read live from WhatsApp
zernio-cli/src/commands/operations.gen.ts:356
--accountId  string in query The connected WhatsApp account whose number calls.
--to  string in query The WhatsApp user to call, in E.164.
```

## calls:get-profile-limits

```text
GET /v2/profiles/{profileId}/call-limits
getProfileCallLimits
Get every call limit a profile answers to, its own and its team's, with what is used in each window
zernio-cli/src/commands/operations.gen.ts:357
positional profileId
```

## calls:get-recording

```text
GET /v2/calls/{callId}/recording
getCallRecording
A short-lived link to the recording of a call
zernio-cli/src/commands/operations.gen.ts:358
positional callId
```

## calls:list

```text
GET /v2/calls
listCalls
Every phone and WhatsApp call of the team's numbers, newest first
zernio-cli/src/commands/operations.gen.ts:359
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query The calls of the numbers on one profile.
--channel?  string in query
--status?  string in query
--direction?  string in query
--number?  string in query Calls from or to this exact number.
Paged result  --all
```

## calls:transfer

```text
POST /v2/calls/{callId}/transfer
transferCall
Transfer a connected phone call to another number or SIP address
zernio-cli/src/commands/operations.gen.ts:360
positional callId
--to  string in body
--callerId?  string in body caller shows the caller's number on the transferred leg; inbound calls only.
Raw body flag --body
```

## comments:create

```text
POST /v2/comments
createComment
Comment on a post, as the account
zernio-cli/src/commands/operations.gen.ts:361
--idempotency-key?  string in header
--accountId  string in body
--postId  string in body A Zernio post id or the post id on the platform.
--text  string in body
--attachmentUrl?  string in body An image (Facebook, Bluesky, LinkedIn, Threads, X) or a GIF (Facebook, Threads from GIPHY, X).
--attachmentType?  string in body Facebook, Threads and X. Needs attachmentUrl.
Raw body flag --body
```

## comments:delete

```text
DELETE /v2/comments/{commentId}
deleteComment
Delete a comment
zernio-cli/src/commands/operations.gen.ts:362
positional commentId
--since?  string in query A TikTok ad comment only: the first day to look for the comment in (30 days at most with until; the last 30 days by default).
--until?  string in query A TikTok ad comment only: the last day to look for the comment in.
```

## comments:like-post

```text
POST /v2/accounts/{accountId}/posts/{postId}/like
likePost
Like a post as the account
zernio-cli/src/commands/operations.gen.ts:363
positional accountId
positional postId
--reactionType?  string in body LinkedIn: the reaction to leave. Ignored elsewhere.
--cid?  string in body Bluesky, required there: the cid a post listing answers.
Raw body flag --body
```

## comments:list-commented-posts

```text
GET /v2/comments/posts
listCommentedPosts
List posts with comments across accounts, read live from the platforms
zernio-cli/src/commands/operations.gen.ts:364
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
--accountId?  string in query
--platform?  string in query metaads lists only the posts behind your Meta ads; a platform lists only its organic posts; none lists both.
--minComments?  number in query Applied to the page served, so a page can be short while hasMore is true.
--since?  string in query
--sort?  string in query
Paged result  --all
```

## comments:list-post

```text
GET /v2/comments
listPostComments
List the comments of a post or of an ad, read live from the platform
zernio-cli/src/commands/operations.gen.ts:365
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId?  string in query With postId, for a post. Not with adId.
--postId?  string in query A Zernio post id or the post id on the platform. Needs accountId.
--adId?  string in query The comments of an ad (Meta or TikTok) or of a discovered Facebook dark post, instead of accountId and postId. Needs the ads add-on.
--placement?  string in query With adId, a Meta ad: one side of the ad.
--since?  string in query With adId, a TikTok ad.
--until?  string in query With adId, a TikTok ad.
--parentCommentId?  string in query Lists the replies of this comment (its id or its platformCommentId), answered in parentComment.
Paged result  --all
```

## comments:private-reply

```text
POST /v2/comments/{commentId}/private-replies
createCommentPrivateReply
Answer the author of a Facebook or Instagram comment in a direct message, once per comment within 7 days
zernio-cli/src/commands/operations.gen.ts:366
positional commentId
--idempotency-key?  string in header
--text  string in body
--quickReplies?  json in body Up to 13, not with buttons.
--buttons?  json in body 1 to 3, not with quickReplies. Instagram takes no phone button.
Raw body flag --body
```

## comments:reply

```text
POST /v2/comments/{commentId}/replies
createCommentReply
Reply to a comment in its thread
zernio-cli/src/commands/operations.gen.ts:367
positional commentId
--since?  string in query A TikTok ad comment only: the first day to look for the comment in (30 days at most with until; the last 30 days by default).
--until?  string in query A TikTok ad comment only: the last day to look for the comment in.
--idempotency-key?  string in header
--text  string in body
--attachmentUrl?  string in body An image (Facebook, Bluesky, LinkedIn, Threads, X) or a GIF (Facebook, Threads from GIPHY, X).
--attachmentType?  string in body Facebook, Threads and X. Needs attachmentUrl.
--mentionAuthor?  boolean in body LinkedIn: mention the comment's author in the reply.
Raw body flag --body
```

## comments:unlike-post

```text
DELETE /v2/accounts/{accountId}/posts/{postId}/like
unlikePost
Remove the account's like from a post
zernio-cli/src/commands/operations.gen.ts:368
positional accountId
positional postId
--likeUri?  string in query Bluesky, required there: the likeUri the like answered.
```

## comments:update

```text
PATCH /v2/comments/{commentId}
updateComment
Hide, like, pin or moderate a comment, one change per call
zernio-cli/src/commands/operations.gen.ts:369
positional commentId
--since?  string in query A TikTok ad comment only: the first day to look for the comment in (30 days at most with until; the last 30 days by default).
--until?  string in query A TikTok ad comment only: the last day to look for the comment in.
--hidden?  boolean in body Facebook, Instagram, Threads, X and TikTok.
--liked?  boolean in body Facebook, Instagram, X, Bluesky, LinkedIn and TikTok.
--reactionType?  string in body LinkedIn, with liked: true.
--cid?  string in body Bluesky, with liked: true: the cid a comment listing answers.
--likeUri?  string in body Bluesky, with liked: false: the likeUri the like answered.
--pinned?  boolean in body TikTok accounts connected through TikTok for Business.
--moderationStatus?  string in body YouTube.
--banAuthor?  boolean in body YouTube, with moderationStatus: rejected.
Raw body flag --body
```

## commerce:add-product-images

```text
POST /v2/stores/{accountId}/products/{productId}/images
addProductImages
Add images to a product from public URLs
zernio-cli/src/commands/operations.gen.ts:370
positional accountId
positional productId
--idempotency-key?  string in header
--images  json in body
Raw body flag --body
```

## commerce:add-store-discount-codes

```text
POST /v2/stores/{accountId}/discounts/{discountId}/codes
addStoreDiscountCodes
Add codes to a code discount; the platform makes them live in the background
zernio-cli/src/commands/operations.gen.ts:371
positional accountId
positional discountId
--idempotency-key?  string in header
--codes  string-array in body
Raw body flag --body
```

## commerce:add-store-marketing-engagement

```text
POST /v2/stores/{accountId}/marketing-activities/{remoteId}/engagements
addStoreMarketingEngagement
Record one day of engagement numbers for a marketing activity
zernio-cli/src/commands/operations.gen.ts:372
positional accountId
positional remoteId
--idempotency-key?  string in header
--date  string in body
--impressions?  number in body
--views?  number in body
--clicks?  number in body
--shares?  number in body
--likes?  number in body
--comments?  number in body
--adSpend?  json in body
Raw body flag --body
```

## commerce:cancel-store-order

```text
POST /v2/stores/{accountId}/orders/{orderId}/cancel
cancelStoreOrder
Cancel an order, refunding and restocking it by default, as a job
zernio-cli/src/commands/operations.gen.ts:373
positional accountId
positional orderId
--idempotency-key?  string in header
--reason  string in body
--refund?  boolean in body
--restock?  boolean in body
--notifyCustomer?  boolean in body
--staffNote?  string in body
Raw body flag --body
Job operation  --wait
```

## commerce:change-collection-channels

```text
POST /v2/stores/{accountId}/collections/{collectionId}/channels
changeCollectionChannels
Publish a collection to sales channels or take it off them
zernio-cli/src/commands/operations.gen.ts:374
positional accountId
positional collectionId
--publish?  string-array in body
--unpublish?  string-array in body
Raw body flag --body
```

## commerce:change-collection-products

```text
POST /v2/stores/{accountId}/collections/{collectionId}/products
changeCollectionProducts
Add hand-picked products to a collection or remove them, as a job
zernio-cli/src/commands/operations.gen.ts:375
positional accountId
positional collectionId
--idempotency-key?  string in header
--add?  string-array in body
--remove?  string-array in body
Raw body flag --body
Job operation  --wait
```

## commerce:change-product-channels

```text
POST /v2/stores/{accountId}/products/{productId}/channels
changeProductChannels
Publish a product to sales channels or take it off them
zernio-cli/src/commands/operations.gen.ts:376
positional accountId
positional productId
--publish?  string-array in body
--unpublish?  string-array in body
Raw body flag --body
```

## commerce:change-product-inventory

```text
POST /v2/stores/{accountId}/products/{productId}/inventory
changeProductInventory
Set or adjust the available stock of variants at locations
zernio-cli/src/commands/operations.gen.ts:377
positional accountId
positional productId
--idempotency-key?  string in header
--mode?  string in body set writes the quantity, adjust adds it (negative to take away).
--changes  json in body
Raw body flag --body
```

## commerce:create-collection

```text
POST /v2/stores/{accountId}/collections
createCollection
Create an empty collection; add products with POST .../collections/{collectionId}/products
zernio-cli/src/commands/operations.gen.ts:378
positional accountId
--idempotency-key?  string in header
--title  string in body
--descriptionHtml?  string in body
--handle?  string in body
--sortOrder?  string in body
--seo?  json in body
--image?  json in body
Raw body flag --body
```

## commerce:create-product

```text
POST /v2/stores/{accountId}/products
createProduct
Create a product with its options and variants
zernio-cli/src/commands/operations.gen.ts:379
positional accountId
--idempotency-key?  string in header
--title  string in body
--descriptionHtml?  string in body
--handle?  string in body
--vendor?  string in body
--productType?  string in body
--tags?  string-array in body
--seo?  json in body
--status?  string in body draft unless active is asked for: no platform offers a sandbox for product writes.
--images?  json in body
--options?  json in body
--variants  json in body
Raw body flag --body
```

## commerce:create-product-operation

```text
POST /v2/stores/{accountId}/product-operations
createProductOperation
Change the state or the tags of several products
zernio-cli/src/commands/operations.gen.ts:380
positional accountId
--idempotency-key?  string in header
--kind?  string in body
--productIds?  string-array in body
--action?  string in body
--add?  string-array in body
--remove?  string-array in body
Raw body flag --body
Job operation  --wait
```

## commerce:create-product-options

```text
POST /v2/stores/{accountId}/products/{productId}/options
createProductOptions
Add options to a product, optionally with a variant for every combination
zernio-cli/src/commands/operations.gen.ts:381
positional accountId
positional productId
--idempotency-key?  string in header
--options  json in body
--createVariants?  boolean in body true creates a variant for every combination; false gives existing variants the first value of each new option.
Raw body flag --body
```

## commerce:create-store-catalog-sync

```text
POST /v2/stores/{accountId}/catalog-syncs
createStoreCatalogSync
Keep a Meta catalog in sync with the store; answers the job of the first run
zernio-cli/src/commands/operations.gen.ts:382
positional accountId
--idempotency-key?  string in header
--catalogAccountId  string in body The facebook, instagram or metaads account whose login reaches the catalog.
--catalogId  string in body
Raw body flag --body
Job operation  --wait
```

## commerce:create-store-discount

```text
POST /v2/stores/{accountId}/discounts
createStoreDiscount
Create a code or automatic discount
zernio-cli/src/commands/operations.gen.ts:383
positional accountId
--idempotency-key?  string in header
--method  string in body
--type  string in body
--title  string in body
--code?  string in body
--percentage?  number in body
--amount?  json in body
--appliesOnEachItem?  boolean in body
--minimumSubtotal?  json in body
--minimumQuantity?  json in body
--usageLimit?  json in body
--oncePerCustomer?  boolean in body
--startsAt?  string in body
--endsAt?  json in body
--productIds?  string-array in body
--collectionIds?  string-array in body
--customerIds?  string-array in body
Raw body flag --body
```

## commerce:create-store-draft-order

```text
POST /v2/stores/{accountId}/draft-orders
createStoreDraftOrder
Create a draft order from variants or custom lines
zernio-cli/src/commands/operations.gen.ts:384
positional accountId
--idempotency-key?  string in header
--customerId?  string in body
--email?  string in body
--lineItems  json in body Each line is a variant, or a custom line with its own title and price.
--discount?  json in body
--shipping?  json in body
--shippingAddress?  json in body
--note?  string in body
--tags?  string-array in body
Raw body flag --body
```

## commerce:create-store-menu

```text
POST /v2/stores/{accountId}/menus
createStoreMenu
Create a navigation menu
zernio-cli/src/commands/operations.gen.ts:385
positional accountId
--idempotency-key?  string in header
--title  string in body
--handle  string in body
--items  json in body The whole item tree; each item nests its own items.
Raw body flag --body
```

## commerce:create-store-metaobject

```text
POST /v2/stores/{accountId}/metaobjects
createStoreMetaobject
Create a metaobject of a defined type
zernio-cli/src/commands/operations.gen.ts:386
positional accountId
--idempotency-key?  string in header
--type  string in body
--handle?  string in body
--fields  json in body
Raw body flag --body
```

## commerce:create-store-order-refund

```text
POST /v2/stores/{accountId}/orders/{orderId}/refunds
createStoreOrderRefund
Refund lines, shipping or an amount of an order; a retry with the same Idempotency-Key never pays twice
zernio-cli/src/commands/operations.gen.ts:387
positional accountId
positional orderId
--idempotency-key?  string in header
--lineItems?  json in body
--shipping?  json in body Refund the full shipping, or an amount of it.
--amount?  json in body
--currency?  string in body
--note?  string in body
--notifyCustomer?  boolean in body
Raw body flag --body
```

## commerce:create-store-page

```text
POST /v2/stores/{accountId}/pages
createStorePage
Create a content page
zernio-cli/src/commands/operations.gen.ts:388
positional accountId
--idempotency-key?  string in header
--title  string in body
--handle?  string in body
--bodyHtml?  string in body
--isPublished?  boolean in body
Raw body flag --body
```

## commerce:create-store-redirect

```text
POST /v2/stores/{accountId}/redirects
createStoreRedirect
Redirect a store path to another URL
zernio-cli/src/commands/operations.gen.ts:389
positional accountId
--idempotency-key?  string in header
--path  string in body
--target  string in body
Raw body flag --body
```

## commerce:create-variants

```text
POST /v2/stores/{accountId}/products/{productId}/variants
createVariants
Add variants to a product that has options
zernio-cli/src/commands/operations.gen.ts:390
positional accountId
positional productId
--idempotency-key?  string in header
--variants  json in body
Raw body flag --body
```

## commerce:delete-collection

```text
DELETE /v2/stores/{accountId}/collections/{collectionId}
deleteCollection
Delete a collection; its products stay
zernio-cli/src/commands/operations.gen.ts:391
positional accountId
positional collectionId
```

## commerce:delete-collection-metafields

```text
DELETE /v2/stores/{accountId}/collections/{collectionId}/metafields
deleteCollectionMetafields
Delete custom fields of a collection by namespace.key
zernio-cli/src/commands/operations.gen.ts:392
positional accountId
positional collectionId
--keys  string-array in body Each key as namespace.key.
Raw body flag --body
```

## commerce:delete-product-metafields

```text
DELETE /v2/stores/{accountId}/products/{productId}/metafields
deleteProductMetafields
Delete custom fields of a product by namespace.key
zernio-cli/src/commands/operations.gen.ts:393
positional accountId
positional productId
--keys  string-array in body Each key as namespace.key.
Raw body flag --body
```

## commerce:delete-product-options

```text
DELETE /v2/stores/{accountId}/products/{productId}/options
deleteProductOptions
Remove options from a product by name
zernio-cli/src/commands/operations.gen.ts:394
positional accountId
positional productId
--names  string-array in body
Raw body flag --body
```

## commerce:delete-store-catalog-sync

```text
DELETE /v2/stores/{accountId}/catalog-syncs/{syncId}
deleteStoreCatalogSync
Stop syncing; items already in the catalog stay there
zernio-cli/src/commands/operations.gen.ts:395
positional accountId
positional syncId
```

## commerce:delete-store-discount

```text
DELETE /v2/stores/{accountId}/discounts/{discountId}
deleteStoreDiscount
Delete a discount
zernio-cli/src/commands/operations.gen.ts:396
positional accountId
positional discountId
```

## commerce:delete-store-marketing-activity

```text
DELETE /v2/stores/{accountId}/marketing-activities/{remoteId}
deleteStoreMarketingActivity
Delete the marketing activity of a remote id
zernio-cli/src/commands/operations.gen.ts:397
positional accountId
positional remoteId
```

## commerce:delete-store-menu

```text
DELETE /v2/stores/{accountId}/menus/{menuId}
deleteStoreMenu
Delete a navigation menu
zernio-cli/src/commands/operations.gen.ts:398
positional accountId
positional menuId
```

## commerce:delete-store-metaobject

```text
DELETE /v2/stores/{accountId}/metaobjects/{metaobjectId}
deleteStoreMetaobject
Delete a metaobject
zernio-cli/src/commands/operations.gen.ts:399
positional accountId
positional metaobjectId
```

## commerce:delete-store-page

```text
DELETE /v2/stores/{accountId}/pages/{pageId}
deleteStorePage
Delete a content page
zernio-cli/src/commands/operations.gen.ts:400
positional accountId
positional pageId
```

## commerce:delete-store-price-list-prices

```text
DELETE /v2/stores/{accountId}/price-lists/{priceListId}/prices
deleteStorePriceListPrices
Remove fixed prices of variants from a price list
zernio-cli/src/commands/operations.gen.ts:401
positional accountId
positional priceListId
--variantIds  string-array in body
Raw body flag --body
```

## commerce:delete-store-redirect

```text
DELETE /v2/stores/{accountId}/redirects/{redirectId}
deleteStoreRedirect
Delete a redirect
zernio-cli/src/commands/operations.gen.ts:402
positional accountId
positional redirectId
```

## commerce:delete-variants

```text
DELETE /v2/stores/{accountId}/products/{productId}/variants
deleteVariants
Remove variants from a product
zernio-cli/src/commands/operations.gen.ts:403
positional accountId
positional productId
--variantIds  string-array in body
Raw body flag --body
```

## commerce:duplicate-product

```text
POST /v2/stores/{accountId}/products/{productId}/duplicate
duplicateProduct
Copy a product under a new title
zernio-cli/src/commands/operations.gen.ts:404
positional accountId
positional productId
--idempotency-key?  string in header
--title  string in body
--status?  string in body
--includeImages?  boolean in body
Raw body flag --body
```

## commerce:edit-store-order

```text
POST /v2/stores/{accountId}/orders/{orderId}/edits
editStoreOrder
Add variants to an order or change the quantities of its lines, as a job
zernio-cli/src/commands/operations.gen.ts:405
positional accountId
positional orderId
--idempotency-key?  string in header
--add?  json in body Variants to add to the order.
--quantities?  json in body New quantities of existing lines; 0 removes the line.
--notifyCustomer?  boolean in body
--staffNote?  string in body
Raw body flag --body
Job operation  --wait
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · blogs:list to business-agent:list-websites](04-commands.md)

Next · [Commands · commerce:get-collection to connections:list-organization-users](06-commands.md)
