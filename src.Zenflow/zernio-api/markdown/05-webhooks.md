# Version 1 · Webhooks

The Webhooks group contains 10 operations in the version 1 contract bundled with zernio-python. Use the base `https://zernio.com/api` and check the credential required by the operation. A question mark marks an optional field. Named models refer to the schema reference.

**Key insight** Read the path and parameter location together. A value in a query and a field with the same name in a body occupy different parts of the request. The response numbers below identify the declared outcomes.


```mermaid
flowchart TD
    N0_0["Credential if required"] --> N0_1["Path and query"] --> N0_2["Request body if specified"] --> N0_3["Webhooks operation"]
```


```mermaid
flowchart TD
    N0_0["getWebhookSettings"] --> N0_1["Success 200"]
    N1_0["Other responses for getWebhookSettings"] --> N1_1["Check named error and description"]
```

## Reading this group

[Operation and model index](README.md) · [Compare the request versions](../../zernflow/markdown/13-data-flow.md)

## getWebhookSettings

```text
GET /v1/webhooks/settings
Security  bearerAuth
List webhooks
Retrieve all configured webhooks for the authenticated user. Supports up to 50 webhooks per user. A profile-scoped API key, or a team member limited to specific profiles, gets 403.
Source  zernio-python/openapi.yaml:77705
200  application/json {webhooks?: array of Webhook}  Webhooks retrieved successfully
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404  NotFound  The resource does not exist or the caller cannot see it. Some operations send only `error`.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## createWebhookSettings

```text
POST /v1/webhooks/settings
Security  bearerAuth
Create webhook
Create a new webhook configuration. Maximum 50 webhooks per user.
Source  zernio-python/openapi.yaml:77751
body  application/json {name: string minLength=1 maxLength=50, url: string format="uri", secret?: string, events: array of string enum=["post.scheduled", "post.pending_approval", "post.published", "post.failed", "post.partial", "post.cancelled", "post.recycled", "post.platform.published", "post.platform.failed", "post.platform.deleted", "post.tiktok.url_resolved", "post.external.created", "post.external.updated", "post.external.deleted", "blog.article.published", "blog.article.failed", "account.connected", "account.disconnected", "account.permissions_changed", "account.ads.initial_sync_completed", "account.ads.sync_failed", "account.ads.sync_recovered", "account.restricted", "account.recovered", "analytics.synced", "post.tracking_completed", "post.authenticity_changed", "message.received", "conversation.started", "conversation.control_changed", "call.received", "call.ended", "call.failed", "call.permission_request", "call.transcript_segment", "call.recording_ready", "message.sent", "message.edited", "message.deleted", "message.delivered", "message.read", "message.played", "message.held", "message.failed", "reaction.received", "referral.received", "comment.received", "comment.updated", "comment.deleted", "mention.received", "review.new", "review.updated", "review.deleted", "review.restored", "lead.received", "conversion.received", "tracking_site.ready", "tracking_site.status_changed", "ad.status_changed", "ad.created", "ad.updated", "campaign.created", "campaign.updated", "ad_set.created", "ad_set.updated", "ad.review.approved", "ad.review.rejected", "ad.delivery_issue", "campaign.budget.depleted", "ad_account.status_changed", "campaign.status_changed", "ad.video.processed", "ad_rule.triggered", "managed_ads.application.submitted", "managed_ads.application.needs_info", "managed_ads.application.approved", "managed_ads.application.rejected", "managed_ads.account.opened", "managed_ads.account.ready", "managed_ads.account.failed", "managed_ads.account.paused", "managed_ads.account.resumed", "managed_ads.account.unused_warned", "managed_ads.account.settling", "managed_ads.account.closed", "managed_ads.account.budget_downsized", "managed_ads.verification.action_needed", "managed_ads.verification.in_review", "managed_ads.verification.verified", "managed_ads.verification.failed", "managed_ads.balance.low", "managed_ads.ad.review", "automation.check.completed", "automation.action.applied", "automation.action.failed", "automation.action.unknown", "automation.alert.opened", "automation.alert.escalated", "automation.alert.resolved", "whatsapp.template.status_updated", "whatsapp.template.category_updated", "whatsapp.account.name_status_updated", "whatsapp.account.quality_updated", "whatsapp.account.health_updated", "whatsapp.account.status_updated", "whatsapp.account.alert_received", "whatsapp.contact.identity_changed", "whatsapp.automatic_event", "whatsapp.number.activated", "whatsapp.number.declined", "whatsapp.number.action_required", "whatsapp.number.verification_required", "whatsapp.number.suspended", "whatsapp.number.reactivated", "whatsapp.number.released", "whatsapp.number.kyc_submitted", "phone_number.stock_available", "verification.approved", "verification.failed", "api.changelog.published", "sms.registration.action_required", "sms.registration.status_updated", "branded_calling.identity.status_updated", "branded_calling.identity.action_required", "branded_calling.number.status_updated", "rcs.agent.status_updated", "commerce.product.created", "commerce.product.updated", "commerce.product.deleted", "commerce.order.created", "commerce.order.updated", "commerce.order.refunded", "contact.tag_added", "contact.tag_removed", "contact.field_changed", "sequence.enrolled", "sequence.exited", "workflow.run.started", "workflow.run.completed", "workflow.run.failed", "support.run.completed", "support.run.failed", "campaign_submission.received", "campaign_submission.flagged", "campaign_submission.pending_review", "campaign_submission.approved", "campaign_submission.rejected", "creator_campaign.budget_exhausted", "creator_campaign.closed", "campaign_payout.payable", "campaign_payout.settled", "campaign_payout.failed", "campaign_participant.joined", "campaign_participant.suspended", "campaign_participant.removed", "balance.low", "balance.empty", "balance.charged", "balance.auto_recharge.failed", "billing.publishing_blocked", "billing.publishing_unblocked", "campaign_participant.pending", "campaign_participant.approved", "campaign_participant.denied", "campaign_draft.submitted", "campaign_draft.approved", "campaign_draft.revision_requested", "campaign_draft.rejected", "campaign_sample.requested", "campaign_sample.approved", "campaign_sample.shipped", "campaign_sample.declined", "notification.sent"] minItems=1, isActive?: boolean default=true, customHeaders?: object, disabledResourceGroups?: array of string enum=["publishing", "engagement", "messages", "contacts", "analytics", "ads", "telephony", "accounts", "billing", "webhooks", "commerce", "creator_campaigns", "money", "calendar", "files"], profileIds?: array of string maxItems=50, accountIds?: array of string maxItems=50}
200  application/json {success?: boolean, webhook?: Webhook}  Webhook created successfully
400    Validation error or maximum webhooks reached
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    A profile in `profileIds` (`profile_not_found`) or an account in `accountIds` (`account_not_found`) is not in your team
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## updateWebhookSettings

```text
PUT /v1/webhooks/settings
Security  bearerAuth
Update webhook
Update an existing webhook configuration. All fields except `webhookId` are optional; only provided fields will be updated.
Source  zernio-python/openapi.yaml:77904
body  application/json {webhookId?: string, _id?: string, name?: string minLength=1 maxLength=50, url?: string format="uri", secret?: string, events?: array of string enum=["post.scheduled", "post.pending_approval", "post.published", "post.failed", "post.partial", "post.cancelled", "post.recycled", "post.platform.published", "post.platform.failed", "post.platform.deleted", "post.tiktok.url_resolved", "post.external.created", "post.external.updated", "post.external.deleted", "blog.article.published", "blog.article.failed", "account.connected", "account.disconnected", "account.permissions_changed", "account.ads.initial_sync_completed", "account.ads.sync_failed", "account.ads.sync_recovered", "account.restricted", "account.recovered", "analytics.synced", "post.tracking_completed", "post.authenticity_changed", "message.received", "conversation.started", "conversation.control_changed", "call.received", "call.ended", "call.failed", "call.permission_request", "call.transcript_segment", "call.recording_ready", "message.sent", "message.edited", "message.deleted", "message.delivered", "message.read", "message.played", "message.held", "message.failed", "reaction.received", "referral.received", "comment.received", "comment.updated", "comment.deleted", "mention.received", "review.new", "review.updated", "review.deleted", "review.restored", "lead.received", "conversion.received", "tracking_site.ready", "tracking_site.status_changed", "ad.status_changed", "ad.created", "ad.updated", "campaign.created", "campaign.updated", "ad_set.created", "ad_set.updated", "ad.review.approved", "ad.review.rejected", "ad.delivery_issue", "campaign.budget.depleted", "ad_account.status_changed", "campaign.status_changed", "ad.video.processed", "ad_rule.triggered", "managed_ads.application.submitted", "managed_ads.application.needs_info", "managed_ads.application.approved", "managed_ads.application.rejected", "managed_ads.account.opened", "managed_ads.account.ready", "managed_ads.account.failed", "managed_ads.account.paused", "managed_ads.account.resumed", "managed_ads.account.unused_warned", "managed_ads.account.settling", "managed_ads.account.closed", "managed_ads.account.budget_downsized", "managed_ads.verification.action_needed", "managed_ads.verification.in_review", "managed_ads.verification.verified", "managed_ads.verification.failed", "managed_ads.balance.low", "managed_ads.ad.review", "automation.check.completed", "automation.action.applied", "automation.action.failed", "automation.action.unknown", "automation.alert.opened", "automation.alert.escalated", "automation.alert.resolved", "whatsapp.template.status_updated", "whatsapp.template.category_updated", "whatsapp.account.name_status_updated", "whatsapp.account.quality_updated", "whatsapp.account.health_updated", "whatsapp.account.status_updated", "whatsapp.account.alert_received", "whatsapp.contact.identity_changed", "whatsapp.automatic_event", "whatsapp.number.activated", "whatsapp.number.declined", "whatsapp.number.action_required", "whatsapp.number.verification_required", "whatsapp.number.suspended", "whatsapp.number.reactivated", "whatsapp.number.released", "whatsapp.number.kyc_submitted", "phone_number.stock_available", "verification.approved", "verification.failed", "api.changelog.published", "sms.registration.action_required", "sms.registration.status_updated", "branded_calling.identity.status_updated", "branded_calling.identity.action_required", "branded_calling.number.status_updated", "rcs.agent.status_updated", "commerce.product.created", "commerce.product.updated", "commerce.product.deleted", "commerce.order.created", "commerce.order.updated", "commerce.order.refunded", "contact.tag_added", "contact.tag_removed", "contact.field_changed", "sequence.enrolled", "sequence.exited", "workflow.run.started", "workflow.run.completed", "workflow.run.failed", "support.run.completed", "support.run.failed", "campaign_submission.received", "campaign_submission.flagged", "campaign_submission.pending_review", "campaign_submission.approved", "campaign_submission.rejected", "creator_campaign.budget_exhausted", "creator_campaign.closed", "campaign_payout.payable", "campaign_payout.settled", "campaign_payout.failed", "campaign_participant.joined", "campaign_participant.suspended", "campaign_participant.removed", "balance.low", "balance.empty", "balance.charged", "balance.auto_recharge.failed", "billing.publishing_blocked", "billing.publishing_unblocked", "campaign_participant.pending", "campaign_participant.approved", "campaign_participant.denied", "campaign_draft.submitted", "campaign_draft.approved", "campaign_draft.revision_requested", "campaign_draft.rejected", "campaign_sample.requested", "campaign_sample.approved", "campaign_sample.shipped", "campaign_sample.declined", "notification.sent"] minItems=1, isActive?: boolean, customHeaders?: object, disabledResourceGroups?: array of string enum=["publishing", "engagement", "messages", "contacts", "analytics", "ads", "telephony", "accounts", "billing", "webhooks", "commerce", "creator_campaigns", "money", "calendar", "files"], profileIds?: array of string maxItems=50, accountIds?: array of string maxItems=50}
200  application/json {success?: boolean, webhook?: Webhook}  Webhook updated successfully
400    Validation error or missing webhook ID
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Webhook not found, or a profile in `profileIds` (`profile_not_found`) / an account in `accountIds` (`account_not_found`) is not in your team
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## deleteWebhookSettings

```text
DELETE /v1/webhooks/settings
Security  bearerAuth
Delete webhook
Permanently delete a webhook configuration.
Source  zernio-python/openapi.yaml:78064
query webhookId?  string
query id?  string
200  application/json {success?: boolean}  Webhook deleted successfully
400    webhookId missing or not a valid ID, or a query parameter this endpoint does not know (the message lists the accepted ones; nothing is silently ignored)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWebhookLogs

```text
GET /v1/webhooks/logs
Security  bearerAuth
List webhook delivery logs
Retrieve recorded webhook delivery attempts for the authenticated user, most recent first.
Source  zernio-python/openapi.yaml:78108
query limit?  integer default=50 minimum=1 maximum=100
query skip?  integer default=0 minimum=0 maximum=10000
query status?  string enum=["success", "failed"]
query event?  string minLength=1 maxLength=100
query webhookId?  string minLength=1 maxLength=100
query eventId?  string minLength=1 maxLength=200
200  application/json {logs?: array of WebhookLog, pagination?: {total?: integer, limit?: integer, skip?: integer, pages?: integer, hasMore?: boolean}}  Webhook logs retrieved successfully
400    Invalid query parameter
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## redeliverWebhookEvent

```text
POST /v1/webhooks/logs/redeliver
Security  bearerAuth
Redeliver a webhook event
Replay a past delivery: the original payload is re-sent, byte for byte, to the
subscription's current URL. The original event ID is preserved so your endpoint can
dedupe, and the replay is recorded as a fresh attempt, so it shows up in
`GET /v1/webhooks/logs` next to the delivery it replays.
Source  zernio-python/openapi.yaml:78216
body  application/json {webhookId: string minLength=1, eventId: string minLength=1}
200  application/json {success?: boolean, message?: string}  Event re-delivered successfully
400    webhookId or eventId missing or empty, or the subscription has no URL configured
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Webhook subscription not found
422    Original payload not replayable: no delivery matches this event inside the 30-day retention window, the stored payload is truncated or not valid JSON, or the team does not retain content so no payload is stored
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
502    Re-delivery was attempted but your endpoint errored again. The attempt is still
logged; `message` describes the failure.
```

## testWebhook

```text
POST /v1/webhooks/test
Security  bearerAuth
Send test webhook
Send a test webhook to verify your endpoint is configured correctly. The test payload includes event: "webhook.test" to distinguish it from real events.
Source  zernio-python/openapi.yaml:78295
body  application/json {webhookId: string, event?: string enum=["post.scheduled", "post.pending_approval", "post.published", "post.failed", "post.partial", "post.cancelled", "post.recycled", "post.platform.published", "post.platform.failed", "post.platform.deleted", "post.tiktok.url_resolved", "post.external.created", "post.external.updated", "post.external.deleted", "blog.article.published", "blog.article.failed", "account.connected", "account.disconnected", "account.permissions_changed", "account.ads.initial_sync_completed", "account.ads.sync_failed", "account.ads.sync_recovered", "account.rate_limited", "account.restricted", "account.recovered", "account.privacy_request", "calendar.event.created", "calendar.event.updated", "calendar.event.deleted", "email.sent", "email.opened", "email.link_clicked", "email.thread_replied", "email.send_failed", "email.bounced", "email.updated", "email.deleted", "file.created", "file.updated", "file.deleted", "file.picked", "contact.updated", "contact.deleted", "analytics.synced", "post.tracking_completed", "post.authenticity_changed", "message.received", "message.sent", "message.edited", "message.deleted", "message.delivered", "message.read", "message.played", "message.held", "message.failed", "reaction.received", "referral.received", "conversation.started", "conversation.control_changed", "contact.tag_added", "contact.tag_removed", "contact.field_changed", "sequence.enrolled", "sequence.exited", "workflow.run.started", "workflow.run.completed", "workflow.run.failed", "support.run.completed", "support.run.failed", "campaign_submission.received", "campaign_submission.flagged", "campaign_submission.pending_review", "campaign_submission.approved", "campaign_submission.rejected", "creator_campaign.budget_exhausted", "creator_campaign.closed", "campaign_payout.payable", "campaign_payout.settled", "campaign_payout.failed", "campaign_participant.joined", "campaign_participant.pending", "campaign_participant.approved", "campaign_participant.denied", "campaign_participant.suspended", "campaign_participant.removed", "campaign_draft.submitted", "campaign_draft.approved", "campaign_draft.revision_requested", "campaign_draft.rejected", "campaign_sample.requested", "campaign_sample.approved", "campaign_sample.shipped", "campaign_sample.declined", "call.received", "call.ended", "call.failed", "call.permission_request", "call.transcript_segment", "call.recording_ready", "comment.received", "comment.updated", "comment.deleted", "mention.received", "review.new", "review.updated", "review.deleted", "review.restored", "ad.status_changed", "ad.created", "ad.updated", "campaign.created", "campaign.updated", "ad_set.created", "ad_set.updated", "ad.review.approved", "ad.review.rejected", "ad.delivery_issue", "campaign.budget.depleted", "ad_account.status_changed", "campaign.status_changed", "ad.video.processed", "ad_rule.triggered", "automation.check.completed", "automation.action.applied", "automation.action.failed", "automation.action.unknown", "automation.alert.opened", "automation.alert.escalated", "automation.alert.resolved", "lead.received", "conversion.received", "tracking_site.ready", "tracking_site.status_changed", "managed_ads.application.submitted", "managed_ads.application.needs_info", "managed_ads.application.approved", "managed_ads.application.rejected", "managed_ads.account.opened", "managed_ads.account.ready", "managed_ads.account.failed", "managed_ads.account.paused", "managed_ads.account.resumed", "managed_ads.account.unused_warned", "managed_ads.account.settling", "managed_ads.account.closed", "managed_ads.account.budget_downsized", "managed_ads.verification.action_needed", "managed_ads.verification.in_review", "managed_ads.verification.verified", "managed_ads.verification.failed", "managed_ads.balance.low", "managed_ads.ad.review", "whatsapp.template.status_updated", "whatsapp.template.category_updated", "whatsapp.account.name_status_updated", "whatsapp.account.quality_updated", "whatsapp.account.health_updated", "whatsapp.account.status_updated", "whatsapp.account.alert_received", "whatsapp.contact.identity_changed", "whatsapp.number.activated", "whatsapp.number.declined", "whatsapp.number.action_required", "whatsapp.automatic_event", "whatsapp.number.verification_required", "whatsapp.number.suspended", "whatsapp.number.reactivated", "whatsapp.number.released", "whatsapp.number.kyc_submitted", "phone_number.stock_available", "sms.registration.action_required", "sms.registration.status_updated", "branded_calling.identity.status_updated", "branded_calling.identity.action_required", "branded_calling.number.status_updated", "rcs.agent.status_updated", "verification.approved", "verification.failed", "commerce.product.created", "commerce.product.updated", "commerce.product.deleted", "commerce.order.created", "commerce.order.updated", "commerce.order.refunded", "balance.low", "balance.empty", "balance.charged", "balance.auto_recharge.failed", "billing.publishing_blocked", "billing.publishing_unblocked", "notification.sent", "api.changelog.published"]}
200  application/json {success?: boolean, message?: string}  Test webhook sent successfully
400    Webhook ID missing, or `event` is not one of the listed events (omit `event` to send `webhook.test`)
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403  ResourceGroupForbidden  The API key, OAuth grant or team member may not perform this operation. Seven cases:
404    Webhook not found
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
500    Test webhook failed to deliver. `message` says why, after `Test webhook failed: `: the status your endpoint returned, a timeout, an HTML page answering instead of your handler, or `The test could not be sent because of an error on our side` when the failure was on Zernio's side.
```

## getWebhookLogFacets

```text
GET /v1/webhooks/logs/facets
Security  bearerAuth
Count webhook deliveries by status and event
Counts the recorded webhook deliveries of the last `days` days per delivery status and per event type, plus the average and 95th-percentile response time of your endpoints. Pass `webhookId` to count one subscription's deliveries.
Source  zernio-python/openapi.yaml:78578
query webhookId?  string minLength=1 maxLength=100
query days?  integer default=7 minimum=1 maximum=90
200  application/json {facets: {status: object, event: object, latencyAvgMs: integer, latencyP95Ms: integer}}  Delivery counts for the window
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot manage webhooks (a profile-scoped or handed-over API key, or a team member who is not the owner or full-access), or a restricted key without the `webhooks` resource group.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWebhookLogHistogram

```text
GET /v1/webhooks/logs/histogram
Security  bearerAuth
Count webhook deliveries over time
Recorded webhook deliveries of the last `days` days in time buckets of `bucketSeconds`, oldest first, with how many failed. Buckets with no deliveries are included with zero counts.
Source  zernio-python/openapi.yaml:78654
query status?  string enum=["success", "failed"]
query event?  string minLength=1 maxLength=100
query webhookId?  string minLength=1 maxLength=100
query days?  integer default=7 minimum=1 maximum=90
query bucketSeconds?  integer default=3600 minimum=60 maximum=86400
200  application/json {buckets: array of LogHistogramBucket}  Delivery counts per bucket
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot manage webhooks (a profile-scoped or handed-over API key, or a team member who is not the owner or full-access), or a restricted key without the `webhooks` resource group.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## getWebhookDeliveryStats

```text
GET /v1/webhooks/logs/stats
Security  bearerAuth
Get delivery stats per webhook
For each webhook subscription with deliveries in the last `days` days: how many deliveries were attempted, how many failed, and when the last one was. Use it to spot a subscription whose endpoint keeps failing.
Source  zernio-python/openapi.yaml:78729
query days?  integer default=7 minimum=1 maximum=90
200  application/json {stats: object}  Delivery stats keyed by webhook ID. A webhook with no deliveries in the window is absent.
400  BadRequest  Invalid request
401  Unauthorized  Missing or invalid API key. `code` is `missing_credentials` when no Authorization header was sent and `invalid_credentials` when the key is unknown, revoked or expired.
402  AccountBillingRequired  A billing gate that runs before the operation, for API keys and OAuth tokens. `code` says which:
403    The caller cannot manage webhooks (a profile-scoped or handed-over API key, or a team member who is not the owner or full-access), or a restricted key without the `webhooks` resource group.
429  ApiKeyRateLimited  Every request authenticated with an API key or OAuth token counts against its per-minute limit (shared by the team, or by the workspace for a workspace key). Over it, the request is refused before anything runs and can be sent again unchanged.
```

## Follow incoming deliveries

The management endpoints above configure subscriptions. Use the [incoming event reference](126-events.md) to find the corresponding payload and the ZernFlow dispatch rules.

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Previous · [Version 1 · Messages](04-messages.md)

Next · [Version 1 · API Keys](06-api-keys.md)
