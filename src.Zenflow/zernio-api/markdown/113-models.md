# Version 1 models · BusinessAgentConnectorTool to CommentAutomationLog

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

## BusinessAgentConnectorTool

```text
zernio-python/openapi.yaml:31407
allOf(BusinessAgentConnectorToolInput,
  {id: string})
```

## BusinessAgentConnectorToolInput

```text
zernio-python/openapi.yaml:31394
{name: string,
  description: string,
  request_definition: object,
  user_auth_required?: boolean,
  user_auth_action_config?: object,
  transformation_spec?: object}
```

## BusinessAgentEventStatus

```text
zernio-python/openapi.yaml:31434
{status: string enum=["request_received",
  "processing",
  "sent",
  "failed",
  "skipped",
  "success"],
  event_type: string,
  error_message?: string,
  skipped_reason?: string,
  created_at: string format="date-time",
  updated_at: string format="date-time"}
```

## BusinessAgentFaq

```text
zernio-python/openapi.yaml:31242
allOf(BusinessAgentFaqInput,
  {id: string,
  created_at?: integer})
```

## BusinessAgentFaqInput

```text
zernio-python/openapi.yaml:31235
{question: string maxLength=1000,
  answer: string maxLength=8000,
  metadata?: object}
```

## BusinessAgentKnowledgeFile

```text
zernio-python/openapi.yaml:31272
{id: string,
  file_name: string}
```

## BusinessAgentOAuthClientCredentials

```text
zernio-python/openapi.yaml:31334
{token_url: string format="uri",
  scopes_to_request?: array of string,
  token_request_content_type?: string,
  client_id: string,
  client_secret: string}
```

## BusinessAgentSettings

```text
zernio-python/openapi.yaml:31146
{agent_id: string,
  channel: string,
  rollout: {enabled: boolean},
  handoff?: {enabled?: boolean,
  message?: string,
  message_selection?: string enum=["DEFAULT",
  "AGENT",
  "CUSTOM"]},
  followup?: {enabled?: boolean,
  followup_interval_in_seconds?: integer enum=[0,
  300,
  900,
  1800,
  3600,
  7200,
  28800,
  86400],
  message?: string},
  ai_audience?: ['string',
  'null'] enum=["EVERYONE",
  "ALLOWLISTED_ONLY",
  null],
  never_say_phrases?: array of string}
```

## BusinessAgentSkill

```text
zernio-python/openapi.yaml:31285
allOf(BusinessAgentSkillInput,
  {id: string,
  channel?: string,
  created_at?: integer,
  status?: string enum=["active",
  "pending_review",
  "blocked"]})
```

## BusinessAgentSkillInput

```text
zernio-python/openapi.yaml:31278
{title?: string maxLength=64,
  description?: string maxLength=1024,
  skill: string maxLength=20000}
```

## BusinessAgentStatus

```text
zernio-python/openapi.yaml:31178
{eligible: ['boolean',
  'null'],
  termsAccepted: boolean,
  onboarded: boolean,
  enabled: boolean,
  agentId: ['string',
  'null'],
  settings: oneOf(BusinessAgentSettings,
  null),
  manualSteps: array of {step: string enum=["accept_terms"],
  url: string format="uri",
  description: string},
  unverifiedSteps: array of {step: string enum=["attach_payment_method"],
  url: string format="uri",
  description: string}}
```

## BusinessAgentTestMessageResponse

```text
zernio-python/openapi.yaml:31422
{message_id: string,
  agent_response: string,
  conversation_id: string,
  timestamp?: integer,
  handoff_reason?: string,
  no_response_reason?: string,
  quick_replies?: array of string,
  product_variant_ids?: array of string}
```

## BusinessAgentUiSkill

```text
zernio-python/openapi.yaml:31309
allOf(BusinessAgentUiSkillInput,
  {id: string,
  created_at?: integer,
  updated_at?: integer})
```

## BusinessAgentUiSkillInput

```text
zernio-python/openapi.yaml:31298
{title?: string,
  component_type: string enum=["carousel_quick_reply",
  "carousel_url",
  "cta_url",
  "flow",
  "image",
  "interactive_list",
  "interactive_reply_buttons",
  "location",
  "location_request"],
  status: string enum=["enabled",
  "disabled"],
  instruction: string,
  flow_id?: integer}
```

## BusinessAgentWebsite

```text
zernio-python/openapi.yaml:31260
allOf(BusinessAgentWebsiteInput,
  {id: string,
  crawl_status?: string,
  crawl_error?: string,
  pages_crawled?: integer,
  last_crawled_at?: integer,
  created_at?: integer})
```

## BusinessAgentWebsiteInput

```text
zernio-python/openapi.yaml:31250
{url: string format="uri",
  included_sub_domains?: array of string,
  included_url_patterns?: array of string,
  excluded_sub_domains?: array of string,
  excluded_url_patterns?: array of string,
  single_urls?: array of string format="uri"}
```

## BusinessCenter

```text
zernio-python/openapi.yaml:24351
{bcId?: string,
  name?: string,
  advertiserCount?: ['integer',
  'null']}
```

## BusyBlock

```text
zernio-python/openapi.yaml:20764
{start?: string format="date-time",
  end?: string format="date-time"}
```

## Calendar

```text
zernio-python/openapi.yaml:20635
{id?: string,
  accountId?: string,
  provider?: string enum=["google",
  "microsoft"],
  name?: string,
  primary?: boolean,
  timezone?: ['string',
  'null'],
  color?: ['string',
  'null'],
  readOnly?: boolean}
```

## CalendarEvent

```text
zernio-python/openapi.yaml:20704
{id?: string,
  accountId?: string,
  provider?: string enum=["google",
  "microsoft"],
  calendarId?: string,
  title?: string,
  description?: ['string',
  'null'],
  location?: ['string',
  'null'],
  start?: string,
  end?: string,
  allDay?: boolean,
  timezone?: ['string',
  'null'],
  participants?: array of allOf(EmailAddress,
  {status?: string enum=["accepted",
  "declined",
  "tentative",
  "pending"],
  comment?: ['string',
  'null'],
  optional?: boolean,
  resource?: boolean,
  self?: boolean,
  organizer?: boolean}),
  organizer?: oneOf(EmailAddress,
  null),
  recurrence?: array of string,
  reminders?: {useDefault?: boolean,
  overrides?: array of {method?: string enum=["popup",
  "email"],
  minutes?: integer}},
  conferencing?: {provider?: string enum=["google_meet",
  "teams",
  "other"],
  url?: string format="uri"},
  busy?: boolean,
  visibility?: string enum=["default",
  "public",
  "private"],
  status?: string enum=["confirmed",
  "tentative",
  "cancelled"],
  icalUid?: ['string',
  'null'],
  masterEventId?: ['string',
  'null'],
  type?: string enum=["single",
  "series",
  "occurrence",
  "exception"],
  originalStart?: ['string',
  'null'],
  htmlLink?: ['string',
  'null'],
  readOnly?: boolean,
  metadata?: object,
  createdAt?: ['string',
  'null'] format="date-time",
  updatedAt?: ['string',
  'null'] format="date-time"}
```

## CalendarEventFields

```text
zernio-python/openapi.yaml:20652
{title?: string maxLength=1000,
  description?: string,
  location?: string,
  start?: string,
  end?: string,
  allDay?: boolean,
  timezone?: string,
  participants?: array of allOf(EmailAddress,
  {optional?: boolean,
  resource?: boolean}) maxItems=100,
  recurrence?: array of string maxItems=5,
  reminders?: {useDefault?: boolean,
  overrides?: array of {method?: string enum=["popup",
  "email"] default="popup",
  minutes: integer minimum=0 maximum=40320} maxItems=5},
  conferencing?: string enum=["google_meet",
  "teams"],
  busy?: boolean,
  visibility?: string enum=["default",
  "public",
  "private"],
  metadata?: object,
  notifyParticipants?: string enum=["all",
  "external",
  "none"] default="all"}
```

## CallRecord

```text
zernio-python/openapi.yaml:15024
{_id?: string,
  accountId?: string,
  conversationId?: ['string',
  'null'],
  contactId?: ['string',
  'null'],
  channel?: string enum=["whatsapp",
  "pstn"],
  direction?: string enum=["inbound",
  "outbound"],
  from?: string,
  to?: string,
  forwardTo?: ['string',
  'null'],
  greeting?: ['string',
  'null'],
  status?: string enum=["ringing",
  "answered",
  "ended",
  "failed"],
  isVoicemail?: boolean,
  amd?: boolean,
  answeredMachine?: ['boolean',
  'null'],
  forwardCallerId?: string enum=["business",
  "caller"],
  recordingEnabled?: boolean,
  transcriptionEnabled?: boolean,
  transcriptionLanguage?: string enum=["auto",
  "en",
  "es"],
  startedAt?: string format="date-time",
  answeredAt?: ['string',
  'null'] format="date-time",
  endedAt?: ['string',
  'null'] format="date-time",
  transferredAt?: ['string',
  'null'] format="date-time",
  durationSeconds?: integer,
  endReason?: string enum=["hangup",
  "no_answer",
  "rejected",
  "meta_rejected",
  "error"],
  hangupCause?: ['string',
  'null'],
  sipHangupCause?: ['string',
  'null'],
  callErrors?: array of {code?: integer,
  message?: string},
  recordingUrl?: ['string',
  'null'],
  lastTranscriptSnippet?: ['string',
  'null'],
  contentNotRetained?: boolean,
  transcript?: array of {text?: string,
  confidence?: number,
  at?: string format="date-time"},
  billing?: {metaMinutes?: number,
  telnyxSeconds?: number,
  transcriptionSeconds?: number,
  transcriptionCostUSD?: number,
  metaCostUSD?: number,
  telnyxCostUSD?: number,
  recordingCostUSD?: number,
  billableCostUSD?: number,
  totalCostUSD?: number,
  currency?: string},
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## CampaignAdjustment

```text
zernio-python/openapi.yaml:11730
{id: string,
  kind: string enum=["adjustment"],
  participantId: string,
  amountCents: integer,
  cause: string,
  actor: string,
  createdAt: string format="date-time"}
```

## CampaignAnalyticsResponse

```text
zernio-python/openapi.yaml:23892
{backfillPending?: boolean,
  campaign?: {id?: string,
  name?: ['string',
  'null'],
  platform?: string,
  status?: ['string',
  'null'],
  budget?: anyOf(AdCampaignBudget,
  null),
  currency?: ['string',
  'null']},
  analytics?: {summary?: allOf(AdMetrics,
  {searchImpressionShare?: ['number',
  'null'],
  searchBudgetLostImpressionShare?: ['number',
  'null'],
  searchRankLostImpressionShare?: ['number',
  'null'],
  searchTopImpressionShare?: ['number',
  'null'],
  searchAbsoluteTopImpressionShare?: ['number',
  'null']}),
  impressionShareCache?: {cachedAt?: ['string',
  'null'] format="date-time",
  stale?: boolean},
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

## CampaignBidding

```text
zernio-python/openapi.yaml:24598
{channel?: string enum=["SEARCH",
  "DISPLAY"],
  biddingStrategyType?: string,
  bidSpec?: {bidStrategy?: BidStrategy,
  bidAmount?: number,
  roasAverageFloor?: number,
  portfolioBidStrategyId?: string},
  portfolio?: {id?: string,
  name?: string},
  cachedAt?: ['string',
  'null'] format="date-time",
  stale?: boolean}
```

## CampaignDraft

```text
zernio-python/openapi.yaml:11597
{id: string,
  campaignId: string,
  participantId: string,
  creator: {id: string,
  displayName: string,
  avatarUrl: ['string',
  'null']},
  chainId: string,
  version: integer minimum=1,
  revisionOf: ['string',
  'null'],
  mediaUrl: string format="uri",
  mediaType: string enum=["video",
  "image"],
  caption: string,
  status: string enum=["submitted",
  "approved",
  "revision_requested",
  "rejected"],
  reviewNote: ['string',
  'null'],
  reviewedAt: ['string',
  'null'] format="date-time",
  submittedAt: string format="date-time",
  comments: array of {id: string,
  atMs: ['integer',
  'null'],
  body: string,
  createdAt: string format="date-time"},
  submissionId: ['string',
  'null']}
```

## CampaignDraftCounts

```text
zernio-python/openapi.yaml:11579
{submitted: integer,
  approved: integer,
  revision_requested: integer,
  rejected: integer}
```

## CampaignLedgerEntry

```text
zernio-python/openapi.yaml:11683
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
  debit: LedgerAccountSide,
  credit: LedgerAccountSide,
  holdUntil: ['string',
  'null'] format="date-time",
  releasedByEntryId: ['string',
  'null'],
  reversesEntryId: ['string',
  'null'],
  referenceType: ['string',
  'null'],
  referenceId: ['string',
  'null'],
  cause: string,
  externalReference: ['string',
  'null'],
  actor: string,
  createdAt: string format="date-time"}
```

## CampaignManagerReportMeta

```text
zernio-python/openapi.yaml:2597
{accountId?: string,
  cmProfileId?: string,
  kind?: string enum=["standard",
  "floodlight"],
  advertiserId?: string,
  floodlightConfigurationId?: string,
  fromDate?: string format="date",
  toDate?: string format="date"}
```

## CampaignMetricRow

```text
zernio-python/openapi.yaml:4665
{platform: string,
  adAccountId: string,
  campaignId: string,
  results?: object,
  name?: ['string',
  'null'],
  currency?: ['string',
  'null'],
  metrics?: allOf(AdMetrics),
  daily?: array of allOf(AdMetrics,
  {date: string format="date"}),
  lastSyncedAt?: ['string',
  'null']}
```

## CampaignMetricsResponse

```text
zernio-python/openapi.yaml:4709
{data: array of CampaignMetricRow,
  pagination: MetricsPagination,
  meta: allOf({fromDate: string,
  toDate: string,
  missingIds?: array of string},
  MetricsFreshness)}
```

## CampaignParticipant

```text
zernio-python/openapi.yaml:11404
{id: string,
  campaignId: string,
  creator: {id: string,
  displayName: string,
  email: ['string',
  'null'],
  avatarUrl: ['string',
  'null']},
  status: string enum=["invited",
  "pending",
  "active",
  "suspended",
  "removed",
  "denied"],
  paidOutside: boolean,
  joinedAt: ['string',
  'null'] format="date-time",
  accounts: array of {accountId: string,
  verifiedAt: ['string',
  'null'] format="date-time",
  platform: ['string',
  'null'],
  username: ['string',
  'null']},
  balances: CampaignParticipantBalances,
  flags: array of {code: string enum=["linked_accounts",
  "cross_operator"],
  detail: string,
  raisedAt: string format="date-time"},
  submissionCounts: CampaignSubmissionCounts,
  payout: {status: string enum=["not_started",
  "onboarding",
  "ready",
  "restricted"],
  country?: ['string',
  'null']}}
```

## CampaignParticipantBalances

```text
zernio-python/openapi.yaml:11394
{accruing: integer,
  owed: integer,
  payable: integer,
  settling: integer,
  settled: integer}
```

## CampaignPayable

```text
zernio-python/openapi.yaml:11701
{participantId: string,
  creator: {id: string,
  displayName: string},
  payableCents: integer,
  entries: array of string}
```

## CampaignReport

```text
zernio-python/openapi.yaml:11741
{spend: {budgetCents: integer,
  consumedCents: integer,
  settledCents: integer},
  views: {eligible: integer,
  total: integer,
  paid: integer},
  engagements: integer,
  submissions: CampaignSubmissionCounts,
  participants: array of {participantId: string,
  creator: {id: string,
  displayName: string},
  payableCents: integer,
  settlingCents: integer,
  settledCents: integer},
  authenticity: array of {from: integer,
  to: integer,
  count: integer}}
```

## CampaignResultMetric

```text
zernio-python/openapi.yaml:26856
{key: string,
  label: string,
  kind: string enum=["count",
  "money",
  "percent",
  "ratio"],
  currency: ['string',
  'null'],
  formula: ['string',
  'null'],
  builtIn: boolean}
```

## CampaignResultProfit

```text
zernio-python/openapi.yaml:26866
{marginPercent: ['number',
  'null'],
  costPerOrder: ['number',
  'null']}
```

## CampaignSample

```text
zernio-python/openapi.yaml:11649
{id: string,
  campaignId: string,
  participantId: string,
  creator: {id: string,
  displayName: string,
  avatarUrl: ['string',
  'null']},
  storeAccountId: string,
  productId: string,
  variantId: ['string',
  'null'],
  productTitle: string,
  variantTitle: ['string',
  'null'],
  shippingAddress: CampaignSampleShippingAddress,
  note: ['string',
  'null'],
  status: string enum=["pending",
  "approved",
  "shipped",
  "declined"],
  declineReason: ['string',
  'null'],
  discountCode: ['string',
  'null'],
  trackingUrl: ['string',
  'null'],
  approvedAt: ['string',
  'null'] format="date-time",
  shippedAt: ['string',
  'null'] format="date-time",
  requestedAt: string format="date-time",
  contentDueAt: ['string',
  'null'] format="date-time",
  contentOwed: boolean}
```

## CampaignSampleCounts

```text
zernio-python/openapi.yaml:11588
{pending: integer,
  approved: integer,
  shipped: integer,
  declined: integer}
```

## CampaignSampleShippingAddress

```text
zernio-python/openapi.yaml:11637
{name: string minLength=1 maxLength=200,
  line1: string minLength=1 maxLength=300,
  line2?: string maxLength=300,
  city: string minLength=1 maxLength=200,
  region?: string maxLength=200,
  postalCode: string minLength=1 maxLength=32,
  country: string minLength=2 maxLength=2,
  phone?: string maxLength=40}
```

## CampaignSettlement

```text
zernio-python/openapi.yaml:11717
{entryId: string,
  participantId: string,
  amountCents: integer,
  externalReference: ['string',
  'null'],
  payableCents: integer,
  settledAt: string format="date-time",
  transferId?: string,
  feeCents?: integer,
  totalCents?: integer}
```

## CampaignSubmission

```text
zernio-python/openapi.yaml:11465
{id: string,
  campaignId: string,
  participantId: string,
  creatorId: string,
  accountId: string,
  hasSparkCode?: boolean,
  platform: string enum=["tiktok",
  "instagram",
  "youtube",
  "threads",
  "pinterest",
  "facebook",
  "twitter"],
  platformPostId: string,
  platformPostUrl: ['string',
  'null'],
  externalPostId: ['string',
  'null'],
  trackingWindowId: ['string',
  'null'],
  mediaHash: ['string',
  'null'],
  submittedAt: string format="date-time",
  postPublishedAt: ['string',
  'null'] format="date-time",
  status: string enum=["received",
  "tracking",
  "pending_review",
  "approved",
  "rejected",
  "expired",
  "withdrawn"],
  rejectReason: ['string',
  'null'],
  reviewRound: integer minimum=0,
  reviewedBy: ['string',
  'null'],
  reviewedAt: ['string',
  'null'] format="date-time",
  viewsAtSubmission: ['integer',
  'null'],
  viewsLatest: ['integer',
  'null'],
  viewsEligible: ['integer',
  'null'],
  engagementsLatest: ['integer',
  'null'],
  viewsPaid: ['integer',
  'null'],
  paidViewsReadAt: ['string',
  'null'] format="date-time",
  lastAccruedViews: integer,
  accruedCents: integer,
  approvedCents: integer,
  viewBonusCents: integer,
  authenticityScore: ['integer',
  'null'] minimum=0 maximum=100,
  authenticityConfidence: ['number',
  'null'],
  flags: array of CampaignSubmissionFlag,
  draftId: ['string',
  'null'],
  createdAt: string format="date-time",
  updatedAt: string format="date-time",
  creator: {id: string,
  displayName: string,
  avatarUrl: ['string',
  'null']},
  authenticity: {score: integer,
  confidence: ['number',
  'null'],
  reasons: array of any},
  earnedCents: integer,
  releasedCents: integer,
  paidOutCents: integer,
  window: {id: string,
  endsAt: string format="date-time",
  status: string},
  post: {thumbnailUrl: ['string',
  'null'],
  caption: ['string',
  'null'],
  accountHandle: ['string',
  'null'],
  publishedAt: string format="date-time"}}
```

## CampaignSubmissionCounts

```text
zernio-python/openapi.yaml:11175
{received: integer,
  tracking: integer,
  pending_review: integer,
  approved: integer,
  rejected: integer,
  expired: integer,
  withdrawn: integer}
```

## CampaignSubmissionDetail

```text
zernio-python/openapi.yaml:11543
allOf(CampaignSubmission,
  {samples: array of {syncedAt: string format="date-time",
  views: integer,
  likes: integer,
  comments: integer,
  shares: integer,
  saves: integer}})
```

## CampaignSubmissionFlag

```text
zernio-python/openapi.yaml:11456
{code: string enum=["duplicate_media",
  "duplicate_post",
  "view_spike",
  "linked_accounts",
  "cross_operator",
  "unreachable",
  "post_deleted",
  "account_restricted",
  "low_authenticity",
  "x_read_cap",
  "paid_views",
  "organic_unverified"],
  detail: string,
  raisedAt: string format="date-time"}
```

## CoexistenceHistorySync

```text
zernio-python/openapi.yaml:23466
{status?: string enum=["requested",
  "imported",
  "declined",
  "already_synced",
  "refused"],
  requestId?: ['string',
  'null'],
  refusedAt?: ['string',
  'null'] format="date-time"}
```

## CommentAttachment

```text
zernio-python/openapi.yaml:8287
{type: string,
  imageUrl?: string,
  url?: string}
```

## CommentAutomationActions

```text
zernio-python/openapi.yaml:8726
{likeComment?: boolean,
  hideComment?: boolean,
  sendCheckout?: oneOf(CommentAutomationSendCheckoutAction,
  null)}
```

## CommentAutomationAudience

```text
zernio-python/openapi.yaml:8631
{followerStatus?: string enum=["any",
  "follower",
  "non_follower"] default="any",
  minFollowerCount?: integer minimum=0,
  whenUnknown?: string enum=["send",
  "skip",
  "verify"] default="send",
  tapToUnlock?: boolean default=false,
  gateEveryone?: boolean default=false}
```

## CommentAutomationCheck

```text
zernio-python/openapi.yaml:28314
allOf(CommentAutomationLog,
  object)
```

## CommentAutomationDefinition

```text
zernio-python/openapi.yaml:27883
{name: string minLength=1 maxLength=200,
  status?: string enum=["active",
  "paused"] default="active",
  trigger: {type: string enum=["comment.keyword",
  "comment.live",
  "story.reply",
  "story.mention"],
  profileId: string,
  accountId: string,
  platformPostId?: ['string',
  'null'],
  targetType?: string enum=["post",
  "ad"] default="post",
  postId?: ['string',
  'null'],
  postTitle?: ['string',
  'null'],
  filter: CommentAutomationFilter,
  entry: array of string},
  orTriggers?: array of {type: string,
  filter: CommentAutomationFilter,
  entry: array of string} maxItems=1,
  graph: {nodes: array of {id: string,
  type: string,
  config: object},
  edges: array of {id?: string,
  source: string,
  target: string,
  sourceHandle?: ['string',
  'null']}},
  limits: {repeat: {mode: string enum=["once",
  "every_comment"],
  cooldownHours?: integer minimum=1},
  sameTextDedupeHours?: ['integer',
  'null'] minimum=1}}
```

## CommentAutomationDmMedia

```text
zernio-python/openapi.yaml:8782
{type: string enum=["image",
  "video",
  "audio",
  "file"],
  url: string format="uri"}
```

## CommentAutomationFilter

```text
zernio-python/openapi.yaml:27956
{left: {var?: string},
  op: string,
  right: {keywords: array of string,
  mode: string enum=["contains",
  "word",
  "exact"],
  exclude?: array of string,
  typoTolerance?: ['boolean',
  'null']}}
```

## CommentAutomationFollowGate

```text
zernio-python/openapi.yaml:8675
{message?: string maxLength=640,
  buttonLabel?: string maxLength=20,
  profileButtonLabel?: string minLength=1 maxLength=20,
  notFollowingMessage?: string maxLength=1000,
  notFollowingButtonLabel?: string minLength=1 maxLength=20}
```

## CommentAutomationLog

```text
zernio-python/openapi.yaml:8816
{id?: string,
  commentId?: string,
  commenterId?: string,
  commenterName?: ['string',
  'null'],
  commenterUsername?: ['string',
  'null'],
  commentText?: ['string',
  'null'],
  source?: ['string',
  'null'] enum=["comment",
  "live_comment",
  "story_reply",
  "story_mention",
  "dm",
  null],
  status?: string enum=["pending",
  "sent",
  "failed",
  "skipped",
  "gated"],
  audienceOutcome?: ['string',
  'null'] enum=["passed",
  "blocked",
  "gate_sent",
  "gate_passed",
  "gate_failed",
  null],
  gateButtonStatus?: ['string',
  'null'] enum=["delivered",
  "rejected",
  "omitted",
  null],
  commenterIsFollower?: ['boolean',
  'null'],
  commenterFollowerCount?: ['integer',
  'null'],
  gateResolvedAt?: ['string',
  'null'] format="date-time",
  error?: ['string',
  'null'],
  platformError?: {code?: integer,
  subcode?: integer},
  privateReplyConsumed?: ['boolean',
  'null'],
  commentReplyStatus?: ['string',
  'null'] enum=["pending",
  "sent",
  "failed",
  "skipped",
  null],
  commentReplyError?: ['string',
  'null'],
  publicReplyPostedAt?: ['string',
  'null'] format="date-time",
  likeSkipped?: ['string',
  'null'],
  hideSkipped?: ['string',
  'null'],
  mediaError?: ['string',
  'null'],
  nextDueAt?: ['string',
  'null'] format="date-time",
  clickedAt?: ['string',
  'null'] format="date-time",
  clickCount?: integer,
  createdAt?: string format="date-time"}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · AutomationConditionResult to BusinessAgentConnectorInput](112-models.md)

Next · [Version 1 models · CommentAutomationQuickReply to ConversionAuditMonitor](114-models.md)
