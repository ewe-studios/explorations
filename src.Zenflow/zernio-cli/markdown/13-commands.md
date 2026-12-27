# Commands · whatsapp:get-library-template to x:unfollow-user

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

## whatsapp:get-library-template

```text
GET /v2/channels/whatsapp/{accountId}/template-library/{name}
getWhatsAppLibraryTemplate
Read one template of Meta's library by its exact name, to see its buttons and languages before importing it
zernio-cli/src/commands/operations.gen.ts:966
positional accountId
positional name
--language?  string in query The language variant to read. Defaults to the first one Meta lists.
```

## whatsapp:get-template

```text
GET /v2/channels/whatsapp/{accountId}/templates/{templateId}
getWhatsAppTemplate
Read one template language variant by its Meta id, live from Meta
zernio-cli/src/commands/operations.gen.ts:967
positional accountId
positional templateId
```

## whatsapp:link-catalog

```text
POST /v2/channels/whatsapp/{accountId}/catalogs
linkWhatsAppCatalog
Link a product catalog to the WhatsApp Business Account
zernio-cli/src/commands/operations.gen.ts:968
positional accountId
--catalogId  string in body
--catalogAccountId?  string in body A facebook, instagram or metaads account whose Meta login holds catalog_management. Its token is used instead of the WhatsApp number's, which does not carry that permission. catalog_management is pending Meta App Review, so your connection…
Raw body flag --body
```

## whatsapp:list-account-events

```text
GET /v2/channels/whatsapp/{accountId}/events
listWhatsAppAccountEvents
The health and status events of the number and its WhatsApp Business Account, newest first
zernio-cli/src/commands/operations.gen.ts:969
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## whatsapp:list-blocked-users

```text
GET /v2/channels/whatsapp/{accountId}/blocked-users
listWhatsAppBlockedUsers
List the users on the number's blocklist, read live from Meta
zernio-cli/src/commands/operations.gen.ts:970
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## whatsapp:list-catalogs

```text
GET /v2/channels/whatsapp/{accountId}/catalogs
listWhatsAppCatalogs
The product catalogs linked to the WhatsApp Business Account, read live from Meta
zernio-cli/src/commands/operations.gen.ts:971
positional accountId
--catalogAccountId?  string in query A facebook, instagram or metaads account whose Meta login holds catalog_management. Its token is used instead of the WhatsApp number's, which does not carry that permission. catalog_management is pending Meta App Review, so your connection…
```

## whatsapp:list-flow-assets

```text
GET /v2/channels/whatsapp/{accountId}/flows/{flowId}/json
listWhatsAppFlowAssets
The flow's files, its Flow JSON among them, with short-lived download links, read live from Meta
zernio-cli/src/commands/operations.gen.ts:972
positional accountId
positional flowId
```

## whatsapp:list-flow-responses

```text
GET /v2/channels/whatsapp/{accountId}/flow-responses
listWhatsAppFlowResponses
The flow submissions the account received, newest first or since a time. The message.received webhook carries each one …
zernio-cli/src/commands/operations.gen.ts:973
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--flowId?  string in query Only the responses to this flow, when it was sent with a Zernio flow token.
--fromDate?  string in query Only the responses received at or after this time. With sort=received-asc, the time of the last response you saw: dedupe by id.
--sort?  string in query received-desc (default): newest first. received-asc: oldest first, to read what arrived since fromDate.
Paged result  --all
```

## whatsapp:list-flow-versions

```text
GET /v2/channels/whatsapp/{accountId}/flows/{flowId}/versions
listWhatsAppFlowVersions
Every version in the flow's lineage, newest first, each with its live name and status
zernio-cli/src/commands/operations.gen.ts:974
positional accountId
positional flowId
```

## whatsapp:list-flows

```text
GET /v2/channels/whatsapp/{accountId}/flows
listWhatsAppFlows
List the flows of the account's WhatsApp Business Account with their version lineage, read live from Meta
zernio-cli/src/commands/operations.gen.ts:975
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## whatsapp:list-group-join-requests

```text
GET /v2/channels/whatsapp/{accountId}/groups/{groupId}/join-requests
listWhatsAppGroupJoinRequests
The pending requests to join a group that needs approval, read live from Meta
zernio-cli/src/commands/operations.gen.ts:976
positional accountId
positional groupId
```

## whatsapp:list-groups

```text
GET /v2/channels/whatsapp/{accountId}/groups
listWhatsAppGroups
List the active group chats of the number, read live from Meta
zernio-cli/src/commands/operations.gen.ts:977
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## whatsapp:list-sandbox-sessions

```text
GET /v2/channels/whatsapp/sandbox/sessions
listWhatsAppSandboxSessions
Your tester phones on the shared WhatsApp sandbox number that have not expired
zernio-cli/src/commands/operations.gen.ts:978
```

## whatsapp:list-templates

```text
GET /v2/channels/whatsapp/{accountId}/templates
listWhatsAppTemplates
List the message templates of the account's WhatsApp Business Account, one entry per language, read live from Meta
zernio-cli/src/commands/operations.gen.ts:979
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--name?  string in query Exact template name: every language variant of it.
--status?  string in query
--language?  string in query Meta language code, such as en_US.
Paged result  --all
```

## whatsapp:list-username-suggestions

```text
GET /v2/channels/whatsapp/{accountId}/business-profile/username-suggestions
listWhatsAppUsernameSuggestions
Usernames Meta suggests for the number, read live
zernio-cli/src/commands/operations.gen.ts:980
positional accountId
```

## whatsapp:register-number

```text
POST /v2/channels/whatsapp/{accountId}/registration
registerWhatsAppNumber
Register the account's number on the WhatsApp Cloud API again, with the number's own two-step PIN when Meta refused the…
zernio-cli/src/commands/operations.gen.ts:981
positional accountId
--pin?  string in body The 6-digit two-step verification PIN set on the number. Used for this call only, never stored. Without it the default PIN set at connect is used.
Raw body flag --body
```

## whatsapp:reject-group-join-requests

```text
DELETE /v2/channels/whatsapp/{accountId}/groups/{groupId}/join-requests
rejectWhatsAppGroupJoinRequests
Reject pending join requests
zernio-cli/src/commands/operations.gen.ts:982
positional accountId
positional groupId
--phoneNumbers  string-array in body
Raw body flag --body
```

## whatsapp:remove-group-participants

```text
DELETE /v2/channels/whatsapp/{accountId}/groups/{groupId}/participants
removeWhatsAppGroupParticipants
Remove up to 8 people from a group
zernio-cli/src/commands/operations.gen.ts:983
positional accountId
positional groupId
--phoneNumbers  string-array in body
Raw body flag --body
```

## whatsapp:request-verification-code

```text
POST /v2/channels/whatsapp/{accountId}/verification-code
requestWhatsAppVerificationCode
Ask Meta to send a new verification code to your own number when Meta asks to verify it again. One request per 10 minut…
zernio-cli/src/commands/operations.gen.ts:984
positional accountId
--method?  string in body How Meta sends the code.
--language?  string in body Meta locale of the message, like en_US.
Raw body flag --body
```

## whatsapp:start-caller-id-verification

```text
POST /v2/channels/whatsapp/{accountId}/calling/caller-id
startWhatsAppCallerIdVerification
Send a code to your own WhatsApp number so forwarded calls can show it as caller ID. Numbers bought from Zernio need no…
zernio-cli/src/commands/operations.gen.ts:985
positional accountId
--method?  string in body How the code is sent.
Raw body flag --body
```

## whatsapp:start-sandbox-session

```text
POST /v2/channels/whatsapp/sandbox/sessions
startWhatsAppSandboxSession
Send the activation message to a tester phone; the session turns active when the tester replies. One phone at a time
zernio-cli/src/commands/operations.gen.ts:986
--phone  string in body A WhatsApp phone number with its country code.
Raw body flag --body
```

## whatsapp:unblock-users

```text
DELETE /v2/channels/whatsapp/{accountId}/blocked-users
unblockWhatsAppUsers
Unblock users on the number
zernio-cli/src/commands/operations.gen.ts:987
positional accountId
--users  string-array in body Phone numbers or wa_ids. Meta takes up to 1,000 per request and blocks only users who messaged the number in the last 24 hours.
Raw body flag --body
```

## whatsapp:unlink-catalog

```text
DELETE /v2/channels/whatsapp/{accountId}/catalogs/{catalogId}
unlinkWhatsAppCatalog
Unlink a product catalog from the WhatsApp Business Account
zernio-cli/src/commands/operations.gen.ts:988
positional accountId
positional catalogId
--catalogAccountId?  string in query A facebook, instagram or metaads account whose Meta login holds catalog_management. Its token is used instead of the WhatsApp number's, which does not carry that permission. catalog_management is pending Meta App Review, so your connection…
```

## whatsapp:update-business-profile

```text
PATCH /v2/channels/whatsapp/{accountId}/business-profile
updateWhatsAppBusinessProfile
Change the business profile, picture, display name or username of the number. Coexistence numbers are read-only
zernio-cli/src/commands/operations.gen.ts:989
positional accountId
--about?  string in body Up to 139 characters. Meta cannot clear it.
--address?  string in body null clears it.
--description?  json in body Up to 512 characters. null clears it.
--email?  string in body null clears it.
--websites?  string-array in body Up to 2 URLs. [] clears them.
--vertical?  string in body Meta's business category key, such as RETAIL. null clears it.
--photoUrl?  string in body A public JPEG or PNG under 5 MB. It is downloaded and set as the profile picture.
--displayName?  string in body Requests a new display name. Meta reviews it; displayName.pendingName shows it until then.
--username?  string in body The business username. null removes it.
--usernameTransfer?  boolean in body With username: true takes it over from another number of the same business.
Raw body flag --body
```

## whatsapp:update-calling

```text
PATCH /v2/channels/whatsapp/{accountId}/calling
updateWhatsAppCalling
Change WhatsApp calling settings once calling is on. Null clears a field
zernio-cli/src/commands/operations.gen.ts:990
positional accountId
--forwardTo?  string in body
--sipAuthUsername?  json in body
--sipAuthPassword?  json in body
--recordingEnabled?  boolean in body
--transcriptionEnabled?  boolean in body
--callIconCountries?  json in body
--maxCallDurationSeconds?  json in body
--forwardCallerId?  string in body
Raw body flag --body
```

## whatsapp:update-commerce-settings

```text
PATCH /v2/channels/whatsapp/{accountId}/commerce-settings
updateWhatsAppCommerceSettings
Turn the number's cart or catalog visibility on or off
zernio-cli/src/commands/operations.gen.ts:991
positional accountId
--isCartEnabled?  boolean in body
--isCatalogVisible?  boolean in body
--catalogAccountId?  string in body A facebook, instagram or metaads account whose Meta login holds catalog_management. Its token is used instead of the WhatsApp number's, which does not carry that permission. catalog_management is pending Meta App Review, so your connection…
Raw body flag --body
```

## whatsapp:update-conversational-automation

```text
PATCH /v2/channels/whatsapp/{accountId}/conversational-automation
updateWhatsAppConversationalAutomation
Change the number's welcome message, ice breakers or commands. A list sent replaces the one on Meta
zernio-cli/src/commands/operations.gen.ts:992
positional accountId
--welcomeMessageEnabled?  boolean in body
--prompts?  string-array in body
--commands?  json in body
Raw body flag --body
```

## whatsapp:update-flow

```text
PATCH /v2/channels/whatsapp/{accountId}/flows/{flowId}
updateWhatsAppFlow
Change a draft's name, categories, endpoint or Flow JSON, then publish or deprecate it with status
zernio-cli/src/commands/operations.gen.ts:993
positional accountId
positional flowId
--name?  string in body
--categories?  string-array in body
--endpointUri?  string in body The https data_exchange endpoint the flow calls.
--flowJson?  json in body The Flow JSON of a draft, as a string or an object. Meta validates it and the answer lists its validationErrors.
--status?  string in body published publishes a valid draft. deprecated retires a published flow. Applied after the other changes.
Raw body flag --body
```

## whatsapp:update-flows-encryption-key

```text
PATCH /v2/channels/whatsapp/{accountId}/flows/encryption-key
updateWhatsAppFlowsEncryptionKey
Register the business public key flows with a data endpoint encrypt to, on the account's phone number
zernio-cli/src/commands/operations.gen.ts:994
positional accountId
--businessPublicKey  string in body An RSA public key in PEM format.
Raw body flag --body
```

## whatsapp:update-group

```text
PATCH /v2/channels/whatsapp/{accountId}/groups/{groupId}
updateWhatsAppGroup
Change a group's name, description or join approval
zernio-cli/src/commands/operations.gen.ts:995
positional accountId
positional groupId
--subject?  string in body The group name.
--description?  string in body
--joinApprovalMode?  string in body
Raw body flag --body
```

## whatsapp:update-template

```text
PATCH /v2/channels/whatsapp/{accountId}/templates/{templateId}
updateWhatsAppTemplate
Edit the components or delivery window of one template language variant; Meta reviews it again
zernio-cli/src/commands/operations.gen.ts:996
positional accountId
positional templateId
--components?  json in body The template's components in Meta's own shape (header, body, footer, buttons, limited_time_offer, carousel). A header or carousel card media URL is downloaded and uploaded to Meta for you.
--messageSendTtlSeconds?  number in body How long Meta keeps trying to deliver a message sent with this template, in seconds. The range depends on the category; -1 asks for the 30-day default on create.
Raw body flag --body
```

## whatsapp:verify-caller-id

```text
POST /v2/channels/whatsapp/{accountId}/calling/caller-id/verify
verifyWhatsAppCallerId
Confirm the caller ID code. Forwarded calls then show your number
zernio-cli/src/commands/operations.gen.ts:997
positional accountId
--code  string in body
Raw body flag --body
```

## whatsapp:verify-verification-code

```text
POST /v2/channels/whatsapp/{accountId}/verification-code/verify
verifyWhatsAppVerificationCode
Send Meta the code it sent to the number. Then register the number to finish
zernio-cli/src/commands/operations.gen.ts:998
positional accountId
--code  string in body The 6-digit code Meta sent. Separators like "749-456" are removed.
Raw body flag --body
```

## x:bookmark-tweet

```text
POST /v2/channels/x/{accountId}/bookmarks
bookmarkXTweet
Bookmark a tweet as the account
zernio-cli/src/commands/operations.gen.ts:999
positional accountId
--tweetId  string in body The numeric tweet id, or a tweet URL.
Raw body flag --body
```

## x:follow-user

```text
POST /v2/channels/x/{accountId}/follows
followXUser
Follow an X user as the account
zernio-cli/src/commands/operations.gen.ts:1000
positional accountId
--userId  string in body The numeric X user id to follow.
Raw body flag --body
```

## x:get-tweet

```text
GET /v2/channels/x/{accountId}/tweets/{tweetId}
getXTweet
One tweet with its author and public counts, read live from X. Not limited to the last 7 days
zernio-cli/src/commands/operations.gen.ts:1001
positional accountId
positional tweetId
```

## x:remove-bookmark

```text
DELETE /v2/channels/x/{accountId}/bookmarks/{tweetId}
removeXBookmark
Remove a tweet from the account's bookmarks
zernio-cli/src/commands/operations.gen.ts:1002
positional accountId
positional tweetId
```

## x:retweet-tweet

```text
POST /v2/channels/x/{accountId}/retweets
retweetXTweet
Retweet a tweet as the account
zernio-cli/src/commands/operations.gen.ts:1003
positional accountId
--tweetId  string in body The numeric tweet id, or a tweet URL.
Raw body flag --body
```

## x:search-tweets

```text
GET /v2/channels/x/{accountId}/search
searchXTweets
Tweets from the last 7 days that match an X search query, read live from X
zernio-cli/src/commands/operations.gen.ts:1004
positional accountId
--query  string in query An X search query, 512 characters at most. X operators work (from:, to:, is:reply, -is:retweet, lang:, "exact phrase").
--limit?  number in query Tweets per page, 10 to 100. Defaults to 10.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--sinceId?  string in query Only tweets newer than this tweet id.
--untilId?  string in query Only tweets older than this tweet id.
--startTime?  string in query Only tweets from this time (ISO 8601), within the last 7 days.
--endTime?  string in query Only tweets before this time (ISO 8601).
--sortOrder?  string in query
Paged result  --all
```

## x:undo-retweet

```text
DELETE /v2/channels/x/{accountId}/retweets/{tweetId}
undoXRetweet
Undo the account's retweet of a tweet
zernio-cli/src/commands/operations.gen.ts:1005
positional accountId
positional tweetId
```

## x:unfollow-user

```text
DELETE /v2/channels/x/{accountId}/follows/{userId}
unfollowXUser
Stop following an X user as the account
zernio-cli/src/commands/operations.gen.ts:1006
positional accountId
positional userId
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · tracking:get-tag-install to whatsapp:get-group](12-commands.md)

Next · [Compare older commands with current operations](20-legacy.md)
