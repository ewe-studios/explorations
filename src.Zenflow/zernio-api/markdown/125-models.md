# Version 1 models · WhatsAppFooterComponent to YouTubeVideoRetentionResponse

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

## WhatsAppFooterComponent

```text
zernio-python/openapi.yaml:9028
{type: string enum=["footer"],
  text?: string,
  code_expiration_minutes?: integer minimum=1}
```

## WhatsAppHeaderComponent

```text
zernio-python/openapi.yaml:8957
{type: string enum=["header"],
  format: string enum=["text",
  "image",
  "video",
  "gif",
  "document",
  "location"],
  text?: string,
  example?: {header_text?: array of string,
  header_text_named_params?: array of WhatsAppNamedParamExample,
  header_handle?: array of string format="uri" minItems=1 maxItems=1}}
```

## WhatsAppLimitedTimeOfferComponent

```text
zernio-python/openapi.yaml:9087
{type: string enum=["limited_time_offer"],
  limited_time_offer: {text: string minLength=1 maxLength=16,
  has_expiration?: boolean}}
```

## WhatsAppMessagePricing

```text
zernio-python/openapi.yaml:14846
{billable: ['boolean',
  'null'],
  pricingModel: ['string',
  'null'],
  category: ['string',
  'null'],
  type: ['string',
  'null']}
```

## WhatsAppNamedParamExample

```text
zernio-python/openapi.yaml:9017
{param_name: string,
  example: string}
```

## WhatsAppSandboxSession

```text
zernio-python/openapi.yaml:9106
{id: string,
  phoneE164: string,
  status: string enum=["pending",
  "active"],
  expiresAt: string format="date-time",
  activatedAt?: ['string',
  'null'] format="date-time",
  createdAt?: ['string',
  'null'] format="date-time"}
```

## WhatsAppTemplateButton

```text
zernio-python/openapi.yaml:8901
{type: string enum=["quick_reply",
  "url",
  "phone_number",
  "otp",
  "copy_code",
  "flow",
  "mpm",
  "catalog"],
  text?: string,
  url?: string format="uri",
  example?: any,
  phone_number?: string,
  otp_type?: string enum=["copy_code",
  "one_tap",
  "zero_tap"],
  autofill_text?: string,
  package_name?: string,
  signature_hash?: string,
  flow_id?: string,
  flow_name?: string,
  flow_json?: string,
  flow_action?: string,
  navigate_screen?: string}
```

## WhatsAppTemplateComponent

```text
zernio-python/openapi.yaml:8940
oneOf(WhatsAppHeaderComponent,
  WhatsAppBodyComponent,
  WhatsAppFooterComponent,
  WhatsAppButtonsComponent,
  WhatsAppCarouselComponent,
  WhatsAppLimitedTimeOfferComponent)
```

## WhatsAppTemplateLookupError

```text
zernio-python/openapi.yaml:6752
{error: string,
  type: string enum=["platform_error"],
  code: string enum=["platform_api_error"],
  platform: string enum=["whatsapp"],
  platformError?: {code?: integer,
  message?: string,
  error_data?: {details?: string}},
  details: {phase: string enum=["template_lookup"],
  endpoint: string,
  upstreamStatus?: integer,
  providerHeaders?: {retry-after?: string,
  x-app-usage?: string,
  x-business-use-case-usage?: string}}}
```

## WorkflowEdge

```text
zernio-python/openapi.yaml:7961
{id: string,
  source: string,
  target: string,
  sourceHandle?: ['string',
  'null']}
```

## WorkflowExecutionEvent

```text
zernio-python/openapi.yaml:7986
{action?: string enum=["execution_started",
  "execution_completed",
  "execution_exited",
  "execution_paused",
  "execution_resumed",
  "node_started",
  "node_completed",
  "node_failed",
  "node_skipped"],
  status?: ['string',
  'null'] enum=["success",
  "failed",
  "pending"],
  nodeId?: ['string',
  'null'],
  nodeType?: ['string',
  'null'],
  sourceHandle?: ['string',
  'null'],
  durationMs?: ['integer',
  'null'],
  errorMessage?: ['string',
  'null'],
  platform?: string,
  meta?: ['object',
  'null'],
  at?: string format="date-time"}
```

## WorkflowNode

```text
zernio-python/openapi.yaml:7735
{id: string,
  type: string enum=["trigger",
  "send_message",
  "reply_to_comment",
  "wait_for_reply",
  "condition",
  "set_variable",
  "delay",
  "webhook",
  "hubspot_upsert_contact",
  "salesforce_upsert_contact",
  "gohighlevel_upsert_contact",
  "crm_upsert_deal",
  "crm_add_note",
  "crm_create_task",
  "ai",
  "agent",
  "handoff",
  "start_call",
  "a_b_split",
  "set_field",
  "enroll_sequence",
  "add_tag",
  "remove_tag",
  "end"],
  config?: object,
  position?: {x?: number,
  y?: number},
  label?: string minLength=1 maxLength=80}
```

## Workspace

```text
zernio-python/openapi.yaml:22119
{id?: string,
  name?: string,
  personal?: boolean,
  role?: string enum=["owner",
  "admin",
  "billing_admin",
  "member",
  "viewer",
  "approver"],
  createdAt?: string format="date-time",
  deletionScheduledAt?: ['string',
  'null'] format="date-time"}
```

## WorkspaceWithBilling

```text
zernio-python/openapi.yaml:22136
allOf(Workspace,
  {billing?: {setUp?: boolean,
  setupUrl?: ['string',
  'null']}})
```

## XApiOperation

```text
zernio-python/openapi.yaml:22691
{operation?: string,
  eventType?: string,
  displayName?: string,
  pricePerCallUsd?: number,
  pricePerCallCents?: number,
  tier?: string,
  triggeredBy?: array of {method?: string,
  metering?: string enum=["always",
  "analytics_optin",
  "inbox_optin",
  "absorbed"]}}
```

## XApiPricing

```text
zernio-python/openapi.yaml:22654
{currency?: string,
  markup?: string,
  source?: string format="uri",
  lastVerified?: string format="date",
  tiers?: array of {tier?: string,
  pricePerCallUsd?: number,
  operationCount?: integer},
  operations?: array of XApiOperation}
```

## XArticle

```text
zernio-python/openapi.yaml:17845
{title: string minLength=1,
  content_state: XArticleContentState,
  mode?: string enum=["publish",
  "draft"] default="publish",
  cover?: {url: string format="uri",
  altText?: string maxLength=1000}}
```

## XArticleBlock

```text
zernio-python/openapi.yaml:17687
{type: string enum=["unstyled",
  "header-one",
  "header-two",
  "header-three",
  "unordered-list-item",
  "ordered-list-item",
  "blockquote",
  "atomic"],
  text: string,
  key?: string minLength=1,
  data?: {cashtags?: array of XArticleTextRange,
  hashtags?: array of XArticleTextRange,
  mentions?: array of XArticleTextRange,
  urls?: array of XArticleTextRange},
  inline_style_ranges?: array of XArticleInlineStyleRange,
  entity_ranges?: array of XArticleEntityRange}
```

## XArticleContentState

```text
zernio-python/openapi.yaml:17828
{blocks: array of XArticleBlock minItems=1,
  entities: array of XArticleEntity}
```

## XArticleEntity

```text
zernio-python/openapi.yaml:17712
oneOf({key: string minLength=1,
  value: {type: string,
  mutability: string enum=["immutable",
  "mutable",
  "segmented"],
  data: {post_id: string minLength=1}}},
  {key: string minLength=1,
  value: {type: string,
  mutability: string enum=["immutable",
  "mutable",
  "segmented"],
  data: {url: string format="uri"}}},
  {key: string minLength=1,
  value: {type: string,
  mutability: string enum=["immutable",
  "mutable",
  "segmented"],
  data: {url: string format="uri",
  caption?: string,
  altText?: string maxLength=1000}}},
  {key: string minLength=1,
  value: {type: string,
  mutability: string enum=["immutable",
  "mutable",
  "segmented"],
  data: {entity_key: string minLength=1}}},
  {key: string minLength=1,
  value: {type: string,
  mutability: string enum=["immutable",
  "mutable",
  "segmented"],
  data: {markdown: string}}},
  {key: string minLength=1,
  value: {type: string enum=["divider",
  "latex"],
  mutability: string enum=["immutable",
  "mutable",
  "segmented"],
  data: object}})
```

## XArticleEntityRange

```text
zernio-python/openapi.yaml:17674
{key: integer minimum=0,
  offset: integer minimum=0,
  length: integer minimum=0}
```

## XArticleInlineStyleRange

```text
zernio-python/openapi.yaml:17664
{offset: integer minimum=0,
  length: integer minimum=0,
  style: string enum=["bold",
  "italic",
  "strikethrough"]}
```

## XArticleTextRange

```text
zernio-python/openapi.yaml:17649
{from_index: integer minimum=0,
  to_index: integer minimum=0,
  text: string}
```

## YouTubeDailyViewsResponse

```text
zernio-python/openapi.yaml:9228
{success?: boolean,
  videoId?: string,
  durationSeconds?: ['integer',
  'null'],
  dateRange?: {startDate?: string format="date",
  endDate?: string format="date"},
  provisionalSince?: string format="date",
  totalViews?: integer,
  stale?: boolean,
  dailyViews?: array of {date?: string format="date",
  views?: integer,
  estimatedMinutesWatched?: number,
  averageViewDuration?: number,
  averageViewPercentage?: number,
  subscribersGained?: integer,
  subscribersLost?: integer,
  likes?: integer,
  comments?: integer,
  shares?: integer},
  lastSyncedAt?: ['string',
  'null'] format="date-time",
  scopeStatus?: {hasAnalyticsScope?: boolean}}
```

## YouTubeDemographicsResponse

```text
zernio-python/openapi.yaml:9636
{success?: boolean,
  accountId?: string,
  platform?: string,
  videoId?: string,
  title?: ['string',
  'null'],
  publishedAt?: ['string',
  'null'] format="date-time",
  demographics?: object,
  dateRange?: {startDate?: string,
  endDate?: string},
  provisionalSince?: string format="date",
  note?: string}
```

## YouTubePlatformData

```text
zernio-python/openapi.yaml:19501
{title?: string maxLength=100,
  visibility?: string enum=["public",
  "private",
  "unlisted"] default="public",
  madeForKids?: boolean default=false,
  firstComment?: string maxLength=10000,
  containsSyntheticMedia?: boolean default=false,
  notifySubscribers?: boolean default=true,
  categoryId?: string default="22",
  playlistId?: string,
  playlistWarning?: string,
  defaultLanguage?: string,
  defaultAudioLanguage?: string}
```

## YouTubeScopeMissingResponse

```text
zernio-python/openapi.yaml:9366
{success?: boolean,
  error?: string,
  code?: string,
  scopeStatus?: {hasAnalyticsScope?: boolean,
  requiresReauthorization?: boolean,
  reauthorizeUrl?: string format="uri"}}
```

## YouTubeVideoRetentionResponse

```text
zernio-python/openapi.yaml:9296
{success?: boolean,
  accountId?: string,
  videoId?: string,
  title?: ['string',
  'null'],
  publishedAt?: ['string',
  'null'] format="date-time",
  durationSeconds?: ['integer',
  'null'],
  dateRange?: {startDate?: string format="date",
  endDate?: string format="date"},
  provisionalSince?: string format="date",
  segmentMetricsAvailable?: boolean,
  retentionCurve?: array of {elapsedVideoTimeRatio?: number,
  audienceWatchRatio?: number,
  relativeRetentionPerformance?: number,
  startedWatching?: integer,
  stoppedWatching?: integer,
  totalSegmentImpressions?: integer},
  note?: string,
  scopeStatus?: {hasAnalyticsScope?: boolean}}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 models · WebhookPayloadEmailDeleted to WhatsAppConversationalAutomation](124-models.md)
