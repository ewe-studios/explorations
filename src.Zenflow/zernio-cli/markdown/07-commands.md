# Commands · connections:list-organizations to creators:list-campaign-submissions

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

## connections:list-organizations

```text
GET /v2/connections/organizations
listConnectionOrganizations
List the organizations whose admin granted Zernio access to their mailboxes
zernio-cli/src/commands/operations.gen.ts:486
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
Paged result  --all
```

## connections:update-domain

```text
PATCH /v2/connections/domains/{domainId}
updateConnectionDomain
Turn connect links on a domain on or off
zernio-cli/src/commands/operations.gen.ts:487
positional domainId
--connectEnabled  boolean in body Whether new connect links open on this domain once it is active.
Raw body flag --body
```

## connections:update-oauth-app

```text
PATCH /v2/connections/oauth-apps/{appId}
updateOAuthApp
Change the label, secret, Meta app keys or scope areas of one of your own apps
zernio-cli/src/commands/operations.gen.ts:488
positional appId
--label?  string in body
--clientSecret?  string in body
--metaAppId?  string in body
--metaAppSecret?  string in body
--slackSigningSecret?  string in body
--scopeAreas?  string-array in body
--callbackOnConnectDomain?  boolean in body Put the OAuth callback on your active connect domain, so the provider can verify your brand. Defaults to false. Allow the new redirectUri in the provider console first, since the keys are checked against it.
Raw body flag --body
```

## connections:update-organization

```text
PATCH /v2/connections/organizations/{orgConnectionId}
updateConnectionOrganization
Change which mailboxes an organization connection allows, or its Google super admin
zernio-cli/src/commands/operations.gen.ts:489
positional orgConnectionId
--allowedEmails?  json in body The new allowlist, or null to allow every mailbox. Mailboxes outside a narrowed list stop getting tokens.
--adminEmail?  json in body Google only: the super admin the user list is read as, or null.
Raw body flag --body
```

## connections:update-settings

```text
PATCH /v2/connections/settings
updateConnectionSettings
Change the settings of the hosted connect flow
zernio-cli/src/commands/operations.gen.ts:490
--welcomeScreen  json in body Replaces the whole welcome screen: fields left out are cleared.
Raw body flag --body
```

## contacts:create

```text
POST /v2/contacts
createContact
Create a contact, with its first channel when the account and identifier are sent
zernio-cli/src/commands/operations.gen.ts:491
--idempotency-key?  string in header
--profileId  string in body
--name  string in body
--email?  string in body
--company?  string in body
--tags?  string-array in body
--isSubscribed?  boolean in body
--customFields?  json in body
--notes?  string in body
--channel?  json in body The account must be on profileId. A second contact cannot take an identifier the account already holds: 409.
Raw body flag --body
```

## contacts:create-field

```text
POST /v2/contacts/fields
createContactField
Define a custom field on a profile
zernio-cli/src/commands/operations.gen.ts:492
--idempotency-key?  string in header
--profileId  string in body
--name  string in body
--slug?  string in body
--type  string in body
--options?  string-array in body
Raw body flag --body
```

## contacts:create-import

```text
POST /v2/contacts/imports
createContactImport
Import contacts
zernio-cli/src/commands/operations.gen.ts:493
--idempotency-key?  string in header
--profileId  string in body
--accountId?  string in body
--contacts  json in body
Raw body flag --body
Job operation  --wait
```

## contacts:create-opt-out

```text
POST /v2/contacts/opt-outs
createContactOptOut
Stop messaging a recipient from one of the team's SMS numbers, or unsubscribe a contact from an iMessage sender (refuse…
zernio-cli/src/commands/operations.gen.ts:494
--accountId  string in body The SMS or iMessage account the recipient opted out from.
--contact  string in body E.164 phone number with a leading +, or an Apple ID email for an iMessage account.
Raw body flag --body
```

## contacts:delete

```text
DELETE /v2/contacts/{contactId}
deleteContact
Delete a contact and its channels
zernio-cli/src/commands/operations.gen.ts:495
positional contactId
```

## contacts:delete-custom-field

```text
DELETE /v2/contacts/fields/{fieldId}
deleteCustomField
Delete a custom field and clear its values
zernio-cli/src/commands/operations.gen.ts:496
positional fieldId
--idempotency-key?  string in header
Job operation  --wait
```

## contacts:delete-opt-out

```text
DELETE /v2/contacts/opt-outs
deleteContactOptOut
Lift an opt-out set through the API, or resubscribe an iMessage contact. An SMS opt-out the recipient set by texting ST…
zernio-cli/src/commands/operations.gen.ts:497
--accountId  string in query The SMS or iMessage account the recipient opted out from.
--contact  string in query E.164 phone number with a leading +, or an Apple ID email for an iMessage account.
```

## contacts:get

```text
GET /v2/contacts/{contactId}
getContact
Get a contact with its channels
zernio-cli/src/commands/operations.gen.ts:498
positional contactId
```

## contacts:list

```text
GET /v2/contacts
listContacts
List the contacts of the team, newest first, by name when searching, or by identifier on one account
zernio-cli/src/commands/operations.gen.ts:499
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
--accountId?  string in query The contacts with a channel on this account, ordered by their identifier on it. Each row carries that channel. With tags or isSubscribed a page examines at most 1,000 channels, so it can hold fewer rows than limit and still answer hasMore:…
--search?  string in query Part of the name, email or company, at least 3 characters. Orders the list by name.
--tags?  string in query Comma separated. Contacts carrying any of these tags.
--isSubscribed?  boolean in query
--include?  string in query total adds pagination.total, counted on the first page up to 10,000 and carried by the cursor.
Paged result  --all
```

## contacts:list-channels

```text
GET /v2/contacts/{contactId}/channels
listContactChannels
The channels of a contact: one per account and identifier it was reached on
zernio-cli/src/commands/operations.gen.ts:500
positional contactId
```

## contacts:list-fields

```text
GET /v2/contacts/fields
listContactFields
The custom fields contacts can carry, by name
zernio-cli/src/commands/operations.gen.ts:501
--profileId?  string in query
```

## contacts:list-opt-outs

```text
GET /v2/contacts/opt-outs
listContactOptOuts
The recipients who opted out of the team's SMS numbers or unsubscribed from its iMessage senders, newest conversation f…
zernio-cli/src/commands/operations.gen.ts:502
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## contacts:list-tags

```text
GET /v2/contacts/tags
listContactTags
The tags the team's contacts carry, alphabetically
zernio-cli/src/commands/operations.gen.ts:503
--profileId?  string in query
```

## contacts:update

```text
PATCH /v2/contacts/{contactId}
updateContact
Change a contact and set or clear its custom field values
zernio-cli/src/commands/operations.gen.ts:504
positional contactId
--name?  string in body
--email?  string in body
--company?  string in body
--avatarUrl?  string in body
--tags?  string-array in body Replaces the tags.
--isSubscribed?  boolean in body
--isBlocked?  boolean in body
--notes?  string in body
--customFields?  json in body Sets each value by slug; null clears it. Slugs left out keep their value.
Raw body flag --body
```

## contacts:update-field

```text
PATCH /v2/contacts/fields/{fieldId}
updateContactField
Rename a custom field or change its options
zernio-cli/src/commands/operations.gen.ts:505
positional fieldId
--name?  string in body
--options?  string-array in body
Raw body flag --body
```

## conversations:create-account-label

```text
POST /v2/accounts/{accountId}/conversation-labels
createAccountConversationLabel
Create a label on a Facebook Page, to put on its Messenger conversations
zernio-cli/src/commands/operations.gen.ts:506
positional accountId
--name  string in body
Raw body flag --body
```

## conversations:create-label

```text
POST /v2/conversations/{conversationId}/labels
createConversationLabel
Put one of the Page's labels on a Facebook Messenger conversation
zernio-cli/src/commands/operations.gen.ts:507
positional conversationId
--labelId  string in body The label id on Meta, as the account's conversation labels list it.
Raw body flag --body
```

## conversations:create-message-reaction

```text
POST /v2/conversations/{conversationId}/messages/{messageId}/reactions
createMessageReaction
React to a message
zernio-cli/src/commands/operations.gen.ts:508
positional conversationId
positional messageId
--emoji  string in body Reactions work on Telegram, WhatsApp, Slack, Instagram, Facebook and iMessage.
Raw body flag --body
```

## conversations:create-thread-control-change

```text
POST /v2/conversations/{conversationId}/thread-control
createThreadControlChange
Take, pass, release or request control of a thread
zernio-cli/src/commands/operations.gen.ts:509
positional conversationId
--action  string in body
--target?  string in body WhatsApp only: pass control to the AI agent.
--targetAppId?  string in body Facebook and Instagram only: the Meta app to pass control to. Required with action pass.
--metadata?  string in body
Raw body flag --body
```

## conversations:create-typing-indicator

```text
POST /v2/conversations/{conversationId}/typing-indicators
createTypingIndicator
Show a typing indicator to the contact
zernio-cli/src/commands/operations.gen.ts:510
positional conversationId
```

## conversations:delete

```text
DELETE /v2/conversations/{conversationId}
deleteConversation
Delete a conversation and its stored messages
zernio-cli/src/commands/operations.gen.ts:511
positional conversationId
```

## conversations:delete-account-label

```text
DELETE /v2/accounts/{accountId}/conversation-labels/{labelId}
deleteAccountConversationLabel
Delete a label from a Facebook Page
zernio-cli/src/commands/operations.gen.ts:512
positional accountId
positional labelId
```

## conversations:delete-label

```text
DELETE /v2/conversations/{conversationId}/labels/{labelId}
deleteConversationLabel
Take a label off a Facebook Messenger conversation
zernio-cli/src/commands/operations.gen.ts:513
positional conversationId
positional labelId
```

## conversations:delete-message

```text
DELETE /v2/conversations/{conversationId}/messages/{messageId}
deleteMessage
Delete a message you sent
zernio-cli/src/commands/operations.gen.ts:514
positional conversationId
positional messageId
```

## conversations:delete-message-reaction

```text
DELETE /v2/conversations/{conversationId}/messages/{messageId}/reactions
deleteMessageReaction
Remove your reaction from a message
zernio-cli/src/commands/operations.gen.ts:515
positional conversationId
positional messageId
```

## conversations:get

```text
GET /v2/conversations/{conversationId}
getConversation
Get a conversation
zernio-cli/src/commands/operations.gen.ts:516
positional conversationId
```

## conversations:get-message-attachment

```text
GET /v2/conversations/{conversationId}/messages/{messageId}/attachments/{index}
getMessageAttachment
Get a working URL for an attachment of a message
zernio-cli/src/commands/operations.gen.ts:517
positional conversationId
positional messageId
positional index
```

## conversations:get-messenger-contact

```text
GET /v2/conversations/{conversationId}/messenger-contact
getMessengerContact
Get a Messenger contact's locale, time zone and gender
zernio-cli/src/commands/operations.gen.ts:518
positional conversationId
```

## conversations:list

```text
GET /v2/conversations
listConversations
List conversations, newest message first
zernio-cli/src/commands/operations.gen.ts:519
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
--accountId?  string in query
--platform?  string in query
--status?  string in query
--folder?  string in query requests: Facebook and Instagram message requests, read live, one page and no cursor.
--tags?  string in query Comma separated contact tags, at most 20.
--unread?  boolean in query true: only conversations with unread messages. Not with folder=requests.
--sort?  string in query
--include?  string in query
Paged result  --all
```

## conversations:list-account-labels

```text
GET /v2/accounts/{accountId}/conversation-labels
listAccountConversationLabels
The labels a Facebook Page can put on its Messenger conversations, read live from Meta
zernio-cli/src/commands/operations.gen.ts:520
positional accountId
```

## conversations:list-labels

```text
GET /v2/conversations/{conversationId}/labels
listConversationLabels
The labels on a Facebook Messenger conversation, read live from Meta
zernio-cli/src/commands/operations.gen.ts:521
positional conversationId
```

## conversations:list-messages

```text
GET /v2/conversations/{conversationId}/messages
listConversationMessages
List the messages of a conversation
zernio-cli/src/commands/operations.gen.ts:522
positional conversationId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--sort?  string in query By the time the platform sent the message, oldest first by default as in a chat. sent-desc pages newest first. A Facebook thread read live from the platform always pages newest first: sortApplied says so.
--include?  string in query
Paged result  --all
```

## conversations:read

```text
POST /v2/conversations/{conversationId}/reads
createConversationRead
Mark a conversation as read
zernio-cli/src/commands/operations.gen.ts:523
positional conversationId
```

## conversations:search

```text
GET /v2/conversations/search
searchConversations
Find conversations of one account by the contact
zernio-cli/src/commands/operations.gen.ts:524
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--participant  string in query Part of the contact's name, username, phone number or id, or of an email thread's subject. Case insensitive.
--accountId  string in query Required. Each page looks at up to 5,000 conversations of the account, newest first, so a page can hold fewer matches than limit, or none, while hasMore is true. Follow nextCursor until hasMore is false to search the whole account.
Paged result  --all
```

## conversations:search-messages

```text
GET /v2/messages/search
searchMessages
Search message text in a time window, newest first
zernio-cli/src/commands/operations.gen.ts:525
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--query  string in query Whole words, case and accent insensitive. "quoted phrase", OR and -word work as in a web search.
--fromDate  string in query Required. At most 31 days before toDate.
--toDate?  string in query Exclusive. Defaults to now.
--accountId?  string in query
--profileId?  string in query
--direction?  string in query
Paged result  --all
```

## conversations:send-message

```text
POST /v2/messages
sendMessage
Send a message in a conversation, or start a conversation with a recipient
zernio-cli/src/commands/operations.gen.ts:526
--idempotency-key?  string in header
--conversationId?  string in body Our conversation id. A reply to an Instagram or Facebook message request accepts it. To start a conversation instead, pass accountId with to or toUsername.
--accountId?  string in body With to or toUsername: the account that sends. WhatsApp, SMS, RCS, iMessage, X, Bluesky, Slack, Gmail, Outlook and IMAP accounts can start a conversation. An SMS sender ID is an SMS account: pass the id that GET /v2/channels/sms/sender-ids…
--to?  string in body With accountId: the recipient. A phone number in international format (WhatsApp, SMS, RCS, iMessage), an email address (Gmail, Outlook, IMAP, iMessage), a Slack member id or an X user id.
--toUsername?  string in body With accountId: the recipient's X username or Bluesky handle, with or without @.
--skipDmCheck?  boolean in body X, on a start: skip the check that the recipient accepts DMs from this account. Without it, a recipient who does not accept them answers 422 dm_not_allowed.
--message?  string in body
--attachmentUrl?  string in body
--attachmentType?  string in body
--attachmentName?  string in body
--quickReplies?  json in body
--buttons?  json in body
--template?  json in body
--sharedMediaId?  string in body
--sticker?  string in body
--replyMarkup?  json in body
--interactive?  json in body
--location?  json in body
--contacts?  json in body
--messagingType?  string in body
--messageTag?  string in body
--replyTo?  string in body
--category?  string in body
--linkPreview?  boolean in body
--voiceNote?  boolean in body
--subject?  string in body
--effect?  string in body
--contactCard?  boolean in body
--channel?  string in body
--cc?  string-array in body
--flow?  json in body WhatsApp only: a message with a button that opens a WhatsApp Flow. Sent alone, without other content fields.
--mediaUrls?  string-array in body SMS only: up to 10 public media URLs, sent as one MMS. A start may send them without message.
--sendAt?  string in body SMS only: when the carrier sends the message, ISO 8601 with offset, in the future. The carrier holds it until then and the answer comes at once.
--rcs?  json in body RCS only: the rich content, the text sent as SMS from the agent's fallback number to a phone that cannot receive RCS (fallbackText), and how long the carrier keeps trying (ttlSeconds). Pass message or rcs.content, not both.
Raw body flag --body
```

## conversations:update

```text
PATCH /v2/conversations/{conversationId}
updateConversation
Archive or reopen a conversation
zernio-cli/src/commands/operations.gen.ts:527
positional conversationId
--status  string in body Gmail and Outlook threads are archived or reopened in the mailbox first, so a provider refusal leaves the conversation unchanged. To mark a conversation read, use POST /conversations/{conversationId}/reads.
Raw body flag --body
```

## conversations:update-message

```text
PATCH /v2/conversations/{conversationId}/messages/{messageId}
updateMessage
Edit a message you sent
zernio-cli/src/commands/operations.gen.ts:528
positional conversationId
positional messageId
--text?  string in body Telegram and iMessage. iMessage edits only the text, within 15 minutes of sending (409 edit_window_expired after that).
--replyMarkup?  json in body Telegram only: the inline keyboard under the message.
Raw body flag --body
```

## creator-portal:create-draft

```text
POST /v2/creator-portal/{token}/drafts
createCreatorPortalDraft
Send a draft for the campaign team to review before publishing
zernio-cli/src/commands/operations.gen.ts:529
positional token
--idempotency-key?  string in header
--mediaUrl  string in body
--mediaType  string in body
--caption?  string in body
--revisionOf?  string in body
Raw body flag --body
```

## creator-portal:create-draft-upload

```text
POST /v2/creator-portal/{token}/draft-uploads
createCreatorPortalDraftUpload
Get a presigned URL to upload one draft file
zernio-cli/src/commands/operations.gen.ts:530
positional token
--filename  string in body
--contentType  string in body
--size?  number in body
Raw body flag --body
```

## creator-portal:create-link-recovery

```text
POST /v2/creator-portal/link-recoveries
createCreatorPortalLinkRecovery
Email a creator their portal links. Always 202, so the answer never tells whether the address has links
zernio-cli/src/commands/operations.gen.ts:531
--idempotency-key?  string in header
--email  string in body
--campaignId?  string in body
Raw body flag --body
Job operation  --wait
```

## creator-portal:create-payout-login

```text
POST /v2/creator-portal/{token}/payout-logins
createCreatorPortalPayoutLogin
Get a one-time link to the creator's Stripe payout dashboard
zernio-cli/src/commands/operations.gen.ts:532
positional token
```

## creator-portal:create-payout-onboarding

```text
POST /v2/creator-portal/{token}/payout-onboardings
createCreatorPortalPayoutOnboarding
Start or resume payout account setup with Stripe
zernio-cli/src/commands/operations.gen.ts:533
positional token
--country?  string in body
--returnUrl?  string in body
Raw body flag --body
```

## creator-portal:create-sample

```text
POST /v2/creator-portal/{token}/samples
createCreatorPortalSample
Request a product sample shipped to the creator
zernio-cli/src/commands/operations.gen.ts:534
positional token
--idempotency-key?  string in header
--productId  string in body
--variantId?  string in body
--shippingAddress  json in body
--note?  string in body
Raw body flag --body
```

## creator-portal:create-submission

```text
POST /v2/creator-portal/{token}/submissions
createCreatorPortalSubmission
Submit a published post to the campaign
zernio-cli/src/commands/operations.gen.ts:535
positional token
--idempotency-key?  string in header
--url  string in body
--draftId?  string in body
Raw body flag --body
```

## creator-portal:get

```text
GET /v2/creator-portal/{token}
getCreatorPortal
Read a creator's portal: campaign, accounts, submissions, drafts, samples, earnings and payout setup
zernio-cli/src/commands/operations.gen.ts:536
positional token
```

## creator-portal:get-payout-statement

```text
GET /v2/creator-portal/{token}/payouts/{transferId}/statement
getCreatorPortalPayoutStatement
Download the PDF statement of one payout
zernio-cli/src/commands/operations.gen.ts:537
positional token
positional transferId
```

## creator-portal:join-campaign

```text
POST /v2/creator-portal/{token}/joins
joinCreatorCampaign
Join a campaign through its invite link, or accept a personal invite
zernio-cli/src/commands/operations.gen.ts:538
positional token
--idempotency-key?  string in header
--displayName?  string in body
--email?  string in body
Raw body flag --body
```

## creator-portal:list-payouts

```text
GET /v2/creator-portal/{token}/payouts
listCreatorPortalPayouts
List the creator's earnings, holds and payouts in the campaign, newest first
zernio-cli/src/commands/operations.gen.ts:539
positional token
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## creator-portal:remove-account

```text
DELETE /v2/creator-portal/{token}/accounts/{accountId}
removeCreatorPortalAccount
Remove a connected account from the creator portal
zernio-cli/src/commands/operations.gen.ts:540
positional token
positional accountId
```

## creator-portal:start-connection

```text
POST /v2/creator-portal/{token}/connections
startCreatorPortalConnection
Start connecting a social account to the creator portal
zernio-cli/src/commands/operations.gen.ts:541
positional token
--platform  string in body
--windowUrl?  string in body
--returnUrl?  string in body
Raw body flag --body
```

## creator-portal:update-submission

```text
PATCH /v2/creator-portal/{token}/submissions/{submissionId}
updateCreatorPortalSubmission
Set or clear a TikTok submission's Spark code
zernio-cli/src/commands/operations.gen.ts:542
positional token
positional submissionId
--sparkAuthCode  json in body
Raw body flag --body
```

## creators:activate-campaign

```text
POST /v2/creator-campaigns/{campaignId}/activate
activateCreatorCampaign
Open a creator campaign to creators
zernio-cli/src/commands/operations.gen.ts:543
positional campaignId
```

## creators:approve-campaign-draft

```text
POST /v2/creator-campaigns/{campaignId}/drafts/{draftId}/approve
approveCreatorCampaignDraft
Approve a draft so the creator can publish it
zernio-cli/src/commands/operations.gen.ts:544
positional campaignId
positional draftId
```

## creators:approve-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/approve
approveCreatorCampaignParticipant
Let a creator waiting for approval into a campaign
zernio-cli/src/commands/operations.gen.ts:545
positional campaignId
positional participantId
```

## creators:approve-campaign-sample

```text
POST /v2/creator-campaigns/{campaignId}/samples/{sampleId}/approve
approveCreatorCampaignSample
Approve a sample request, creating its free-product discount code in the store
zernio-cli/src/commands/operations.gen.ts:546
positional campaignId
positional sampleId
```

## creators:approve-campaign-submission

```text
POST /v2/creator-campaigns/{campaignId}/submissions/{submissionId}/approve
approveCreatorCampaignSubmission
Approve a submitted post
zernio-cli/src/commands/operations.gen.ts:547
positional campaignId
positional submissionId
--idempotency-key?  string in header
```

## creators:close-campaign

```text
POST /v2/creator-campaigns/{campaignId}/close
closeCreatorCampaign
Close a creator campaign for good, splitting a pool budget among its participants
zernio-cli/src/commands/operations.gen.ts:548
positional campaignId
--idempotency-key?  string in header
```

## creators:create-campaign

```text
POST /v2/creator-campaigns
createCreatorCampaign
Create a creator campaign as a draft
zernio-cli/src/commands/operations.gen.ts:549
--idempotency-key?  string in header
--profileId  string in body
--name  string in body
--brandName  string in body
--economics  json in body
--caps?  json in body
--platforms?  string-array in body
--contentRules?  json in body
--startsAt?  json in body
--endsAt?  json in body
--trackingDays?  number in body
--trackingFrom?  string in body
--holdDays?  number in body
--maxPostAgeMinutes?  json in body
--settlement?  string in body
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

## creators:create-campaign-adjustment

```text
POST /v2/creator-campaigns/{campaignId}/adjustments
createCreatorCampaignAdjustment
Add to or take from what a participant can be paid, with a cause
zernio-cli/src/commands/operations.gen.ts:550
positional campaignId
--idempotency-key?  string in header
--participantId  string in body
--amountCents  number in body
--cause  string in body
Raw body flag --body
```

## creators:create-campaign-invite-link

```text
POST /v2/creator-campaigns/{campaignId}/invite-links
createCreatorCampaignInviteLink
Create an open link any creator can use to join a campaign
zernio-cli/src/commands/operations.gen.ts:551
positional campaignId
--idempotency-key?  string in header
```

## creators:decline-campaign-sample

```text
POST /v2/creator-campaigns/{campaignId}/samples/{sampleId}/decline
declineCreatorCampaignSample
Decline a sample request
zernio-cli/src/commands/operations.gen.ts:552
positional campaignId
positional sampleId
--reason  string in body
Raw body flag --body
```

## creators:deny-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants/{participantId}/deny
denyCreatorCampaignParticipant
Turn down a creator waiting for approval
zernio-cli/src/commands/operations.gen.ts:553
positional campaignId
positional participantId
```

## creators:get-campaign

```text
GET /v2/creator-campaigns/{campaignId}
getCreatorCampaign
Get a creator campaign
zernio-cli/src/commands/operations.gen.ts:554
positional campaignId
--include?  string in query Comma-separated. counts adds participant, submission, draft and sample counters; payable sums what every participant can be paid now.
```

## creators:get-campaign-draft

```text
GET /v2/creator-campaigns/{campaignId}/drafts/{draftId}
getCreatorCampaignDraft
Get a draft with every version of it
zernio-cli/src/commands/operations.gen.ts:555
positional campaignId
positional draftId
```

## creators:get-campaign-participant

```text
GET /v2/creator-campaigns/{campaignId}/participants/{participantId}
getCreatorCampaignParticipant
Get a participant of a creator campaign with its balances
zernio-cli/src/commands/operations.gen.ts:556
positional campaignId
positional participantId
```

## creators:get-campaign-submission

```text
GET /v2/creator-campaigns/{campaignId}/submissions/{submissionId}
getCreatorCampaignSubmission
Get a submitted post with its metric snapshots
zernio-cli/src/commands/operations.gen.ts:557
positional campaignId
positional submissionId
```

## creators:invite-campaign-participant

```text
POST /v2/creator-campaigns/{campaignId}/participants
inviteCreatorCampaignParticipant
Invite a creator to a campaign, emailing the invite when an email is given
zernio-cli/src/commands/operations.gen.ts:558
positional campaignId
--idempotency-key?  string in header
--displayName  string in body
--email?  string in body
Raw body flag --body
```

## creators:launch-campaign-ads

```text
POST /v2/creator-campaigns/{campaignId}/ad-launches
launchCreatorCampaignAds
Run approved campaign posts as ads, each on its own, as a job
zernio-cli/src/commands/operations.gen.ts:559
positional campaignId
--idempotency-key?  string in header
--submissionIds  string-array in body
--network  string in body
--accountId  string in body
--adAccountId  string in body
--adSetId?  string in body
--existingCampaignId?  string in body
--dailyBudget?  number in body
--identity  string in body
--body?  string in body
--headline?  string in body
--callToAction?  string in body
--linkUrl?  string in body
--status?  string in body
Raw body flag --raw-body
Job operation  --wait
```

## creators:list-campaign-drafts

```text
GET /v2/creator-campaigns/{campaignId}/drafts
listCreatorCampaignDrafts
List the latest version of each draft in a creator campaign
zernio-cli/src/commands/operations.gen.ts:560
positional campaignId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--participantId?  string in query
--status?  string in query
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## creators:list-campaign-orders

```text
GET /v2/creator-campaigns/{campaignId}/orders
listCreatorCampaignOrders
List the store orders tied to a campaign, newest first
zernio-cli/src/commands/operations.gen.ts:561
positional campaignId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--participantId?  string in query
--status?  string in query
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## creators:list-campaign-participants

```text
GET /v2/creator-campaigns/{campaignId}/participants
listCreatorCampaignParticipants
List the participants of a creator campaign with their balances, newest first
zernio-cli/src/commands/operations.gen.ts:562
positional campaignId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## creators:list-campaign-referral-codes

```text
GET /v2/creator-campaigns/{campaignId}/referral-codes
listCreatorCampaignReferralCodes
List each active or suspended participant's store discount code and tracking link
zernio-cli/src/commands/operations.gen.ts:563
positional campaignId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## creators:list-campaign-samples

```text
GET /v2/creator-campaigns/{campaignId}/samples
listCreatorCampaignSamples
List the product samples creators asked for in a campaign
zernio-cli/src/commands/operations.gen.ts:564
positional campaignId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--participantId?  string in query
--status?  string in query
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## creators:list-campaign-submissions

```text
GET /v2/creator-campaigns/{campaignId}/submissions
listCreatorCampaignSubmissions
List the posts creators submitted to a campaign
zernio-cli/src/commands/operations.gen.ts:565
positional campaignId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--participantId?  string in query
--status?  string in query
--flag?  string in query
--platform?  string in query
--minScore?  number in query Lowest authenticity score, 0 to 100.
--maxScore?  number in query Highest authenticity score, 0 to 100.
--search?  string in query Matches the creator name or the post id.
--sort?  string in query
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · commerce:get-collection to connections:list-organization-users](06-commands.md)

Next · [Commands · creators:list-campaigns to email:update-signature](08-commands.md)
