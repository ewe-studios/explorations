# zernio-api · Read the contract before choosing a route

This repository teaches callers how to use the Zernio application programming interface (API). Its rules describe client requests. The hosted service implementation is outside this collection.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

## Reading order

- [Read the contract before choosing a route](00-overview.md)

See the incoming events chapter for callbacks. Each operation lists its effective security schemes. The root default is bearerAuth. An explicit empty security list removes that default.

## Version 1 operations by resource

- [Version 1 · Accounts](01-accounts.md)
- [Version 1 · Comments](02-comments.md)
- [Version 1 · Connect](03-connect.md)
- [Version 1 · Messages](04-messages.md)
- [Version 1 · Webhooks](05-webhooks.md)
- [Version 1 · API Keys](06-api-keys.md)
- [Version 1 · Account Groups](07-account-groups.md)
- [Version 1 · Account Settings](08-account-settings.md)
- [Version 1 · Ad Accounts](09-ad-accounts.md)
- [Version 1 · Ad Audiences](10-ad-audiences.md)
- [Version 1 · Ad Campaign Results](11-ad-campaign-results.md)
- [Version 1 · Ad Campaigns](12-ad-campaigns.md)
- [Version 1 · Ad Changes](13-ad-changes.md)
- [Version 1 · Ad Creatives](14-ad-creatives.md)
- [Version 1 · Ad Insights](15-ad-insights.md)
- [Version 1 · Ad Library](16-ad-library.md)
- [Version 1 · Ad Rules](17-ad-rules.md)
- [Version 1 · Ad Targeting](18-ad-targeting.md)
- [Version 1 · Analytics](19-analytics.md)
- [Version 1 · Automations](20-automations.md)
- [Version 1 · Blogs](21-blogs.md)
- [Version 1 · Branded Calling](22-branded-calling.md)
- [Version 1 · Broadcasts](23-broadcasts.md)
- [Version 1 · Business Agent](24-business-agent.md)
- [Version 1 · CRM](25-crm.md)
- [Version 1 · Calendar](26-calendar.md)
- [Version 1 · Calls](27-calls.md)
- [Version 1 · Changelog](28-changelog.md)
- [Version 1 · Comment Automations](29-comment-automations.md)
- [Version 1 · Commerce](30-commerce.md)
- [Version 1 · Connected Apps](31-connected-apps.md)
- [Version 1 · Contacts](32-contacts.md)
- [Version 1 · Content Retention](33-content-retention.md)
- [Version 1 · Conversion Audit](34-conversion-audit.md)
- [Version 1 · Conversions](35-conversions.md)
- [Version 1 · Creator Campaigns](36-creator-campaigns.md)
- [Version 1 · Creator Portal](37-creator-portal.md)
- [Version 1 · Custom Fields](38-custom-fields.md)
- [Version 1 · Discord](39-discord.md)
- [Version 1 · Email](40-email.md)
- [Version 1 · Feedback](41-feedback.md)
- [Version 1 · Files](42-files.md)
- [Version 1 · GMB Attributes](43-gmb-attributes.md)
- [Version 1 · GMB Food Menus](44-gmb-food-menus.md)
- [Version 1 · GMB Location Details](45-gmb-location-details.md)
- [Version 1 · GMB Media](46-gmb-media.md)
- [Version 1 · GMB Place Actions](47-gmb-place-actions.md)
- [Version 1 · GMB Reviews](48-gmb-reviews.md)
- [Version 1 · GMB Services](49-gmb-services.md)
- [Version 1 · GMB Verifications](50-gmb-verifications.md)
- [Version 1 · Inbox Analytics](51-inbox-analytics.md)
- [Version 1 · Instagram](52-instagram.md)
- [Version 1 · Invites](53-invites.md)
- [Version 1 · Lead Gen](54-lead-gen.md)
- [Version 1 · Ledger](55-ledger.md)
- [Version 1 · LinkedIn Mentions](56-linkedin-mentions.md)
- [Version 1 · Logs](57-logs.md)
- [Version 1 · Media](58-media.md)
- [Version 1 · Mentions](59-mentions.md)
- [Version 1 · Messaging Ads](60-messaging-ads.md)
- [Version 1 · Metrics](61-metrics.md)
- [Version 1 · OAuth Server](62-oauth-server.md)
- [Version 1 · Phone Numbers](63-phone-numbers.md)
- [Version 1 · Posts](64-posts.md)
- [Version 1 · Product Catalogs](65-product-catalogs.md)
- [Version 1 · Products](66-products.md)
- [Version 1 · Profiles](67-profiles.md)
- [Version 1 · Queue](68-queue.md)
- [Version 1 · RCS](69-rcs.md)
- [Version 1 · Reach and Frequency](70-reach-and-frequency.md)
- [Version 1 · Reddit Search](71-reddit-search.md)
- [Version 1 · Reviews](72-reviews.md)
- [Version 1 · SMS](73-sms.md)
- [Version 1 · Sequences](74-sequences.md)
- [Version 1 · Slack](75-slack.md)
- [Version 1 · Support Assistant](76-support-assistant.md)
- [Version 1 · Tracking Tags](77-tracking-tags.md)
- [Version 1 · Tracking links](78-tracking-links.md)
- [Version 1 · Treasury](79-treasury.md)
- [Version 1 · Twitter Engagement](80-twitter-engagement.md)
- [Version 1 · Usage](81-usage.md)
- [Version 1 · Users](82-users.md)
- [Version 1 · Validate](83-validate.md)
- [Version 1 · Verify](84-verify.md)
- [Version 1 · Voice](85-voice.md)
- [Version 1 · WhatsApp](86-whatsapp.md)
- [Version 1 · WhatsApp Calling](87-whatsapp-calling.md)
- [Version 1 · WhatsApp Flows](88-whatsapp-flows.md)
- [Version 1 · WhatsApp Phone Numbers](89-whatsapp-phone-numbers.md)
- [Version 1 · WhatsApp Sandbox](90-whatsapp-sandbox.md)
- [Version 1 · WhatsApp Templates](91-whatsapp-templates.md)
- [Version 1 · Workflows](92-workflows.md)
- [Version 1 · Workspaces](93-workspaces.md)
- [Version 1 · iMessage](94-imessage.md)

## Version 1 model definitions

- [Version 1 models · AccountCursorPagination to AdTreeResponse](110-models.md)
- [Version 1 models · AdValidationResult to AutomationCheck](111-models.md)
- [Version 1 models · AutomationConditionResult to BusinessAgentConnectorInput](112-models.md)
- [Version 1 models · BusinessAgentConnectorTool to CommentAutomationLog](113-models.md)
- [Version 1 models · CommentAutomationQuickReply to ConversionAuditMonitor](114-models.md)
- [Version 1 models · ConversionAuditMonitorAnswer to DmButton](115-models.md)
- [Version 1 models · EmailAddress to ForwardingRuleExcludedUserFields](116-models.md)
- [Version 1 models · ForwardingRuleValueCondition to GoogleSitelink](117-models.md)
- [Version 1 models · GoogleStructuredSnippet to ManagedAdReview](118-models.md)
- [Version 1 models · ManagedAdReviewState to PayoutBatch](119-models.md)
- [Version 1 models · PayoutBatchItem to RcsAgentProfile](120-models.md)
- [Version 1 models · RcsBrand to TikTokSmartPlusReviewStatus](121-models.md)
- [Version 1 models · TrackingLink to WebhookPayloadAccountPrivacyRequest](122-models.md)
- [Version 1 models · WebhookPayloadAccountRateLimited to WebhookPayloadEmailBounced](123-models.md)
- [Version 1 models · WebhookPayloadEmailDeleted to WhatsAppConversationalAutomation](124-models.md)
- [Version 1 models · WhatsAppFooterComponent to YouTubeVideoRetentionResponse](125-models.md)

## Incoming deliveries

- [Incoming events and their payloads](126-events.md)

## Source snapshot

`ecd706bf86b09504d7326ead36189fddbfd7e4b9` · Markdown · MIT License

The source contains 27 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-api`.


```text
rules                              24
Root files                          3
```

## Verification

Review the cited excerpts against this revision. The exploration describes static behavior. No live service calls were made.
