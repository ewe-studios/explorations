# Commands · account-groups:create to ads:delete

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

## account-groups:create

```text
POST /v2/accounts/groups
createAccountGroup
Create an account group
zernio-cli/src/commands/operations.gen.ts:6
--idempotency-key?  string in header
--name  string in body
--accountIds  string-array in body
Raw body flag --body
```

## account-groups:delete

```text
DELETE /v2/accounts/groups/{groupId}
deleteAccountGroup
Delete an account group
zernio-cli/src/commands/operations.gen.ts:7
positional groupId
```

## account-groups:get

```text
GET /v2/accounts/groups/{groupId}
getAccountGroup
Get an account group
zernio-cli/src/commands/operations.gen.ts:8
positional groupId
```

## account-groups:list

```text
GET /v2/accounts/groups
listAccountGroups
List account groups
zernio-cli/src/commands/operations.gen.ts:9
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## account-groups:update

```text
PATCH /v2/accounts/groups/{groupId}
updateAccountGroup
Rename an account group or replace its accounts
zernio-cli/src/commands/operations.gen.ts:10
positional groupId
--name?  string in body
--accountIds?  string-array in body
Raw body flag --body
```

## accounts:block-user

```text
POST /v2/accounts/{accountId}/blocked-users
blockAccountUser
Block a person on a Facebook Page
zernio-cli/src/commands/operations.gen.ts:11
positional accountId
--psid?  string in body The person as the Page sees them in Messenger (page-scoped id).
--userId?  string in body The person as a Facebook user id.
Raw body flag --body
```

## accounts:create-business-partner

```text
POST /v2/accounts/{accountId}/business-partners
createBusinessPartner
Share the Facebook Page of an account with a partner business. A Page already shared with it keeps its tasks: to change…
zernio-cli/src/commands/operations.gen.ts:12
positional accountId
--businessId  string in body The partner's Meta business portfolio id.
--tasks?  string-array in body What the partner may do with the Page. ADVERTISE lets it run ads for the Page from its own ad accounts.
Raw body flag --body
```

## accounts:create-destination

```text
POST /v2/accounts/{accountId}/destinations
createAccountDestination
Create a destination on the platform: a Pinterest board, a YouTube playlist, or a Google Business listing for an accoun…
zernio-cli/src/commands/operations.gen.ts:13
positional accountId
--idempotency-key?  string in header
--kind?  string in body
--name?  string in body
--description?  string in body
--privacy?  string in body
--title?  string in body
--languageCode?  string in body
--primaryCategory?  string in body
--additionalCategories?  string-array in body
--storefrontAddress?  json in body
--serviceArea?  json in body
--phone?  string in body
--websiteUri?  string in body
--regularHours?  json in body
Raw body flag --body
```

## accounts:create-destination-validation

```text
POST /v2/accounts/{accountId}/destinations/validations
createAccountDestinationValidation
Check a Google Business listing with Google without creating it
zernio-cli/src/commands/operations.gen.ts:14
positional accountId
--kind  string in body
--title  string in body
--languageCode  string in body
--primaryCategory  string in body
--additionalCategories?  string-array in body
--storefrontAddress?  json in body
--serviceArea?  json in body
--phone?  string in body
--websiteUri?  string in body
--description?  string in body
--regularHours?  json in body
Raw body flag --body
```

## accounts:create-health-check

```text
POST /v2/accounts/{accountId}/health-checks
createAccountHealthCheck
Check the health of a connected account live at its platform
zernio-cli/src/commands/operations.gen.ts:15
positional accountId
```

## accounts:create-profile-move

```text
POST /v2/accounts/{accountId}/profile-moves
createAccountProfileMove
Move an account, with its ads, external posts, contacts and conversations, to another profile
zernio-cli/src/commands/operations.gen.ts:16
positional accountId
--idempotency-key?  string in header
--profileId  string in body The profile to move the account to.
Raw body flag --body
Job operation  --wait
```

## accounts:create-webhook-subscription-repair

```text
POST /v2/accounts/{accountId}/webhook-subscription/repairs
createWebhookSubscriptionRepair
Subscribe a Facebook Page or an Instagram account to Meta events again, with every field Zernio needs
zernio-cli/src/commands/operations.gen.ts:17
positional accountId
```

## accounts:delete

```text
DELETE /v2/accounts/{accountId}
deleteAccount
Disconnect an account
zernio-cli/src/commands/operations.gen.ts:18
positional accountId
--purge?  boolean in query Delete the account and all its data now, including the chat history of a WhatsApp Business app number, instead of keeping it through the grace window. Also reaches an account already disconnected. Only true or false is accepted.
--idempotency-key?  string in header
Job operation  --wait
```

## accounts:delete-business-partner

```text
DELETE /v2/accounts/{accountId}/business-partners/{businessId}
deleteBusinessPartner
Stop sharing the Facebook Page of an account with a partner business
zernio-cli/src/commands/operations.gen.ts:19
positional accountId
positional businessId
```

## accounts:get

```text
GET /v2/accounts/{accountId}
getAccount
Get an account
zernio-cli/src/commands/operations.gen.ts:20
positional accountId
--include?  string in query
```

## accounts:get-admin-consent-url

```text
GET /v2/accounts/{accountId}/admin-consent-url
getAccountAdminConsentUrl
Get the link a Microsoft tenant admin opens to consent to Zernio's Microsoft app for the organization of this account
zernio-cli/src/commands/operations.gen.ts:21
positional accountId
--redirectUrl?  string in query Where the admin lands after the consent, with adminConsent and tenant added to it.
```

## accounts:get-capabilities

```text
GET /v2/accounts/{accountId}/capabilities
getAccountCapabilities
What a connected account can do: post types and limits, inbox features, messaging profile, analytics and ads, from its …
zernio-cli/src/commands/operations.gen.ts:22
positional accountId
```

## accounts:get-hashtag

```text
GET /v2/accounts/{accountId}/hashtags/{hashtag}
getHashtag
An Instagram hashtag's top and recent posts, read live from Meta. Each new hashtag counts toward Meta's 30 per account …
zernio-cli/src/commands/operations.gen.ts:23
positional accountId
positional hashtag
--limit?  number in query Posts in each of topMedia and recentMedia, 1 to 50. Defaults to 24.
```

## accounts:get-health

```text
GET /v2/accounts/{accountId}/health
getAccountHealth
Get the stored health of a connected account
zernio-cli/src/commands/operations.gen.ts:24
positional accountId
```

## accounts:get-hub-spot-contact-properties

```text
GET /v2/accounts/{accountId}/contact-properties
getHubSpotContactProperties
List the contact properties of a HubSpot portal, with their allowed values, to choose the qualified leads property
zernio-cli/src/commands/operations.gen.ts:25
positional accountId
```

## accounts:get-mention

```text
GET /v2/accounts/{accountId}/mentions/{mentionId}
getAccountMention
One Instagram media or comment that mentions the account, by the id a mention webhook carries, read live
zernio-cli/src/commands/operations.gen.ts:26
positional accountId
positional mentionId
--kind  string in query media: a post whose caption mentions the account. comment: a comment that mentions it.
```

## accounts:get-messaging-profile

```text
GET /v2/accounts/{accountId}/messaging-profile
getMessagingProfile
Get the menu, Get Started button, greeting, ice breakers or bot commands of a Facebook, Instagram or Telegram account
zernio-cli/src/commands/operations.gen.ts:27
positional accountId
```

## accounts:get-page-info

```text
GET /v2/accounts/{accountId}/page-info
getPageInfo
Get the about text, description, website, phone, emails and opening hours of a Facebook Page
zernio-cli/src/commands/operations.gen.ts:28
positional accountId
```

## accounts:get-profile-lookup

```text
GET /v2/accounts/{accountId}/profile-lookups
getProfileLookup
Look up a profile through a connected account, read live: an Instagram Business or Creator account by username, or a Li…
zernio-cli/src/commands/operations.gen.ts:29
positional accountId
--username?  string in query Instagram: the handle to look up, with or without the leading @.
--url?  string in query LinkedIn: the profile or company URL to turn into a mention (urn and mentionFormat).
--displayName?  string in query LinkedIn, a person only: the name to show in the mention instead of the one LinkedIn gives.
--limit?  number in query Newest media to include, 1 to 25. Defaults to 12.
```

## accounts:get-publishing-limits

```text
GET /v2/accounts/{accountId}/publishing-limits
getPublishingLimits
What an Instagram or TikTok account can publish right now, read live from the platform
zernio-cli/src/commands/operations.gen.ts:30
positional accountId
--mediaType?  string in query TikTok only: the privacy levels and limits for a video (default) or a photo post.
```

## accounts:get-relationship

```text
GET /v2/accounts/{accountId}/relationships/{userId}
getAccountRelationship
Whether an Instagram user follows the account, read from Meta (only for people who have messaged it)
zernio-cli/src/commands/operations.gen.ts:31
positional accountId
positional userId
--refresh?  boolean in query Ask Meta again instead of answering from the cache, which keeps a known answer 10 minutes and an unknown one 2 minutes. For a check right after asking someone to follow.
```

## accounts:get-settings

```text
GET /v2/accounts/{accountId}/settings
getAccountSettings
Get the stored settings of a Stripe, Paddle, Whop, Chargebee, Salesforce, HubSpot, LeadConnector, Slack, Discord, Blues…
zernio-cli/src/commands/operations.gen.ts:32
positional accountId
```

## accounts:get-sound

```text
GET /v2/accounts/{accountId}/sounds/{soundId}
getSound
One Instagram audio asset, read live, to check a stored audio id before a Reel publishes or refresh its preview link
zernio-cli/src/commands/operations.gen.ts:33
positional accountId
positional soundId
```

## accounts:get-webhook-subscription

```text
GET /v2/accounts/{accountId}/webhook-subscription
getWebhookSubscription
Check that Meta sends the events of a Facebook Page or an Instagram account to Zernio
zernio-cli/src/commands/operations.gen.ts:34
positional accountId
```

## accounts:get-youtube-video-captions

```text
GET /v2/accounts/{accountId}/youtube-videos/{videoId}/captions
getYouTubeVideoCaptions
Read the transcript of a video of the YouTube channel, as cues or SRT, from the stored copy unless refreshed
zernio-cli/src/commands/operations.gen.ts:35
positional accountId
positional videoId
--language?  string in query A BCP 47 language such as en or es; the best track otherwise.
--format?  string in query
--refresh?  boolean in query Read YouTube again instead of the stored copy (spends 200 quota units).
```

## accounts:list

```text
GET /v2/accounts
listAccounts
List accounts
zernio-cli/src/commands/operations.gen.ts:36
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
--platform?  string in query
--status?  string in query Only with profileId.
--includeOverLimit?  boolean in query Also list the accounts of profiles beyond the plan profile limit.
--include?  string in query
Paged result  --all
```

## accounts:list-albums

```text
GET /v2/accounts/{accountId}/albums
listAccountAlbums
A Facebook Page's photo albums, read live from Meta
zernio-cli/src/commands/operations.gen.ts:37
positional accountId
--limit?  number in query Albums per page, 1 to 100. Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## accounts:list-blocked-users

```text
GET /v2/accounts/{accountId}/blocked-users
listAccountBlockedUsers
The people a Facebook Page blocked, read live from Meta
zernio-cli/src/commands/operations.gen.ts:38
positional accountId
--limit?  number in query People per page, 1 to 100. Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## accounts:list-business-partners

```text
GET /v2/accounts/{accountId}/business-partners
listBusinessPartners
List the partner businesses the Facebook Page of an account is shared with, and the business that owns it, live
zernio-cli/src/commands/operations.gen.ts:39
positional accountId
```

## accounts:list-destinations

```text
GET /v2/accounts/{accountId}/destinations
listAccountDestinations
List where a connected account can publish: Facebook Pages, Google Business locations, Pinterest boards, LinkedIn organ…
zernio-cli/src/commands/operations.gen.ts:40
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--search?  string in query Google Business: locations whose title matches.
--refresh?  boolean in query Facebook and LinkedIn answer the list stored at connect time; true reads it again from the platform and stores it, at most once a minute.
Paged result  --all
```

## accounts:list-health

```text
GET /v2/account-health
listAccountHealth
List the stored health of the connected accounts
zernio-cli/src/commands/operations.gen.ts:41
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query
--platform?  string in query
--status?  string in query Only with profileId. A page keeps the accounts of its slice of the list that have this status, so it can hold fewer than limit: keep following nextCursor.
--include?  string in query summary adds the status counts of the scope on the first page, counted over at most 1000 accounts.
Paged result  --all
```

## accounts:list-mentions

```text
GET /v2/accounts/{accountId}/mentions
listAccountMentions
The posts others made about an account (tagged in, or posted on the Page), read live from the platform
zernio-cli/src/commands/operations.gen.ts:42
positional accountId
--limit?  number in query Mentions per page, 1 to 100 (Instagram and Facebook tagged at most 50). Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--type?  string in query tagged (default): posts that tag the account. visitor: posts others published on a Facebook Page.
Paged result  --all
```

## accounts:list-post-collaborators

```text
GET /v2/accounts/{accountId}/posts/{postId}/collaborators
listPostCollaborators
The collaborators invited to an Instagram post and whether each accepted, read live from Meta
zernio-cli/src/commands/operations.gen.ts:43
positional accountId
positional postId
```

## accounts:list-post-reactions

```text
GET /v2/accounts/{accountId}/posts/{postId}/reactions
listPostReactions
The reactions of a Facebook or LinkedIn post, read live from the platform
zernio-cli/src/commands/operations.gen.ts:44
positional accountId
positional postId
--limit?  number in query LinkedIn only: reactions per page, 1 to 100. Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## accounts:list-posts

```text
GET /v2/accounts/{accountId}/posts
listAccountPosts
List the newest posts of an account, read live from the platform
zernio-cli/src/commands/operations.gen.ts:45
positional accountId
--limit?  number in query Posts per page, 1 to 100. Defaults to 25.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## accounts:list-slack-workspace-members

```text
GET /v2/accounts/{accountId}/members
listSlackWorkspaceMembers
List the people of a Slack workspace the connected app can message, read live from Slack
zernio-cli/src/commands/operations.gen.ts:46
positional accountId
--search?  string in query Part of a name or username.
--limit?  number in query
```

## accounts:list-sounds

```text
GET /v2/accounts/{accountId}/sounds
listSounds
Search the Instagram audio catalog, or list what is trending on Instagram or TikTok, read live
zernio-cli/src/commands/operations.gen.ts:47
positional accountId
--type?  string in query music (default) or original_sound. TikTok has music only (its commercial music library).
--q?  string in query Instagram only: search the catalog. Without it, the trending list for the type.
--countryCode?  string in query TikTok only: the country of the trending chart.
```

## accounts:list-stories

```text
GET /v2/accounts/{accountId}/stories
listAccountStories
List the current Instagram stories or live broadcasts of an account, read live from Instagram
zernio-cli/src/commands/operations.gen.ts:48
positional accountId
--type?  string in query story (default) or live: the broadcasts live right now, for accounts connected with Facebook Login.
--includeExpired?  boolean in query type=story only: add the stories Zernio kept after Instagram dropped them, with their last metrics.
--limit?  number in query With includeExpired: how many kept stories to add, 1 to 500. Defaults to 100.
```

## accounts:search-places

```text
GET /v2/accounts/{accountId}/places
searchPlaces
Search the places a TikTok post can be tagged with, read live from TikTok
zernio-cli/src/commands/operations.gen.ts:49
positional accountId
--query  string in query The place name to search, as the user types it.
```

## accounts:unblock-user

```text
DELETE /v2/accounts/{accountId}/blocked-users
unblockAccountUser
Unblock a person on a Facebook Page
zernio-cli/src/commands/operations.gen.ts:50
positional accountId
--psid?  string in body The person as the Page sees them in Messenger (page-scoped id).
--userId?  string in body The person as a Facebook user id.
Raw body flag --body
```

## accounts:update

```text
PATCH /v2/accounts/{accountId}
updateAccount
Update an account
zernio-cli/src/commands/operations.gen.ts:51
positional accountId
--username?  string in body
--displayName?  string in body
--xCapabilities?  json in body X accounts only.
--metaAdsSyncEnabled?  boolean in body Facebook accounts only: whether Zernio syncs the ads of the ad accounts the connection reaches.
Raw body flag --body
```

## accounts:update-ad-identity

```text
PATCH /v2/accounts/{accountId}/ad-identity
updateAdIdentity
Set the name and image of the custom identity of a TikTok Ads connection. Each call creates a new one on TikTok. New ad…
zernio-cli/src/commands/operations.gen.ts:52
positional accountId
--displayName  string in body
--imageUrl  string in body A public URL of the image, which TikTok downloads.
Raw body flag --body
```

## accounts:update-default-destination

```text
PATCH /v2/accounts/{accountId}/destinations/default
updateDefaultAccountDestination
Choose where posts of a connected account go when they name no destination: a Facebook Page, a Google Business location…
zernio-cli/src/commands/operations.gen.ts:53
positional accountId
--id  string in body A destination id from the list. On LinkedIn, personal posts as the member. Facebook, Google Business, LinkedIn and Discord accounts take the new destination as their identity (name, picture, platform id); Pinterest keeps it as the fallback…
--googleAccountId?  string in body Google Business, required: the googleAccountId the list gave the location.
Raw body flag --body
```

## accounts:update-messaging-profile

```text
PATCH /v2/accounts/{accountId}/messaging-profile
updateMessagingProfile
Set or delete parts of the messaging profile of a Facebook, Instagram or Telegram account
zernio-cli/src/commands/operations.gen.ts:54
positional accountId
--menu?  json in body Facebook and Instagram: the persistent menu, one entry per locale. null deletes it.
--getStarted?  json in body Facebook: the Get Started button. Meta requires it while a menu is set. null deletes it.
--greeting?  json in body Facebook: the greeting shown before the first message. null deletes it.
--iceBreakers?  json in body Facebook and Instagram: up to 4 questions per locale. Instagram takes one entry, locale 'default'. null deletes them.
--commands?  json in body Telegram: the bot commands. null deletes them.
Raw body flag --body
```

## accounts:update-page-info

```text
PATCH /v2/accounts/{accountId}/page-info
updatePageInfo
Change the about text, description, website, phone, emails or opening hours of a Facebook Page
zernio-cli/src/commands/operations.gen.ts:55
positional accountId
--about?  string in body
--description?  string in body
--website?  string in body
--phone?  string in body
--emails?  string-array in body
--hours?  json in body
Raw body flag --body
```

## accounts:update-settings

```text
PATCH /v2/accounts/{accountId}/settings
updateAccountSettings
Change the stored settings of a Stripe, Paddle, Whop, Chargebee, Salesforce, HubSpot, LeadConnector, Slack, Discord, Bl…
zernio-cli/src/commands/operations.gen.ts:56
positional accountId
--platform?  string in body
--forwardSales?  boolean in body
--syncContacts?  boolean in body
--logMessages?  boolean in body
--createAs?  string in body
--logDeliveryStatus?  boolean in body
--useOpportunitiesInResults?  boolean in body
--reportOpportunitiesToAds?  boolean in body
--contactDefaults?  json in body
--reportDeals?  boolean in body
--useDealsAsResults?  boolean in body
--qualifiedLeads?  json in body
--relayConversions?  boolean in body
--writeBackAttribution?  boolean in body
--reportToAds?  boolean in body
--syncAdLeads?  boolean in body
--mirrorConversations?  boolean in body
--defaultUsername?  string in body
--defaultIconUrl?  string in body
--applyToWorkspace?  boolean in body
--webhookUsername?  string in body
--webhookAvatarUrl?  string in body
--defaultLangs?  json in body
--forwardOrders?  boolean in body
Raw body flag --body
```

## address-book:list-groups

```text
GET /v2/address-book/groups
listAddressBookGroups
List up to 100 groups of a connected account's address book: Google labels, Outlook folders and categories
zernio-cli/src/commands/operations.gen.ts:57
--accountId  string in query
```

## address-book:search-people

```text
GET /v2/address-book/people
searchAddressBookPeople
Search people for an address autocomplete, live in a connected Google or Microsoft account
zernio-cli/src/commands/operations.gen.ts:58
--accountId  string in query
--q  string in query
--limit?  number in query
```

## ads:add-audience-users

```text
POST /v2/audiences/{audienceId}/users
addAudienceUsers
Upload people to a customer list audience, which the platform then matches
zernio-cli/src/commands/operations.gen.ts:59
positional audienceId
--users  json in body
--consent?  json in body Consent for every user that carries none.
--dataSource?  string in body Who collected the contacts. Google accepts first_party only.
Raw body flag --body
```

## ads:assign-account-user

```text
PATCH /v2/ad-accounts/{adAccountId}/users/{userId}
assignAdAccountUser
Give a business user these tasks on a Meta ad account, replacing the tasks it had
zernio-cli/src/commands/operations.gen.ts:60
positional adAccountId
positional userId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--tasks  string-array in body
Raw body flag --body
Job operation  --wait
```

## ads:assign-page-user

```text
PATCH /v2/accounts/{accountId}/pages/{pageId}/users/{userId}
assignPageUser
Give a user of a business portfolio these tasks on a Facebook Page, replacing the tasks it had. Meta assigns nobody whe…
zernio-cli/src/commands/operations.gen.ts:61
positional accountId
positional pageId
positional userId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--businessId  string in body The business portfolio the users belong to, as GET /v2/accounts/{accountId}/businesses returns its id.
--tasks  string-array in body
Raw body flag --body
Job operation  --wait
```

## ads:browse-account-targeting

```text
GET /v2/ad-accounts/{adAccountId}/targeting/browse
browseAdAccountTargeting
Browse a Meta ad account's targeting categories (interests, behaviors, demographics) as a tree, live
zernio-cli/src/commands/operations.gen.ts:62
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--type?  string in query Only nodes of this type, such as interests or behaviors.
--parentNodeId?  string in query Only the children of this node.
--selectable?  boolean in query true keeps only nodes that can go in a targeting spec.
```

## ads:confirm-change

```text
POST /v2/ads/changes/{changeId}/confirm
confirmAdChange
Send a staged ad write as the confirming caller, who needs the access the write needs
zernio-cli/src/commands/operations.gen.ts:63
positional changeId
Job operation  --wait
```

## ads:copy

```text
POST /v2/ads/{adId}/copies
createAdCopy
Duplicate an ad, paused
zernio-cli/src/commands/operations.gen.ts:64
positional adId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--adSetId?  string in body
--reuseSourceCreative?  boolean in body
--renameStrategy?  string in body
--renamePrefix?  string in body
--renameSuffix?  string in body
--syncAfter?  boolean in body
Raw body flag --body
Job operation  --wait
```

## ads:create-account

```text
POST /v2/ad-accounts/{adAccountId}/ads
createAdAccountAd
Create an ad in an ad account, with its campaign and ad set unless it joins existing ones
zernio-cli/src/commands/operations.gen.ts:65
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--countries?  string-array in body
--countryGroups?  string-array in body
--cities?  json in body
--regions?  json in body
--zips?  json in body
--metros?  json in body
--customLocations?  json in body
--places?  json in body
--neighborhoods?  json in body
--excludedLocations?  json in body
--behaviors?  json in body
--workPositions?  json in body
--workEmployers?  json in body
--workIndustries?  json in body
--incomeTier?  string in body
--languages?  string-array in body
--userOs?  string-array in body
--userDevice?  string-array in body
--savedTargetingId?  string in body
--targeting?  json in body
--rawTargeting?  json in body
--audienceInclude?  string-array in body
--audienceExclude?  string-array in body
--gender?  string in body
--metaSavedAudienceId?  string in body
--name?  string in body
--campaignName?  string in body
--adSetName?  string in body
--adName?  string in body
--tracking?  json in body
--goal?  string in body
--optimizationGoal?  string in body
--billingEvent?  string in body
--smartTargeting?  json in body
--budgetAmount?  number in body
--budgetType?  string in body
--budgetLevel?  string in body
--currency?  string in body
--headline?  string in body
--longHeadline?  string in body
--body?  string in body
--description?  string in body
--bodies?  string-array in body
--headlines?  string-array in body
--descriptions?  string-array in body
--callToAction?  string in body
--linkUrl?  string in body
--callToActionLink?  string in body
--imageUrl?  json in body
--images?  json in body
--video?  json in body
--businessName?  string in body
--boardId?  string in body
--organizationId?  string in body
--placements?  json in body
--specialAdCategories?  string-array in body
--specialAdCategoryCountry?  string-array in body
--regionalRegulatedCategories?  string-array in body
--regionalRegulationIdentities?  json in body
--creativeFeatures?  json in body
--catalogFormat?  string in body
--catalogIntroCards?  json in body
--promotion?  json in body
--multiAdvertiser?  string in body
--messageExtensions?  json in body
--aiDisclosure?  string in body
--websiteOnly?  boolean in body
--allowComments?  boolean in body
--retryOnServerError?  boolean in body
--buyingType?  string in body
--rfPredictionId?  string in body
--ageMin?  number in body
--ageMax?  number in body
--industries?  string-array in body
--companySizes?  string-array in body
--seniorities?  string-array in body
--jobFunctions?  string-array in body
--jobTitles?  string-array in body
--skills?  string-array in body
--interests?  json in body
--endDate?  string in body
--startDate?  string in body
--pageId?  string in body
--instagramAccountId?  string in body
--dynamicCreative?  json in body
--placementAssets?  json in body
--defaultLocale?  string in body
--translations?  json in body
--carouselCards?  json in body
--optimizeCardOrder?  boolean in body
--audienceId?  string in body
--devices?  string-array in body
--campaignType?  string in body
--locationTargetingType?  string in body
--assetGroup?  json in body
--merchantCenter?  json in body
--demandGen?  json in body
--keywords?  json in body
--negativeKeywords?  json in body
--campaignNegativeKeywords?  json in body
--additionalHeadlines?  json in body
--additionalDescriptions?  json in body
--sitelinks?  json in body
--callouts?  string-array in body
--structuredSnippets?  json in body
--callAssets?  json in body
--advantageAudience?  json in body
--attributionSpec?  json in body
--adSetId?  string in body
--phoneNumber?  string in body
--existingCreativeId?  string in body
--existingCampaignId?  string in body
--status?  string in body
--campaignStatus?  string in body
--adSetStatus?  string in body
--adStatus?  string in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--portfolioBidStrategyId?  string in body
--targetImpressionShare?  json in body
--manualCpc?  json in body
--networkSettings?  json in body
--valueRuleSetId?  string in body
--valueRulesApplied?  boolean in body
--platformSpecificData?  json in body
--dsaBeneficiary?  string in body
--dsaPayor?  string in body
--brandIdentity?  json in body
--identityType?  string in body
--identityId?  string in body
--smartPlus?  boolean in body
--promotedObject?  json in body
--isSkadnetworkAttribution?  boolean in body
--campaignAttribution?  string in body
--leadGenFormId?  string in body
--creatives?  json in body
Raw body flag --raw-body
Job operation  --wait
```

## ads:create-account-audience

```text
POST /v2/ad-accounts/{adAccountId}/audiences
createAdAccountAudience
Create an audience on an ad account: a customer or company list, engagement, website visitors or a lookalike, as the pl…
zernio-cli/src/commands/operations.gen.ts:66
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--name?  string in body
--description?  string in body
--type?  string in body
--dataSource?  string in body
--companies?  json in body
--sourceType?  string in body
--trigger?  string in body
--lookbackDays?  json in body
--engagementSources?  string-array in body
--engagementSource?  string in body
--sourceId?  string in body
--event?  string in body
--retentionDays?  number in body
--rule?  string in body
--pixelId?  string in body
--urlContains?  string in body
--matchRules?  json in body
--sourceAudienceId?  string in body
--country?  string in body
--ratio?  number in body
--size?  string in body
--source?  string in body
--sourceIds?  string-array in body
--identityId?  string in body
--identityType?  string in body
--identityAuthorizedBcId?  string in body
--engagerType?  json in body
--engagementType?  string in body
--engagementDomains?  string-array in body
--campaignIds?  string-array in body
--adIds?  string-array in body
--pinIds?  string-array in body
Raw body flag --body
Job operation  --wait
```

## ads:create-account-boost

```text
POST /v2/ad-accounts/{adAccountId}/boosts
createAdAccountBoost
Boost an existing post as an ad in an ad account
zernio-cli/src/commands/operations.gen.ts:67
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--postId?  string in body
--platformPostId?  string in body
--name  string in body
--campaignName?  string in body
--adSetName?  string in body
--goal  string in body
--budgetAmount?  number in body
--budgetType?  string in body
--budget?  json in body
--lifetimeBudgetCap?  number in body
--adSetId?  string in body
--existingCampaignId?  string in body
--identityId?  string in body
--identityType?  string in body
--currency?  string in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--platformSpecificData?  json in body
--startDate?  string in body
--endDate?  string in body
--schedule?  json in body
--targeting?  json in body
--rawTargeting?  json in body
--metaSavedAudienceId?  string in body
--tracking?  json in body
--specialAdCategories?  string-array in body
--specialAdCategoryCountry?  string-array in body
--regionalRegulatedCategories?  string-array in body
--regionalRegulationIdentities?  json in body
--linkUrl?  string in body
--callToAction?  string in body
--creativeFeatures?  json in body
--instagramAccountId?  string in body
--destinationType?  string in body
--leadGenFormId?  string in body
--whatsappPhoneNumber?  string in body
--workflowId?  string in body
--sparkAuthCode?  string in body
--smartPlus?  boolean in body
--sparkPosts?  json in body
--promoCodes?  json in body
--promotedObject?  json in body
--dsaBeneficiary?  string in body
--dsaPayor?  string in body
--optimizationGoal?  string in body
--metaObjective?  string in body
--smartTargeting?  json in body
--budgetLevel?  string in body
--attributionSpec?  json in body
--bodies?  string-array in body
--rehostOnInstagramVideoRejection?  boolean in body
--retryOnServerError?  boolean in body
--thoughtLeaderPostUrn?  string in body
--partnershipPostUrl?  string in body
--status?  string in body
--campaignStatus?  string in body
--adSetStatus?  string in body
--adStatus?  string in body
Raw body flag --body
Job operation  --wait
```

## ads:create-account-campaign

```text
POST /v2/ad-accounts/{adAccountId}/campaigns
createAdAccountCampaign
Create an empty campaign in an ad account, for ad sets and ads to join later
zernio-cli/src/commands/operations.gen.ts:68
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--name  string in body
--goal  string in body
--promotedObject?  json in body
--isSkadnetworkAttribution?  boolean in body
--buyingType?  string in body
--specialAdCategories?  string-array in body
--budgetAmount?  number in body
--budgetType?  string in body
--startDate?  string in body
--endDate?  string in body
--locationTargetingType?  string in body
--countries?  string-array in body
--regions?  json in body
--metros?  json in body
--platformSpecificData?  json in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--portfolioBidStrategyId?  string in body
--targetImpressionShare?  json in body
--manualCpc?  json in body
--networkSettings?  json in body
--status?  string in body PAUSED (the default) or ACTIVE. Google, X and The Trade Desk always create the campaign paused, and LinkedIn as a draft, whatever this says.
Raw body flag --body
Job operation  --wait
```

## ads:create-account-creative

```text
POST /v2/ad-accounts/{adAccountId}/creatives
createAdAccountCreative
Create a creative in a Meta ad account's library without an ad, to reuse on ad creation
zernio-cli/src/commands/operations.gen.ts:69
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--headline  string in body
--body  string in body
--description?  string in body
--callToAction?  string in body
--linkUrl  string in body
--callToActionLink?  string in body
--imageUrl?  string in body
--imageHash?  string in body
--carouselCards?  json in body
--optimizeCardOrder?  boolean in body
--urlTags?  string in body
--creativeFeatures?  json in body
--promotion?  json in body
--multiAdvertiser?  string in body
--aiDisclosure?  string in body
--instagramAccountId?  string in body
Raw body flag --raw-body
Job operation  --wait
```

## ads:create-account-finance-refresh

```text
POST /v2/ad-accounts/{adAccountId}/finance-refreshes
createAdAccountFinanceRefresh
Read a Meta ad account's balance, spend, spend cap and funding source from Meta now, and store them
zernio-cli/src/commands/operations.gen.ts:70
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:create-account-high-demand-period

```text
POST /v2/ad-accounts/{adAccountId}/high-demand-periods
createAdAccountHighDemandPeriod
Schedule a high demand period (a temporary budget raise) on a Meta campaign or ad set
zernio-cli/src/commands/operations.gen.ts:71
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--campaignId?  string in body The Meta campaign id. Send campaignId or adSetId, not both.
--adSetId?  string in body The Meta ad set id. Send campaignId or adSetId, not both.
--budgetValue  number in body With ABSOLUTE, a budget in the ad account currency; with MULTIPLIER, a factor of the current budget (2 doubles it), not a currency amount.
--budgetValueType  string in body
--timeStart  number in body Start, in Unix seconds, on a 15-minute boundary.
--timeEnd  number in body End, in Unix seconds, on a 15-minute boundary, after timeStart.
--recurrenceType?  string in body
--currency?  string in body Optional. An ABSOLUTE budgetValue is always read in the ad account currency, taken from Meta; a currency that would convert it differently (one zero-decimal, the other not) is a 400.
Raw body flag --body
Job operation  --wait
```

## ads:create-account-image

```text
POST /v2/ad-accounts/{adAccountId}/images
createAdAccountImage
Upload an image to a Meta ad account's image library from base64
zernio-cli/src/commands/operations.gen.ts:72
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--imageBase64  string in body The image as raw base64 or a data URL (data:image/...;base64,). The whole request body may weigh up to 4,485,000 bytes (413 past it), about 3.36 MB of decoded image, although Meta accepts up to 30 MB: for a larger image, pass its public UR…
--filename?  string in body
Raw body flag --body
```

## ads:create-account-keywords

```text
POST /v2/ad-accounts/{adAccountId}/keywords
createAdAccountKeywords
Add up to 1,000 keywords, or negative keywords, to an ad set of a Google Ads or Amazon Ads ad account
zernio-cli/src/commands/operations.gen.ts:73
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--adSetId  string in body The platform ad set (Google ad group, Amazon ad group) the keywords go into.
--keywords  json in body Up to 1,000 keywords: a text (broad match) or { text, matchType }.
--negative?  boolean in body true adds them as negative keywords. Defaults to false.
Raw body flag --body
Job operation  --wait
```

## ads:create-account-lead-form

```text
POST /v2/accounts/{accountId}/lead-forms
createAccountLeadForm
Create a lead form on the Page of a Meta connection or on a LinkedIn ad account
zernio-cli/src/commands/operations.gen.ts:74
positional accountId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--platform?  string in body
--name?  string in body The form name. Meta refuses a name already used on the Page.
--privacyPolicyUrl?  string in body The privacy policy the form links to.
--pageId?  string in body
--questions?  json in body
--privacyPolicyLinkText?  string in body
--followUpActionUrl?  string in body
--locale?  string in body
--thankYouTitle?  string in body
--thankYouBody?  string in body
--thankYouButtonText?  string in body
--thankYouButtonType?  string in body
--thankYouWebsiteUrl?  string in body
--thankYouEnableMessenger?  boolean in body
--businessPhoneNumber?  string in body
--countryCode?  string in body
--isOptimizedForQuality?  boolean in body
--isPhoneSmsVerifyEnabled?  boolean in body
--shouldEnforceWorkEmail?  boolean in body
--blockDisplayForNonTargetedViewer?  boolean in body
--questionPageCustomHeadline?  string in body
--contextCard?  json in body
--customDisclaimer?  json in body
--adAccountId?  string in body The LinkedIn ad account (sponsored account id) that owns the form.
--headline?  string in body
--description?  string in body
--consents?  json in body
--state?  string in body
Raw body flag --body
Job operation  --wait
```

## ads:create-account-messaging

```text
POST /v2/ad-accounts/{adAccountId}/messaging-ads
createAdAccountMessagingAd
Create a click-to-message or click-to-call ad in a Meta ad account
zernio-cli/src/commands/operations.gen.ts:75
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--destinations  string-array in body
--optimizationGoal?  string in body
--phoneNumber?  string in body
--linkUrl?  string in body
--tracking?  json in body
--name  string in body
--campaignName?  string in body
--adSetName?  string in body
--creativeFeatures?  json in body
--headline?  string in body
--body?  string in body
--description?  string in body
--imageUrl?  string in body
--video?  json in body
--welcomeMessage?  json in body
--platformPostId?  string in body
--existingPostId?  string in body
--objectStoryId?  string in body
--carouselCards?  json in body
--optimizeCardOrder?  boolean in body
--aiDisclosure?  string in body
--whatsappPhoneNumber?  string in body
--pageId?  string in body
--creatives?  json in body
--placementAssets?  json in body
--retryOnServerError?  boolean in body
--workflowId?  string in body
--adSetId?  string in body
--budgetAmount?  number in body
--budgetType?  string in body
--currency?  string in body
--budgetLevel?  string in body
--startDate?  json in body
--endDate?  json in body
--existingCampaignId?  string in body
--countries?  string-array in body
--countryGroups?  string-array in body
--cities?  json in body
--regions?  json in body
--zips?  json in body
--metros?  json in body
--customLocations?  json in body
--places?  json in body
--neighborhoods?  json in body
--excludedLocations?  json in body
--behaviors?  json in body
--workPositions?  json in body
--workEmployers?  json in body
--workIndustries?  json in body
--incomeTier?  string in body
--languages?  string-array in body
--userOs?  string-array in body
--userDevice?  string-array in body
--savedTargetingId?  string in body
--targeting?  json in body
--rawTargeting?  json in body
--audienceInclude?  string-array in body
--audienceExclude?  string-array in body
--gender?  string in body
--metaSavedAudienceId?  string in body
--ageMin?  number in body
--ageMax?  number in body
--interests?  json in body
--audienceId?  string in body
--placements?  json in body
--advantageAudience?  json in body
--objective?  string in body
--specialAdCategories?  string-array in body
--specialAdCategoryCountry?  string-array in body
--status?  string in body
--campaignStatus?  string in body
--adSetStatus?  string in body
--adStatus?  string in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--dsaBeneficiary?  string in body
--dsaPayor?  string in body
--regionalRegulatedCategories?  string-array in body
--regionalRegulationIdentities?  json in body
Raw body flag --raw-body
Job operation  --wait
```

## ads:create-account-preview

```text
POST /v2/ad-accounts/{adAccountId}/previews
createAdAccountPreview
Render how a creative would look in each Meta placement before it is created, from a creative spec or an existing creat…
zernio-cli/src/commands/operations.gen.ts:76
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--formats?  string-array in body Meta ad_format values, up to 10. Defaults to DESKTOP_FEED_STANDARD.
--existingCreativeId?  string in body
--creativeSpec?  json in body Meta's creative spec; the connection's Page and Instagram account fill in when it names none.
--productItemIds?  string-array in body
Raw body flag --body
```

## ads:create-account-reach-estimate

```text
POST /v2/ad-accounts/{adAccountId}/reach-estimates
createAdAccountReachEstimate
Estimate the audience a targeting reaches on the ad account platform before launch, live
zernio-cli/src/commands/operations.gen.ts:77
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--spec?  json in body
--rawTargeting?  json in body Meta only: Meta's targeting object, layered under spec.
--optimizationGoal?  string in body Meta only: the optimization_goal the estimate assumes, such as REACH or LINK_CLICKS.
Raw body flag --body
```

## ads:create-account-video

```text
POST /v2/ad-accounts/{adAccountId}/videos
createAdAccountVideo
Upload a video to a Meta ad account from its URL
zernio-cli/src/commands/operations.gen.ts:78
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--videoUrl  string in body A public URL of the video, which Meta downloads. The video is taken by URL only: to send a file, upload it with POST /v2/media/uploads first and pass the url it answers.
--filename?  string in body
--name?  string in body
Raw body flag --body
Job operation  --wait
```

## ads:create-campaign-copy

```text
POST /v2/campaigns/{campaignId}/copies
createCampaignCopy
Duplicate a campaign, paused
zernio-cli/src/commands/operations.gen.ts:79
positional campaignId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--platform?  string in body
--deepCopy?  boolean in body
--startTime?  string in body
--endTime?  string in body
--renameStrategy?  string in body
--renamePrefix?  string in body
--renameSuffix?  string in body
--syncAfter?  boolean in body
Raw body flag --body
Job operation  --wait
```

## ads:create-campaign-status-change

```text
POST /v2/campaigns/status-changes
createCampaignStatusChange
Pause or activate several campaigns
zernio-cli/src/commands/operations.gen.ts:80
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--status  string in body
--campaigns  json in body
Raw body flag --body
Job operation  --wait
```

## ads:create-change-confirmations

```text
POST /v2/ads/changes/confirmations
createAdChangeConfirmations
Confirm up to 50 staged ad writes, a few ad accounts at a time, with one outcome per change
zernio-cli/src/commands/operations.gen.ts:81
--ids  string-array in body
Raw body flag --body
```

## ads:create-lead-form-test-lead

```text
POST /v2/lead-forms/{formId}/test-leads
createLeadFormTestLead
Submit a test lead to a Meta lead form. Meta keeps one test lead per form: delete it before submitting another
zernio-cli/src/commands/operations.gen.ts:82
positional formId
--idempotency-key?  string in header
--accountId  string in body The Meta connection (Facebook Page, Instagram or ads) the form belongs to.
--fieldData?  json in body The answers, keyed by the form's question keys. Omitted: Zernio fills every question of the form with sample answers.
Raw body flag --body
```

## ads:create-set-copy

```text
POST /v2/ad-sets/{adSetId}/copies
createAdSetCopy
Duplicate an ad set, paused
zernio-cli/src/commands/operations.gen.ts:83
positional adSetId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--idempotency-key?  string in header
--platform?  string in body
--campaignId?  string in body
--websiteOnly?  boolean in body
--deepCopy?  boolean in body
--startTime?  string in body
--endTime?  string in body
--renameStrategy?  string in body
--renamePrefix?  string in body
--renameSuffix?  string in body
--syncAfter?  boolean in body
Raw body flag --body
Job operation  --wait
```

## ads:create-targeting-preset

```text
POST /v2/targeting-presets
createTargetingPreset
Save targeting under a name, for a connection, to reuse in ads; nothing is created on the platform
zernio-cli/src/commands/operations.gen.ts:84
--accountId  string in body The ads connection the targeting is for.
--name  string in body
--description?  string in body
--spec  json in body
Raw body flag --body
```

## ads:delete

```text
DELETE /v2/ads/{adId}
deleteAd
Delete an ad on the platform when it was published there, and cancel it in Zernio
zernio-cli/src/commands/operations.gen.ts:85
positional adId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Locate the command that owns a request](00-overview.md)

Next · [Commands · ads:delete-account-video to ads:update](02-commands.md)
