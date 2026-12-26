# Version 1 models · PayoutBatchItem to RcsAgentProfile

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

## PayoutBatchItem

```text
zernio-python/openapi.yaml:5850
{id: string,
  participantId: string,
  creator: {displayName: string},
  amountCents: integer,
  feeCents: integer,
  totalCents: integer,
  status: string enum=["pending",
  "paid",
  "failed",
  "skipped",
  "refunded"],
  failureReason: ['string',
  'null'],
  transferId: ['string',
  'null'],
  refundedCents: ['integer',
  'null']}
```

## PhoneNumberStockWatch

```text
zernio-python/openapi.yaml:10174
{id: string,
  country: string,
  countryName: string,
  numberType: ['string',
  'null'] enum=["local",
  "mobile",
  "national",
  "toll_free",
  null],
  areaCode?: ['string',
  'null'],
  createdAt: string format="date-time"}
```

## PinPostRequest

```text
zernio-python/openapi.yaml:8323
{platform: string,
  accountId?: string}
```

## PinPostResponse

```text
zernio-python/openapi.yaml:8335
{success?: boolean,
  pinned?: boolean,
  platformPostId?: string,
  message?: string}
```

## PinterestPlatformData

```text
zernio-python/openapi.yaml:19472
{title?: string maxLength=100,
  boardId?: string,
  boardSectionId?: string,
  link?: string format="uri",
  coverImageUrl?: string format="uri",
  coverImageKeyFrameTime?: integer,
  isAiGenerated?: boolean default=false}
```

## PlatformAnalytics

```text
zernio-python/openapi.yaml:22808
{platform?: string,
  status?: string enum=["published",
  "failed"],
  platformPostId?: ['string',
  'null'],
  accountId?: string,
  accountUsername?: ['string',
  'null'],
  analytics?: anyOf(PostAnalytics,
  null),
  syncStatus?: string enum=["synced",
  "pending",
  "unavailable"],
  platformPostUrl?: ['string',
  'null'] format="uri",
  errorMessage?: ['string',
  'null'],
  errorCode?: ['string',
  'null'] enum=["post_not_found",
  "not_post_owner",
  "permission_missing",
  null],
  isOwner?: ['boolean',
  'null']}
```

## PlatformQueryPage

```text
zernio-python/openapi.yaml:3486
{data: array of any,
  meta: {source: string,
  platform: string},
  pagination: {nextCursor: ['string',
  'null'],
  hasMore: boolean}}
```

## PlatformTarget

```text
zernio-python/openapi.yaml:17345
{platform?: string,
  accountId?: oneOf(string,
  SocialAccount),
  customContent?: ['string',
  'null'],
  customMedia?: array of MediaItem,
  scheduledFor?: string format="date-time",
  platformSpecificData?: object,
  status?: string,
  platformPostId?: string,
  platformPostUrl?: ['string',
  'null'],
  publishedAt?: string format="date-time",
  removedFromPlatformAt?: ['string',
  'null'] format="date-time",
  isTrialReel?: boolean,
  trialGraduationStrategy?: string enum=["MANUAL",
  "SS_PERFORMANCE"],
  publishAttempts?: integer,
  publishRetries?: integer,
  errorMessage?: string,
  errorCategory?: string enum=["auth_expired",
  "user_content",
  "user_abuse",
  "account_issue",
  "platform_rejected",
  "platform_error",
  "platform_rate_limit",
  "quota_exhausted",
  "system_error",
  "unknown"],
  errorSource?: string enum=["user",
  "platform",
  "system"],
  platformError?: PostPlatformError}
```

## PortfolioBidStrategy

```text
zernio-python/openapi.yaml:24576
{id?: string,
  name?: string,
  type?: string enum=["TARGET_CPA",
  "TARGET_ROAS",
  "MAXIMIZE_CONVERSIONS",
  "MAXIMIZE_CONVERSION_VALUE",
  "TARGET_IMPRESSION_SHARE"],
  status?: string,
  campaignCount?: integer,
  clicks?: integer,
  cost?: number,
  costPerConversion?: number,
  impressions?: integer,
  averageCpc?: number,
  conversions?: number,
  targetCpa?: ['number',
  'null'],
  targetRoas?: ['number',
  'null'],
  targetImpressionShare?: oneOf(GoogleTargetImpressionShare,
  null)}
```

## Post

```text
zernio-python/openapi.yaml:17502
{_id?: string,
  userId?: oneOf(string,
  User),
  title?: ['string',
  'null'],
  content?: ['string',
  'null'],
  contentNotRetained?: boolean,
  mediaItems?: array of MediaItem,
  platforms?: array of PlatformTarget,
  scheduledFor?: string format="date-time",
  timezone?: string,
  status?: string enum=["draft",
  "pending_approval",
  "scheduled",
  "publishing",
  "published",
  "partial",
  "failed",
  "cancelled"],
  tags?: array of string,
  hashtags?: array of string,
  mentions?: array of string,
  visibility?: string enum=["public",
  "private",
  "unlisted"],
  metadata?: object,
  externalId?: string,
  recycling?: RecyclingState,
  recycledFromPostId?: string,
  queuedFromProfile?: string,
  queueId?: string,
  profileId?: string,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## PostAnalytics

```text
zernio-python/openapi.yaml:22740
{impressions?: integer,
  reach?: integer,
  likes?: integer,
  comments?: integer,
  shares?: integer,
  saves?: integer,
  clicks?: integer,
  views?: integer,
  follows?: ['integer',
  'null'],
  igReelsAvgWatchTime?: integer,
  igReelsVideoViewTotalTime?: integer,
  reelsSkipRate?: number,
  completionRate?: number,
  profileViews?: integer,
  websiteClicks?: integer,
  impressionSources?: object,
  audienceTypes?: object,
  audienceCountries?: object,
  replays?: integer,
  retentionCurve?: object,
  reposts?: integer,
  totalViews?: ['integer',
  'null'],
  totalLikes?: ['integer',
  'null'],
  totalComments?: ['integer',
  'null'],
  videoDurationSeconds?: ['integer',
  'null'],
  engagementRate?: number,
  lastUpdated?: string format="date-time"}
```

## PostAuthenticity

```text
zernio-python/openapi.yaml:11837
{postId: string,
  score: integer minimum=0 maximum=100,
  confidence: number minimum=0 maximum=1,
  reasons: array of {code: string enum=["late_block",
  "flat_engagement",
  "view_follower_gap",
  "cap_seeking",
  "prior_flags",
  "no_watch_signal"],
  weight: number},
  version: string,
  computedAt: string format="date-time",
  sampleCount: integer}
```

## PostCreateResponse

```text
zernio-python/openapi.yaml:23295
{message?: string,
  post?: Post,
  warnings?: array of string}
```

## PostDeleteResponse

```text
zernio-python/openapi.yaml:23352
{message?: string}
```

## PostGetResponse

```text
zernio-python/openapi.yaml:23225
{post?: Post}
```

## PostMetricAge

```text
zernio-python/openapi.yaml:4056
{postAge: string,
  postCount: integer,
  metrics: object}
```

## PostMetricAuthenticity

```text
zernio-python/openapi.yaml:3962
{score: integer,
  confidence: number,
  reasons: array of {code: string,
  weight: number},
  version: string,
  computedAt: string,
  sampleCount: integer}
```

## PostMetricBreakdown

```text
zernio-python/openapi.yaml:3874
object
```

## PostMetricChange

```text
zernio-python/openapi.yaml:4101
{accountId: string,
  profileId: string,
  platform: string,
  platformPostId: string,
  publishedAt: string,
  syncedAt: string,
  deleted: boolean,
  metrics: object,
  breakdowns?: object}
```

## PostMetricContent

```text
zernio-python/openapi.yaml:3878
{content: ['string',
  'null'],
  contentNotRetained?: boolean,
  thumbnailUrl: ['string',
  'null'],
  mediaType: ['string',
  'null'],
  mediaItems: array of PostMetricMediaItem,
  videoDurationSeconds: ['number',
  'null'],
  mediaProductType?: string,
  isAiGenerated?: boolean,
  isSharedToFeed?: boolean,
  mediaAudioType?: string,
  upcomingStartAt?: string format="date-time"}
```

## PostMetricFormat

```text
zernio-python/openapi.yaml:4076
{format: string enum=["image",
  "video",
  "carousel",
  "text"],
  postCount: integer,
  metrics: object}
```

## PostMetricGroup

```text
zernio-python/openapi.yaml:3998
{postId: ['string',
  'null'],
  externalPostId: ['string',
  'null'],
  platforms: array of string,
  accountIds: array of string,
  publications: integer,
  metrics: object}
```

## PostMetricMediaItem

```text
zernio-python/openapi.yaml:3847
{type: string,
  url: ['string',
  'null'],
  thumbnail: ['string',
  'null'],
  altText?: string,
  mediaStatus?: string enum=["unavailable"],
  unavailableReason?: string enum=["platform_withheld"]}
```

## PostMetricRow

```text
zernio-python/openapi.yaml:3737
{date?: string,
  postId: ['string',
  'null'],
  externalPostId: ['string',
  'null'],
  accountId: string,
  profileId: ['string',
  'null'],
  platform: string,
  platformPostId: ['string',
  'null'],
  platformPostUrl: ['string',
  'null'],
  publishedAt: ['string',
  'null'],
  lastSyncedAt: ['string',
  'null'],
  syncStatus: string enum=["synced",
  "pending",
  "unavailable"],
  syncError: anyOf({code: ['string',
  'null'],
  message: string},
  null),
  isOwner: ['boolean',
  'null'],
  isAd: ['boolean',
  'null'],
  metrics: object,
  breakdowns?: object,
  post?: anyOf(PostMetricContent,
  null),
  authenticity?: anyOf(PostMetricAuthenticity,
  null),
  samples?: array of PostMetricSample}
```

## PostMetricSample

```text
zernio-python/openapi.yaml:3921
{syncedAt: string,
  views: number,
  likes: number,
  comments: number,
  shares: ['number',
  'null'],
  saves: ['number',
  'null'],
  watchSeconds: ['number',
  'null'],
  completionRate: ['number',
  'null']}
```

## PostMetricSlot

```text
zernio-python/openapi.yaml:4032
{dayOfWeek: integer,
  hour: integer,
  postCount: integer,
  metrics: object}
```

## PostMetricsResponse

```text
zernio-python/openapi.yaml:4182
{data: array of anyOf(PostMetricRow,
  PostMetricGroup,
  PostMetricSlot,
  PostMetricAge,
  PostMetricFormat,
  PostMetricChange),
  pagination: MetricsPagination,
  meta: allOf({entity: string,
  granularity: string enum=["total",
  "day"],
  fromDate: ['string',
  'null'],
  toDate: ['string',
  'null'],
  missingIds: array of string,
  total: anyOf(integer,
  null),
  syncRequestedAccountIds?: array of string,
  analyticsOff?: array of AnalyticsOffAccount,
  metricsSample?: {posts: integer,
  limit: integer}},
  MetricsFreshness)}
```

## PostPlatformError

```text
zernio-python/openapi.yaml:17467
{code?: integer,
  subcode?: integer,
  reason?: string,
  publishId?: string,
  requestId?: string,
  message: string}
```

## PostPublishIncompleteResponse

```text
zernio-python/openapi.yaml:23318
{post?: Post,
  message?: string,
  error?: string,
  platformResults?: array of {platform: string,
  status: string,
  error: ['string',
  'null']},
  warnings?: array of string}
```

## PostRetryPlatformResult

```text
zernio-python/openapi.yaml:23376
{platform: string,
  accountId: string,
  retried: boolean,
  status: string,
  error: ['string',
  'null'],
  errorCategory: ['string',
  'null'],
  errorSource: ['string',
  'null'],
  platformErrorCode: ['integer',
  'null']}
```

## PostRetryRequest

```text
zernio-python/openapi.yaml:23357
{platforms?: array of {platform: string,
  accountId?: string} minItems=1}
```

## PostRetryResponse

```text
zernio-python/openapi.yaml:23407
{message?: string,
  error?: string,
  platformResults?: array of PostRetryPlatformResult,
  warnings?: array of string,
  post?: Post}
```

## PostSample

```text
zernio-python/openapi.yaml:11825
{syncedAt: string format="date-time",
  views: integer,
  likes: integer,
  comments: integer,
  shares: ['integer',
  'null'],
  saves: ['integer',
  'null'],
  watchSeconds: ['number',
  'null'],
  completionRate: ['number',
  'null']}
```

## PostUpdateResponse

```text
zernio-python/openapi.yaml:23307
{message?: string,
  post?: Post,
  warnings?: array of string}
```

## PostsListResponse

```text
zernio-python/openapi.yaml:23210
{posts?: array of Post,
  pagination?: allOf(Pagination,
  {nextCursor?: ['string',
  'null']})}
```

## Product

```text
zernio-python/openapi.yaml:30182
{id?: string,
  platform?: string enum=["shopify"],
  title?: string,
  handle?: string,
  descriptionHtml?: ['string',
  'null'],
  vendor?: ['string',
  'null'],
  productType?: ['string',
  'null'],
  tags?: array of string,
  status?: string enum=["active",
  "draft",
  "archived"],
  featuredImage?: oneOf(ProductImage,
  null),
  images?: array of ProductImage,
  options?: array of {name?: string,
  values?: array of string},
  variants?: array of ProductVariant,
  seo?: {title?: ['string',
  'null'],
  description?: ['string',
  'null']},
  totalInventory?: ['integer',
  'null'],
  onlineStoreUrl?: ['string',
  'null'],
  createdAt?: ['string',
  'null'] format="date-time",
  updatedAt?: ['string',
  'null'] format="date-time",
  publishedAt?: ['string',
  'null'] format="date-time"}
```

## ProductImage

```text
zernio-python/openapi.yaml:30158
{url?: string,
  altText?: ['string',
  'null']}
```

## ProductVariant

```text
zernio-python/openapi.yaml:30163
{id?: string,
  title?: string,
  sku?: ['string',
  'null'],
  barcode?: ['string',
  'null'],
  price?: string,
  compareAtPrice?: ['string',
  'null'],
  inventoryQuantity?: ['integer',
  'null'],
  availableForSale?: boolean,
  selectedOptions?: array of {name?: string,
  value?: string}}
```

## Profile

```text
zernio-python/openapi.yaml:20168
{_id?: string,
  userId?: string,
  name?: string,
  description?: string,
  color?: string,
  timezone?: ['string',
  'null'],
  externalId?: ['string',
  'null'],
  contentRetention?: string enum=["standard",
  "none"],
  effectiveContentRetention?: string enum=["standard",
  "none"],
  maxOutboundCallsPerHour?: ['integer',
  'null'],
  maxDailyCallSpendUsd?: ['number',
  'null'],
  maxForwardedMinutesPerDay?: ['integer',
  'null'],
  isDefault?: boolean,
  isOverLimit?: boolean,
  accountCount?: integer,
  createdAt?: string format="date-time"}
```

## ProfileCallLimit

```text
zernio-python/openapi.yaml:20207
{limit: ['number',
  'null'],
  used: number,
  remaining: ['number',
  'null'],
  window: string enum=["concurrent",
  "rolling_hour",
  "rolling_24h"]}
```

## ProfileCallLimitsResponse

```text
zernio-python/openapi.yaml:20218
{profileId: string,
  profile: {outboundCallsPerHour?: ProfileCallLimit,
  dailyCallSpendUsd?: ProfileCallLimit,
  forwardedMinutesPerDay?: ProfileCallLimit},
  team: {concurrentCalls?: ProfileCallLimit,
  dailyCallSpendUsd?: allOf(ProfileCallLimit),
  dailyForwardSpendUsd?: allOf(ProfileCallLimit),
  forwardedMinutesPerHour?: ProfileCallLimit}}
```

## ProfileCreateResponse

```text
zernio-python/openapi.yaml:23444
{message?: string,
  profile?: Profile}
```

## ProfileDeleteResponse

```text
zernio-python/openapi.yaml:23462
{message?: string}
```

## ProfileGetResponse

```text
zernio-python/openapi.yaml:23451
{profile?: Profile}
```

## ProfileUpdateResponse

```text
zernio-python/openapi.yaml:23456
{message?: string,
  profile?: Profile}
```

## ProfilesListResponse

```text
zernio-python/openapi.yaml:23428
{profiles?: array of Profile,
  total?: integer,
  skip?: integer,
  limit?: integer}
```

## QueueDeleteResponse

```text
zernio-python/openapi.yaml:23636
{success?: boolean,
  deleted?: boolean,
  deletedCount?: integer,
  message?: string}
```

## QueueNextSlotResponse

```text
zernio-python/openapi.yaml:23653
{profileId?: string,
  nextSlot?: string format="date-time",
  timezone?: string,
  queueId?: string,
  queueName?: string}
```

## QueuePreviewResponse

```text
zernio-python/openapi.yaml:23643
{profileId?: string,
  queueId?: string,
  queueName?: string,
  count?: integer,
  slots?: array of string format="date-time"}
```

## QueueSchedule

```text
zernio-python/openapi.yaml:20130
{_id?: string,
  profileId?: string,
  name?: string,
  timezone?: string,
  slots?: array of QueueSlot,
  active?: boolean,
  isDefault?: boolean,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## QueueSlot

```text
zernio-python/openapi.yaml:20118
{dayOfWeek?: integer minimum=0 maximum=6,
  time?: string}
```

## QueueSlotsResponse

```text
zernio-python/openapi.yaml:23614
{exists?: boolean,
  schedule?: QueueSchedule,
  nextSlots?: array of string format="date-time"}
```

## QueueUpdateResponse

```text
zernio-python/openapi.yaml:23624
{success?: boolean,
  schedule?: QueueSchedule,
  nextSlots?: array of string format="date-time",
  reshuffledCount?: integer,
  skippedDailyLimit?: integer,
  isNewQueue?: boolean}
```

## RcsAgent

```text
zernio-python/openapi.yaml:6480
{id?: string,
  profileId?: string,
  accountId?: ['string',
  'null'],
  country?: string,
  status?: string enum=["requested",
  "changes_requested",
  "brand_vetting",
  "agent_review",
  "testing",
  "launch_review",
  "launching",
  "live",
  "rejected",
  "deactivated"],
  displayName?: string maxLength=40,
  useCase?: string enum=["MULTI_USE",
  "PROMOTIONAL",
  "TRANSACTIONAL",
  "OTP"],
  profile?: RcsAgentProfile,
  brand?: oneOf(RcsBrand,
  null),
  launchRequest?: oneOf(RcsLaunchRequest,
  null),
  carrierApprovals?: array of RcsCarrierApproval,
  testDevices?: array of RcsTestDevice,
  smsFallbackFrom?: ['string',
  'null'],
  reviewNote?: ['string',
  'null'],
  declineReason?: ['string',
  'null'],
  requestedAt?: ['string',
  'null'] format="date-time",
  submittedAt?: ['string',
  'null'] format="date-time",
  liveAt?: ['string',
  'null'] format="date-time",
  createdAt?: string format="date-time"}
```

## RcsAgentProfile

```text
zernio-python/openapi.yaml:6393
{description: string maxLength=100,
  logoUrl: string format="uri",
  heroUrl: string format="uri",
  brandColor: string,
  privacyPolicyUrl: string format="uri",
  termsUrl: string format="uri",
  phone?: {number: string,
  label: string maxLength=25},
  website?: {url: string format="uri",
  label: string maxLength=25},
  email?: {address: string format="email",
  label: string maxLength=25}}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · ManagedAdReviewState to PayoutBatch](119-models.md)

Next · [Version 1 models · RcsBrand to TikTokSmartPlusReviewStatus](121-models.md)
