# Commands · ads:delete-account-video to ads:update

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

## ads:delete-account-video

```text
DELETE /v2/ad-accounts/{adAccountId}/videos/{videoId}
deleteAdAccountVideo
Delete a video from a Meta ad account's video library
zernio-cli/src/commands/operations.gen.ts:86
positional adAccountId
positional videoId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-audience

```text
DELETE /v2/audiences/{audienceId}
deleteAudience
Delete an audience on its platform and in Zernio
zernio-cli/src/commands/operations.gen.ts:87
positional audienceId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-campaign

```text
DELETE /v2/campaigns/{campaignId}
deleteCampaign
Delete a campaign on the platform; its ads are cancelled in Zernio
zernio-cli/src/commands/operations.gen.ts:88
positional campaignId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-change

```text
DELETE /v2/ads/changes/{changeId}
deleteAdChange
Discard a staged ad write without sending it
zernio-cli/src/commands/operations.gen.ts:89
positional changeId
```

## ads:delete-creative

```text
DELETE /v2/creatives/{creativeId}
deleteCreative
Delete a Meta creative; Meta refuses while an ad still uses it
zernio-cli/src/commands/operations.gen.ts:90
positional creativeId
--accountId  string in query The Meta ads connection that reaches the creative.
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-keyword

```text
DELETE /v2/keywords/{keywordId}
deleteKeyword
Remove a keyword on the platform (archive on Amazon) and from Zernio
zernio-cli/src/commands/operations.gen.ts:91
positional keywordId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-lead-form

```text
DELETE /v2/lead-forms/{formId}
deleteLeadForm
Archive a lead form on Meta or LinkedIn, which is how both delete one; it stops collecting leads and stays readable
zernio-cli/src/commands/operations.gen.ts:92
positional formId
--accountId  string in query The Meta or LinkedIn connection the form belongs to.
--pageId?  string in query Meta: the Page that owns the form, when the connection reaches several. Defaults to the connection Page.
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-lead-form-test-lead

```text
DELETE /v2/lead-forms/{formId}/test-leads/{leadId}
deleteLeadFormTestLead
Delete one test lead of a Meta lead form. Meta deletes test leads only
zernio-cli/src/commands/operations.gen.ts:93
positional formId
positional leadId
--accountId  string in query The Meta connection (Facebook Page, Instagram or ads) the form belongs to.
```

## ads:delete-lead-form-test-leads

```text
DELETE /v2/lead-forms/{formId}/test-leads
deleteLeadFormTestLeads
Delete the current test lead of a Meta lead form, so another can be submitted
zernio-cli/src/commands/operations.gen.ts:94
positional formId
--accountId  string in query The Meta connection (Facebook Page, Instagram or ads) the form belongs to.
```

## ads:delete-result-metric

```text
DELETE /v2/campaign-results/metrics/{key}
deleteResultMetric
Delete a formula result metric of the team
zernio-cli/src/commands/operations.gen.ts:95
positional key
```

## ads:delete-set

```text
DELETE /v2/ad-sets/{adSetId}
deleteAdSet
Delete an ad set on the platform; its ads are cancelled in Zernio
zernio-cli/src/commands/operations.gen.ts:96
positional adSetId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:delete-targeting-preset

```text
DELETE /v2/targeting-presets/{presetId}
deleteTargetingPreset
Delete a targeting preset
zernio-cli/src/commands/operations.gen.ts:97
positional presetId
```

## ads:dismiss-account-alert

```text
POST /v2/ad-accounts/{adAccountId}/alerts/{alertId}/dismissals
dismissAdAccountAlert
Hide an alert for 30 days; it comes back if the same problem is still there then
zernio-cli/src/commands/operations.gen.ts:98
positional adAccountId
positional alertId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:generate-keyword-ideas

```text
POST /v2/ad-accounts/{adAccountId}/keyword-ideas
generateKeywordIdeas
Get keyword ideas from Google's Keyword Planner for seed keywords or a page, with their search volume and bids
zernio-cli/src/commands/operations.gen.ts:99
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--countries?  string-array in body
--languageConstantId?  string in body
--network?  string in body
--includeAdultKeywords?  boolean in body
--seedKeywords?  string-array in body
--seedUrl?  string in body
--pageSize?  number in body
--pageToken?  string in body
Raw body flag --body
```

## ads:get

```text
GET /v2/ads/{adId}
getAd
Read an ad as Zernio last synced it, with its creative and the rest of its stored fields on request
zernio-cli/src/commands/operations.gen.ts:100
positional adId
--include?  string in query Comma-separated: details (every other stored field: creative, targeting, budgets, schedule, tracking, sync state), post (the Zernio post the ad promotes). Metrics are GET /v2/metrics/ads.
```

## ads:get-account

```text
GET /v2/ad-accounts/{adAccountId}
getAdAccount
Read an ad account as Zernio last discovered it, with its stored balance, spend and spend cap
zernio-cli/src/commands/operations.gen.ts:101
positional adAccountId
```

## ads:get-account-dsa-defaults

```text
GET /v2/ad-accounts/{adAccountId}/dsa-defaults
getAdAccountDsaDefaults
Read the default EU DSA beneficiary and payor of a Meta ad account, live from Meta
zernio-cli/src/commands/operations.gen.ts:102
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:get-account-value-rule-set

```text
GET /v2/ad-accounts/{adAccountId}/value-rule-sets/{valueRuleSetId}
getAdAccountValueRuleSet
Read one value rule set of a Meta ad account, with every rule and criterion id, live from Meta
zernio-cli/src/commands/operations.gen.ts:103
positional adAccountId
positional valueRuleSetId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:get-account-video

```text
GET /v2/ad-accounts/{adAccountId}/videos/{videoId}
getAdAccountVideo
Read a Meta ad video's processing status live, with its thumbnail once ready
zernio-cli/src/commands/operations.gen.ts:104
positional adAccountId
positional videoId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:get-audience

```text
GET /v2/audiences/{audienceId}
getAudience
Read an audience Zernio created, with its live size and status on Meta, Google Ads or Snapchat
zernio-cli/src/commands/operations.gen.ts:105
positional audienceId
```

## ads:get-campaign

```text
GET /v2/campaigns/{campaignId}
getCampaign
Read a campaign as Zernio last synced it: status, objective, budget, schedule and bidding
zernio-cli/src/commands/operations.gen.ts:106
positional campaignId
```

## ads:get-catalog

```text
GET /v2/catalogs/{catalogId}
getCatalog
Read one Meta product catalog, live
zernio-cli/src/commands/operations.gen.ts:107
positional catalogId
--accountId  string in query The Meta or WhatsApp connection that reaches the catalog.
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
```

## ads:get-catalog-batch

```text
GET /v2/catalogs/{catalogId}/batches/{handle}
getCatalogBatch
Read the status of a Meta catalog batch upload, with its per item errors
zernio-cli/src/commands/operations.gen.ts:108
positional catalogId
positional handle
--accountId  string in query The Meta or WhatsApp connection that reaches the catalog.
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
```

## ads:get-catalog-product

```text
GET /v2/catalogs/{catalogId}/products/{productId}
getCatalogProduct
Read one product of a Meta catalog, live
zernio-cli/src/commands/operations.gen.ts:109
positional catalogId
positional productId
--accountId  string in query The Meta or WhatsApp connection that reaches the catalog.
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
```

## ads:get-change

```text
GET /v2/ads/changes/{changeId}
getAdChange
Get a staged ad write, with the request it sends when confirmed
zernio-cli/src/commands/operations.gen.ts:110
positional changeId
```

## ads:get-creative

```text
GET /v2/creatives/{creativeId}
getCreative
Read one Meta creative live, with its story and asset specs
zernio-cli/src/commands/operations.gen.ts:111
positional creativeId
--accountId  string in query The Meta ads connection that reaches the creative.
--fields?  string in query
--thumbnailWidth?  number in query
--thumbnailHeight?  number in query
```

## ads:get-lead-form

```text
GET /v2/lead-forms/{formId}
getLeadForm
Read one lead form live from Meta or LinkedIn, with its questions. New leads arrive as lead.received webhooks and at GE…
zernio-cli/src/commands/operations.gen.ts:112
positional formId
--accountId  string in query The Meta or LinkedIn connection the form belongs to.
--pageId?  string in query Meta: the Page whose forms to read, when the connection reaches several. Defaults to the connection Page.
--fields?  string in query Meta only: the Graph fields to read instead of the default set.
```

## ads:get-media

```text
GET /v2/ads/{adId}/media
getAdMedia
Read the images and videos a Meta ad shows, live from its creative
zernio-cli/src/commands/operations.gen.ts:113
positional adId
--accountId?  string in query The Meta ads connection that reaches the ad. Required for a Meta ad id that Zernio has not synced.
```

## ads:get-previews

```text
GET /v2/ads/{adId}/previews
getAdPreviews
Render how an ad looks in each placement, live from the platform
zernio-cli/src/commands/operations.gen.ts:114
positional adId
--accountId?  string in query The Meta ads connection that reaches the ad. Required for a Meta ad id that Zernio has not synced.
--formats?  string in query Comma-separated Meta ad_format values, up to 10. Defaults to DESKTOP_FEED_STANDARD. Other platforms answer their own placements.
--productItemIds?  string in query Comma-separated catalog product ids a catalog ad renders with, up to 50.
```

## ads:get-results-settings

```text
GET /v2/ads/results-settings
getResultsSettings
Read the team's campaign results settings: result events, profit and ad tagging
zernio-cli/src/commands/operations.gen.ts:115
```

## ads:get-set

```text
GET /v2/ad-sets/{adSetId}
getAdSet
Read an ad set as Zernio last synced it: status, budget, schedule, bidding, targeting, learning phase and attribution
zernio-cli/src/commands/operations.gen.ts:116
positional adSetId
```

## ads:get-smart-plus-review

```text
GET /v2/ads/{adId}/smart-plus-review
getAdSmartPlusReview
Read the review of one TikTok Smart+ ad and each of its materials, live
zernio-cli/src/commands/operations.gen.ts:117
positional adId
```

## ads:get-targeting-preset

```text
GET /v2/targeting-presets/{presetId}
getTargetingPreset
Read a targeting preset
zernio-cli/src/commands/operations.gen.ts:118
positional presetId
```

## ads:get-url-tags

```text
GET /v2/ads/{adId}/url-tags
getAdUrlTags
Read the URL parameters an ad adds to its landing page, live: Meta url_tags, the Google Ads tracking template, LinkedIn…
zernio-cli/src/commands/operations.gen.ts:119
positional adId
```

## ads:list-account

```text
GET /v2/ad-accounts/{adAccountId}/ads
listAdAccountAds
List the ads of an ad account, newest created first
zernio-cli/src/commands/operations.gen.ts:120
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId?  string in query Only the ads this profile sees in the ad account.
--platform?  string in query On Meta ad accounts: facebook or instagram.
--campaignId?  string in query The platform campaign id.
--adSetId?  string in query The platform ad set id.
--status?  string in query not_deleted keeps every ad except cancelled ones.
--origin?  string in query zernio: created through Zernio. external: found in the platform ad manager. Defaults to all.
--platformAdId?  string in query Comma-separated platform ad ids, up to 100.
--pageId?  string in query The Facebook page the creative runs as.
--effectiveObjectStoryId?  string in query
--effectiveInstagramMediaId?  string in query
--fromDate?  string in query Start of the metrics window. Without fromDate and toDate, the last 90 days; without toDate, up to today.
--toDate?  string in query End of the metrics window. Without fromDate, the 90 days ending here. The range is at most 366 days.
--include?  string in query Comma-separated: details (every stored field), post (the promoted post), metrics (spend and delivery over the window), total (the ads in the list in pagination.total, counted on the first page up to 10,000).
Paged result  --all
```

## ads:list-account-advertisable-apps

```text
GET /v2/ad-accounts/{adAccountId}/advertisable-apps
listAdAccountAdvertisableApps
List the mobile apps a Meta ad account can advertise, read live from Meta
zernio-cli/src/commands/operations.gen.ts:121
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:list-account-alerts

```text
GET /v2/ad-accounts/{adAccountId}/alerts
listAdAccountAlerts
The problems Zernio sees on an ad account and its campaigns, ad sets and ads: rejected ads, delivery issues, payment, l…
zernio-cli/src/commands/operations.gen.ts:122
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--includeDismissed?  boolean in query Also list the alerts you dismissed in the last 30 days.
```

## ads:list-account-audiences

```text
GET /v2/ad-accounts/{adAccountId}/audiences
listAdAccountAudiences
List the audiences of an ad account, read live from Meta (in Meta's pages), Google Ads, TikTok, Pinterest, LinkedIn, X,…
zernio-cli/src/commands/operations.gen.ts:123
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--type?  string in query Only audiences of this type. On Meta it filters each of Meta's pages, so a page can come back short or empty with a next cursor: keep paging until nextCursor is null.
Paged result  --all
```

## ads:list-account-campaigns

```text
GET /v2/ad-accounts/{adAccountId}/campaigns
listAdAccountCampaigns
List the campaigns of an ad account with their metrics, ad sets and ads
zernio-cli/src/commands/operations.gen.ts:124
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--fromDate?  string in query Start of the metrics window. Without fromDate and toDate, the last 90 days; without toDate, up to today.
--toDate?  string in query End of the metrics window. Without fromDate, the 90 days ending here. The range is at most 366 days.
--sort?  string in query created sorts by when the campaign was created on the platform. spend sorts the campaigns that delivered over the window by their spend, up to rank 1,000: a cursor past that rank answers 400.
--include?  string in query Comma-separated: adSets, ads (implies adSets), creative (the whole creative of each ad), results (uploaded results and formulas), total (the campaigns in the list in pagination.total, counted on the first page up to 10,000).
--granularity?  string in query day adds a daily series to every node returned.
--compare?  string in query Adds previousMetrics for the window of the same length right before.
--model?  string in query The attribution model of include=results; ignored without it.
--platform?  string in query On Meta ad accounts: facebook or instagram.
--campaignId?  string in query Comma-separated platform campaign ids, up to 100.
--status?  string in query Only campaigns in this status.
--search?  string in query Matches the campaign name, or its platform id exactly.
--origin?  string in query zernio: only campaigns created through Zernio. Defaults to all.
--pageId?  string in query Only campaigns with an ad whose creative runs as this Facebook page.
--profileId?  string in query Only the campaigns this profile sees in the ad account.
--updatedSince?  string in query Only campaigns changed since then.
--hasDelivery?  boolean in query Only campaigns that spent or delivered over the window.
--minSpend?  number in query Only campaigns that spent at least this much over the window.
--includeMetrics?  boolean in query false lists the campaigns without metrics and reads no stored analytics; the call still counts against the ads listings limit, as in v1. It sorts by created only and takes no adSets, ads, creative or results include, granularity=day, compa…
Paged result  --all
```

## ads:list-account-catalogs

```text
GET /v2/accounts/{accountId}/catalogs
listAccountCatalogs
List the product catalogs of a connection's Meta business, live
zernio-cli/src/commands/operations.gen.ts:125
positional accountId
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
--adAccountId?  string in query The Meta ad account whose business owns the catalogs.
--businessId?  string in query
```

## ads:list-account-creatives

```text
GET /v2/ad-accounts/{adAccountId}/creatives
listAdAccountCreatives
List a Meta ad account's creative library, read live from Meta
zernio-cli/src/commands/operations.gen.ts:126
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--include?  string in query specs adds object_story_spec and asset_feed_spec, the largest part of a creative. Without it each creative carries its id, name, status, type, thumbnail, url tags and story id.
--fields?  string in query Graph fields to read instead of the default set; replaces include.
Paged result  --all
```

## ads:list-account-dsa-recommendations

```text
GET /v2/ad-accounts/{adAccountId}/dsa-recommendations
listAdAccountDsaRecommendations
List the beneficiary and payor names Meta suggests for EU DSA, read live from Meta
zernio-cli/src/commands/operations.gen.ts:127
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:list-account-high-demand-periods

```text
GET /v2/ad-accounts/{adAccountId}/high-demand-periods
listAdAccountHighDemandPeriods
List the high demand periods (budget schedules) of a Meta campaign or ad set, read live from Meta
zernio-cli/src/commands/operations.gen.ts:128
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--campaignId?  string in query The Meta campaign id. Send campaignId or adSetId, not both.
--adSetId?  string in query The Meta ad set id. Send campaignId or adSetId, not both.
Paged result  --all
```

## ads:list-account-images

```text
GET /v2/ad-accounts/{adAccountId}/images
listAdAccountImages
List a Meta ad account's image library (hash, url, size), read live from Meta
zernio-cli/src/commands/operations.gen.ts:129
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--fields?  string in query
Paged result  --all
```

## ads:list-account-instagram-identities

```text
GET /v2/ad-accounts/{adAccountId}/instagram-identities
listAdAccountInstagramIdentities
List the Instagram accounts and Pages a Meta ad account can run ads as, live from Meta, all in one answer
zernio-cli/src/commands/operations.gen.ts:130
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:list-account-instagram-posts

```text
GET /v2/accounts/{accountId}/instagram-posts
listAccountInstagramPosts
List the Instagram posts a Meta ads connection can promote, live from Meta
zernio-cli/src/commands/operations.gen.ts:131
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId?  string in query The Meta ad account (act_...) whose Instagram identities to read; required for a connection made through a business partner.
--igUserId?  string in query The Instagram account; defaults to the connection's Page account.
Paged result  --all
```

## ads:list-account-keywords

```text
GET /v2/ad-accounts/{adAccountId}/keywords
listAdAccountKeywords
List the keywords of a Google Ads or Amazon Ads ad account as Zernio last synced them, by ad set
zernio-cli/src/commands/operations.gen.ts:132
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--campaignId?  string in query Only the keywords of this platform campaign.
--adSetId?  string in query Only the keywords of this platform ad set (Google ad group, Amazon ad group).
--status?  string in query Only the keywords in this status.
--matchType?  string in query Only the keywords with this match type.
--negative?  boolean in query true for negative keywords only, false for positive ones only.
--search?  string in query Only keywords whose text contains this, case-insensitive. Needs adSetId.
Paged result  --all
```

## ads:list-account-lead-forms

```text
GET /v2/accounts/{accountId}/lead-forms
listAccountLeadForms
List the lead forms of a Meta Page or a LinkedIn ad account, read live from the platform
zernio-cli/src/commands/operations.gen.ts:133
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId?  string in query LinkedIn: the platform ad account that owns the forms. Required on LinkedIn.
--pageId?  string in query Meta: the Page whose forms to read, when the connection reaches several. Defaults to the connection Page.
Paged result  --all
```

## ads:list-account-saved-audiences

```text
GET /v2/ad-accounts/{adAccountId}/saved-audiences
listAdAccountSavedAudiences
List the saved audiences of a Meta ad account, read live in Meta's pages
zernio-cli/src/commands/operations.gen.ts:134
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## ads:list-account-smart-plus-materials

```text
GET /v2/ad-accounts/{adAccountId}/smart-plus-materials
listAdAccountSmartPlusMaterials
Read the performance of each material (Spark post, video, image) inside the Smart+ ads of a TikTok ad account
zernio-cli/src/commands/operations.gen.ts:135
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--fromDate  string in query
--toDate  string in query
--level?  string in query ad keys each row by Smart+ ad, adGroup by ad group; TikTok reports one of the two. Defaults to ad.
--smartPlusAdId?  string in query Comma-separated TikTok Smart+ ad ids, up to 100.
--adGroupId?  string in query Comma-separated TikTok ad group ids, up to 100.
Paged result  --all
```

## ads:list-account-smart-plus-reviews

```text
GET /v2/ad-accounts/{adAccountId}/smart-plus-reviews
listAdAccountSmartPlusReviews
Read the review status of each Smart+ ad of a TikTok ad account and its materials; reviews older than maxAgeSeconds are…
zernio-cli/src/commands/operations.gen.ts:136
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--includeDeleted?  boolean in query
--maxAgeSeconds?  number in query How old a stored review may be before TikTok is asked again. Defaults to 3600.
Paged result  --all
```

## ads:list-account-studies

```text
GET /v2/ad-accounts/{adAccountId}/studies
listAdAccountStudies
List a Meta ad account's A/B tests and lift studies, read live from Meta
zernio-cli/src/commands/operations.gen.ts:137
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--fields?  string in query Graph fields to read instead of the default (id, name, description, type, start, end, cancel, create and update times, cells with split percentages).
Paged result  --all
```

## ads:list-account-users

```text
GET /v2/ad-accounts/{adAccountId}/users
listAdAccountUsers
List the users of a business portfolio assigned to a Meta ad account, live
zernio-cli/src/commands/operations.gen.ts:138
positional adAccountId
--businessId  string in query The business portfolio the users belong to, as GET /v2/accounts/{accountId}/businesses returns its id.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:list-account-value-rule-sets

```text
GET /v2/ad-accounts/{adAccountId}/value-rule-sets
listAdAccountValueRuleSets
List a Meta ad account's value rule sets (bid adjustments by audience segment), read live from Meta
zernio-cli/src/commands/operations.gen.ts:139
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
Paged result  --all
```

## ads:list-account-videos

```text
GET /v2/ad-accounts/{adAccountId}/videos
listAdAccountVideos
List a Meta ad account's video library, read live from Meta
zernio-cli/src/commands/operations.gen.ts:140
positional adAccountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--fields?  string in query
Paged result  --all
```

## ads:list-accounts

```text
GET /v2/ad-accounts
listAdAccounts
List the ad accounts the team uses, with their Zernio ids
zernio-cli/src/commands/operations.gen.ts:141
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--connectionId?  string in query Only the ad accounts this ads connection reaches.
--profileId?  string in query Only the ad accounts the connections on this profile reach.
--platform?  string in query facebook and instagram both list Meta ad accounts.
--adAccountId?  string in query Comma-separated platform ad account ids, such as act_123, up to 100.
--include?  string in query Comma-separated: details (the platform listing stored at the last discovery), total (the ad accounts in the list, in pagination.total).
Paged result  --all
```

## ads:list-business-users

```text
GET /v2/accounts/{accountId}/businesses/{businessId}/users
listBusinessUsers
List the people and system users of a Meta business portfolio, live
zernio-cli/src/commands/operations.gen.ts:142
positional accountId
positional businessId
```

## ads:list-businesses

```text
GET /v2/accounts/{accountId}/businesses
listBusinesses
List the Meta business portfolios the user of an ads connection belongs to, live, in the pages Meta returns
zernio-cli/src/commands/operations.gen.ts:143
positional accountId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## ads:list-catalog-feeds

```text
GET /v2/catalogs/{catalogId}/feeds
listCatalogFeeds
List the product feeds of a Meta catalog, live
zernio-cli/src/commands/operations.gen.ts:144
positional catalogId
--accountId  string in query The Meta or WhatsApp connection that reaches the catalog.
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
```

## ads:list-catalog-product-sets

```text
GET /v2/catalogs/{catalogId}/product-sets
listCatalogProductSets
List the product sets of a Meta catalog, live
zernio-cli/src/commands/operations.gen.ts:145
positional catalogId
--accountId  string in query The Meta or WhatsApp connection that reaches the catalog.
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
```

## ads:list-catalog-products

```text
GET /v2/catalogs/{catalogId}/products
listCatalogProducts
List the products of a Meta catalog, live
zernio-cli/src/commands/operations.gen.ts:146
positional catalogId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId  string in query The Meta or WhatsApp connection that reaches the catalog.
--catalogAccountId?  string in query A second connection whose Meta login holds catalog_management, when accountId alone cannot read the catalog. catalog_management is pending Meta App Review, so your connections do not hold it yet.
--retailerId?  string in query Only the product with this retailer id (the shop's own SKU).
Paged result  --all
```

## ads:list-changes

```text
GET /v2/ads/changes
listAdChanges
List the staged ad writes of the team and how they ended, newest first
zernio-cli/src/commands/operations.gen.ts:147
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--adAccountId?  string in query Only the changes to this Zernio ad account.
--status?  string in query Only the changes in this status. Every status when absent.
--createdBy?  string in query Only the changes staged by this team member.
Paged result  --all
```

## ads:list-connection-accounts

```text
GET /v2/accounts/{accountId}/ad-accounts
listConnectionAdAccounts
Read live the ad accounts a connection reaches, to choose which ones to use
zernio-cli/src/commands/operations.gen.ts:148
positional accountId
--selectedOnly?  boolean in query Only the ad accounts in the selection of the connection.
--adAccountId?  string in query Only this platform ad account id, such as act_123.
--limit?  number in query At most this many ad accounts, up to 1000.
```

## ads:list-form-leads

```text
GET /v2/lead-forms/{formId}/leads
listFormLeads
List the leads of a Meta lead form, newest received first
zernio-cli/src/commands/operations.gen.ts:149
positional formId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId  string in query The Facebook page connection the form belongs to.
--since?  number in query Unix seconds: only leads created on the platform at or after this time. Without until, at most 366 days ago. A page examines at most 2,000 stored leads, so with this filter it can hold fewer than limit, or none: keep following nextCursor.
--until?  number in query Unix seconds, exclusive: only leads created on the platform before this time. At most 366 days after since; without since, the window starts 366 days before it. A page examines at most 2,000 stored leads, so with this filter it can hold fe…
--include?  string in query total: the stored leads of the list in pagination.total, counted on the first page up to 10,000. With q, status, campaignId, platform or until, it counts the matches among the newest 10,000 stored leads, and answers precision atLeast when …
Paged result  --all
```

## ads:list-leads

```text
GET /v2/leads
listLeads
List the leads of the team, newest received first
zernio-cli/src/commands/operations.gen.ts:150
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId?  string in query The connection the leads came through: a Facebook page, a Google Ads or a LinkedIn Ads account.
--accountIds?  string in query Comma-separated connection ids.
--formId?  string in query
--status?  string in query Comma-separated lead statuses. A page examines at most 2,000 stored leads, so with this filter it can hold fewer than limit, or none: keep following nextCursor.
--campaignId?  string in query A page examines at most 2,000 stored leads, so with this filter it can hold fewer than limit, or none: keep following nextCursor.
--platform?  string in query A page examines at most 2,000 stored leads, so with this filter it can hold fewer than limit, or none: keep following nextCursor.
--q?  string in query Matches the answers and the form name, case-insensitive. A page examines at most 2,000 stored leads, so with this filter it can hold fewer than limit, or none: keep following nextCursor.
--adAccountId?  string in query The LinkedIn ad account, required for a LinkedIn connection.
--since?  number in query Unix seconds: only leads created on the platform at or after this time. Without until, at most 366 days ago. A page examines at most 2,000 stored leads, so with this filter it can hold fewer than limit, or none: keep following nextCursor.
--until?  number in query Unix seconds, exclusive: only leads created on the platform before this time. At most 366 days after since; without since, the window starts 366 days before it. A page examines at most 2,000 stored leads, so with this filter it can hold fe…
--include?  string in query total: the stored leads of the list in pagination.total, counted on the first page up to 10,000. With q, status, campaignId, platform or until, it counts the matches among the newest 10,000 stored leads, and answers precision atLeast when …
Paged result  --all
```

## ads:list-page-users

```text
GET /v2/accounts/{accountId}/pages/{pageId}/users
listPageUsers
List the users of a business portfolio assigned to a Facebook Page it owns or has as a partner, live
zernio-cli/src/commands/operations.gen.ts:151
positional accountId
positional pageId
--businessId  string in query The business portfolio the users belong to, as GET /v2/accounts/{accountId}/businesses returns its id.
```

## ads:list-result-metrics

```text
GET /v2/campaign-results/metrics
listResultMetrics
List the team's result metrics: built in, uploaded and formulas
zernio-cli/src/commands/operations.gen.ts:152
```

## ads:list-targeting-presets

```text
GET /v2/targeting-presets
listTargetingPresets
List the targeting presets of a profile: named targeting saved in Zernio to reuse in ads
zernio-cli/src/commands/operations.gen.ts:153
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--profileId  string in query The profile whose presets to list.
--accountId?  string in query Only the presets saved for this connection.
Paged result  --all
```

## ads:put-result-metric

```text
PATCH /v2/campaign-results/metrics/{key}
putResultMetric
Create or replace a result metric: its label, kind, currency and optional formula over platform numbers and uploaded me…
zernio-cli/src/commands/operations.gen.ts:154
positional key
--label  string in body
--kind  string in body
--currency?  json in body
--formula?  json in body
Raw body flag --body
```

## ads:read-keyword-historical-metrics

```text
POST /v2/ad-accounts/{adAccountId}/keyword-historical-metrics
readKeywordHistoricalMetrics
Get Google's past search volume, competition and bids for up to 1,000 keywords
zernio-cli/src/commands/operations.gen.ts:155
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--countries?  string-array in body
--languageConstantId?  string in body
--network?  string in body
--includeAdultKeywords?  boolean in body
--keywords  string-array in body
--includeAverageCpc?  boolean in body
Raw body flag --body
```

## ads:remove-account-user

```text
DELETE /v2/ad-accounts/{adAccountId}/users/{userId}
removeAdAccountUser
Remove a business user from a Meta ad account
zernio-cli/src/commands/operations.gen.ts:156
positional adAccountId
positional userId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:remove-audience-users

```text
DELETE /v2/audiences/{audienceId}/users
removeAudienceUsers
Remove people from a customer list audience
zernio-cli/src/commands/operations.gen.ts:157
positional audienceId
--users  json in body
--consent?  json in body Consent for every user that carries none.
--dataSource?  string in body Who collected the contacts. Google accepts first_party only.
Raw body flag --body
```

## ads:remove-page-user

```text
DELETE /v2/accounts/{accountId}/pages/{pageId}/users/{userId}
removePageUser
Remove a user from a Facebook Page
zernio-cli/src/commands/operations.gen.ts:158
positional accountId
positional pageId
positional userId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
Job operation  --wait
```

## ads:replace-audience-companies

```text
POST /v2/audiences/{audienceId}/companies
replaceAudienceCompanies
Replace the companies of a LinkedIn company list audience with the list sent; LinkedIn then matches them, which takes u…
zernio-cli/src/commands/operations.gen.ts:159
positional audienceId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--companies  json in body
Raw body flag --body
Job operation  --wait
```

## ads:restage-change

```text
POST /v2/ads/changes/{changeId}/restage
restageAdChange
Stage a failed or expired ad write again as a new change, checked and read again for the caller
zernio-cli/src/commands/operations.gen.ts:160
positional changeId
```

## ads:review-check

```text
POST /v2/ads/{adId}/review-checks
createAdReviewCheck
Read an ad's review verdict from the platform now (Meta, Google Ads, TikTok); the stored reviewStatus on the ad is what…
zernio-cli/src/commands/operations.gen.ts:161
positional adId
```

## ads:search-account-targeting

```text
GET /v2/ad-accounts/{adAccountId}/targeting/search
searchAdAccountTargeting
Search the targeting options of an ad account platform (locations, interests, job titles...), live
zernio-cli/src/commands/operations.gen.ts:162
positional adAccountId
--q  string in query What to search for. interestSuggestion takes interest names, comma-separated or as a JSON array.
--dimension  string in query What kind of targeting to search. A dimension the ad account platform cannot search answers 400.
--geoType?  string in query dimension=geo: the location type, city by default; all searches every type.
--countryCode?  string in query
--locale?  string in query
--limit?  number in query
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
```

## ads:search-library

```text
GET /v2/ad-library
searchAdLibrary
Search the public ad archives: Meta's Ad Library with Zernio's own access, LinkedIn's on a connected account
zernio-cli/src/commands/operations.gen.ts:163
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--accountId?  string in query
--platform?  string in query
--q?  string in query
--pageIds?  string in query
--advertiser?  string in query
--countries?  string in query
--adType?  string in query
--status?  string in query
--platforms?  string in query
--mediaType?  string in query
--languages?  string in query
--since?  string in query
--until?  string in query
--searchType?  string in query
--fields?  string in query
--includeMedia?  boolean in query
Paged result  --all
```

## ads:sync

```text
POST /v2/ads/syncs
createAdsSync
Sync the ads of the ad accounts on a profile
zernio-cli/src/commands/operations.gen.ts:164
--idempotency-key?  string in header
--profileId  string in body
Raw body flag --body
Job operation  --wait
```

## ads:update

```text
PATCH /v2/ads/{adId}
updateAd
Change an ad: its status (active or paused), name, budget, targeting or creative, and the Google responsive search ad, …
zernio-cli/src/commands/operations.gen.ts:165
positional adId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--headlines?  json in body
--descriptions?  json in body
--finalUrls?  string-array in body
--path1?  string in body
--path2?  string in body
--assetGroup?  json in body
--demandGen?  json in body
--status?  string in body
--budget?  json in body
--targeting?  json in body
--name?  string in body
--creative?  json in body
--rawTargeting?  string in body
Raw body flag --body
Job operation  --wait
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · account-groups:create to ads:delete](01-commands.md)

Next · [Commands · ads:update-audience to blogs:get-article](03-commands.md)
