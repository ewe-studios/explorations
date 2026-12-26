# Version 1 models · WebhookPayloadAccountRateLimited to WebhookPayloadEmailBounced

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

## WebhookPayloadAccountRateLimited

```text
zernio-python/openapi.yaml:20833
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.rate_limited"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null'],
  reason: string enum=["recipient_burst",
  "provider_rejection",
  "bounces",
  "daily_cap"],
  cooldownMinutes: integer,
  resetsAt: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountRecovered

```text
zernio-python/openapi.yaml:20900
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.recovered"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']},
  recovery: {reason: string enum=["restricted",
  "suspended",
  "verification_required",
  "auth_expired"],
  restrictedSince: string format="date-time",
  recoveredAt: string format="date-time",
  postId: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountRestricted

```text
zernio-python/openapi.yaml:20860
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.restricted"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']},
  restriction: {reason: string enum=["restricted",
  "suspended",
  "verification_required",
  "auth_expired"],
  message: string,
  platformError: {code?: integer,
  subcode?: integer,
  message?: string},
  consecutiveFailures: integer,
  since: string format="date-time",
  postId: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAdAccountStatusChanged

```text
zernio-python/openapi.yaml:15877
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad_account.status_changed"],
  account: WebhookAdsAccount,
  adAccount: {platformAdAccountId: string,
  name: ['string',
  'null']},
  status: {previous: string enum=["active",
  "restricted",
  "disabled",
  "closed"],
  current: string enum=["active",
  "restricted",
  "disabled",
  "closed"],
  raw: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAdCreated

```text
zernio-python/openapi.yaml:15400
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad.created"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["AD"],
  platformId: string,
  platformAdAccountId: string,
  adId: string,
  name: string,
  campaign: {platformCampaignId: string,
  name: ['string',
  'null']},
  adSet: {platformAdSetId: string,
  name: ['string',
  'null']}},
  source: string enum=["zernio",
  "platform"],
  timestamp: string format="date-time"}
```

## WebhookPayloadAdDeliveryIssue

```text
zernio-python/openapi.yaml:15780
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad.delivery_issue"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["AD"],
  platformId: string,
  platformAdAccountId: string,
  adId: string,
  name: string},
  issue: {raw: string,
  reasons: array of {message: string}},
  timestamp: string format="date-time"}
```

## WebhookPayloadAdReview

```text
zernio-python/openapi.yaml:15718
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad.review.approved",
  "ad.review.rejected"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["AD"],
  platformId: string,
  platformAdAccountId: string,
  adId: string,
  name: string},
  review: {status: string enum=["approved",
  "rejected"],
  raw: string,
  reasons: array of {message: string}},
  timestamp: string format="date-time"}
```

## WebhookPayloadAdRuleTriggered

```text
zernio-python/openapi.yaml:15967
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad_rule.triggered"],
  account: WebhookAdsAccount,
  rule: {id: string,
  name: string,
  level: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  platformAdAccountId: string},
  run: {id: string,
  ranAt: string format="date-time",
  today: string format="date",
  timezone: string,
  timezoneAssumed: boolean,
  currency: ['string',
  'null']},
  objects: array of {platformId: string,
  name: string,
  platformCampaignId: ['string',
  'null'],
  conditions: array of {metric: string,
  window: string,
  op: string,
  value: number,
  actual: ['number',
  'null']},
  actions: array of {type: string enum=["pause",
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
  'null']}},
  timestamp: string format="date-time"}
```

## WebhookPayloadAdSetCreated

```text
zernio-python/openapi.yaml:15614
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad_set.created"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["AD_SET"],
  platformId: string,
  platformAdAccountId: string,
  name: ['string',
  'null'],
  campaign: {platformCampaignId: string,
  name: ['string',
  'null']}},
  source: string enum=["zernio",
  "platform"],
  timestamp: string format="date-time"}
```

## WebhookPayloadAdSetUpdated

```text
zernio-python/openapi.yaml:15661
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad_set.updated"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["AD_SET"],
  platformId: string,
  platformAdAccountId: string,
  name: ['string',
  'null'],
  campaign: {platformCampaignId: string,
  name: ['string',
  'null']}},
  changes: array of string enum=["name",
  "status",
  "budget",
  "bid",
  "schedule",
  "targeting",
  "creative",
  "settings"],
  source: string enum=["zernio",
  "platform"],
  timestamp: string format="date-time"}
```

## WebhookPayloadAdStatusChanged

```text
zernio-python/openapi.yaml:16172
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad.status_changed"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']},
  adObject: {level: string enum=["CAMPAIGN",
  "AD_SET",
  "AD"],
  platformId: string,
  platformAdAccountId: string},
  status: {raw: string},
  error?: {code: string,
  summary?: string,
  message?: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAdUpdated

```text
zernio-python/openapi.yaml:15455
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad.updated"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["AD"],
  platformId: string,
  platformAdAccountId: string,
  adId: string,
  name: string,
  campaign: {platformCampaignId: string,
  name: ['string',
  'null']},
  adSet: {platformAdSetId: string,
  name: ['string',
  'null']}},
  changes: array of string enum=["name",
  "status",
  "budget",
  "bid",
  "schedule",
  "targeting",
  "creative",
  "settings"],
  source: string enum=["zernio",
  "platform"],
  timestamp: string format="date-time"}
```

## WebhookPayloadAdVideoProcessed

```text
zernio-python/openapi.yaml:15356
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["ad.video.processed"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']},
  video: {id: string,
  platformAdAccountId: string,
  status: string enum=["ready",
  "error"],
  error: ['string',
  'null'],
  thumbnailUrl: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadAnalyticsSynced

```text
zernio-python/openapi.yaml:12016
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["analytics.synced"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string},
  sync: {syncedAt: string format="date-time",
  postsUpdated: integer},
  timestamp: string format="date-time"}
```

## WebhookPayloadApiChangelogPublished

```text
zernio-python/openapi.yaml:16862
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["api.changelog.published"],
  entry: ApiChangelogEntry,
  timestamp: string format="date-time"}
```

## WebhookPayloadAutomationAction

```text
zernio-python/openapi.yaml:16088
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["automation.action.applied",
  "automation.action.failed",
  "automation.action.unknown"],
  automation: WebhookAutomationRef,
  accountId: string,
  checkId: string,
  action: {id: string,
  subjectId: string,
  type: string,
  status: string enum=["applied",
  "skipped",
  "failed",
  "unknown"],
  reason: ['string',
  'null'],
  previous: ['object',
  'null'],
  target: ['object',
  'null'],
  actedAt: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadAutomationAlert

```text
zernio-python/openapi.yaml:16123
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["automation.alert.opened",
  "automation.alert.escalated",
  "automation.alert.resolved"],
  automation: WebhookAutomationRef,
  accountId: string,
  checkId: string,
  alert: {id: string,
  subjectId: string,
  severity: ['string',
  'null'] enum=["warning",
  "critical",
  null],
  reason: ['string',
  'null'] enum=["condition_cleared",
  "action_applied",
  "not_evaluated",
  "automation_changed",
  "automation_off",
  null]},
  timestamp: string format="date-time"}
```

## WebhookPayloadAutomationCheckCompleted

```text
zernio-python/openapi.yaml:16056
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["automation.check.completed"],
  automation: WebhookAutomationRef,
  accountId: string,
  check: {id: string,
  slot: string format="date-time",
  outcome: string enum=["triggered",
  "no_match",
  "cooldown",
  "daily_limit",
  "failed",
  "paused"],
  subjectsEvaluated: integer,
  actionsCount: integer,
  error: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadBalanceAutoRechargeFailed

```text
zernio-python/openapi.yaml:17016
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["balance.auto_recharge.failed"],
  autoRecharge: {attempt: integer minimum=0,
  failureKind: string enum=["declined",
  "no_card",
  "card_verification"],
  declineCode: ['string',
  'null'],
  reason: string,
  retryCount: integer minimum=1,
  nextRetryAt: ['string',
  'null'] format="date-time",
  disabled: boolean},
  balance: {spendableCents: integer},
  fundingUrl: string format="uri",
  timestamp: string format="date-time"}
```

## WebhookPayloadBalanceCharged

```text
zernio-python/openapi.yaml:16977
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["balance.charged"],
  topup: {id: string,
  trigger: string enum=["manual",
  "auto_top_up"],
  amountCents: integer,
  taxCents: integer,
  chargedCents: integer,
  currency: string enum=["usd"],
  card: {brand: string,
  last4: ['string',
  'null']}},
  balance: {spendableCents: integer},
  timestamp: string format="date-time"}
```

## WebhookPayloadBalanceEmpty

```text
zernio-python/openapi.yaml:16909
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["balance.empty"],
  balance: {spendableCents: integer},
  code: string enum=["insufficient_balance",
  "usage_limit_reached"],
  fundingUrl: string format="uri",
  timestamp: string format="date-time"}
```

## WebhookPayloadBalanceLow

```text
zernio-python/openapi.yaml:16884
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["balance.low"],
  balance: {spendableCents: integer,
  alertBelowCents: integer},
  fundingUrl: string format="uri",
  timestamp: string format="date-time"}
```

## WebhookPayloadBillingPublishingBlocked

```text
zernio-python/openapi.yaml:16934
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["billing.publishing_blocked"],
  billing: {reason: string enum=["payment_failed",
  "no_payment_method",
  "invalid_billing_address"],
  blockedAt: string format="date-time"},
  billingUrl: string format="uri",
  timestamp: string format="date-time"}
```

## WebhookPayloadBillingPublishingUnblocked

```text
zernio-python/openapi.yaml:16956
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["billing.publishing_unblocked"],
  billing: {blockedAt: ['string',
  'null'] format="date-time",
  unblockedAt: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadBlogArticleFailed

```text
zernio-python/openapi.yaml:12538
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["blog.article.failed"],
  article: WebhookBlogArticle,
  account: {id: string,
  platform: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow",
  "webhook"],
  username: ['string',
  'null']},
  profileId: ['string',
  'null'],
  failure: {reason: string enum=["not_published",
  "not_found",
  "platform_error",
  "account_unavailable"],
  message: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadBlogArticlePublished

```text
zernio-python/openapi.yaml:12505
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["blog.article.published"],
  article: WebhookBlogArticle,
  account: {id: string,
  platform: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow",
  "webhook"],
  username: ['string',
  'null']},
  profileId: ['string',
  'null'],
  timestamp: string format="date-time"}
```

## WebhookPayloadCalendarEvent

```text
zernio-python/openapi.yaml:20932
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["calendar.event.created",
  "calendar.event.updated",
  "calendar.event.deleted"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  calendarEvent: {id?: string,
  changeType?: string enum=["created",
  "updated",
  "deleted"],
  calendarId?: ['string',
  'null'],
  masterEventId?: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadCallEnded

```text
zernio-python/openapi.yaml:15133
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["call.ended"],
  call: {id?: string,
  metaCallId?: ['string',
  'null'],
  accountId?: string,
  phoneNumberId?: string,
  direction?: string enum=["inbound",
  "outbound"],
  from?: string,
  to?: string,
  startedAt?: string format="date-time",
  endedAt?: string format="date-time",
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
  isVoicemail?: boolean,
  callErrors?: array of {code?: integer,
  message?: string},
  recordingUrl?: string,
  recordingExpiresAt?: string format="date-time",
  billing?: {metaCostUSD?: number,
  telnyxCostUSD?: number,
  recordingCostUSD?: number,
  billableCostUSD?: number,
  totalCostUSD?: number}},
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadCallFailed

```text
zernio-python/openapi.yaml:15197
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["call.failed"],
  call: {id?: string,
  metaCallId?: ['string',
  'null'],
  accountId?: string,
  phoneNumberId?: string,
  direction?: string enum=["inbound",
  "outbound"],
  from?: string,
  to?: string,
  failedAt?: string format="date-time",
  error?: {code?: integer,
  message?: string}},
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadCallPermissionRequest

```text
zernio-python/openapi.yaml:15236
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["call.permission_request"],
  permission: {from?: string,
  response?: string enum=["accept",
  "reject"],
  isPermanent?: boolean,
  expirationTimestamp?: string format="date-time",
  responseSource?: string},
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadCallReceived

```text
zernio-python/openapi.yaml:15093
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["call.received"],
  call: {id?: string,
  metaCallId?: ['string',
  'null'],
  accountId?: string,
  phoneNumberId?: string,
  direction?: string enum=["inbound",
  "outbound"],
  from?: string,
  to?: string,
  forwardTo?: string,
  telnyxCallControlId?: string,
  telnyxCallSessionId?: string,
  contactId?: string,
  conversationId?: string,
  startedAt?: string format="date-time"},
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadCallRecordingReady

```text
zernio-python/openapi.yaml:15312
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["call.recording_ready"],
  call: {id?: string,
  metaCallId?: ['string',
  'null'],
  accountId?: string,
  phoneNumberId?: string,
  direction?: string enum=["inbound",
  "outbound"],
  from?: string,
  to?: string,
  contactId?: string,
  conversationId?: string,
  isVoicemail?: boolean},
  recording: {url: string format="uri",
  expiresAt: string format="date-time"},
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadCallTranscriptSegment

```text
zernio-python/openapi.yaml:15268
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["call.transcript_segment"],
  call: {id?: string,
  metaCallId?: ['string',
  'null'],
  accountId?: string,
  phoneNumberId?: string,
  direction?: string enum=["inbound",
  "outbound"],
  from?: string,
  to?: string,
  contactId?: string,
  conversationId?: string},
  segment: {text: string,
  confidence: ['number',
  'null'],
  at: string format="date-time"},
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignBudgetDepleted

```text
zernio-python/openapi.yaml:15834
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign.budget.depleted"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["CAMPAIGN"],
  platformId: string,
  platformAdAccountId: string,
  name: ['string',
  'null']},
  budget: {raw: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignCreated

```text
zernio-python/openapi.yaml:15522
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign.created"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["CAMPAIGN"],
  platformId: string,
  platformAdAccountId: string,
  name: ['string',
  'null']},
  source: string enum=["zernio",
  "platform"],
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignDraft

```text
zernio-python/openapi.yaml:10782
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign_draft.submitted",
  "campaign_draft.approved",
  "campaign_draft.revision_requested",
  "campaign_draft.rejected"],
  campaign: {id: string,
  name: string},
  participant: {id: string},
  creator: {id: string,
  displayName: string},
  draft: {id: string,
  chainId: string,
  version: integer minimum=1,
  revisionOf: ['string',
  'null'],
  status: string enum=["submitted",
  "approved",
  "revision_requested",
  "rejected"],
  mediaUrl: string,
  mediaType: string enum=["video",
  "image"],
  caption: string,
  reviewNote: ['string',
  'null'],
  comments: array of {atMs: ['integer',
  'null'],
  body: string}},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignParticipant

```text
zernio-python/openapi.yaml:10737
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign_participant.joined",
  "campaign_participant.pending",
  "campaign_participant.approved",
  "campaign_participant.denied",
  "campaign_participant.suspended",
  "campaign_participant.removed"],
  campaign: {id: string,
  name: string},
  participant: {id: string,
  status: string enum=["invited",
  "pending",
  "active",
  "suspended",
  "removed",
  "denied"],
  joinedAt: ['string',
  'null'] format="date-time"},
  creator: {id: string,
  displayName: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignPayout

```text
zernio-python/openapi.yaml:10667
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign_payout.payable",
  "campaign_payout.settled",
  "campaign_payout.failed"],
  campaign: {id: string,
  name: string,
  settlement: string enum=["none",
  "external",
  "treasury"]},
  participant: {id: string},
  creator: {id: string,
  displayName: string},
  payout: {payableCents: integer,
  settlement?: {entryId: string,
  amountCents: integer,
  externalReference: ['string',
  'null'],
  recorded: boolean,
  transferId?: string,
  feeCents?: integer,
  totalCents?: integer},
  failure?: {transferId: string,
  amountCents: integer,
  reason: string enum=["returned",
  "stale",
  "reversed"]}},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignSample

```text
zernio-python/openapi.yaml:10845
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign_sample.requested",
  "campaign_sample.approved",
  "campaign_sample.shipped",
  "campaign_sample.declined"],
  campaign: {id: string,
  name: string},
  participant: {id: string},
  creator: {id: string,
  displayName: string},
  sample: {id: string,
  storeAccountId: string,
  productId: string,
  variantId: ['string',
  'null'],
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
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignStatusChanged

```text
zernio-python/openapi.yaml:15918
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign.status_changed"],
  account: WebhookAdsAccount,
  campaign: {platformCampaignId: string,
  name: ['string',
  'null']},
  platform: string,
  adAccountId: string,
  status: {previous: string,
  current: string},
  reasons: {previous: array of string,
  current: array of string},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignSubmission

```text
zernio-python/openapi.yaml:10566
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign_submission.received",
  "campaign_submission.flagged",
  "campaign_submission.pending_review",
  "campaign_submission.approved",
  "campaign_submission.rejected"],
  campaign: {id: string,
  name: string},
  participant: {id: string},
  creator: {id: string,
  displayName: string},
  submission: {id: string,
  platform: string,
  platformPostId: string,
  platformPostUrl: ['string',
  'null'],
  status: string,
  viewsAtSubmission: ['integer',
  'null'],
  viewsEligible: ['integer',
  'null'],
  engagementsLatest: ['integer',
  'null'],
  viewsPaid: ['integer',
  'null'],
  flags: array of {code: string,
  detail: string}},
  timestamp: string format="date-time"}
```

## WebhookPayloadCampaignUpdated

```text
zernio-python/openapi.yaml:15562
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["campaign.updated"],
  account: WebhookAdsAccount,
  adObject: {level: string enum=["CAMPAIGN"],
  platformId: string,
  platformAdAccountId: string,
  name: ['string',
  'null']},
  changes: array of string enum=["name",
  "status",
  "budget",
  "bid",
  "schedule",
  "targeting",
  "creative",
  "settings"],
  source: string enum=["zernio",
  "platform"],
  timestamp: string format="date-time"}
```

## WebhookPayloadComment

```text
zernio-python/openapi.yaml:12127
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["comment.received"],
  comment: {id: string,
  postId: ['string',
  'null'],
  platformPostId: string,
  platform: string enum=["instagram",
  "facebook",
  "threads",
  "youtube",
  "linkedin",
  "bluesky",
  "reddit",
  "tiktok"],
  text: string,
  author: {id: string,
  username?: string,
  name?: string,
  picture?: ['string',
  'null'],
  isOwnAccount?: boolean,
  instagramProfile?: {isFollower?: ['boolean',
  'null'],
  isFollowing?: ['boolean',
  'null'],
  followerCount?: ['integer',
  'null'],
  isVerified?: ['boolean',
  'null']}},
  createdAt: string format="date-time",
  isReply: boolean,
  parentCommentId: ['string',
  'null'],
  isLive?: boolean,
  ad?: {id?: string,
  title?: string,
  originalMediaId?: string,
  promotionStatus?: string,
  isDarkPost?: boolean},
  attachment?: allOf(CommentAttachment)},
  post: {id: ['string',
  'null'],
  platformPostId: string,
  content: ['string',
  'null'],
  imageUrl: ['string',
  'null'],
  permalink: ['string',
  'null']},
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadCommentDeleted

```text
zernio-python/openapi.yaml:12397
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["comment.deleted"],
  comment: {id: string,
  postId: ['string',
  'null'],
  platformPostId: string,
  platform: string},
  post: {id: ['string',
  'null'],
  platformPostId: string,
  content: ['string',
  'null'],
  imageUrl: ['string',
  'null'],
  permalink: ['string',
  'null']},
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadCommentUpdated

```text
zernio-python/openapi.yaml:12291
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["comment.updated"],
  comment: {id: string,
  postId: ['string',
  'null'],
  platformPostId: string,
  platform: string,
  text: string,
  author: {id: string,
  username?: string,
  name?: string,
  picture?: ['string',
  'null'],
  isOwnAccount?: boolean},
  createdAt?: string format="date-time",
  isReply?: boolean,
  parentCommentId: ['string',
  'null'],
  change: string enum=["edited",
  "hidden",
  "unhidden"],
  isHidden: boolean},
  post: {id: ['string',
  'null'],
  platformPostId: string,
  content: ['string',
  'null'],
  imageUrl: ['string',
  'null'],
  permalink: ['string',
  'null']},
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadCommerceOrder

```text
zernio-python/openapi.yaml:30877
{test?: boolean,
  truncated?: boolean,
  id?: string,
  event?: string enum=["commerce.order.created",
  "commerce.order.updated",
  "commerce.order.refunded"],
  timestamp?: string format="date-time",
  profiles?: WebhookProfiles,
  store?: {accountId?: string,
  platform?: string enum=["shopify",
  "woocommerce"],
  shopId?: ['string',
  'null']},
  resource?: {type?: string enum=["order"],
  id?: string,
  status?: oneOf(CommerceOrderStatus,
  null),
  platformStatus?: ['string',
  'null']}}
```

## WebhookPayloadCommerceProduct

```text
zernio-python/openapi.yaml:30845
{test?: boolean,
  truncated?: boolean,
  id?: string,
  event?: string enum=["commerce.product.created",
  "commerce.product.updated",
  "commerce.product.deleted"],
  timestamp?: string format="date-time",
  store?: {accountId?: string,
  platform?: string enum=["shopify",
  "woocommerce"],
  shopId?: ['string',
  'null']},
  resource?: {type?: string enum=["product"],
  id?: string,
  status?: oneOf(CommerceProductStatus,
  null),
  platformStatus?: ['string',
  'null']}}
```

## WebhookPayloadContact

```text
zernio-python/openapi.yaml:21354
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["contact.updated",
  "contact.deleted"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  contact: {id?: string,
  changeType?: string enum=["updated",
  "deleted"]},
  timestamp: string format="date-time"}
```

## WebhookPayloadContactFieldChanged

```text
zernio-python/openapi.yaml:30934
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["contact.field_changed"],
  timestamp: string format="date-time",
  contact: {id?: string},
  field: string,
  previousValue: any,
  value: any,
  source: string enum=["api",
  "workflow",
  "automation"]}
```

## WebhookPayloadContactTag

```text
zernio-python/openapi.yaml:30911
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["contact.tag_added",
  "contact.tag_removed"],
  timestamp: string format="date-time",
  contact: {id?: string},
  tag: string,
  source: string enum=["api",
  "workflow",
  "automation"]}
```

## WebhookPayloadConversationControlChanged

```text
zernio-python/openapi.yaml:14976
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["conversation.control_changed"],
  conversation: InboxWebhookConversationDetail,
  account: InboxWebhookAccount,
  control: {owner: string enum=["app",
  "ai_agent",
  "other"],
  previousOwner: ['string',
  'null'] enum=["app",
  "ai_agent",
  "other",
  null],
  ownerAppId?: string,
  metadata?: string},
  changedAt: string format="date-time",
  timestamp: string format="date-time"}
```

## WebhookPayloadConversationStarted

```text
zernio-python/openapi.yaml:14890
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["conversation.started"],
  conversation: allOf(InboxWebhookConversationDetail,
  {metadata?: InboxConversationAdMetadata,
  adAttribution: ConversationAdAttribution}),
  account: InboxWebhookAccount,
  startedAt: string format="date-time",
  timestamp: string format="date-time"}
```

## WebhookPayloadConversion

```text
zernio-python/openapi.yaml:12795
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["conversion.received"],
  conversion: {eventId: string,
  eventName: string,
  eventTime: string format="date-time",
  receivedAt: string format="date-time",
  source: string,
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
  campaign: {platform?: string,
  adAccountId?: string,
  campaignId?: string},
  campaignMatch: string,
  profileId?: string,
  counted?: boolean},
  profileId: string,
  timestamp: string format="date-time"}
```

## WebhookPayloadCreatorCampaign

```text
zernio-python/openapi.yaml:10632
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["creator_campaign.budget_exhausted",
  "creator_campaign.closed"],
  campaign: {id: string,
  name: string,
  budgetCents: integer,
  budgetExhaustedAt?: string format="date-time",
  closedAt?: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailBounced

```text
zernio-python/openapi.yaml:21098
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.bounced"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  email: {messageId?: ['string',
  'null'],
  threadId?: string,
  internetMessageId?: ['string',
  'null'],
  trackingId?: ['string',
  'null'],
  metadata?: ['object',
  'null'],
  subject?: ['string',
  'null'],
  sentAt?: ['string',
  'null'] format="date-time"},
  bounce: {recipient?: string,
  type?: string enum=["hard",
  "soft",
  "undetermined"],
  category?: string enum=["user_unknown",
  "mailbox_full",
  "domain_not_found",
  "policy_blocked",
  "spam_blocked",
  "blocklisted",
  "message_too_large",
  "content_rejected",
  "auth_failure",
  "rate_limited",
  "other"],
  status?: ['string',
  'null'],
  smtpCode?: ['integer',
  'null'],
  diagnostic?: ['string',
  'null'],
  recommendedAction?: string enum=["remove",
  "retry",
  "review",
  "fix_configuration"],
  reportingMta?: ['string',
  'null'],
  detection?: string enum=["dsn",
  "ndr"],
  bounceMessageId?: string,
  bouncedAt?: string format="date-time",
  detectedAt?: string format="date-time"},
  timestamp: string format="date-time"}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · TrackingLink to WebhookPayloadAccountPrivacyRequest](122-models.md)

Next · [Version 1 models · WebhookPayloadEmailDeleted to WhatsAppConversationalAutomation](124-models.md)
