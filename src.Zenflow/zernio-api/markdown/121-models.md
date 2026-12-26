# Version 1 models · RcsBrand to TikTokSmartPlusReviewStatus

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

## RcsBrand

```text
zernio-python/openapi.yaml:6385
allOf(RcsBrandInput,
  {id?: string,
  status?: string enum=["draft",
  "vetting",
  "verified",
  "rejected"],
  createdAt?: string format="date-time"})
```

## RcsBrandInput

```text
zernio-python/openapi.yaml:6355
{displayName: string maxLength=100,
  legalName: string maxLength=100,
  legalEntityType: string enum=["LIMITED_LIABILITY_COMPANY",
  "SOLE_PROPRIETORSHIP",
  "PARTNERSHIP",
  "CORPORATION",
  "S_CORPORATION"],
  organizationType: string enum=["PRIVATE_PROFIT",
  "PUBLIC_PROFIT",
  "NON_PROFIT",
  "GOVERNMENT"],
  websiteUrl: string format="uri",
  taxId: string,
  stockSymbol?: string,
  address: {line1: string,
  line2?: string,
  city: string,
  state?: string,
  postalCode: string,
  country: string enum=["US",
  "GB",
  "AT",
  "BD",
  "BR",
  "CD",
  "DE",
  "ES",
  "FR",
  "IN",
  "IT",
  "MX",
  "NG",
  "NL",
  false,
  "PT",
  "SE",
  "SG",
  "ZA"]},
  contact: {firstName: string,
  lastName: string,
  title?: string,
  email: string format="email",
  phone: string}}
```

## RcsCapability

```text
zernio-python/openapi.yaml:6605
{phoneNumber?: string,
  rcsCapable?: boolean,
  features?: array of string}
```

## RcsCard

```text
zernio-python/openapi.yaml:6567
{title?: string maxLength=200,
  description?: string maxLength=2000,
  media?: RcsMedia,
  suggestions?: array of RcsSuggestion maxItems=4}
```

## RcsCarrierApproval

```text
zernio-python/openapi.yaml:6465
{approvalId?: string,
  scope?: string enum=["carrier",
  "hub",
  "bot"],
  status?: string enum=["PENDING",
  "SUBMITTED",
  "APPROVED",
  "REJECTED"],
  carrier?: ['string',
  'null'],
  approvedAt?: ['string',
  'null'] format="date-time",
  rejectedReason?: ['string',
  'null']}
```

## RcsContent

```text
zernio-python/openapi.yaml:6575
oneOf({type: string enum=["text"],
  text: string maxLength=3072,
  suggestions?: array of RcsSuggestion maxItems=11},
  {type: string enum=["media"],
  media: RcsMedia,
  suggestions?: array of RcsSuggestion maxItems=11},
  {type: string enum=["card"],
  card: RcsCard,
  orientation?: string enum=["VERTICAL",
  "HORIZONTAL"] default="VERTICAL",
  thumbnailAlignment?: string enum=["LEFT",
  "RIGHT"] default="LEFT",
  suggestions?: array of RcsSuggestion maxItems=11},
  {type: string enum=["carousel"],
  cards: array of RcsCard minItems=2 maxItems=10,
  cardWidth?: string enum=["SMALL",
  "MEDIUM"] default="MEDIUM",
  suggestions?: array of RcsSuggestion maxItems=11})
```

## RcsLaunchRequest

```text
zernio-python/openapi.yaml:6422
{companyOverview: string maxLength=2000,
  agentOverview: string maxLength=2000,
  interactions: array of {type: string enum=["TRANSACTIONAL_UPDATES",
  "CUSTOMER_SUPPORT",
  "LOYALTY_OR_REWARD",
  "MARKETING_OR_PROMOTIONAL",
  "ACCOUNT_ALERTS",
  "TWO_WAY_CONVERSATION",
  "OTHER"],
  description?: string} minItems=1,
  messageExamples: array of string maxLength=2000 minItems=3 maxItems=10,
  consent: {optInMethods: array of {type: string enum=["SMS",
  "WEBSITE",
  "MOBILE_APP",
  "QR_CODE",
  "SALE_POINT",
  "OTHER"],
  description?: string} minItems=1,
  callToAction: string,
  callToActionUrl?: string format="uri",
  callToActionMediaUrl?: string format="uri",
  doubleOptIn: boolean,
  doubleOptInMessage?: string,
  optInMessage: string,
  helpResponse: string,
  optOutResponse: string},
  testVideoUrl: string format="uri",
  additionalInformation?: string maxLength=2000}
```

## RcsMedia

```text
zernio-python/openapi.yaml:6560
{url: string format="uri",
  thumbnailUrl?: string format="uri",
  height?: string enum=["SHORT",
  "MEDIUM",
  "TALL"] default="MEDIUM"}
```

## RcsSuggestion

```text
zernio-python/openapi.yaml:6508
oneOf({type: string enum=["reply"],
  text: string maxLength=25,
  postbackData?: string},
  {type: string enum=["dial"],
  text: string maxLength=25,
  phoneNumber: string,
  postbackData?: string},
  {type: string enum=["openUrl"],
  text: string maxLength=25,
  url: string format="uri",
  application?: string enum=["BROWSER",
  "WEBVIEW"] default="BROWSER",
  webviewViewMode?: string enum=["FULL",
  "HALF",
  "TALL"] default="FULL",
  postbackData?: string},
  {type: string enum=["viewLocation"],
  text: string maxLength=25,
  latitude?: number,
  longitude?: number,
  query?: string,
  label?: string,
  postbackData?: string},
  {type: string enum=["shareLocation"],
  text: string maxLength=25,
  postbackData?: string},
  {type: string enum=["calendarEvent"],
  text: string maxLength=25,
  startTime: string format="date-time",
  endTime: string format="date-time",
  title: string maxLength=100,
  description?: string maxLength=500,
  postbackData?: string})
```

## RcsTestDevice

```text
zernio-python/openapi.yaml:6474
{testDeviceId?: string,
  phoneNumber?: string,
  inviteStatus?: string enum=["PENDING",
  "ACCEPTED",
  "DECLINED"]}
```

## RecyclingConfig

```text
zernio-python/openapi.yaml:17563
{enabled?: boolean default=true,
  gap?: integer minimum=1,
  gapFreq?: string enum=["week",
  "month"] default="month",
  startDate?: string format="date-time",
  expireCount?: ['integer',
  'null'] minimum=1,
  expireDate?: ['string',
  'null'] format="date-time",
  contentVariations?: array of string maxItems=20}
```

## RecyclingState

```text
zernio-python/openapi.yaml:17612
{enabled?: boolean,
  gap?: integer,
  gapFreq?: string enum=["week",
  "month"],
  startDate?: string format="date-time",
  expireCount?: integer,
  expireDate?: string format="date-time",
  contentVariations?: array of string,
  contentVariationIndex?: integer,
  recycleCount?: integer,
  nextRecycleAt?: string format="date-time",
  lastRecycledAt?: string format="date-time"}
```

## RedditComment

```text
zernio-python/openapi.yaml:8093
{id?: string,
  fullname?: string,
  parentId?: string,
  author?: string,
  body?: string,
  permalink?: string,
  createdUtc?: number,
  score?: integer,
  numReplies?: integer,
  depth?: integer,
  isSubmitter?: boolean,
  edited?: boolean,
  stickied?: boolean,
  distinguished?: ['string',
  'null']}
```

## RedditPlatformData

```text
zernio-python/openapi.yaml:19842
{subreddit?: string,
  title?: string maxLength=300,
  url?: string format="uri",
  forceSelf?: boolean,
  flairId?: string,
  flairText?: string,
  nsfw?: boolean default=false,
  spoiler?: boolean default=false,
  sendreplies?: boolean default=true,
  nativeVideo?: boolean default=true,
  videogif?: boolean,
  videoPosterUrl?: string format="uri"}
```

## RedditPost

```text
zernio-python/openapi.yaml:8070
{id?: string,
  fullname?: string,
  title?: string,
  author?: string,
  subreddit?: string,
  url?: string,
  permalink?: string,
  selftext?: string,
  createdUtc?: number,
  score?: integer,
  numComments?: integer,
  over18?: boolean,
  stickied?: boolean,
  flairText?: ['string',
  'null'],
  isGallery?: boolean,
  galleryImages?: array of string format="uri"}
```

## ResponseTimeBucket

```text
zernio-python/openapi.yaml:5050
{label: string,
  lowerSeconds: integer,
  upperSeconds: ['integer',
  'null']}
```

## ReviewWebhookReview

```text
zernio-python/openapi.yaml:12946
{id: string,
  platform: string enum=["googlebusiness",
  "facebook"],
  rating: ['integer',
  'null'] minimum=1 maximum=5,
  recommendationType?: string enum=["positive",
  "negative"],
  text: string,
  reviewer: {id: ['string',
  'null'],
  name: string,
  profileImage: ['string',
  'null']},
  createdAt: string format="date-time",
  hasReply: boolean,
  reply?: {text: string,
  createdAt: string format="date-time"},
  replies?: array of {id: string,
  text: string,
  createdAt: string format="date-time",
  parentId: ['string',
  'null'],
  fromPage: boolean,
  author: {id: ['string',
  'null'],
  name: ['string',
  'null']}},
  reviewUrl?: string,
  photos?: array of {url: string format="uri"}}
```

## RfPrediction

```text
zernio-python/openapi.yaml:7059
{predictionId?: string,
  status?: string,
  budget?: ['number',
  'null'],
  reach?: ['integer',
  'null'],
  impressions?: ['integer',
  'null'],
  minBudget?: ['number',
  'null'],
  maxBudget?: ['number',
  'null'],
  minReach?: ['integer',
  'null'],
  maxReach?: ['integer',
  'null'],
  frequencyCap?: ['integer',
  'null'],
  startTime?: ['integer',
  'null'],
  stopTime?: ['integer',
  'null'],
  expiresAt?: ['string',
  'null']}
```

## SalesSettings

```text
zernio-python/openapi.yaml:21422
{_id: string,
  platform: string enum=["paddle",
  "whopads",
  "chargebee"],
  forwardSales: boolean,
  forwardSalesSince: ['string',
  'null'] format="date-time"}
```

## SalesforceSettings

```text
zernio-python/openapi.yaml:21757
{_id: string,
  platform: string enum=["salesforce"],
  orgId: string,
  orgName: ['string',
  'null'],
  environment: string enum=["production",
  "sandbox"],
  instanceUrl: string format="uri",
  installedBy: ['string',
  'null'],
  syncContacts: boolean,
  logMessages: boolean,
  createAs: string enum=["lead",
  "contact"],
  logDeliveryStatus: boolean,
  syncIssue: {code: string,
  message: string,
  at: string format="date-time"},
  useOpportunitiesInResults: boolean,
  reportOpportunitiesToAds: boolean}
```

## ScheduledAutomationCheck

```text
zernio-python/openapi.yaml:28276
{id: string,
  automationId: string,
  checkedAt: string format="date-time",
  outcome: string enum=["triggered",
  "no_match",
  "cooldown",
  "daily_limit",
  "failed",
  "paused"],
  evaluated: integer,
  analyticsSyncedAt: ['string',
  'null'] format="date-time",
  matched: array of {postId?: string,
  accountId?: string,
  platform?: string,
  url?: ['string',
  'null'],
  filter?: array of AutomationFactResult},
  actions: array of allOf(AutomationRunResult,
  {postId?: string}),
  error: ['string',
  'null']}
```

## ScheduledAutomationDefinition

```text
zernio-python/openapi.yaml:27813
{name: string minLength=1 maxLength=200,
  status?: string enum=["active",
  "paused"] default="active",
  trigger: AutomationPostSchedule,
  subjects: AutomationPostSubjects,
  filter?: AutomationFactCondition,
  steps: array of oneOf(AutomationNotifyStep,
  AutomationBoostStep) minItems=1 maxItems=10,
  limits?: AutomationEventLimits}
```

## ScheduledEmail

```text
zernio-python/openapi.yaml:20476
{id?: string,
  accountId?: string,
  status?: string enum=["scheduled",
  "sending",
  "sent",
  "failed",
  "cancelled"],
  scheduledFor?: string format="date-time",
  holdAsDraft?: boolean,
  draftId?: ['string',
  'null'],
  to?: array of EmailAddress,
  subject?: ['string',
  'null'],
  contentNotRetained?: boolean,
  replyToMessageId?: ['string',
  'null'],
  metadata?: ['object',
  'null'],
  sentAt?: ['string',
  'null'] format="date-time",
  sentMessageId?: ['string',
  'null'],
  sentThreadId?: ['string',
  'null'],
  error?: ['string',
  'null'],
  createdAt?: string format="date-time"}
```

## SendEmailRequest

```text
zernio-python/openapi.yaml:20496
{accountId: string,
  to: array of EmailAddress minItems=1 maxItems=100,
  cc?: array of EmailAddress maxItems=100,
  bcc?: array of EmailAddress maxItems=100,
  replyTo?: array of EmailAddress maxItems=5,
  fromName?: string maxLength=200,
  from?: string format="email",
  appendSignature?: boolean,
  signatureId?: string,
  subject: string maxLength=998,
  text?: string,
  html?: string,
  attachments?: array of {filename: string,
  contentType: string,
  url?: string format="uri",
  base64?: string,
  contentId?: string} maxItems=20,
  headers?: object,
  metadata?: object,
  scheduledFor?: string format="date-time",
  holdAsDraft?: boolean,
  trackOpens?: boolean,
  trackLinks?: boolean,
  trackReplies?: boolean}
```

## SequenceAutomationDefinition

```text
zernio-python/openapi.yaml:27833
{name: string minLength=1 maxLength=200,
  description?: string,
  status?: string enum=["draft",
  "active",
  "paused"] default="active",
  trigger: {type: string,
  profileId: string,
  accountId: string},
  steps: array of AutomationSequenceStep maxItems=50,
  limits?: {stopOn?: array of string enum=["reply",
  "unsubscribe"]}}
```

## SetPostCommentsEnabledRequest

```text
zernio-python/openapi.yaml:8348
{platform: string,
  accountId?: string,
  enabled: boolean}
```

## SetPostCommentsEnabledResponse

```text
zernio-python/openapi.yaml:8364
{success?: boolean,
  commentsEnabled?: boolean,
  platformPostId?: string,
  accountId?: string,
  message?: string}
```

## SharedAdAccount

```text
zernio-python/openapi.yaml:31606
{id: string,
  name?: string,
  businessId?: string}
```

## SingleAdWithIssues

```text
zernio-python/openapi.yaml:25928
allOf(AdFields,
  {id?: string},
  AdIssues)
```

## SlackPlatformData

```text
zernio-python/openapi.yaml:20061
{threadTs?: string,
  unfurlLinks?: boolean,
  unfurlMedia?: boolean,
  username?: string,
  iconUrl?: string}
```

## SmsOptOutRequest

```text
zernio-python/openapi.yaml:5370
{accountId: string,
  phone: string}
```

## SmsRegistrationReviewRequest

```text
zernio-python/openapi.yaml:6623
{id?: string,
  intro?: string,
  points?: array of {id: string,
  title: string,
  detail: string,
  answer: string enum=["text",
  "link",
  "file",
  "link_or_file"]}}
```

## SnapchatPlatformData

```text
zernio-python/openapi.yaml:19832
{contentType?: string enum=["story",
  "saved_story",
  "spotlight"] default="story"}
```

## SocialAccount

```text
zernio-python/openapi.yaml:21939
{_id: string,
  platform: string enum=["tiktok",
  "instagram",
  "facebook",
  "youtube",
  "linkedin",
  "twitter",
  "threads",
  "pinterest",
  "reddit",
  "bluesky",
  "googlebusiness",
  "googlechat",
  "telegram",
  "snapchat",
  "discord",
  "slack",
  "whatsapp",
  "shopify",
  "wordpress",
  "wix",
  "linkedinads",
  "metaads",
  "pinterestads",
  "tiktokads",
  "xads",
  "googleads",
  "openaiads",
  "redditads",
  "dv360ads",
  "sms",
  "phone",
  "rcs",
  "whopads",
  "applovinads",
  "snapchatads",
  "taboolaads",
  "outbrainads",
  "criteoads",
  "spotifyads",
  "quoraads",
  "nextdoorads",
  "adrollads",
  "klaviyo",
  "attentive",
  "mailchimp",
  "kit",
  "customendpoint",
  "impact",
  "awin",
  "google",
  "microsoft",
  "imap",
  "hubspot",
  "salesforce",
  "webflow",
  "webhook",
  "googleanalytics",
  "imessage",
  "tiktokshop",
  "microsoftads",
  "line",
  "wechat",
  "googletagmanager",
  "stripe",
  "paddle",
  "chargebee",
  "revenuecat",
  "googlesearchconsole",
  "campaignmanager360",
  "tradedeskads",
  "tradedeskdsp",
  "appleads",
  "amazonads",
  "gohighlevel"],
  profileId: oneOf(string,
  Profile),
  username?: string,
  displayName?: string,
  capabilities?: EmailCapabilities,
  platformUserId?: string,
  scopeAreas?: array of string,
  oauthAppId?: ['string',
  'null'],
  tiktokAccountType?: string enum=["business",
  "personal",
  "unknown"],
  profilePicture?: ['string',
  'null'],
  profileUrl?: string,
  isActive: boolean,
  needsReconnection?: boolean,
  followersCount?: number,
  followersLastUpdated?: string format="date-time",
  parentAccountId?: ['string',
  'null'],
  enabled?: boolean,
  metaAdsSyncEnabled?: boolean,
  managedByZernio?: boolean,
  rateLimitedUntil?: ['string',
  'null'] format="date-time",
  metadata?: object}
```

## StagedAdChange

```text
zernio-python/openapi.yaml:28921
{id: string,
  type: string enum=["campaign_status",
  "ad_set_status",
  "ad_status",
  "campaign_update",
  "ad_set_update",
  "ad_update",
  "campaign_targeting",
  "ad_create",
  "campaign_create",
  "ad_set_create",
  "operation"],
  request?: {operation: string enum=["addAccountCallAssets",
  "addAccountCallouts",
  "addAccountSitelinks",
  "addAccountStructuredSnippets",
  "addAdKeywords",
  "applyGoogleRecommendations",
  "archiveLeadForm",
  "assignAdAccountUser",
  "assignPageUser",
  "attachAdGroupAssets",
  "attachAdLabel",
  "attachCampaignAssets",
  "boostPost",
  "bulkUpdateAdCampaignStatus",
  "createAdAudience",
  "createAdCreative",
  "createAdLabel",
  "createAdNegativeKeywordList",
  "createBidStrategy",
  "createCallAd",
  "createConversionAction",
  "createCtwaAd",
  "createCustomConversionGoal",
  "createGoogleAssetGroup",
  "createHighDemandPeriod",
  "createLeadForm",
  "createMessagingAd",
  "createSharedBudget",
  "createValueRuleSet",
  "deleteAd",
  "deleteAdAudience",
  "deleteAdCampaign",
  "deleteAdCreative",
  "deleteAdNegativeKeywordList",
  "deleteAdSet",
  "deleteAdVideo",
  "deleteValueRuleSet",
  "detachAdLabel",
  "dismissGoogleRecommendations",
  "duplicateAd",
  "duplicateAdCampaign",
  "duplicateAdSet",
  "editAdNegativeKeywordListKeywords",
  "editCampaignNegativeKeywordLists",
  "editCampaignNegativeKeywords",
  "editGoogleAssetGroupAssets",
  "inviteAdAccountToManager",
  "inviteAdAccountUser",
  "removeAccountCallAsset",
  "removeAccountCallout",
  "removeAccountSitelink",
  "removeAccountStructuredSnippet",
  "removeAdAccountUser",
  "removeAdGroupAssets",
  "removeAdKeyword",
  "removeAdLabel",
  "removeCampaignAssets",
  "removeCustomConversionGoal",
  "removeGoogleAssetGroup",
  "removePageUser",
  "replaceAdAudienceCompanies",
  "replaceAdNegativeKeywordListKeywords",
  "replaceCampaignNegativeKeywordLists",
  "replaceCampaignNegativeKeywords",
  "replaceGoogleListingGroupFilters",
  "revokeAdAccountUserInvitation",
  "setPartnershipAdPermission",
  "setUpAdAccountBilling",
  "updateAccountCallAssets",
  "updateAccountCallouts",
  "updateAccountSitelinks",
  "updateAccountStructuredSnippets",
  "updateAdAccount",
  "updateAdAccountManagerLink",
  "updateAdAudience",
  "updateAdConversionGoals",
  "updateAdCreative",
  "updateAdGroupAssets",
  "updateAdKeyword",
  "updateAdLabel",
  "updateAdNegativeKeywordList",
  "updateAdTrackingTags",
  "updateBidStrategy",
  "updateCampaignAdSchedule",
  "updateCampaignAssets",
  "updateCampaignConversionGoals",
  "updateConversionAction",
  "updateCustomConversionGoal",
  "updateGoogleAssetGroup",
  "updateValueRuleSet",
  "withdrawAdAccountUserInvitationApproval"],
  method: string enum=["POST",
  "PUT",
  "PATCH",
  "DELETE"],
  path: string,
  params?: object,
  query?: object},
  platform: string,
  accountId: string,
  adAccountId: string,
  targetId: ['string',
  'null'],
  targetName?: ['string',
  'null'],
  creates?: boolean,
  leftBehind?: array of {type: string,
  id: string},
  restaged?: boolean,
  status: string enum=["staged",
  "confirming",
  "confirmed",
  "failed"],
  diff: array of {field: string,
  before: any,
  after: any,
  beforeAvailable: boolean,
  added?: array of any,
  removed?: array of any},
  body: object,
  createdBy: string,
  confirmedBy?: ['string',
  'null'],
  stale?: boolean,
  createdAt: string format="date-time",
  finishedAt: ['string',
  'null'] format="date-time",
  result?: object,
  error?: {code?: string,
  message?: ['string',
  'null'],
  details?: object}}
```

## StagedAdChangeSummary

```text
zernio-python/openapi.yaml:29038
{id: string,
  type: string enum=["campaign_status",
  "ad_set_status",
  "ad_status",
  "campaign_update",
  "ad_set_update",
  "ad_update",
  "campaign_targeting",
  "ad_create",
  "campaign_create",
  "ad_set_create",
  "operation"],
  request?: {operation: string,
  method: string enum=["POST",
  "PUT",
  "PATCH",
  "DELETE"],
  path: string},
  status: string enum=["staged",
  "failed"],
  stale?: boolean,
  error?: {code?: string,
  message?: ['string',
  'null']},
  platform: string,
  accountId: string,
  adAccountId: string,
  targetId: ['string',
  'null'],
  targetName: ['string',
  'null'],
  creates: boolean,
  createdBy: string,
  createdAt: string format="date-time"}
```

## StorePixelInstall

```text
zernio-python/openapi.yaml:31444
{storeAccountId?: string,
  platform?: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow"],
  tagPlatform?: string,
  siteTagId?: string,
  installed?: boolean,
  shopDomain?: string,
  installedTagId?: ['string',
  'null'],
  tags?: array of {platform?: string,
  siteTagId?: string,
  widgetId?: string,
  sidebarId?: string,
  active?: boolean},
  webPixelId?: ['string',
  'null'],
  siteUrl?: ['string',
  'null'],
  publishRequired?: boolean,
  method?: string enum=["wordpress_widget"],
  widgetId?: ['string',
  'null'],
  sidebarId?: ['string',
  'null']}
```

## StoreSettings

```text
zernio-python/openapi.yaml:21406
{_id: string,
  platform: string enum=["shopify",
  "wordpress"],
  forwardOrders: boolean}
```

## StoredEvent

```text
zernio-python/openapi.yaml:5464
{eventId?: string,
  profileId?: string,
  source?: string,
  eventName?: string,
  eventTime?: string format="date-time",
  receivedAt?: string format="date-time",
  actionSource?: ['string',
  'null'],
  value?: ['number',
  'null'],
  currency?: ['string',
  'null'],
  sourceUrl?: ['string',
  'null'],
  utm?: {source?: ['string',
  'null'],
  medium?: ['string',
  'null'],
  campaign?: ['string',
  'null'],
  content?: ['string',
  'null']},
  zrn?: ['string',
  'null'],
  clickIds?: {gclid?: ['string',
  'null'],
  fbc?: ['string',
  'null']},
  destinationsSent?: integer,
  hasEmail?: boolean,
  hasPhone?: boolean,
  hasExternalId?: boolean,
  pairedEventId?: ['string',
  'null'],
  ad?: {platform?: string enum=["googleads",
  "metaads"],
  customerId?: string,
  campaignId?: ['string',
  'null'],
  adGroupId?: ['string',
  'null'],
  adSetId?: ['string',
  'null'],
  adId?: ['string',
  'null']},
  campaign?: {via?: string enum=["google_click",
  "zernio_tag",
  "matched",
  "utm"],
  id?: ['string',
  'null'],
  name?: ['string',
  'null'],
  adGroupName?: ['string',
  'null'],
  adName?: ['string',
  'null']},
  counted?: boolean}
```

## StripeSettings

```text
zernio-python/openapi.yaml:21382
{_id: string,
  platform: string enum=["stripe"],
  stripeAccountId: string,
  livemode: boolean,
  forwardSales: boolean}
```

## SupportRun

```text
zernio-python/openapi.yaml:31075
{runId: string,
  threadId: string,
  status: string enum=["queued",
  "running",
  "completed",
  "needs_human",
  "failed"],
  stopReason: ['string',
  'null'] enum=["answered",
  "human_review",
  "cost_cap",
  "deadline",
  "max_iterations",
  "error",
  "expired",
  null],
  question: ['string',
  'null'],
  answer: ['string',
  'null'],
  diagnosis: anyOf(SupportRunDiagnosis,
  null),
  usage: SupportRunUsage,
  costUsd: number,
  maxCostUsd: number,
  createdAt: string format="date-time",
  startedAt: ['string',
  'null'] format="date-time",
  finishedAt: ['string',
  'null'] format="date-time",
  supportTicket: {openedAt: string format="date-time"},
  pollAfterSeconds?: integer}
```

## SupportRunDiagnosis

```text
zernio-python/openapi.yaml:31054
{category: string enum=["account_connection",
  "content_rejected",
  "rate_limited",
  "platform_issue",
  "zernio_issue",
  "billing",
  "configuration",
  "how_to",
  "other"],
  cause: ['string',
  'null'],
  fixSteps: array of string,
  docsLinks: array of string,
  whoMustAct: string enum=["integrator",
  "end_user",
  "zernio",
  "platform",
  "none"]}
```

## SupportRunUsage

```text
zernio-python/openapi.yaml:31046
{inputTokens: integer,
  outputTokens: integer,
  cacheReadTokens: integer,
  cacheWriteTokens: integer}
```

## TargetingSearchResult

```text
zernio-python/openapi.yaml:24768
{id: string,
  name: string,
  type: string,
  path?: array of string,
  audienceSize?: ['integer',
  'null'],
  status?: string,
  countryCode?: string,
  platformId?: string}
```

## TargetingSpec

```text
zernio-python/openapi.yaml:24780
{userOs?: array of string minLength=1 minItems=1,
  userDevice?: array of string minLength=1 minItems=1,
  countries?: array of string,
  regions?: array of oneOf(string,
  {key: string,
  name?: string}),
  cities?: array of oneOf(string,
  {key: string,
  name?: string,
  radius?: number,
  distanceUnit?: string enum=["mile",
  "kilometer"]}),
  zips?: array of {key: string,
  name?: string},
  metros?: array of {key: string,
  name?: string},
  countryGroups?: array of string enum=["africa",
  "asia",
  "europe",
  "north_america",
  "south_america",
  "oceania",
  "central_america",
  "caribbean",
  "eea",
  "euro_area",
  "nafta",
  "mercosur",
  "afta",
  "apec",
  "gcc",
  "cisfta",
  "emerging_markets",
  "itunes_app_store",
  "android_free_store",
  "android_paid_store"],
  places?: array of {key: string},
  neighborhoods?: array of {key: string},
  customLocations?: array of {latitude: number minimum=-90 maximum=90,
  longitude: number minimum=-180 maximum=180,
  radius: number,
  distanceUnit: string enum=["mile",
  "kilometer"],
  name?: string,
  address?: string},
  excludedLocations?: {countries?: array of string,
  countryGroups?: array of string enum=["africa",
  "asia",
  "europe",
  "north_america",
  "south_america",
  "oceania",
  "central_america",
  "caribbean",
  "eea",
  "euro_area",
  "nafta",
  "mercosur",
  "afta",
  "apec",
  "gcc",
  "cisfta",
  "emerging_markets",
  "itunes_app_store",
  "android_free_store",
  "android_paid_store"],
  regions?: array of {key: string,
  name?: string},
  cities?: array of {key: string,
  radius?: number,
  distanceUnit?: string enum=["mile",
  "kilometer"]},
  zips?: array of {key: string,
  name?: string},
  places?: array of {key: string},
  neighborhoods?: array of {key: string},
  customLocations?: array of {latitude: number minimum=-90 maximum=90,
  longitude: number minimum=-180 maximum=180,
  radius: number,
  distanceUnit: string enum=["mile",
  "kilometer"],
  name?: string,
  address?: string}},
  ageMin?: integer minimum=13 maximum=100,
  ageMax?: integer minimum=13 maximum=100,
  gender?: string enum=["all",
  "male",
  "female"],
  incomeTier?: string enum=["top_5",
  "top_10",
  "top_10_25",
  "top_25_50"],
  languages?: array of string,
  interests?: array of {id: string,
  name?: string},
  behaviors?: array of {id: string,
  name?: string},
  workPositions?: array of {id: string,
  name?: string},
  workEmployers?: array of {id: string,
  name?: string},
  workIndustries?: array of {id: string,
  name?: string},
  industries?: array of string,
  companySizes?: array of string,
  seniorities?: array of string,
  jobFunctions?: array of string,
  jobTitles?: array of string,
  skills?: array of string,
  audienceInclude?: array of string,
  audienceExclude?: array of string,
  communities?: array of string minLength=1,
  excludedCommunities?: array of string minLength=1,
  conversationKeywords?: array of string minLength=1,
  excludedConversationKeywords?: array of string minLength=1}
```

## TelegramPlatformData

```text
zernio-python/openapi.yaml:19810
{parseMode?: string enum=["HTML",
  "Markdown",
  "MarkdownV2"],
  disableWebPagePreview?: boolean,
  disableNotification?: boolean,
  protectContent?: boolean,
  messageThreadId?: integer minimum=1}
```

## ThreadsPlatformData

```text
zernio-python/openapi.yaml:17979
{topic_tag?: string minLength=1 maxLength=50,
  firstComment?: string maxLength=500,
  isAiGenerated?: boolean default=false,
  threadItems?: array of {content?: string,
  mediaItems?: array of MediaItem}}
```

## TikTokAdsPlatformData

```text
zernio-python/openapi.yaml:18771
{placements?: array of string enum=["PLACEMENT_TIKTOK",
  "PLACEMENT_PANGLE",
  "PLACEMENT_GLOBAL_APP_BUNDLE"] minItems=1}
```

## TikTokAdsPlatformQueryBody

```text
zernio-python/openapi.yaml:3226
{accountId: string,
  adAccountId: string,
  reportType?: string enum=["BASIC",
  "AUDIENCE"] default="BASIC",
  dataLevel: string enum=["AUCTION_ADVERTISER",
  "AUCTION_CAMPAIGN",
  "AUCTION_ADGROUP",
  "AUCTION_AD"],
  dimensions: array of string minItems=1 maxItems=4,
  metrics: array of string minItems=1 maxItems=100,
  filtering?: array of {field: string minLength=1,
  operator: string minLength=1,
  value: any} minItems=1 maxItems=25,
  fromDate: string format="date",
  toDate: string format="date",
  pageSize?: integer default=1000 maximum=1000,
  cursor?: string minLength=1}
```

## TikTokDryRunVerdict

```text
zernio-python/openapi.yaml:23278
{dryRun: boolean,
  canPublish: boolean,
  tiktok: array of {accountId: string,
  canPublish: boolean,
  alreadyPostedToday?: boolean,
  reason: string}}
```

## TikTokPlatformData

```text
zernio-python/openapi.yaml:19677
{draft?: boolean,
  privacyLevel?: string,
  allowComment?: boolean,
  allowDuet?: boolean,
  allowStitch?: boolean,
  commercialContentType?: string enum=["none",
  "brand_organic",
  "brand_content"],
  brandPartnerPromote?: boolean,
  isBrandOrganicPost?: boolean,
  contentPreviewConfirmed?: boolean,
  expressConsentGiven?: boolean,
  mediaType?: string enum=["video",
  "photo"],
  videoCoverTimestampMs?: integer minimum=0,
  videoCoverImageUrl?: string format="uri",
  photoCoverIndex?: integer minimum=0,
  autoAddMusic?: boolean,
  musicSoundInfo?: {musicSoundId: string,
  musicSoundVolume?: integer default=50 minimum=0 maximum=100,
  musicSoundStart?: integer minimum=0,
  musicSoundEnd?: integer minimum=0},
  videoOriginalSoundVolume?: integer minimum=0 maximum=100,
  videoMadeWithAi?: boolean,
  locationId?: string,
  locationName?: string,
  isAdsOnly?: boolean,
  description?: string maxLength=4000}
```

## TikTokReviewRejection

```text
zernio-python/openapi.yaml:23260
{reasons?: array of string,
  suggestion?: ['string',
  'null'],
  forbiddenPlacements?: array of string,
  forbiddenAges?: array of string,
  forbiddenLocations?: array of string,
  content?: {type?: ['string',
  'null'],
  text?: ['string',
  'null'],
  imageId?: ['string',
  'null'],
  videoId?: ['string',
  'null'],
  musicId?: ['string',
  'null']}}
```

## TikTokSmartPlusAdLevelReview

```text
zernio-python/openapi.yaml:23234
{reviewStatus?: TikTokSmartPlusReviewStatus,
  rawReviewStatus?: ['string',
  'null'],
  rejectReasons?: array of string,
  passedLocations?: array of string,
  appealStatus?: ['string',
  'null'],
  appealRejectReasons?: array of string,
  rejections?: array of TikTokReviewRejection}
```

## TikTokSmartPlusMaterialReview

```text
zernio-python/openapi.yaml:23245
{adMaterialId?: string,
  materialType?: ['string',
  'null'] enum=["spark_post",
  "video",
  "carousel",
  "catalog_carousel",
  null],
  tiktokItemId?: ['string',
  'null'],
  videoId?: ['string',
  'null'],
  name?: ['string',
  'null'],
  operationStatus?: ['string',
  'null'],
  reviewStatus?: TikTokSmartPlusReviewStatus,
  rawReviewStatus?: ['string',
  'null'],
  rejectReasons?: array of string,
  passedLocations?: array of string,
  rejections?: array of TikTokReviewRejection}
```

## TikTokSmartPlusReviewStatus

```text
zernio-python/openapi.yaml:23230
string enum=["approved",
  "partially_approved",
  "rejected",
  "unknown"]
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · PayoutBatchItem to RcsAgentProfile](120-models.md)

Next · [Version 1 models · TrackingLink to WebhookPayloadAccountPrivacyRequest](122-models.md)
