# Version 1 models · TrackingLink to WebhookPayloadAccountPrivacyRequest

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

## TrackingLink

```text
zernio-python/openapi.yaml:29645
{id?: string,
  name?: string,
  code?: string,
  siteId?: string,
  profileId?: string,
  status?: string enum=["active",
  "paused"],
  destinations?: array of TrackingLinkDestination,
  campaign?: oneOf(TrackingLinkCampaign,
  null),
  url?: string,
  postbackUrl?: string,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## TrackingLinkCampaign

```text
zernio-python/openapi.yaml:29637
{platform?: string minLength=1 maxLength=32,
  campaignId?: string minLength=1 maxLength=200,
  utmCampaign?: string minLength=1 maxLength=200}
```

## TrackingLinkDestination

```text
zernio-python/openapi.yaml:29630
{url: string maxLength=2048 format="uri",
  weight: integer minimum=1 maximum=100}
```

## TrackingLinkStats

```text
zernio-python/openapi.yaml:29667
{fromDate: string format="date",
  toDate: string format="date",
  clicks: integer,
  conversions: integer,
  conversionRate: ['number',
  'null'],
  revenue: array of {currency: string,
  amount: number,
  conversions: integer},
  destinations: array of allOf(TrackingLinkDestination,
  {clicks: integer}),
  formerDestinationClicks: integer}
```

## TrackingSite

```text
zernio-python/openapi.yaml:29515
{id?: string,
  profileId?: string,
  name?: string,
  status?: string enum=["active",
  "paused",
  "removing"],
  install?: {method?: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow",
  "googletagmanager",
  "snippet"],
  storeAccountId?: ['string',
  'null'],
  tagManagerContainer?: ['string',
  'null'],
  snippet?: string},
  storeOrders?: boolean,
  siteKey?: string,
  domains?: array of string,
  customHostname?: {hostname?: string,
  status?: string enum=["pending",
  "active",
  "failed"],
  dnsRecord?: {type?: string enum=["CNAME"],
  name?: string,
  target?: string}},
  proxy?: {path?: string,
  secret?: ['string',
  'null'],
  status?: string enum=["verified",
  "unsigned",
  "unreachable",
  "unchecked"],
  checkedAt?: ['string',
  'null'] format="date-time",
  googleTags?: array of {id?: string,
  src?: string}},
  googleTagIds?: array of string,
  consentMode?: TrackingSiteConsentMode,
  destinationsMode?: string enum=["auto",
  "manual"],
  conversionValue?: string enum=["revenue",
  "profit"],
  customEvents?: array of {name: string,
  as: string,
  conversion: boolean},
  captureLeads?: boolean,
  captureWidgets?: boolean,
  linksOnly?: boolean,
  pixels?: array of TrackingSitePixel,
  consentModeBridge?: boolean,
  checks?: array of {key?: string,
  status?: string enum=["pending",
  "passed",
  "failed"],
  detail?: ['string',
  'null'],
  checkedAt?: string format="date-time"},
  setup?: {status?: string enum=["pending",
  "ready",
  "failed"]},
  trackingStatus?: ['string',
  'null'] enum=["tag_not_installed",
  "ready",
  "choose_ad_account",
  "no_ad_account_linked",
  null],
  trackingStatusDetail?: ['string',
  'null'],
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## TrackingSiteAdAccounts

```text
zernio-python/openapi.yaml:29496
array of {accountId: string,
  adAccountId: ['string',
  'null'] minLength=1 maxLength=100,
  destinationId?: string minLength=1 maxLength=200,
  eventNames?: array of string minLength=1 maxLength=100 minItems=1 maxItems=50} minItems=1 maxItems=20
```

## TrackingSiteConsentMode

```text
zernio-python/openapi.yaml:29481
string enum=["eu_opt_in",
  "opt_in",
  "opt_out"]
```

## TrackingSitePeriodTotals

```text
zernio-python/openapi.yaml:5358
{visits?: integer,
  bots?: integer,
  held?: integer,
  consented?: integer,
  purchases?: integer,
  recovered?: integer,
  leads?: integer,
  checkouts?: integer}
```

## TrackingSitePixel

```text
zernio-python/openapi.yaml:29485
{platform: string enum=["meta",
  "google",
  "tiktok",
  "linkedin",
  "pinterest",
  "snapchat",
  "reddit",
  "x",
  "microsoft"],
  id: string minLength=1 maxLength=64}
```

## TrackingTag

```text
zernio-python/openapi.yaml:31476
{id: string,
  siteTagId?: string,
  events?: array of TrackingTagEvent,
  name: string,
  platform: string enum=["metaads",
  "openaiads",
  "tiktokads",
  "googleads",
  "xads",
  "linkedinads",
  "pinterestads",
  "whopads",
  "applovinads"],
  kind: string enum=["pixel",
  "tag",
  "insight_tag"],
  status: string enum=["active",
  "inactive"],
  code?: string,
  lastFiredTime?: ['integer',
  'null'],
  isUnavailable?: boolean,
  installed?: boolean,
  creationTime?: integer,
  automaticMatchingFields?: array of string enum=["em",
  "ph",
  "fn",
  "ln",
  "ge",
  "db",
  "ct",
  "st",
  "zp",
  "country",
  "external_id"],
  ownerBusinessId?: ['string',
  'null'],
  ownerAdAccountId?: string,
  autoTagging?: boolean}
```

## TrackingTagDiagnostic

```text
zernio-python/openapi.yaml:31592
{key: string,
  title: string,
  description?: string,
  result: string,
  actionUrl?: string,
  alwaysUseDefaultValue?: boolean,
  primary?: boolean,
  countingType?: string enum=["one",
  "every"]}
```

## TrackingTagEvent

```text
zernio-python/openapi.yaml:31543
{id: string,
  name: string,
  type?: string,
  siteEvent?: string enum=["page_view",
  "view_content",
  "add_to_cart",
  "search",
  "initiate_checkout",
  "add_payment_info",
  "purchase"],
  siteEventId?: string,
  status?: string,
  defaultValue?: number,
  currency?: string,
  clickWindowDays?: integer,
  viewWindowDays?: integer,
  urlContains?: string,
  alwaysUseDefaultValue?: boolean,
  primary?: boolean,
  countingType?: string enum=["one",
  "every"]}
```

## TrackingTagEventInput

```text
zernio-python/openapi.yaml:31563
{adAccountId?: string,
  name?: string minLength=1 maxLength=200,
  type?: string,
  siteEvent?: string enum=["page_view",
  "view_content",
  "add_to_cart",
  "search",
  "initiate_checkout",
  "add_payment_info",
  "purchase"],
  enabled?: boolean,
  defaultValue?: number minimum=0,
  currency?: string,
  clickWindowDays?: integer minimum=1 maximum=365,
  viewWindowDays?: integer minimum=0 maximum=365,
  urlContains?: string minLength=1 maxLength=500}
```

## TrackingTagInstallBlockedReason

```text
zernio-python/openapi.yaml:31472
string enum=["insufficient_permissions",
  "scripts_stripped",
  "wordpress_com_plan",
  "no_widget_areas",
  "widgets_api_unavailable",
  "jetpack_site"]
```

## TrackingTagPartner

```text
zernio-python/openapi.yaml:31585
{id: string,
  name?: string}
```

## TrackingTagUser

```text
zernio-python/openapi.yaml:31577
{id: string,
  name?: string,
  tasks: array of string}
```

## TrackingWindow

```text
zernio-python/openapi.yaml:11789
{id: string,
  postId: string,
  accountId: string,
  platform: string,
  platformPostId: string,
  startsAt: string format="date-time",
  endsAt: string format="date-time",
  status: string enum=["open",
  "completing",
  "completed",
  "cancelled"],
  finalReadAt: ['string',
  'null'] format="date-time",
  completionReason: ['string',
  'null'] enum=["final_read",
  "unreachable",
  "post_deleted",
  "cancelled",
  null],
  requestedBy: string,
  latest: {views: integer,
  likes: integer,
  comments: integer,
  shares: integer,
  saves: integer,
  syncedAt: ['string',
  'null'] format="date-time"}}
```

## TrackingWindowResponse

```text
zernio-python/openapi.yaml:11820
{window: TrackingWindow}
```

## TreasuryPayee

```text
zernio-python/openapi.yaml:5912
{id?: string,
  payeeType?: string enum=["creator",
  "ad_account"],
  payeeRef?: string,
  country?: string,
  onboardingStatus?: string enum=["pending",
  "complete",
  "restricted"],
  detailsSubmitted?: boolean,
  payoutsEnabled?: boolean,
  createdAt?: string format="date-time"}
```

## TreasuryTopup

```text
zernio-python/openapi.yaml:5810
{id?: string,
  method?: string enum=["card",
  "bank_transfer"],
  purpose?: string enum=["balance",
  "payout_batch"],
  payoutBatch?: {id?: string,
  campaignId?: ['string',
  'null']},
  feeCoveredByZernio?: boolean,
  amountCents?: integer,
  feeCents?: ['integer',
  'null'],
  taxCents?: integer,
  chargedCents?: integer,
  stripeFeeCents?: ['integer',
  'null'],
  netCents?: ['integer',
  'null'],
  status?: string enum=["pending",
  "succeeded",
  "failed",
  "expired"],
  createdAt?: string format="date-time",
  succeededAt?: ['string',
  'null'] format="date-time",
  hasInvoice?: boolean,
  bonusCents?: ['integer',
  'null']}
```

## TreasuryTransfer

```text
zernio-python/openapi.yaml:5892
{id?: string,
  payeeId?: string minLength=24 maxLength=24,
  payeeName?: ['string',
  'null'],
  destinationType?: string enum=["creator",
  "ad_account"],
  amountCents?: integer,
  feeCents?: integer,
  totalCents?: integer,
  currency?: string,
  reference?: {type?: string,
  id?: string,
  name?: ['string',
  'null']},
  status?: string enum=["pending",
  "paid",
  "failed",
  "reversed"],
  failureReason?: ['string',
  'null'],
  createdAt?: string format="date-time"}
```

## TwitterPlatformData

```text
zernio-python/openapi.yaml:17877
{article?: XArticle,
  replyToTweetId?: string,
  quoteTweetId?: string,
  replySettings?: string enum=["following",
  "mentionedUsers",
  "subscribers",
  "verified"],
  threadItems?: array of {content?: string,
  mediaItems?: array of MediaItem},
  poll?: {options: array of string minLength=1 maxLength=25 minItems=2 maxItems=4,
  duration_minutes: integer minimum=5 maximum=10080},
  longVideo?: boolean default=false,
  geoRestriction?: GeoRestriction,
  paidPartnership?: boolean default=false,
  madeWithAi?: boolean default=false,
  sensitiveMedia?: {adultContent?: boolean,
  graphicViolence?: boolean,
  other?: boolean},
  mediaTaggedUsers?: array of string maxItems=10}
```

## UpdateCreatorCampaignRequest

```text
zernio-python/openapi.yaml:11339
{name?: string minLength=1 maxLength=200,
  brandName?: string minLength=1 maxLength=200,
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
  trackingDays?: integer minimum=1 maximum=365,
  trackingFrom?: string enum=["submission",
  "publish"],
  holdDays?: integer minimum=0 maximum=90,
  maxPostAgeMinutes?: ['integer',
  'null'] minimum=1,
  settlement?: string enum=["none",
  "external",
  "treasury"],
  economics?: CreatorCampaignEconomics,
  caps?: CreatorCampaignCaps,
  branding?: oneOf(CreatorCampaignBranding,
  null),
  landingUrl?: ['string',
  'null'] maxLength=2000 format="uri",
  codeDiscountPercent?: ['integer',
  'null'] minimum=1 maximum=100,
  autoPayout?: oneOf(CreatorCampaignAutoPayout,
  null),
  joinApproval?: string enum=["auto",
  "manual"],
  requireDraftApproval?: boolean,
  storeAccountId?: ['string',
  'null'],
  sampleProductIds?: array of string minLength=1 maxLength=64 maxItems=20,
  sampleContentDueDays?: integer minimum=1 maximum=365,
  creatorReturnOrigins?: array of string maxLength=300 maxItems=5,
  hostedJoinPage?: boolean,
  creatorPortalUrl?: ['string',
  'null'] maxLength=2000 format="uri"}
```

## UpdateEmailDraftRequest

```text
zernio-python/openapi.yaml:20597
{accountId: string,
  to?: array of EmailAddress maxItems=100,
  cc?: array of EmailAddress maxItems=100,
  bcc?: array of EmailAddress maxItems=100,
  replyTo?: array of EmailAddress maxItems=5,
  subject?: string maxLength=998,
  text?: string,
  html?: string,
  attachments?: array of EmailAttachmentInput maxItems=20,
  signatureId?: ['string',
  'null']}
```

## UploadTokenResponse

```text
zernio-python/openapi.yaml:23591
{token?: string,
  uploadUrl?: string format="uri",
  expiresAt?: string format="date-time",
  status?: string enum=["pending",
  "completed",
  "expired"]}
```

## UploadTokenStatusResponse

```text
zernio-python/openapi.yaml:23600
{token?: string,
  status?: string enum=["pending",
  "completed",
  "expired"],
  files?: array of UploadedFile,
  createdAt?: string format="date-time",
  expiresAt?: string format="date-time",
  completedAt?: ['string',
  'null'] format="date-time"}
```

## UploadedFile

```text
zernio-python/openapi.yaml:23574
{type?: string enum=["image",
  "video",
  "document"],
  url?: string format="uri",
  filename?: string,
  size?: integer,
  mimeType?: string}
```

## UsageAttributionGroup

```text
zernio-python/openapi.yaml:22491
allOf(UsageAttributionSlice,
  {key: string,
  profileId?: string,
  externalId?: ['string',
  'null']})
```

## UsageAttributionSlice

```text
zernio-python/openapi.yaml:22506
{byProduct?: {accounts?: number,
  numbers?: number,
  imessage?: number,
  rcs?: number,
  calls?: number,
  sms?: number,
  messages?: number,
  verify?: number,
  dlc?: number,
  xApi?: number,
  ads?: number,
  automations?: number,
  websiteEvents?: number,
  credits?: number,
  other?: number},
  totalUsd?: number}
```

## UsageMetering

```text
zernio-python/openapi.yaml:22350
{supported?: boolean,
  granularity?: string enum=["day",
  "month",
  "total"],
  days?: array of {date?: string format="date",
  accounts?: number,
  numbers?: number,
  imessage?: number,
  rcs?: number,
  calls?: number,
  sms?: number,
  messages?: number,
  verify?: number,
  dlc?: number,
  xApi?: number,
  ads?: number,
  automations?: number,
  websiteEvents?: number,
  credits?: number,
  other?: number},
  totals?: {accounts?: number,
  numbers?: number,
  imessage?: number,
  rcs?: number,
  calls?: number,
  sms?: number,
  messages?: number,
  verify?: number,
  dlc?: number,
  xApi?: number,
  ads?: number,
  automations?: number,
  websiteEvents?: number,
  credits?: number,
  other?: number,
  total?: number},
  lineItems?: array of {name?: string,
  product?: string enum=["accounts",
  "numbers",
  "imessage",
  "rcs",
  "calls",
  "sms",
  "messages",
  "verify",
  "dlc",
  "xApi",
  "ads",
  "automations",
  "websiteEvents",
  "credits",
  "other"],
  totalUsd?: number,
  quantity?: number,
  paidFrom?: string enum=["balance"]},
  peaks?: {accounts?: integer,
  numbers?: integer},
  callUsage?: {whatsapp?: {count?: integer,
  minutes?: integer},
  pstn?: {count?: integer,
  minutes?: integer}},
  period?: {start?: string format="date-time",
  end?: string format="date-time",
  source?: string enum=["cycle",
  "window"]},
  tax?: {taxUsd?: number,
  ratePercent?: ['number',
  'null'],
  jurisdictionLabel?: ['string',
  'null'],
  reverseCharge?: boolean},
  attribution?: {groupBy?: string enum=["profile",
  "account"],
  groups?: array of UsageAttributionGroup,
  unattributed?: UsageAttributionSlice,
  totals?: UsageAttributionSlice,
  restricted?: boolean},
  incomplete?: boolean,
  scope?: oneOf(UsageProfileRef,
  {accountId: string})}
```

## UsageProfileRef

```text
zernio-python/openapi.yaml:22500
{profileId: string,
  externalId: ['string',
  'null']}
```

## UsageStats

```text
zernio-python/openapi.yaml:22529
{billingSystem?: string enum=["stripe",
  "metronome"],
  planName?: string,
  billingPeriod?: string enum=["monthly",
  "yearly"],
  signupDate?: string format="date-time",
  billingAnchorDay?: integer,
  hasAccess?: boolean,
  customerId?: ['string',
  'null'],
  isInvitedUser?: boolean,
  autoUpgradeEnabled?: boolean,
  limits?: {uploads?: integer,
  profiles?: integer},
  usage?: {uploads?: integer,
  profiles?: integer,
  lastReset?: string format="date-time",
  connectedAccounts?: integer,
  xApiCalls?: {x_api_005?: integer,
  x_api_010?: integer,
  x_api_015?: integer},
  xApiCallsByOperation?: object},
  profiles?: array of allOf(UsageProfileRef,
  {usage?: {connectedAccounts?: integer}}),
  profile?: allOf(UsageProfileRef,
  {usage?: {connectedAccounts?: integer}}),
  spend?: {currentPeriodCents?: integer,
  creditsRemainingCents?: integer,
  xSpendCents?: integer,
  xSpendLimitCents?: ['integer',
  'null']}}
```

## User

```text
zernio-python/openapi.yaml:23662
{_id?: string,
  email?: string,
  name?: string,
  role?: string,
  disabledResourceGroups?: array of string,
  createdAt?: string format="date-time"}
```

## UserGetResponse

```text
zernio-python/openapi.yaml:23687
{user?: User}
```

## UsersListResponse

```text
zernio-python/openapi.yaml:23680
{users?: array of User}
```

## ValueRule

```text
zernio-python/openapi.yaml:24417
{id?: string,
  name: string minLength=1 maxLength=255,
  adjustSign: string enum=["INCREASE",
  "DECREASE"],
  adjustValue: integer minimum=1 maximum=1000,
  status?: string,
  criteria: array of ValueRuleCriterion minItems=1 maxItems=4}
```

## ValueRuleCriterion

```text
zernio-python/openapi.yaml:24374
{id?: string,
  criteriaType: string enum=["AGE",
  "GENDER",
  "OS_TYPE",
  "DEVICE_PLATFORM",
  "LOCATION",
  "PLACEMENT",
  "OMNI_CHANNEL",
  "AUDIENCE_LABEL"],
  operator: string enum=["CONTAINS"],
  criteriaValues: array of string minItems=1,
  criteriaValueTypes: array of string minItems=1}
```

## ValueRuleSet

```text
zernio-python/openapi.yaml:24473
{id: string,
  name: string,
  rules: array of ValueRule}
```

## Verification

```text
zernio-python/openapi.yaml:6982
{id?: string,
  status?: string enum=["pending",
  "approved",
  "expired",
  "max_attempts_reached",
  "canceled",
  "delivery_failed"],
  channel?: string enum=["sms",
  "whatsapp"],
  to?: string,
  expiresAt?: string format="date-time",
  attempts?: integer,
  maxAttempts?: integer,
  sendCount?: integer,
  lastSentAt?: ['string',
  'null'] format="date-time",
  deliveryStatus?: ['string',
  'null'] enum=["delivered",
  "read",
  "failed",
  null],
  deliveryErrorCode?: ['integer',
  'null'],
  createdAt?: string format="date-time",
  resend?: boolean}
```

## VoiceCallLineRates

```text
zernio-python/openapi.yaml:5205
{origination?: string enum=["local",
  "from_eea",
  "non_surcharged",
  "low_surcharged",
  "high_surcharged",
  "surcharged",
  "default",
  "unknown_caller"],
  perMinuteUsd?: number,
  minPerMinuteUsd?: number,
  maxPerMinuteUsd?: number,
  networks?: array of {name?: string,
  perMinuteUsd?: number,
  aboveRateCap?: boolean}}
```

## Webhook

```text
zernio-python/openapi.yaml:9688
{_id?: string,
  name?: string maxLength=50,
  url?: string format="uri",
  secret?: string,
  events?: array of string enum=["post.scheduled",
  "post.pending_approval",
  "post.published",
  "post.failed",
  "post.partial",
  "post.cancelled",
  "post.recycled",
  "post.platform.published",
  "post.platform.failed",
  "post.platform.deleted",
  "post.tiktok.url_resolved",
  "post.external.created",
  "post.external.updated",
  "post.external.deleted",
  "blog.article.published",
  "blog.article.failed",
  "account.connected",
  "account.disconnected",
  "account.permissions_changed",
  "account.ads.initial_sync_completed",
  "account.ads.sync_failed",
  "account.ads.sync_recovered",
  "account.restricted",
  "account.recovered",
  "analytics.synced",
  "post.tracking_completed",
  "post.authenticity_changed",
  "message.received",
  "conversation.started",
  "conversation.control_changed",
  "call.received",
  "call.ended",
  "call.failed",
  "call.permission_request",
  "call.transcript_segment",
  "call.recording_ready",
  "message.sent",
  "message.edited",
  "message.deleted",
  "message.delivered",
  "message.read",
  "message.played",
  "message.held",
  "message.failed",
  "reaction.received",
  "referral.received",
  "comment.received",
  "comment.updated",
  "comment.deleted",
  "mention.received",
  "review.new",
  "review.updated",
  "review.deleted",
  "review.restored",
  "lead.received",
  "conversion.received",
  "tracking_site.ready",
  "tracking_site.status_changed",
  "ad.status_changed",
  "ad.created",
  "ad.updated",
  "campaign.created",
  "campaign.updated",
  "ad_set.created",
  "ad_set.updated",
  "ad.review.approved",
  "ad.review.rejected",
  "ad.delivery_issue",
  "campaign.budget.depleted",
  "ad_account.status_changed",
  "campaign.status_changed",
  "ad.video.processed",
  "ad_rule.triggered",
  "managed_ads.application.submitted",
  "managed_ads.application.needs_info",
  "managed_ads.application.approved",
  "managed_ads.application.rejected",
  "managed_ads.account.opened",
  "managed_ads.account.ready",
  "managed_ads.account.failed",
  "managed_ads.account.paused",
  "managed_ads.account.resumed",
  "managed_ads.account.unused_warned",
  "managed_ads.account.settling",
  "managed_ads.account.closed",
  "managed_ads.account.budget_downsized",
  "managed_ads.verification.action_needed",
  "managed_ads.verification.in_review",
  "managed_ads.verification.verified",
  "managed_ads.verification.failed",
  "managed_ads.balance.low",
  "managed_ads.ad.review",
  "automation.check.completed",
  "automation.action.applied",
  "automation.action.failed",
  "automation.action.unknown",
  "automation.alert.opened",
  "automation.alert.escalated",
  "automation.alert.resolved",
  "whatsapp.template.status_updated",
  "whatsapp.template.category_updated",
  "whatsapp.account.name_status_updated",
  "whatsapp.account.quality_updated",
  "whatsapp.account.health_updated",
  "whatsapp.account.status_updated",
  "whatsapp.account.alert_received",
  "whatsapp.contact.identity_changed",
  "whatsapp.automatic_event",
  "whatsapp.number.activated",
  "whatsapp.number.declined",
  "whatsapp.number.action_required",
  "whatsapp.number.verification_required",
  "whatsapp.number.suspended",
  "whatsapp.number.reactivated",
  "whatsapp.number.released",
  "whatsapp.number.kyc_submitted",
  "phone_number.stock_available",
  "verification.approved",
  "verification.failed",
  "api.changelog.published",
  "sms.registration.action_required",
  "sms.registration.status_updated",
  "branded_calling.identity.status_updated",
  "branded_calling.identity.action_required",
  "branded_calling.number.status_updated",
  "rcs.agent.status_updated",
  "commerce.product.created",
  "commerce.product.updated",
  "commerce.product.deleted",
  "commerce.order.created",
  "commerce.order.updated",
  "commerce.order.refunded",
  "contact.tag_added",
  "contact.tag_removed",
  "contact.field_changed",
  "sequence.enrolled",
  "sequence.exited",
  "workflow.run.started",
  "workflow.run.completed",
  "workflow.run.failed",
  "support.run.completed",
  "support.run.failed",
  "campaign_submission.received",
  "campaign_submission.flagged",
  "campaign_submission.pending_review",
  "campaign_submission.approved",
  "campaign_submission.rejected",
  "creator_campaign.budget_exhausted",
  "creator_campaign.closed",
  "campaign_payout.payable",
  "campaign_payout.settled",
  "campaign_payout.failed",
  "campaign_participant.joined",
  "campaign_participant.suspended",
  "campaign_participant.removed",
  "account.rate_limited",
  "account.privacy_request",
  "calendar.event.created",
  "calendar.event.updated",
  "calendar.event.deleted",
  "email.sent",
  "email.opened",
  "email.link_clicked",
  "email.thread_replied",
  "email.send_failed",
  "email.bounced",
  "email.updated",
  "email.deleted",
  "file.created",
  "file.updated",
  "file.deleted",
  "file.picked",
  "contact.updated",
  "contact.deleted",
  "balance.low",
  "balance.empty",
  "balance.charged",
  "balance.auto_recharge.failed",
  "billing.publishing_blocked",
  "billing.publishing_unblocked",
  "campaign_participant.pending",
  "campaign_participant.approved",
  "campaign_participant.denied",
  "campaign_draft.submitted",
  "campaign_draft.approved",
  "campaign_draft.revision_requested",
  "campaign_draft.rejected",
  "campaign_sample.requested",
  "campaign_sample.approved",
  "campaign_sample.shipped",
  "campaign_sample.declined",
  "notification.sent"],
  isActive?: boolean,
  lastFiredAt?: string format="date-time",
  failureCount?: integer,
  customHeaders?: object,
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
  profileIds?: array of string,
  accountIds?: array of string}
```

## WebhookAdsAccount

```text
zernio-python/openapi.yaml:16162
{accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']}
```

## WebhookAdsSyncAccount

```text
zernio-python/openapi.yaml:10341
{accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']}
```

## WebhookAdsSyncAdAccount

```text
zernio-python/openapi.yaml:10357
{platformAdAccountId: string,
  name: ['string',
  'null']}
```

## WebhookAutomationRef

```text
zernio-python/openapi.yaml:16156
{id: string,
  kind: string}
```

## WebhookBlogArticle

```text
zernio-python/openapi.yaml:12492
{id: string,
  blogId: string,
  platform: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow",
  "webhook"],
  title: string,
  handle: string,
  url: ['string',
  'null'],
  publishDate: string format="date-time",
  publishedAt: ['string',
  'null'] format="date-time"}
```

## WebhookEmailTrackedMessage

```text
zernio-python/openapi.yaml:20962
{messageId?: string,
  threadId?: string,
  trackingId?: string,
  metadata?: ['object',
  'null']}
```

## WebhookLog

```text
zernio-python/openapi.yaml:9777
{userId?: string,
  webhookId?: string,
  webhookName?: string,
  eventId?: string,
  event?: string,
  test?: boolean,
  url?: string format="uri",
  status?: string enum=["success",
  "failed"],
  statusCode?: integer,
  requestPayload?: object,
  responseBody?: string,
  errorMessage?: string,
  attemptNumber?: integer,
  responseTime?: integer,
  createdAt?: string format="date-time"}
```

## WebhookPayloadAccountAdsInitialSyncCompleted

```text
zernio-python/openapi.yaml:10459
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.ads.initial_sync_completed"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null'],
  platformUserId?: string,
  profilePicture?: ['string',
  'null'] format="uri",
  platformAdAccountId?: string,
  platformAdAccountIds?: array of string},
  sync: {status: string enum=["success",
  "failure"],
  totalAds: integer,
  synced: integer,
  failed: integer,
  error?: string,
  errorCode?: string,
  errorSubcode?: string,
  errorCategory?: string enum=["token_invalid",
  "permission_denied",
  "no_ad_accounts",
  "rate_limited",
  "discovery_failed",
  "unknown"]},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountAdsSyncFailed

```text
zernio-python/openapi.yaml:10366
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.ads.sync_failed"],
  account: WebhookAdsSyncAccount,
  adAccount: WebhookAdsSyncAdAccount,
  sync: {lastSuccessfulSyncAt: string format="date-time",
  failureCount: integer,
  errorCategory: string enum=["ad_account_not_listed",
  "ad_account_inactive",
  "sync_error",
  "stale"],
  error: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountAdsSyncRecovered

```text
zernio-python/openapi.yaml:10420
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.ads.sync_recovered"],
  account: WebhookAdsSyncAccount,
  adAccount: WebhookAdsSyncAdAccount,
  sync: {lastSuccessfulSyncAt: string format="date-time",
  failingSince: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountConnected

```text
zernio-python/openapi.yaml:10023
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.connected"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: string,
  reconnected?: boolean,
  replacedAccountId?: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountDisconnected

```text
zernio-python/openapi.yaml:10262
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.disconnected"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: string,
  disconnectionType: string enum=["intentional",
  "unintentional"],
  reason: string,
  reasonCode?: string enum=["auth_failed",
  "imap_disabled",
  "tls_error",
  "unreachable",
  "replaced",
  "app_uninstalled"],
  reconnectUrl?: string format="uri",
  providerError?: AuthProviderError},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountPermissionsChanged

```text
zernio-python/openapi.yaml:10228
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.permissions_changed"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: string,
  oauthAppId: ['string',
  'null'],
  missingScopeAreas: array of string enum=["posting",
  "analytics",
  "comments",
  "messaging"],
  reason: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadAccountPrivacyRequest

```text
zernio-python/openapi.yaml:20780
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["account.privacy_request"],
  account: {accountId: string,
  profileId: string,
  platform: string,
  username: string,
  displayName?: ['string',
  'null']},
  privacyRequest: {type: string enum=["customer_data_request",
  "customer_redact",
  "shop_redact"],
  shopDomain: string,
  shopId: ['string',
  'null'],
  customer: {id?: ['string',
  'null'],
  email?: ['string',
  'null'],
  phone?: ['string',
  'null']},
  orderIds: array of string,
  dataRequestId: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · RcsBrand to TikTokSmartPlusReviewStatus](121-models.md)

Next · [Version 1 models · WebhookPayloadAccountRateLimited to WebhookPayloadEmailBounced](123-models.md)
