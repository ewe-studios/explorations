# Version 1 models · AccountCursorPagination to AdTreeResponse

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

## AccountCursorPagination

```text
zernio-python/openapi.yaml:23538
{limit: integer,
  nextCursor: ['string',
  'null']}
```

## AccountMetricRow

```text
zernio-python/openapi.yaml:4142
{date: string,
  accountId: ['string',
  'null'],
  platform: ['string',
  'null'],
  profileId: ['string',
  'null'],
  username: ['string',
  'null'],
  metrics: object}
```

## AccountMetricsResponse

```text
zernio-python/openapi.yaml:4260
{data: array of AccountMetricRow,
  pagination: MetricsPagination,
  meta: allOf({entity: string,
  granularity: string enum=["total",
  "day",
  "week",
  "month"],
  groupBy: string enum=["account",
  "platform",
  "none"],
  attribution: string enum=["publish",
  "received"],
  fromDate: string,
  toDate: string},
  MetricsFreshness)}
```

## AccountWithFollowerStats

```text
zernio-python/openapi.yaml:22091
allOf(SocialAccount,
  {currentFollowers?: number,
  lastUpdated?: string format="date-time",
  growth?: number,
  growthPercentage?: number,
  dataPoints?: number,
  accountStats?: {followingCount?: number,
  followsCount?: number,
  mediaCount?: number,
  videoCount?: number,
  tweetCount?: number,
  postsCount?: number,
  pinCount?: number,
  totalViews?: number,
  likesCount?: number,
  monthlyViews?: ['number',
  'null'],
  listedCount?: number,
  boardCount?: number}})
```

## AccountsListResponse

```text
zernio-python/openapi.yaml:23505
{accounts: array of ListedAccount,
  hasAnalyticsAccess: boolean,
  pagination?: oneOf(Pagination,
  AccountCursorPagination),
  warning?: string,
  profileTotals?: object,
  statusCounts?: {all: integer,
  disconnected: integer}}
```

## Ad

```text
zernio-python/openapi.yaml:25963
allOf(AdFields,
  {_id?: string})
```

## AdAccountMetricsResponse

```text
zernio-python/openapi.yaml:4815
{results: object,
  meta: allOf({fromDate: string,
  toDate: string},
  MetricsFreshness)}
```

## AdActivationStatus

```text
zernio-python/openapi.yaml:24343
string enum=["ACTIVE",
  "PAUSED"]
```

## AdAnalyticsResponse

```text
zernio-python/openapi.yaml:24003
{backfillPending?: boolean,
  ad?: {id?: string,
  name?: string,
  platform?: string,
  status?: string,
  currency?: ['string',
  'null']},
  analytics?: {summary?: AdMetrics,
  daily?: array of allOf(AdMetrics,
  {date?: string format="date"}),
  breakdowns?: object,
  unsupportedBreakdowns?: array of string,
  breakdownHints?: object,
  breakdownErrors?: array of {breakdown?: string,
  message?: string},
  breakdownDroppedMetrics?: object,
  breakdownsRange?: {fromDate?: string format="date",
  toDate?: string format="date"}}}
```

## AdAppliedDefaults

```text
zernio-python/openapi.yaml:6785
{name?: string,
  goal?: string,
  budgetType?: string enum=["daily"],
  endDate?: string,
  countries?: array of string}
```

## AdBudget

```text
zernio-python/openapi.yaml:24629
{amount: number,
  type: string enum=["daily",
  "lifetime"]}
```

## AdCampaign

```text
zernio-python/openapi.yaml:26674
{platformCampaignId?: string,
  platform?: string enum=["facebook",
  "instagram",
  "tiktok",
  "linkedin",
  "pinterest",
  "google",
  "twitter",
  "openai",
  "reddit",
  "microsoft",
  "amazon"],
  campaignName?: string,
  status?: allOf(AdStatus),
  reviewStatus?: anyOf(AdReviewStatus,
  null),
  platformCampaignStatus?: ['string',
  'null'],
  statusReadAt?: ['string',
  'null'] format="date-time",
  nativeSettings?: object,
  configReadAt?: ['string',
  'null'] format="date-time",
  campaignIssuesInfo?: array of object,
  adCount?: integer,
  budget?: anyOf(AdCampaignBudget,
  null),
  campaignBudget?: anyOf(AdCampaignBudget,
  null),
  budgetLevel?: ['string',
  'null'] enum=["campaign",
  "adset"],
  isBudgetScheduleEnabled?: boolean default=false,
  currency?: ['string',
  'null'],
  metrics?: AdMetrics,
  platformAdAccountId?: string,
  platformAdAccountName?: ['string',
  'null'],
  accountId?: string,
  profileId?: string,
  isSmartPlus?: boolean,
  advertisingChannelType?: ['string',
  'null'],
  platformObjective?: ['string',
  'null'],
  optimizationGoal?: anyOf(string,
  array of string),
  bidStrategy?: anyOf(BidStrategy,
  null),
  bidAmount?: ['number',
  'null'],
  roasAverageFloor?: ['number',
  'null'],
  promotedObject?: {custom_event_type?: string,
  pixel_id?: string,
  page_id?: string},
  specialAdCategories?: array of string,
  _id?: string,
  goal?: string,
  earliestAd?: ['string',
  'null'] format="date-time",
  latestAd?: ['string',
  'null'] format="date-time"}
```

## AdCampaignBudget

```text
zernio-python/openapi.yaml:24620
allOf(AdBudget,
  {amountMicros?: string,
  explicitlyShared?: ['boolean',
  'null'],
  resourceName?: ['string',
  'null'],
  deliveryMethod?: ['string',
  'null']})
```

## AdDailyMetrics

```text
zernio-python/openapi.yaml:24325
allOf(AdMetrics,
  {date?: string format="date"})
```

## AdEngagementCounts

```text
zernio-python/openapi.yaml:24305
{postEngagement?: integer,
  pageEngagement?: integer,
  reactions?: integer,
  comments?: integer,
  shares?: integer,
  saves?: integer,
  pageLikes?: integer,
  videoViews?: integer,
  linkClicks?: integer}
```

## AdFields

```text
zernio-python/openapi.yaml:25971
{name?: string,
  platform?: string enum=["facebook",
  "instagram",
  "tiktok",
  "linkedin",
  "pinterest",
  "google",
  "twitter",
  "openai",
  "reddit",
  "microsoft",
  "amazon"],
  profileId?: string,
  status?: allOf(AdStatus),
  configuredStatus?: ['string',
  'null'],
  reviewStatus?: allOf(AdReviewStatus),
  adType?: string enum=["boost",
  "standalone"],
  creativeType?: ['string',
  'null'] enum=["carousel",
  "video",
  "document",
  "image",
  "text",
  null],
  platformCreativeType?: string,
  goal?: string enum=["engagement",
  "traffic",
  "awareness",
  "video_views",
  "lead_generation",
  "lead_conversion",
  "conversions",
  "app_promotion",
  "catalog_sales",
  "page_likes",
  "page_visits",
  "job_applicants"],
  isExternal?: boolean,
  synced?: boolean,
  budget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"],
  daily?: number,
  lifetime?: number,
  pacing?: string},
  metrics?: anyOf(AdMetrics,
  null),
  platformAdId?: string,
  platformAdAccountId?: string,
  platformCampaignId?: string,
  platformAdSetId?: string,
  campaignName?: string,
  adSetName?: string,
  platformObjective?: ['string',
  'null'],
  optimizationGoal?: ['string',
  'null'],
  costType?: ['string',
  'null'],
  servingStatuses?: array of string,
  platformAdAccountName?: ['string',
  'null'],
  platformCreatedAt?: ['string',
  'null'] format="date-time",
  bidStrategy?: anyOf(BidStrategy,
  null),
  bidAmount?: ['number',
  'null'],
  roasAverageFloor?: ['number',
  'null'],
  specialAdCategories?: array of string,
  promotedObject?: {custom_event_type?: string,
  pixel_id?: string,
  page_id?: string,
  application_id?: string,
  product_set_id?: string},
  creative?: {assetGroup?: GooglePmaxAssetGroupInput,
  assetGroupResourceName?: string,
  headlines?: array of oneOf(string,
  GoogleRsaHeadline) maxItems=15,
  descriptions?: array of oneOf(string,
  GoogleRsaDescription) maxItems=4,
  headline?: string,
  bodies?: array of string,
  description?: string,
  callToAction?: string,
  identityId?: string,
  identityType?: string,
  identityAuthorizedBcId?: string,
  tiktokItemId?: string,
  leadGenFormId?: string,
  caption?: string,
  callToActionLink?: ['string',
  'null'],
  imageHash?: string,
  urlTags?: ['string',
  'null'],
  finalUrls?: array of string format="uri" minItems=1,
  thumbnailUrl?: ['string',
  'null'],
  imageUrl?: ['string',
  'null'],
  assetResourceName?: string,
  assets?: {marketingImages?: array of {resourceName?: string},
  squareMarketingImages?: array of {resourceName?: string}},
  videoId?: ['string',
  'null'],
  videoUrl?: ['string',
  'null'],
  creativeId?: ['string',
  'null'],
  creativeFeatures?: MetaCreativeFeatures,
  catalog?: {productSetId?: string,
  format?: string enum=["single_image",
  "carousel_images_multi_items",
  "carousel_images_single_item",
  "carousel_slideshows"],
  formatTransformationSpec?: array of {format?: string,
  data_source?: array of string}},
  objectType?: string,
  objectStoryId?: ['string',
  'null'],
  effectiveObjectStoryId?: ['string',
  'null'],
  pageId?: ['string',
  'null'],
  effectiveInstagramMediaId?: ['string',
  'null'],
  instagramUserId?: ['string',
  'null'],
  instagramPermalinkUrl?: ['string',
  'null'],
  mediaUrls?: array of string,
  carouselCards?: array of {imageUrl?: string,
  imageHash?: string,
  headline?: string,
  description?: string,
  linkUrl?: string,
  callToAction?: string,
  videoId?: string},
  assetFeed?: {optimizationType?: ['string',
  'null'],
  images?: array of {hash?: string,
  url?: ['string',
  'null']},
  videos?: array of {videoId?: string,
  thumbnailUrl?: ['string',
  'null']}},
  isServing?: ['boolean',
  'null'],
  adFormat?: ['string',
  'null'],
  servingHoldReasons?: array of string,
  body?: ['string',
  'null'],
  googleHeadline?: string,
  googleDescription?: string,
  googleHeadlines?: array of string,
  googleDescriptions?: array of string,
  id?: string,
  name?: string,
  bodyFingerprints?: array of string,
  youtubeVideoIds?: array of string,
  linkUrl?: string,
  whatsappPhoneNumber?: string,
  instagramVideoFallback?: InstagramVideoFallback,
  pinterestImageUrl?: string,
  pinterestTitle?: string,
  pinterestDescription?: string},
  targeting?: object,
  schedule?: {startDate?: string format="date-time",
  endDate?: string format="date-time"},
  rejectionReason?: string,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time",
  userId?: string,
  accountId?: string,
  postId?: anyOf(string,
  {_id?: string,
  mediaItems?: array of object,
  content?: ['string',
  'null'],
  contentNotRetained?: boolean},
  null),
  platformPostId?: string,
  workflowId?: string,
  platformStatus?: string,
  platformCampaignStatus?: string,
  campaignIssuesInfo?: array of object,
  advertisingChannelType?: string,
  isSmartPlus?: boolean,
  campaignBudget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"]},
  adSetBudget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"]},
  budgetLevel?: string enum=["campaign",
  "adset"],
  isBudgetScheduleEnabled?: boolean,
  currency?: string,
  tracking?: {pixelId?: string,
  urlTags?: array of {key?: string,
  value?: string},
  zernioTag?: boolean},
  adSetLearning?: {status?: string,
  lastSigEditAt?: string format="date-time",
  checkedAt?: string format="date-time"},
  lastSyncedAt?: string format="date-time",
  initialBackfillCounted?: boolean,
  nextSyncDueAt?: string format="date-time",
  adsSyncFailureCount?: integer,
  deletionCheckCount?: integer,
  lastAdsSyncError?: string}
```

## AdFunnelCounts

```text
zernio-python/openapi.yaml:24260
{landingPageViews?: integer,
  contentViews?: integer,
  searches?: integer,
  wishlistAdds?: integer,
  cartAdds?: integer,
  checkoutsInitiated?: integer,
  paymentInfoAdds?: integer,
  purchases?: integer,
  leads?: integer,
  registrationsCompleted?: integer,
  appInstalls?: integer,
  messagingConversationsStarted?: integer,
  messagingFirstReplies?: integer,
  schedules?: integer}
```

## AdIssues

```text
zernio-python/openapi.yaml:25937
{issuesInfo?: array of {level?: string,
  error_code?: integer format="int64",
  error_type?: string,
  error_message?: string,
  error_summary?: string} maxItems=10}
```

## AdKeyword

```text
zernio-python/openapi.yaml:29269
{id?: string,
  platformCriterionId?: string,
  resourceName?: string,
  accountId?: string,
  profileId?: string,
  platform?: string enum=["google"],
  adAccountId?: string,
  campaignId?: string,
  campaignName?: ['string',
  'null'],
  campaignStatus?: ['string',
  'null'],
  adSetId?: string,
  adSetName?: ['string',
  'null'],
  adSetStatus?: ['string',
  'null'],
  keyword?: string,
  matchType?: string enum=["exact",
  "phrase",
  "broad",
  "unknown"],
  status?: string enum=["active",
  "paused"],
  negative?: boolean,
  cpcBid?: ['number',
  'null'],
  qualityScore?: ['integer',
  'null'],
  quality?: {score?: ['integer',
  'null'],
  expectedCtr?: ['string',
  'null'] enum=["BELOW_AVERAGE",
  "AVERAGE",
  "ABOVE_AVERAGE",
  null],
  adRelevance?: ['string',
  'null'] enum=["BELOW_AVERAGE",
  "AVERAGE",
  "ABOVE_AVERAGE",
  null],
  landingPageExperience?: ['string',
  'null'] enum=["BELOW_AVERAGE",
  "AVERAGE",
  "ABOVE_AVERAGE",
  null]},
  syncedAt?: ['string',
  'null'] format="date-time",
  metrics?: {windowDays?: integer,
  clicks?: integer,
  impressions?: integer,
  cost?: number,
  conversions?: number,
  firstPageCpc?: ['number',
  'null'],
  firstPositionCpc?: ['number',
  'null']}}
```

## AdKeywordListItem

```text
zernio-python/openapi.yaml:29325
allOf(AdKeyword,
  {metrics?: {revenue?: ['number',
  'null'],
  trials?: ['number',
  'null'],
  paidSubscriptions?: ['number',
  'null']}})
```

## AdLead

```text
zernio-python/openapi.yaml:5940
{id?: string,
  platform?: ['string',
  'null'] enum=["meta",
  "google",
  "linkedin",
  "tiktok",
  "web",
  null],
  leadgenId?: string,
  formId?: string,
  formName?: ['string',
  'null'],
  accountId?: string,
  adId?: ['string',
  'null'],
  adsetId?: ['string',
  'null'],
  campaignId?: ['string',
  'null'],
  publisherPlatform?: ['string',
  'null'] enum=["facebook",
  "instagram",
  null],
  isOrganic?: boolean,
  createdTime?: ['string',
  'null'],
  fields?: ['object',
  'null'],
  fieldData?: array of object,
  consents?: AdLeadConsents,
  contentNotRetained?: boolean,
  status?: string enum=["new",
  "contacted",
  "unreachable",
  "qualified",
  "converted",
  "disqualified"],
  statusChangedAt?: ['string',
  'null'] format="date-time",
  value?: ['number',
  'null'],
  currency?: ['string',
  'null'],
  contactId?: ['string',
  'null'],
  firstContactedAt?: ['string',
  'null'] format="date-time",
  conversationId?: ['string',
  'null'],
  webhookDeliveredAt?: ['string',
  'null'] format="date-time",
  attribution?: {clickIds?: object,
  utm?: object,
  visitorId?: string,
  sourceUrl?: string,
  siteId?: string}}
```

## AdLeadConsent

```text
zernio-python/openapi.yaml:5929
{checkboxKey: string,
  isChecked: boolean}
```

## AdLeadConsents

```text
zernio-python/openapi.yaml:5936
array of AdLeadConsent
```

## AdMetricRow

```text
zernio-python/openapi.yaml:4310
{adId: string,
  name: string,
  platform: string,
  status: string,
  currency: ['string',
  'null'],
  summary: {spend: number,
  impressions: number,
  reach: number,
  clicks: number,
  engagement: number,
  ctr: number,
  cpc: number,
  cpm: number,
  conversions: number,
  allConversions: number,
  costPerConversion: number,
  actions: object,
  actionValues: object,
  purchaseValue: number,
  roas: number,
  costPerAction: object,
  outboundClicks: number,
  outboundClicksCtr: number,
  inlineLinkClicks: number,
  inlineLinkClickCtr: number,
  uniqueClicks: number,
  uniqueCtr: number,
  funnel: object,
  engagementBreakdown: object,
  videoPlayActions: number,
  video30SecWatchedActions: number,
  videoThruplayWatchedActions: number,
  videoP25WatchedActions: number,
  videoP50WatchedActions: number,
  videoP75WatchedActions: number,
  videoP95WatchedActions: number,
  videoP100WatchedActions: number,
  videoAvgTimeWatchedActions: number,
  video2SecWatchedActions: number,
  video6SecWatchedActions: number,
  video6SecFocusedViews: number,
  costPerThruplay: number,
  lastSyncedAt: ['string',
  'null'],
  qualityRanking?: string,
  engagementRateRanking?: string,
  conversionRateRanking?: string,
  videoTotalWatchTime?: number},
  daily?: array of {spend: number,
  impressions: number,
  reach: number,
  clicks: number,
  engagement: number,
  ctr: number,
  cpc: number,
  cpm: number,
  conversions: number,
  allConversions: number,
  costPerConversion: number,
  actions: object,
  actionValues: object,
  purchaseValue: number,
  roas: number,
  costPerAction: object,
  outboundClicks: number,
  outboundClicksCtr?: number,
  inlineLinkClicks: number,
  inlineLinkClickCtr?: number,
  uniqueClicks: number,
  uniqueCtr?: number,
  funnel: object,
  engagementBreakdown: object,
  videoPlayActions: number,
  video30SecWatchedActions: number,
  videoThruplayWatchedActions: number,
  videoP25WatchedActions: number,
  videoP50WatchedActions: number,
  videoP75WatchedActions: number,
  videoP95WatchedActions: number,
  videoP100WatchedActions: number,
  videoAvgTimeWatchedActions?: number,
  video2SecWatchedActions: number,
  video6SecWatchedActions: number,
  video6SecFocusedViews: number,
  costPerThruplay: number,
  date: string,
  qualityRanking?: string,
  engagementRateRanking?: string,
  conversionRateRanking?: string},
  breakdowns?: object,
  unsupportedBreakdowns?: array of string,
  breakdownHints?: object,
  breakdownsRange?: any,
  breakdownErrors?: array of any,
  breakdownDroppedMetrics?: object}
```

## AdMetrics

```text
zernio-python/openapi.yaml:24093
{spend?: number,
  impressions?: integer,
  reach?: integer,
  clicks?: integer,
  ctr?: number,
  cpc?: number,
  cpm?: number,
  engagement?: integer,
  conversions?: number,
  allConversions?: number,
  costPerConversion?: number,
  actions?: object,
  actionValues?: object,
  purchaseValue?: number,
  roas?: number,
  costPerAction?: object,
  outboundClicks?: integer,
  outboundClicksCtr?: number,
  inlineLinkClicks?: integer,
  inlineLinkClickCtr?: number,
  uniqueClicks?: integer,
  uniqueCtr?: number,
  videoPlayActions?: integer,
  video30SecWatchedActions?: integer,
  videoThruplayWatchedActions?: integer,
  videoP25WatchedActions?: integer,
  videoP50WatchedActions?: integer,
  videoP75WatchedActions?: integer,
  videoP95WatchedActions?: integer,
  videoP100WatchedActions?: integer,
  video2SecWatchedActions?: integer,
  video6SecWatchedActions?: integer,
  video6SecFocusedViews?: integer,
  videoAvgTimeWatchedActions?: number,
  costPerThruplay?: number,
  funnel?: AdFunnelCounts,
  engagementBreakdown?: AdEngagementCounts,
  videoTotalWatchTime?: number,
  qualityRanking?: string,
  engagementRateRanking?: string,
  conversionRateRanking?: string,
  lastSyncedAt?: ['string',
  'null'] format="date-time"}
```

## AdMetricsResponse

```text
zernio-python/openapi.yaml:4629
{data: array of AdMetricRow,
  meta: allOf({fromDate: ['string',
  'null'],
  toDate: ['string',
  'null'],
  backfillPending: boolean,
  missingIds: array of string},
  MetricsFreshness)}
```

## AdNegativeKeywordList

```text
zernio-python/openapi.yaml:23857
{id?: string,
  resourceName?: string,
  name?: string,
  memberCount?: integer,
  referenceCount?: integer}
```

## AdNegativeKeywordListKeyword

```text
zernio-python/openapi.yaml:23876
{criterionId?: string,
  text?: string,
  matchType?: string enum=["broad",
  "phrase",
  "exact"]}
```

## AdPromotedObject

```text
zernio-python/openapi.yaml:24636
{pixelId?: string,
  customEventType?: string,
  customEventStr?: string,
  pageId?: string,
  applicationId?: string,
  objectStoreUrl?: string format="uri",
  customConversionId?: string,
  productCatalogId?: string,
  productSetId?: string,
  offlineConversionDataSetId?: string,
  whatsappPhoneNumber?: string}
```

## AdReviewStatus

```text
zernio-python/openapi.yaml:24347
string enum=["in_review",
  "approved",
  "rejected",
  "with_issues"]
```

## AdRule

```text
zernio-python/openapi.yaml:29087
{id: string,
  name: string,
  accountId: string,
  platform: string,
  adAccountId: string,
  level: AdRuleLevel,
  campaignIds: array of string,
  filters: AdRuleFilters,
  groups: AdRuleGroups,
  lifecycle: oneOf(AdRuleLifecycle,
  null),
  conditions: AdRuleConditions,
  actions: AdRuleActions,
  schedule: AdRuleSchedule,
  cooldownMinutes: integer,
  enabled: boolean,
  lastRunAt: ['string',
  'null'] format="date-time",
  nextRunAt: ['string',
  'null'] format="date-time",
  createdAt: string format="date-time",
  updatedAt: string format="date-time"}
```

## AdRuleAction

```text
zernio-python/openapi.yaml:27000
oneOf({type: string enum=["notify"],
  send?: array of oneOf({accountId: string,
  channelId?: string maxLength=64},
  {accountId: string,
  to: string format="email"}) minItems=1 maxItems=5},
  {type: string enum=["pause"],
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["activate"],
  includeManuallyPaused?: boolean,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["duplicate"],
  status?: string enum=["paused",
  "active"],
  renameSuffix?: string maxLength=50,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["adjust_bid"],
  amount?: number,
  direction?: string enum=["increase",
  "decrease"],
  percent?: integer minimum=1 maximum=100,
  limit?: number,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["adjust_target"],
  target: string enum=["cpa",
  "roas"],
  amount?: number,
  direction?: string enum=["increase",
  "decrease"],
  percent?: integer minimum=1 maximum=100,
  limit?: number,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["reallocate_budget"],
  metric: string,
  window: string,
  best?: string enum=["highest",
  "lowest"],
  from: {count: integer minimum=1 maximum=10},
  to: {count: integer minimum=1 maximum=10},
  percent?: integer minimum=1 maximum=90,
  amount?: number,
  minBudget?: number,
  maxBudget?: number,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["edit_name"],
  add?: string minLength=1 maxLength=50,
  at?: string enum=["start",
  "end"],
  remove?: string minLength=1 maxLength=50,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["adjust_budget"],
  amount: number,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100},
  {type: string enum=["adjust_budget"],
  direction: string enum=["increase",
  "decrease"],
  percent: integer minimum=1 maximum=100,
  limit: number,
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100})
```

## AdRuleActions

```text
zernio-python/openapi.yaml:27114
array of AdRuleAction minItems=1
```

## AdRuleActivityEntry

```text
zernio-python/openapi.yaml:29242
{id: string,
  ranAt: string format="date-time",
  ruleId: string,
  ruleName: string,
  platform: string,
  accountId: string,
  adAccountId: string,
  level: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  objectId: string,
  objectName: ['string',
  'null'],
  type: string enum=["pause",
  "activate",
  "adjust_budget",
  "adjust_bid",
  "adjust_target",
  "reallocate_budget",
  "duplicate",
  "edit_name"],
  status: string enum=["done",
  "skipped",
  "failed"],
  reason: ['string',
  'null'],
  previousDailyBudget: ['number',
  'null'],
  newDailyBudget: ['number',
  'null'],
  previousName: ['string',
  'null'],
  newName: ['string',
  'null'],
  previousBidAmount: ['number',
  'null'],
  newBidAmount: ['number',
  'null'],
  targetMetric: ['string',
  'null'] enum=["cpa",
  "roas",
  null],
  previousTarget: ['number',
  'null'],
  newTarget: ['number',
  'null'],
  currency: ['string',
  'null']}
```

## AdRuleAutomationCheck

```text
zernio-python/openapi.yaml:28203
{id: string,
  automationId: string,
  checkedAt: string format="date-time",
  outcome: string enum=["triggered",
  "cooldown",
  "daily_limit",
  "no_match",
  "failed",
  "paused"],
  evaluated: integer,
  subjects: array of {subject?: {id?: string,
  name?: string,
  campaignId?: ['string',
  'null']},
  matched?: boolean,
  conditions?: array of object},
  actions: array of allOf(AutomationActionResult,
  {subjectId?: string}),
  notification: {status?: string enum=["done",
  "failed"],
  reason?: string},
  error: ['string',
  'null']}
```

## AdRuleAutomationDefinition

```text
zernio-python/openapi.yaml:27714
{name: string minLength=1 maxLength=200,
  status?: string enum=["active",
  "paused"] default="paused",
  trigger: AutomationScheduleTrigger,
  subjects: AutomationSubjects,
  conditions: AdRuleConditions,
  alert?: AutomationAlert,
  steps: array of AutomationStep minItems=1 maxItems=50,
  limits?: AutomationLimits}
```

## AdRuleCondition

```text
zernio-python/openapi.yaml:26887
{metric: anyOf(any enum=["spend",
  "impressions",
  "clicks",
  "conversions",
  "ctr",
  "cpc",
  "cpm",
  "cpa",
  "roas",
  "reach",
  "frequency",
  "daily_budget",
  "budget_used",
  "day_of_month",
  "working_day_of_month",
  "search_impression_share",
  "search_budget_lost_impression_share",
  "search_rank_lost_impression_share"],
  any),
  window: anyOf(any enum=["today",
  "yesterday",
  "last_3d",
  "last_7d",
  "last_14d",
  "last_30d",
  "this_month",
  "last_month"],
  any enum=["last_complete_hour",
  "last_3h",
  "today_so_far"],
  any),
  op: string enum=[">",
  ">=",
  "<",
  "<=",
  "top",
  "bottom"],
  value: number minimum=0,
  model?: string enum=["last_click",
  "first_touch",
  "last_non_direct",
  "linear",
  "position_based",
  "time_decay",
  "w_shaped"],
  compareTo?: string,
  of?: string enum=["usual"]}
```

## AdRuleConditionItem

```text
zernio-python/openapi.yaml:26996
oneOf(AdRuleCondition,
  AdRuleConditions)
```

## AdRuleConditions

```text
zernio-python/openapi.yaml:26970
oneOf({all: array of AdRuleConditionItem minItems=1},
  {any: array of AdRuleConditionItem minItems=1})
```

## AdRuleEvaluation

```text
zernio-python/openapi.yaml:29140
{evaluatedAt: string format="date-time",
  today: string format="date",
  timezone: string,
  timezoneAssumed: boolean,
  currency: ['string',
  'null'],
  hourlyThrough?: ['string',
  'null'] format="date-time",
  matched: integer,
  objects: array of AdRuleObjectEvaluation,
  groups?: array of {name: string,
  matched: boolean,
  conditions: array of object,
  campaignIds: array of string}}
```

## AdRuleFilters

```text
zernio-python/openapi.yaml:27150
array of oneOf({field: string enum=["name",
  "campaign_name",
  "adset_name",
  "goal"],
  op: string enum=["contains",
  "not_contains",
  "equals",
  "not_equals",
  "starts_with"],
  value: string minLength=1 maxLength=200},
  {field: string enum=["campaign_id",
  "adset_id",
  "ad_id"],
  op: string enum=["in",
  "not_in"],
  values: array of string minLength=1 maxLength=64 minItems=1 maxItems=100},
  {field: string enum=["budget_level"],
  op: string enum=["equals"],
  value: string enum=["campaign",
  "adset"]},
  {field: string enum=["channel_type"],
  op: string enum=["in",
  "not_in"],
  values: array of string enum=["SEARCH",
  "DISPLAY",
  "SHOPPING",
  "HOTEL",
  "VIDEO",
  "MULTI_CHANNEL",
  "LOCAL",
  "SMART",
  "PERFORMANCE_MAX",
  "LOCAL_SERVICES",
  "TRAVEL",
  "DEMAND_GEN"] minItems=1 maxItems=12},
  {field: string enum=["days_live"],
  op: string enum=[">=",
  "<"],
  value: integer minimum=0 maximum=3650},
  {field: string enum=["days_since_change"],
  change: string enum=["budget",
  "bidding",
  "status",
  "goal"],
  op: string enum=[">=",
  "<"],
  value: integer minimum=1 maximum=27},
  {field: string enum=["match_type"],
  op: string enum=["in",
  "not_in"],
  values: array of string enum=["EXACT",
  "PHRASE",
  "BROAD"] minItems=1 maxItems=3},
  {field: string enum=["search_term_status"],
  op: string enum=["in",
  "not_in"],
  values: array of string enum=["ADDED",
  "EXCLUDED",
  "ADDED_EXCLUDED",
  "NONE"] minItems=1 maxItems=4},
  {field: string enum=["blocked_by_negative"],
  op: string enum=["equals"],
  value: boolean}) maxItems=10
```

## AdRuleGroups

```text
zernio-python/openapi.yaml:27129
array of {name: string minLength=1 maxLength=60,
  filters: AdRuleFilters} minItems=1 maxItems=20
```

## AdRuleLevel

```text
zernio-python/openapi.yaml:26872
string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"]
```

## AdRuleLifecycle

```text
zernio-python/openapi.yaml:27119
{confirmChecks?: integer minimum=1 maximum=5,
  hold?: allOf(AdRuleConditions),
  critical?: allOf(AdRuleConditions)}
```

## AdRuleObjectEvaluation

```text
zernio-python/openapi.yaml:29110
{id: string,
  name: string,
  campaignId: ['string',
  'null'],
  campaignName?: ['string',
  'null'],
  matched: boolean,
  group?: string,
  conditions: array of allOf(AdRuleCondition,
  {actual: ['number',
  'null'],
  met: boolean}),
  readings?: array of {metric: string,
  window: string,
  actual: ['number',
  'null']}}
```

## AdRuleRun

```text
zernio-python/openapi.yaml:29166
{id: string,
  ranAt: string format="date-time",
  outcome: string enum=["triggered",
  "cooldown",
  "daily_limit",
  "no_match",
  "failed",
  "paused"],
  objectsEvaluated: integer,
  actedObjectIds: array of string,
  evaluation: {unreadObjects?: integer,
  rule?: {name?: string,
  profileId?: string,
  accountId?: string,
  platform?: string,
  platformAdAccountId?: string,
  level?: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"]},
  today?: string format="date",
  timezone?: string,
  timezoneAssumed?: boolean,
  currency?: ['string',
  'null'],
  hourlyThrough?: ['string',
  'null'] format="date-time",
  matched?: array of AdRuleObjectEvaluation,
  matchedTotal?: integer,
  actions?: array of {objectId: string,
  type: string enum=["pause",
  "activate",
  "adjust_budget",
  "adjust_bid",
  "adjust_target",
  "reallocate_budget",
  "duplicate",
  "edit_name"],
  status: string enum=["done",
  "skipped",
  "failed"],
  reason?: string,
  previousDailyBudget?: number,
  newDailyBudget?: number,
  previousName?: string,
  newName?: string,
  previousBidAmount?: number,
  newBidAmount?: number,
  targetMetric?: string enum=["cpa",
  "roas"],
  previousTarget?: number,
  newTarget?: number},
  notification?: {status: string enum=["done",
  "failed"],
  reason?: string}},
  error: ['string',
  'null']}
```

## AdRuleSchedule

```text
zernio-python/openapi.yaml:27237
{everyMinutes?: ['integer',
  'null'] enum=[15,
  30,
  60,
  180,
  360,
  720,
  1440,
  null],
  times?: array of {days: array of string enum=["mon",
  "tue",
  "wed",
  "thu",
  "fri",
  "sat",
  "sun"] minItems=1 maxItems=7,
  at: string} minItems=1 maxItems=24,
  startsAt?: ['string',
  'null'] format="date-time",
  endsAt?: ['string',
  'null'] format="date-time",
  quietHours?: {from: string,
  to: string}}
```

## AdScheduleWindow

```text
zernio-python/openapi.yaml:29337
{criterionId?: string,
  resourceName?: string,
  dayOfWeek?: string enum=["MONDAY",
  "TUESDAY",
  "WEDNESDAY",
  "THURSDAY",
  "FRIDAY",
  "SATURDAY",
  "SUNDAY"],
  startHour?: integer minimum=0 maximum=23,
  startMinute?: integer enum=[0,
  15,
  30,
  45],
  endHour?: integer minimum=0 maximum=24,
  endMinute?: integer enum=[0,
  15,
  30,
  45],
  bidModifier?: ['number',
  'null']}
```

## AdSetMetricRow

```text
zernio-python/openapi.yaml:4739
{platform: string,
  adAccountId: string,
  campaignId: ['string',
  'null'],
  adSetId: string,
  name: ['string',
  'null'],
  currency: ['string',
  'null'],
  metrics: allOf(AdMetrics),
  daily?: array of allOf(AdMetrics,
  {date: string format="date"}),
  lastSyncedAt: ['string',
  'null']}
```

## AdSetMetricsResponse

```text
zernio-python/openapi.yaml:4785
{data: array of AdSetMetricRow,
  pagination: MetricsPagination,
  meta: allOf({fromDate: string,
  toDate: string,
  missingIds?: array of string},
  MetricsFreshness)}
```

## AdStatus

```text
zernio-python/openapi.yaml:24340
string enum=["active",
  "paused",
  "pending_review",
  "rejected",
  "completed",
  "cancelled",
  "error"]
```

## AdTracking

```text
zernio-python/openapi.yaml:6794
{pixelId?: string,
  urlTags?: array of {key: string,
  value: string},
  zernioTag?: boolean}
```

## AdTreeAdSet

```text
zernio-python/openapi.yaml:26415
{platformAdSetId?: string,
  adSetName?: string,
  status?: allOf(AdStatus),
  schedule?: {startDate?: string format="date-time",
  endDate?: string format="date-time"},
  createdTime?: ['string',
  'null'] format="date-time",
  adCount?: integer,
  isSmartPlus?: boolean,
  budget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"],
  daily?: number,
  lifetime?: number,
  pacing?: string},
  adSetBudget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"],
  daily?: number,
  lifetime?: number,
  pacing?: string},
  metrics?: AdMetrics,
  previousMetrics?: allOf(AdMetrics),
  optimizationGoal?: ['string',
  'null'],
  bidStrategy?: anyOf(BidStrategy,
  null),
  bidAmount?: ['number',
  'null'],
  roasAverageFloor?: ['number',
  'null'],
  costType?: ['string',
  'null'],
  servingStatuses?: array of string,
  learningStatus?: ['string',
  'null'] enum=["LEARNING",
  "SUCCESS",
  "FAIL",
  null],
  promotedObject?: {custom_event_type?: string,
  pixel_id?: string,
  page_id?: string},
  destinationType?: ['string',
  'null'],
  attributionSpec?: array of {eventType?: string enum=["CLICK_THROUGH",
  "VIEW_THROUGH",
  "ENGAGED_VIDEO_VIEW"],
  windowDays?: integer enum=[1,
  7,
  28]},
  regionalRegulatedCategories?: array of string,
  regionalRegulationIdentities?: ['object',
  'null'],
  ads?: array of allOf(Ad,
  {previousMetrics?: allOf(AdMetrics),
  daily?: array of AdDailyMetrics}),
  daily?: array of AdDailyMetrics}
```

## AdTreeCampaign

```text
zernio-python/openapi.yaml:26538
{results?: object,
  resultStates?: object,
  platformCampaignId?: string,
  platform?: string enum=["facebook",
  "instagram",
  "tiktok",
  "linkedin",
  "pinterest",
  "google",
  "twitter",
  "openai",
  "reddit",
  "microsoft",
  "amazon"],
  campaignName?: string,
  createdTime?: ['string',
  'null'] format="date-time",
  status?: allOf(AdStatus),
  schedule?: {startDate?: string format="date-time",
  endDate?: string format="date-time"},
  reviewStatus?: anyOf(AdReviewStatus,
  null),
  platformCampaignStatus?: ['string',
  'null'],
  campaignIssuesInfo?: array of object,
  adCount?: integer,
  adSetCount?: integer,
  budget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"]},
  campaignBudget?: {amount?: number,
  type?: string enum=["daily",
  "lifetime"]},
  budgetLevel?: ['string',
  'null'] enum=["campaign",
  "adset"],
  isBudgetScheduleEnabled?: boolean default=false,
  currency?: ['string',
  'null'],
  metrics?: AdMetrics,
  previousMetrics?: allOf(AdMetrics),
  platformAdAccountId?: string,
  platformAdAccountName?: ['string',
  'null'],
  accountId?: string,
  profileId?: string,
  isSmartPlus?: boolean,
  advertisingChannelType?: ['string',
  'null'],
  platformObjective?: ['string',
  'null'],
  optimizationGoal?: anyOf(string,
  array of string),
  bidStrategy?: anyOf(BidStrategy,
  null),
  bidAmount?: ['number',
  'null'],
  roasAverageFloor?: ['number',
  'null'],
  promotedObject?: {custom_event_type?: string,
  pixel_id?: string,
  page_id?: string},
  specialAdCategories?: array of string,
  adSets?: array of AdTreeAdSet,
  daily?: array of AdDailyMetrics}
```

## AdTreeResponse

```text
zernio-python/openapi.yaml:23729
{campaigns?: array of AdTreeCampaign,
  pagination?: Pagination,
  syncedAt?: ['string',
  'null'] format="date-time",
  previousRange?: {fromDate?: string format="date",
  toDate?: string format="date"},
  resultMetrics?: array of CampaignResultMetric,
  backfillPending?: boolean,
  depth?: string enum=["campaign",
  "adset",
  "ad"],
  depthNote?: string}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · iMessage](94-imessage.md)

Next · [Version 1 models · AdValidationResult to AutomationCheck](111-models.md)
