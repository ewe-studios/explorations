# Version 1 models · WebhookPayloadEmailDeleted to WhatsAppConversationalAutomation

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

## WebhookPayloadEmailDeleted

```text
zernio-python/openapi.yaml:21189
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.deleted"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  email: {messageId?: string,
  threadId?: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailLinkClicked

```text
zernio-python/openapi.yaml:21000
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.link_clicked"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  email: WebhookEmailTrackedMessage,
  click: {url?: string,
  linkIndex?: integer,
  clickedAt?: string format="date-time",
  count?: integer},
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailOpened

```text
zernio-python/openapi.yaml:20970
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.opened"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  email: WebhookEmailTrackedMessage,
  open: {openedAt?: string format="date-time",
  firstOpenedAt?: string format="date-time",
  count?: integer},
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailSendFailed

```text
zernio-python/openapi.yaml:21068
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.send_failed"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  scheduledEmail: {id?: string,
  scheduledFor?: string format="date-time",
  error?: string,
  metadata?: ['object',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailSent

```text
zernio-python/openapi.yaml:21217
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.sent"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  source: string enum=["send",
  "reply",
  "forward",
  "draft",
  "scheduled"],
  email: {messageId?: string,
  threadId?: string,
  trackingId?: ['string',
  'null'],
  metadata?: ['object',
  'null'],
  subject?: string,
  from?: oneOf(EmailAddress,
  null),
  to?: array of EmailAddress,
  cc?: array of EmailAddress,
  bcc?: array of EmailAddress,
  sentAt?: string format="date-time"},
  draftId?: ['string',
  'null'],
  scheduleId?: ['string',
  'null'],
  replyToMessageId?: ['string',
  'null'],
  forwardedFrom?: ['string',
  'null'],
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailThreadReplied

```text
zernio-python/openapi.yaml:21031
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.thread_replied"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  email: WebhookEmailTrackedMessage,
  reply: {messageId?: string,
  from?: oneOf(EmailAddress,
  null),
  receivedAt?: string format="date-time",
  count?: integer,
  clean?: {text?: string,
  status?: string enum=["stripped",
  "unchanged",
  "fallback"]}},
  timestamp: string format="date-time"}
```

## WebhookPayloadEmailUpdated

```text
zernio-python/openapi.yaml:21147
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["email.updated"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  email: {messageId?: string,
  threadId?: ['string',
  'null'],
  folder?: ['string',
  'null'],
  unread?: ['boolean',
  'null'],
  starred?: ['boolean',
  'null'],
  labels?: array of string},
  changes: {unread?: boolean,
  starred?: boolean,
  folder?: string,
  labelsAdded?: array of string,
  labelsRemoved?: array of string},
  timestamp: string format="date-time"}
```

## WebhookPayloadExternalPost

```text
zernio-python/openapi.yaml:13303
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["post.external.created",
  "post.external.updated",
  "post.external.deleted"],
  post: ExternalPostWebhookPost,
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadFile

```text
zernio-python/openapi.yaml:21326
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["file.created",
  "file.updated",
  "file.deleted"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  file: {id?: string,
  changeType?: string enum=["created",
  "updated",
  "deleted"]},
  timestamp: string format="date-time"}
```

## WebhookPayloadFilePicked

```text
zernio-python/openapi.yaml:21283
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["file.picked"],
  account: {accountId?: string,
  profileId?: string,
  platform?: string,
  username?: string,
  displayName?: ['string',
  'null']},
  picker: {sessionId?: string,
  files?: array of {id?: string,
  name?: string,
  mimeType?: ['string',
  'null'],
  kind?: string enum=["file",
  "folder"]}},
  timestamp: string format="date-time"}
```

## WebhookPayloadLead

```text
zernio-python/openapi.yaml:12858
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["lead.received"],
  lead: {id: string,
  platform?: ['string',
  'null'] enum=["meta",
  "google",
  "linkedin",
  "tiktok",
  "web",
  null],
  leadgenId: string,
  formId: string,
  formName?: ['string',
  'null'],
  adId?: ['string',
  'null'],
  adsetId?: ['string',
  'null'],
  campaignId?: ['string',
  'null'],
  fields: object,
  consents?: allOf(AdLeadConsents),
  publisherPlatform?: ['string',
  'null'] enum=["facebook",
  "instagram",
  null],
  isOrganic: boolean,
  createdAt: string format="date-time"},
  account: {id: string,
  accountId?: string,
  platform: string enum=["facebook",
  "googleads",
  "linkedinads",
  "tiktokads",
  "web"],
  profileId: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadManagedAds

```text
zernio-python/openapi.yaml:12612
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  event: string enum=["managed_ads.application.submitted",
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
  "managed_ads.ad.review"],
  workspaceId: string,
  enrollmentId: ['string',
  'null'],
  managedAdAccountId: ['string',
  'null'],
  platform: ['string',
  'null'] enum=["googleads",
  "metaads",
  null],
  platformAdAccountId: ['string',
  'null'],
  accountId: ['string',
  'null'],
  profileId: ['string',
  'null'],
  reason: string,
  application?: {status?: string enum=["pending",
  "awaiting_email_verification",
  "approved",
  "rejected"],
  legalName?: string,
  needs?: array of string enum=["confirm_contact_email",
  "answer_review_question"],
  decidedAt?: ['string',
  'null'] format="date-time"},
  account?: {name?: string,
  status?: string,
  currency?: string},
  failureReason?: string enum=["provisioning_failed"],
  closesUnusedAt?: string format="date-time",
  closeReason?: ['string',
  'null'] enum=["customer",
  "unused",
  "application_rejected",
  null],
  settlingSince?: ['string',
  'null'] format="date-time",
  settled?: boolean,
  finalSpendCents?: ['integer',
  'null'],
  finalFeeCents?: ['integer',
  'null'],
  dailyBudgetLimit?: {appliedCents?: integer,
  requestedCents?: integer},
  pauseReason?: string enum=["balance",
  "cap",
  "instant_ramp",
  "fleet_limit",
  "guard",
  "policy",
  "customer",
  "suspended"],
  pauseReasons?: array of string enum=["balance",
  "cap",
  "instant_ramp",
  "fleet_limit",
  "guard",
  "policy",
  "customer",
  "suspended"],
  resumedFrom?: string enum=["balance",
  "cap",
  "instant_ramp",
  "fleet_limit",
  "guard",
  "policy",
  "customer",
  "suspended"],
  verification?: {state?: string enum=["action_needed",
  "in_review",
  "verified",
  "failed"],
  action?: ['string',
  'null'] enum=["verify_with_google",
  "upload_documents",
  null],
  actionUrl?: ['string',
  'null'],
  documents?: array of string enum=["registration_document",
  "representative_id"],
  deadline?: ['string',
  'null'] format="date-time"},
  balance?: {level?: string enum=["low",
  "critical"],
  remainingUsdCents?: integer,
  runwayDays?: ['number',
  'null'],
  runLineUsdCents?: integer,
  autoTopUp?: boolean,
  autoTopUpBelowUsdCents?: ['integer',
  'null']},
  fundingUrl?: string,
  ad?: {id?: string,
  platformAdId?: ['string',
  'null'],
  name?: ['string',
  'null']},
  review?: {status?: string enum=["held",
  "approved",
  "rejected"],
  reason?: ['string',
  'null'],
  revision?: integer},
  timestamp: string format="date-time"}
```

## WebhookPayloadManagedAdsWorkspace

```text
zernio-python/openapi.yaml:12704
{id: string,
  test?: boolean,
  event: string enum=["managed_ads.application.submitted",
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
  "managed_ads.ad.review"],
  workspaceId: string,
  enrollmentId: ['string',
  'null'],
  managedAdAccountId: ['string',
  'null'],
  platform: ['string',
  'null'] enum=["googleads",
  "metaads",
  null],
  platformAdAccountId: ['string',
  'null'],
  accountId: ['string',
  'null'],
  profileId: ['string',
  'null'],
  reason: string,
  application?: {status?: string enum=["pending",
  "awaiting_email_verification",
  "approved",
  "rejected"],
  legalName?: string,
  needs?: array of string enum=["confirm_contact_email",
  "answer_review_question"],
  decidedAt?: ['string',
  'null'] format="date-time"},
  account?: {name?: string,
  status?: string,
  currency?: string},
  failureReason?: string enum=["provisioning_failed"],
  closesUnusedAt?: string format="date-time",
  closeReason?: ['string',
  'null'] enum=["customer",
  "unused",
  "application_rejected",
  null],
  settlingSince?: ['string',
  'null'] format="date-time",
  settled?: boolean,
  finalSpendCents?: ['integer',
  'null'],
  finalFeeCents?: ['integer',
  'null'],
  dailyBudgetLimit?: {appliedCents?: integer,
  requestedCents?: integer},
  pauseReason?: string enum=["balance",
  "cap",
  "instant_ramp",
  "fleet_limit",
  "guard",
  "policy",
  "customer",
  "suspended"],
  pauseReasons?: array of string enum=["balance",
  "cap",
  "instant_ramp",
  "fleet_limit",
  "guard",
  "policy",
  "customer",
  "suspended"],
  resumedFrom?: string enum=["balance",
  "cap",
  "instant_ramp",
  "fleet_limit",
  "guard",
  "policy",
  "customer",
  "suspended"],
  verification?: {state?: string enum=["action_needed",
  "in_review",
  "verified",
  "failed"],
  action?: ['string',
  'null'] enum=["verify_with_google",
  "upload_documents",
  null],
  actionUrl?: ['string',
  'null'],
  documents?: array of string enum=["registration_document",
  "representative_id"],
  deadline?: ['string',
  'null'] format="date-time"},
  balance?: {level?: string enum=["low",
  "critical"],
  remainingUsdCents?: integer,
  runwayDays?: ['number',
  'null'],
  runLineUsdCents?: integer,
  autoTopUp?: boolean,
  autoTopUpBelowUsdCents?: ['integer',
  'null']},
  fundingUrl?: string,
  ad?: {id?: string,
  platformAdId?: ['string',
  'null'],
  name?: ['string',
  'null']},
  review?: {status?: string enum=["held",
  "approved",
  "rejected"],
  reason?: ['string',
  'null'],
  revision?: integer},
  timestamp: string format="date-time"}
```

## WebhookPayloadMention

```text
zernio-python/openapi.yaml:12082
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["mention.received"],
  mention: {id: string,
  platform: string enum=["instagram",
  "facebook",
  "linkedin"],
  type: ['string',
  'null'] enum=["caption",
  "post",
  "comment",
  null],
  mediaId: ['string',
  'null'],
  postId: ['string',
  'null'],
  commentId: ['string',
  'null'],
  content: ['string',
  'null'],
  permalink: ['string',
  'null'],
  authorUrn: ['string',
  'null'],
  authorName: ['string',
  'null'],
  authorUsername: ['string',
  'null'],
  authorPicture: ['string',
  'null'],
  organizationalEntity: string,
  publishedAt: string format="date-time"},
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadMessage

```text
zernio-python/openapi.yaml:13805
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["message.received"],
  message: {id: string,
  conversationId: string,
  platform: string enum=["instagram",
  "facebook",
  "telegram",
  "whatsapp",
  "sms",
  "rcs",
  "twitter",
  "bluesky",
  "reddit",
  "slack",
  "tiktok",
  "imessage",
  "line",
  "wechat",
  "googlechat"],
  platformMessageId: string,
  direction: string enum=["incoming",
  "outgoing"],
  text: ['string',
  'null'],
  attachments: array of {type: string,
  originalType?: string,
  mimeType?: string,
  unavailableReason?: string enum=["platform_access",
  "processing",
  "download_failed"],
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
  isRead: boolean,
  sentVia?: ['string',
  'null'] enum=["human",
  "api",
  "broadcast",
  "sequence",
  "workflow",
  "comment_automation",
  "bulk-api",
  null],
  automationId?: ['string',
  'null'],
  workflowId?: ['string',
  'null'],
  executionId?: ['string',
  'null'],
  broadcastId?: ['string',
  'null'],
  sequenceId?: ['string',
  'null']},
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  metadata?: {standby?: boolean,
  quotedMessageId?: string,
  quotedMessage?: {messageId?: string,
  platformMessageId?: string},
  quickReplyPayload?: string,
  postbackPayload?: string,
  postbackTitle?: string,
  callbackData?: string,
  interactiveType?: string enum=["button_reply",
  "list_reply",
  "nfm_reply"],
  interactiveId?: string,
  buttonPayload?: string,
  flowResponseJson?: string,
  flowResponseData?: object,
  nfmReplyName?: string,
  order?: {catalog_id?: string,
  text?: string,
  product_items?: array of {product_retailer_id?: string,
  quantity?: integer,
  item_price?: number,
  currency?: string}},
  referredProduct?: {catalog_id?: string,
  product_retailer_id?: string},
  forwarded?: boolean,
  frequentlyForwarded?: boolean,
  location?: {latitude?: number,
  longitude?: number,
  name?: string,
  address?: string},
  contacts?: array of object,
  contactsOrigin?: string enum=["contact_request",
  "other"],
  storyReply?: {storyId: string,
  storyUrl?: string},
  isStoryMention?: boolean,
  referral?: {ctwa_clid?: string,
  source_id?: string,
  source_type?: string,
  source_url?: string,
  headline?: string,
  body?: string,
  media_type?: string,
  image_url?: string,
  video_url?: string,
  thumbnail_url?: string,
  welcome_message?: {text?: string},
  ad_id?: string,
  ref?: string,
  source?: string,
  type?: string,
  referer_uri?: string,
  ads_context_data?: {ad_title?: string,
  photo_url?: string,
  video_url?: string,
  post_id?: string,
  product_id?: string,
  flow_id?: string}},
  ad?: allOf(ConversationAdAttribution),
  unsupported?: {code?: integer,
  title?: string,
  details?: string,
  type?: string},
  noRenderableContent?: boolean,
  tiktokMessageType?: string,
  channel?: string,
  messageType?: string,
  threadId?: string,
  languageCode?: string,
  transcript?: string,
  markdownText?: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadMessageDeleted

```text
zernio-python/openapi.yaml:14742
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["message.deleted"],
  message: InboxWebhookMessage,
  deletedAt: string format="date-time",
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadMessageDeliveryStatus

```text
zernio-python/openapi.yaml:14776
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["message.delivered",
  "message.read",
  "message.played",
  "message.held",
  "message.failed"],
  message: InboxWebhookMessage,
  statusAt: string format="date-time",
  error?: {code?: integer,
  title?: string,
  message?: string,
  details?: string,
  href?: string format="uri",
  explanation?: ['string',
  'null']},
  pricing?: WhatsAppMessagePricing,
  billingConversation?: WhatsAppBillingConversation,
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadMessageEdited

```text
zernio-python/openapi.yaml:14700
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["message.edited"],
  message: InboxWebhookMessage,
  editHistory: array of InboxMessageEditHistoryEntry,
  editCount: integer,
  editedAt: string format="date-time",
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadMessageSent

```text
zernio-python/openapi.yaml:14368
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["message.sent"],
  message: {id: string,
  conversationId: string,
  platform: string enum=["instagram",
  "facebook",
  "telegram",
  "whatsapp",
  "twitter",
  "reddit",
  "bluesky",
  "slack",
  "tiktok",
  "imessage",
  "line",
  "wechat",
  "googlechat"],
  platformMessageId: string,
  direction: string enum=["incoming",
  "outgoing"],
  text: ['string',
  'null'],
  attachments: array of {type: string,
  originalType?: string,
  url: string,
  payload?: object},
  sender: {id: string,
  contactId?: string,
  name?: string,
  username?: string,
  picture?: string},
  sentAt: string format="date-time",
  isRead: boolean,
  source?: string enum=["whatsapp_business_app",
  "cloud_api",
  "meta_business_agent"],
  sentVia?: ['string',
  'null'] enum=["human",
  "api",
  "broadcast",
  "sequence",
  "workflow",
  "comment_automation",
  "bulk-api",
  null],
  automationId?: ['string',
  'null'],
  workflowId?: ['string',
  'null'],
  executionId?: ['string',
  'null'],
  broadcastId?: ['string',
  'null'],
  sequenceId?: ['string',
  'null']},
  pricing?: WhatsAppMessagePricing,
  billingConversation?: WhatsAppBillingConversation,
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  metadata?: {templateName?: string,
  templateLanguage?: string,
  templateHeader?: {format: string enum=["text",
  "image",
  "video",
  "document",
  "location"],
  text?: string,
  mediaUrl?: string},
  templateFooter?: string,
  templateButtons?: array of {type: string,
  text?: string,
  url?: string,
  phoneNumber?: string},
  unsupported?: {code?: integer,
  title?: string,
  details?: string,
  type?: string},
  noRenderableContent?: boolean,
  storyReply?: {storyId: string,
  storyUrl?: string},
  metaInteractive?: object,
  location?: {latitude?: number,
  longitude?: number,
  name?: string,
  address?: string},
  contacts?: array of object,
  quotedMessageId?: string,
  threadTs?: string,
  tiktokMessageType?: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadNotificationSent

```text
zernio-python/openapi.yaml:17051
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["notification.sent"],
  notification: {category: string enum=["postFailures",
  "accountIssues",
  "securityAlerts"],
  type: string enum=["post_failed",
  "account_disconnected",
  "conversions_failing",
  "api_key_handed_over",
  "whatsapp_inbound_lost"],
  subject: string,
  text: string,
  url: string format="uri",
  refs: {post?: {id: string},
  platforms?: array of {platform: string,
  accountId: string},
  account?: {id: string,
  platform: string,
  username: string,
  profileId: string},
  apiKey?: {id: string,
  keyPreview: ['string',
  'null'],
  expiresAt: ['string',
  'null'] format="date-time"}},
  reason?: string,
  actions: array of {type: string enum=["retry_post",
  "reconnect_account",
  "check_account"],
  operationId: string enum=["retryPost",
  "getConnectUrl",
  "getAccountHealth"],
  method: string enum=["GET",
  "POST"],
  path: string}},
  timestamp: string format="date-time"}
```

## WebhookPayloadPhoneNumberStockAvailable

```text
zernio-python/openapi.yaml:10189
{id: string,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["phone_number.stock_available"],
  stock: {country: string,
  types: array of {numberType: string,
  availableCount: integer},
  areaCode?: string,
  areaName?: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadPost

```text
zernio-python/openapi.yaml:9842
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["post.scheduled",
  "post.pending_approval",
  "post.published",
  "post.failed",
  "post.partial",
  "post.cancelled",
  "post.recycled"],
  post: {id: string,
  content?: string,
  contentNotRetained?: boolean,
  status: string,
  scheduledFor: string format="date-time",
  publishedAt?: string format="date-time",
  platforms: array of {platform: string,
  status: string,
  accountId?: string,
  platformPostId?: string,
  publishedUrl?: string,
  error?: string,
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
  platformError?: PostPlatformError},
  metadata?: object},
  timestamp: string format="date-time"}
```

## WebhookPayloadPostAuthenticityChanged

```text
zernio-python/openapi.yaml:11944
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["post.authenticity_changed"],
  post: {id: string,
  platform: string,
  platformPostId: string,
  accountId: string,
  profileId: string},
  authenticity: {score: integer,
  previousScore: integer,
  confidence: number,
  reasons: array of {code: string,
  weight: number},
  version: string,
  computedAt: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadPostPlatform

```text
zernio-python/openapi.yaml:9917
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["post.platform.published",
  "post.platform.failed",
  "post.platform.deleted",
  "post.tiktok.url_resolved"],
  post: {id: string,
  content: string,
  status: string,
  scheduledFor: string format="date-time",
  publishedAt?: string format="date-time",
  platforms: array of {platform: string,
  status: string,
  accountId?: string,
  platformPostId?: string,
  publishedUrl?: string,
  error?: string,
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
  platformError?: PostPlatformError},
  metadata?: object},
  platform: {name: string,
  status: string enum=["published",
  "failed",
  "deleted"],
  platformPostId?: string,
  publishedUrl?: string,
  error?: string,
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
  deletedAt?: string format="date-time"},
  account: {accountId: string,
  platform: string,
  username: string,
  displayName?: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadPostTrackingCompleted

```text
zernio-python/openapi.yaml:11858
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["post.tracking_completed"],
  post: {id: string,
  platform: string,
  platformPostId: string,
  accountId: string,
  profileId: string},
  window: {id: string,
  startsAt: string format="date-time",
  endsAt: string format="date-time",
  finalReadAt: string format="date-time",
  completionReason: string enum=["final_read",
  "unreachable",
  "post_deleted"]},
  final: {views: integer,
  likes: integer,
  comments: integer,
  shares: integer,
  saves: integer,
  syncedAt: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadReaction

```text
zernio-python/openapi.yaml:13660
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["reaction.received"],
  reaction: {emoji: string,
  action: string enum=["added",
  "removed"],
  messageId?: string,
  platformMessageId: string,
  sender: {id: string,
  contactId?: string,
  name?: string,
  username?: string,
  picture?: string,
  phoneNumber?: ['string',
  'null']},
  reactedAt: string format="date-time"},
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadReferral

```text
zernio-python/openapi.yaml:13728
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["referral.received"],
  referral: {ref?: string,
  source?: string,
  type?: string,
  referer_uri?: string,
  ad_id?: string,
  ads_context_data?: {ad_title?: string,
  photo_url?: string,
  video_url?: string,
  post_id?: string,
  product_id?: string,
  flow_id?: string}},
  sender: {id: string,
  contactId?: string},
  conversation: InboxWebhookConversation,
  account: InboxWebhookAccount,
  timestamp: string format="date-time"}
```

## WebhookPayloadReviewDeleted

```text
zernio-python/openapi.yaml:13137
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["review.deleted"],
  review: {id: string,
  platform: string enum=["googlebusiness",
  "facebook"],
  rating: ['integer',
  'null'] minimum=1 maximum=5,
  createdAt: ['string',
  'null'] format="date-time",
  lastSeenAt: string format="date-time"},
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadReviewNew

```text
zernio-python/openapi.yaml:13041
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["review.new"],
  review: ReviewWebhookReview,
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadReviewRestored

```text
zernio-python/openapi.yaml:13207
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["review.restored"],
  review: ReviewWebhookReview,
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadReviewUpdated

```text
zernio-python/openapi.yaml:13078
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["review.updated"],
  review: ReviewWebhookReview,
  account: {id: string,
  accountId?: string,
  platform: string,
  username: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadSequenceEnrollment

```text
zernio-python/openapi.yaml:30959
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["sequence.enrolled",
  "sequence.exited"],
  timestamp: string format="date-time",
  sequence: {id?: string,
  name?: string},
  contact: {id?: string},
  enrollment: {id?: string},
  exitReason?: string enum=["completed",
  "replied",
  "manual",
  "failed",
  "unsubscribed"]}
```

## WebhookPayloadSupportRun

```text
zernio-python/openapi.yaml:31032
{test?: boolean,
  truncated?: boolean,
  id: string,
  event: string enum=["support.run.completed",
  "support.run.failed"],
  timestamp: string format="date-time",
  run: SupportRun}
```

## WebhookPayloadTest

```text
zernio-python/openapi.yaml:17123
{id: string,
  event: string enum=["webhook.test"],
  message: string,
  timestamp: string format="date-time"}
```

## WebhookPayloadTrackingSite

```text
zernio-python/openapi.yaml:12468
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["tracking_site.ready"],
  trackingSite: TrackingSite,
  profileId: string,
  timestamp: string format="date-time"}
```

## WebhookPayloadTrackingSiteStatusChanged

```text
zernio-python/openapi.yaml:12584
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["tracking_site.status_changed"],
  trackingSite: TrackingSite,
  previousTrackingStatus: string enum=["tag_not_installed",
  "ready",
  "choose_ad_account",
  "no_ad_account_linked"],
  profileId: string,
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppAccountAlertReceived

```text
zernio-python/openapi.yaml:16666
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.account.alert_received"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: ['string',
  'null']},
  alert: {entityType: ['string',
  'null'],
  entityId: ['string',
  'null'],
  severity: ['string',
  'null'],
  status: ['string',
  'null'],
  type: ['string',
  'null'],
  description: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppAccountHealthUpdated

```text
zernio-python/openapi.yaml:16529
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.account.health_updated"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: ['string',
  'null']},
  health: {source: string enum=["status_check",
  "number_info"],
  changed: array of string enum=["send_block",
  "phone_status",
  "inbound"],
  sendBlocked: boolean,
  previousSendBlocked: boolean,
  sendBlockReasons: array of string,
  sendBlockSolution: ['string',
  'null'],
  phoneStatus: ['string',
  'null'],
  previousPhoneStatus: ['string',
  'null'],
  inboundReachesZernio: boolean,
  previousInboundReachesZernio: boolean,
  displayPhoneNumber: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppAccountNameStatusUpdated

```text
zernio-python/openapi.yaml:16424
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.account.name_status_updated"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: string},
  name: {status: string enum=["APPROVED",
  "DECLINED",
  "PENDING_REVIEW"],
  requestedName: ['string',
  'null'],
  rejectionReason: ['string',
  'null'],
  displayPhoneNumber: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppAccountQualityUpdated

```text
zernio-python/openapi.yaml:16475
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.account.quality_updated"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: ['string',
  'null']},
  quality: {source: string enum=["phone_number_quality_update",
  "business_capability_update"],
  metaEvent: ['string',
  'null'],
  qualityRating: ['string',
  'null'],
  previousQualityRating: ['string',
  'null'],
  messagingLimitTier: ['string',
  'null'],
  previousMessagingLimitTier: ['string',
  'null'],
  displayPhoneNumber: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppAccountStatusUpdated

```text
zernio-python/openapi.yaml:16596
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.account.status_updated"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: ['string',
  'null']},
  status: {status: string enum=["restricted",
  "active"],
  metaEvent: string,
  reason: ['string',
  'null'],
  violationType: ['string',
  'null'],
  restrictions: array of {type: string,
  expiresAt: ['string',
  'null']},
  banState: ['string',
  'null'],
  banDate: ['string',
  'null']},
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppContactIdentityChanged

```text
zernio-python/openapi.yaml:16734
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.contact.identity_changed"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: ['string',
  'null']},
  reason: string enum=["user_changed_number",
  "user_changed_user_id",
  "user_identity_changed",
  "user_id_update"],
  previous: WhatsAppContactIdentity,
  current: WhatsAppContactIdentity,
  contactId: ['string',
  'null'],
  conversationId: ['string',
  'null'],
  changedAt: string format="date-time",
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppTemplateCategoryUpdated

```text
zernio-python/openapi.yaml:16354
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.template.category_updated"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: string},
  template: {templateId: string,
  name: string,
  language: string,
  changeType: string enum=["scheduled",
  "applied"],
  category: string enum=["UTILITY",
  "MARKETING",
  "AUTHENTICATION"],
  previousCategory?: string enum=["UTILITY",
  "MARKETING",
  "AUTHENTICATION"],
  scheduledCategory?: string enum=["UTILITY",
  "MARKETING",
  "AUTHENTICATION"],
  effectiveAt?: string format="date-time"},
  timestamp: string format="date-time"}
```

## WebhookPayloadWhatsAppTemplateStatusUpdated

```text
zernio-python/openapi.yaml:16294
{id: string,
  profiles?: WebhookProfiles,
  test?: boolean,
  truncated?: boolean,
  event: string enum=["whatsapp.template.status_updated"],
  account: {accountId: string,
  profileId: string,
  platform: string enum=["whatsapp"],
  username: string,
  displayName?: string},
  template: {templateId: string,
  name: string,
  language: string,
  status: string enum=["APPROVED",
  "REJECTED",
  "PENDING",
  "PAUSED",
  "DISABLED",
  "IN_APPEAL",
  "PENDING_DELETION"],
  reason: string},
  timestamp: string format="date-time"}
```

## WebhookPayloadWorkflowRun

```text
zernio-python/openapi.yaml:30990
{test?: boolean,
  truncated?: boolean,
  id: string,
  profiles?: WebhookProfiles,
  event: string enum=["workflow.run.started",
  "workflow.run.completed",
  "workflow.run.failed"],
  timestamp: string format="date-time",
  workflow: {id?: string,
  name?: ['string',
  'null']},
  execution: {id?: string,
  status?: string enum=["running",
  "waiting",
  "completed",
  "exited",
  "failed"]},
  conversation: {id?: string},
  contact: {id?: string},
  trigger: {type?: ['string',
  'null'],
  text?: string},
  error?: string}
```

## WebhookProfiles

```text
zernio-python/openapi.yaml:9830
array of {id: string,
  externalId: ['string',
  'null']}
```

## WhatsAppBillingConversation

```text
zernio-python/openapi.yaml:14871
{id: ['string',
  'null'],
  expiresAt: ['string',
  'null'] format="date-time",
  originType: ['string',
  'null']}
```

## WhatsAppBodyComponent

```text
zernio-python/openapi.yaml:8990
{type: string enum=["body"],
  text: string,
  add_security_recommendation?: boolean,
  example?: {body_text?: array of array of string,
  body_text_named_params?: array of WhatsAppNamedParamExample}}
```

## WhatsAppButtonsComponent

```text
zernio-python/openapi.yaml:9042
{type: string enum=["buttons"],
  buttons: array of WhatsAppTemplateButton minItems=1}
```

## WhatsAppCarouselCardComponent

```text
zernio-python/openapi.yaml:9076
oneOf(WhatsAppHeaderComponent,
  WhatsAppBodyComponent,
  WhatsAppButtonsComponent)
```

## WhatsAppCarouselComponent

```text
zernio-python/openapi.yaml:9054
{type: string enum=["carousel"],
  cards: array of {components: array of WhatsAppCarouselCardComponent minItems=1} minItems=2 maxItems=10}
```

## WhatsAppCommerceSettings

```text
zernio-python/openapi.yaml:6747
{isCartEnabled?: boolean,
  isCatalogVisible?: boolean}
```

## WhatsAppConnectWarning

```text
zernio-python/openapi.yaml:2620
{code: string enum=["WHATSAPP_NUMBER_LIVE_ON_ANOTHER_APP"],
  message: string}
```

## WhatsAppContactIdentity

```text
zernio-python/openapi.yaml:16718
{phoneNumber: ['string',
  'null'],
  businessScopedUserId: ['string',
  'null'],
  parentBusinessScopedUserId: ['string',
  'null'],
  whatsappUsername: ['string',
  'null']}
```

## WhatsAppConversationalAutomation

```text
zernio-python/openapi.yaml:14955
{enable_welcome_message?: boolean,
  prompts?: array of string minLength=1 maxLength=80 maxItems=3,
  commands?: array of {command_name: string minLength=1 maxLength=30,
  command_description: string minLength=1 maxLength=256} maxItems=30}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · WebhookPayloadAccountRateLimited to WebhookPayloadEmailBounced](123-models.md)

Next · [Version 1 models · WhatsAppFooterComponent to YouTubeVideoRetentionResponse](125-models.md)
