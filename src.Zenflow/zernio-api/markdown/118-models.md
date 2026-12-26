# Version 1 models · GoogleStructuredSnippet to ManagedAdReview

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

## GoogleStructuredSnippet

```text
zernio-python/openapi.yaml:25218
{header: string enum=["Amenities",
  "Brands",
  "Courses",
  "Degree programs",
  "Destinations",
  "Featured hotels",
  "Insurance coverage",
  "Models",
  "Neighborhoods",
  "Service catalog",
  "Shows",
  "Styles",
  "Types"],
  values: array of string minLength=1 maxLength=25 minItems=3 maxItems=10}
```

## GoogleTargetImpressionShare

```text
zernio-python/openapi.yaml:24552
{location: string enum=["ANYWHERE_ON_PAGE",
  "TOP_OF_PAGE",
  "ABSOLUTE_TOP_OF_PAGE"],
  percent: number maximum=100,
  maxCpc: number}
```

## GraphAutomationDefinition

```text
zernio-python/openapi.yaml:28059
{name: string minLength=1 maxLength=200,
  description?: string,
  status?: string enum=["draft",
  "active",
  "paused"],
  graph: AutomationGraph}
```

## HubSpotContactProperty

```text
zernio-python/openapi.yaml:21734
{name: string,
  label: string,
  type: string,
  options: array of {label: string,
  value: string}}
```

## HubSpotQualifiedLeads

```text
zernio-python/openapi.yaml:21719
{enabled: boolean,
  property: string,
  values: array of string}
```

## HubSpotSettings

```text
zernio-python/openapi.yaml:21635
{_id: string,
  platform: string enum=["hubspot"],
  hubId: string,
  hubDomain: ['string',
  'null'],
  scopes: array of string,
  syncContacts: boolean,
  logMessages: boolean,
  logDeliveryStatus: boolean,
  contactDefaults: object,
  syncIssue: {code: string enum=["REQUIRED_CONTACT_PROPERTIES"],
  properties: array of string,
  message: string,
  at: string format="date-time"},
  reportDeals: boolean,
  useDealsAsResults: boolean,
  qualifiedLeads?: oneOf(HubSpotQualifiedLeads,
  null)}
```

## ImapConnectResult

```text
zernio-python/openapi.yaml:5453
{dryRun?: boolean,
  created?: boolean,
  reconnected?: boolean,
  account?: {_id?: string,
  platform?: string,
  username?: string,
  displayName?: string,
  profileId?: string},
  stages?: {imapConnect?: string enum=["ok",
  "failed",
  "skipped"],
  imapAuth?: string enum=["ok",
  "failed",
  "skipped"],
  smtpConnect?: string enum=["ok",
  "failed",
  "skipped"],
  smtpAuth?: string enum=["ok",
  "failed",
  "skipped"]},
  folders?: {sent?: string,
  drafts?: string,
  trash?: string,
  spam?: string,
  archive?: string},
  settings?: {imap?: {host?: string,
  port?: integer,
  security?: string enum=["tls",
  "starttls"]},
  smtp?: {host?: string,
  port?: integer,
  security?: string enum=["tls",
  "starttls"]},
  source?: string},
  redirectUrl?: string}
```

## ImapDiscovery

```text
zernio-python/openapi.yaml:5410
{email?: string,
  route?: string enum=["imap",
  "google_oauth",
  "microsoft_oauth",
  "unsupported"],
  provider?: {id?: ['string',
  'null'],
  name?: ['string',
  'null']},
  source?: string enum=["preset",
  "mx",
  "autoconfig",
  "ispdb",
  "srv",
  "probe",
  "none"],
  confidence?: string enum=["high",
  "medium",
  "low"],
  imap?: {host?: string,
  port?: integer,
  security?: string enum=["tls",
  "starttls"],
  username?: string},
  smtp?: {host?: string,
  port?: integer,
  security?: string enum=["tls",
  "starttls"]},
  auth?: {kind?: string enum=["password",
  "app_password",
  "oauth"],
  label?: string,
  why?: string,
  helpUrl?: string format="uri",
  steps?: array of string,
  note?: string},
  preflight?: array of {id?: string enum=["enable_imap"],
  text?: string,
  url?: string format="uri"},
  hostReplacements?: array of {server?: string enum=["imap",
  "smtp"],
  from?: string,
  to?: string},
  reconnectCause?: ['string',
  'null'],
  reason?: ['string',
  'null'],
  unsupportedReason?: ['string',
  'null'] enum=["proton_requires_bridge",
  "forwarding_only",
  "domain_typo",
  "no_mail_domain",
  null],
  suggestedEmail?: ['string',
  'null'],
  appPasswordFallback?: object}
```

## ImessageAudienceContact

```text
zernio-python/openapi.yaml:7029
{conversationId?: string,
  accountId?: string,
  contact?: string,
  name?: ['string',
  'null'],
  subscribed?: boolean,
  lastMessage?: ['string',
  'null'],
  lastMessageAt?: ['string',
  'null'] format="date-time",
  firstSeenAt?: ['string',
  'null'] format="date-time",
  optIn?: {at?: string format="date-time",
  parameters?: object}}
```

## ImessageSandboxContact

```text
zernio-python/openapi.yaml:7018
{id?: string,
  handle?: string,
  status?: string enum=["pending",
  "active"],
  joinText?: string,
  joinLink?: string,
  activatedAt?: ['string',
  'null'] format="date-time",
  lastInboundAt?: ['string',
  'null'] format="date-time",
  createdAt?: string format="date-time"}
```

## ImessageSender

```text
zernio-python/openapi.yaml:7046
{id?: string,
  platform?: string enum=["imessage"],
  sender?: string,
  optInLink?: ['string',
  'null'],
  displayName?: string,
  profileId?: ['string',
  'null'],
  provider?: string,
  senderVerified?: boolean,
  isActive?: boolean}
```

## ImessageSenderLifecycle

```text
zernio-python/openapi.yaml:6999
{id?: string,
  kind?: string enum=["phone",
  "email"],
  region?: ['string',
  'null'] enum=["US",
  "GB",
  null],
  handle?: ['string',
  'null'],
  optInLink?: ['string',
  'null'],
  status?: string enum=["ordering",
  "awaiting_payment",
  "activating",
  "active",
  "suspended",
  "canceled",
  "failed"],
  priceCents?: integer,
  provider?: string,
  profileId?: string,
  displayName?: ['string',
  'null'],
  failureReason?: ['string',
  'null'],
  accountId?: ['string',
  'null'],
  callForwardingAvailable?: boolean,
  callForwardingNumber?: ['string',
  'null'],
  createdAt?: string format="date-time"}
```

## InboundActivity

```text
zernio-python/openapi.yaml:23486
{firstMessageAt: ['string',
  'null'] format="date-time",
  lastMessageAt: ['string',
  'null'] format="date-time",
  firstCommentAt: ['string',
  'null'] format="date-time",
  lastCommentAt: ['string',
  'null'] format="date-time"}
```

## InboxConversationAdMetadata

```text
zernio-python/openapi.yaml:13545
{ctwa_clid?: string,
  ctwa_source_id?: string,
  ctwa_source_type?: string,
  ctwa_source_url?: string,
  ctwa_headline?: string,
  ctwa_body?: string,
  ctwa_media_type?: string,
  ctwa_image_url?: string,
  ctwa_video_url?: string,
  ctwa_thumbnail_url?: string,
  ctwa_captured_at?: string format="date-time",
  ctwa_message_id?: string,
  meta_ad_id?: string,
  meta_ad_source?: string,
  meta_ad_type?: string,
  meta_ad_ref?: string,
  meta_ad_title?: string,
  meta_ad_photo_url?: string,
  meta_ad_video_url?: string,
  meta_ad_post_id?: string,
  meta_ad_product_id?: string,
  meta_ad_flow_id?: string,
  meta_ad_captured_at?: string format="date-time"}
```

## InboxMessageEditAttachment

```text
zernio-python/openapi.yaml:14679
{type?: string,
  url?: string,
  payload?: object}
```

## InboxMessageEditHistoryEntry

```text
zernio-python/openapi.yaml:14686
{text: ['string',
  'null'],
  attachments: array of InboxMessageEditAttachment,
  editedAt: string format="date-time"}
```

## InboxMetricRow

```text
zernio-python/openapi.yaml:5066
{date: string,
  accountId?: string,
  platform?: string,
  source?: ['string',
  'null'],
  dayOfWeek?: integer,
  hour?: integer,
  responseTimeBucket?: ResponseTimeBucket,
  account?: {username?: ['string',
  'null'],
  displayName?: ['string',
  'null']},
  conversationId?: string,
  firstMessageAt?: ['string',
  'null'],
  lastMessageAt?: ['string',
  'null'],
  conversation?: {platformConversationId?: string,
  participantName?: ['string',
  'null'],
  participantUsername?: ['string',
  'null'],
  participantPicture?: ['string',
  'null'],
  lastMessage?: ['string',
  'null']},
  metrics: object}
```

## InboxMetricsResponse

```text
zernio-python/openapi.yaml:5153
{data: array of InboxMetricRow,
  pagination: MetricsPagination,
  meta: allOf({entity: string,
  granularity: string enum=["total",
  "day",
  "week"],
  groupBy: array of string,
  fromDate: string,
  toDate: string,
  total: ['integer',
  'null'],
  totalIsCapped: boolean},
  MetricsFreshness)}
```

## InboxWebhookAccount

```text
zernio-python/openapi.yaml:13636
{id: string,
  accountId?: string,
  profileId?: string,
  platform: string,
  username: string,
  displayName?: string,
  pageId?: string}
```

## InboxWebhookConversation

```text
zernio-python/openapi.yaml:13466
{id: string,
  platformConversationId: string,
  participantId?: string,
  participantName?: string,
  participantUsername?: string,
  participantPicture?: string,
  status: string enum=["active",
  "archived"],
  contactId?: string}
```

## InboxWebhookConversationDetail

```text
zernio-python/openapi.yaml:13486
{id: string,
  platform: string enum=["instagram",
  "facebook",
  "telegram",
  "whatsapp",
  "twitter",
  "reddit",
  "bluesky",
  "sms",
  "rcs",
  "slack",
  "tiktok",
  "imessage",
  "line",
  "wechat",
  "googlechat"],
  platformConversationId: string,
  participantId?: string,
  participantName: string,
  participantUsername?: string,
  participantPicture?: string,
  status: string enum=["active",
  "archived"],
  contactId?: string}
```

## InboxWebhookMessage

```text
zernio-python/openapi.yaml:13351
{id: string,
  conversationId: string,
  platform: string enum=["instagram",
  "facebook",
  "telegram",
  "whatsapp",
  "sms",
  "line",
  "wechat"],
  platformMessageId: string,
  direction: string enum=["incoming",
  "outgoing"],
  text: ['string',
  'null'],
  attachments: array of {type: string,
  url: string,
  payload?: {voice?: boolean}},
  sender: {id: string,
  contactId?: string,
  name?: string,
  username?: string,
  picture?: string,
  phoneNumber?: ['string',
  'null'],
  businessScopedUserId?: string,
  parentBusinessScopedUserId?: string,
  whatsappUsername?: string,
  instagramProfile?: {isFollower?: ['boolean',
  'null'],
  isFollowing?: ['boolean',
  'null'],
  followerCount?: ['integer',
  'null'],
  isVerified?: ['boolean',
  'null']}},
  sentAt: string format="date-time",
  isRead: boolean}
```

## InsightMetricRow

```text
zernio-python/openapi.yaml:4838
{date: ['string',
  'null'],
  breakdown: ['string',
  'null'],
  dimension: ['string',
  'null'],
  dimensionId: ['string',
  'null'],
  dimensions?: object,
  metrics: object}
```

## InsightMetricsResponse

```text
zernio-python/openapi.yaml:4935
{data: array of InsightMetricRow,
  pagination: MetricsPagination,
  meta: {entity: string,
  accountId: string,
  platformPostId: ['string',
  'null'],
  platform: string,
  granularity: string enum=["total",
  "day"],
  groupBy: string,
  timeframe: ['string',
  'null'] enum=["this_week",
  "this_month",
  null],
  fromDate: ['string',
  'null'],
  toDate: ['string',
  'null'],
  unavailableMetrics: array of {metric: string,
  reason: string,
  message: string},
  units: object,
  dataDelay: ['string',
  'null'],
  provisionalSince: ['string',
  'null'],
  stale: boolean},
  retentionCurve?: InsightRetentionCurve}
```

## InsightRetentionCurve

```text
zernio-python/openapi.yaml:4904
{fromDate: string,
  toDate: string,
  provisionalSince: ['string',
  'null'],
  durationSeconds: ['number',
  'null'],
  segmentMetricsAvailable: boolean,
  points: array of InsightRetentionPoint}
```

## InsightRetentionPoint

```text
zernio-python/openapi.yaml:4879
{elapsedVideoTimeRatio: number,
  audienceWatchRatio: number,
  relativeRetentionPerformance: number,
  startedWatching: integer,
  stoppedWatching: integer,
  totalSegmentImpressions: integer}
```

## InstagramAccountInsightsResponse

```text
zernio-python/openapi.yaml:9391
{success?: boolean,
  accountId?: string,
  platform?: string enum=["facebook",
  "instagram",
  "youtube",
  "linkedin",
  "tiktok",
  "pinterest"],
  dateRange?: {since?: string format="date",
  until?: string format="date"},
  metricType?: string enum=["time_series",
  "total_value"],
  breakdown?: string,
  metrics?: object,
  unavailableMetrics?: array of {metric?: string,
  reason?: string enum=["not_enrolled",
  "permission_missing",
  "unsupported_metric",
  "no_data",
  "unreadable_value",
  "mixed_currency",
  "upstream_error"],
  message?: string},
  dataDelay?: string}
```

## InstagramAudioAsset

```text
zernio-python/openapi.yaml:18592
{audioId?: string,
  title?: ['string',
  'null'],
  audioType?: ['string',
  'null'] enum=["music",
  "original_sound",
  null],
  durationInMs?: ['integer',
  'null'],
  displayArtist?: ['string',
  'null'],
  coverArtworkThumbnailUrl?: ['string',
  'null'],
  downloadUrl?: ['string',
  'null'],
  igUsername?: ['string',
  'null'],
  profilePictureUrl?: ['string',
  'null'],
  isAdsEligible?: ['boolean',
  'null'],
  onPlatformAudioPreviewLink?: ['string',
  'null']}
```

## InstagramBusinessDiscovery

```text
zernio-python/openapi.yaml:18546
{profile: {id: string,
  username: string,
  name?: ['string',
  'null'],
  biography?: ['string',
  'null'],
  website?: ['string',
  'null'],
  profilePictureUrl?: ['string',
  'null'],
  followersCount?: ['integer',
  'null'],
  followsCount?: ['integer',
  'null'],
  mediaCount?: ['integer',
  'null']},
  media: array of {id: string,
  caption: ['string',
  'null'],
  mediaType: ['string',
  'null'],
  mediaProductType: ['string',
  'null'],
  timestamp: ['string',
  'null'] format="date-time",
  permalink: ['string',
  'null'],
  likeCount: ['integer',
  'null'],
  commentsCount: ['integer',
  'null'],
  mediaUrl: ['string',
  'null'],
  thumbnailUrl: ['string',
  'null'],
  viewCount: ['integer',
  'null'],
  children: array of {id: string,
  mediaType: ['string',
  'null'],
  mediaUrl: ['string',
  'null'],
  thumbnailUrl: ['string',
  'null']}}}
```

## InstagramCollaborationInvite

```text
zernio-python/openapi.yaml:18344
{mediaId: string,
  mediaOwnerUsername: ['string',
  'null'],
  caption: ['string',
  'null'],
  mediaUrl: ['string',
  'null']}
```

## InstagramDemographicsResponse

```text
zernio-python/openapi.yaml:9600
{success?: boolean,
  accountId?: string,
  platform?: string,
  metric?: string enum=["follower_demographics",
  "engaged_audience_demographics"],
  timeframe?: string enum=["this_week",
  "this_month"],
  demographics?: object,
  note?: string}
```

## InstagramHashtagMedia

```text
zernio-python/openapi.yaml:18505
{id: string,
  caption: ['string',
  'null'],
  mediaType: ['string',
  'null'],
  mediaProductType: ['string',
  'null'],
  mediaUrl: ['string',
  'null'],
  thumbnailUrl: ['string',
  'null'],
  permalink: ['string',
  'null'],
  timestamp: ['string',
  'null'],
  likeCount: ['integer',
  'null'],
  commentsCount: ['integer',
  'null']}
```

## InstagramHashtagResearch

```text
zernio-python/openapi.yaml:18520
{hashtag: {id: string,
  name: string},
  topMedia: array of InstagramHashtagMedia,
  recentMedia: array of InstagramHashtagMedia,
  recentlySearchedCount: ['integer',
  'null'],
  weeklySearchLimit: integer}
```

## InstagramLiveMedia

```text
zernio-python/openapi.yaml:18353
{id: string,
  mediaType: ['string',
  'null'],
  mediaProductType: ['string',
  'null'],
  username: ['string',
  'null'],
  timestamp: ['string',
  'null']}
```

## InstagramMediaCollaborator

```text
zernio-python/openapi.yaml:18333
{id: string,
  username: ['string',
  'null'],
  inviteStatus: ['string',
  'null']}
```

## InstagramMentionedComment

```text
zernio-python/openapi.yaml:18490
{id: string,
  text: ['string',
  'null'],
  timestamp: ['string',
  'null'],
  likeCount: ['integer',
  'null'],
  media: {id: string}}
```

## InstagramMentionedMedia

```text
zernio-python/openapi.yaml:18477
{id: string,
  caption: ['string',
  'null'],
  mediaType: ['string',
  'null'],
  mediaUrl: ['string',
  'null'],
  timestamp: ['string',
  'null'],
  username: ['string',
  'null'],
  likeCount: ['integer',
  'null'],
  commentsCount: ['integer',
  'null']}
```

## InstagramPlatformData

```text
zernio-python/openapi.yaml:18134
{contentType?: string enum=["story"],
  shareToFeed?: boolean default=true,
  collaborators?: array of string,
  droppedCollaborators?: array of {username: string,
  reason: string},
  firstComment?: string,
  trialParams?: {graduationStrategy?: string enum=["MANUAL",
  "SS_PERFORMANCE"]},
  userTags?: array of {username: string,
  x?: number minimum=0 maximum=1,
  y?: number minimum=0 maximum=1,
  mediaIndex?: integer minimum=0},
  audioName?: string,
  audioConfiguration?: {audioId: string,
  audioVolume?: integer minimum=0 maximum=100,
  videoVolume?: integer minimum=0 maximum=100},
  muteAudio?: boolean default=false,
  thumbOffset?: integer minimum=0,
  instagramThumbnail?: string format="uri",
  reelCover?: string format="uri",
  isAiGenerated?: boolean default=false,
  isPaidPartnership?: boolean default=false,
  brandedContentSponsors?: array of string maxItems=2,
  commentsEnabled?: boolean default=true,
  locationId?: string,
  poll?: {options: array of string minLength=1 minItems=2 maxItems=4,
  extendedDuration?: boolean},
  pollNotAttached?: boolean}
```

## InstagramTaggedMedia

```text
zernio-python/openapi.yaml:18461
{id: string,
  caption: ['string',
  'null'],
  mediaType: ['string',
  'null'],
  mediaProductType: ['string',
  'null'],
  mediaUrl: ['string',
  'null'],
  thumbnailUrl: ['string',
  'null'],
  permalink: ['string',
  'null'],
  timestamp: ['string',
  'null'],
  username: ['string',
  'null'],
  likeCount: ['integer',
  'null'],
  commentsCount: ['integer',
  'null']}
```

## InstagramVideoFallback

```text
zernio-python/openapi.yaml:25899
{kind: string enum=["instagram_video_reuploaded",
  "instagram_video_rehosted_copy"],
  linkedToOriginalPost: boolean,
  videoId: string,
  platformError: {code?: integer,
  subcode?: integer,
  message: string,
  fbtraceId?: string}}
```

## KeywordEntry

```text
zernio-python/openapi.yaml:29349
oneOf(string minLength=1 maxLength=80,
  {text: string minLength=1 maxLength=80,
  matchType?: string enum=["exact",
  "phrase",
  "broad"]})
```

## LeadFormMeta

```text
zernio-python/openapi.yaml:24758
{platform?: string enum=["facebook",
  "linkedin"],
  accountId?: string,
  pageId?: string,
  adAccountId?: string,
  formId?: string,
  lastUpdated?: string format="date-time"}
```

## LedgerAccountSide

```text
zernio-python/openapi.yaml:5923
{scopeType?: string,
  scopeId?: string,
  bucket?: string}
```

## LinkedInAdsPlatformData

```text
zernio-python/openapi.yaml:18846
{costType?: string enum=["CPM",
  "CPC",
  "CPV"],
  unitCost?: number,
  optimizationTargetType?: string,
  creativeSelection?: string enum=["OPTIMIZED",
  "ROUND_ROBIN"],
  audienceExpansionEnabled?: boolean,
  offsiteDeliveryEnabled?: boolean,
  connectedTelevisionOnly?: boolean,
  conversionRuleIds?: array of string minItems=1 maxItems=20,
  imageLinkFormat?: string enum=["article",
  "single_image"] default="article",
  carousel?: {cards: array of {imageUrl: string format="uri",
  headline?: string,
  landingUrl?: string format="uri"} minItems=2 maxItems=10},
  document?: {url: string format="uri",
  title: string},
  spotlight?: {headline: string,
  description?: string,
  callToAction: string,
  landingUrl: string format="uri",
  logoUrl?: string format="uri",
  organizationName?: string,
  showMemberProfilePhoto?: boolean,
  backgroundImageUrl?: string format="uri"},
  follower?: {headline: {preApproved?: string,
  custom?: string},
  description: {preApproved?: string,
  custom?: string},
  callToAction: string enum=["VISIT_ORGANIZATION_COMPANY_PAGE",
  "VISIT_ORGANIZATION_LIFE_PAGE",
  "VISIT_ORGANIZATION_JOBS_PAGE",
  "VISIT_ORGANIZATION_CAREERS_PAGE"],
  logoUrl?: string format="uri",
  organizationName?: string,
  showMemberProfilePhoto?: boolean},
  jobs?: {headline: {preApproved?: string,
  custom?: string},
  buttonLabel: {preApproved?: string,
  custom?: string},
  logoUrl?: string format="uri",
  organizationName?: string,
  showMemberProfilePhoto?: boolean},
  textAd?: {headline: string maxLength=25,
  description: string maxLength=75,
  landingUrl: string format="uri",
  imageUrl?: string format="uri"},
  conversation?: {subject: string,
  sender?: string,
  body?: string,
  footer?: string,
  headline?: string,
  firstMessageId: string,
  messages: array of {id: string,
  text: string maxLength=500,
  buttons?: array of {text: string maxLength=35,
  nextMessageId?: string,
  url?: string format="uri"} minItems=1 maxItems=5} minItems=1 maxItems=25},
  event?: {urn: string},
  thoughtLeader?: {postUrn: string}}
```

## LinkedInAggregateAnalyticsDailyResponse

```text
zernio-python/openapi.yaml:23138
{accountId?: string,
  platform?: string,
  accountType?: string,
  username?: string,
  aggregation?: string enum=["DAILY"],
  dateRange?: {startDate?: string format="date",
  endDate?: string format="date"},
  analytics?: {impressions?: array of {date?: string format="date",
  count?: integer},
  reactions?: array of {date?: string format="date",
  count?: integer},
  comments?: array of {date?: string format="date",
  count?: integer},
  shares?: array of {date?: string format="date",
  count?: integer},
  saves?: array of {date?: string format="date",
  count?: integer},
  sends?: array of {date?: string format="date",
  count?: integer}},
  skippedMetrics?: array of string,
  note?: string,
  lastUpdated?: string format="date-time"}
```

## LinkedInAggregateAnalyticsTotalResponse

```text
zernio-python/openapi.yaml:23111
{accountId?: string,
  platform?: string,
  accountType?: string,
  username?: string,
  aggregation?: string enum=["TOTAL"],
  dateRange?: {startDate?: string format="date",
  endDate?: string format="date"},
  analytics?: {impressions?: integer,
  reach?: integer,
  reactions?: integer,
  comments?: integer,
  shares?: integer,
  saves?: integer,
  sends?: integer,
  engagementRate?: number},
  note?: string,
  lastUpdated?: string format="date-time"}
```

## LinkedInLeadForm

```text
zernio-python/openapi.yaml:6834
{id: ['string',
  'integer'],
  owner: {sponsoredAccount?: string,
  organization?: string},
  name: string,
  state: string,
  versionTag?: string,
  creationLocale?: {country?: string,
  language?: string},
  content?: object,
  hiddenFields?: array of object}
```

## LinkedInMentionIssue

```text
zernio-python/openapi.yaml:8312
{input: string,
  code: string enum=["linkedin_mention_unresolvable",
  "linkedin_mention_requires_page_admin",
  "linkedin_mention_name_unavailable",
  "linkedin_mentions_limit_exceeded",
  "rate_limited",
  "reconnect_required",
  "temporarily_unavailable"],
  message: string}
```

## LinkedInPlatformData

```text
zernio-python/openapi.yaml:18611
{documentTitle?: string,
  organizationUrn?: string,
  firstComment?: string,
  disableLinkPreview?: boolean,
  audience?: {countries?: array of string maxItems=25,
  geoLocations?: array of string,
  interfaceLocales?: array of {language: string,
  country: string},
  industries?: array of string,
  jobFunctions?: array of string,
  seniorities?: array of string,
  staffCountRanges?: array of string enum=["SIZE_1",
  "SIZE_2_TO_10",
  "SIZE_11_TO_50",
  "SIZE_51_TO_200",
  "SIZE_201_TO_500",
  "SIZE_501_TO_1000",
  "SIZE_1001_TO_5000",
  "SIZE_5001_TO_10000",
  "SIZE_10001_OR_MORE"],
  degrees?: array of string,
  fieldsOfStudy?: array of string,
  organizations?: array of string},
  reshareUrl?: string,
  geoRestriction?: GeoRestriction,
  poll?: {question: string minLength=1 maxLength=140,
  options: array of string minLength=1 maxLength=30 minItems=2 maxItems=4,
  duration?: string enum=["ONE_DAY",
  "THREE_DAYS",
  "SEVEN_DAYS",
  "FOURTEEN_DAYS"] default="SEVEN_DAYS"}}
```

## ListedAccount

```text
zernio-python/openapi.yaml:23495
allOf(SocialAccount,
  {inboundActivity?: anyOf(InboundActivity,
  null)})
```

## LogHistogramBucket

```text
zernio-python/openapi.yaml:2554
{bucket: string,
  total: integer,
  errors: integer}
```

## ManagedAdAccount

```text
zernio-python/openapi.yaml:31700
allOf({id: string,
  accountId: ['string',
  'null'],
  platform: string enum=["metaads",
  "googleads"],
  platformAdAccountId: ['string',
  'null'],
  status: ManagedAdAccountStatus,
  monthlyCapCents: ['integer',
  'null']},
  ManagedAdAccountState)
```

## ManagedAdAccountState

```text
zernio-python/openapi.yaml:31674
{state: string enum=["requested",
  "open",
  "failed",
  "paused",
  "suspended",
  "settling",
  "closed"],
  waitingFor: ['string',
  'null'] enum=["enrollment",
  "capacity",
  "provisioning",
  null],
  reason: ['string',
  'null'],
  message: ['string',
  'null'],
  takingLonger: boolean,
  platformStatus: ['string',
  'null'],
  settlesAt: ['string',
  'null'] format="date-time",
  closesUnusedAt: ['string',
  'null'] format="date-time",
  canKeep: boolean,
  canPause: boolean,
  canResume: boolean}
```

## ManagedAdAccountStatus

```text
zernio-python/openapi.yaml:31696
string enum=["requested",
  "provisioning",
  "active",
  "paused_budget",
  "paused_policy",
  "paused_customer",
  "suspended",
  "settling",
  "closed",
  "failed"]
```

## ManagedAdReview

```text
zernio-python/openapi.yaml:21933
{status?: string enum=["pending"],
  reason?: ['string',
  'null']}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · ForwardingRuleValueCondition to GoogleSitelink](117-models.md)

Next · [Version 1 models · ManagedAdReviewState to PayoutBatch](119-models.md)
