# Commands · creators:list-campaigns to email:update-signature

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

## creators:list-campaigns

```text
GET /v2/creator-campaigns
listCreatorCampaigns
List creator campaigns, newest first
zernio-cli/src/commands/operations.gen.ts:566
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query
--profileId?  string in query
--search?  string in query Matches the campaign name.
--include?  string in query Comma-separated. counts adds participant, submission, draft and sample counters; payable sums what every participant can be paid now. total counts the list on the first page, up to 1,000.
Paged result  --all
```

## creators:move-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/move
moveCreatorCampaignParticipant
Move a participant to another campaign of the same owner, before any money touched it
zernio-cli/src/commands/operations.gen.ts:567
positional campaignId
positional participantId
--targetCampaignId  string in body
Raw body flag --body
```

## creators:pause-campaign

```text
POST /v2/creator-campaigns/{campaignId}/pause
pauseCreatorCampaign
Pause a creator campaign
zernio-cli/src/commands/operations.gen.ts:568
positional campaignId
```

## creators:raise-campaign-budget

```text
POST /v2/creator-campaigns/{campaignId}/budget
raiseCreatorCampaignBudget
Raise the budget of a creator campaign
zernio-cli/src/commands/operations.gen.ts:569
positional campaignId
--idempotency-key?  string in header
--budgetCents  number in body
Raw body flag --body
```

## creators:reinstate-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/reinstate
reinstateCreatorCampaignParticipant
Reinstate a suspended participant
zernio-cli/src/commands/operations.gen.ts:570
positional campaignId
positional participantId
```

## creators:reject-campaign-draft

```text
POST /v2/creator-campaigns/{campaignId}/drafts/{draftId}/reject
rejectCreatorCampaignDraft
Reject a draft for good
zernio-cli/src/commands/operations.gen.ts:571
positional campaignId
positional draftId
--reason  string in body
Raw body flag --body
```

## creators:reject-campaign-submission

```text
POST /v2/creator-campaigns/{campaignId}/submissions/{submissionId}/reject
rejectCreatorCampaignSubmission
Reject a submitted post
zernio-cli/src/commands/operations.gen.ts:572
positional campaignId
positional submissionId
--idempotency-key?  string in header
--reason  string in body
Raw body flag --body
```

## creators:remove-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/remove
removeCreatorCampaignParticipant
Remove a participant from a campaign
zernio-cli/src/commands/operations.gen.ts:573
positional campaignId
positional participantId
```

## creators:reopen-campaign-submission

```text
POST /v2/creator-campaigns/{campaignId}/submissions/{submissionId}/reopen
reopenCreatorCampaignSubmission
Put a rejected post back up for review
zernio-cli/src/commands/operations.gen.ts:574
positional campaignId
positional submissionId
--idempotency-key?  string in header
```

## creators:request-campaign-draft-revision

```text
POST /v2/creator-campaigns/{campaignId}/drafts/{draftId}/request-revision
requestCreatorCampaignDraftRevision
Ask the creator for a new version of a draft, with timed comments
zernio-cli/src/commands/operations.gen.ts:575
positional campaignId
positional draftId
--note?  string in body
--comments?  json in body
Raw body flag --body
```

## creators:resend-campaign-invite

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/resend-invite
resendCreatorCampaignInvite
Email the invite again to an invited participant
zernio-cli/src/commands/operations.gen.ts:576
positional campaignId
positional participantId
--idempotency-key?  string in header
```

## creators:settle-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/settlements
settleCreatorCampaignParticipant
Record a payout made outside Zernio to a participant
zernio-cli/src/commands/operations.gen.ts:577
positional campaignId
positional participantId
--idempotency-key?  string in header
--amountCents?  number in body
--externalReference?  string in body
--recordOnly?  boolean in body
Raw body flag --body
```

## creators:ship-campaign-sample

```text
POST /v2/creator-campaigns/{campaignId}/samples/{sampleId}/ship
shipCreatorCampaignSample
Mark an approved sample as shipped, with an optional tracking link
zernio-cli/src/commands/operations.gen.ts:578
positional campaignId
positional sampleId
--trackingUrl?  string in body
Raw body flag --body
```

## creators:suspend-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/suspend
suspendCreatorCampaignParticipant
Stop a participant from submitting and earning until reinstated
zernio-cli/src/commands/operations.gen.ts:579
positional campaignId
positional participantId
```

## creators:update-campaign

```text
PATCH /v2/creator-campaigns/{campaignId}
updateCreatorCampaign
Change the settings of a creator campaign
zernio-cli/src/commands/operations.gen.ts:580
positional campaignId
--name?  string in body
--brandName?  string in body
--platforms?  string-array in body
--contentRules?  json in body
--startsAt?  json in body
--endsAt?  json in body
--trackingDays?  number in body
--trackingFrom?  string in body
--holdDays?  number in body
--maxPostAgeMinutes?  json in body
--settlement?  string in body
--economics?  json in body
--caps?  json in body
--branding?  json in body
--storeAccountId?  string in body
--landingUrl?  json in body
--codeDiscountPercent?  json in body
--autoPayout?  json in body
--joinApproval?  string in body
--requireDraftApproval?  boolean in body
--sampleProductIds?  string-array in body
--sampleContentDueDays?  number in body
--creatorReturnOrigins?  string-array in body
--hostedJoinPage?  boolean in body
--creatorPortalUrl?  json in body
Raw body flag --body
```

## crm-records:create-activity

```text
POST /v2/crms/{accountId}/contacts/{contactId}/activities
createCrmActivity
Log a message, call or meeting on a contact of a connected CRM
zernio-cli/src/commands/operations.gen.ts:581
positional accountId
positional contactId
--idempotency-key?  string in header
--body  string in body
--subject?  string in body
--channel?  string in body
--direction?  string in body
--occurredAt?  string in body
Raw body flag --raw-body
```

## crm-records:create-contact

```text
POST /v2/crms/{accountId}/contacts
createCrmContact
Create a contact in a connected CRM (a Lead or a Contact in Salesforce)
zernio-cli/src/commands/operations.gen.ts:582
positional accountId
--idempotency-key?  string in header
--firstName?  json in body
--lastName?  json in body
--email?  json in body
--phone?  json in body
--company?  json in body
--ownerId?  json in body
--properties?  json in body
--createAs?  string in body
Raw body flag --body
```

## crm-records:get-contact

```text
GET /v2/crms/{accountId}/contacts/{contactId}
getCrmContact
Get a contact or lead of a connected CRM, read live from the CRM
zernio-cli/src/commands/operations.gen.ts:583
positional accountId
positional contactId
--properties?  string in query
--includeRaw?  string in query
```

## crm-records:get-deal

```text
GET /v2/crms/{accountId}/deals/{dealId}
getCrmDeal
Get a deal or opportunity of a connected CRM, read live from the CRM
zernio-cli/src/commands/operations.gen.ts:584
positional accountId
positional dealId
--properties?  string in query
--includeRaw?  string in query
```

## crm-records:list-contacts

```text
GET /v2/crms/{accountId}/contacts
listCrmContacts
Find the contacts and leads of a connected CRM by one of q, email or phone, read live from the CRM
zernio-cli/src/commands/operations.gen.ts:585
positional accountId
--properties?  string in query
--includeRaw?  string in query
--q?  string in query
--email?  string in query
--phone?  string in query
--limit?  number in query
--cursor?  string in query
Paged result  --all
```

## crm-records:list-deals

```text
GET /v2/crms/{accountId}/deals
listCrmDeals
List the deals or opportunities of a connected CRM, last changed first, read live from the CRM
zernio-cli/src/commands/operations.gen.ts:586
positional accountId
--properties?  string in query
--includeRaw?  string in query
--stage?  string in query
--updatedSince?  string in query
--limit?  number in query
--cursor?  string in query
Paged result  --all
```

## crm-records:list-owners

```text
GET /v2/crms/{accountId}/owners
listCrmOwners
List the users of a connected CRM that records can be assigned to, read live from the CRM
zernio-cli/src/commands/operations.gen.ts:587
positional accountId
--limit?  number in query
--cursor?  string in query
--includeRaw?  string in query
Paged result  --all
```

## crm-records:update-contact

```text
PATCH /v2/crms/{accountId}/contacts/{contactId}
updateCrmContact
Change the fields of a contact or lead in a connected CRM
zernio-cli/src/commands/operations.gen.ts:588
positional accountId
positional contactId
--firstName?  json in body
--lastName?  json in body
--email?  json in body
--phone?  json in body
--company?  json in body
--ownerId?  json in body
--properties?  json in body
Raw body flag --body
```

## crm-records:update-deal

```text
PATCH /v2/crms/{accountId}/deals/{dealId}
updateCrmDeal
Change the stage, amount or fields of a deal or opportunity in a connected CRM
zernio-cli/src/commands/operations.gen.ts:589
positional accountId
positional dealId
--name?  string in body
--stage?  string in body
--amount?  number in body
--currency?  string in body
--closeDate?  json in body
--ownerId?  string in body
--properties?  json in body
Raw body flag --body
```

## discord:add-member-role

```text
POST /v2/channels/discord/{accountId}/members/{userId}/roles
addDiscordMemberRole
Give a member a role. Giving a role the member has changes nothing
zernio-cli/src/commands/operations.gen.ts:590
positional accountId
positional userId
--roleId  string in body
Raw body flag --body
```

## discord:create-event

```text
POST /v2/channels/discord/{accountId}/events
createDiscordEvent
Create a scheduled event in the account's Discord server: external, voice or stage
zernio-cli/src/commands/operations.gen.ts:591
positional accountId
--name  string in body
--description?  string in body
--startsAt  string in body
--entity  json in body
--imageUrl?  string in body A public https URL of a JPEG or PNG under 5 MB, used as the cover.
Raw body flag --body
```

## discord:create-role

```text
POST /v2/channels/discord/{accountId}/roles
createDiscordRole
Create a role in the account's Discord server. The bot needs Manage Roles
zernio-cli/src/commands/operations.gen.ts:592
positional accountId
--name  string in body
--color?  number in body RGB color as an integer (0xFF0000 is 16711680).
--hoist?  boolean in body Show members with this role apart in the member list.
--mentionable?  boolean in body
--permissions?  string in body Discord permission bit set, as a decimal string.
Raw body flag --body
```

## discord:create-thread

```text
POST /v2/channels/discord/{accountId}/channels/{channelId}/threads
createDiscordThread
Start a thread in a channel of the account's server, from a message or on its own
zernio-cli/src/commands/operations.gen.ts:593
positional accountId
positional channelId
--name  string in body
--messageId?  string in body Start the thread from this message. Without it, a standalone public thread.
--autoArchiveDuration?  json in body Minutes of inactivity before Discord archives the thread.
Raw body flag --body
```

## discord:crosspost-message

```text
POST /v2/channels/discord/{accountId}/channels/{channelId}/messages/{messageId}/crosspost
crosspostDiscordMessage
Publish an announcement channel message to the servers that follow the channel
zernio-cli/src/commands/operations.gen.ts:594
positional accountId
positional channelId
positional messageId
```

## discord:delete-event

```text
DELETE /v2/channels/discord/{accountId}/events/{eventId}
deleteDiscordEvent
Delete a scheduled event. To keep it in the server's history, cancel it instead
zernio-cli/src/commands/operations.gen.ts:595
positional accountId
positional eventId
```

## discord:delete-message

```text
DELETE /v2/channels/discord/{accountId}/channels/{channelId}/messages/{messageId}
deleteDiscordMessage
Delete a message in a channel of the account's server
zernio-cli/src/commands/operations.gen.ts:596
positional accountId
positional channelId
positional messageId
```

## discord:delete-role

```text
DELETE /v2/channels/discord/{accountId}/roles/{roleId}
deleteDiscordRole
Delete a role of the account's Discord server
zernio-cli/src/commands/operations.gen.ts:597
positional accountId
positional roleId
```

## discord:get-event

```text
GET /v2/channels/discord/{accountId}/events/{eventId}
getDiscordEvent
One scheduled event of the account's Discord server
zernio-cli/src/commands/operations.gen.ts:598
positional accountId
positional eventId
```

## discord:get-member

```text
GET /v2/channels/discord/{accountId}/members/{userId}
getDiscordMember
One member of the account's Discord server
zernio-cli/src/commands/operations.gen.ts:599
positional accountId
positional userId
```

## discord:list-events

```text
GET /v2/channels/discord/{accountId}/events
listDiscordEvents
Scheduled events of the account's Discord server
zernio-cli/src/commands/operations.gen.ts:600
positional accountId
--withUserCount?  boolean in query Add user_count, the members interested in each event.
```

## discord:list-members

```text
GET /v2/channels/discord/{accountId}/members
listDiscordMembers
Members of the account's Discord server, read live from Discord in user id order
zernio-cli/src/commands/operations.gen.ts:601
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## discord:list-pins

```text
GET /v2/channels/discord/{accountId}/channels/{channelId}/pins
listDiscordPins
Pinned messages of a channel, most recently pinned first. Discord keeps at most 50
zernio-cli/src/commands/operations.gen.ts:602
positional accountId
positional channelId
```

## discord:list-roles

```text
GET /v2/channels/discord/{accountId}/roles
listDiscordRoles
Roles of the account's Discord server
zernio-cli/src/commands/operations.gen.ts:603
positional accountId
```

## discord:pin-message

```text
POST /v2/channels/discord/{accountId}/channels/{channelId}/pins
pinDiscordMessage
Pin a message in a channel of the account's server
zernio-cli/src/commands/operations.gen.ts:604
positional accountId
positional channelId
--messageId  string in body
Raw body flag --body
```

## discord:remove-member-role

```text
DELETE /v2/channels/discord/{accountId}/members/{userId}/roles/{roleId}
removeDiscordMemberRole
Take a role away from a member
zernio-cli/src/commands/operations.gen.ts:605
positional accountId
positional userId
positional roleId
```

## discord:search-members

```text
GET /v2/channels/discord/{accountId}/members/search
searchDiscordMembers
Members of the account's Discord server whose username or nickname starts with the query
zernio-cli/src/commands/operations.gen.ts:606
positional accountId
--query  string in query A prefix: Discord matches the start of the username or nickname.
--limit?  number in query Members, 1 to 100. Defaults to 25.
```

## discord:send-direct-message

```text
POST /v2/channels/discord/{accountId}/dms
sendDiscordDirectMessage
Send a direct message from the bot to a member of the account's Discord server. Counts as a message
zernio-cli/src/commands/operations.gen.ts:607
positional accountId
--userId  string in body The Discord user to message. They must be a member of the account's server.
--content?  string in body
--embeds?  json in body
--attachments?  json in body
--tts?  boolean in body
Raw body flag --body
```

## discord:unpin-message

```text
DELETE /v2/channels/discord/{accountId}/channels/{channelId}/pins/{messageId}
unpinDiscordMessage
Unpin a message in a channel of the account's server
zernio-cli/src/commands/operations.gen.ts:608
positional accountId
positional channelId
positional messageId
```

## discord:update-event

```text
PATCH /v2/channels/discord/{accountId}/events/{eventId}
updateDiscordEvent
Change or cancel a scheduled event. Only the fields sent change
zernio-cli/src/commands/operations.gen.ts:609
positional accountId
positional eventId
--name?  string in body
--description?  string in body
--startsAt?  string in body
--endsAt?  string in body
--location?  string in body External events only.
--status?  string in body cancelled is how an event is cancelled; Discord refuses most other moves.
--imageUrl?  string in body A public https URL of a JPEG or PNG under 5 MB, used as the cover.
Raw body flag --body
```

## discord:update-role

```text
PATCH /v2/channels/discord/{accountId}/roles/{roleId}
updateDiscordRole
Change a role of the account's Discord server. Only the fields sent change
zernio-cli/src/commands/operations.gen.ts:610
positional accountId
positional roleId
--name?  string in body
--color?  number in body RGB color as an integer (0xFF0000 is 16711680).
--hoist?  boolean in body Show members with this role apart in the member list.
--mentionable?  boolean in body
--permissions?  string in body Discord permission bit set, as a decimal string.
Raw body flag --body
```

## email:add-shared-mailbox

```text
POST /v2/email/shared-mailboxes
addEmailSharedMailbox
Add a shared mailbox under an Outlook account, after checking the account can open it. One added already answers 200
zernio-cli/src/commands/operations.gen.ts:611
--accountId  string in body The Outlook account to add it under.
--address  string in body
--displayName?  string in body
Raw body flag --body
```

## email:cancel-scheduled-message

```text
DELETE /v2/email/scheduled-messages/{scheduleId}
cancelScheduledEmailMessage
Cancel a scheduled send that has not left yet, and delete its held draft
zernio-cli/src/commands/operations.gen.ts:612
positional scheduleId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:create-draft

```text
POST /v2/email/drafts
createEmailDraft
Save a draft in the mailbox: a new mail, a reply (inReplyTo) or a forward (forwardOf). It answers its version as ETag
zernio-cli/src/commands/operations.gen.ts:613
--idempotency-key?  string in header
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--cc?  json in body
--bcc?  json in body
--replyTo?  json in body
--fromName?  string in body
--from?  string in body A send-as address of the mailbox. Without it, the mailbox's own address.
--appendSignature?  boolean in body
--signatureId?  string in body
--text?  string in body
--html?  string in body
--attachments?  json in body
--headers?  json in body X- headers, List-Unsubscribe, List-Unsubscribe-Post, List-Id, Precedence and Auto-Submitted only.
--metadata?  json in body
--trackOpens?  boolean in body Needs html: the open pixel is an image.
--trackLinks?  boolean in body Needs html: only html links are rewritten.
--trackReplies?  boolean in body
--to?  json in body A draft can be saved before it has recipients.
--subject?  string in body
--inReplyTo?  string in body Make a reply draft in that message's thread. The kind is fixed at creation.
--replyAll?  boolean in body With inReplyTo: address it from the original; leave out to, cc and bcc.
--forwardOf?  string in body Make a forward draft of that message.
--includeAttachments?  boolean in body
--excludeAttachmentIds?  string-array in body
Raw body flag --body
```

## email:create-label

```text
POST /v2/email/labels
createEmailLabel
Create a Gmail label or an Outlook category. One that exists with that name answers 200 with it
zernio-cli/src/commands/operations.gen.ts:614
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--name  string in body
--color?  json in body Gmail only, from its own palette; Gmail refuses other colors.
Raw body flag --body
```

## email:create-signature

```text
POST /v2/email/signatures
createEmailSignature
Create an email signature for the team or for one mailbox
zernio-cli/src/commands/operations.gen.ts:615
--accountId?  string in body The mailbox it belongs to. Without it, every mailbox of the team.
--name  string in body
--html  string in body
--text?  string in body
--defaultFor?  string-array in body Send-as addresses this signature is the default for.
Raw body flag --body
```

## email:declare-send-as

```text
POST /v2/email/send-as
declareEmailSendAs
Declare an address the mailbox may send from (Outlook shared mailboxes and delegates, IMAP aliases). One the mailbox li…
zernio-cli/src/commands/operations.gen.ts:616
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--email  string in body
--name?  string in body
Raw body flag --body
```

## email:delete-draft

```text
DELETE /v2/email/drafts/{draftId}
deleteEmailDraft
Delete a draft from the mailbox
zernio-cli/src/commands/operations.gen.ts:617
positional draftId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:delete-label

```text
DELETE /v2/email/labels/{labelId}
deleteEmailLabel
Delete a Gmail label or an Outlook category. Messages keep everything else
zernio-cli/src/commands/operations.gen.ts:618
positional labelId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:delete-signature

```text
DELETE /v2/email/signatures/{signatureId}
deleteEmailSignature
Delete an email signature
zernio-cli/src/commands/operations.gen.ts:619
positional signatureId
```

## email:download-attachment

```text
GET /v2/email/messages/{messageId}/attachments/{attachmentId}
downloadEmailAttachment
The bytes of an attachment of a message
zernio-cli/src/commands/operations.gen.ts:620
positional messageId
positional attachmentId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
```

## email:forward-message

```text
POST /v2/email/messages/{messageId}/forwards
forwardEmailMessage
Forward a message with its attachments and a note above it. X-Zernio-Send-Limit, X-Zernio-Send-Remaining and X-Zernio-S…
zernio-cli/src/commands/operations.gen.ts:621
positional messageId
--idempotency-key?  string in header
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--to  json in body
--subject?  string in body
--includeAttachments?  boolean in body False keeps only the original's inline images.
--excludeAttachmentIds?  string-array in body
--cc?  json in body
--bcc?  json in body
--replyTo?  json in body
--fromName?  string in body
--from?  string in body A send-as address of the mailbox. Without it, the mailbox's own address.
--appendSignature?  boolean in body
--signatureId?  string in body
--text?  string in body
--html?  string in body
--attachments?  json in body
--headers?  json in body X- headers, List-Unsubscribe, List-Unsubscribe-Post, List-Id, Precedence and Auto-Submitted only.
--metadata?  json in body
--trackOpens?  boolean in body Needs html: the open pixel is an image.
--trackLinks?  boolean in body Needs html: only html links are rewritten.
--trackReplies?  boolean in body
Raw body flag --body
```

## email:get-draft

```text
GET /v2/email/drafts/{draftId}
getEmailDraft
One draft of the mailbox, with its version as ETag
zernio-cli/src/commands/operations.gen.ts:622
positional draftId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:get-message

```text
GET /v2/email/messages/{messageId}
getEmailMessage
One message of a mailbox, read live from the provider
zernio-cli/src/commands/operations.gen.ts:623
positional messageId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
--includeHeaders?  boolean in query Add every header of the message.
--raw?  boolean in query Add the RFC 822 source.
--clean?  boolean in query Add clean: the text without quoted history, signature and forward headers.
```

## email:get-scheduled-message

```text
GET /v2/email/scheduled-messages/{scheduleId}
getScheduledEmailMessage
One scheduled send of a mailbox
zernio-cli/src/commands/operations.gen.ts:624
positional scheduleId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:get-signature

```text
GET /v2/email/signatures/{signatureId}
getEmailSignature
One email signature
zernio-cli/src/commands/operations.gen.ts:625
positional signatureId
```

## email:get-thread

```text
GET /v2/email/threads/{threadId}
getEmailThread
One conversation of a mailbox with its messages, read live from the provider
zernio-cli/src/commands/operations.gen.ts:626
positional threadId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
--clean?  boolean in query Add clean to each message.
```

## email:import-signatures

```text
POST /v2/email/signatures/imports
importEmailSignatures
Copy the Gmail signatures of a mailbox into Zernio signatures, each the default for its address. Importing again refres…
zernio-cli/src/commands/operations.gen.ts:627
--accountId  string in body A Gmail mailbox: Outlook does not expose its signatures.
Raw body flag --body
```

## email:list-drafts

```text
GET /v2/email/drafts
listEmailDrafts
Drafts of a mailbox, read live from the provider
zernio-cli/src/commands/operations.gen.ts:628
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
--limit?  number in query Drafts per page, 1 to 100. Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## email:list-folders

```text
GET /v2/email/folders
listEmailFolders
Folders of a mailbox, read live from the provider, or the last ones it answered when it does not
zernio-cli/src/commands/operations.gen.ts:629
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
```

## email:list-labels

```text
GET /v2/email/labels
listEmailLabels
Gmail labels or Outlook categories of a mailbox. IMAP has none
zernio-cli/src/commands/operations.gen.ts:630
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
```

## email:list-messages

```text
GET /v2/email/messages
listEmailMessages
Messages of a mailbox, newest first by default, read live from Gmail, Outlook or IMAP
zernio-cli/src/commands/operations.gen.ts:631
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--folder?  string in query A folder id from GET /v2/email/folders, or inbox, sent, drafts, trash, spam or archive.
--unread?  boolean in query
--starred?  boolean in query
--hasAttachment?  boolean in query
--subject?  string in query
--from?  string in query
--to?  string in query
--cc?  string in query
--bcc?  string in query
--anyEmail?  string in query An address in from, to, cc or bcc.
--after?  string in query
--before?  string in query
--searchQueryNative?  string in query A search in the provider's own syntax (Gmail search, Microsoft KQL, IMAP SEARCH text).
--sortOrder?  string in query
Paged result  --all
```

## email:list-scheduled-messages

```text
GET /v2/email/scheduled-messages
listScheduledEmailMessages
Scheduled sends of a mailbox, soonest first, including the ones already sent, failed or cancelled
zernio-cli/src/commands/operations.gen.ts:632
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
--status?  string in query
Paged result  --all
```

## email:list-send-as

```text
GET /v2/email/send-as
listEmailSendAs
Addresses a mailbox can send from (for from): the provider's list plus the ones declared on it
zernio-cli/src/commands/operations.gen.ts:633
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:list-shared-mailboxes

```text
GET /v2/email/shared-mailboxes
listEmailSharedMailboxes
Shared mailboxes added under an Outlook account, each an account of its own
zernio-cli/src/commands/operations.gen.ts:634
--accountId  string in query The Outlook account they were added under.
```

## email:list-signatures

```text
GET /v2/email/signatures
listEmailSignatures
Email signatures kept in Zernio for the team, or for one mailbox
zernio-cli/src/commands/operations.gen.ts:635
--accountId?  string in query Only the signatures of this mailbox and the team-wide ones.
```

## email:list-threads

```text
GET /v2/email/threads
listEmailThreads
Conversations of a mailbox, newest first by default, read live from Gmail, Outlook or IMAP
zernio-cli/src/commands/operations.gen.ts:636
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox. Read live from the provider.
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--folder?  string in query A folder id from GET /v2/email/folders, or inbox, sent, drafts, trash, spam or archive.
--unread?  boolean in query
--starred?  boolean in query
--hasAttachment?  boolean in query
--subject?  string in query
--from?  string in query
--to?  string in query
--cc?  string in query
--bcc?  string in query
--anyEmail?  string in query An address in from, to, cc or bcc.
--after?  string in query
--before?  string in query
--searchQueryNative?  string in query A search in the provider's own syntax (Gmail search, Microsoft KQL, IMAP SEARCH text).
--sortOrder?  string in query
Paged result  --all
```

## email:remove-send-as

```text
DELETE /v2/email/send-as/{email}
removeEmailSendAs
Remove a declared address. Addresses the provider lists stay
zernio-cli/src/commands/operations.gen.ts:637
positional email
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:reply-to-message

```text
POST /v2/email/messages/{messageId}/replies
replyToEmailMessage
Reply to a message in its thread, to the sender or to everyone. X-Zernio-Send-Limit, X-Zernio-Send-Remaining and X-Zern…
zernio-cli/src/commands/operations.gen.ts:638
positional messageId
--idempotency-key?  string in header
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--to?  json in body Without it, the reply goes to the sender (or to everyone with mode replyAll).
--subject?  string in body
--mode?  string in body
--cc?  json in body
--bcc?  json in body
--replyTo?  json in body
--fromName?  string in body
--from?  string in body A send-as address of the mailbox. Without it, the mailbox's own address.
--appendSignature?  boolean in body
--signatureId?  string in body
--text?  string in body
--html?  string in body
--attachments?  json in body
--headers?  json in body X- headers, List-Unsubscribe, List-Unsubscribe-Post, List-Id, Precedence and Auto-Submitted only.
--metadata?  json in body
--trackOpens?  boolean in body Needs html: the open pixel is an image.
--trackLinks?  boolean in body Needs html: only html links are rewritten.
--trackReplies?  boolean in body
Raw body flag --body
```

## email:schedule-message

```text
POST /v2/email/scheduled-messages
scheduleEmailMessage
Schedule an email, a reply or an existing draft to go out between 1 minute and 30 days from now
zernio-cli/src/commands/operations.gen.ts:639
--idempotency-key?  string in header
--if-match?  string in header With draftId: the draft version it was scheduled from; a newer save answers 409.
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--to?  json in body Required for a new mail. For a reply (replyToMessageId), leave it out to answer the sender, or everyone with mode replyAll.
--subject?  string in body Required for a new mail. A reply takes the original subject when left out.
--replyToMessageId?  string in body Send it in the thread of this message, with its In-Reply-To and References.
--cc?  json in body
--bcc?  json in body
--replyTo?  json in body
--fromName?  string in body
--from?  string in body A send-as address of the mailbox. Without it, the mailbox's own address.
--appendSignature?  boolean in body
--signatureId?  string in body
--text?  string in body
--html?  string in body
--attachments?  json in body
--headers?  json in body X- headers, List-Unsubscribe, List-Unsubscribe-Post, List-Id, Precedence and Auto-Submitted only.
--metadata?  json in body
--trackOpens?  boolean in body Needs html: the open pixel is an image.
--trackLinks?  boolean in body Needs html: only html links are rewritten.
--trackReplies?  boolean in body
--mode?  string in body With replyToMessageId: schedule it as a reply to the sender or to everyone.
--scheduledFor  string in body When to send, 1 minute to 30 days from now.
--holdAsDraft?  boolean in body Keep it as a draft in the mailbox until then; it goes out as the draft stands at scheduledFor.
--draftId?  string in body Schedule this draft of the mailbox as it stands then, and send only accountId, draftId and scheduledFor. It stays editable in Drafts until it leaves.
Raw body flag --body
```

## email:send-draft

```text
POST /v2/email/drafts/{draftId}/send
sendEmailDraft
Send a draft now as it stands. To send it later, POST /v2/email/scheduled-messages with draftId
zernio-cli/src/commands/operations.gen.ts:640
positional draftId
--idempotency-key?  string in header
--if-match?  string in header The draft version (its ETag) the change was made from: a newer save answers 409 with the current version.
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
Raw body flag --body
```

## email:send-message

```text
POST /v2/email/messages
sendEmailMessage
Send an email now from a mailbox. To send later, POST /v2/email/scheduled-messages. X-Zernio-Send-Limit, X-Zernio-Send-…
zernio-cli/src/commands/operations.gen.ts:641
--idempotency-key?  string in header
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--to  json in body
--subject  string in body
--replyToMessageId?  string in body Send it in the thread of this message, with its In-Reply-To and References.
--cc?  json in body
--bcc?  json in body
--replyTo?  json in body
--fromName?  string in body
--from?  string in body A send-as address of the mailbox. Without it, the mailbox's own address.
--appendSignature?  boolean in body
--signatureId?  string in body
--text?  string in body
--html?  string in body
--attachments?  json in body
--headers?  json in body X- headers, List-Unsubscribe, List-Unsubscribe-Post, List-Id, Precedence and Auto-Submitted only.
--metadata?  json in body
--trackOpens?  boolean in body Needs html: the open pixel is an image.
--trackLinks?  boolean in body Needs html: only html links are rewritten.
--trackReplies?  boolean in body
Raw body flag --body
```

## email:trash-message

```text
DELETE /v2/email/messages/{messageId}
trashEmailMessage
Move a message to the trash. The provider empties it on its own schedule
zernio-cli/src/commands/operations.gen.ts:642
positional messageId
--accountId  string in query A connected Gmail, Outlook or IMAP mailbox.
```

## email:update-draft

```text
PATCH /v2/email/drafts/{draftId}
updateEmailDraft
Change a draft. Fields left out keep their value; attachments replace the whole set
zernio-cli/src/commands/operations.gen.ts:643
positional draftId
--if-match?  string in header The draft version (its ETag) the change was made from: a newer save answers 409 with the current version.
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--to?  json in body
--cc?  json in body
--bcc?  json in body
--replyTo?  json in body
--subject?  string in body
--text?  string in body
--html?  string in body
--attachments?  json in body Replaces the whole set.
--signatureId?  json in body Swap the Zernio signature in the new body for this one; null takes it out. Send the new html or text with it.
Raw body flag --body
```

## email:update-message

```text
PATCH /v2/email/messages/{messageId}
updateEmailMessage
Mark a message read or starred, move it to a folder, or add and remove labels
zernio-cli/src/commands/operations.gen.ts:644
positional messageId
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--unread?  boolean in body
--starred?  boolean in body
--folder?  string in body Move to this folder: an id from GET /v2/email/folders, or inbox, archive, trash or spam.
--addLabels?  string-array in body Gmail label ids or Outlook category names, 20 at most.
--removeLabels?  string-array in body
Raw body flag --body
```

## email:update-signature

```text
PATCH /v2/email/signatures/{signatureId}
updateEmailSignature
Change an email signature
zernio-cli/src/commands/operations.gen.ts:645
positional signatureId
--name?  string in body
--html?  string in body
--text?  json in body
--defaultFor?  string-array in body Send-as addresses this signature is the default for.
Raw body flag --body
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · connections:list-organizations to creators:list-campaign-submissions](07-commands.md)

Next · [Commands · email:update-thread to metrics:get-tracking](09-commands.md)
