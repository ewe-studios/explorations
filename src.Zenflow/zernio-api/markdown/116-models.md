# Version 1 models · EmailAddress to ForwardingRuleExcludedUserFields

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

## EmailAddress

```text
zernio-python/openapi.yaml:20242
{email: string format="email",
  name?: ['string',
  'null']}
```

## EmailAttachment

```text
zernio-python/openapi.yaml:20260
{id?: string,
  filename?: string,
  contentType?: string,
  size?: integer,
  isInline?: boolean,
  contentId?: ['string',
  'null']}
```

## EmailAttachmentInput

```text
zernio-python/openapi.yaml:20561
{filename: string,
  contentType: string,
  url?: string format="uri",
  base64?: string,
  contentId?: string}
```

## EmailCapabilities

```text
zernio-python/openapi.yaml:20324
{sync?: {mode?: string enum=["push",
  "poll"],
  typicalDelaySeconds?: integer},
  sentItems?: {mode?: string enum=["push",
  "poll"],
  typicalDelaySeconds?: integer},
  drafts?: {supported?: boolean,
  clientEditsVisible?: boolean,
  versioned?: boolean},
  forward?: {native?: boolean,
  asAttachment?: boolean},
  sendAs?: {list?: string enum=["provider",
  "partial",
  "declared"],
  sharedMailboxes?: boolean},
  signatures?: {provider?: string enum=["read",
  "none"],
  zernio?: boolean},
  labels?: {model?: string enum=["labels",
  "categories",
  "folders"]},
  bounces?: {detection?: boolean},
  scheduledSend?: {holdAsDraft?: boolean},
  tracking?: boolean}
```

## EmailClean

```text
zernio-python/openapi.yaml:20299
{text?: string,
  status?: string enum=["stripped",
  "unchanged",
  "fallback"],
  removed?: {quoted?: boolean,
  forwardHeader?: boolean,
  boilerplate?: boolean},
  signature?: ['string',
  'null'],
  forwarded?: {from?: ['string',
  'null'],
  to?: ['string',
  'null'],
  date?: ['string',
  'null'],
  subject?: ['string',
  'null']}}
```

## EmailDraft

```text
zernio-python/openapi.yaml:20547
allOf(EmailMessage,
  {object?: EmailDraftObject,
  id?: string,
  kind?: string enum=["new",
  "reply",
  "forward"],
  version?: string,
  messageId?: string,
  inReplyTo?: ['string',
  'null'],
  forwardOf?: ['string',
  'null'],
  trackingId?: ['string',
  'null']})
```

## EmailDraftObject

```text
zernio-python/openapi.yaml:20543
string enum=["draft"]
```

## EmailFolder

```text
zernio-python/openapi.yaml:20393
{id?: string,
  accountId?: string,
  provider?: string enum=["google",
  "microsoft",
  "imap"],
  name?: string,
  wellKnown?: string enum=["inbox",
  "sent",
  "drafts",
  "trash",
  "spam",
  "archive"],
  unreadCount?: integer,
  totalCount?: integer}
```

## EmailLabel

```text
zernio-python/openapi.yaml:20421
{id?: string,
  accountId?: string,
  provider?: string enum=["google",
  "microsoft",
  "imap"],
  name?: string,
  type?: string enum=["system",
  "user"],
  color?: {backgroundColor?: string,
  textColor?: string}}
```

## EmailListMeta

```text
zernio-python/openapi.yaml:20253
{filteredClientSide?: array of string}
```

## EmailMessage

```text
zernio-python/openapi.yaml:20269
{id?: string,
  threadId?: string,
  accountId?: string,
  provider?: string enum=["google",
  "microsoft",
  "imap"],
  folders?: array of string,
  from?: oneOf(EmailAddress,
  null),
  sender?: oneOf(EmailAddress,
  null),
  to?: array of EmailAddress,
  cc?: array of EmailAddress,
  bcc?: array of EmailAddress,
  replyTo?: array of EmailAddress,
  subject?: string,
  snippet?: string,
  text?: ['string',
  'null'],
  html?: ['string',
  'null'],
  attachments?: array of EmailAttachment,
  headers?: object,
  raw?: string,
  date?: string format="date-time",
  unread?: boolean,
  starred?: boolean,
  labels?: array of string,
  metadata?: object,
  trackingId?: ['string',
  'null'],
  clean?: EmailClean,
  draftId?: ['string',
  'null'],
  forwardedFrom?: ['string',
  'null']}
```

## EmailMessagePatch

```text
zernio-python/openapi.yaml:20403
{accountId: string,
  unread?: boolean,
  starred?: boolean,
  folder?: string,
  addLabels?: array of string maxItems=20,
  removeLabels?: array of string maxItems=20}
```

## EmailSendAs

```text
zernio-python/openapi.yaml:20445
{email?: string,
  name?: ['string',
  'null'],
  type?: string enum=["primary",
  "alias",
  "shared"],
  verificationStatus?: string enum=["accepted",
  "pending",
  "unverified"],
  isDefault?: boolean,
  source?: string enum=["provider",
  "declared"],
  replyTo?: ['string',
  'null'],
  signature?: {source?: string enum=["zernio",
  "gmail"],
  id?: ['string',
  'null'],
  html?: string,
  text?: ['string',
  'null']}}
```

## EmailSharedMailbox

```text
zernio-python/openapi.yaml:20435
{accountId?: string,
  address?: string format="email",
  displayName?: ['string',
  'null'],
  parentAccountId?: string,
  isActive?: boolean,
  addedAt?: string format="date-time"}
```

## EmailSignature

```text
zernio-python/openapi.yaml:20464
{id?: string,
  name?: string,
  html?: string,
  text?: ['string',
  'null'],
  accountId?: ['string',
  'null'],
  defaultFor?: array of string,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## EmailThread

```text
zernio-python/openapi.yaml:20373
{id?: string,
  accountId?: string,
  provider?: string enum=["google",
  "microsoft",
  "imap"],
  subject?: string,
  snippet?: string,
  participants?: array of EmailAddress,
  messageIds?: array of string,
  draftIds?: array of string,
  folders?: array of string,
  labels?: array of string,
  hasAttachments?: boolean,
  hasDrafts?: boolean,
  unread?: boolean,
  starred?: boolean,
  earliestMessageAt?: ['string',
  'null'] format="date-time",
  latestMessageReceivedAt?: ['string',
  'null'] format="date-time",
  latestMessageSentAt?: ['string',
  'null'] format="date-time"}
```

## ErrorResponse

```text
zernio-python/openapi.yaml:8436
{error?: string,
  type?: string enum=["invalid_request_error",
  "authentication_error",
  "permission_error",
  "not_found",
  "rate_limit_error",
  "platform_error",
  "api_error"],
  code?: string,
  param?: string,
  docUrl?: string,
  platform?: string,
  platformError?: object,
  provider?: string,
  providerError?: {code?: ['string',
  'null'],
  message?: ['string',
  'null']},
  retryable?: boolean,
  requestId?: string,
  docsUrl?: string,
  details?: {stage?: string enum=["media",
  "campaign",
  "adset",
  "creative",
  "ad",
  "activation",
  "other"],
  adAccountId?: string,
  createdObjects?: array of {type?: string enum=["campaign",
  "adset",
  "creative",
  "ad",
  "video",
  "image"],
  id?: string,
  cleanup?: string enum=["deleted",
  "left_behind",
  "kept"]},
  unconfirmedWrite?: {type?: string enum=["campaign",
  "adset",
  "creative",
  "ad"],
  parentId?: string},
  quotaExhausted?: boolean,
  quotaScope?: string enum=["DEVELOPER",
  "ACCOUNT"],
  budgetScope?: string enum=["account",
  "user"]}}
```

## EventAgent

```text
zernio-python/openapi.yaml:29952
{name: string enum=["chatgpt",
  "claude",
  "perplexity",
  "gemini",
  "copilot",
  "meta_ai",
  "grok",
  "deepseek",
  "other"],
  vendor?: string minLength=1 maxLength=100,
  protocol?: string enum=["acp",
  "ucp",
  "shopify_agentic",
  "copilot_checkout",
  "perplexity_buy",
  "mcp",
  "business_agent",
  "browser"],
  involvement?: string enum=["executed",
  "referred"],
  verified?: boolean,
  verificationMethod?: string enum=["web_bot_auth",
  "visa_tap",
  "user_agent",
  "declared"],
  sessionId?: string minLength=1 maxLength=256,
  runId?: string minLength=1 maxLength=256}
```

## EventAutomationCheck

```text
zernio-python/openapi.yaml:28247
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
  event: ['string',
  'null'],
  eventId: ['string',
  'null'],
  subject: {kind?: string,
  id?: string,
  accountId?: string},
  facts: ['object',
  'null'],
  filter: array of AutomationFactResult,
  actions: array of AutomationRunResult,
  error: ['string',
  'null']}
```

## EventAutomationDefinition

```text
zernio-python/openapi.yaml:27795
{name: string minLength=1 maxLength=200,
  status?: string enum=["active",
  "paused"] default="active",
  trigger: AutomationEventTrigger,
  steps: array of oneOf(AutomationNotifyStep,
  AutomationEventActionStep) minItems=0 maxItems=10,
  limits?: AutomationEventLimits}
```

## EventConsent

```text
zernio-python/openapi.yaml:29718
{adStorage?: string enum=["GRANTED",
  "DENIED"],
  adUserData?: string enum=["GRANTED",
  "DENIED"],
  adPersonalization?: string enum=["GRANTED",
  "DENIED"],
  analyticsStorage?: string enum=["GRANTED",
  "DENIED"]}
```

## EventCorrection

```text
zernio-python/openapi.yaml:29697
{accountId?: string,
  destinationId?: string,
  platform?: ['string',
  'null'],
  status?: string enum=["corrected",
  "not_supported",
  "failed"],
  error?: ['string',
  'null']}
```

## EventDestination

```text
zernio-python/openapi.yaml:29709
allOf(ForwardingRule)
```

## EventSendWarning

```text
zernio-python/openapi.yaml:29713
{code?: string enum=["no_destination",
  "consent_missing"],
  message?: string}
```

## ExternalPostMediaItem

```text
zernio-python/openapi.yaml:17284
{type: string enum=["image",
  "video"],
  url: ['string',
  'null'],
  thumbnail?: string,
  mediaStatus?: string enum=["available",
  "unavailable"],
  unavailableReason?: string enum=["platform_withheld"]}
```

## ExternalPostSummary

```text
zernio-python/openapi.yaml:8111
{platform?: string,
  platformPostId?: string,
  platformPostUrl?: string,
  content?: string,
  publishedAt?: string format="date-time",
  mediaType?: string,
  thumbnailUrl?: string,
  mediaItems?: array of object,
  mediaProductType?: string,
  isAiGenerated?: boolean,
  isSharedToFeed?: boolean,
  mediaAudioType?: string,
  upcomingStartAt?: string format="date-time",
  isOwner?: ['boolean',
  'null'],
  analytics?: {likes?: integer,
  comments?: integer,
  shares?: integer,
  saves?: integer,
  sends?: integer,
  clicks?: integer,
  views?: integer,
  reach?: integer,
  impressions?: integer,
  engagementRate?: number,
  lastUpdated?: string format="date-time"}}
```

## ExternalPostWebhookPost

```text
zernio-python/openapi.yaml:13247
{id: string,
  platform: string,
  accountId: string,
  url: ['string',
  'null'],
  content: string,
  mediaType: string,
  mediaItems: array of ExternalPostMediaItem,
  thumbnailUrl: ['string',
  'null'],
  publishedAt: string format="date-time",
  mediaProductType?: string,
  isAiGenerated?: boolean,
  isSharedToFeed?: boolean,
  mediaAudioType?: string,
  upcomingStartAt?: string format="date-time",
  source: string enum=["external"],
  deletedAt?: ['string',
  'null'] format="date-time"}
```

## FacebookAlbum

```text
zernio-python/openapi.yaml:18413
{id: string,
  name: ['string',
  'null'],
  description: ['string',
  'null'],
  count: ['integer',
  'null'],
  createdTime: ['string',
  'null']}
```

## FacebookBlockedUser

```text
zernio-python/openapi.yaml:18423
{id: string,
  name: ['string',
  'null']}
```

## FacebookBlockedUserRef

```text
zernio-python/openapi.yaml:18429
{psid?: string,
  userId?: string}
```

## FacebookPageImages

```text
zernio-python/openapi.yaml:18452
{pictureUrl: ['string',
  'null'],
  isDefaultPicture: boolean,
  coverPhotoId: ['string',
  'null'],
  coverUrl: ['string',
  'null']}
```

## FacebookPageInfo

```text
zernio-python/openapi.yaml:18438
{about: ['string',
  'null'],
  description: ['string',
  'null'],
  website: ['string',
  'null'],
  phone: ['string',
  'null'],
  emails: array of string,
  hours: object}
```

## FacebookPlatformData

```text
zernio-python/openapi.yaml:18014
{contentType?: string enum=["story",
  "reel"],
  title?: string,
  firstComment?: string,
  isAiGenerated?: boolean default=false,
  pageId?: string,
  albumId?: string,
  geoRestriction?: GeoRestriction,
  collaborators?: array of string,
  failedCollaborators?: array of {pageId: string,
  reason: string},
  facebookSettings?: FacebookSettings}
```

## FacebookPostEarningsResponse

```text
zernio-python/openapi.yaml:9513
{success?: boolean,
  accountId?: string,
  postId?: string,
  platform?: string,
  period?: string enum=["lifetime"],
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

## FacebookSettings

```text
zernio-python/openapi.yaml:18079
{draft?: boolean default=false,
  carouselCards?: array of {link: string format="uri",
  name?: string maxLength=255,
  description?: string maxLength=255} minItems=2 maxItems=10,
  carouselLink?: string format="uri",
  textFormatPresetId?: string}
```

## FacebookTaggedPost

```text
zernio-python/openapi.yaml:18395
{id: string,
  message: ['string',
  'null'],
  createdTime: ['string',
  'null'],
  taggedTime: ['string',
  'null'],
  permalinkUrl: ['string',
  'null'],
  pictureUrl: ['string',
  'null'],
  from: {id: string,
  name: ['string',
  'null']}}
```

## FacebookVisitorPost

```text
zernio-python/openapi.yaml:18363
{id: string,
  message: ['string',
  'null'],
  createdTime: ['string',
  'null'],
  from: {id: string,
  name: ['string',
  'null']},
  permalinkUrl: ['string',
  'null'],
  media: {mediaType: string enum=["image",
  "video",
  "carousel",
  "text"],
  thumbnailUrl: string,
  mediaItems: array of {type: string enum=["image",
  "video"],
  url: string,
  thumbnail?: string}}}
```

## FeedbackReceipt

```text
zernio-python/openapi.yaml:6611
{id?: string,
  status?: string enum=["received"],
  duplicate?: boolean}
```

## FileItem

```text
zernio-python/openapi.yaml:21258
{id: string,
  accountId: string,
  provider: string enum=["google",
  "microsoft"],
  name: string,
  kind: string enum=["file",
  "folder"],
  mimeType: ['string',
  'null'],
  size: ['integer',
  'null'],
  parentId: ['string',
  'null'],
  webUrl: ['string',
  'null'],
  downloadable: boolean,
  exportMimeType?: ['string',
  'null'],
  createdAt: ['string',
  'null'] format="date-time",
  modifiedAt: ['string',
  'null'] format="date-time",
  trashed: boolean}
```

## FilePickerSession

```text
zernio-python/openapi.yaml:21319
{id: string,
  url: string format="uri",
  expiresAt: string format="date-time"}
```

## FileShareLink

```text
zernio-python/openapi.yaml:21277
{url: string format="uri",
  scope: string enum=["anyone_with_link"]}
```

## FlowAutomationDefinition

```text
zernio-python/openapi.yaml:27971
{name: string minLength=1,
  description?: string,
  status?: string enum=["draft",
  "active",
  "paused"],
  trigger: {type?: string enum=["inbound_message",
  "api_call",
  "whatsapp_event",
  "referral",
  "story_mention",
  "comment",
  "reaction",
  "lead_received"],
  accountId: string},
  graph: {entryNodeId?: string,
  nodes: array of WorkflowNode,
  edges: array of WorkflowEdge}}
```

## FollowerStatsResponse

```text
zernio-python/openapi.yaml:23546
{accounts?: array of AccountWithFollowerStats,
  stats?: object,
  dateRange?: {from?: string format="date-time",
  to?: string format="date-time"},
  granularity?: string,
  pagination?: AccountCursorPagination,
  warning?: string}
```

## FoodMenu

```text
zernio-python/openapi.yaml:9209
{labels: array of FoodMenuLabel minItems=1,
  sections?: array of FoodMenuSection,
  cuisines?: array of string,
  sourceUrl?: string format="uri"}
```

## FoodMenuItem

```text
zernio-python/openapi.yaml:9177
{labels: array of FoodMenuLabel minItems=1,
  attributes?: FoodMenuItemAttributes,
  options?: array of {labels: array of FoodMenuLabel minItems=1,
  attributes: FoodMenuItemAttributes}}
```

## FoodMenuItemAttributes

```text
zernio-python/openapi.yaml:9155
{price?: Money,
  spiciness?: string enum=["SPICINESS_UNSPECIFIED",
  "MILD",
  "MEDIUM",
  "HOT"],
  allergen?: array of string,
  dietaryRestriction?: array of string,
  servesNumPeople?: integer minimum=1,
  preparationMethods?: array of string,
  mediaKeys?: array of string}
```

## FoodMenuLabel

```text
zernio-python/openapi.yaml:9141
{displayName: string,
  description?: string,
  languageCode?: string}
```

## FoodMenuSection

```text
zernio-python/openapi.yaml:9198
{labels: array of FoodMenuLabel minItems=1,
  items?: array of FoodMenuItem}
```

## ForwardEmailRequest

```text
zernio-python/openapi.yaml:20612
{accountId: string,
  to: array of EmailAddress minItems=1 maxItems=100,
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
  includeAttachments?: boolean default=true,
  excludeAttachmentIds?: array of string maxItems=50,
  metadata?: object,
  trackOpens?: boolean,
  trackLinks?: boolean,
  trackReplies?: boolean}
```

## ForwardingRule

```text
zernio-python/openapi.yaml:29361
{id?: string,
  profileId?: string,
  accountId?: string,
  destinationId?: string,
  eventNames?: array of string,
  sources?: array of string enum=["api",
  "relay",
  "hubspot",
  "meta_leads",
  "google_leads",
  "linkedin_leads",
  "tiktok_leads",
  "shopify",
  "woocommerce",
  "stripe",
  "paddle",
  "whop",
  "chargebee",
  "web",
  "salesforce",
  "gohighlevel",
  "postback",
  "form_leads",
  "agentic_order",
  "agent_conversation"],
  apiSecretVerified?: boolean,
  trackingTagProblem?: string,
  eventNameMap?: ['object',
  'null'],
  valueOverride?: ForwardingRuleValueOverride,
  valueCondition?: oneOf(ForwardingRuleValueCondition,
  null),
  eventValues?: oneOf(ForwardingRuleEventValues,
  null),
  agentPolicy?: ForwardingRuleAgentPolicy,
  agentEventName?: ['string',
  'null'],
  createdAt?: string format="date-time"}
```

## ForwardingRuleAgentPolicy

```text
zernio-python/openapi.yaml:29410
string enum=["send",
  "rename",
  "only",
  "exclude"]
```

## ForwardingRuleEventNameMap

```text
zernio-python/openapi.yaml:29454
object
```

## ForwardingRuleEventValue

```text
zernio-python/openapi.yaml:29429
oneOf({mode: string},
  {mode: string,
  amount: number minimum=0,
  currency: string},
  {mode: string,
  amount: number minimum=0 maximum=1000})
```

## ForwardingRuleEventValues

```text
zernio-python/openapi.yaml:29420
object
```

## ForwardingRuleExcludedUserFields

```text
zernio-python/openapi.yaml:29402
array of string enum=["email",
  "phone",
  "externalId",
  "firstName",
  "lastName",
  "city",
  "state",
  "zip",
  "country",
  "dob",
  "gender",
  "companyName",
  "title",
  "ipAddress",
  "userAgent"] maxItems=15
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · ConversionAuditMonitorAnswer to DmButton](115-models.md)

Next · [Version 1 models · ForwardingRuleValueCondition to GoogleSitelink](117-models.md)
