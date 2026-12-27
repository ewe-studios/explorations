# Commands · tracking:get-tag-install to whatsapp:get-group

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

## tracking:get-tag-install

```text
GET /v2/tracking/tags/{tagId}/installs/{storeAccountId}
getTrackingTagInstall
Read whether a store or site fires a tag, live
zernio-cli/src/commands/operations.gen.ts:886
positional tagId
positional storeAccountId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:get-tag-stats

```text
GET /v2/tracking/tags/{tagId}/stats
getTrackingTagStats
Read the activity of a tracking tag live from the platform, in the rows the platform reports
zernio-cli/src/commands/operations.gen.ts:887
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--aggregation?  string in query Meta only: the dimension Meta breaks the pixel stats down by.
--startTime?  number in query Unix seconds.
--endTime?  number in query Unix seconds.
```

## tracking:install-tag

```text
POST /v2/tracking/tags/{tagId}/installs
installTrackingTag
Install a tag on a connected store or site, replacing the store's tag of the same platform; installing it again answers…
zernio-cli/src/commands/operations.gen.ts:888
positional tagId
--adAccountId  string in body The Zernio ad account the tag belongs to.
--connectionId?  string in body The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--storeAccountId  string in body The account id of a connected Shopify store or WordPress, Wix or Webflow site.
--sidebarId?  string in body WordPress only: the widget area to put the tag in.
--verifyHomepage?  boolean in body WordPress only: read the homepage after the install to confirm the script is served. Default true.
Raw body flag --body
```

## tracking:link-destination-campaigns

```text
POST /v2/tracking/destinations/{destinationId}/campaigns
linkTrackingDestinationCampaigns
Link LinkedIn campaigns to a conversion rule; the campaigns LinkedIn refuses are listed in failed
zernio-cli/src/commands/operations.gen.ts:889
positional destinationId
--adAccountId  string in query The LinkedIn ad account the conversion rule belongs to.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--campaignIds  string-array in body LinkedIn campaign ids, 1 to 100.
Raw body flag --body
Job operation  --wait
```

## tracking:list-conversion-actions

```text
GET /v2/tracking/conversion-actions
listTrackingConversionActions
List every conversion action of a Google Ads ad account, of every type, removed ones included with status REMOVED
zernio-cli/src/commands/operations.gen.ts:890
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--type?  string in query Lists only the actions of this Google type (WEBPAGE, UPLOAD_CLICKS, GOOGLE_ANALYTICS_4_PURCHASE...).
Paged result  --all
```

## tracking:list-conversion-audit-monitors

```text
GET /v2/tracking/audit-monitors
listConversionAuditMonitors
The domains you watch: each is rescanned daily, with an email when its tracking breaks
zernio-cli/src/commands/operations.gen.ts:891
```

## tracking:list-conversions

```text
GET /v2/tracking/conversions
listConversions
List the conversion events sent through an account in the last 30 days, newest first, one entry per send to each destin…
zernio-cli/src/commands/operations.gen.ts:892
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId  string in query An ads account (Meta, Google Ads and every other conversion destination) or a WhatsApp account.
Paged result  --all
```

## tracking:list-custom-conversions

```text
GET /v2/tracking/custom-conversions
listTrackingCustomConversions
List the custom conversions of a Meta ad account, archived ones included, in the pages Meta returns
zernio-cli/src/commands/operations.gen.ts:893
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId  string in query A Zernio Meta ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## tracking:list-custom-goals

```text
GET /v2/tracking/custom-goals
listTrackingCustomGoals
List the custom conversion goals of a Google Ads ad account, removed ones left out
zernio-cli/src/commands/operations.gen.ts:894
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## tracking:list-destination-campaigns

```text
GET /v2/tracking/destinations/{destinationId}/campaigns
listTrackingDestinationCampaigns
List the LinkedIn campaigns a conversion rule is linked to, read live from LinkedIn
zernio-cli/src/commands/operations.gen.ts:895
positional destinationId
--adAccountId  string in query The LinkedIn ad account the conversion rule belongs to.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:list-destinations

```text
GET /v2/tracking/destinations
listTrackingDestinations
List the destinations conversions can be sent to through one ad account, read live from the platform, or the Meta datas…
zernio-cli/src/commands/operations.gen.ts:896
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId?  string in query Lists this ad account's destinations only: Meta pixels, Google Ads conversion actions, LinkedIn conversion rules, or the Pinterest ad account itself.
--accountId?  string in query A WhatsApp account: lists its Meta dataset, or nothing when it has none.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## tracking:list-events

```text
GET /v2/tracking/events
listTrackingEvents
List the stored events of a profile, or of every profile the key reaches, newest first, with where each was delivered
zernio-cli/src/commands/operations.gen.ts:897
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query The profile the events belong to.
--from?  string in query
--to?  string in query
--eventName?  string in query
--source?  string in query
--platform?  string in query Only events sent to this ad platform.
--deliveryStatus?  string in query Only events whose latest send (to platform, when given) was accepted, or was not.
--fromAd?  boolean in query Only events with an ad click or a campaign (true), or only the others (false).
--campaignId?  string in query
Paged result  --all
```

## tracking:list-forwarding-rules

```text
GET /v2/tracking/forwarding-rules
listForwardingRules
List a profile's forwarding rules: which of its events go to which destination, renamed and revalued how
zernio-cli/src/commands/operations.gen.ts:898
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId  string in query The profile whose rules to list.
Paged result  --all
```

## tracking:list-goals

```text
GET /v2/tracking/goals
listTrackingGoals
List the account-level conversion goals of a Google Ads ad account, one per category and origin, with the conversion ac…
zernio-cli/src/commands/operations.gen.ts:899
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## tracking:list-links

```text
GET /v2/tracking/links
listTrackingLinks
List a profile's or a site's tracking links
zernio-cli/src/commands/operations.gen.ts:900
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query The profile whose links to list. Send this or siteId.
--siteId?  string in query The tracking site whose links to list. Send this or profileId.
Paged result  --all
```

## tracking:list-site-recent-hits

```text
GET /v2/tracking/sites/{siteId}/recent-hits
listTrackingSiteRecentHits
The site's latest collected hits, to confirm the tag sends events
zernio-cli/src/commands/operations.gen.ts:901
positional siteId
```

## tracking:list-sites

```text
GET /v2/tracking/sites
listTrackingSites
List a profile's tracked websites with their install checks
zernio-cli/src/commands/operations.gen.ts:902
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId  string in query The profile whose sites to list.
Paged result  --all
```

## tracking:list-tag-events

```text
GET /v2/tracking/tags/{tagId}/events
listTrackingTagEvents
List the conversion events of a TikTok, LinkedIn, X, Pinterest or OpenAI tag. Meta and Google Ads answer 422 and name t…
zernio-cli/src/commands/operations.gen.ts:903
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:list-tag-partners

```text
GET /v2/tracking/tags/{tagId}/partners
listTrackingTagPartners
List the partner businesses a Meta pixel is shared with, live
zernio-cli/src/commands/operations.gen.ts:904
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:list-tag-shared-accounts

```text
GET /v2/tracking/tags/{tagId}/shared-accounts
listTrackingTagSharedAccounts
List the ad accounts a Meta, TikTok or LinkedIn tag is shared with, live
zernio-cli/src/commands/operations.gen.ts:905
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:list-tag-users

```text
GET /v2/tracking/tags/{tagId}/users
listTrackingTagUsers
List the people and system users of a Meta pixel's business with access to it, live
zernio-cli/src/commands/operations.gen.ts:906
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:list-tags

```text
GET /v2/tracking/tags
listTrackingTags
List the tracking tags of one ad account, read live: Meta pixels in Meta's pages, TikTok pixels, the Google tag, Linked…
zernio-cli/src/commands/operations.gen.ts:907
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## tracking:remove-tag-install

```text
DELETE /v2/tracking/tags/{tagId}/installs/{storeAccountId}
removeTrackingTagInstall
Remove a tag from a store or site; a site firing another tag of the same platform is left alone (409), and removing a t…
zernio-cli/src/commands/operations.gen.ts:908
positional tagId
positional storeAccountId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:rotate-link-postback-token

```text
POST /v2/tracking/links/{linkId}/postback-token-rotations
rotateTrackingLinkPostbackToken
Give a link a new postback URL; the old one stops accepting postbacks
zernio-cli/src/commands/operations.gen.ts:909
positional linkId
--idempotency-key?  string in header
```

## tracking:rotate-site-key

```text
POST /v2/tracking/sites/{siteId}/key-rotations
rotateTrackingSiteKey
Give a site a new site key; the old one keeps collecting for a grace period while the new snippet rolls out
zernio-cli/src/commands/operations.gen.ts:910
positional siteId
--idempotency-key?  string in header
```

## tracking:share-tag

```text
POST /v2/tracking/tags/{tagId}/shared-accounts
shareTrackingTag
Share a Meta, TikTok or LinkedIn tag with another ad account of the team; sharing it again answers 204 too
zernio-cli/src/commands/operations.gen.ts:911
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--targetAdAccountId  string in body The Zernio ad account to share the tag with, on the same platform; it must be selected on the connection.
Raw body flag --body
```

## tracking:unlink-destination-campaigns

```text
DELETE /v2/tracking/destinations/{destinationId}/campaigns
unlinkTrackingDestinationCampaigns
Unlink LinkedIn campaigns from a conversion rule; the campaigns LinkedIn refuses are listed in failed
zernio-cli/src/commands/operations.gen.ts:912
positional destinationId
--adAccountId  string in query The LinkedIn ad account the conversion rule belongs to.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--campaignIds  string-array in body LinkedIn campaign ids, 1 to 100.
Raw body flag --body
Job operation  --wait
```

## tracking:unshare-tag

```text
DELETE /v2/tracking/tags/{tagId}/shared-accounts/{targetAdAccountId}
unshareTrackingTag
Stop sharing a Meta, TikTok or LinkedIn tag with an ad account of the team. LinkedIn refuses to remove the last ad acco…
zernio-cli/src/commands/operations.gen.ts:913
positional tagId
positional targetAdAccountId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## tracking:update-conversion-action

```text
PATCH /v2/tracking/conversion-actions/{actionId}
updateTrackingConversionAction
Change the name, settings or state of a Google Ads conversion action, answered as Google reads it after the change
zernio-cli/src/commands/operations.gen.ts:914
positional actionId
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--name?  string in body
--status?  string in body Brings back a removed action.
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

## tracking:update-custom-conversion

```text
PATCH /v2/tracking/custom-conversions/{customConversionId}
updateTrackingCustomConversion
Rename a custom conversion or change its default value, answered as Meta reads it after the change
zernio-cli/src/commands/operations.gen.ts:915
positional customConversionId
--adAccountId  string in query A Zernio Meta ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name?  string in body
--defaultConversionValue?  number in body
Raw body flag --body
```

## tracking:update-custom-goal

```text
PATCH /v2/tracking/custom-goals/{goalId}
updateTrackingCustomGoal
Rename a custom conversion goal or replace the conversion actions it counts
zernio-cli/src/commands/operations.gen.ts:916
positional goalId
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--name?  string in body
--conversionActionIds?  string-array in body
Raw body flag --body
Job operation  --wait
```

## tracking:update-destination

```text
PATCH /v2/tracking/destinations/{destinationId}
updateTrackingDestination
Change the name, state, attribution windows or value of a LinkedIn conversion rule
zernio-cli/src/commands/operations.gen.ts:917
positional destinationId
--adAccountId  string in query The LinkedIn ad account the conversion rule belongs to.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--name?  string in body
--enabled?  boolean in body
--attributionType?  string in body
--postClickAttributionWindowSize?  json in body
--viewThroughAttributionWindowSize?  json in body
--valueType?  string in body
--value?  json in body
Raw body flag --body
Job operation  --wait
```

## tracking:update-event

```text
PATCH /v2/tracking/events/{eventId}
updateTrackingEvent
Restate the value of a stored event, in Zernio and at the destinations that take adjustments
zernio-cli/src/commands/operations.gen.ts:918
positional eventId
--profileId  string in body The profile the events belong to.
--value  number in body
--currency?  string in body
Raw body flag --body
```

## tracking:update-forwarding-rule

```text
PATCH /v2/tracking/forwarding-rules/{ruleId}
updateForwardingRule
Change a rule's renames, value changes or value condition, or rotate its destination secret; fields left out are kept
zernio-cli/src/commands/operations.gen.ts:919
positional ruleId
--apiSecret?  string in body
--eventNameMap?  json in body
--valueOverride?  json in body
--valueCondition?  json in body
--eventValues?  json in body
Raw body flag --body
```

## tracking:update-goals

```text
PATCH /v2/tracking/goals
updateTrackingGoals
Turn bidding on or off for up to 100 account-level conversion goals of a Google Ads ad account at once, answered with e…
zernio-cli/src/commands/operations.gen.ts:920
--adAccountId  string in query A Zernio Google Ads ad account (GET /v2/ad-accounts). Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--goals  json in body The goals to change, by category and origin, each with its new biddable.
Raw body flag --body
Job operation  --wait
```

## tracking:update-link

```text
PATCH /v2/tracking/links/{linkId}
updateTrackingLink
Change a link's name, destinations, campaign hints or status; fields left out are kept, campaign null removes the hints
zernio-cli/src/commands/operations.gen.ts:921
positional linkId
--name?  string in body
--destinations?  json in body
--campaign?  json in body
--status?  string in body
Raw body flag --body
```

## tracking:update-site

```text
PATCH /v2/tracking/sites/{siteId}
updateTrackingSite
Change a site's domains, consent, custom events, pixels, proxy or custom hostname; fields left out are kept
zernio-cli/src/commands/operations.gen.ts:922
positional siteId
--name?  string in body
--domains?  string-array in body
--consentMode?  string in body
--destinationsMode?  string in body
--conversionValue?  string in body
--customHostname?  json in body
--proxyPath?  string in body
--customEvents?  json in body
--captureLeads?  boolean in body
--captureWidgets?  boolean in body
--googleTagIds?  json in body
--pixels?  json in body
--consentModeBridge?  boolean in body
Raw body flag --body
```

## tracking:update-tag

```text
PATCH /v2/tracking/tags/{tagId}
updateTrackingTag
Change a tracking tag's settings; a field the platform does not store answers 400
zernio-cli/src/commands/operations.gen.ts:923
positional tagId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name?  string in body
--enableAutomaticMatching?  boolean in body
--automaticMatchingFields?  string-array in body
--firstPartyCookieStatus?  string in body
--dataUseSetting?  string in body
--autoTagging?  boolean in body
--enableFirstPartyCookies?  boolean in body
Raw body flag --body
```

## tracking:update-tag-event

```text
PATCH /v2/tracking/tags/{tagId}/events/{eventId}
updateTrackingTagEvent
Change a conversion event of a tag; a field the platform does not store answers 400
zernio-cli/src/commands/operations.gen.ts:924
positional tagId
positional eventId
--adAccountId  string in query A Zernio ad account (GET /v2/ad-accounts) on Meta, Google Ads, TikTok, LinkedIn, X, Pinterest or OpenAI. Other platforms answer 422.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--name?  string in body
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
Raw body flag --body
```

## usage-and-billing:get-billing

```text
GET /v2/billing
getBilling
Get the billing snapshot of the account
zernio-cli/src/commands/operations.gen.ts:925
```

## usage-and-billing:get-call

```text
GET /v2/usage/calls
getCallUsage
Get the call usage of a time window
zernio-cli/src/commands/operations.gen.ts:926
--fromDate  string in query
--toDate  string in query Exclusive. At most 92 days after fromDate.
--number?  string in query
--profileId?  string in query
--channel?  string in query
--groupBy?  string in query
```

## usage-and-billing:get-message

```text
GET /v2/usage/messages
getMessageUsage
Get the SMS and MMS usage of a time window
zernio-cli/src/commands/operations.gen.ts:927
--fromDate  string in query
--toDate  string in query Exclusive. At most 92 days after fromDate.
--number?  string in query
--profileId?  string in query
--groupBy?  string in query
```

## usage-and-billing:get-usage

```text
GET /v2/usage
getUsage
Get the usage counters of the team
zernio-cli/src/commands/operations.gen.ts:928
```

## usage-and-billing:get-x-pricing

```text
GET /v2/billing/x-pricing
getXPricing
Get the price of each X API action, billed at cost
zernio-cli/src/commands/operations.gen.ts:929
```

## verify:create-verification

```text
POST /v2/verifications
createVerification
Send a one-time code by SMS or WhatsApp from one of your numbers
zernio-cli/src/commands/operations.gen.ts:930
--idempotency-key?  string in header
--channel  string in body
--to  string in body
--from?  string in body
--brandName?  string in body
--codeLength?  number in body
--ttlMinutes?  number in body
Raw body flag --body
```

## verify:create-verification-check

```text
POST /v2/verifications/{verificationId}/checks
createVerificationCheck
Check the code a user typed
zernio-cli/src/commands/operations.gen.ts:931
positional verificationId
--code  string in body
Raw body flag --body
```

## verify:get-verification

```text
GET /v2/verifications/{verificationId}
getVerification
Get the state of a verification
zernio-cli/src/commands/operations.gen.ts:932
positional verificationId
```

## webhooks:create

```text
POST /v2/webhooks
createWebhook
Create a webhook
zernio-cli/src/commands/operations.gen.ts:933
--idempotency-key?  string in header
--name  string in body
--url  string in body
--events  string-array in body
--isActive?  boolean in body
--customHeaders?  json in body
--disabledResourceGroups?  string-array in body
--profileIds?  string-array in body
--accountIds?  string-array in body
Raw body flag --body
```

## webhooks:delete

```text
DELETE /v2/webhooks/{webhookId}
deleteWebhook
Delete a webhook
zernio-cli/src/commands/operations.gen.ts:934
positional webhookId
```

## webhooks:get

```text
GET /v2/webhooks/{webhookId}
getWebhook
Get a webhook
zernio-cli/src/commands/operations.gen.ts:935
positional webhookId
```

## webhooks:list

```text
GET /v2/webhooks
listWebhooks
List webhooks
zernio-cli/src/commands/operations.gen.ts:936
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## webhooks:list-deliveries

```text
GET /v2/webhooks/{webhookId}/deliveries
listWebhookDeliveries
List a webhook's deliveries
zernio-cli/src/commands/operations.gen.ts:937
positional webhookId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--fromDate?  string in query Defaults to 24 hours before toDate.
--toDate?  string in query Exclusive. Defaults to now.
--status?  string in query
--event?  string in query
--eventId?  string in query
--include?  string in query
Paged result  --all
```

## webhooks:redelivery

```text
POST /v2/webhooks/{webhookId}/deliveries/{deliveryId}/redeliveries
createWebhookRedelivery
Send a delivery again
zernio-cli/src/commands/operations.gen.ts:938
positional webhookId
positional deliveryId
--idempotency-key?  string in header
```

## webhooks:test

```text
POST /v2/webhooks/{webhookId}/tests
createWebhookTest
Send a test event to a webhook
zernio-cli/src/commands/operations.gen.ts:939
positional webhookId
--event?  string in body
Raw body flag --body
```

## webhooks:update

```text
PATCH /v2/webhooks/{webhookId}
updateWebhook
Update a webhook
zernio-cli/src/commands/operations.gen.ts:940
positional webhookId
--name?  string in body
--url?  string in body
--events?  string-array in body
--isActive?  boolean in body
--customHeaders?  json in body
--disabledResourceGroups?  string-array in body
--profileIds?  string-array in body
--accountIds?  string-array in body
Raw body flag --body
```

## whatsapp:add-group-participants

```text
POST /v2/channels/whatsapp/{accountId}/groups/{groupId}/participants
addWhatsAppGroupParticipants
Add up to 8 people to a group
zernio-cli/src/commands/operations.gen.ts:941
positional accountId
positional groupId
--phoneNumbers  string-array in body
Raw body flag --body
```

## whatsapp:approve-group-join-requests

```text
POST /v2/channels/whatsapp/{accountId}/groups/{groupId}/join-requests
approveWhatsAppGroupJoinRequests
Approve pending join requests: the people join the group
zernio-cli/src/commands/operations.gen.ts:942
positional accountId
positional groupId
--phoneNumbers  string-array in body
Raw body flag --body
```

## whatsapp:block-users

```text
POST /v2/channels/whatsapp/{accountId}/blocked-users
blockWhatsAppUsers
Block users on the number. Meta blocks only users who messaged it in the last 24 hours
zernio-cli/src/commands/operations.gen.ts:943
positional accountId
--users  string-array in body Phone numbers or wa_ids. Meta takes up to 1,000 per request and blocks only users who messaged the number in the last 24 hours.
Raw body flag --body
```

## whatsapp:clear-conversational-automation

```text
DELETE /v2/channels/whatsapp/{accountId}/conversational-automation
clearWhatsAppConversationalAutomation
Turn the welcome message off and remove every ice breaker and command
zernio-cli/src/commands/operations.gen.ts:944
positional accountId
```

## whatsapp:create-flow

```text
POST /v2/channels/whatsapp/{accountId}/flows
createWhatsAppFlow
Create a draft flow, empty, cloned from another flow, or as the next version of one
zernio-cli/src/commands/operations.gen.ts:945
positional accountId
--idempotency-key?  string in header
--name  string in body
--categories  string-array in body
--cloneFlowId?  string in body Copy this flow's Flow JSON into the new one.
--asVersion?  boolean in body With cloneFlowId: true makes the new flow the next version of the same lineage; false or absent starts its own lineage.
--endpointUri?  string in body The https data_exchange endpoint the flow calls.
Raw body flag --body
```

## whatsapp:create-group

```text
POST /v2/channels/whatsapp/{accountId}/groups
createWhatsAppGroup
Create a group chat on the number. Meta allows groups on Official Business Accounts only
zernio-cli/src/commands/operations.gen.ts:946
positional accountId
--subject  string in body The group name.
--description?  string in body
--joinApprovalMode?  string in body Whether an admin approves each person who opens the invite link.
Raw body flag --body
```

## whatsapp:create-group-invite-link

```text
POST /v2/channels/whatsapp/{accountId}/groups/{groupId}/invite-links
createWhatsAppGroupInviteLink
Create a new invite link for a group. The previous link stops working
zernio-cli/src/commands/operations.gen.ts:947
positional accountId
positional groupId
```

## whatsapp:create-template

```text
POST /v2/channels/whatsapp/{accountId}/templates
createWhatsAppTemplate
Submit a message template to Meta for review, or import one from its template library
zernio-cli/src/commands/operations.gen.ts:948
positional accountId
--idempotency-key?  string in header
--name  string in body
--category  string in body
--language  string in body Meta language code, such as en_US or es.
--parameterFormat?  string in body positional ({{1}}) or named ({{customer_name}}). Named is used when omitted and an example carries named params.
--components?  json in body The template's components in Meta's own shape (header, body, footer, buttons, limited_time_offer, carousel). A header or carousel card media URL is downloaded and uploaded to Meta for you.
--libraryTemplateName?  string in body A template from Meta's template library, approved without review. Takes the place of components.
--libraryTemplateBodyInputs?  json in body
--libraryTemplateButtonInputs?  json in body
--messageSendTtlSeconds?  number in body How long Meta keeps trying to deliver a message sent with this template, in seconds. The range depends on the category; -1 asks for the 30-day default on create.
Raw body flag --body
```

## whatsapp:delete-flow

```text
DELETE /v2/channels/whatsapp/{accountId}/flows/{flowId}
deleteWhatsAppFlow
Delete a draft flow. Meta refuses to delete a published one: deprecate it instead
zernio-cli/src/commands/operations.gen.ts:949
positional accountId
positional flowId
```

## whatsapp:delete-group

```text
DELETE /v2/channels/whatsapp/{accountId}/groups/{groupId}
deleteWhatsAppGroup
Delete a group chat and remove every participant
zernio-cli/src/commands/operations.gen.ts:950
positional accountId
positional groupId
```

## whatsapp:delete-sandbox-session

```text
DELETE /v2/channels/whatsapp/sandbox/sessions/{sessionId}
deleteWhatsAppSandboxSession
Revoke a tester phone so another one can be activated
zernio-cli/src/commands/operations.gen.ts:951
positional sessionId
```

## whatsapp:delete-template

```text
DELETE /v2/channels/whatsapp/{accountId}/templates/{templateId}
deleteWhatsAppTemplate
Delete one template language variant. To remove every language, list with name and delete each id
zernio-cli/src/commands/operations.gen.ts:952
positional accountId
positional templateId
```

## whatsapp:disable-calling

```text
DELETE /v2/channels/whatsapp/{accountId}/calling
disableWhatsAppCalling
Turn WhatsApp calling off. The settings are kept for when it is turned on again
zernio-cli/src/commands/operations.gen.ts:953
positional accountId
```

## whatsapp:download-media

```text
GET /v2/channels/whatsapp/{accountId}/media/{mediaId}
downloadWhatsAppMedia
Download the bytes of a media file a contact sent the number. Meta keeps inbound media for a limited time
zernio-cli/src/commands/operations.gen.ts:954
positional accountId
positional mediaId
```

## whatsapp:enable-calling

```text
POST /v2/channels/whatsapp/{accountId}/calling
enableWhatsAppCalling
Turn WhatsApp calling on at Meta and set where answered calls go. Needs usage-based billing
zernio-cli/src/commands/operations.gen.ts:955
positional accountId
--forwardTo  string in body tel:+E164, sip: or wss://. Not this number itself.
--sipAuthUsername?  string in body
--sipAuthPassword?  string in body Digest password for a sip: forward. Stored encrypted, never answered.
--recordingEnabled?  boolean in body
--transcriptionEnabled?  boolean in body
--callIconCountries?  string-array in body
--maxCallDurationSeconds?  number in body
--forwardCallerId?  string in body
Raw body flag --body
```

## whatsapp:get-account

```text
GET /v2/channels/whatsapp/{accountId}
getWhatsAppAccount
The number's name, quality, messaging limit, throughput and health, and its WhatsApp Business Account's, read live from…
zernio-cli/src/commands/operations.gen.ts:956
positional accountId
```

## whatsapp:get-blocked-user

```text
GET /v2/channels/whatsapp/{accountId}/blocked-users/{user}
getWhatsAppBlockedUser
Whether a user is blocked, from the stored blocklist, with when it last matched Meta
zernio-cli/src/commands/operations.gen.ts:957
positional accountId
positional user
```

## whatsapp:get-business-profile

```text
GET /v2/channels/whatsapp/{accountId}/business-profile
getWhatsAppBusinessProfile
The number's business profile, and on request its display name and username, read live from Meta
zernio-cli/src/commands/operations.gen.ts:958
positional accountId
--include?  string in query displayName, username, or both: each adds one live call to Meta.
```

## whatsapp:get-calling

```text
GET /v2/channels/whatsapp/{accountId}/calling
getWhatsAppCalling
WhatsApp calling on the account: whether it is on, where answered calls go, and what the caller sees
zernio-cli/src/commands/operations.gen.ts:959
positional accountId
```

## whatsapp:get-commerce-settings

```text
GET /v2/channels/whatsapp/{accountId}/commerce-settings
getWhatsAppCommerceSettings
The number's cart and catalog visibility switches, read live from Meta
zernio-cli/src/commands/operations.gen.ts:960
positional accountId
--catalogAccountId?  string in query A facebook, instagram or metaads account whose Meta login holds catalog_management. Its token is used instead of the WhatsApp number's, which does not carry that permission. catalog_management is pending Meta App Review, so your connection…
```

## whatsapp:get-conversational-automation

```text
GET /v2/channels/whatsapp/{accountId}/conversational-automation
getWhatsAppConversationalAutomation
The number's welcome message, ice breakers and commands, read live from Meta
zernio-cli/src/commands/operations.gen.ts:961
positional accountId
```

## whatsapp:get-flow

```text
GET /v2/channels/whatsapp/{accountId}/flows/{flowId}
getWhatsAppFlow
Read one flow with its status, validation errors, preview link and version, live from Meta
zernio-cli/src/commands/operations.gen.ts:962
positional accountId
positional flowId
```

## whatsapp:get-flow-preview

```text
GET /v2/channels/whatsapp/{accountId}/flows/{flowId}/preview
getWhatsAppFlowPreview
The flow's web preview link, valid 30 days, read live from Meta
zernio-cli/src/commands/operations.gen.ts:963
positional accountId
positional flowId
--invalidate?  boolean in query true mints a new link and expires the current one.
```

## whatsapp:get-flows-encryption-key

```text
GET /v2/channels/whatsapp/{accountId}/flows/encryption-key
getWhatsAppFlowsEncryptionKey
Read the public key the account's phone number uses to encrypt flow data, live from Meta
zernio-cli/src/commands/operations.gen.ts:964
positional accountId
```

## whatsapp:get-group

```text
GET /v2/channels/whatsapp/{accountId}/groups/{groupId}
getWhatsAppGroup
Read a group chat with its participants, live from Meta
zernio-cli/src/commands/operations.gen.ts:965
positional accountId
positional groupId
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · queues:delete-queues to tracking:get-tag-diagnostics](11-commands.md)

Next · [Commands · whatsapp:get-library-template to x:unfollow-user](13-commands.md)
