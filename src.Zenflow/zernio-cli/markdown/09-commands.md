# Commands · email:update-thread to metrics:get-tracking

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

## email:update-thread

```text
PATCH /v2/email/threads/{threadId}
updateEmailThread
Apply a change to every message of a conversation
zernio-cli/src/commands/operations.gen.ts:646
positional threadId
--accountId  string in body A connected Gmail, Outlook or IMAP mailbox.
--unread?  boolean in body
--starred?  boolean in body
--folder?  string in body Move to this folder: an id from GET /v2/email/folders, or inbox, archive, trash or spam.
--addLabels?  string-array in body Gmail label ids or Outlook category names, 20 at most.
--removeLabels?  string-array in body
Raw body flag --body
```

## external-posts:list

```text
GET /v2/accounts/{accountId}/external-posts
listExternalPosts
List the posts an account published outside Zernio
zernio-cli/src/commands/operations.gen.ts:647
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--include?  string in query
Paged result  --all
```

## external-posts:sync

```text
POST /v2/accounts/{accountId}/external-posts/syncs
createExternalPostsSync
Sync the posts an account published outside Zernio
zernio-cli/src/commands/operations.gen.ts:648
positional accountId
--idempotency-key?  string in header
--url?  string in body
--postId?  string in body
Raw body flag --body
Job operation  --wait
```

## feedback:create

```text
POST /v2/feedback
createFeedback
Send feedback or a bug report to Zernio
zernio-cli/src/commands/operations.gen.ts:649
--type  string in body
--summary  string in body
--details?  string in body
--endpoint?  string in body
--requestId?  string in body
--expected?  string in body
--actual?  string in body
--agent?  json in body
Raw body flag --body
```

## files:create-folder

```text
POST /v2/files/folders
createFileFolder
Create a folder in a connected drive
zernio-cli/src/commands/operations.gen.ts:650
--idempotency-key?  string in header
--accountId  string in body
--name  string in body
--parentId?  string in body
Raw body flag --body
```

## files:create-picker-session

```text
POST /v2/files/picker-sessions
createPickerSession
Get a single-use, 2-hour hosted Google Picker link for an end user to grant files
zernio-cli/src/commands/operations.gen.ts:651
--accountId  string in body
--redirectUrl?  string in body
--fileIds?  string-array in body
--mimeTypes?  string-array in body
--multiselect?  boolean in body
Raw body flag --body
```

## files:create-share-link

```text
POST /v2/files/{fileId}/share-links
createFileShareLink
Grant anyone with the link read access to a file and get the link
zernio-cli/src/commands/operations.gen.ts:652
positional fileId
--accountId  string in body
Raw body flag --body
```

## files:delete

```text
DELETE /v2/files/{fileId}
deleteFile
Move a file to the trash of its drive
zernio-cli/src/commands/operations.gen.ts:653
positional fileId
--accountId  string in query
```

## files:download

```text
GET /v2/files/{fileId}/download
downloadFile
Download the bytes of a file
zernio-cli/src/commands/operations.gen.ts:654
positional fileId
--accountId  string in query
```

## files:get

```text
GET /v2/files/{fileId}
getFile
Get a file or folder of a connected drive
zernio-cli/src/commands/operations.gen.ts:655
positional fileId
--accountId  string in query
```

## files:list

```text
GET /v2/files
listFiles
List the files in a folder of a connected drive, or search it by name
zernio-cli/src/commands/operations.gen.ts:656
--accountId  string in query
--folderId?  string in query
--q?  string in query
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## files:update

```text
PATCH /v2/files/{fileId}
updateFile
Rename a file or move it to another folder
zernio-cli/src/commands/operations.gen.ts:657
positional fileId
--accountId  string in body
--name?  string in body
--parentId?  string in body
Raw body flag --body
```

## files:upload

```text
POST /v2/files
uploadFile
Upload a file to a connected drive from a public URL
zernio-cli/src/commands/operations.gen.ts:658
--idempotency-key?  string in header
--accountId  string in body
--name  string in body
--contentType  string in body
--parentId?  string in body
--url  string in body
--convertTo?  string in body
Raw body flag --body
```

## google-business:complete-verification

```text
POST /v2/accounts/{accountId}/locations/{locationId}/verifications/{verificationId}/complete
completeGoogleBusinessVerification
Finish a verification of a Google Business location with the code Google sent
zernio-cli/src/commands/operations.gen.ts:659
positional accountId
positional locationId
positional verificationId
--idempotency-key?  string in header
--pin  string in body
Raw body flag --body
```

## google-business:create-media

```text
POST /v2/accounts/{accountId}/locations/{locationId}/media
createGoogleBusinessMedia
Add a photo or video to a Google Business location from a public URL
zernio-cli/src/commands/operations.gen.ts:660
positional accountId
positional locationId
--sourceUrl  string in body
--mediaFormat?  string in body
--description?  string in body
--category?  string in body
Raw body flag --body
```

## google-business:create-place-action

```text
POST /v2/accounts/{accountId}/locations/{locationId}/place-actions
createGoogleBusinessPlaceAction
Add a booking, ordering or shopping link to a Google Business location
zernio-cli/src/commands/operations.gen.ts:661
positional accountId
positional locationId
--uri  string in body
--placeActionType  string in body
Raw body flag --body
```

## google-business:delete-media

```text
DELETE /v2/accounts/{accountId}/locations/{locationId}/media/{mediaId}
deleteGoogleBusinessMedia
Remove a photo or video from a Google Business location
zernio-cli/src/commands/operations.gen.ts:662
positional accountId
positional locationId
positional mediaId
```

## google-business:delete-place-action

```text
DELETE /v2/accounts/{accountId}/locations/{locationId}/place-actions/{placeActionId}
deleteGoogleBusinessPlaceAction
Remove a link from a Google Business location
zernio-cli/src/commands/operations.gen.ts:663
positional accountId
positional locationId
positional placeActionId
```

## google-business:fetch-verification-options

```text
POST /v2/accounts/{accountId}/locations/{locationId}/verification-options
fetchGoogleBusinessVerificationOptions
Ask Google which verification methods a Google Business location can use
zernio-cli/src/commands/operations.gen.ts:664
positional accountId
positional locationId
--languageCode  string in body
--context?  json in body Only for a service area business: the address Google sends the verification to.
Raw body flag --body
```

## google-business:get-attributes

```text
GET /v2/accounts/{accountId}/locations/{locationId}/attributes
getGoogleBusinessAttributes
Get the attributes a Google Business location shows (amenities, payments, accessibility...)
zernio-cli/src/commands/operations.gen.ts:665
positional accountId
positional locationId
```

## google-business:get-food-menus

```text
GET /v2/accounts/{accountId}/locations/{locationId}/food-menus
getGoogleBusinessFoodMenus
Get the food menus of a Google Business location
zernio-cli/src/commands/operations.gen.ts:666
positional accountId
positional locationId
```

## google-business:get-location

```text
GET /v2/accounts/{accountId}/locations/{locationId}
getGoogleBusinessLocation
Read the details of a Google Business location from the copy stored at its last read, with the time of that read
zernio-cli/src/commands/operations.gen.ts:667
positional accountId
positional locationId
--fields?  string in query Comma-separated top-level fields, any of: name, title, storeCode, languageCode, phoneNumbers, categories, storefrontAddress, websiteUri, regularHours, specialHours, moreHours, serviceArea, labels, latlng, openInfo, metadata, profile, relat…
--refresh?  boolean in query Read the location again from Google and store it, at most once a minute. The first read of a location always reads Google.
```

## google-business:get-services

```text
GET /v2/accounts/{accountId}/locations/{locationId}/services
getGoogleBusinessServices
Get the services a Google Business location lists
zernio-cli/src/commands/operations.gen.ts:668
positional accountId
positional locationId
```

## google-business:get-verifications

```text
GET /v2/accounts/{accountId}/locations/{locationId}/verifications
getGoogleBusinessVerifications
Get whether a Google Business location is verified and its verification attempts
zernio-cli/src/commands/operations.gen.ts:669
positional accountId
positional locationId
```

## google-business:list-attribute-metadata

```text
GET /v2/accounts/{accountId}/locations/{locationId}/attribute-metadata
listGoogleBusinessAttributeMetadata
List the attributes a Google Business location can set, with their allowed values
zernio-cli/src/commands/operations.gen.ts:670
positional accountId
positional locationId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## google-business:list-categories

```text
GET /v2/accounts/{accountId}/business-categories
listGoogleBusinessCategories
List the Google Business categories of a country and language, optionally matching a name
zernio-cli/src/commands/operations.gen.ts:671
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--regionCode  string in query
--languageCode  string in query A BCP 47 language code such as es or en-GB.
--search?  string in query
Paged result  --all
```

## google-business:list-category-attribute-metadata

```text
GET /v2/accounts/{accountId}/business-categories/{categoryId}/attribute-metadata
listGoogleBusinessCategoryAttributeMetadata
List the attributes a Google Business category offers in a country, with their allowed values
zernio-cli/src/commands/operations.gen.ts:672
positional accountId
positional categoryId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--regionCode  string in query
--languageCode?  string in query A BCP 47 language code such as es or en-GB.
Paged result  --all
```

## google-business:list-media

```text
GET /v2/accounts/{accountId}/locations/{locationId}/media
listGoogleBusinessMedia
List the photos and videos of a Google Business location
zernio-cli/src/commands/operations.gen.ts:673
positional accountId
positional locationId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## google-business:list-place-actions

```text
GET /v2/accounts/{accountId}/locations/{locationId}/place-actions
listGoogleBusinessPlaceActions
List the booking, ordering and shopping links of a Google Business location
zernio-cli/src/commands/operations.gen.ts:674
positional accountId
positional locationId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## google-business:start-verification

```text
POST /v2/accounts/{accountId}/locations/{locationId}/verifications
startGoogleBusinessVerification
Start verifying a Google Business location: Google sends a code by the method chosen
zernio-cli/src/commands/operations.gen.ts:675
positional accountId
positional locationId
--idempotency-key?  string in header
--method  string in body
--languageCode?  string in body
--phoneNumber?  string in body
--emailAddress?  string in body
--mailerContact?  string in body ADDRESS: the contact name printed on the postcard.
--context?  json in body Only for a service area business: the address Google sends the verification to.
--token?  json in body VETTED_PARTNER: the token a vetted partner was given.
Raw body flag --body
```

## google-business:update-attributes

```text
PATCH /v2/accounts/{accountId}/locations/{locationId}/attributes
updateGoogleBusinessAttributes
Change attributes of a Google Business location
zernio-cli/src/commands/operations.gen.ts:676
positional accountId
positional locationId
--attributes  json in body
--attributeMask  string in body
Raw body flag --body
```

## google-business:update-food-menus

```text
PATCH /v2/accounts/{accountId}/locations/{locationId}/food-menus
updateGoogleBusinessFoodMenus
Change the food menus of a Google Business location
zernio-cli/src/commands/operations.gen.ts:677
positional accountId
positional locationId
--menus  json in body
--updateMask?  string in body
Raw body flag --body
```

## google-business:update-location

```text
PATCH /v2/accounts/{accountId}/locations/{locationId}
updateGoogleBusinessLocation
Change the details of a Google Business location on Google, then store the location as Google answers it
zernio-cli/src/commands/operations.gen.ts:678
positional accountId
positional locationId
--updateMask  string in body Comma-separated Location fields to change, as Google names them, such as regularHours, specialHours or profile.description.
--changes  json in body The new values, shaped as a Google Location: only the fields named in updateMask are applied.
Raw body flag --body
```

## google-business:update-place-action

```text
PATCH /v2/accounts/{accountId}/locations/{locationId}/place-actions/{placeActionId}
updateGoogleBusinessPlaceAction
Change the URL or the type of a link of a Google Business location
zernio-cli/src/commands/operations.gen.ts:679
positional accountId
positional locationId
positional placeActionId
--uri?  string in body
--placeActionType?  string in body
Raw body flag --body
```

## google-business:update-services

```text
PATCH /v2/accounts/{accountId}/locations/{locationId}/services
updateGoogleBusinessServices
Replace the services a Google Business location lists
zernio-cli/src/commands/operations.gen.ts:680
positional accountId
positional locationId
--serviceItems  json in body The whole list of services: it replaces the one on Google.
Raw body flag --body
```

## imessage:add-group-participant

```text
POST /v2/channels/imessage/groups/{conversationId}/participants
addImessageGroupParticipant
Add a contact to a group
zernio-cli/src/commands/operations.gen.ts:681
positional conversationId
--accountId  string in body The iMessage account (sender) of the group.
--contact  string in body
Raw body flag --body
```

## imessage:add-sandbox-contact

```text
POST /v2/channels/imessage/sandbox/contacts
addImessageSandboxContact
Invite a phone or Apple ID email to the sandbox. It joins by sending the join text to the sandbox line
zernio-cli/src/commands/operations.gen.ts:682
--handle  string in body
Raw body flag --body
```

## imessage:cancel-sender

```text
DELETE /v2/channels/imessage/senders/{senderId}
cancelImessageSender
Cancel a sender: its account stops and billing ends after the current month. Refused while the order is being set up
zernio-cli/src/commands/operations.gen.ts:683
positional senderId
```

## imessage:create-group

```text
POST /v2/channels/imessage/groups
createImessageGroup
Start a group chat from one of your senders. The provider creates it and sends the first message later; the thread appe…
zernio-cli/src/commands/operations.gen.ts:684
--accountId  string in body The iMessage account (sender) of the group.
--contacts  string-array in body
--text  string in body
--name?  string in body
--channel?  string in body
Raw body flag --body
Job operation  --wait
```

## imessage:create-opt-in-link

```text
POST /v2/channels/imessage/senders/{senderId}/opt-in-links
createImessageOptInLink
A tracked opt-in link for an active sender: the contact taps it and their first message completes the opt-in, carrying …
zernio-cli/src/commands/operations.gen.ts:685
positional senderId
--body  string in body
--parameters?  json in body
--optInCode?  string in body
Raw body flag --raw-body
```

## imessage:get-group

```text
GET /v2/channels/imessage/groups/{conversationId}
getImessageGroup
A group's name, participants and channel, as the provider answers them
zernio-cli/src/commands/operations.gen.ts:686
positional conversationId
--accountId  string in query The iMessage account (sender) of the group.
```

## imessage:get-sender

```text
GET /v2/channels/imessage/senders/{senderId}
getImessageSender
An iMessage sender with its status, provider health and hosted opt-in page
zernio-cli/src/commands/operations.gen.ts:687
positional senderId
```

## imessage:list-audience

```text
GET /v2/channels/imessage/audience
listImessageAudience
The contacts who messaged your senders, newest message first, with their subscription and the opt-in link that brought …
zernio-cli/src/commands/operations.gen.ts:688
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId?  string in query One sender. Without it, every sender of the team.
--status?  string in query
--search?  string in query Part of the contact's phone, email or name.
Paged result  --all
```

## imessage:list-available-numbers

```text
GET /v2/channels/imessage/available-numbers
listImessageAvailableNumbers
Numbers the provider can assign at once. Ordering one with availableNumberId activates the sender without the provision…
zernio-cli/src/commands/operations.gen.ts:689
--region?  string in query
```

## imessage:list-sandbox-contacts

```text
GET /v2/channels/imessage/sandbox/contacts
listImessageSandboxContacts
The shared sandbox line and the contacts you invited to test with it
zernio-cli/src/commands/operations.gen.ts:690
```

## imessage:list-senders

```text
GET /v2/channels/imessage/senders
listImessageSenders
Every iMessage sender of the team, ordered or registered, with its status
zernio-cli/src/commands/operations.gen.ts:691
--includeCanceled?  boolean in query Also return canceled senders.
```

## imessage:order-sender

```text
POST /v2/channels/imessage/senders
orderImessageSender
Order a new dedicated iMessage sender. It activates in minutes to a few hours: poll GET /v2/channels/imessage/senders/{…
zernio-cli/src/commands/operations.gen.ts:692
--idempotency-key?  string in header
--profileId  string in body
--kind  string in body
--region?  string in body
--availableNumberId?  string in body A number from the available numbers list: assigned and activated on order.
--zipCode?  string in body US only: preferred area for a carrier-assigned number.
--emailName?  string in body
--emailDomain?  string in body
--displayName?  string in body
--contact?  json in body
Raw body flag --body
Job operation  --wait
```

## imessage:register-sender

```text
POST /v2/channels/imessage/senders/registrations
registerImessageSender
Register an iMessage sender you already own at the provider on a profile. It bills the monthly sender fee while active
zernio-cli/src/commands/operations.gen.ts:693
--idempotency-key?  string in header
--profileId  string in body
--sender  string in body The handle the provider gave the sender: a phone number in international format or an email.
--displayName?  string in body
--provider?  string in body
Raw body flag --body
```

## imessage:remove-group-participant

```text
DELETE /v2/channels/imessage/groups/{conversationId}/participants/{contact}
removeImessageGroupParticipant
Remove a contact from a group
zernio-cli/src/commands/operations.gen.ts:694
positional conversationId
positional contact
--accountId  string in query The iMessage account (sender) of the group.
```

## imessage:remove-sandbox-contact

```text
DELETE /v2/channels/imessage/sandbox/contacts/{contactId}
removeImessageSandboxContact
Remove a sandbox contact and its test thread
zernio-cli/src/commands/operations.gen.ts:695
positional contactId
```

## imessage:reserve-available-number

```text
POST /v2/channels/imessage/available-numbers/{numberId}/reservations
reserveImessageAvailableNumber
Hold an available number for three minutes while the buyer decides
zernio-cli/src/commands/operations.gen.ts:696
positional numberId
```

## imessage:update-group

```text
PATCH /v2/channels/imessage/groups/{conversationId}
updateImessageGroup
Rename a group or change its photo, one change per call. An empty photoUrl removes the photo
zernio-cli/src/commands/operations.gen.ts:697
positional conversationId
--accountId  string in body The iMessage account (sender) of the group.
--name?  string in body
--photoUrl?  json in body
Raw body flag --body
```

## imessage:update-sender

```text
PATCH /v2/channels/imessage/senders/{senderId}
updateImessageSender
Change the display name, contact card or call forwarding of a sender
zernio-cli/src/commands/operations.gen.ts:698
positional senderId
--displayName?  string in body
--contact?  json in body
--callForwardingNumber?  json in body
Raw body flag --body
```

## jobs:get

```text
GET /v2/jobs/{jobId}
getJob
Get a job
zernio-cli/src/commands/operations.gen.ts:699
positional jobId
```

## logs:list

```text
GET /v2/logs
listLogs
List logs
zernio-cli/src/commands/operations.gen.ts:700
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--fromDate?  string in query Defaults to 24 hours before toDate.
--toDate?  string in query Exclusive. Defaults to now.
--type  string in query One or more of publishing, connections, messaging, workflow_event, api_request, comma separated.
--status?  string in query
--platform?  string in query
--accountId?  string in query
--profileId?  string in query
--postId?  string in query
--requestId?  string in query
--includeReadReceipts?  boolean in query
--include?  string in query
Paged result  --all
```

## logs:list-post

```text
GET /v2/posts/{postId}/logs
listPostLogs
List the publishing logs of a post
zernio-cli/src/commands/operations.gen.ts:701
positional postId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--include?  string in query
Paged result  --all
```

## media:complete-upload

```text
POST /v2/media/uploads/{uploadId}/complete
completeMediaUpload
Confirm a media upload
zernio-cli/src/commands/operations.gen.ts:702
positional uploadId
```

## media:create-preparation

```text
POST /v2/media/preparations
createMediaPreparation
Prepare media for a platform
zernio-cli/src/commands/operations.gen.ts:703
--idempotency-key?  string in header
--url  string in body
--target  string in body
Raw body flag --body
Job operation  --wait
```

## media:upload

```text
POST /v2/media/uploads
createMediaUpload
Start a media upload
zernio-cli/src/commands/operations.gen.ts:704
--idempotency-key?  string in header
--filename  string in body
--contentType  string in body
--size?  number in body
Raw body flag --body
```

## media:validate

```text
POST /v2/media/validations
validateMedia
Fetch a media URL and check it against each platform size limit
zernio-cli/src/commands/operations.gen.ts:705
--url  string in body
Raw body flag --body
```

## mentions:list

```text
GET /v2/mentions
listMentions
The mentions of the team's LinkedIn, Instagram and Facebook accounts the platforms sent in the last 7 days, newest firs…
zernio-cli/src/commands/operations.gen.ts:706
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId?  string in query One LinkedIn organization, Instagram or Facebook account.
--profileId?  string in query
--order?  string in query desc (default): newest first. asc: oldest first.
Paged result  --all
```

## mentions:reply

```text
POST /v2/mentions/{mentionId}/replies
createMentionReply
Reply to an Instagram mention, on the media or the comment that mentions the account
zernio-cli/src/commands/operations.gen.ts:707
positional mentionId
--idempotency-key?  string in header
--text  string in body
Raw body flag --body
```

## mentions:sync

```text
POST /v2/mentions/syncs
syncMentions
Pull the LinkedIn mentions webhooks missed and fill the text of Instagram mentions, in the background
zernio-cli/src/commands/operations.gen.ts:708
--accountId?  string in body One LinkedIn organization, Instagram or Facebook account.
--profileId?  string in body
Raw body flag --body
Job operation  --wait
```

## metrics:create-campaign-results-upload

```text
POST /v2/campaign-results
createCampaignResultsUpload
Upload results (deals, revenue...) per campaign and day; answers a job that matches the rows to campaigns
zernio-cli/src/commands/operations.gen.ts:709
--idempotency-key?  string in header
--rows  json in body
Raw body flag --body
Job operation  --wait
```

## metrics:create-report

```text
POST /v2/metrics/jobs
createMetricReport
Run a Meta async insights report as a job and read its rows from /jobs/{jobId}/result when it succeeds
zernio-cli/src/commands/operations.gen.ts:710
--idempotency-key?  string in header
--accountId  string in body The Zernio id of the connected Meta ads account.
--adAccountId  string in body The Meta ad account, act_<n>. Read its campaigns, ad sets or ads with level and filtering.
--level?  string in body The level of each row. Defaults to the ad account.
--fields?  string-array in body Meta insights fields, such as spend or impressions, up to 100.
--breakdowns?  string-array in body Meta breakdowns, up to 5.
--actionBreakdowns?  string-array in body An empty array asks Meta for no action breakdown at all.
--actionAttributionWindows?  string-array in body Meta attribution windows, such as 7d_click or 1d_view.
--actionReportTime?  string in body impression, conversion or mixed.
--useUnifiedAttributionSetting?  boolean in body Use each ad set's own attribution setting.
--filtering?  json in body Meta filters of field, operator and value, up to 25.
--fromDate  string in body First day, YYYY-MM-DD, inclusive. A report reads at most 366 days.
--toDate  string in body Last day, YYYY-MM-DD, inclusive.
--timeIncrement?  json in body Days per row, 1 to 90, or monthly or all_days.
--source  string in body Where the report runs. Meta async insights reports only.
Raw body flag --body
Job operation  --wait
```

## metrics:get-account

```text
GET /v2/metrics/accounts
getAccountMetrics
Read followers, account counters and post totals per account, platform or scope, by day, week, month or for the whole r…
zernio-cli/src/commands/operations.gen.ts:711
--accountId?  string in query Comma-separated account ids, up to 25.
--profileId?  string in query One profile id.
--metrics?  string in query Comma-separated metric names from the catalog. Defaults to every metric.
--groupBy?  string in query Comma-separated groupings from the catalog, at most 2.
--fromDate?  string in query First day of the window, YYYY-MM-DD, inclusive.
--toDate?  string in query Last day of the window, YYYY-MM-DD, inclusive.
--platform?  string in query Only with profileId.
--granularity?  string in query total: one row per group for the whole range. day, week (from Monday) or month: one row per group and period.
--attribution?  string in query publish: each post counts on the day it was published. received: each interaction counts on the day it arrived, ranges up to 92 days.
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## metrics:get-ad

```text
GET /v2/metrics/ads
getAdMetrics
Read the metrics of ads by id, or one ad day by day with its breakdowns
zernio-cli/src/commands/operations.gen.ts:712
--adId  string in query Comma-separated Zernio ad ids, up to 100.
--granularity?  string in query day reads one ad, one point per day.
--fromDate?  string in query Without fromDate and toDate, the last 90 days.
--toDate?  string in query Last day, YYYY-MM-DD, inclusive. Defaults to today.
--breakdowns?  string in query Comma-separated breakdowns, read live from the platform. One ad only.
--attributionWindows?  string in query Meta attribution windows for the breakdowns, comma-separated.
```

## metrics:get-ad-account

```text
GET /v2/metrics/ad-accounts
getAdAccountMetrics
Read the uploaded results summed across ad accounts over a range, and the daily delivery of one ad account
zernio-cli/src/commands/operations.gen.ts:713
--fromDate  string in query First day, inclusive.
--toDate  string in query Last day, inclusive. The range is at most 366 days.
--adAccountId?  string in query Comma-separated Zernio ad account ids, up to 100. Defaults to every ad account the key sees. With granularity=day, exactly one.
--granularity?  string in query day adds daily, the delivery metrics of every ad of one ad account per day and currency. Defaults to total.
--goal?  string in query With granularity=day: comma-separated ad goals; only ads with one of them count in daily.
--compare?  string in query With granularity=day: previous adds previousDaily for the range of the same length that ends the day before fromDate.
--model?  string in query The attribution model the uploaded results are counted under. Defaults to last_click.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## metrics:get-ad-set

```text
GET /v2/metrics/ad-sets
getAdSetMetrics
Read the delivery metrics of ad sets by id, or of the ad sets of one campaign
zernio-cli/src/commands/operations.gen.ts:714
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--fromDate  string in query First day, inclusive.
--toDate  string in query Last day, inclusive. The range is at most 366 days. At most 9,200 ad set days (100 ad sets for 92 days, 25 for 366).
--adSetId?  string in query Comma-separated platform ad set ids, up to 100. Send adSetId or campaignId.
--campaignId?  string in query One platform campaign id: answers its ad sets, paged with cursor. Send adSetId or campaignId.
--metrics  string in query Comma-separated delivery metrics (spend, impressions, clicks...) summed over every ad of each ad set.
--granularity?  string in query day adds one point per day to each ad set.
Paged result  --all
```

## metrics:get-campaign

```text
GET /v2/metrics/campaigns
getCampaignMetrics
Read the delivery metrics or the uploaded results of each campaign over a range
zernio-cli/src/commands/operations.gen.ts:715
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--fromDate  string in query First day, inclusive.
--toDate  string in query Last day, inclusive. The range is at most 366 days. With metrics, at most 9,200 campaign days (100 campaigns for 92 days, 25 for 366).
--campaignId?  string in query Comma-separated platform campaign ids. Required with metrics, up to 100.
--metrics?  string in query Comma-separated delivery metrics (spend, impressions, clicks...) summed over every ad of each campaign. Without metrics, each campaign carries its uploaded results.
--granularity?  string in query day adds one point per day to each campaign. Needs metrics.
--breakdowns?  string in query Comma-separated breakdowns, read live from the platform. One campaignId with metrics.
--model?  string in query The attribution model the uploaded results are counted under. Defaults to last_click. Not with metrics, which read delivery.
Paged result  --all
```

## metrics:get-catalog

```text
GET /v2/metrics/catalog
getMetricsCatalog
List the metrics, groupings and limits of each /v2/metrics/{entity} operation
zernio-cli/src/commands/operations.gen.ts:716
--entity?  string in query Only this entity.
--platform?  string in query Only the metrics, groupings and includes this platform reports.
```

## metrics:get-creator-campaign

```text
GET /v2/metrics/creator-campaigns
getCreatorCampaignMetrics
Read a creator campaign's spend, views, earnings and, on request, its ad results and store orders, in total, per partic…
zernio-cli/src/commands/operations.gen.ts:717
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--campaignId  string in query
--groupBy?  string in query campaign answers one row of totals; participant ranks every participant who earned, by earnings, followed with include=ads by those whose posts ran as ads without earnings, by ads.rank; post ranks the posts by earnings.
--include?  string in query Comma-separated. ads adds stored ad results of the posts; orders adds matched store order sums (not with groupBy=post); total counts the rows on the first page, up to 10,000.
--fromDate?  string in query First day of the ad results, YYYY-MM-DD, inclusive. Only with include=ads and with toDate, at most 92 days before it. Without both, ad results cover the last 92 days up to yesterday (UTC); every other figure covers the whole campaign.
--toDate?  string in query Last day of the ad results, YYYY-MM-DD, inclusive. Only with include=ads and with fromDate.
--rankBy?  string in query What ads.rank of each participant ranks the creators whose posts ran as ads by: spend (default), roas or purchases; ties keep the bigger spender first. Only with groupBy=participant and include=ads.
Paged result  --all
```

## metrics:get-events-daily

```text
GET /v2/metrics/events/daily
getEventsDaily
A profile's events per UTC day over a period, with the previous period for comparison: conversions, sends per platform,…
zernio-cli/src/commands/operations.gen.ts:718
--profileId  string in query The profile whose events to read.
--period?  string in query UTC days ending today: today, or the last 7, 30 or 90.
--eventName?  string in query Only this event name.
--sources?  string in query Only these sources, comma-separated.
--platform?  string in query Only sends to this platform, such as metaads.
```

## metrics:get-events-delivery-accuracy

```text
GET /v2/metrics/events/delivery-accuracy
getEventsDeliveryAccuracy
For each forwarding rule of a profile, how many real sales reached its destination over a period, how many events carri…
zernio-cli/src/commands/operations.gen.ts:719
--profileId  string in query The profile whose events to read.
--period?  string in query UTC days ending today: today, or the last 7, 30 or 90.
```

## metrics:get-events-overview

```text
GET /v2/metrics/events/overview
getEventsOverview
Today's events of a profile: conversions and value, sends to each destination and what they dropped, each source, the w…
zernio-cli/src/commands/operations.gen.ts:720
--profileId  string in query The profile whose events to read.
```

## metrics:get-inbox

```text
GET /v2/metrics/inbox
getInboxMetrics
Count messages, conversations and response times per period, account, platform, source, hour of the week or conversation
zernio-cli/src/commands/operations.gen.ts:721
--conversationId?  string in query Comma-separated conversation ids (Zernio or platform), up to 25: one row per conversation.
--accountId?  string in query Comma-separated account ids, up to 25.
--profileId?  string in query One profile id.
--metrics?  string in query Comma-separated metric names from the catalog. Defaults to the counts; response times only when named.
--groupBy?  string in query Comma-separated groupings from the catalog, at most 2.
--fromDate?  string in query First day of the window, YYYY-MM-DD, inclusive.
--toDate?  string in query Last day of the window, YYYY-MM-DD, inclusive.
--platform?  string in query A messaging platform, such as instagram or whatsapp.
--source?  string in query Only messages sent from this source, such as api or broadcast. Not with response time metrics.
--granularity?  string in query total: one row per group for the whole range. day or week (from Monday): one row per group and period.
--sort?  string in query A sort from the catalog, such as messages-desc. With granularity=total.
--include?  string in query Comma-separated includes from the catalog.
--limit?  number in query Rows returned with groupBy=account (10 by default, 100 at most) or groupBy=conversation (50 by default, 1,000 at most).
--cursor?  string in query With groupBy=conversation: pagination.nextCursor of the previous page.
Paged result  --all
```

## metrics:get-insights

```text
GET /v2/metrics/insights
getInsightsMetrics
Read one account's live platform insights, or one post's, for the whole range or day by day, with demographic, hour, ke…
zernio-cli/src/commands/operations.gen.ts:722
--accountId  string in query One account id.
--metrics?  string in query Comma-separated metric names. Defaults to the platform's default metrics.
--platformPostId?  string in query One post of the account, by its platform id: answers the post's live insights instead of the account's. Facebook post earnings, YouTube video days, Instagram story insights (the story media id) and LinkedIn post analytics (urn:li:share or …
--granularity?  string in query Defaults to total; groupBy=hour answers per day.
--groupBy?  string in query demographic: one row per audience segment (age, gender, country...). hour: Instagram followers online, one row per day and hour of the last 30 days. keyword: Google Business search keywords, one row per keyword for the months of the window…
--breakdown?  string in query With groupBy=demographic: comma-separated segments. Defaults to the platform's default segments.
--timeframe?  string in query Instagram demographics only. Defaults to this_month.
--cursor?  string in query With groupBy=keyword or a Search Console account: pagination.nextCursor of the previous page, sent with the same query.
--limit?  number in query Search Console accounts: rows per page. Defaults to 1,000.
--fromDate?  string in query First day of the window, YYYY-MM-DD, inclusive. Optional: without it, the source reads its default window, as v1 does (account insights: from 30 days before today through today, UTC, shorter where the platform caps the window).
--toDate?  string in query Last day of the window, YYYY-MM-DD, inclusive. Optional: without it, the source reads its default window, as v1 does (account insights: from 30 days before today through today, UTC, shorter where the platform caps the window). Each platfor…
Paged result  --all
```

## metrics:get-job-result

```text
GET /v2/jobs/{jobId}/result
getJobResult
Read the rows of a succeeded metric report job, page by page, as Meta returns them
zernio-cli/src/commands/operations.gen.ts:723
positional jobId
--limit?  number in query Rows per page, up to 500. Defaults to 500.
--cursor?  string in query The pagination.nextCursor of the previous page, unchanged.
Paged result  --all
```

## metrics:get-post

```text
GET /v2/metrics/posts
getPostMetrics
Read the stored metrics of posts by id, one post day by day, or a list of posts by account or profile
zernio-cli/src/commands/operations.gen.ts:724
--postId?  string in query Comma-separated post ids (Zernio or external), up to 100.
--platformPostId?  string in query Comma-separated ids the platform gave the posts (a TikTok video id, a tweet id), up to 100.
--accountId?  string in query Comma-separated account ids, up to 25.
--profileId?  string in query One profile id.
--metrics?  string in query Comma-separated metric names from the catalog. Defaults to every metric.
--groupBy?  string in query Comma-separated groupings from the catalog, at most 2.
--fromDate?  string in query First day of the window, YYYY-MM-DD, inclusive.
--toDate?  string in query Last day of the window, YYYY-MM-DD, inclusive.
--platform?  string in query Only with profileId.
--granularity?  string in query day reads one post.
--origin?  string in query Lists only. Defaults to all.
--sort?  string in query A sort from the catalog, such as published-desc or likes-desc.
--include?  string in query Comma-separated includes from the catalog.
--changedSince?  string in query now (no rows, the starting cursor) or the previous pagination.nextCursor: one row per post whose metrics changed since, oldest first, across every account the key reads. Narrow with profileId and platform. Changes are kept 7 days; cursors …
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## metrics:get-tracking

```text
GET /v2/metrics/tracking
getTrackingMetrics
Read one conversion destination's live platform conversions and match quality, and Zernio's stored record of what it se…
zernio-cli/src/commands/operations.gen.ts:725
--adAccountId?  string in query A Zernio ad account; send destinationId with it.
--accountId?  string in query A WhatsApp account: reads its Meta dataset. Takes no destinationId.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--destinationId?  string in query The pixel, conversion action or conversion rule of the ad account, as GET /v2/tracking/destinations lists it.
--fromDate  string in query First day of the range, YYYY-MM-DD, inclusive.
--toDate  string in query Last day of the range, YYYY-MM-DD, inclusive. At most 366 days after fromDate.
--granularity?  string in query Splits the live platform metrics by day or month; quality and deliveries are totals of the range.
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · creators:list-campaigns to email:update-signature](08-commands.md)

Next · [Commands · metrics:query-google-ads to queues:delete-queue](10-commands.md)
