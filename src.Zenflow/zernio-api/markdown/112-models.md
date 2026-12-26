# Version 1 models · AutomationConditionResult to BusinessAgentConnectorInput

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

## AutomationConditionResult

```text
zernio-python/openapi.yaml:28415
{path?: string,
  metric?: string,
  window?: string,
  op?: string,
  value?: number,
  compareTo?: string,
  actual?: ['number',
  'null'],
  met?: boolean}
```

## AutomationControls

```text
zernio-python/openapi.yaml:28675
{paused: boolean,
  pausedAt: ['string',
  'null'] format="date-time",
  adAccounts: array of AutomationAdAccountControls}
```

## AutomationDefinition

```text
zernio-python/openapi.yaml:27994
oneOf(AdRuleAutomationDefinition,
  EventAutomationDefinition,
  ScheduledAutomationDefinition,
  SequenceAutomationDefinition,
  CommentAutomationDefinition,
  FlowAutomationDefinition)
```

## AutomationEventActionStep

```text
zernio-python/openapi.yaml:27737
oneOf({id?: string,
  type: string,
  text: string minLength=1 maxLength=4096},
  {id?: string,
  type: string,
  workflowId: string},
  {id?: string,
  type: string,
  sequenceId: string},
  {id?: string,
  type: string,
  url: string,
  method?: string enum=["GET",
  "POST",
  "PUT",
  "PATCH",
  "DELETE"] default="POST",
  headers?: object,
  body?: string maxLength=10000},
  {id?: string,
  type: string,
  action: string enum=["add",
  "remove"],
  tag: string minLength=1 maxLength=80})
```

## AutomationEventLimits

```text
zernio-python/openapi.yaml:27707
{cooldown?: string,
  maxChangesPerDay?: integer minimum=1}
```

## AutomationEventTrigger

```text
zernio-python/openapi.yaml:27293
{type: string enum=["post.failed",
  "post.partial",
  "post.published",
  "post.scheduled",
  "post.recycled",
  "post.platform.published",
  "post.platform.failed",
  "post.platform.deleted",
  "post.external.created",
  "account.connected",
  "account.disconnected",
  "account.permissions_changed",
  "account.rate_limited",
  "account.ads.sync_failed",
  "ad.status_changed",
  "ad.review.rejected",
  "ad.delivery_issue",
  "campaign.budget.depleted",
  "ad_account.status_changed",
  "campaign.status_changed",
  "whatsapp.template.status_updated",
  "whatsapp.account.quality_updated",
  "commerce.order.created",
  "commerce.order.updated",
  "commerce.order.refunded",
  "message.received",
  "message.sent",
  "message.failed",
  "conversation.started",
  "reaction.received",
  "referral.received",
  "comment.received",
  "mention.received",
  "review.new",
  "call.received",
  "call.ended",
  "call.failed",
  "call.recording_ready",
  "lead.received",
  "email.opened",
  "email.link_clicked",
  "email.thread_replied"],
  profileId: string,
  accountIds?: array of string minItems=1 maxItems=100,
  filter?: AutomationFactCondition}
```

## AutomationFactCondition

```text
zernio-python/openapi.yaml:27371
oneOf({field: string,
  op: string enum=["equals",
  "not_equals",
  "contains",
  "not_contains",
  "starts_with",
  "ends_with",
  "exists",
  "not_exists",
  "matches",
  "greater_than",
  "less_than",
  "greater_or_equal",
  "less_or_equal",
  "before",
  "after",
  "has_tag",
  "not_has_tag",
  "is_true",
  "is_false"],
  value: ['string',
  'number']},
  {all: array of AutomationFactCondition minItems=1},
  {any: array of AutomationFactCondition minItems=1})
```

## AutomationFactResult

```text
zernio-python/openapi.yaml:28231
{field?: string,
  op?: string,
  value?: any,
  actual?: any,
  met?: boolean}
```

## AutomationGraph

```text
zernio-python/openapi.yaml:28011
{triggers: array of {type: string,
  config: object,
  entry?: array of string},
  nodes: array of {id: string,
  type: string,
  config: object,
  position?: {x: number,
  y: number},
  label?: string},
  edges: array of {id: string,
  source: string,
  target: string,
  sourceHandle: ['string',
  'null']},
  entry: array of string,
  limits: {cooldown?: string,
  maxChangesPerDay?: integer minimum=1,
  maxChangesPerObject?: integer minimum=1,
  stopOn?: array of string enum=["reply",
  "unsubscribe"]}}
```

## AutomationLimits

```text
zernio-python/openapi.yaml:27699
{cooldown?: string default="1d",
  maxChangesPerDay?: integer minimum=1 maximum=100,
  maxChangesPerObject?: integer minimum=1 maximum=100}
```

## AutomationNotifyStep

```text
zernio-python/openapi.yaml:27532
{id?: string,
  type: string,
  to?: array of {accountId: string,
  to?: string format="email",
  channelId?: string maxLength=64} minItems=1}
```

## AutomationPostSchedule

```text
zernio-python/openapi.yaml:27350
{type: string,
  every: string enum=["15m",
  "30m",
  "1h",
  "3h",
  "6h",
  "12h",
  "1d"],
  startsAt?: string format="date-time",
  endsAt?: string format="date-time"}
```

## AutomationPostSubjects

```text
zernio-python/openapi.yaml:27514
{each: string,
  profileId: string,
  accountIds?: array of string minItems=1 maxItems=100,
  publishedWithin?: string default="7d"}
```

## AutomationPreview

```text
zernio-python/openapi.yaml:28426
{evaluatedAt: string format="date-time",
  today: string format="date",
  timezone: string,
  timezoneAssumed: boolean,
  currency: ['string',
  'null'],
  hourlyThrough?: ['string',
  'null'] format="date-time",
  evaluated: integer,
  matched: integer,
  truncated: boolean,
  subjects: array of {subject: {kind?: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  id?: string,
  name?: string,
  campaignId?: ['string',
  'null']},
  group?: string,
  matched: boolean,
  conditions: array of AutomationConditionResult,
  wouldRun: array of {step?: string,
  type?: string}},
  groups?: array of {name?: string,
  matched?: boolean,
  conditions?: array of AutomationConditionResult,
  campaignIds?: array of string}}
```

## AutomationProblems

```text
zernio-python/openapi.yaml:28170
{problems?: array of {path: string,
  code: string enum=["invalid_value",
  "not_supported"],
  message: string}}
```

## AutomationRecord

```text
zernio-python/openapi.yaml:28073
{id: string,
  kind: string enum=["ad_rule",
  "event",
  "scheduled",
  "sequence",
  "comment",
  "workflow"],
  status: string enum=["draft",
  "active",
  "paused"],
  version: string,
  lastCheckAt: ['string',
  'null'] format="date-time",
  nextCheckAt: ['string',
  'null'] format="date-time",
  createdAt: string format="date-time",
  updatedAt: string format="date-time",
  template?: {id: string,
  name: ['string',
  'null'],
  version: integer,
  latestVersion: ['integer',
  'null']}}
```

## AutomationRun

```text
zernio-python/openapi.yaml:28351
{id: string,
  automationId: string,
  kind: string enum=["ad_rule",
  "event",
  "scheduled",
  "sequence",
  "comment",
  "workflow"],
  status: string enum=["live",
  "paused",
  "completed",
  "exited",
  "failed"],
  subject: {type?: string,
  id?: string,
  name?: ['string',
  'null'],
  handle?: ['string',
  'null']},
  startedAt: string format="date-time",
  endedAt: ['string',
  'null'] format="date-time",
  exitReason: ['string',
  'null'],
  error: ['string',
  'null'],
  steps: {done: integer,
  currentNodeId: ['string',
  'null']}}
```

## AutomationRunDetail

```text
zernio-python/openapi.yaml:28381
allOf(AutomationRun,
  {trace: array of {type: string,
  nodeId: ['string',
  'null'],
  subjectId: ['string',
  'null'],
  status: ['string',
  'null'],
  at: ['string',
  'null'] format="date-time",
  note: ['string',
  'null']}})
```

## AutomationRunResult

```text
zernio-python/openapi.yaml:28240
{type: string enum=["notify.send",
  "ads.boost_post",
  "messages.send",
  "workflows.start",
  "sequences.enroll",
  "webhook.call",
  "contacts.tag"],
  status: string enum=["pending",
  "applied",
  "skipped",
  "failed",
  "unknown"],
  reason: ['string',
  'null']}
```

## AutomationScheduleTrigger

```text
zernio-python/openapi.yaml:27262
{type: string,
  every?: string enum=["15m",
  "30m",
  "1h",
  "3h",
  "6h",
  "12h",
  "1d"],
  times?: array of {days: array of string enum=["mon",
  "tue",
  "wed",
  "thu",
  "fri",
  "sat",
  "sun"] minItems=1 maxItems=7,
  at: string} minItems=1 maxItems=24,
  startsAt?: string format="date-time",
  endsAt?: string format="date-time",
  quietHours?: {from: string,
  to: string}}
```

## AutomationSequenceStep

```text
zernio-python/openapi.yaml:27859
{type: string,
  after: string,
  message?: {text?: string,
  attachments?: array of {type: string,
  url: string,
  filename?: string}},
  template?: {name: string,
  language: string,
  components?: array of any,
  variableMapping?: object}}
```

## AutomationStep

```text
zernio-python/openapi.yaml:27567
oneOf({id?: string,
  type: string},
  {id?: string,
  type: string,
  includeManuallyPaused?: boolean},
  {id?: string,
  type: string,
  status?: string enum=["paused",
  "active"],
  renameSuffix?: string minLength=1 maxLength=50},
  {id?: string,
  type: string,
  by: string,
  max?: number,
  min?: number},
  {id?: string,
  type: string,
  amount: number},
  {id?: string,
  type: string,
  by: string,
  max?: number,
  min?: number},
  {id?: string,
  type: string,
  amount: number},
  {id?: string,
  type: string,
  target: string enum=["cpa",
  "roas"],
  by: string,
  max?: number,
  min?: number},
  {id?: string,
  type: string,
  target: string enum=["cpa",
  "roas"],
  amount: number},
  {id?: string,
  type: string,
  metric: string,
  window: string,
  best?: string enum=["highest",
  "lowest"],
  from: integer minimum=1 maximum=10,
  to: integer minimum=1 maximum=10,
  by?: string,
  amount?: number,
  min?: number,
  max?: number},
  {id?: string,
  type: string,
  add?: string minLength=1 maxLength=50,
  remove?: string minLength=1 maxLength=50,
  at?: string enum=["start",
  "end"]},
  AutomationApprovalStep,
  AutomationNotifyStep)
```

## AutomationSubjects

```text
zernio-python/openapi.yaml:27473
{each: string enum=["campaign",
  "adset",
  "ad",
  "keyword",
  "search_term"],
  adAccounts: array of {accountId: string,
  adAccountId: string maxLength=64} minItems=1 maxItems=1,
  campaignIds?: array of string maxLength=64 minItems=1 maxItems=100,
  filters?: array of AutomationAdFilter minItems=1 maxItems=10,
  groups?: array of {name: string minLength=1 maxLength=60,
  filters: array of AutomationAdFilter maxItems=10} minItems=1 maxItems=20}
```

## AutomationTemplate

```text
zernio-python/openapi.yaml:28532
{id: string,
  name: string,
  description: string,
  publisher: {type: string enum=["team",
  "zernio"]},
  visibility: string enum=["team",
  "link",
  "public"],
  version: integer minimum=1,
  areas: array of string enum=["ads",
  "events",
  "posts",
  "inbox",
  "comments"],
  inputs: array of AutomationTemplateInput,
  automations: array of AutomationTemplateAutomation,
  installs: integer,
  installedInTeam?: integer,
  share: {token: string,
  path: string},
  createdBy?: string,
  createdAt?: string format="date-time",
  updatedAt?: string format="date-time"}
```

## AutomationTemplateAutomation

```text
zernio-python/openapi.yaml:28513
{key: string,
  definition: object,
  graph?: oneOf(AutomationGraph,
  null)}
```

## AutomationTemplateContent

```text
zernio-python/openapi.yaml:28571
{from?: oneOf({automationIds: array of string minItems=1 maxItems=20},
  {templateId: string minLength=1 maxLength=64},
  {shareToken: string minLength=1 maxLength=64}),
  automations?: array of AutomationDefinition minItems=1 maxItems=20}
```

## AutomationTemplateInput

```text
zernio-python/openapi.yaml:28475
{key: string,
  type: string enum=["ad_account",
  "profile",
  "social_account",
  "social_accounts",
  "notify_destination",
  "sequence",
  "number",
  "money",
  "percent",
  "choice",
  "text"],
  label: string,
  optional?: boolean,
  default?: ['string',
  'number'],
  min?: number,
  exclusiveMin?: number,
  max?: number,
  integer?: boolean,
  options?: array of {value: ['string',
  'number'],
  label: string}}
```

## AutomationTemplateInstallRequest

```text
zernio-python/openapi.yaml:28606
{inputs?: object default={},
  targets?: array of {inputs: object} minItems=1 maxItems=50,
  status?: string enum=["active",
  "paused"] default="paused"}
```

## AutomationTemplateInstallResponse

```text
zernio-python/openapi.yaml:28660
oneOf({installation: AutomationTemplateInstallation},
  {installations: array of AutomationTemplateTargetResult})
```

## AutomationTemplateInstallation

```text
zernio-python/openapi.yaml:28635
{templateId: string,
  templateVersion: integer,
  automations: array of Automation}
```

## AutomationTemplateTargetResult

```text
zernio-python/openapi.yaml:28644
{target: integer,
  status: string enum=["created",
  "failed"],
  installation?: AutomationTemplateInstallation,
  error?: {code: string,
  message: string,
  param?: string,
  details?: object}}
```

## AutomationTestDecision

```text
zernio-python/openapi.yaml:28320
{wouldRun: boolean,
  reason?: string,
  matched: array of {type: string,
  value: string},
  plannedSteps: array of {type: string,
  summary: string},
  nextRunAt?: ['string',
  'null'] format="date-time"}
```

## AutomationTrigger

```text
zernio-python/openapi.yaml:27360
oneOf(AutomationScheduleTrigger,
  AutomationEventTrigger,
  AutomationPostSchedule)
```

## BalanceRequiredError

```text
zernio-python/openapi.yaml:8380
allOf(ErrorResponse,
  {funding_url: string format="uri",
  required_cents?: integer})
```

## BidStrategy

```text
zernio-python/openapi.yaml:24487
string enum=["LOWEST_COST_WITHOUT_CAP",
  "LOWEST_COST_WITH_BID_CAP",
  "COST_CAP",
  "LOWEST_COST_WITH_MIN_ROAS"]
```

## BillingDetails

```text
zernio-python/openapi.yaml:22266
{name: ['string',
  'null'],
  address: {line1?: ['string',
  'null'],
  line2?: ['string',
  'null'],
  city?: ['string',
  'null'],
  state?: ['string',
  'null'],
  postal_code?: ['string',
  'null'],
  country?: ['string',
  'null']},
  taxIds: array of {type: string,
  value: string,
  verification: ['string',
  'null'] enum=["pending",
  "verified",
  "unverified",
  "unavailable",
  null]}}
```

## BillingSnapshot

```text
zernio-python/openapi.yaml:22293
{billingSystem?: string enum=["metronome",
  "stripe",
  "shopify"],
  plan?: {name?: string,
  isUsageBased?: boolean,
  isPaid?: boolean},
  shopifyShopDomain?: ['string',
  'null'],
  period?: {start?: ['string',
  'null'] format="date-time",
  end?: ['string',
  'null'] format="date-time",
  anchorDay?: integer},
  balance?: {accruedThisPeriodCents?: integer,
  creditsRemainingCents?: integer},
  caps?: {xSpendUsedCents?: integer,
  xSpendLimitCents?: ['integer',
  'null']},
  status?: {hasAccess?: boolean,
  suspended?: boolean,
  suspendedAt?: ['string',
  'null'] format="date-time",
  suspensionReason?: ['string',
  'null'],
  openInvoiceUrl?: ['string',
  'null'],
  declineReason?: ['string',
  'null'],
  autoUpgradeEnabled?: boolean},
  legacy?: {limits?: {uploads?: integer,
  profiles?: integer}}}
```

## Blog

```text
zernio-python/openapi.yaml:30124
{id?: string,
  platform?: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow"],
  title?: string,
  handle?: string}
```

## BlogArticle

```text
zernio-python/openapi.yaml:30132
{id?: string,
  blogId?: string,
  platform?: string enum=["shopify",
  "wordpress",
  "wix",
  "webflow"],
  title?: string,
  bodyHtml?: ['string',
  'null'],
  handle?: string,
  url?: ['string',
  'null'],
  tags?: array of string,
  author?: ['string',
  'null'],
  excerpt?: ['string',
  'null'],
  image?: {url?: string,
  altText?: ['string',
  'null']},
  isPublished?: boolean,
  publishedAt?: ['string',
  'null'] format="date-time",
  status?: string enum=["publish",
  "future",
  "draft",
  "pending",
  "private"],
  publishDate?: ['string',
  'null'] format="date-time",
  createdAt?: ['string',
  'null'] format="date-time",
  updatedAt?: ['string',
  'null'] format="date-time"}
```

## BlueskyPlatformData

```text
zernio-python/openapi.yaml:19897
{langs?: array of string minItems=1 maxItems=3,
  threadItems?: array of {content?: string,
  mediaItems?: array of MediaItem}}
```

## BrandedCallingAddress

```text
zernio-python/openapi.yaml:6224
{streetAddress: string maxLength=255,
  extendedAddress?: string maxLength=255,
  city: string maxLength=100,
  administrativeArea: string,
  postalCode: string maxLength=20,
  country: string}
```

## BrandedCallingContact

```text
zernio-python/openapi.yaml:6215
{firstName: string maxLength=100,
  lastName: string maxLength=100,
  email: string format="email",
  jobTitle?: string maxLength=100,
  phoneNumber: string}
```

## BrandedCallingEnterprise

```text
zernio-python/openapi.yaml:6256
{id?: string,
  legalName?: string,
  doingBusinessAs?: string,
  organizationType?: string enum=["commercial",
  "government",
  "non_profit"],
  organizationLegalType?: string enum=["corporation",
  "llc",
  "partnership",
  "nonprofit",
  "other"],
  countryCode?: string enum=["US",
  "CA"],
  jurisdictionOfIncorporation?: string,
  website?: string,
  feinLast4?: string,
  industry?: string,
  numberOfEmployees?: string enum=["1-10",
  "11-50",
  "51-200",
  "201-500",
  "501-2000",
  "2001-10000",
  "10001+"],
  organizationContact?: BrandedCallingContact,
  billingContact?: BrandedCallingContact,
  physicalAddress?: BrandedCallingAddress,
  billingAddress?: BrandedCallingAddress,
  registered?: boolean,
  createdAt?: ['string',
  'null'] format="date-time"}
```

## BrandedCallingIdentity

```text
zernio-python/openapi.yaml:6291
{id?: string,
  enterpriseId?: string,
  displayName?: string maxLength=35,
  callReasons?: array of string maxLength=64,
  callReasonsPreApproved?: boolean,
  logoUrl?: ['string',
  'null'],
  authorizer?: {name?: string,
  email?: string format="email"},
  references?: BrandedCallingReferences,
  status?: string enum=["requested",
  "changes_requested",
  "rejected",
  "pending_email_verification",
  "in_review",
  "verified",
  "suspended",
  "expired",
  "permanently_rejected"],
  rejectionReasons?: array of {code?: string,
  title?: string,
  detail?: string,
  message?: ['string',
  'null']},
  reviewNote?: ['string',
  'null'],
  reviewRequest?: {id?: string,
  intro?: string,
  points?: array of {id?: string,
  title?: string,
  detail?: string,
  answer?: string enum=["text",
  "link",
  "file",
  "link_or_file"]}},
  emailVerifiedAt?: ['string',
  'null'] format="date-time",
  submittedAt?: ['string',
  'null'] format="date-time",
  verifiedAt?: ['string',
  'null'] format="date-time",
  expiringAt?: ['string',
  'null'] format="date-time",
  numbers?: array of BrandedCallingIdentityNumber,
  createdAt?: ['string',
  'null'] format="date-time",
  updatedAt?: ['string',
  'null'] format="date-time"}
```

## BrandedCallingIdentityNumber

```text
zernio-python/openapi.yaml:6276
{phoneNumberId?: string,
  phoneNumber?: string,
  status?: string enum=["submitted",
  "in_review",
  "verified",
  "unsuccessful",
  "suspended",
  "expired",
  "permanently_rejected"],
  rejectionReason?: {code?: string,
  title?: string,
  detail?: string,
  message?: ['string',
  'null']},
  verifiedAt?: ['string',
  'null'] format="date-time",
  addedAt?: ['string',
  'null'] format="date-time"}
```

## BrandedCallingReference

```text
zernio-python/openapi.yaml:6234
{fullName: string maxLength=255,
  jobTitle?: string maxLength=255,
  organization?: string maxLength=255,
  relationshipToRegistrant?: string maxLength=255,
  phoneNumber: string,
  email: string format="email",
  timezone: string}
```

## BrandedCallingReferences

```text
zernio-python/openapi.yaml:6246
{business: array of BrandedCallingReference minItems=2 maxItems=2,
  financial: BrandedCallingReference}
```

## BulkUploadResult

```text
zernio-python/openapi.yaml:8025
{total?: integer,
  valid?: integer,
  invalid?: integer,
  results?: array of {rowIndex?: integer,
  ok?: boolean,
  createdPostId?: string,
  errors?: array of string},
  warnings?: array of string,
  rateLimitedAccounts?: array of {accountId?: string,
  platform?: string,
  username?: string,
  rateLimitedUntil?: string format="date-time"}}
```

## BusinessAgentAllowlistEntry

```text
zernio-python/openapi.yaml:31214
{id: string,
  consumer_phone_number?: string}
```

## BusinessAgentApiKeyConfig

```text
zernio-python/openapi.yaml:31318
{headers?: BusinessAgentApiKeyParams,
  query_params?: BusinessAgentApiKeyParams,
  body_params?: BusinessAgentApiKeyParams}
```

## BusinessAgentApiKeyParams

```text
zernio-python/openapi.yaml:31325
array of {field_name: string,
  value: string,
  prefix?: string}
```

## BusinessAgentBudget

```text
zernio-python/openapi.yaml:31414
{budget_id?: string,
  unit_type: string enum=["token",
  "ai_turn"],
  time_window: string enum=["one_day",
  "seven_days",
  "fourteen_days",
  "thirty_days"],
  max_budget: integer minimum=1}
```

## BusinessAgentBusinessInformation

```text
zernio-python/openapi.yaml:31220
{payment_method?: string,
  return_policy?: string,
  purchase_info?: string,
  delivery_and_shipping?: string,
  business_description?: string,
  contact_info?: {email?: string,
  hours_of_operation?: string,
  address?: string}}
```

## BusinessAgentConnector

```text
zernio-python/openapi.yaml:31365
{id: string,
  name: string,
  description?: string,
  base_url: string format="uri",
  connector_protocol?: string,
  auth_type: string enum=["OAUTH2_CLIENT_CREDENTIALS",
  "API_KEY",
  "NONE"],
  auth_config?: object,
  user_auth_injection_config?: {location?: string,
  field_name?: string,
  prefix?: string},
  requires_certificate?: boolean,
  mcp_tool_sync?: object,
  mtls_config?: object,
  connection_status?: {status?: string,
  error_message?: string}}
```

## BusinessAgentConnectorInput

```text
zernio-python/openapi.yaml:31343
{name: string,
  description?: string,
  base_url: string format="uri",
  connector_protocol?: string,
  auth_type: string enum=["OAUTH2_CLIENT_CREDENTIALS",
  "API_KEY",
  "NONE"],
  auth_config?: {oauth2_client_credentials?: BusinessAgentOAuthClientCredentials,
  api_key?: BusinessAgentApiKeyConfig},
  user_auth_injection_config?: {location: string,
  field_name: string,
  prefix?: string},
  requires_certificate?: boolean}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · AdValidationResult to AutomationCheck](111-models.md)

Next · [Version 1 models · BusinessAgentConnectorTool to CommentAutomationLog](113-models.md)
