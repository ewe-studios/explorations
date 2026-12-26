# Version 1 models · ManagedAdReviewState to PayoutBatch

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

## ManagedAdReviewState

```text
zernio-python/openapi.yaml:31785
{adId: string,
  status: string enum=["pending",
  "approved",
  "rejected",
  "paused"],
  reason: ['string',
  'null'],
  stage: string enum=["checking",
  "staff_review",
  "passed",
  "not_passed",
  "paused"],
  message: string,
  expectedBy: ['string',
  'null'] format="date-time"}
```

## ManagedAdsEnrollment

```text
zernio-python/openapi.yaml:31614
{id: string,
  status: string enum=["awaiting_email_verification",
  "pending",
  "approved",
  "rejected"],
  review?: ['string',
  'null'] enum=["automatic",
  "person",
  null],
  entityType: string enum=["business",
  "individual"],
  verifiesWithGoogle?: boolean,
  legalName: string,
  website: string,
  industry: string,
  vatId: string,
  country: string,
  currency: string,
  contactName: string,
  contactEmail: ['string',
  'null'],
  contactEmailVerified: boolean,
  contactEmailVerificationSentAt: ['string',
  'null'],
  contactEmailVerificationExpiresAt: ['string',
  'null'],
  contactPhone: ['string',
  'null'],
  registeredAddress: ['string',
  'null'],
  registrationDocumentUploaded: boolean,
  representativeIdUploaded: boolean,
  brandName?: ['string',
  'null'],
  applyingFor?: ['string',
  'null'] enum=["own",
  "client",
  null],
  replaceOnSuspension: boolean,
  clientNote?: ['string',
  'null'],
  infoRequest?: {id: ['string',
  'null'],
  request: string,
  requestedAt: ['string',
  'null'] format="date-time",
  answer: ['string',
  'null'],
  answeredAt: ['string',
  'null'] format="date-time",
  documentCount?: integer minimum=1 maximum=3},
  dnsProof?: {domain: string,
  token: string,
  expiresAt: string format="date-time",
  verifiedAt: ['string',
  'null'] format="date-time",
  checkedAt: ['string',
  'null'] format="date-time",
  lookupFailed: boolean},
  feeBps: integer,
  feeAcceptedAt: string format="date-time",
  decisionReason: ['string',
  'null'],
  decidedAt: ['string',
  'null'] format="date-time",
  createdAt: string format="date-time",
  profileId?: ['string',
  'null']}
```

## ManagedConversions

```text
zernio-python/openapi.yaml:31713
{state: string enum=["connected",
  "needs_tag",
  "not_connected"],
  automatic?: boolean,
  destinations?: array of {destinationId: string,
  eventNames: array of string},
  missedEvents?: array of {eventName: string,
  reason: string},
  reason?: string}
```

## ManagedMerchantCenter

```text
zernio-python/openapi.yaml:31764
{merchantId: string,
  websiteUrl: string,
  status: string enum=["verify_website",
  "linking",
  "ready"],
  verification: {metaTag?: ['string',
  'null'],
  dnsTxt?: ['string',
  'null']},
  feedUrl: string,
  lastError: ['string',
  'null'],
  oneClick?: {enableUrl?: string}}
```

## ManagedPageConnection

```text
zernio-python/openapi.yaml:31739
{status: string enum=["none",
  "pending",
  "approved",
  "failed"],
  pageId: ['string',
  'null'],
  instagramAccountId: ['string',
  'null'],
  waitingFor: ['string',
  'null'] enum=["facebook_permission",
  "business_settings_approval",
  "page_portfolio",
  null],
  nextAction: {type: string enum=["reconnect_facebook",
  "approve_in_business_settings",
  "add_page_to_business_portfolio",
  "create_business_portfolio"],
  accountId?: string,
  connect?: string,
  url?: string,
  request?: string,
  consent?: string,
  fallbackUrl?: string},
  failureReason: ['string',
  'null'],
  approvedAt: ['string',
  'null'] format="date-time",
  checkedAt: ['string',
  'null'] format="date-time",
  pickedAutomatically: boolean}
```

## MediaContentType

```text
zernio-python/openapi.yaml:17315
string enum=["image/jpeg",
  "image/jpg",
  "image/png",
  "image/webp",
  "image/gif",
  "video/mp4",
  "video/mpeg",
  "video/quicktime",
  "video/avi",
  "video/x-msvideo",
  "video/webm",
  "video/x-m4v",
  "application/pdf",
  "audio/mpeg",
  "audio/mp4",
  "audio/aac",
  "audio/ogg",
  "audio/wav",
  "audio/webm",
  "audio/x-m4a",
  "application/x-subrip",
  "text/vtt"]
```

## MediaItem

```text
zernio-python/openapi.yaml:17193
{type?: string enum=["image",
  "video",
  "gif",
  "document"],
  url?: string format="uri",
  fileId?: string,
  accountId?: string,
  title?: string,
  altText?: string,
  filename?: string,
  size?: integer,
  mimeType?: string,
  thumbnail?: string format="uri",
  instagramThumbnail?: string format="uri",
  subtitles?: array of MediaSubtitle maxItems=20,
  tiktokProcessed?: boolean}
```

## MediaSubtitle

```text
zernio-python/openapi.yaml:17271
{url: string format="uri",
  language: string}
```

## MediaUploadResponse

```text
zernio-python/openapi.yaml:23584
{files?: array of UploadedFile}
```

## MessagingCarouselCard

```text
zernio-python/openapi.yaml:7076
{imageUrl?: string format="uri",
  video?: {url?: string format="uri",
  id?: string,
  thumbnailUrl?: string format="uri"},
  headline?: string maxLength=255,
  description?: string maxLength=255,
  callToAction?: string,
  linkUrl?: string}
```

## MessengerGreeting

```text
zernio-python/openapi.yaml:14934
{locale: string,
  text: string minLength=1 maxLength=160}
```

## MessengerIceBreakerLocale

```text
zernio-python/openapi.yaml:14940
{locale: string,
  call_to_actions: array of {question: string minLength=1 maxLength=80,
  payload: string minLength=1 maxLength=1000} minItems=1 maxItems=4}
```

## MetaAdSchedule

```text
zernio-python/openapi.yaml:18722
array of {dayOfWeek: string enum=["MONDAY",
  "TUESDAY",
  "WEDNESDAY",
  "THURSDAY",
  "FRIDAY",
  "SATURDAY",
  "SUNDAY"],
  startHour: integer minimum=0 maximum=23,
  endHour: integer minimum=1 maximum=24,
  timezoneType?: string enum=["USER",
  "ADVERTISER"] default="USER"} maxItems=168
```

## MetaAdsPlatformData

```text
zernio-python/openapi.yaml:18699
{bidStrategy?: BidStrategy,
  bidAmount?: number,
  roasAverageFloor?: number,
  dailyMinSpendTarget?: number,
  lifetimeMinSpendTarget?: number,
  customerLifecycle?: MetaCustomerLifecycle,
  adSchedule?: allOf(MetaAdSchedule) minItems=1}
```

## MetaAdsPlatformQueryBody

```text
zernio-python/openapi.yaml:3091
{accountId: string,
  adAccountId: string,
  level?: string enum=["ad",
  "adset",
  "campaign",
  "account"],
  fields?: array of string minItems=1 maxItems=100,
  breakdowns?: array of string minItems=1 maxItems=5,
  actionBreakdowns?: array of string maxItems=5,
  actionAttributionWindows?: array of string minItems=1,
  actionReportTime?: string,
  useUnifiedAttributionSetting?: boolean,
  filtering?: array of {field: string minLength=1,
  operator: string minLength=1,
  value: any} minItems=1 maxItems=25,
  datePreset?: string,
  fromDate?: string format="date",
  toDate?: string format="date",
  timeIncrement?: anyOf(string enum=["monthly",
  "all_days"],
  integer minimum=1 maximum=90),
  limit?: integer default=500 maximum=500,
  cursor?: string minLength=1}
```

## MetaAssignedUser

```text
zernio-python/openapi.yaml:8218
{id?: string,
  name?: string,
  tasks?: array of string}
```

## MetaBusinessUser

```text
zernio-python/openapi.yaml:8224
{id?: string,
  name?: string,
  email?: string,
  role?: string}
```

## MetaCallToActionLink

```text
zernio-python/openapi.yaml:25188
string
```

## MetaCatalogProduct

```text
zernio-python/openapi.yaml:6682
{id?: string,
  retailerId?: ['string',
  'null'],
  name?: string,
  description?: ['string',
  'null'],
  url?: ['string',
  'null'],
  imageUrl?: ['string',
  'null'],
  additionalImageUrls?: array of string,
  price?: ['string',
  'null'],
  salePrice?: ['string',
  'null'],
  currency?: ['string',
  'null'],
  availability?: ['string',
  'null'],
  condition?: ['string',
  'null'],
  brand?: ['string',
  'null'],
  category?: ['string',
  'null'],
  productType?: ['string',
  'null'],
  gtin?: ['string',
  'null'],
  inventory?: ['integer',
  'null'],
  visibility?: ['string',
  'null'],
  color?: ['string',
  'null'],
  size?: ['string',
  'null'],
  gender?: ['string',
  'null'],
  material?: ['string',
  'null'],
  pattern?: ['string',
  'null'],
  customLabels?: array of ['string',
  'null'],
  reviewStatus?: ['string',
  'null'],
  reviewRejectionReasons?: array of string}
```

## MetaCatalogProductInput

```text
zernio-python/openapi.yaml:6647
{retailerId?: string maxLength=100,
  name?: string maxLength=200,
  description?: string maxLength=9999,
  url?: string format="uri",
  imageUrl?: string format="uri",
  additionalImageUrls?: array of string format="uri" maxItems=20,
  price?: number,
  currency?: string,
  salePrice?: number,
  salePriceStartDate?: string,
  salePriceEndDate?: string,
  availability?: string enum=["in stock",
  "out of stock",
  "preorder",
  "available for order",
  "discontinued",
  "pending"],
  condition?: string enum=["new",
  "refurbished",
  "used"],
  brand?: string maxLength=100,
  category?: string maxLength=250,
  googleProductCategory?: string maxLength=250,
  productType?: string maxLength=750,
  gtin?: string maxLength=50,
  mpn?: string maxLength=100,
  inventory?: integer minimum=0,
  visibility?: string enum=["published",
  "staging"],
  color?: string maxLength=200,
  size?: string maxLength=200,
  gender?: string enum=["female",
  "male",
  "unisex"],
  material?: string maxLength=200,
  pattern?: string maxLength=100,
  customLabel0?: string maxLength=100,
  customLabel1?: string maxLength=100,
  customLabel2?: string maxLength=100,
  customLabel3?: string maxLength=100,
  customLabel4?: string maxLength=100}
```

## MetaCreativeFeatures

```text
zernio-python/openapi.yaml:25168
object
```

## MetaCustomerLifecycle

```text
zernio-python/openapi.yaml:18746
{strategy: string enum=["all_customers",
  "new_customers",
  "new_customers_excluding_engaged"],
  existingCustomerAudienceIds?: array of string,
  engagedAudienceIds?: array of string}
```

## MetaDatasetAudit

```text
zernio-python/openapi.yaml:2651
{accountId: string,
  adAccountId: string,
  dataset: oneOf(null,
  {id: string,
  name: string,
  lastFiredAt: ['string',
  'null'] format="date-time",
  automaticMatching: boolean,
  automaticMatchingKeys: array of string,
  firstPartyCookies: ['boolean',
  'null']}),
  datasets: array of {id: string,
  name: string,
  lastFiredAt: ['string',
  'null'] format="date-time"},
  window: {from: string format="date-time",
  to: string format="date-time"},
  events: array of {name: string,
  last7Days: integer,
  last24Hours: integer,
  lastSeenHour: ['string',
  'null'] format="date-time",
  daily: array of {date: string format="date",
  count: integer},
  serverSharePct: ['number',
  'null'],
  matchQuality: ['number',
  'null'],
  matchKeys: array of {key: string,
  coveragePct: number},
  diagnostics: array of {title: string,
  description: string,
  solution: string,
  affectedPct: number,
  affectedEvents: integer,
  totalEvents: integer},
  dedup: array of {key: string,
  browserWithKeyPct: number,
  serverWithKeyPct: number,
  browserDedupedPct: number}},
  findings: array of {id: string,
  severity: string enum=["high",
  "medium",
  "low"],
  title: string,
  detail: string,
  eventName?: string,
  fix: {by: string enum=["zernio",
  "you",
  "meta"],
  label: string,
  steps: array of string,
  url?: string}},
  unavailable: array of {id: string,
  reason: string},
  checkedAt: string format="date-time"}
```

## MetaFeedUpload

```text
zernio-python/openapi.yaml:6729
{id?: string,
  url?: ['string',
  'null'],
  startTime?: ['string',
  'null'],
  endTime?: ['string',
  'null'],
  errorCount?: integer,
  warningCount?: integer,
  itemsDetected?: integer,
  itemsDeleted?: integer}
```

## MetaInstagramIdentityRef

```text
zernio-python/openapi.yaml:6945
{igUserId: string,
  username: string,
  profilePictureUrl?: string}
```

## MetaLeadForm

```text
zernio-python/openapi.yaml:6852
{id: string,
  name?: string,
  status?: string,
  locale?: string,
  created_time?: string format="date-time",
  page_id?: string,
  leads_count?: integer,
  organic_leads_count?: integer,
  expired_leads_count?: integer,
  privacy_policy?: {url?: string format="uri",
  link_text?: string},
  custom_disclaimer?: object,
  privacy_policy_url?: string format="uri",
  follow_up_action_url?: string format="uri",
  follow_up_action_text?: string,
  question_page_custom_headline?: string,
  is_optimized_for_quality?: boolean,
  block_display_for_non_targeted_viewer?: boolean,
  allow_organic_lead?: boolean,
  tracking_parameters?: array of {key?: string,
  value?: string},
  legal_content?: {id?: string,
  privacy_policy?: {url?: string format="uri",
  link_text?: string},
  custom_disclaimer?: object},
  context_card?: {id?: string,
  title?: string,
  style?: string enum=["LIST_STYLE",
  "PARAGRAPH_STYLE"],
  content?: array of string,
  button_text?: string,
  cover_photo?: {id?: string}},
  thank_you_page?: {id?: string,
  title?: string,
  body?: string,
  button_text?: string,
  button_type?: string,
  website_url?: string format="uri",
  enable_messenger?: boolean,
  status?: string,
  lead_gen_use_case?: string,
  business_phone_number?: string,
  country_code?: string},
  questions?: array of {id?: string,
  key?: string,
  label?: string,
  type?: string,
  inline_context?: string,
  options?: array of {key?: string,
  value?: string},
  conditional_questions_group_id?: string,
  conditional_questions_choices?: array of object,
  dependent_conditional_questions?: array of object}}
```

## MetaMessageExtensions

```text
zernio-python/openapi.yaml:25156
array of {type: string enum=["whatsapp"]} minItems=1 maxItems=1
```

## MetaPageOwnership

```text
zernio-python/openapi.yaml:8192
{id?: string,
  name?: string,
  business?: {id?: string,
  name?: string},
  instagramBusinessAccount?: {id?: string,
  username?: string}}
```

## MetaPagePartner

```text
zernio-python/openapi.yaml:8209
{businessId?: string,
  name?: string,
  permittedTasks?: array of string}
```

## MetaPlacementAssets

```text
zernio-python/openapi.yaml:25043
{defaultImageUrl?: string format="uri",
  defaultVideoUrl?: string format="uri",
  defaultVideoId?: string minLength=1,
  defaultThumbnailUrl?: string format="uri",
  rules: array of {imageUrl?: string format="uri",
  videoUrl?: string format="uri",
  videoId?: string minLength=1,
  thumbnailUrl?: string format="uri",
  headline?: string minLength=1 maxLength=255,
  body?: string minLength=1,
  description?: string minLength=1 maxLength=255,
  placements: {publisherPlatforms?: array of string enum=["facebook",
  "instagram",
  "threads",
  "messenger",
  "audience_network",
  "whatsapp"],
  facebookPositions?: array of string enum=["feed",
  "right_hand_column",
  "marketplace",
  "story",
  "search",
  "instream_video",
  "facebook_reels",
  "facebook_reels_overlay",
  "profile_feed",
  "notification"],
  instagramPositions?: array of string enum=["stream",
  "story",
  "explore",
  "explore_home",
  "reels",
  "profile_feed",
  "ig_search",
  "profile_reels"],
  messengerPositions?: array of string enum=["messenger_home",
  "sponsored_messages",
  "story"],
  audienceNetworkPositions?: array of string enum=["classic",
  "rewarded_video"],
  threadsPositions?: array of string enum=["threads_stream"],
  whatsappPositions?: array of string enum=["status"],
  devicePlatforms?: array of string enum=["mobile",
  "desktop"]}} minItems=1 maxItems=10}
```

## MetaProductCatalog

```text
zernio-python/openapi.yaml:6639
{id?: string,
  name?: string,
  vertical?: ['string',
  'null'],
  productCount?: integer,
  businessId?: ['string',
  'null']}
```

## MetaProductFeed

```text
zernio-python/openapi.yaml:6711
{id?: string,
  name?: string,
  productCount?: integer,
  schedule?: {interval?: string,
  url?: string,
  hour?: ['integer',
  'null'],
  dayOfWeek?: ['string',
  'null']},
  createdTime?: ['string',
  'null'],
  latestUpload?: oneOf(MetaFeedUpload,
  null)}
```

## MetaProductSet

```text
zernio-python/openapi.yaml:6740
{id?: string,
  name?: string,
  productCount?: integer,
  filter?: ['object',
  'null']}
```

## MetaPromotion

```text
zernio-python/openapi.yaml:25181
['object',
  'null']
```

## MetaRecoveredWrites

```text
zernio-python/openapi.yaml:25885
array of {type: string enum=["campaign",
  "adset",
  "ad"],
  id: string,
  adopted?: boolean,
  repostedAfter?: string enum=["server_error"]}
```

## MetaSavedAudience

```text
zernio-python/openapi.yaml:24453
{id?: string,
  name?: ['string',
  'null'],
  description?: ['string',
  'null'],
  approximateCountLowerBound?: ['integer',
  'null'],
  approximateCountUpperBound?: ['integer',
  'null'],
  runStatus?: ['string',
  'null'],
  sentenceLines?: array of any,
  targeting?: ['object',
  'null'],
  createdAt?: ['string',
  'null'],
  updatedAt?: ['string',
  'null']}
```

## MetricDefinition

```text
zernio-python/openapi.yaml:3685
{name: string,
  description: string,
  unit: string enum=["count",
  "milliseconds",
  "percent",
  "seconds",
  "minutes",
  "ratio",
  "money",
  "position",
  "score"],
  additive: boolean,
  source: string enum=["stored",
  "live"],
  platforms: array of string,
  freshness: string,
  granularities: array of string enum=["total",
  "day",
  "week",
  "month"]}
```

## MetricEntity

```text
zernio-python/openapi.yaml:3560
{entity: string enum=["posts",
  "accounts",
  "inbox",
  "insights",
  "ads",
  "campaigns",
  "ad-accounts"],
  path: string,
  requiredScope: array of string,
  maxScopeIds: object,
  maxRangeDays: integer,
  defaultRangeDays: anyOf(integer,
  null),
  granularities: array of string enum=["total",
  "day",
  "week",
  "month"],
  sorts: array of string,
  maxSortedRows: anyOf(integer,
  null),
  includes: array of {name: string,
  description: string,
  platforms: anyOf(array of string,
  null),
  maxRangeDays: anyOf(integer,
  null)},
  groupBy: array of {name: string,
  description: string,
  maxCardinality: integer},
  attributions: array of {name: string,
  description: string,
  maxRangeDays: integer},
  origins: array of string,
  metrics: array of MetricDefinition}
```

## MetricsCatalogResponse

```text
zernio-python/openapi.yaml:3521
{data: array of MetricEntity,
  pagination: MetricsPagination}
```

## MetricsFreshness

```text
zernio-python/openapi.yaml:3546
{stale: boolean,
  staleSince: ['string',
  'null']}
```

## MetricsPagination

```text
zernio-python/openapi.yaml:3533
{nextCursor: ['string',
  'null'],
  hasMore: boolean}
```

## Money

```text
zernio-python/openapi.yaml:9148
{currencyCode: string,
  units: string,
  nanos?: integer}
```

## MoneyAmount

```text
zernio-python/openapi.yaml:18692
{amount: string,
  currencyCode: string}
```

## OAuthApp

```text
zernio-python/openapi.yaml:6008
{id: string,
  platform: string,
  label: string,
  clientId: string,
  scopeAreas: array of string enum=["posting",
  "analytics",
  "comments",
  "messaging"],
  status: string enum=["ok",
  "unchecked",
  "invalid"],
  lastCheckedAt?: ['string',
  'null'] format="date-time",
  lastError?: ['string',
  'null'],
  accountCount: integer,
  redirectUri: string format="uri",
  callbackOnConnectDomain?: boolean,
  webhook?: {callbackUrl: string format="uri",
  verifyToken: string,
  object: OAuthAppWebhookObject,
  fields: array of string},
  sharedWebhookUrl?: ['string',
  'null'] format="uri",
  hasSlackSigningSecret?: boolean,
  slackEvents?: {requestUrl: string format="uri",
  botEvents: array of string},
  createdAt: string format="date-time"}
```

## OAuthAppSetup

```text
zernio-python/openapi.yaml:6061
{platform: string,
  redirectUri: string format="uri",
  coreScopes: array of string,
  scopeAreas: array of {area: string enum=["posting",
  "analytics",
  "comments",
  "messaging"],
  scopes: array of string}}
```

## OAuthAppWebhookObject

```text
zernio-python/openapi.yaml:6057
string enum=["page",
  "instagram"]
```

## OAuthClientRegistration

```text
zernio-python/openapi.yaml:8417
{client_id: string,
  client_name: string,
  client_secret: string,
  client_id_issued_at: integer,
  client_secret_expires_at: integer,
  redirect_uris: array of string format="uri",
  grant_types: array of string enum=["authorization_code",
  "refresh_token"],
  response_types: array of string enum=["code"],
  token_endpoint_auth_method: string enum=["none",
  "client_secret_post",
  "client_secret_basic"],
  scope: string,
  logo_uri?: string format="uri",
  registration_access_token?: string,
  registration_client_uri?: string format="uri"}
```

## OAuthError

```text
zernio-python/openapi.yaml:8399
{error: string,
  error_description?: string}
```

## OAuthTokenResponse

```text
zernio-python/openapi.yaml:8408
{access_token: string,
  token_type: string enum=["bearer"],
  expires_in: integer,
  refresh_token: string,
  scope: string}
```

## OpenHours

```text
zernio-python/openapi.yaml:20769
array of {days: array of integer minimum=0 maximum=6,
  timezone: string,
  start: string,
  end: string,
  exdates?: array of string format="date"}
```

## OpenedManagedAdAccount

```text
zernio-python/openapi.yaml:31798
{state: string enum=["open",
  "requested"],
  account: {id: string,
  enrollmentId?: ['string',
  'null'],
  accountId: ['string',
  'null'],
  platform: string enum=["metaads",
  "googleads"],
  adAccountId: ['string',
  'null'],
  name: string,
  status: ManagedAdAccountStatus,
  currency: string,
  timeZone: string,
  feeBps: integer,
  createdAt: string format="date-time",
  pageConnection: ManagedPageConnection},
  managedByZernio: boolean,
  conversions?: {state?: string enum=["connected",
  "needs_tag",
  "not_connected"],
  automatic?: boolean,
  destinations?: array of {destinationId?: string,
  eventNames?: array of string},
  pixelId?: string,
  missedEvents?: array of {eventName?: string,
  reason?: string},
  reason?: string},
  waitingFor?: string enum=["enrollment",
  "capacity",
  "provisioning"],
  takingLonger?: boolean,
  message?: string,
  enrollment?: {id?: ['string',
  'null'],
  status?: ['string',
  'null'],
  apply?: string}}
```

## OrgConnection

```text
zernio-python/openapi.yaml:5376
{id?: string,
  provider?: string enum=["google",
  "microsoft"],
  status?: string enum=["pending",
  "active",
  "revoked"],
  profileId?: string,
  areas?: array of string enum=["email",
  "calendar",
  "files",
  "contacts"],
  domain?: ['string',
  'null'],
  tenantId?: ['string',
  'null'],
  adminEmail?: ['string',
  'null'],
  allowedEmails?: array of string,
  lastError?: ['string',
  'null'],
  verifiedAt?: ['string',
  'null'] format="date-time",
  createdAt?: string format="date-time",
  setup?: {type?: string enum=["google_domain_wide_delegation",
  "microsoft_admin_consent"],
  dnsRecord?: {type?: string enum=["TXT"],
  host?: string,
  value?: string},
  adminConsoleUrl?: string format="uri",
  clientId?: ['string',
  'null'],
  scopes?: array of string,
  directoryScope?: string,
  adminConsentUrl?: ['string',
  'null'] format="uri",
  applicationPermissions?: array of string,
  steps?: array of string}}
```

## OwnedPhoneNumber

```text
zernio-python/openapi.yaml:10067
{_id?: string,
  phoneNumber?: string,
  label?: ['string',
  'null'] maxLength=64,
  requestedPhoneNumber?: string,
  purchaseIntentId?: string,
  country?: string,
  numberType?: string,
  status?: string enum=["pending_payment",
  "pending_regulatory",
  "regulatory_declined",
  "provisioning",
  "verifying",
  "active",
  "suspended",
  "releasing",
  "released"],
  profileId?: oneOf({_id?: string,
  name?: ['string',
  'null']},
  string),
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time",
  telnyxOrderId?: ['string',
  'null'],
  telnyxAdvancedOrderId?: string,
  registrantName?: ['string',
  'null'],
  endUserFirstName?: ['string',
  'null'],
  endUserLastName?: ['string',
  'null'],
  regulatoryDeclineReason?: ['string',
  'null'],
  regulatoryReviewComment?: string,
  regulatoryInfoStatus?: string,
  onfidoVerificationUrl?: ['string',
  'null'],
  verifyUrl?: ['string',
  'null'],
  onfidoOpened?: boolean,
  metaPreverifiedId?: string,
  metaVerificationStatus?: string enum=["pending",
  "code_requested",
  "verified",
  "expired"],
  metaVerifiedAt?: string format="date-time",
  metaVerificationExpiresAt?: string format="date-time",
  metaPoolAddRejectedAt?: string format="date-time",
  socialAccountId?: ['string',
  'null'],
  ownerAccountId?: ['string',
  'null'],
  sipTrunkId?: ['string',
  'null'],
  whatsAppRequested?: boolean,
  smsRequested?: boolean,
  provisionedAt?: string format="date-time",
  activatedAt?: string format="date-time",
  connectedAt?: string format="date-time",
  suspendedAt?: string format="date-time",
  releasedAt?: string format="date-time",
  signupError?: string,
  signupErrorAt?: string format="date-time",
  signupErrorStep?: string,
  monthlyCents?: integer,
  hostedByZernio?: boolean,
  smsCapable?: boolean,
  mmsCapable?: boolean,
  domesticOnly?: boolean,
  smsRegistrationPending?: boolean,
  smsSendApproved?: boolean,
  smsBrandName?: ['string',
  'null'],
  smsInboundWhileOff?: {lastAt?: string format="date-time",
  count?: integer},
  features?: {calls?: boolean,
  whatsapp?: boolean,
  smsPending?: boolean},
  callingEnabled?: boolean,
  forwardTo?: string,
  sipAuthUsername?: string,
  callerIdVerifiedAt?: string format="date-time",
  maxCallDurationSeconds?: integer,
  recordingEnabled?: boolean,
  transcriptionEnabled?: boolean,
  transcriptionLanguage?: string enum=["auto",
  "en",
  "es"],
  callIconCountries?: array of string,
  forwardCallerId?: string enum=["business",
  "caller"],
  pstnVoiceEnabled?: boolean,
  pstnForwardTo?: string,
  ringInBrowser?: boolean,
  voicemailEnabled?: boolean,
  voicemailGreeting?: string,
  businessHoursEnabled?: boolean,
  businessHoursTimezone?: string,
  businessHours?: array of {day?: integer,
  open?: string,
  close?: string},
  blockedCallers?: array of string,
  ivrEnabled?: boolean,
  ivrPrompt?: string,
  ivrOptions?: array of {digit?: string,
  forwardTo?: string,
  label?: string}}
```

## Pagination

```text
zernio-python/openapi.yaml:20161
{page?: integer,
  limit?: integer,
  total?: integer,
  pages?: integer}
```

## PayoutBatch

```text
zernio-python/openapi.yaml:5871
{id: string,
  campaignId: ['string',
  'null'],
  status: string enum=["awaiting_payment",
  "paying",
  "paid",
  "partially_failed",
  "failed",
  "expired"],
  method: string enum=["card"],
  amountCents: integer,
  feeCents: integer,
  totalCents: integer,
  items: array of PayoutBatchItem,
  paidAt: ['string',
  'null'] format="date-time",
  releasesAt: ['string',
  'null'] format="date-time",
  finishedAt: ['string',
  'null'] format="date-time",
  createdAt: string format="date-time"}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · GoogleStructuredSnippet to ManagedAdReview](118-models.md)

Next · [Version 1 models · PayoutBatchItem to RcsAgentProfile](120-models.md)
