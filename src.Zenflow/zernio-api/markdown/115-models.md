# Version 1 models · ConversionAuditMonitorAnswer to DmButton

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

## ConversionAuditMonitorAnswer

```text
zernio-python/openapi.yaml:2790
{monitor: ConversionAuditMonitor,
  created: boolean}
```

## ConversionAuditReport

```text
zernio-python/openapi.yaml:2865
{url: string,
  domain: string,
  score: number minimum=0 maximum=100,
  grade: string enum=["A",
  "B",
  "C",
  "D",
  "F"],
  scoreRange?: {low: number,
  high: number},
  gradeReason?: string,
  platforms: array of {key: string,
  name: string,
  browserPixel: boolean,
  serverSide: boolean,
  relayedBy?: string enum=["zernio-tag"],
  loadedBy?: string enum=["zernio-tag"],
  serverSideVerified?: boolean,
  serverTool?: string,
  status: string enum=["good",
  "warn",
  "missing",
  "not-firing",
  "configured"],
  note: string,
  ids?: array of string,
  events?: array of string,
  fixSteps?: array of string,
  fired?: string enum=["before-consent",
  "after-consent"]},
  browserOnly: boolean,
  consentManager: ['string',
  'null'],
  activePlatformCount: integer,
  visibility: string enum=["full",
  "limited",
  "none"],
  scannerBlocked?: boolean,
  siteSignals: array of string,
  scanMode?: string enum=["static",
  "rendered"],
  limitations?: array of string,
  checks?: array of {id: string,
  title: string,
  status: string enum=["pass",
  "partial",
  "fail",
  "unknown",
  "not-applicable"],
  tier?: string enum=["essential",
  "recommended",
  "bonus"],
  weight: number,
  detail: string,
  pointsToGain?: number,
  verify?: {how: string,
  copy: string}},
  serverSide?: {status: string enum=["detected",
  "likely",
  "not-visible"],
  signals: array of {label: string,
  strength: string enum=["detected",
  "likely"],
  evidence: string},
  note: string,
  firstPartyCollection?: string},
  consent?: {cmp: ['string',
  'null'],
  googleConsentMode: string enum=["v2",
  "v1",
  "not-seen"],
  defaultsToDenied: ['boolean',
  'null'],
  evidence: array of string},
  consentScan?: {accepted: ['string',
  'null'],
  firedBeforeConsent: array of string,
  firedAfterConsent: array of string},
  tagManagers?: array of string,
  otherNetworks?: array of {name: string,
  relaySupported: boolean},
  otherNetworksConfigured?: array of {name: string,
  relaySupported: boolean},
  faviconUrl?: string,
  faviconData?: string,
  summary: string}
```

## ConversionDestination

```text
zernio-python/openapi.yaml:29977
{id: string,
  name: string,
  type?: string,
  status?: string enum=["active",
  "inactive"],
  adAccountId?: string}
```

## ConversionEvent

```text
zernio-python/openapi.yaml:29743
{eventName: string,
  eventTime: integer,
  eventId: string,
  value?: number,
  currency?: string,
  user: {email?: string,
  phone?: string,
  emailSha256?: string,
  phoneSha256?: string,
  firstName?: string,
  lastName?: string,
  externalId?: string,
  ipAddress?: string,
  userAgent?: string,
  country?: string,
  city?: string,
  state?: string,
  zip?: string,
  dob?: string,
  gender?: string,
  leadId?: string,
  visitorId?: string maxLength=64,
  clickIds?: {fbc?: string,
  fbp?: string,
  gclid?: string,
  gbraid?: string,
  wbraid?: string,
  li_fat_id?: string,
  ttclid?: string,
  ttp?: string,
  epik?: string,
  rdt_cid?: string,
  rdt_uuid?: string,
  aleid?: string,
  alart?: string,
  axwrt?: string,
  twclid?: string,
  msclkid?: string,
  sccid?: string,
  scid?: string,
  tblci?: string,
  ob_click_id?: string,
  qclid?: string,
  ndclid?: string,
  irclickid?: string,
  awc?: string,
  dclid?: string,
  tdid?: string,
  adct?: string,
  adroll_fpc?: string,
  uid2?: string,
  uid2Token?: string}},
  items?: array of {id?: string,
  name?: string,
  price?: number,
  quantity?: integer,
  category?: string},
  sourceUrl?: string format="uri",
  campaign?: {id?: string maxLength=64,
  name?: string maxLength=300},
  consent?: allOf(EventConsent),
  actionSource?: string enum=["web",
  "app",
  "offline",
  "crm",
  "phone_call",
  "system_generated",
  "business_messaging"],
  messaging?: {channel: string enum=["whatsapp",
  "messenger",
  "instagram_direct"],
  wabaId?: string,
  ctwaClid?: string,
  pageId?: string,
  instagramBusinessAccountId?: string,
  pageScopedUserId?: string,
  instagramScopedUserId?: string},
  platformData?: object,
  agent?: allOf(EventAgent)}
```

## CreateCalendarEventRequest

```text
zernio-python/openapi.yaml:20696
allOf({accountId: string,
  calendarId?: string},
  CalendarEventFields)
```

## CreateCreatorCampaignRequest

```text
zernio-python/openapi.yaml:11271
{profileId: string,
  name: string minLength=1 maxLength=200,
  brandName: string minLength=1 maxLength=200,
  economics: CreatorCampaignEconomics,
  caps?: allOf(CreatorCampaignCapsInput),
  platforms?: array of string enum=["tiktok",
  "instagram",
  "youtube",
  "threads",
  "pinterest",
  "facebook",
  "twitter"],
  contentRules?: ['string',
  'null'] maxLength=10000,
  startsAt?: ['string',
  'null'] format="date-time",
  endsAt?: ['string',
  'null'] format="date-time",
  trackingDays?: integer default=30 minimum=1 maximum=365,
  trackingFrom?: string enum=["submission",
  "publish"] default="submission",
  holdDays?: integer default=10 minimum=0 maximum=90,
  maxPostAgeMinutes?: ['integer',
  'null'] minimum=1,
  settlement?: string enum=["none",
  "external",
  "treasury"] default="none",
  branding?: oneOf(CreatorCampaignBranding,
  null),
  landingUrl?: ['string',
  'null'] maxLength=2000 format="uri",
  codeDiscountPercent?: ['integer',
  'null'] minimum=1 maximum=100,
  autoPayout?: oneOf(CreatorCampaignAutoPayout,
  null),
  joinApproval?: string enum=["auto",
  "manual"] default="auto",
  requireDraftApproval?: boolean default=false,
  storeAccountId?: ['string',
  'null'],
  sampleProductIds?: array of string minLength=1 maxLength=64 maxItems=20,
  sampleContentDueDays?: integer default=14 minimum=1 maximum=365,
  creatorReturnOrigins?: array of string maxLength=300 maxItems=5,
  hostedJoinPage?: boolean default=true,
  creatorPortalUrl?: ['string',
  'null'] maxLength=2000 format="uri"}
```

## CreateEmailDraftRequest

```text
zernio-python/openapi.yaml:20570
{accountId: string,
  to?: array of EmailAddress maxItems=100,
  cc?: array of EmailAddress maxItems=100,
  bcc?: array of EmailAddress maxItems=100,
  replyTo?: array of EmailAddress maxItems=5,
  fromName?: string maxLength=200,
  from?: string format="email",
  appendSignature?: boolean,
  signatureId?: string,
  subject?: string maxLength=998,
  text?: string,
  html?: string,
  attachments?: array of EmailAttachmentInput maxItems=20,
  headers?: object,
  metadata?: object,
  inReplyTo?: string,
  replyAll?: boolean,
  forwardOf?: string,
  includeAttachments?: boolean default=true,
  excludeAttachmentIds?: array of string maxItems=50,
  trackOpens?: boolean,
  trackLinks?: boolean,
  trackReplies?: boolean}
```

## CreateGoogleAdAccountRequest

```text
zernio-python/openapi.yaml:8252
{platform: string enum=["google"],
  accountId: string,
  managerCustomerId: string,
  name: string minLength=1 maxLength=255,
  currency: string,
  timeZone: string,
  validateOnly?: boolean default=false}
```

## CreateMetaAdAccountRequest

```text
zernio-python/openapi.yaml:8231
{platform?: string enum=["meta"],
  accountId: string,
  businessId: string,
  name: string minLength=1 maxLength=255,
  currency: string,
  timezoneId: integer minimum=0 maximum=4294967295,
  endAdvertiser?: string default="NONE",
  mediaAgency?: string default="NONE",
  partner?: string default="NONE",
  invoice?: boolean,
  invoiceGroupId?: string,
  invoicingEmails?: array of string format="email" minItems=1 maxItems=100,
  io?: boolean,
  poNumber?: string minLength=1 maxLength=255,
  fundingId?: string,
  adAccountCreatedFromBmFlag?: boolean}
```

## CreatedGoogleAdAccount

```text
zernio-python/openapi.yaml:8275
{platform: string enum=["google"],
  adAccountId: string,
  managerCustomerId: string,
  connectionUpdated: boolean,
  warnings: array of string,
  paymentMethodRequired: boolean,
  nextSteps: string,
  validateOnly: boolean}
```

## CreatedMetaAdAccount

```text
zernio-python/openapi.yaml:8264
{adAccountId: string,
  businessId: string,
  connectionUpdated: boolean,
  paymentMethodRequired: boolean,
  adsManagerUrl: string format="uri",
  nextSteps: string,
  warnings: array of string}
```

## CreatorCampaign

```text
zernio-python/openapi.yaml:11187
{id: string,
  userId: string,
  profileId: string,
  kind: string,
  name: string,
  brandName: string,
  status: string enum=["draft",
  "active",
  "paused",
  "closed"],
  type: string enum=["cpm",
  "per_post",
  "pool",
  "retainer",
  "commission",
  "ad_performance"],
  currency: string,
  platforms: array of string enum=["tiktok",
  "instagram",
  "youtube",
  "threads",
  "pinterest",
  "facebook",
  "twitter"],
  contentRules: ['string',
  'null'],
  startsAt: ['string',
  'null'] format="date-time",
  endsAt: ['string',
  'null'] format="date-time",
  trackingDays: integer,
  trackingFrom: string enum=["submission",
  "publish"],
  holdDays: integer,
  maxPostAgeMinutes: ['integer',
  'null'],
  activatedAt: ['string',
  'null'] format="date-time",
  settlement: string enum=["none",
  "external",
  "treasury"],
  economics: CreatorCampaignEconomics,
  caps: CreatorCampaignCaps,
  branding: oneOf(CreatorCampaignBranding,
  null),
  budgetExhaustedAt: ['string',
  'null'] format="date-time",
  closedAt: ['string',
  'null'] format="date-time",
  payableScannedAt: ['string',
  'null'] format="date-time",
  joinApproval: string enum=["auto",
  "manual"],
  requireDraftApproval: boolean,
  storeAccountId: ['string',
  'null'],
  sampleProducts: array of CreatorCampaignSampleProduct,
  sampleContentDueDays: integer minimum=1 maximum=365,
  creatorReturnOrigins: array of string,
  hostedJoinPage: boolean,
  creatorPortalUrl: ['string',
  'null'],
  createdAt: string format="date-time",
  updatedAt: string format="date-time",
  hasOpenInvite: boolean,
  consumedCents: integer,
  participantCount: integer,
  submissionCounts: CampaignSubmissionCounts,
  payableCents: integer,
  landingUrl?: ['string',
  'null'],
  codeDiscountPercent?: ['integer',
  'null'],
  autoPayout?: oneOf(CreatorCampaignAutoPayout,
  null),
  pendingParticipantCount: integer,
  draftCounts: CampaignDraftCounts,
  sampleCounts: CampaignSampleCounts,
  payTerms?: {state: string enum=["open",
  "increase_only",
  "locked"],
  reason: ['string',
  'null'] enum=["closed",
  "started",
  "earned",
  "joined",
  null]}}
```

## CreatorCampaignAdResultFigures

```text
zernio-python/openapi.yaml:11064
{spendCents: integer,
  impressions: integer,
  clicks: integer,
  purchases: integer,
  purchaseValueCents: integer,
  roas: ['number',
  'null'],
  cpaCents: ['integer',
  'null'],
  ctr: ['number',
  'null']}
```

## CreatorCampaignAdResults

```text
zernio-python/openapi.yaml:11076
{currency: string,
  totals: allOf(CreatorCampaignAdResultFigures,
  {posts: integer,
  ads: integer}),
  submissions: array of {submissionId: string,
  participantId: string,
  creator: {id: string,
  displayName: string,
  avatarUrl: ['string',
  'null']},
  platform: string,
  platformPostId: string,
  ads: array of {id: string,
  name: string,
  status: string,
  platformAdId: ['string',
  'null']},
  launches: array of {placementKey: string,
  identity: string enum=["brand",
  "creator"],
  status: string enum=["launching",
  "launched",
  "failed"],
  adId: ['string',
  'null'],
  error: ['string',
  'null'],
  updatedAt: string format="date-time"},
  results: CreatorCampaignAdResultFigures},
  creators: array of allOf(CreatorCampaignAdResultFigures,
  {rank: integer minimum=1,
  participantId: string,
  creator: {id: string,
  displayName: string,
  avatarUrl: ['string',
  'null']},
  posts: integer,
  ads: integer}),
  capabilities: {partnershipAds: boolean}}
```

## CreatorCampaignAutoPayout

```text
zernio-python/openapi.yaml:11330
{enabled: boolean,
  cadence: string enum=["weekly",
  "daily",
  "biweekly"]}
```

## CreatorCampaignBranding

```text
zernio-python/openapi.yaml:11167
{brandName?: string,
  primaryColor?: string,
  logoUrl?: string,
  theme?: object}
```

## CreatorCampaignCaps

```text
zernio-python/openapi.yaml:11163
allOf(CreatorCampaignCapsInput)
```

## CreatorCampaignCapsInput

```text
zernio-python/openapi.yaml:11143
{maxParticipants?: integer minimum=1,
  maxSubmissionsPerParticipantPerDay?: integer minimum=1,
  maxAccountsPerParticipant?: integer minimum=1,
  maxXReadSpendCents?: integer minimum=1,
  authenticityThreshold?: number minimum=0 maximum=100}
```

## CreatorCampaignCommissionTerms

```text
zernio-python/openapi.yaml:10931
{percentOfSalesBps?: integer minimum=1 maximum=10000,
  perOrderCents?: integer minimum=1,
  attribution?: string enum=["code_or_link",
  "code",
  "link"] default="code_or_link"}
```

## CreatorCampaignEconomics

```text
zernio-python/openapi.yaml:10903
oneOf(CreatorCampaignEconomicsCpm,
  CreatorCampaignEconomicsPerPost,
  CreatorCampaignEconomicsPool,
  CreatorCampaignEconomicsAdPerformance,
  CreatorCampaignEconomicsRetainer,
  CreatorCampaignEconomicsCommission)
```

## CreatorCampaignEconomicsAdPerformance

```text
zernio-python/openapi.yaml:11048
{type: string enum=["ad_performance"],
  metric: string enum=["spend",
  "purchases",
  "purchase_value",
  "clicks",
  "impressions"],
  rateBps?: integer minimum=1 maximum=10000,
  centsPerUnit?: integer minimum=1,
  maxPayoutPerPostCents?: integer minimum=1,
  budgetCents: integer minimum=0}
```

## CreatorCampaignEconomicsCommission

```text
zernio-python/openapi.yaml:10961
allOf({type: string enum=["commission"],
  budgetCents: integer minimum=0},
  CreatorCampaignCommissionTerms)
```

## CreatorCampaignEconomicsCpm

```text
zernio-python/openapi.yaml:10970
{type: string enum=["cpm"],
  metric?: string enum=["views",
  "engagements"] default="views",
  engagementTypes?: array of string enum=["likes",
  "comments",
  "shares",
  "saves"] minItems=1,
  organicViewsOnly?: boolean default=false,
  ratePer1kCents: integer minimum=1,
  minViewsToEarn: integer minimum=0,
  maxPayoutPerClipCents?: integer minimum=1,
  budgetCents: integer minimum=0}
```

## CreatorCampaignEconomicsPerPost

```text
zernio-python/openapi.yaml:10991
{type: string enum=["per_post"],
  perApprovedPostCents: integer minimum=0,
  maxPostsPerParticipant?: integer minimum=1,
  maxPostsPeriod?: string enum=["campaign",
  "week"],
  viewBonuses?: CreatorCampaignViewBonuses,
  budgetCents: integer minimum=0}
```

## CreatorCampaignEconomicsPool

```text
zernio-python/openapi.yaml:11039
{type: string enum=["pool"],
  budgetCents: integer minimum=0,
  minViewsToQualify: integer minimum=0,
  organicViewsOnly?: boolean default=false}
```

## CreatorCampaignEconomicsRetainer

```text
zernio-python/openapi.yaml:10942
{type: string enum=["retainer"],
  mode?: string enum=["standard",
  "smart"] default="standard",
  amountCents: integer minimum=1,
  period: string enum=["week",
  "month",
  "once"],
  requiredApprovedPosts: integer minimum=0,
  commission?: CreatorCampaignCommissionTerms,
  budgetCents: integer minimum=0}
```

## CreatorCampaignSampleProduct

```text
zernio-python/openapi.yaml:11562
{productId: string,
  title: string,
  imageUrl: ['string',
  'null'],
  variants: array of {id: string,
  title: string}}
```

## CreatorCampaignViewBonuses

```text
zernio-python/openapi.yaml:11008
{tiers: array of {views: integer minimum=1,
  cents: integer minimum=1} minItems=1 maxItems=10,
  maxCentsPerPost?: integer minimum=1}
```

## CreatorPortalCampaign

```text
zernio-python/openapi.yaml:5533
{id: string,
  name: string,
  brandName: string,
  logoUrl: ['string',
  'null'],
  theme: ['object',
  'null'],
  status: string enum=["draft",
  "active",
  "paused",
  "closed"],
  platforms: array of string,
  contentRules: ['string',
  'null'],
  startsAt: ['string',
  'null'] format="date-time",
  endsAt: ['string',
  'null'] format="date-time",
  startedAt: string format="date-time",
  currency: string,
  economics: CreatorPortalEconomics,
  maxPostAgeMinutes: ['integer',
  'null'],
  holdDays: integer,
  trackingDays: integer,
  trackingFrom: string enum=["submission",
  "publish"],
  maxAccountsPerParticipant: ['integer',
  'null'],
  joinApproval: string enum=["auto",
  "manual"],
  requireDraftApproval: boolean,
  sampleProducts: array of CreatorCampaignSampleProduct,
  sampleContentDueDays: integer}
```

## CreatorPortalDraft

```text
zernio-python/openapi.yaml:5769
{id: string,
  chainId: string,
  version: integer minimum=1,
  revisionOf: ['string',
  'null'],
  status: string enum=["submitted",
  "approved",
  "revision_requested",
  "rejected"],
  mediaUrl: string format="uri",
  mediaType: string enum=["video",
  "image"],
  caption: string,
  reviewNote: ['string',
  'null'],
  comments: array of {atMs: ['integer',
  'null'],
  body: string},
  submittedAt: string format="date-time",
  reviewedAt: ['string',
  'null'] format="date-time",
  submissionId: ['string',
  'null']}
```

## CreatorPortalEconomics

```text
zernio-python/openapi.yaml:5563
oneOf({type: string enum=["cpm"],
  metric?: string enum=["views",
  "engagements"],
  engagementTypes?: array of string enum=["likes",
  "comments",
  "shares",
  "saves"],
  organicViewsOnly?: boolean,
  ratePer1kCents: integer,
  minViewsToEarn: integer,
  maxPayoutPerClipCents?: integer},
  {type: string enum=["per_post"],
  perApprovedPostCents: integer,
  maxPostsPerParticipant?: integer,
  maxPostsPeriod?: string enum=["campaign",
  "week"],
  viewBonuses?: CreatorCampaignViewBonuses},
  {type: string enum=["pool"],
  poolCents: integer,
  minViewsToQualify: integer,
  organicViewsOnly?: boolean},
  {type: string enum=["retainer"],
  mode: string enum=["standard",
  "smart"],
  amountCents: integer,
  period: string enum=["week",
  "month",
  "once"],
  requiredApprovedPosts: integer,
  commission: oneOf(CreatorCampaignCommissionTerms,
  null)},
  allOf({type: string enum=["commission"]},
  CreatorCampaignCommissionTerms))
```

## CreatorPortalInvite

```text
zernio-python/openapi.yaml:5667
{kind: string enum=["invite"],
  campaign: CreatorPortalCampaign}
```

## CreatorPortalParticipant

```text
zernio-python/openapi.yaml:5673
{kind: string enum=["participant"],
  campaign: CreatorPortalCampaign,
  participant: {displayName: string,
  status: string enum=["invited",
  "pending",
  "active",
  "suspended",
  "removed",
  "denied"],
  joinedAt: ['string',
  'null'] format="date-time"},
  accounts: array of {id: string,
  platform: string,
  username: string,
  displayName: ['string',
  'null'],
  avatarUrl: ['string',
  'null'],
  counts: boolean},
  submissions: array of CreatorPortalSubmission,
  drafts: array of CreatorPortalDraft,
  samples: array of CreatorPortalSample,
  earnings: {accruingCents: integer,
  owedCents: integer,
  payableCents: integer,
  payingCents: integer,
  paidCents: integer,
  nextReleaseAt: ['string',
  'null'] format="date-time"},
  payouts: CreatorPortalPayoutSetup,
  referral?: oneOf(CreatorPortalReferral,
  null),
  retainer?: oneOf({periodStart: string format="date-time",
  periodEnd: ['string',
  'null'] format="date-time",
  approvedPosts: integer,
  requiredApprovedPosts: integer,
  commissionCents: integer},
  null)}
```

## CreatorPortalPayoutEntry

```text
zernio-python/openapi.yaml:5656
{id: string,
  kind: string enum=["accrual",
  "approval",
  "hold_release",
  "adjustment",
  "settling",
  "settlement",
  "reversal",
  "topup",
  "transfer",
  "fee",
  "usage",
  "grant"],
  amountCents: integer,
  fromBucket: ['string',
  'null'],
  toBucket: ['string',
  'null'],
  holdUntil: ['string',
  'null'] format="date-time",
  createdAt: string format="date-time"}
```

## CreatorPortalPayoutSetup

```text
zernio-python/openapi.yaml:5638
{mode: string enum=["none",
  "external",
  "treasury"],
  status: string enum=["not_started",
  "pending",
  "enabled",
  "not_applicable"],
  country: ['string',
  'null'],
  suggestedCountry: ['string',
  'null'],
  transfers: array of {id: string,
  amountCents: integer,
  createdAt: string format="date-time"}}
```

## CreatorPortalReferral

```text
zernio-python/openapi.yaml:5739
{code: ['string',
  'null'],
  discountPercent: ['integer',
  'null'],
  trackingUrl: ['string',
  'null'],
  orders: array of {id: string,
  number: string,
  placedAt: string format="date-time",
  matchedBy: string enum=["code",
  "link"],
  salesCents: integer,
  refundedCents: integer,
  commissionCents: integer,
  status: string enum=["in_refund_window",
  "confirmed",
  "refunded"],
  confirmsAt: string format="date-time"},
  totals: {orders: integer,
  salesCents: integer,
  commissionCents: integer}}
```

## CreatorPortalSample

```text
zernio-python/openapi.yaml:5794
{id: string,
  productId: string,
  productTitle: string,
  variantTitle: ['string',
  'null'],
  status: string enum=["pending",
  "approved",
  "shipped",
  "declined"],
  shippingAddress: CampaignSampleShippingAddress,
  note: ['string',
  'null'],
  discountCode: ['string',
  'null'],
  trackingUrl: ['string',
  'null'],
  declineReason: ['string',
  'null'],
  requestedAt: string format="date-time",
  contentDueAt: ['string',
  'null'] format="date-time"}
```

## CreatorPortalSubmission

```text
zernio-python/openapi.yaml:5614
{id: string,
  platform: string,
  postId: string,
  hasSparkCode: boolean,
  url: ['string',
  'null'],
  status: string enum=["received",
  "tracking",
  "pending_review",
  "approved",
  "rejected",
  "expired",
  "withdrawn"],
  submittedAt: string format="date-time",
  publishedAt: ['string',
  'null'] format="date-time",
  views: integer,
  engagements: ['integer',
  'null'],
  viewsFromAds: ['integer',
  'null'],
  earnedCents: integer,
  viewBonusCents: integer,
  rejectReason: ['string',
  'null'],
  flags: array of string enum=["unreachable",
  "post_deleted",
  "duplicate_post",
  "under_review"],
  trackingEndsAt: ['string',
  'null'] format="date-time",
  draftId: ['string',
  'null']}
```

## CrmActivity

```text
zernio-python/openapi.yaml:5277
{id: string,
  objectType: string enum=["note",
  "communication",
  "task"],
  contactId: string,
  channel: string enum=["whatsapp",
  "sms",
  "email",
  "call",
  "meeting",
  "instagram",
  "messenger",
  "telegram",
  "other"],
  direction: ['string',
  'null'] enum=["inbound",
  "outbound",
  null],
  subject: ['string',
  'null'],
  body: string,
  occurredAt: string format="date-time",
  url: string format="uri"}
```

## CrmContact

```text
zernio-python/openapi.yaml:5241
{id: string,
  objectType: string enum=["contact",
  "lead"],
  firstName: ['string',
  'null'],
  lastName: ['string',
  'null'],
  email: ['string',
  'null'],
  phone: ['string',
  'null'],
  company: ['string',
  'null'],
  ownerId: ['string',
  'null'],
  createdAt: ['string',
  'null'] format="date-time",
  updatedAt: ['string',
  'null'] format="date-time",
  url: string format="uri",
  properties: object,
  raw?: object}
```

## CrmContactInput

```text
zernio-python/openapi.yaml:5226
{firstName?: ['string',
  'null'] maxLength=80,
  lastName?: ['string',
  'null'] maxLength=80,
  email?: ['string',
  'null'] format="email",
  phone?: ['string',
  'null'] maxLength=40,
  company?: ['string',
  'null'] maxLength=255,
  ownerId?: ['string',
  'null'],
  properties?: CrmNativeProperties}
```

## CrmDeal

```text
zernio-python/openapi.yaml:5298
{id: string,
  objectType: string enum=["deal",
  "opportunity"],
  name: ['string',
  'null'],
  stage: ['string',
  'null'],
  amount: ['number',
  'null'],
  currency: ['string',
  'null'],
  closeDate: ['string',
  'null'] format="date",
  ownerId: ['string',
  'null'],
  contactIds: array of string,
  createdAt: ['string',
  'null'] format="date-time",
  updatedAt: ['string',
  'null'] format="date-time",
  url: string format="uri",
  properties: object,
  raw?: object}
```

## CrmNativeProperties

```text
zernio-python/openapi.yaml:5220
object
```

## CrmOwner

```text
zernio-python/openapi.yaml:5345
{id: string,
  firstName: ['string',
  'null'],
  lastName: ['string',
  'null'],
  name: ['string',
  'null'],
  email: ['string',
  'null'],
  active: boolean,
  raw?: object}
```

## CtwaAdRequestBody

```text
zernio-python/openapi.yaml:7096
{stage?: boolean,
  retryOnServerError?: boolean default=true,
  creativeFeatures?: MetaCreativeFeatures,
  aiDisclosure?: string enum=["OPT_IN",
  "OPT_OUT"],
  tracking?: AdTracking,
  accountId: string minLength=1,
  adAccountId: string minLength=1,
  name: string minLength=1,
  campaignName?: string maxLength=255,
  adSetName?: string maxLength=255,
  platformPostId?: string minLength=1,
  existingPostId?: string minLength=1,
  objectStoryId?: string,
  pageId?: string,
  whatsappPhoneNumber?: string,
  headline?: string minLength=1 maxLength=255,
  body?: string minLength=1,
  description?: string minLength=1 maxLength=255,
  imageUrl?: string format="uri",
  video?: {url?: string format="uri",
  id?: string,
  thumbnailUrl?: string format="uri"},
  welcomeMessage?: {text: string minLength=1,
  prefillText?: string minLength=1,
  quickReplies?: array of {title: string minLength=1 maxLength=20,
  payload: string minLength=1 maxLength=1000} minItems=1 maxItems=13},
  carouselCards?: array of MessagingCarouselCard minItems=2 maxItems=10,
  optimizeCardOrder?: boolean,
  creatives?: array of {platformPostId?: string minLength=1,
  existingPostId?: string minLength=1,
  objectStoryId?: string,
  creativeFeatures?: MetaCreativeFeatures,
  headline?: string minLength=1 maxLength=255,
  body?: string minLength=1,
  imageUrl?: string format="uri",
  video?: {url?: string format="uri",
  id?: string,
  thumbnailUrl?: string format="uri"},
  welcomeMessage?: {text: string minLength=1,
  prefillText?: string minLength=1,
  quickReplies?: array of {title: string minLength=1 maxLength=20,
  payload: string minLength=1 maxLength=1000} minItems=1 maxItems=13},
  carouselCards?: array of MessagingCarouselCard minItems=2 maxItems=10} minItems=1,
  adSetId?: string,
  existingCampaignId?: string,
  budgetLevel?: string enum=["adset",
  "campaign"],
  budgetAmount?: number,
  budgetType?: string enum=["daily",
  "lifetime"],
  currency?: string minLength=3 maxLength=3,
  startDate?: string,
  endDate?: string,
  countries?: array of string minLength=2 maxLength=2,
  cities?: array of {key: string minLength=1,
  radius?: number,
  distance_unit?: string enum=["mile",
  "kilometer"]},
  regions?: array of {key: string minLength=1},
  zips?: array of {key: string minLength=1,
  name?: string},
  metros?: array of {key: string minLength=1,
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
  customLocations?: array of {latitude: number minimum=-90 maximum=90,
  longitude: number minimum=-180 maximum=180,
  radius: number,
  distanceUnit: string enum=["mile",
  "kilometer"],
  name?: string,
  address?: string},
  ageMin?: integer minimum=13 maximum=65,
  ageMax?: integer minimum=13 maximum=65,
  interests?: array of {id: string,
  name?: string},
  audienceId?: string,
  placements?: {publisherPlatforms?: array of string enum=["facebook",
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
  "desktop"]},
  gender?: string enum=["all",
  "male",
  "female"],
  languages?: array of string,
  places?: array of {key: string},
  neighborhoods?: array of {key: string},
  excludedLocations?: object,
  behaviors?: array of {id: string,
  name?: string},
  workPositions?: array of {id: string,
  name?: string},
  workEmployers?: array of {id: string,
  name?: string},
  workIndustries?: array of {id: string,
  name?: string},
  incomeTier?: string enum=["top_5",
  "top_10",
  "top_10_25",
  "top_25_50"],
  userOs?: array of string minItems=1,
  userDevice?: array of string minItems=1,
  audienceInclude?: array of string minItems=1,
  audienceExclude?: array of string minItems=1,
  savedTargetingId?: string,
  targeting?: TargetingSpec,
  rawTargeting?: object,
  metaSavedAudienceId?: string,
  specialAdCategories?: array of string enum=["HOUSING",
  "EMPLOYMENT",
  "CREDIT",
  "ISSUES_ELECTIONS_POLITICS",
  "FINANCIAL_PRODUCTS_SERVICES",
  "ONLINE_GAMBLING_AND_GAMING"],
  specialAdCategoryCountry?: array of string,
  advantageAudience?: oneOf(integer enum=[0,
  1],
  boolean),
  objective?: string enum=["OUTCOME_ENGAGEMENT",
  "OUTCOME_SALES",
  "OUTCOME_LEADS"],
  status?: string enum=["ACTIVE",
  "PAUSED"],
  campaignStatus?: string enum=["ACTIVE",
  "PAUSED"],
  adSetStatus?: string enum=["ACTIVE",
  "PAUSED"],
  adStatus?: AdActivationStatus,
  bidStrategy?: string enum=["LOWEST_COST_WITHOUT_CAP",
  "LOWEST_COST_WITH_BID_CAP",
  "COST_CAP",
  "LOWEST_COST_WITH_MIN_ROAS"],
  bidAmount?: number,
  roasAverageFloor?: number,
  dsaBeneficiary?: string maxLength=100,
  dsaPayor?: string maxLength=100,
  regionalRegulatedCategories?: array of string,
  regionalRegulationIdentities?: object}
```

## CtwaMultiResponse

```text
zernio-python/openapi.yaml:30072
{adType: string enum=["multi"],
  ads: array of object,
  platformCampaignId: string,
  platformAdSetId: string,
  message: string,
  recoveredWrites?: MetaRecoveredWrites,
  warnings?: array of string,
  ignoredFields?: array of string}
```

## CtwaSingleResponse

```text
zernio-python/openapi.yaml:30045
{adType: string enum=["single"],
  ad: object,
  message: string,
  recoveredWrites?: MetaRecoveredWrites,
  warnings?: array of string,
  ignoredFields?: array of string}
```

## CursorPagination

```text
zernio-python/openapi.yaml:20248
{hasMore?: boolean,
  nextCursor?: ['string',
  'null']}
```

## CustomConversion

```text
zernio-python/openapi.yaml:30107
{id?: string,
  name?: ['string',
  'null'],
  rule?: ['object',
  'null'],
  customEventType?: ['string',
  'null'],
  pixelId?: ['string',
  'null'],
  isArchived?: boolean,
  defaultConversionValue?: ['number',
  'null']}
```

## CustomConversionResult

```text
zernio-python/openapi.yaml:30117
{adAccountId?: string,
  customConversionId?: string,
  reused?: boolean,
  customConversion?: CustomConversion}
```

## DiscordGuildMember

```text
zernio-python/openapi.yaml:17141
{user?: {id?: string,
  username?: string,
  discriminator?: string,
  avatar?: ['string',
  'null'],
  global_name?: ['string',
  'null']},
  nick?: ['string',
  'null'],
  roles?: array of string,
  joined_at?: string format="date-time",
  premium_since?: ['string',
  'null'] format="date-time"}
```

## DiscordPlatformData

```text
zernio-python/openapi.yaml:19932
{channelId: string,
  embeds?: array of {title?: string,
  description?: string,
  url?: string,
  color?: integer,
  image?: {url?: string},
  thumbnail?: {url?: string},
  footer?: {text?: string,
  icon_url?: string},
  author?: {name?: string,
  url?: string,
  icon_url?: string},
  fields?: array of {name: string,
  value: string,
  inline?: boolean} maxItems=25} maxItems=10,
  poll?: {question?: {text: string},
  answers?: array of {poll_media?: {text?: string}} maxItems=10,
  duration?: integer minimum=1 maximum=768,
  allow_multiselect?: boolean},
  crosspost?: boolean,
  forumThreadName?: string,
  forumAppliedTags?: array of string maxItems=5,
  threadFromMessage?: {name?: string,
  autoArchiveDuration?: integer enum=[60,
  1440,
  4320,
  10080],
  rateLimitPerUser?: integer minimum=0 maximum=21600},
  tts?: boolean,
  webhookUsername?: string,
  webhookAvatarUrl?: string}
```

## DiscordRole

```text
zernio-python/openapi.yaml:17157
{id?: string,
  name?: string,
  color?: integer,
  position?: integer,
  permissions?: string,
  managed?: boolean,
  mentionable?: boolean,
  hoist?: boolean}
```

## DiscordScheduledEvent

```text
zernio-python/openapi.yaml:20086
{id?: string,
  guild_id?: string,
  channel_id?: ['string',
  'null'],
  creator_id?: ['string',
  'null'],
  name?: string,
  description?: ['string',
  'null'],
  scheduled_start_time?: string format="date-time",
  scheduled_end_time?: ['string',
  'null'] format="date-time",
  privacy_level?: integer enum=[2],
  status?: integer enum=[1,
  2,
  3,
  4],
  entity_type?: integer enum=[1,
  2,
  3],
  entity_id?: ['string',
  'null'],
  entity_metadata?: {location?: string},
  user_count?: integer,
  image?: ['string',
  'null']}
```

## DmButton

```text
zernio-python/openapi.yaml:8848
{type: string enum=["url",
  "postback",
  "phone"],
  title: string maxLength=20,
  url?: string format="uri",
  payload?: string,
  phone?: string}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · CommentAutomationQuickReply to ConversionAuditMonitor](114-models.md)

Next · [Version 1 models · EmailAddress to ForwardingRuleExcludedUserFields](116-models.md)
