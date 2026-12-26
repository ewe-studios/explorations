# Version 1 models · AdValidationResult to AutomationCheck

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

## AdValidationResult

```text
zernio-python/openapi.yaml:2582
{validateOnly: boolean,
  results: array of {node: string enum=["campaign",
  "adSet",
  "creative",
  "ad"],
  status: string enum=["validated",
  "skipped",
  "unverified"],
  reason?: string},
  message: string}
```

## AdWithIssues

```text
zernio-python/openapi.yaml:25922
allOf(Ad,
  AdIssues)
```

## AdWriteValidation

```text
zernio-python/openapi.yaml:28913
{validateOnly: boolean,
  results: array of AdWriteValidationResult,
  message: string}
```

## AdWriteValidationResult

```text
zernio-python/openapi.yaml:28907
{node: string enum=["adSet",
  "ad",
  "creative"],
  status: string enum=["validated"]}
```

## AdsAlert

```text
zernio-python/openapi.yaml:23702
{id?: string,
  kind?: string enum=["ad_rejected",
  "delivery_issue",
  "payment",
  "budget_limited",
  "spend_no_results",
  "connection_lost",
  "sync_failing"],
  severity?: string enum=["error",
  "warning",
  "info"],
  title?: string,
  message?: string,
  platform?: string,
  platformAdAccountId?: string,
  entity?: {level?: string enum=["ad_account",
  "campaign",
  "ad_set",
  "ad"],
  id?: string,
  name?: ['string',
  'null']},
  adId?: string,
  accountId?: string,
  currency?: ['string',
  'null'],
  detectedAt?: string format="date-time",
  fix?: {label?: string,
  url?: string format="uri-reference"},
  dismissed?: boolean}
```

## AdsListResponse

```text
zernio-python/openapi.yaml:23692
{ads?: array of AdWithIssues,
  pagination?: Pagination,
  backfillPending?: boolean}
```

## AdsPerformanceResponse

```text
zernio-python/openapi.yaml:23757
{ads: array of {adId?: string,
  platformAdId?: ['string',
  'null'],
  platform?: string,
  name?: string,
  status?: ['string',
  'null'],
  campaignName?: ['string',
  'null'],
  adSetName?: ['string',
  'null'],
  currency?: ['string',
  'null'],
  creative?: {type?: ['string',
  'null'] enum=["image",
  "video",
  "carousel",
  "document",
  "text",
  null],
  thumbnailUrl?: ['string',
  'null'],
  headline?: ['string',
  'null'],
  body?: ['string',
  'null'],
  linkUrl?: ['string',
  'null']},
  metrics?: {spend?: number,
  impressions?: integer,
  reach?: integer,
  frequency?: number,
  clicks?: integer,
  ctr?: number,
  conversions?: number,
  costPerConversion?: number,
  purchaseValue?: number,
  roas?: number,
  conversionsByType?: object}}}
```

## AdsTimelineResponse

```text
zernio-python/openapi.yaml:23799
{backfillPending?: boolean,
  previousRows?: array of object,
  previousRange?: {fromDate?: string format="date",
  toDate?: string format="date"},
  rows?: array of {date?: string format="date",
  currency?: ['string',
  'null'],
  adAccountId?: ['string',
  'null'],
  spend?: number,
  impressions?: integer,
  reach?: integer,
  clicks?: integer,
  engagement?: integer,
  ctr?: number,
  cpc?: number,
  cpm?: number,
  conversions?: number,
  allConversions?: number,
  conversionsByType?: object,
  costPerConversion?: number,
  actions?: object,
  actionValues?: object,
  purchaseValue?: number,
  roas?: number}}
```

## AmazonAdsCampaignPlatformData

```text
zernio-python/openapi.yaml:19248
oneOf(AmazonSponsoredProductsCampaignData,
  AmazonSponsoredBrandsCampaignData,
  AmazonSponsoredDisplayCampaignData)
```

## AmazonAdsPlatformData

```text
zernio-python/openapi.yaml:19446
oneOf(AmazonSponsoredProductsAdData,
  AmazonSponsoredBrandsAdData,
  AmazonSponsoredDisplayAdData)
```

## AmazonAdvertisedProducts

```text
zernio-python/openapi.yaml:19263
{asins?: array of string minItems=1 maxItems=100,
  skus?: array of string minItems=1 maxItems=100}
```

## AmazonAutoTargetGroup

```text
zernio-python/openapi.yaml:19312
{enabled?: boolean,
  bid?: number}
```

## AmazonSponsoredBrandsAdData

```text
zernio-python/openapi.yaml:19317
allOf(AmazonSponsoredBrandsCampaignData,
  {ad?: oneOf({format: string enum=["manualCollection"],
  brandName: string maxLength=30,
  brandLogoAssetId?: string,
  title?: string maxLength=32,
  asins: array of string minItems=3 maxItems=10,
  landingPage?: {pageType: string enum=["PRODUCT_LIST",
  "STORE"],
  url?: string format="uri"}},
  {format: string enum=["storeSpotlight"],
  brandName: string maxLength=30,
  brandLogoAssetId?: string,
  headline?: string maxLength=50,
  storeUrl: string format="uri",
  subpages: array of {pageTitle: string,
  asin: string,
  url: string format="uri"} minItems=3 maxItems=3},
  {format: string enum=["video"],
  videoAssetId: string,
  asin: string,
  brandName?: string maxLength=30,
  brandLogoAssetId?: string,
  headline?: string maxLength=50}),
  defaultBid?: number,
  productTargets?: array of {expressions: array of {type: string enum=["asinSameAs",
  "asinCategorySameAs",
  "asinBrandSameAs",
  "asinPriceLessThan",
  "asinPriceBetween",
  "asinPriceGreaterThan",
  "asinReviewRatingLessThan",
  "asinReviewRatingBetween",
  "asinReviewRatingGreaterThan"],
  value: string} minItems=1,
  bid?: number} minItems=1 maxItems=100,
  negativeProductTargets?: array of {type: string enum=["asinSameAs",
  "asinBrandSameAs"],
  value: string} minItems=1 maxItems=100})
```

## AmazonSponsoredBrandsCampaignData

```text
zernio-python/openapi.yaml:19188
{adProduct: string enum=["SPONSORED_BRANDS"],
  brandEntityId?: string,
  bidOptimization?: boolean default=true,
  placementAdjustments?: array of {placement: string enum=["TOP_OF_SEARCH",
  "DETAIL_PAGE",
  "HOME",
  "OTHER"],
  percentage: integer minimum=-99 maximum=900} minItems=1 maxItems=3,
  portfolioId?: string}
```

## AmazonSponsoredDisplayAdData

```text
zernio-python/openapi.yaml:19396
allOf(AmazonSponsoredDisplayCampaignData,
  AmazonAdvertisedProducts,
  {defaultBid?: number,
  targets?: array of {expression: array of {type: string,
  value?: anyOf(string,
  array of {type: nested object,
  value?: nested object})} minItems=1,
  bid?: number} minItems=1 maxItems=200,
  negativeTargets?: array of {type: string enum=["asinSameAs",
  "asinBrandSameAs"],
  value: string} minItems=1 maxItems=100})
```

## AmazonSponsoredDisplayCampaignData

```text
zernio-python/openapi.yaml:19207
{adProduct: string enum=["SPONSORED_DISPLAY"],
  tactic?: string enum=["T00020",
  "T00030"],
  portfolioId?: string}
```

## AmazonSponsoredProductsAdData

```text
zernio-python/openapi.yaml:19268
allOf(AmazonSponsoredProductsCampaignData,
  AmazonAdvertisedProducts,
  {defaultBid?: number,
  productTargets?: array of {expression: array of {type: string enum=["ASIN_SAME_AS",
  "ASIN_CATEGORY_SAME_AS",
  "ASIN_BRAND_SAME_AS",
  "ASIN_PRICE_LESS_THAN",
  "ASIN_PRICE_GREATER_THAN",
  "ASIN_PRICE_BETWEEN",
  "ASIN_REVIEW_RATING_LESS_THAN",
  "ASIN_REVIEW_RATING_GREATER_THAN",
  "ASIN_REVIEW_RATING_BETWEEN",
  "ASIN_IS_PRIME_SHIPPING_ELIGIBLE",
  "ASIN_AGE_RANGE_SAME_AS",
  "ASIN_GENRE_SAME_AS",
  "ASIN_EXPANDED_FROM"],
  value?: string} minItems=1,
  bid?: number} minItems=1 maxItems=1000,
  negativeProductTargets?: array of {type: string enum=["ASIN_SAME_AS",
  "ASIN_BRAND_SAME_AS"],
  value: string} minItems=1 maxItems=1000,
  autoTargeting?: {closeMatch?: AmazonAutoTargetGroup,
  looseMatch?: AmazonAutoTargetGroup,
  substitutes?: AmazonAutoTargetGroup,
  complements?: AmazonAutoTargetGroup}})
```

## AmazonSponsoredProductsCampaignData

```text
zernio-python/openapi.yaml:19169
{adProduct: string enum=["SPONSORED_PRODUCTS"],
  targetingType?: string enum=["MANUAL",
  "AUTO"],
  biddingStrategy?: string enum=["LEGACY_FOR_SALES",
  "AUTO_FOR_SALES",
  "MANUAL"] default="LEGACY_FOR_SALES",
  placementBidding?: array of {placement: string enum=["PLACEMENT_TOP",
  "PLACEMENT_PRODUCT_PAGE",
  "PLACEMENT_REST_OF_SEARCH"],
  percentage: integer minimum=0 maximum=900} minItems=1 maxItems=3,
  portfolioId?: string}
```

## AnalyticsDashboardFollowers

```text
zernio-python/openapi.yaml:6182
{current?: integer,
  gained?: integer,
  byAccount?: array of {accountId?: string,
  platform?: string,
  current?: integer,
  gained?: integer}}
```

## AnalyticsDashboardPost

```text
zernio-python/openapi.yaml:6196
{postId?: string,
  platform?: string,
  publishedAt?: string format="date-time",
  metrics?: {impressions?: integer,
  reach?: integer,
  likes?: integer,
  comments?: integer,
  shares?: integer,
  saves?: integer,
  clicks?: integer,
  views?: integer,
  engagementRate?: number}}
```

## AnalyticsDashboardTotals

```text
zernio-python/openapi.yaml:6168
{impressions?: integer,
  reach?: integer,
  likes?: integer,
  comments?: integer,
  shares?: integer,
  saves?: integer,
  clicks?: integer,
  views?: integer,
  engagementRate?: number}
```

## AnalyticsDeltaEntry

```text
zernio-python/openapi.yaml:23020
{postId: string,
  accountId: string,
  profileId: string,
  platform: string,
  platformPostId: string,
  publishedAt: string format="date-time",
  syncedAt: string format="date-time",
  isDeleted: boolean,
  metrics: {impressions: integer,
  reach: integer,
  likes: integer,
  comments: integer,
  shares: integer,
  saves: integer,
  sends: integer,
  clicks: integer,
  views: integer,
  follows: integer,
  igReelsAvgWatchTime: integer,
  igReelsVideoViewTotalTime: integer,
  reposts: integer,
  reelsSkipRate: number,
  completionRate: number,
  profileViews: integer,
  websiteClicks: integer,
  impressionSources: object,
  audienceTypes: object,
  audienceCountries: object,
  replays?: integer,
  retentionCurve?: object}}
```

## AnalyticsDeltaResponse

```text
zernio-python/openapi.yaml:23084
{data: array of AnalyticsDeltaEntry,
  nextCursor: string,
  hasMore: boolean}
```

## AnalyticsListResponse

```text
zernio-python/openapi.yaml:22935
{overview?: AnalyticsOverview,
  posts?: array of {_id?: string,
  latePostId?: ['string',
  'null'],
  content?: ['string',
  'null'],
  contentNotRetained?: boolean,
  scheduledFor?: string format="date-time",
  publishedAt?: string format="date-time",
  status?: string,
  analytics?: PostAnalytics,
  platforms?: array of PlatformAnalytics,
  platform?: string,
  platformPostUrl?: string format="uri",
  isExternal?: boolean,
  isAd?: boolean,
  profileId?: ['string',
  'null'],
  thumbnailUrl?: ['string',
  'null'] format="uri",
  mediaType?: string enum=["image",
  "video",
  "gif",
  "document",
  "carousel",
  "text"],
  mediaItems?: array of {type?: string enum=["image",
  "video"],
  url?: ['string',
  'null'] format="uri",
  thumbnail?: ['string',
  'null'] format="uri",
  altText?: string},
  mediaProductType?: string,
  isAiGenerated?: boolean,
  isSharedToFeed?: boolean,
  mediaAudioType?: string,
  upcomingStartAt?: string format="date-time"},
  pagination?: Pagination,
  accounts?: array of SocialAccount,
  hasAnalyticsAccess?: boolean,
  analyticsOff?: array of AnalyticsOffAccount}
```

## AnalyticsOff

```text
zernio-python/openapi.yaml:22825
{code: string enum=["X_ANALYTICS_NOT_ENABLED",
  "X_ANALYTICS_PAUSED",
  "PAYMENT_REQUIRED"],
  message: string}
```

## AnalyticsOffAccount

```text
zernio-python/openapi.yaml:22840
allOf({accountId: string},
  AnalyticsOff)
```

## AnalyticsOverview

```text
zernio-python/openapi.yaml:22847
{totalPosts?: integer,
  publishedPosts?: integer,
  scheduledPosts?: integer,
  lastSync?: ['string',
  'null'] format="date-time",
  dataStaleness?: {staleAccountCount?: integer,
  syncTriggered?: boolean}}
```

## AnalyticsShareCard

```text
zernio-python/openapi.yaml:2472
{subject: oneOf({kind: string enum=["account"],
  platform: string,
  username: string,
  displayName: ['string',
  'null']},
  {kind: string enum=["workspace"],
  name: ['string',
  'null'],
  accountCount: integer,
  platforms: array of {platform: string,
  exposure: {metric: string enum=["views",
  "impressions"],
  value: integer},
  followersGained: integer,
  postsPublished: integer,
  engagementRate: number}}),
  period: {fromDate: string format="date",
  toDate: string format="date"},
  exposure: {metric: string enum=["views",
  "impressions",
  "mixed"],
  value: integer},
  followers: {total: integer,
  gained: integer},
  engagementRate: number,
  interactions: {reach: integer,
  likes: integer,
  comments: integer,
  shares: integer,
  saves: integer,
  clicks: integer},
  postsPublished: integer,
  topPost: oneOf(null,
  {platform: string,
  thumbnailUrl: ['string',
  'null'],
  views: integer,
  publishedAt: string format="date-time"}),
  dataAsOf: ['string',
  'null'] format="date-time"}
```

## AnalyticsSinglePostResponse

```text
zernio-python/openapi.yaml:22859
{postId?: string,
  latePostId?: ['string',
  'null'],
  status?: string enum=["published",
  "failed",
  "partial",
  "scheduled",
  "publishing",
  "draft",
  "cancelled"],
  content?: ['string',
  'null'],
  contentNotRetained?: boolean,
  scheduledFor?: string format="date-time",
  publishedAt?: ['string',
  'null'] format="date-time",
  analytics?: PostAnalytics,
  platformAnalytics?: array of PlatformAnalytics,
  platform?: string,
  platformPostUrl?: ['string',
  'null'] format="uri",
  isExternal?: boolean,
  syncStatus?: string enum=["synced",
  "pending",
  "partial",
  "unavailable"],
  message?: ['string',
  'null'],
  analyticsOff?: array of AnalyticsOffAccount,
  thumbnailUrl?: ['string',
  'null'] format="uri",
  mediaType?: ['string',
  'null'] enum=["image",
  "video",
  "carousel",
  "text"],
  mediaItems?: array of {type?: string enum=["image",
  "video"],
  url?: ['string',
  'null'] format="uri",
  thumbnail?: ['string',
  'null'] format="uri",
  altText?: string,
  mediaStatus?: string enum=["available",
  "unavailable"],
  unavailableReason?: string enum=["platform_withheld"]},
  mediaProductType?: string,
  isAiGenerated?: boolean,
  isSharedToFeed?: boolean,
  mediaAudioType?: string,
  upcomingStartAt?: string format="date-time"}
```

## ApiChangelogEntry

```text
zernio-python/openapi.yaml:16808
{id: string,
  type: string enum=["new_feature",
  "breaking_change",
  "improvement",
  "deprecation",
  "minor"],
  impact: ['string',
  'null'] enum=["none",
  "additive",
  "action_required",
  null],
  platforms: array of string,
  title: ['string',
  'null'],
  summary: ['string',
  'null'],
  message: string,
  publishedAt: string format="date-time",
  specVersion: ['string',
  'null'],
  url: string format="uri",
  changes: {endpoints: {added: array of ApiChangelogOperationRef,
  removed: array of ApiChangelogOperationRef,
  modified: array of ApiChangelogOperationRef},
  schemas: {added: array of string,
  removed: array of string,
  modified: array of string}}}
```

## ApiChangelogOperationRef

```text
zernio-python/openapi.yaml:16799
{method: string,
  path: string,
  operationId?: string,
  tags?: array of string,
  xPlatforms?: array of string}
```

## ApiKey

```text
zernio-python/openapi.yaml:22151
{id?: string,
  name?: string,
  keyPreview?: string,
  expiresAt?: string format="date-time",
  createdAt?: string format="date-time",
  key?: string,
  scope?: string enum=["full",
  "profiles"] default="full",
  profileIds?: array of {_id?: string,
  name?: string,
  color?: string},
  canCreateProfiles?: boolean,
  deletedProfileCount?: integer,
  permission?: string enum=["read-write",
  "read"] default="read-write",
  disabledResourceGroups?: array of string enum=["publishing",
  "engagement",
  "messages",
  "contacts",
  "analytics",
  "ads",
  "telephony",
  "accounts",
  "billing",
  "webhooks",
  "commerce",
  "creator_campaigns",
  "money",
  "calendar",
  "files"],
  createdBy?: {id?: string,
  email?: string,
  name?: ['string',
  'null']},
  isActive?: boolean,
  revokedReason?: ['string',
  'null'] enum=["user",
  "left",
  "removed",
  "admin",
  "security",
  null],
  revokedAt?: ['string',
  'null'] format="date-time",
  revokedBy?: {id?: string,
  name?: ['string',
  'null']}}
```

## ApiKeyRateLimitError

```text
zernio-python/openapi.yaml:2567
{error: string,
  details: {currentCount: integer,
  limit: integer,
  retryAfterSeconds: integer,
  scope?: string,
  window?: string}}
```

## AppLovinAdsPlatformData

```text
zernio-python/openapi.yaml:18793
{campaignType?: string enum=["APP",
  "WEB"],
  os?: string enum=["IOS",
  "ANDROID"],
  packageName?: string,
  itunesId?: integer,
  websiteUrl?: string format="uri",
  biddingStrategy?: string enum=["TARGET_GOAL_WITH_CPI_BILLING",
  "AUTO_BIDDING_WITH_CPM_BILLING"],
  goalType?: string enum=["CPI",
  "CPE",
  "CPP",
  "AD_ROAS",
  "CHK_ROAS",
  "BLD_ROAS"],
  goalValue?: number,
  countryGoalValues?: object,
  roasDayTarget?: string enum=["DAY0",
  "DAY7",
  "DAY28"],
  eventTarget?: string,
  countryBudgets?: object,
  tracking?: {method: string enum=["ADJUST",
  "APPSFLYER",
  "APSALAR",
  "BRANCH",
  "KOCHAVA",
  "TENJIN"],
  impressionUrl: string format="uri",
  clickUrl: string format="uri"},
  audienceStrategy?: string enum=["UNIVERSAL",
  "PROSPECTING",
  "DISCOVERY"],
  assets?: array of oneOf({type: string enum=["HOSTED_HTML",
  "VID_LONG_P",
  "VID_SHORT_P",
  "IMG_BANNER",
  "IMG_INTER_P"],
  url: string format="uri"},
  {id: string}) minItems=1 maxItems=40,
  languages?: array of string,
  brandInfo?: {title: string maxLength=25,
  description: string maxLength=75,
  buttonLabel: string maxLength=13,
  buttonColor: string,
  iconUrl: string format="uri"}}
```

## AppleAdsCampaignPlatformData

```text
zernio-python/openapi.yaml:19228
{appId: string,
  frenchBusiness?: boolean,
  invoiceDetail?: AppleAdsInvoiceDetail}
```

## AppleAdsInvoiceDetail

```text
zernio-python/openapi.yaml:19237
{primaryBuyerName: string minLength=1,
  primaryBuyerEmail: string format="email",
  billingEmail: string format="email",
  clientName?: string minLength=1,
  orderNumber?: string minLength=1}
```

## AppleAdsPlatformData

```text
zernio-python/openapi.yaml:19214
{appId?: string,
  defaultBid?: number,
  targetCostPerInstall?: number,
  searchMatch?: boolean,
  devices?: array of string enum=["IPHONE",
  "IPAD"] minItems=1,
  customerType?: string enum=["all",
  "new",
  "returning"],
  productPageId?: string,
  frenchBusiness?: boolean,
  invoiceDetail?: AppleAdsInvoiceDetail}
```

## AudienceUploadUser

```text
zernio-python/openapi.yaml:2627
{email?: string,
  phone?: string,
  firstName?: string,
  lastName?: string,
  birthYear?: string,
  birthMonth?: string,
  birthDay?: string,
  gender?: string,
  city?: string,
  state?: string,
  zip?: string,
  country?: string,
  externalId?: string,
  xHandle?: string,
  region?: string,
  consent?: {adUserData?: string enum=["granted",
  "denied",
  "unspecified"],
  adPersonalization?: string enum=["granted",
  "denied",
  "unspecified"]}}
```

## AuthProviderError

```text
zernio-python/openapi.yaml:10320
{code: string,
  error: string,
  message: ['string',
  'null'],
  errorCodes?: array of integer}
```

## AutoRecharge

```text
zernio-python/openapi.yaml:5834
{enabled: boolean,
  belowCents: integer,
  toCents: integer,
  monthlyLimitCents: ['integer',
  'null'],
  alertBelowCents: ['integer',
  'null'],
  disabledReason: ['string',
  'null'] enum=["payment_failed",
  "charge_error",
  null],
  disabledCause: ['string',
  'null'] enum=["billing_address",
  null],
  retryCount: integer,
  nextRetryAt: ['string',
  'null'] format="date-time",
  monthRechargedCents: integer,
  awaitsFirstPayment: boolean,
  untouchedDefault: boolean}
```

## Automation

```text
zernio-python/openapi.yaml:28094
oneOf(allOf(AdRuleAutomationDefinition,
  AutomationRecord,
  {kind?: string,
  graph?: AutomationGraph,
  timezone: ['string',
  'null'],
  timezoneSource: ['string',
  'null'] enum=["ad_account",
  "default_utc",
  null]}),
  allOf(EventAutomationDefinition,
  AutomationRecord,
  {kind?: string,
  graph?: AutomationGraph}),
  allOf(ScheduledAutomationDefinition,
  AutomationRecord,
  {kind?: string,
  graph?: AutomationGraph}),
  allOf(SequenceAutomationDefinition,
  AutomationRecord,
  {kind?: string,
  graph?: AutomationGraph,
  platform: string,
  enrollments: {total: integer,
  completed: integer,
  exited: integer}}),
  allOf(CommentAutomationDefinition,
  AutomationRecord,
  {kind?: string,
  platform: string,
  readOnly?: boolean,
  stats: {triggered?: integer,
  dmsSent?: integer,
  dmsFailed?: integer}}),
  allOf(FlowAutomationDefinition,
  AutomationRecord,
  {kind?: string,
  platform: string}))
```

## AutomationAction

```text
zernio-python/openapi.yaml:28400
allOf(AutomationActionResult,
  {id: string,
  automationId: string,
  automationName: string,
  checkId: string,
  subject: {kind?: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  id?: string,
  name?: ['string',
  'null']},
  platform: string,
  adAccount: {accountId?: string,
  adAccountId?: string},
  currency: ['string',
  'null'],
  createdAt: string format="date-time"})
```

## AutomationActionResult

```text
zernio-python/openapi.yaml:28183
{step: string,
  type: string enum=["ads.pause",
  "ads.activate",
  "ads.set_budget",
  "ads.duplicate",
  "ads.edit_name",
  "ads.set_bid",
  "ads.set_target",
  "ads.reallocate_budget"],
  status: string enum=["applied",
  "skipped",
  "failed"],
  reason: ['string',
  'null'],
  previous: AutomationChangedValue,
  target: AutomationChangedValue}
```

## AutomationAdAccountControls

```text
zernio-python/openapi.yaml:28691
{accountId: ['string',
  'null'],
  platform: string,
  adAccountId: string,
  paused: boolean,
  pausedAt: ['string',
  'null'] format="date-time",
  dailyRaiseLimit: ['number',
  'null']}
```

## AutomationAdFilter

```text
zernio-python/openapi.yaml:27396
oneOf({field: string enum=["name",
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
  values: array of string maxLength=64 minItems=1 maxItems=100},
  {field: string,
  op: string enum=[">=",
  "<"],
  value: integer minimum=0 maximum=3650},
  {field: string,
  change: string enum=["budget",
  "bidding",
  "status",
  "goal"],
  op: string enum=[">=",
  "<"],
  value: integer minimum=1 maximum=27},
  {field: string,
  op: string,
  value: string enum=["campaign",
  "adset"]},
  {field: string,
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
  {field: string,
  op: string enum=["in",
  "not_in"],
  values: array of string enum=["EXACT",
  "PHRASE",
  "BROAD"] minItems=1 maxItems=3},
  {field: string,
  op: string enum=["in",
  "not_in"],
  values: array of string enum=["ADDED",
  "EXCLUDED",
  "ADDED_EXCLUDED",
  "NONE"] minItems=1 maxItems=4},
  {field: string,
  op: string,
  value: boolean})
```

## AutomationAlert

```text
zernio-python/openapi.yaml:27524
{confirmChecks?: integer minimum=1 maximum=5,
  hold?: AdRuleConditions,
  critical?: AdRuleConditions}
```

## AutomationApproval

```text
zernio-python/openapi.yaml:28722
{id: string,
  automationId: string,
  checkId: string,
  status: string enum=["pending",
  "approved",
  "rejected",
  "expired",
  "cancelled"],
  to: array of string format="email",
  expiresAt: string format="date-time",
  createdAt: string format="date-time",
  decidedBy: {email?: string format="email"},
  decidedAt: ['string',
  'null'] format="date-time",
  canDecide: boolean,
  changes: array of AutomationApprovalChange}
```

## AutomationApprovalChange

```text
zernio-python/openapi.yaml:28760
{actionId: string,
  subject: {kind: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  id: string,
  name: ['string',
  'null']},
  type: string enum=["ads.pause",
  "ads.activate",
  "ads.set_budget",
  "ads.duplicate",
  "ads.edit_name",
  "ads.set_bid",
  "ads.set_target",
  "ads.reallocate_budget"],
  previous: {dailyBudget?: number,
  name?: string,
  bidAmount?: number,
  targetCpa?: number,
  targetRoas?: number,
  status?: string enum=["active",
  "paused"]},
  target: {dailyBudget?: number,
  name?: string,
  bidAmount?: number,
  targetCpa?: number,
  targetRoas?: number,
  status?: string enum=["active",
  "paused"]},
  conditions: array of object,
  status: string enum=["pending",
  "applied",
  "skipped",
  "failed",
  "unknown"],
  reason: ['string',
  'null']}
```

## AutomationApprovalDecision

```text
zernio-python/openapi.yaml:28713
{token?: string minLength=1 maxLength=200}
```

## AutomationApprovalStep

```text
zernio-python/openapi.yaml:27556
{id?: string,
  type: string,
  to: array of string format="email" minItems=1 maxItems=10,
  expiresIn: string}
```

## AutomationBacktest

```text
zernio-python/openapi.yaml:28812
{from: string format="date",
  to: string format="date",
  timezone: string,
  timezoneAssumed: boolean,
  currency: ['string',
  'null'],
  totals: {actions: integer,
  pauses: integer,
  activations: integer,
  budgetRaised: integer,
  budgetLowered: integer,
  budgetChange: number,
  notifications: integer,
  skipped: integer,
  subjects: integer,
  heldBack: integer,
  daysWithActions: integer},
  days: array of AutomationBacktestDay,
  notes: array of {code: string enum=["budget_assumed",
  "results_not_replayed",
  "reach_stored",
  "today_whole_day",
  "pause_history",
  "status_history",
  "no_checks",
  "same_day_numbers",
  "alerts_not_replayed"],
  message: string}}
```

## AutomationBacktestDay

```text
zernio-python/openapi.yaml:28859
{date: string format="date",
  checks: integer,
  evaluated: integer,
  matched: integer,
  heldBack: integer,
  actions: array of {subject: {kind: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  id: string,
  name: string,
  campaignId: ['string',
  'null']},
  group?: string,
  type: string enum=["ads.pause",
  "ads.activate",
  "ads.set_budget",
  "ads.duplicate",
  "ads.edit_name",
  "ads.set_bid",
  "ads.set_target",
  "ads.reallocate_budget",
  "notify.send"],
  budget?: {from: number,
  to: number},
  skipped?: string enum=["budget_unknown",
  "at_limit",
  "already_at_amount"]}}
```

## AutomationBoostStep

```text
zernio-python/openapi.yaml:27681
{id?: string,
  type: string,
  adAccountId: string maxLength=64,
  budget: number,
  days: integer minimum=1 maximum=30,
  goal?: string enum=["engagement",
  "awareness",
  "video_views"] default="engagement",
  countries: array of string minItems=1 maxItems=25}
```

## AutomationChangedValue

```text
zernio-python/openapi.yaml:28194
{dailyBudget?: number,
  name?: string,
  bidAmount?: number,
  targetCpa?: number,
  targetRoas?: number}
```

## AutomationCheck

```text
zernio-python/openapi.yaml:28307
oneOf(AdRuleAutomationCheck,
  EventAutomationCheck,
  ScheduledAutomationCheck,
  CommentAutomationCheck)
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · AccountCursorPagination to AdTreeResponse](110-models.md)

Next · [Version 1 models · AutomationConditionResult to BusinessAgentConnectorInput](112-models.md)
