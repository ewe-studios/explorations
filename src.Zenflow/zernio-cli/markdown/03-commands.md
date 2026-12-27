# Commands · ads:update-audience to blogs:get-article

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

## ads:update-audience

```text
PATCH /v2/audiences/{audienceId}
updateAudience
Rename an audience or change its description, on Meta and Google Ads; other platforms answer 501
zernio-cli/src/commands/operations.gen.ts:166
positional audienceId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--name?  string in body
--description?  string in body
Raw body flag --body
Job operation  --wait
```

## ads:update-campaign

```text
PATCH /v2/campaigns/{campaignId}
updateCampaign
Change a campaign: its status (active or paused), name, budget, bidding or Google Ads settings; fields left out are kep…
zernio-cli/src/commands/operations.gen.ts:167
positional campaignId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--allowSharedBudgetUpdate?  boolean in body
--budget?  json in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--portfolioBidStrategyId?  string in body
--targetImpressionShare?  json in body
--manualCpc?  json in body
--networkSettings?  json in body
--sharedBudgetId?  json in body
--trackingUrlTemplate?  string in body
--finalUrlSuffix?  string in body
--name?  string in body
--platformSpecificData?  json in body
--status?  string in body
Raw body flag --body
Job operation  --wait
```

## ads:update-change

```text
PATCH /v2/ads/changes/{changeId}
updateAdChange
Replace the body of a staged ad write, checked again as the write checks it
zernio-cli/src/commands/operations.gen.ts:168
positional changeId
--body  json in body The new body of the write, whole: it is validated by the write itself and its target is resolved again.
Raw body flag --raw-body
```

## ads:update-creative

```text
PATCH /v2/creatives/{creativeId}
updateCreative
Rename a Meta creative; Meta allows no other change, so new content means a new creative swapped onto the ad
zernio-cli/src/commands/operations.gen.ts:169
positional creativeId
--accountId  string in query The Meta ads connection that reaches the creative.
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--name  string in body
Raw body flag --body
Job operation  --wait
```

## ads:update-keyword

```text
PATCH /v2/keywords/{keywordId}
updateKeyword
Pause or activate a keyword, or set its maximum cost per click
zernio-cli/src/commands/operations.gen.ts:170
positional keywordId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--status?  string in body
--cpcBid?  number in body The maximum cost per click, in the ad account currency.
Raw body flag --body
Job operation  --wait
```

## ads:update-results-settings

```text
PATCH /v2/ads/results-settings
updateResultsSettings
Change the team's campaign results settings; fields left out are kept
zernio-cli/src/commands/operations.gen.ts:171
--resultEvents?  json in body Event names counted as results; null restores the default events.
--profit?  json in body
--tagNewAds?  boolean in body
Raw body flag --body
```

## ads:update-set

```text
PATCH /v2/ad-sets/{adSetId}
updateAdSet
Change an ad set: its status (active or paused), name, budget, bidding, targeting, placements, schedule or disclosure; …
zernio-cli/src/commands/operations.gen.ts:172
positional adSetId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--budget?  json in body
--status?  string in body
--name?  string in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--valueRuleSetId?  string in body
--valueRulesApplied?  boolean in body
--dsaBeneficiary?  string in body
--dsaPayor?  string in body
--regionalRegulatedCategories?  string-array in body
--regionalRegulationIdentities?  json in body
--platformSpecificData?  json in body
--smartTargeting?  json in body
--placements?  json in body
--targeting?  json in body
--startDate?  string in body
--endDate?  string in body
--rawTargeting?  json in body
Raw body flag --body
Job operation  --wait
```

## ads:update-targeting-preset

```text
PATCH /v2/targeting-presets/{presetId}
updateTargetingPreset
Rename a targeting preset, or change its description or targeting
zernio-cli/src/commands/operations.gen.ts:173
positional presetId
--name?  string in body
--description?  string in body
--spec?  json in body
Raw body flag --body
```

## ads:update-url-tags

```text
PATCH /v2/ads/{adId}/url-tags
updateAdUrlTags
Change the URL parameters an ad adds to its landing page; on Meta this rebuilds the creative, whose fields are then req…
zernio-cli/src/commands/operations.gen.ts:174
positional adId
--stage?  string in query true stores the write as a staged change instead of sending it. A write with a body can send stage: true in the body instead.
--urlTags?  json in body
--creative?  json in body
--trackingUrlTemplate?  string in body
--finalUrlSuffix?  string in body
--dynamicValueParameters?  json in body
--customValueParameters?  json in body
Raw body flag --body
Job operation  --wait
```

## ads:validate-account

```text
POST /v2/ad-accounts/{adAccountId}/ads/validations
validateAdAccountAd
Check an ad with the platform without creating anything: Meta, TikTok, OpenAI, and Google Performance Max or Demand Gen
zernio-cli/src/commands/operations.gen.ts:175
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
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
```

## ads:validate-account-boost

```text
POST /v2/ad-accounts/{adAccountId}/boosts/validations
validateAdAccountBoost
Check a boost with Meta without creating anything
zernio-cli/src/commands/operations.gen.ts:176
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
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
```

## ads:validate-account-campaign

```text
POST /v2/ad-accounts/{adAccountId}/campaigns/validations
validateAdAccountCampaign
Check a campaign without creating it: Meta checks it on the network, OpenAI and AppLovin only get Zernio checks
zernio-cli/src/commands/operations.gen.ts:177
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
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
```

## ads:validate-account-creative

```text
POST /v2/ad-accounts/{adAccountId}/creatives/validations
validateAdAccountCreative
Check a creative with Meta without creating it or uploading its images
zernio-cli/src/commands/operations.gen.ts:178
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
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
```

## ads:validate-account-messaging

```text
POST /v2/ad-accounts/{adAccountId}/messaging-ads/validations
validateAdAccountMessagingAd
Check a click-to-message or click-to-call ad with Meta without creating anything
zernio-cli/src/commands/operations.gen.ts:179
positional adAccountId
--connectionId?  string in query The ads connection to act through, only needed when several connections on the key's profiles reach the ad account (the 409 ambiguous_account lists them in accepted).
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
```

## ads:validate-set-update

```text
POST /v2/ad-sets/{adSetId}/validations
validateAdSetUpdate
Check a change of a Meta ad set with Meta without applying it: the same body as PATCH /v2/ad-sets/{adSetId}
zernio-cli/src/commands/operations.gen.ts:180
positional adSetId
--budget?  json in body
--status?  string in body
--name?  string in body
--bidStrategy?  string in body
--bidAmount?  number in body
--roasAverageFloor?  number in body
--valueRuleSetId?  string in body
--valueRulesApplied?  boolean in body
--dsaBeneficiary?  string in body
--dsaPayor?  string in body
--regionalRegulatedCategories?  string-array in body
--regionalRegulationIdentities?  json in body
--platformSpecificData?  json in body
--smartTargeting?  json in body
--placements?  json in body
--targeting?  json in body
--startDate?  string in body
--endDate?  string in body
--rawTargeting?  json in body
Raw body flag --body
```

## ads:validate-update

```text
POST /v2/ads/{adId}/validations
validateAdUpdate
Check a change of a Meta ad with Meta without applying it: the same body as PATCH /v2/ads/{adId}; a creative is checked…
zernio-cli/src/commands/operations.gen.ts:181
positional adId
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
```

## api-keys:create

```text
POST /v2/api-keys
createApiKey
Create an API key
zernio-cli/src/commands/operations.gen.ts:182
--name  string in body
--expiresIn?  number in body
--scope?  string in body
--profileIds?  string-array in body
--permission?  string in body
--disabledResourceGroups?  string-array in body
Raw body flag --body
```

## api-keys:delete

```text
DELETE /v2/api-keys/{keyId}
deleteApiKey
Delete an API key
zernio-cli/src/commands/operations.gen.ts:183
positional keyId
```

## api-keys:list

```text
GET /v2/api-keys
listApiKeys
List the API keys of the team
zernio-cli/src/commands/operations.gen.ts:184
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
Paged result  --all
```

## auth:verify

```text
GET /v2/auth/verify
verifyAuth
Describe the API key: its owner, team, profile scope and rate limit
zernio-cli/src/commands/operations.gen.ts:185
```

## automations:activate

```text
POST /v2/automations/{automationId}/activate
activateAutomation
Activate an automation
zernio-cli/src/commands/operations.gen.ts:186
positional automationId
```

## automations:approve-approval

```text
POST /v2/automations/{automationId}/approvals/{approvalId}/approve
approveAutomationApproval
Approve the changes an ad rule held: a job acts on each one on the ad platform
zernio-cli/src/commands/operations.gen.ts:187
positional automationId
positional approvalId
--idempotency-key?  string in header
--token?  string in body The token of the emailed link, when the decision comes from it.
Raw body flag --body
Job operation  --wait
```

## automations:backtest

```text
POST /v2/automations/{automationId}/backtests
backtestAutomation
Replay a saved ad rule over past days against stored daily metrics, acting on nothing
zernio-cli/src/commands/operations.gen.ts:188
positional automationId
--days?  number in query The whole days to replay, ending yesterday.
```

## automations:backtest-draft

```text
POST /v2/automations/backtests
backtestAutomationDraft
Replay an unsaved ad rule over past days against stored daily metrics, acting on nothing
zernio-cli/src/commands/operations.gen.ts:189
--days?  number in query The whole days to replay, ending yesterday.
--name?  string in body
--description?  string in body
--status?  string in body
--trigger?  string in body What starts it. Its type decides the kind: comment.keyword is comment to DM, enrolled a sequence, schedule an ad rule.
--orTriggers?  string in body
--subjects?  string in body
--filter?  string in body
--conditions?  string in body
--alert?  string in body
--steps?  string in body
--limits?  string in body
--graph?  string in body
Raw body flag --body
```

## automations:create

```text
POST /v2/automations
createAutomation
Create an automation of any kind
zernio-cli/src/commands/operations.gen.ts:190
--idempotency-key?  string in header
--name?  string in body
--description?  string in body
--status?  string in body
--trigger?  string in body What starts it. Its type decides the kind: comment.keyword is comment to DM, enrolled a sequence, schedule an ad rule.
--orTriggers?  string in body
--subjects?  string in body
--filter?  string in body
--conditions?  string in body
--alert?  string in body
--steps?  string in body
--limits?  string in body
--graph?  string in body
Raw body flag --body
```

## automations:create-enrollment

```text
POST /v2/automations/{automationId}/enrollments
createAutomationEnrollment
Enroll contacts in a sequence
zernio-cli/src/commands/operations.gen.ts:191
positional automationId
--idempotency-key?  string in header
--contactIds  string-array in body
Raw body flag --body
Job operation  --wait
```

## automations:create-template

```text
POST /v2/automations/templates
createAutomationTemplate
Save automations as a team template
zernio-cli/src/commands/operations.gen.ts:192
--idempotency-key?  string in header
--name  string in body
--description?  string in body
--from?  json in body Copy saved automations, or one of Zernio's templates.
--automations?  json in body Automation bodies as POST /automations takes them; what ties each to one account becomes an input.
Raw body flag --body
```

## automations:delete

```text
DELETE /v2/automations/{automationId}
deleteAutomation
Delete an automation
zernio-cli/src/commands/operations.gen.ts:193
positional automationId
```

## automations:delete-enrollment

```text
DELETE /v2/automations/{automationId}/enrollments/{contactId}
deleteAutomationEnrollment
Take a contact out of a sequence
zernio-cli/src/commands/operations.gen.ts:194
positional automationId
positional contactId
```

## automations:delete-template

```text
DELETE /v2/automations/templates/{templateId}
deleteAutomationTemplate
Delete a team template: automations made from it stay
zernio-cli/src/commands/operations.gen.ts:195
positional templateId
```

## automations:dry-run

```text
POST /v2/automations/{automationId}/dry-runs
createAutomationDryRun
Run one sample through a saved automation without acting: what it would match and the steps it would take
zernio-cli/src/commands/operations.gen.ts:196
positional automationId
--event?  json in body The event to try, in the shape of the automation's trigger; GET .../dry-runs/sample gives one.
--subjectId?  string in body The subject to try, for kinds that act on one (an ad, a contact).
Raw body flag --body
```

## automations:duplicate

```text
POST /v2/automations/{automationId}/duplicate
duplicateAutomation
Copy an automation, paused (a workflow or a sequence as a draft)
zernio-cli/src/commands/operations.gen.ts:197
positional automationId
--idempotency-key?  string in header
--name?  string in body The copy's name; "<name> (copy)" by default.
Raw body flag --body
```

## automations:get

```text
GET /v2/automations/{automationId}
getAutomation
Get an automation
zernio-cli/src/commands/operations.gen.ts:198
positional automationId
--include?  string in query keywordMisses: comment automations only.
```

## automations:get-approval

```text
GET /v2/automations/{automationId}/approvals/{approvalId}
getAutomationApproval
Get an approval request of an ad rule with the changes it holds
zernio-cli/src/commands/operations.gen.ts:199
positional automationId
positional approvalId
```

## automations:get-catalog

```text
GET /v2/automations/catalog
getAutomationCatalog
The JSON schema of an automation's definition, the triggers of each kind and the ad rule sections: changes only with a …
zernio-cli/src/commands/operations.gen.ts:200
--if-none-match?  string in header The ETag of a catalog you hold: 304 while it is still current.
```

## automations:get-controls

```text
GET /v2/automations/controls
getAutomationControls
The team switch of its ad rules and the controls of each ad account they use
zernio-cli/src/commands/operations.gen.ts:201
```

## automations:get-dry-run-sample

```text
GET /v2/automations/{automationId}/dry-runs/sample
getAutomationDryRunSample
A sample body to dry-run this automation with
zernio-cli/src/commands/operations.gen.ts:202
positional automationId
```

## automations:get-run

```text
GET /v2/automations/{automationId}/runs/{runId}
getAutomationRun
Get one run of an automation, with its steps
zernio-cli/src/commands/operations.gen.ts:203
positional automationId
positional runId
```

## automations:get-shared-template

```text
GET /v2/automations/shared-templates/{shareToken}
getSharedAutomationTemplate
Read a template another team shared by link
zernio-cli/src/commands/operations.gen.ts:204
positional shareToken
```

## automations:get-template

```text
GET /v2/automations/templates/{templateId}
getAutomationTemplate
Get an automation template
zernio-cli/src/commands/operations.gen.ts:205
positional templateId
```

## automations:get-version

```text
GET /v2/automations/{automationId}/versions/{version}
getAutomationVersion
Get one saved version of a workflow, with its graph
zernio-cli/src/commands/operations.gen.ts:206
positional automationId
positional version
```

## automations:install-shared-template

```text
POST /v2/automations/shared-templates/{shareToken}/install
installSharedAutomationTemplate
Create automations from a template another team shared by link
zernio-cli/src/commands/operations.gen.ts:207
positional shareToken
--idempotency-key?  string in header
--inputs?  json in body The values of the template's inputs, by key.
--targets?  json in body One install per target, each all or nothing; its inputs join the shared inputs and win over them.
--status?  string in body paused by default.
Raw body flag --body
```

## automations:install-template

```text
POST /v2/automations/templates/{templateId}/install
installAutomationTemplate
Create automations from a template
zernio-cli/src/commands/operations.gen.ts:208
positional templateId
--idempotency-key?  string in header
--inputs?  json in body The values of the template's inputs, by key.
--targets?  json in body One install per target, each all or nothing; its inputs join the shared inputs and win over them.
--status?  string in body paused by default.
Raw body flag --body
```

## automations:list

```text
GET /v2/automations
listAutomations
List automations of one kind
zernio-cli/src/commands/operations.gen.ts:209
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--kind  string in query One kind per list: comment, sequence, workflow, ad_rule, event or scheduled.
--profileId?  string in query
--q?  string in query Only automations whose name contains this text, case ignored.
Paged result  --all
```

## automations:list-actions

```text
GET /v2/automations/actions
listAutomationActions
List what ad rules did, newest first
zernio-cli/src/commands/operations.gen.ts:210
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--automationId?  string in query
--accountId?  string in query
--type?  string in query An action type, such as ads.pause or ads.set_budget.
--from?  string in query
--to?  string in query
Paged result  --all
```

## automations:list-alerts

```text
GET /v2/automations/alerts
listAutomationAlerts
List the alerts of one ad rule, or the open alerts of every ad rule on one ad account, newest first
zernio-cli/src/commands/operations.gen.ts:211
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--automationId?  string in query
--adAccountId?  string in query The Zernio ad account: its open alerts.
--state?  string in query With automationId only.
Paged result  --all
```

## automations:list-approvals

```text
GET /v2/automations/{automationId}/approvals
listAutomationApprovals
List the approval requests of an ad rule, newest first
zernio-cli/src/commands/operations.gen.ts:212
positional automationId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query
Paged result  --all
```

## automations:list-run-events

```text
GET /v2/automations/{automationId}/runs/{runId}/events
listAutomationRunEvents
List the step events of a workflow run
zernio-cli/src/commands/operations.gen.ts:213
positional automationId
positional runId
--limit?  number in query Oldest first, kept 90 days.
```

## automations:list-runs

```text
GET /v2/automations/{automationId}/runs
listAutomationRuns
List the runs of an automation
zernio-cli/src/commands/operations.gen.ts:214
positional automationId
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--status?  string in query live: running or waiting. completed: done (for comment automations, the DM went out). exited: stopped early, with the reason in exitReason.
Paged result  --all
```

## automations:list-templates

```text
GET /v2/automations/templates
listAutomationTemplates
List the team's automation templates, newest first, or Zernio's
zernio-cli/src/commands/operations.gen.ts:215
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--source?  string in query team: the templates the team saved, newest first. zernio: the ones that ship with Zernio, ad rules included.
Paged result  --all
```

## automations:list-versions

```text
GET /v2/automations/{automationId}/versions
listAutomationVersions
List the saved versions of a workflow, newest first
zernio-cli/src/commands/operations.gen.ts:216
positional automationId
--limit?  number in query
```

## automations:pause

```text
POST /v2/automations/{automationId}/pause
pauseAutomation
Pause an automation
zernio-cli/src/commands/operations.gen.ts:217
positional automationId
```

## automations:preview

```text
POST /v2/automations/{automationId}/preview
previewAutomation
Dry-run an ad rule: what it would match and do now, acting on nothing
zernio-cli/src/commands/operations.gen.ts:218
positional automationId
--limit?  number in query The most subjects to evaluate.
```

## automations:preview-draft

```text
POST /v2/automations/previews
previewAutomationDraft
Dry-run an unsaved ad rule: what it would match and do now, acting on nothing
zernio-cli/src/commands/operations.gen.ts:219
--limit?  number in query The most subjects to evaluate.
--name?  string in body
--description?  string in body
--status?  string in body
--trigger?  string in body What starts it. Its type decides the kind: comment.keyword is comment to DM, enrolled a sequence, schedule an ad rule.
--orTriggers?  string in body
--subjects?  string in body
--filter?  string in body
--conditions?  string in body
--alert?  string in body
--steps?  string in body
--limits?  string in body
--graph?  string in body
Raw body flag --body
```

## automations:reject-approval

```text
POST /v2/automations/{automationId}/approvals/{approvalId}/reject
rejectAutomationApproval
Reject the changes an ad rule held: none of them is made
zernio-cli/src/commands/operations.gen.ts:220
positional automationId
positional approvalId
--token?  string in body The token of the emailed link, when the decision comes from it.
Raw body flag --body
```

## automations:restore-version

```text
POST /v2/automations/{automationId}/versions/{version}/restore
restoreAutomationVersion
Put a paused workflow back to a saved version
zernio-cli/src/commands/operations.gen.ts:221
positional automationId
positional version
```

## automations:start-manual-run

```text
POST /v2/automations/{automationId}/manual-runs
startAutomationManualRun
Start a real run of a workflow in any status and with any trigger, to try it on one conversation: it sends its messages…
zernio-cli/src/commands/operations.gen.ts:222
positional automationId
--idempotency-key?  string in header
--conversationId?  string in body
--contactId?  string in body
--to?  string in body A WhatsApp phone number: the conversation is found or created for it.
--text?  string in body The message the run starts from, as if the person had just sent it.
Raw body flag --body
```

## automations:start-run

```text
POST /v2/automations/{automationId}/run
startAutomationRun
Start a workflow run for one conversation, contact or phone number
zernio-cli/src/commands/operations.gen.ts:223
positional automationId
--idempotency-key?  string in header
--conversationId?  string in body
--contactId?  string in body
--to?  string in body A phone number: the conversation is found or created for it.
--variables?  json in body
Raw body flag --body
```

## automations:take-over

```text
POST /v2/automations/{automationId}/take-over
takeOverAutomation
Become the owner of a workspace automation whose owner left the workspace, so its AI steps spend your own AI key
zernio-cli/src/commands/operations.gen.ts:224
positional automationId
```

## automations:undo-action

```text
POST /v2/automations/actions/{actionId}/undo
undoAutomationAction
Put back a change an ad rule made, if nobody changed the object since: 202 when the platform's answer is unknown
zernio-cli/src/commands/operations.gen.ts:225
positional actionId
Job operation  --wait
```

## automations:update

```text
PATCH /v2/automations/{automationId}
updateAutomation
Change an automation
zernio-cli/src/commands/operations.gen.ts:226
positional automationId
--if-match?  string in header The version the change was made from: a newer save answers 409 with the current version.
--name?  string in body
--description?  string in body
--status?  string in body
--trigger?  string in body What starts it. Its type decides the kind: comment.keyword is comment to DM, enrolled a sequence, schedule an ad rule.
--orTriggers?  string in body
--subjects?  string in body
--filter?  string in body
--conditions?  string in body
--alert?  string in body
--steps?  string in body
--limits?  string in body
--graph?  string in body
Raw body flag --body
```

## automations:update-ad-account-controls

```text
PATCH /v2/automations/controls/ad-accounts/{adAccountId}
updateAdAccountAutomationControls
Turn the ad rules on one ad account off or on, or cap how much they may raise its budgets in a day
zernio-cli/src/commands/operations.gen.ts:227
positional adAccountId
--paused?  boolean in body
--dailyRaiseLimit?  json in body In the ad account's currency; null removes the limit.
Raw body flag --body
```

## automations:update-controls

```text
PATCH /v2/automations/controls
updateAutomationControls
Turn every ad rule of the team off or back on, leaving each rule's own status as it is
zernio-cli/src/commands/operations.gen.ts:228
--paused  boolean in body
Raw body flag --body
```

## automations:update-template

```text
PATCH /v2/automations/templates/{templateId}
updateAutomationTemplate
Rename, share or replace the content of a team template: new content is a new version
zernio-cli/src/commands/operations.gen.ts:229
positional templateId
--if-match?  string in header The version the change was made from: a newer save answers 409 with the current version.
--name?  string in body
--description?  string in body
--visibility?  string in body link turns the share link on (the same link while it stays on); team revokes it.
--from?  json in body Copy saved automations, or one of Zernio's templates.
--automations?  json in body Automation bodies as POST /automations takes them; what ties each to one account becomes an input.
Raw body flag --body
```

## balance:cancel-top-up

```text
POST /v2/balance/top-ups/{topupId}/cancel
cancelBalanceTopUp
Give up on a top-up that is not paid yet
zernio-cli/src/commands/operations.gen.ts:230
positional topupId
--idempotency-key?  string in header
```

## balance:confirm-top-up

```text
POST /v2/balance/top-ups/{topupId}/confirm
confirmBalanceTopUp
Credit a top-up once its charge succeeded, after 3D Secure
zernio-cli/src/commands/operations.gen.ts:231
positional topupId
--idempotency-key?  string in header
```

## balance:create-top-up

```text
POST /v2/balance/top-ups
createBalanceTopUp
Add funds to the balance by charging the saved card
zernio-cli/src/commands/operations.gen.ts:232
--idempotency-key?  string in header
--amountCents  number in body
--method  string in body
--paymentMethodId?  string in body
Raw body flag --body
```

## balance:get

```text
GET /v2/balance
getBalance
Read the team's prepaid balance
zernio-cli/src/commands/operations.gen.ts:233
```

## balance:get-auto-recharge

```text
GET /v2/balance/auto-recharge
getBalanceAutoRecharge
Read the auto top-up rule of the balance
zernio-cli/src/commands/operations.gen.ts:234
```

## balance:get-top-up-invoice

```text
GET /v2/balance/top-ups/{topupId}/invoice
getBalanceTopUpInvoice
Get the invoice of a paid top-up, with the tax charged on it
zernio-cli/src/commands/operations.gen.ts:235
positional topupId
```

## balance:get-top-up-receipt

```text
GET /v2/balance/top-ups/{topupId}/receipt
getBalanceTopUpReceipt
Get the links to the invoice and the card receipt of a paid top-up or payout batch charge
zernio-cli/src/commands/operations.gen.ts:236
positional topupId
```

## balance:list-top-ups

```text
GET /v2/balance/top-ups
listBalanceTopUps
List the balance top-ups and payout batch charges, newest first
zernio-cli/src/commands/operations.gen.ts:237
--limit?  number in query Rows per page, 1 to 100. Defaults to 50.
--cursor?  string in query pagination.nextCursor of the previous page, sent with the same query.
--include?  string in query total counts the list on the first page, up to 10,000.
Paged result  --all
```

## balance:preview-top-up

```text
POST /v2/balance/top-up-previews
previewBalanceTopUp
The tax a top-up would carry and the total the card is charged. Charges nothing
zernio-cli/src/commands/operations.gen.ts:238
--amountCents  number in body
Raw body flag --body
```

## balance:update-auto-recharge

```text
PATCH /v2/balance/auto-recharge
updateBalanceAutoRecharge
Change the auto top-up rule. Turning it on records consent to future charges on the saved card
zernio-cli/src/commands/operations.gen.ts:239
--idempotency-key?  string in header
--enabled?  boolean in body
--belowCents?  number in body
--toCents?  number in body
--monthlyLimitCents?  json in body
--alertBelowCents?  json in body
--consentWording?  string in body
Raw body flag --body
```

## blogs:create

```text
POST /v2/blogs
createBlog
Create a blog on a connected Shopify store
zernio-cli/src/commands/operations.gen.ts:240
--idempotency-key?  string in header
--accountId  string in body The connected Shopify account to create the blog on.
--title  string in body
--handle?  string in body
Raw body flag --body
```

## blogs:create-article

```text
POST /v2/blogs/{blogId}/articles
createBlogArticle
Create an article on the platform, published, scheduled with publishDate, or as a draft
zernio-cli/src/commands/operations.gen.ts:241
positional blogId
--idempotency-key?  string in header
--title  string in body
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

## blogs:delete

```text
DELETE /v2/blogs/{blogId}
deleteBlog
Delete a blog from a connected Shopify store
zernio-cli/src/commands/operations.gen.ts:242
positional blogId
```

## blogs:delete-article

```text
DELETE /v2/blogs/{blogId}/articles/{articleId}
deleteBlogArticle
Delete an article from the platform
zernio-cli/src/commands/operations.gen.ts:243
positional blogId
positional articleId
```

## blogs:get

```text
GET /v2/blogs/{blogId}
getBlog
Get a blog
zernio-cli/src/commands/operations.gen.ts:244
positional blogId
```

## blogs:get-article

```text
GET /v2/blogs/{blogId}/articles/{articleId}
getBlogArticle
Get an article
zernio-cli/src/commands/operations.gen.ts:245
positional blogId
positional articleId
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Commands · ads:delete-account-video to ads:update](02-commands.md)

Next · [Commands · blogs:list to business-agent:list-websites](04-commands.md)
