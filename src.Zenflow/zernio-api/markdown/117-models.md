# Version 1 models · ForwardingRuleValueCondition to GoogleSitelink

These named models expand the types in the version 1 operation reference. Read a question mark after a field as optional. An explicit null type permits a supplied null value.

**Key insight** Omission and null can have different effects on a partial update. Read the operation before using a response model as a request.


```mermaid
flowchart TD
    N0_0["Operation"] --> N0_1["Named model"] --> N0_2["Fields and nested models"]
```


```mermaid
flowchart TD
    N0_0["Present field"] --> N0_1["Check type and constraints"]
    N1_0["Omitted field"] --> N1_1["Check optional marker"]
```

## ForwardingRuleValueCondition

```text
zernio-python/openapi.yaml:29473
{operator: string enum=["gt",
  "lt",
  "eq"],
  amount: number}
```

## ForwardingRuleValueOverride

```text
zernio-python/openapi.yaml:29465
{mode: string enum=["original",
  "fixed",
  "percent"],
  amount?: ['number',
  'null'] minimum=0}
```

## FreeBusyError

```text
zernio-python/openapi.yaml:20646
{code?: string,
  message?: string}
```

## GeoRestriction

```text
zernio-python/openapi.yaml:17170
{countries: array of string minItems=1 maxItems=25}
```

## GohighlevelAudienceSync

```text
zernio-python/openapi.yaml:21529
{id: string,
  tag: string,
  status: string enum=["syncing",
  "ready",
  "error"],
  memberCount: integer,
  lastError: ['string',
  'null'],
  audiences: array of {name?: string,
  platform?: string,
  adAccountId?: ['string',
  'null'],
  error?: ['string',
  'null']}}
```

## GohighlevelAudienceSyncOverview

```text
zernio-python/openapi.yaml:21560
{tags: array of string,
  targetChoices: array of {accountId: string,
  platform: string,
  label: string,
  adAccountId: string},
  syncs: array of GohighlevelAudienceSync}
```

## GohighlevelFunnelTracking

```text
zernio-python/openapi.yaml:21589
{siteId: string,
  snippet: string,
  live: boolean,
  domains: array of string,
  funnels: array of {id: string,
  name: string,
  kind: string enum=["funnel",
  "website"],
  installed: boolean,
  previewUrl: ['string',
  'null']},
  verified: {url?: string,
  result?: string enum=["tag",
  "tag-manager",
  "missing",
  "unreachable"]}}
```

## GohighlevelSettings

```text
zernio-python/openapi.yaml:21443
{_id: string,
  platform: string enum=["gohighlevel"],
  locationId: string,
  companyId: ['string',
  'null'],
  locationName: ['string',
  'null'],
  installedBy: ['string',
  'null'],
  relayConversions: boolean,
  writeBackAttribution: boolean,
  reportToAds: boolean,
  syncContacts: boolean,
  logMessages: boolean,
  logDeliveryStatus: boolean,
  syncAdLeads: boolean,
  mirrorConversations: boolean,
  adsSetup: {ruleTakesGohighlevel: boolean,
  hasAdAccount: boolean,
  adAccountsToChoose: array of {accountId: string,
  platform: string,
  adAccountId: ['string',
  'null'],
  name: ['string',
  'null']}}}
```

## GoogleAdLabel

```text
zernio-python/openapi.yaml:26785
{id?: string,
  resourceName?: string,
  name?: string,
  status?: string enum=["ENABLED",
  "REMOVED",
  "UNKNOWN"],
  backgroundColor?: ['string',
  'null'],
  description?: ['string',
  'null']}
```

## GoogleAdLabelAssignments

```text
zernio-python/openapi.yaml:26794
{stage?: boolean,
  accountId: string,
  adAccountId?: string,
  customerId?: string,
  campaignIds?: array of string maxItems=1000,
  adSetIds?: array of string maxItems=1000,
  adIds?: array of string maxItems=1000,
  keywordIds?: array of string maxItems=1000}
```

## GoogleAdsAccessRole

```text
zernio-python/openapi.yaml:24522
string enum=["ADMIN",
  "STANDARD",
  "READ_ONLY",
  "EMAIL_ONLY"]
```

## GoogleAdsHierarchyClient

```text
zernio-python/openapi.yaml:24498
{customerId?: string,
  name?: ['string',
  'null'],
  currency?: ['string',
  'null'],
  timeZone?: ['string',
  'null'],
  manager?: boolean,
  testAccount?: boolean,
  hidden?: boolean,
  level?: integer,
  status?: ['string',
  'null'],
  parentCustomerId?: ['string',
  'null'],
  managerLinkId?: ['string',
  'null'],
  linkStatus?: ['string',
  'null'] enum=["ACTIVE",
  "PENDING",
  null]}
```

## GoogleAdsManagerLink

```text
zernio-python/openapi.yaml:24514
{managerCustomerId?: string,
  clientCustomerId?: string,
  managerLinkId?: ['string',
  'null'],
  status?: string enum=["PENDING",
  "ACTIVE",
  "REFUSED",
  "CANCELED",
  "INACTIVE"],
  validateOnly?: boolean}
```

## GoogleAdsPlatformQueryBody

```text
zernio-python/openapi.yaml:3204
{accountId: string,
  adAccountId?: string,
  query: string maxLength=10000,
  cursor?: string minLength=1}
```

## GoogleAdsUserAccessInvitation

```text
zernio-python/openapi.yaml:24526
{invitationId?: string,
  emailAddress?: string,
  accessRole?: string enum=["ADMIN",
  "STANDARD",
  "READ_ONLY",
  "EMAIL_ONLY",
  "UNKNOWN"],
  status?: string enum=["PENDING",
  "DECLINED",
  "EXPIRED",
  "UNKNOWN"],
  createdAt?: ['string',
  'null']}
```

## GoogleAdsUserAccessInvitationResult

```text
zernio-python/openapi.yaml:24534
{customerId?: string,
  emailAddress?: string,
  accessRole?: GoogleAdsAccessRole,
  status?: string enum=["PENDING",
  "PENDING_APPROVAL"],
  invitationId?: ['string',
  'null'],
  multiPartyAuthReviewId?: ['string',
  'null'],
  validateOnly?: boolean}
```

## GoogleAdsUserInvitationApproval

```text
zernio-python/openapi.yaml:24544
{multiPartyAuthReviewId?: string,
  emailAddress?: ['string',
  'null'],
  accessRole?: string enum=["ADMIN",
  "STANDARD",
  "READ_ONLY",
  "EMAIL_ONLY",
  "UNKNOWN"],
  requestUserEmail?: ['string',
  'null'],
  createdAt?: ['string',
  'null']}
```

## GoogleAnalyticsPlatformQueryBody

```text
zernio-python/openapi.yaml:3316
oneOf({reportType: string,
  accountId: string,
  dimensions?: array of string minLength=1 maxLength=100 maxItems=9,
  metrics: array of string minLength=1 maxLength=100 minItems=1 maxItems=10,
  dimensionFilter?: object,
  metricFilter?: object,
  orderBys?: array of object maxItems=10,
  limit?: integer default=10000 minimum=1 maximum=10000,
  dateRanges?: array of {startDate: string,
  endDate: string,
  name?: string maxLength=50} minItems=1 maxItems=4,
  keepEmptyRows?: boolean,
  currencyCode?: string minLength=3 maxLength=3,
  cursor?: string minLength=1},
  {reportType: string,
  accountId: string,
  dimensions?: array of string minLength=1 maxLength=100 maxItems=9,
  metrics: array of string minLength=1 maxLength=100 minItems=1 maxItems=10,
  dimensionFilter?: object,
  metricFilter?: object,
  orderBys?: array of object maxItems=10,
  limit?: integer minimum=1 maximum=10000,
  minuteRanges?: array of {startMinutesAgo?: integer minimum=0 maximum=59,
  endMinutesAgo?: integer minimum=0 maximum=59,
  name?: string maxLength=50} minItems=1 maxItems=2})
```

## GoogleAnalyticsReport

```text
zernio-python/openapi.yaml:21838
{accountId?: string,
  propertyId?: string,
  dimensionHeaders?: array of {name?: string},
  metricHeaders?: array of {name?: string,
  type?: string},
  rows?: array of {dimensionValues?: array of {value?: string},
  metricValues?: array of {value?: string}},
  rowCount?: integer,
  metadata?: object,
  propertyQuota?: object}
```

## GoogleAnalyticsReportFields

```text
zernio-python/openapi.yaml:21893
{accountId: string,
  dimensions?: array of string maxItems=9,
  metrics: array of string minItems=1 maxItems=10,
  dimensionFilter?: object,
  metricFilter?: object,
  orderBys?: array of object maxItems=10,
  limit?: integer minimum=1 maximum=10000}
```

## GoogleAssetGroupAssetLink

```text
zernio-python/openapi.yaml:25737
{fieldType: string,
  asset?: string,
  text?: string maxLength=90,
  imageUrl?: string format="uri",
  youtubeVideoId?: string}
```

## GoogleAssetGroupAssetUnlink

```text
zernio-python/openapi.yaml:25747
{fieldType: string,
  asset: string}
```

## GoogleAssetUpdate

```text
zernio-python/openapi.yaml:25367
{assetResourceName: string,
  sitelinkAsset?: {linkText?: string minLength=1 maxLength=25,
  description1?: string maxLength=35,
  description2?: string maxLength=35,
  linkUrl?: string format="uri"},
  finalUrls?: array of string format="uri" minItems=1,
  calloutAsset?: {calloutText: string minLength=1 maxLength=25},
  structuredSnippetAsset?: GoogleStructuredSnippet,
  callAsset?: GoogleCallAsset}
```

## GoogleBiddableGoalInput

```text
zernio-python/openapi.yaml:26808
{category: string,
  origin: string,
  biddable: boolean}
```

## GoogleBusinessAssetReview

```text
zernio-python/openapi.yaml:25349
{primaryStatus?: ['string',
  'null'],
  primaryStatusReasons?: array of string,
  approvalStatus?: ['string',
  'null'],
  reviewStatus?: ['string',
  'null']}
```

## GoogleBusinessPlatformData

```text
zernio-python/openapi.yaml:19554
{locationId?: string,
  languageCode?: string,
  topicType?: string enum=["STANDARD",
  "EVENT",
  "OFFER"] default="STANDARD",
  callToAction?: {type: string enum=["LEARN_MORE",
  "BOOK",
  "ORDER",
  "SHOP",
  "SIGN_UP",
  "CALL"],
  url: string format="uri"},
  event?: {title: string,
  schedule: {startDate: {year: integer,
  month: integer minimum=1 maximum=12,
  day: integer minimum=1 maximum=31},
  startTime?: {hours?: integer minimum=0 maximum=23,
  minutes?: integer minimum=0 maximum=59},
  endDate: {year: integer,
  month: integer minimum=1 maximum=12,
  day: integer minimum=1 maximum=31},
  endTime?: {hours?: integer minimum=0 maximum=23,
  minutes?: integer minimum=0 maximum=59}}},
  offer?: {redeemOnlineUrl?: string format="uri",
  termsConditions?: string,
  couponCode?: string}}
```

## GoogleBusinessReview

```text
zernio-python/openapi.yaml:6952
{id?: string,
  name?: string,
  reviewer?: {displayName?: string,
  profilePhotoUrl?: ['string',
  'null'],
  isAnonymous?: boolean},
  rating?: integer minimum=0 maximum=5,
  starRating?: string enum=["ONE",
  "TWO",
  "THREE",
  "FOUR",
  "FIVE"],
  comment?: string,
  createTime?: string format="date-time",
  updateTime?: string format="date-time",
  reviewReply?: {comment?: string,
  updateTime?: string format="date-time"},
  photoCount?: integer,
  photos?: array of {url?: string format="uri"}}
```

## GoogleCallAsset

```text
zernio-python/openapi.yaml:25277
{countryCode: string,
  phoneNumber: string minLength=1,
  conversionReportingState?: string enum=["USE_ACCOUNT_LEVEL_CALL_CONVERSION_ACTION",
  "USE_RESOURCE_LEVEL_CALL_CONVERSION_ACTION",
  "DISABLED"],
  conversionAction?: string,
  adSchedule?: array of GoogleCallAssetScheduleWindow minItems=1 maxItems=42}
```

## GoogleCallAssetScheduleWindow

```text
zernio-python/openapi.yaml:25248
{dayOfWeek: string enum=["MONDAY",
  "TUESDAY",
  "WEDNESDAY",
  "THURSDAY",
  "FRIDAY",
  "SATURDAY",
  "SUNDAY"],
  startHour: integer minimum=0 maximum=23,
  startMinute?: integer enum=[0,
  15,
  30,
  45] default=0,
  endHour: integer minimum=0 maximum=24,
  endMinute?: integer enum=[0,
  15,
  30,
  45] default=0}
```

## GoogleCampaignConversionGoals

```text
zernio-python/openapi.yaml:26833
{campaignId?: string,
  goalConfigLevel?: string enum=["CUSTOMER",
  "CAMPAIGN",
  "UNSPECIFIED",
  "UNKNOWN"],
  customConversionGoalId?: ['string',
  'null'],
  goals?: array of {category?: string,
  origin?: string,
  biddable?: boolean,
  resourceName?: string}}
```

## GoogleCustomConversionGoal

```text
zernio-python/openapi.yaml:26848
{id?: string,
  resourceName?: string,
  name?: string,
  status?: string,
  conversionActionIds?: array of string}
```

## GoogleCustomerConversionGoal

```text
zernio-python/openapi.yaml:26816
{category?: string,
  origin?: string,
  biddable?: boolean,
  resourceName?: string,
  conversionActions?: array of {id?: string,
  name?: string,
  status?: string,
  primaryForGoal?: boolean}}
```

## GoogleDemandGenAudience

```text
zernio-python/openapi.yaml:25484
{userLists?: array of string minItems=1 maxItems=20,
  userInterests?: array of string minItems=1 maxItems=20,
  customAudiences?: array of string minItems=1 maxItems=20,
  ageRanges?: array of {min: integer enum=[18,
  25,
  35,
  45,
  55,
  65],
  max?: integer enum=[24,
  34,
  44,
  54,
  64]} minItems=1 maxItems=6,
  genders?: array of string enum=["male",
  "female",
  "undetermined"] minItems=1 maxItems=3}
```

## GoogleDemandGenInput

```text
zernio-python/openapi.yaml:25428
{adGroupName?: string maxLength=255,
  finalUrl: string format="uri",
  businessName: string maxLength=25,
  headlines: array of string maxLength=40 minItems=1 maxItems=5,
  longHeadlines?: array of string maxLength=90 minItems=1 maxItems=5,
  descriptions: array of string maxLength=90 minItems=1 maxItems=5,
  callToAction?: string maxLength=25,
  images: {landscape?: array of string format="uri" minItems=1 maxItems=20,
  square?: array of string format="uri" minItems=1 maxItems=20,
  portrait?: array of string format="uri" minItems=1 maxItems=20,
  logo: array of string format="uri" minItems=1 maxItems=5},
  youtubeVideoIds?: array of string minItems=1 maxItems=5,
  carouselCards?: array of {headline: string maxLength=40,
  finalUrl?: string format="uri",
  callToAction?: string maxLength=25,
  images: {landscape?: string format="uri",
  square?: string format="uri",
  portrait?: string format="uri"}} minItems=2 maxItems=10,
  channels?: array of string enum=["youtube_in_stream",
  "youtube_in_feed",
  "youtube_shorts",
  "discover",
  "gmail",
  "display"] minItems=1,
  audience?: GoogleDemandGenAudience,
  audienceId?: string}
```

## GoogleDemandGenUpdate

```text
zernio-python/openapi.yaml:25504
{finalUrl?: string format="uri",
  businessName?: string maxLength=25,
  headlines?: array of string maxLength=40 minItems=1 maxItems=5,
  longHeadlines?: array of string maxLength=90 minItems=1 maxItems=5,
  descriptions?: array of string maxLength=90 minItems=1 maxItems=5,
  callToAction?: string maxLength=25,
  images?: {landscape?: array of string format="uri" minItems=1 maxItems=20,
  square?: array of string format="uri" minItems=1 maxItems=20,
  portrait?: array of string format="uri" minItems=1 maxItems=20,
  logo?: array of string format="uri" minItems=1 maxItems=5},
  youtubeVideoIds?: array of string minItems=1 maxItems=5,
  channels?: array of string enum=["youtube_in_stream",
  "youtube_in_feed",
  "youtube_shorts",
  "discover",
  "gmail",
  "display"] minItems=1,
  audience?: GoogleDemandGenAudience,
  audienceId?: string}
```

## GoogleLinkedAsset

```text
zernio-python/openapi.yaml:25327
{assetResourceName?: string,
  assetId?: string,
  fieldType?: string,
  assetType?: ['string',
  'null'],
  name?: ['string',
  'null'],
  text?: ['string',
  'null'],
  imageUrl?: ['string',
  'null']}
```

## GoogleListedCallAsset

```text
zernio-python/openapi.yaml:25310
{countryCode?: string,
  phoneNumber?: string,
  conversionReportingState?: string,
  conversionAction?: string,
  adSchedule?: array of GoogleCallAssetScheduleWindow}
```

## GoogleListingGroupDimension

```text
zernio-python/openapi.yaml:25753
{productBrand?: {value?: string},
  productCategory?: {categoryId?: string,
  level: string enum=["LEVEL1",
  "LEVEL2",
  "LEVEL3",
  "LEVEL4",
  "LEVEL5"]},
  productType?: {value?: string,
  level: string enum=["LEVEL1",
  "LEVEL2",
  "LEVEL3",
  "LEVEL4",
  "LEVEL5"]},
  productItemId?: {value?: string},
  productCondition?: {condition?: string enum=["NEW",
  "REFURBISHED",
  "USED"]},
  productChannel?: {channel?: string enum=["ONLINE",
  "LOCAL"]},
  productCustomAttribute?: {value?: string,
  index: string enum=["INDEX0",
  "INDEX1",
  "INDEX2",
  "INDEX3",
  "INDEX4"]}}
```

## GoogleListingGroupFilterNode

```text
zernio-python/openapi.yaml:25727
{id: string,
  resourceName: string,
  parentResourceName: ['string',
  'null'],
  type: string enum=["SUBDIVISION",
  "UNIT_INCLUDED",
  "UNIT_EXCLUDED"],
  listingSource: string,
  dimension: ['object',
  'null']}
```

## GoogleListingGroupNode

```text
zernio-python/openapi.yaml:25779
{dimension: GoogleListingGroupDimension,
  excluded?: boolean,
  children?: array of GoogleListingGroupNode minItems=2}
```

## GoogleListingGroupTree

```text
zernio-python/openapi.yaml:25790
{children?: array of GoogleListingGroupNode minItems=2}
```

## GoogleLocationTargetingType

```text
zernio-python/openapi.yaml:25417
string enum=["presence",
  "presence_or_interest"]
```

## GoogleManualCpc

```text
zernio-python/openapi.yaml:24561
{maxCpc: number}
```

## GoogleNetworkSettings

```text
zernio-python/openapi.yaml:24568
{searchPartners?: boolean,
  displayNetwork?: boolean}
```

## GooglePmaxAssetGroup

```text
zernio-python/openapi.yaml:25672
{id: string,
  resourceName: string,
  campaignId: string,
  name: string,
  status: string,
  finalUrls: array of string format="uri",
  finalMobileUrls: array of string format="uri",
  path1: ['string',
  'null'],
  path2: ['string',
  'null'],
  adStrength: ['string',
  'null'],
  primaryStatus: ['string',
  'null'],
  primaryStatusReasons: array of string,
  assets: array of {resourceName: string,
  fieldType: string,
  status: string,
  source?: string,
  policySummary: {approvalStatus: ['string',
  'null'],
  reviewStatus: ['string',
  'null'],
  policyTopics: array of GooglePolicyTopicEntry},
  text?: string,
  imageUrl?: string format="uri",
  youtubeVideoId?: string}}
```

## GooglePmaxAssetGroupDetail

```text
zernio-python/openapi.yaml:25717
allOf(GooglePmaxAssetGroup,
  {listingGroupFilters: array of GoogleListingGroupFilterNode})
```

## GooglePmaxAssetGroupInput

```text
zernio-python/openapi.yaml:25547
{name?: string minLength=1 maxLength=128,
  finalUrl: string format="uri",
  headlines: array of string minLength=1 maxLength=30 minItems=3 maxItems=15,
  longHeadline: string minLength=1 maxLength=90,
  descriptions: array of string minLength=1 maxLength=90 minItems=2 maxItems=5,
  businessName: string minLength=1 maxLength=25,
  images: {landscape: array of string format="uri" minItems=1 maxItems=20,
  square: array of string format="uri" minItems=1 maxItems=20,
  logo: array of string format="uri" minItems=1 maxItems=5},
  youtubeVideoId?: string}
```

## GooglePmaxAssetGroupUpdate

```text
zernio-python/openapi.yaml:25608
{finalUrl?: string format="uri",
  headlines?: array of string minLength=1 maxLength=30 minItems=3 maxItems=15,
  longHeadline?: string minLength=1 maxLength=90,
  descriptions?: array of string minLength=1 maxLength=90 minItems=2 maxItems=5,
  businessName?: string minLength=1 maxLength=25,
  images?: {landscape?: array of string format="uri" minItems=1 maxItems=20,
  square?: array of string format="uri" minItems=1 maxItems=20,
  logo?: array of string format="uri" minItems=1 maxItems=5},
  youtubeVideoIds?: array of string minItems=1 maxItems=5}
```

## GooglePolicyTopicEntry

```text
zernio-python/openapi.yaml:25709
{topic?: ['string',
  'null'],
  type?: ['string',
  'null'],
  evidences?: array of object,
  constraints?: array of object}
```

## GoogleRecommendation

```text
zernio-python/openapi.yaml:25812
{resourceName: string,
  id: string,
  type: string,
  dismissed: boolean,
  campaignId: ['string',
  'null'],
  campaignIds: array of string,
  adGroupId: ['string',
  'null'],
  campaignBudgetId: ['string',
  'null'],
  impact: {base?: GoogleRecommendationMetrics,
  potential?: GoogleRecommendationMetrics},
  details: ['object',
  'null']}
```

## GoogleRecommendationMetrics

```text
zernio-python/openapi.yaml:25803
{impressions?: number,
  clicks?: number,
  cost?: number,
  conversions?: number,
  conversionsValue?: number,
  videoViews?: number}
```

## GoogleRecommendationResult

```text
zernio-python/openapi.yaml:25846
{resourceName: string,
  status: string enum=["applied",
  "dismissed",
  "failed"],
  error?: string}
```

## GoogleRsaDescription

```text
zernio-python/openapi.yaml:25869
{text: string minLength=1,
  pinnedField?: string enum=["DESCRIPTION_1",
  "DESCRIPTION_2"]}
```

## GoogleRsaHeadline

```text
zernio-python/openapi.yaml:25853
{text: string minLength=1,
  pinnedField?: string enum=["HEADLINE_1",
  "HEADLINE_2",
  "HEADLINE_3"]}
```

## GoogleSitelink

```text
zernio-python/openapi.yaml:25197
{text: string minLength=1 maxLength=25,
  linkUrl: string format="uri",
  description1?: string minLength=1 maxLength=35,
  description2?: string minLength=1 maxLength=35}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · EmailAddress to ForwardingRuleExcludedUserFields](116-models.md)

Next · [Version 1 models · GoogleStructuredSnippet to ManagedAdReview](118-models.md)
