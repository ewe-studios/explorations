---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernio-api
repository: git@github.com:zernio-dev/zernio-api.git
explored_at: 2026-12-26T15:56:32+00:00
revision: ecd706bf86b09504d7326ead36189fddbfd7e4b9
language: Markdown
---

# zernio-api · Read the contract before choosing a route

This repository teaches callers how to use the Zernio application programming interface (API). Its rules describe client requests. The hosted service implementation is outside this collection.

```mermaid
flowchart TD
    N0_0["Inbox rules"] --> N0_1["Choose conversation"] --> N0_2["Prepare version 2 request"] --> N0_3["Hosted service"]
```

## Trace the boundary

For the price reply, use R8 from Zernio. The version 2 guide puts conversationId in the body and requires an Idempotency-Key. That key identifies one intended write across retries. A platform thread identifier and the local L9 refer to different records. Neither can replace R8.

`zernio-api/rules/inbox.md:9`

```md
| GET    | `/v2/conversations` | List conversations across all accounts (cursor) |
| GET    | `/v2/conversations/{conversationId}` | Conversation details |
| PATCH  | `/v2/conversations/{conversationId}` | Archive / reopen (`{"status": "archived"}` or `"active"`) |
| GET    | `/v2/conversations/{conversationId}/messages` | List messages (cursor, `sort=sent-asc` or `sent-desc`) |
| POST   | `/v2/messages` | Send a message in a conversation, or start one (`Idempotency-Key` required) |
| PATCH  | `/v2/conversations/{conversationId}/messages/{messageId}` | Edit a message you sent (Telegram, iMessage) |
```


`zernio-api/rules/inbox.md:20`

```md
The conversation `id` is Zernio's id and is enough on its own: v2 calls do not take `accountId` next to it. `platformConversationId` is the thread id on the platform.
```


```mermaid
flowchart TD
    N0_0["Version 1"] --> N0_1["R8 in path and A7 in body"]
    N1_0["Version 2"] --> N1_1["R8 in body and key in header"]
```

## What to check

**Key insight** The ZernFlow send uses version 1. Changing only the hostname would leave the identifier in the wrong place. Compare method, path, body, credentials and response before moving an integration. The reference chapters use the Python checkout for version 1 and the command definitions for version 2.

`zernio-api/rules/inbox.md:59`

```md
# Reply in a conversation: plain text + quick replies (Meta)
curl -X POST https://api.zernio.com/v2/messages \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "Content-Type: application/json" \
  -d '{
    "conversationId": "CONVERSATION_ID",
    "message": "Pick an option",
    "quickReplies": [
      { "title": "Pricing", "payload": "PRICING" },
      { "title": "Support", "payload": "SUPPORT" }
    ]
  }'
```


## Reading order

- [Read the contract before choosing a route](markdown/00-overview.md)

## Version 1 operations by resource

- [Version 1 · Accounts](markdown/01-accounts.md)
- [Version 1 · Comments](markdown/02-comments.md)
- [Version 1 · Connect](markdown/03-connect.md)
- [Version 1 · Messages](markdown/04-messages.md)
- [Version 1 · Webhooks](markdown/05-webhooks.md)
- [Version 1 · API Keys](markdown/06-api-keys.md)
- [Version 1 · Account Groups](markdown/07-account-groups.md)
- [Version 1 · Account Settings](markdown/08-account-settings.md)
- [Version 1 · Ad Accounts](markdown/09-ad-accounts.md)
- [Version 1 · Ad Audiences](markdown/10-ad-audiences.md)
- [Version 1 · Ad Campaign Results](markdown/11-ad-campaign-results.md)
- [Version 1 · Ad Campaigns](markdown/12-ad-campaigns.md)
- [Version 1 · Ad Changes](markdown/13-ad-changes.md)
- [Version 1 · Ad Creatives](markdown/14-ad-creatives.md)
- [Version 1 · Ad Insights](markdown/15-ad-insights.md)
- [Version 1 · Ad Library](markdown/16-ad-library.md)
- [Version 1 · Ad Rules](markdown/17-ad-rules.md)
- [Version 1 · Ad Targeting](markdown/18-ad-targeting.md)
- [Version 1 · Analytics](markdown/19-analytics.md)
- [Version 1 · Automations](markdown/20-automations.md)
- [Version 1 · Blogs](markdown/21-blogs.md)
- [Version 1 · Branded Calling](markdown/22-branded-calling.md)
- [Version 1 · Broadcasts](markdown/23-broadcasts.md)
- [Version 1 · Business Agent](markdown/24-business-agent.md)
- [Version 1 · CRM](markdown/25-crm.md)
- [Version 1 · Calendar](markdown/26-calendar.md)
- [Version 1 · Calls](markdown/27-calls.md)
- [Version 1 · Changelog](markdown/28-changelog.md)
- [Version 1 · Comment Automations](markdown/29-comment-automations.md)
- [Version 1 · Commerce](markdown/30-commerce.md)
- [Version 1 · Connected Apps](markdown/31-connected-apps.md)
- [Version 1 · Contacts](markdown/32-contacts.md)
- [Version 1 · Content Retention](markdown/33-content-retention.md)
- [Version 1 · Conversion Audit](markdown/34-conversion-audit.md)
- [Version 1 · Conversions](markdown/35-conversions.md)
- [Version 1 · Creator Campaigns](markdown/36-creator-campaigns.md)
- [Version 1 · Creator Portal](markdown/37-creator-portal.md)
- [Version 1 · Custom Fields](markdown/38-custom-fields.md)
- [Version 1 · Discord](markdown/39-discord.md)
- [Version 1 · Email](markdown/40-email.md)
- [Version 1 · Feedback](markdown/41-feedback.md)
- [Version 1 · Files](markdown/42-files.md)
- [Version 1 · GMB Attributes](markdown/43-gmb-attributes.md)
- [Version 1 · GMB Food Menus](markdown/44-gmb-food-menus.md)
- [Version 1 · GMB Location Details](markdown/45-gmb-location-details.md)
- [Version 1 · GMB Media](markdown/46-gmb-media.md)
- [Version 1 · GMB Place Actions](markdown/47-gmb-place-actions.md)
- [Version 1 · GMB Reviews](markdown/48-gmb-reviews.md)
- [Version 1 · GMB Services](markdown/49-gmb-services.md)
- [Version 1 · GMB Verifications](markdown/50-gmb-verifications.md)
- [Version 1 · Inbox Analytics](markdown/51-inbox-analytics.md)
- [Version 1 · Instagram](markdown/52-instagram.md)
- [Version 1 · Invites](markdown/53-invites.md)
- [Version 1 · Lead Gen](markdown/54-lead-gen.md)
- [Version 1 · Ledger](markdown/55-ledger.md)
- [Version 1 · LinkedIn Mentions](markdown/56-linkedin-mentions.md)
- [Version 1 · Logs](markdown/57-logs.md)
- [Version 1 · Media](markdown/58-media.md)
- [Version 1 · Mentions](markdown/59-mentions.md)
- [Version 1 · Messaging Ads](markdown/60-messaging-ads.md)
- [Version 1 · Metrics](markdown/61-metrics.md)
- [Version 1 · OAuth Server](markdown/62-oauth-server.md)
- [Version 1 · Phone Numbers](markdown/63-phone-numbers.md)
- [Version 1 · Posts](markdown/64-posts.md)
- [Version 1 · Product Catalogs](markdown/65-product-catalogs.md)
- [Version 1 · Products](markdown/66-products.md)
- [Version 1 · Profiles](markdown/67-profiles.md)
- [Version 1 · Queue](markdown/68-queue.md)
- [Version 1 · RCS](markdown/69-rcs.md)
- [Version 1 · Reach and Frequency](markdown/70-reach-and-frequency.md)
- [Version 1 · Reddit Search](markdown/71-reddit-search.md)
- [Version 1 · Reviews](markdown/72-reviews.md)
- [Version 1 · SMS](markdown/73-sms.md)
- [Version 1 · Sequences](markdown/74-sequences.md)
- [Version 1 · Slack](markdown/75-slack.md)
- [Version 1 · Support Assistant](markdown/76-support-assistant.md)
- [Version 1 · Tracking Tags](markdown/77-tracking-tags.md)
- [Version 1 · Tracking links](markdown/78-tracking-links.md)
- [Version 1 · Treasury](markdown/79-treasury.md)
- [Version 1 · Twitter Engagement](markdown/80-twitter-engagement.md)
- [Version 1 · Usage](markdown/81-usage.md)
- [Version 1 · Users](markdown/82-users.md)
- [Version 1 · Validate](markdown/83-validate.md)
- [Version 1 · Verify](markdown/84-verify.md)
- [Version 1 · Voice](markdown/85-voice.md)
- [Version 1 · WhatsApp](markdown/86-whatsapp.md)
- [Version 1 · WhatsApp Calling](markdown/87-whatsapp-calling.md)
- [Version 1 · WhatsApp Flows](markdown/88-whatsapp-flows.md)
- [Version 1 · WhatsApp Phone Numbers](markdown/89-whatsapp-phone-numbers.md)
- [Version 1 · WhatsApp Sandbox](markdown/90-whatsapp-sandbox.md)
- [Version 1 · WhatsApp Templates](markdown/91-whatsapp-templates.md)
- [Version 1 · Workflows](markdown/92-workflows.md)
- [Version 1 · Workspaces](markdown/93-workspaces.md)
- [Version 1 · iMessage](markdown/94-imessage.md)

## Version 1 model definitions

- [Version 1 models · AccountCursorPagination to AdTreeResponse](markdown/110-models.md)
- [Version 1 models · AdValidationResult to AutomationCheck](markdown/111-models.md)
- [Version 1 models · AutomationConditionResult to BusinessAgentConnectorInput](markdown/112-models.md)
- [Version 1 models · BusinessAgentConnectorTool to CommentAutomationLog](markdown/113-models.md)
- [Version 1 models · CommentAutomationQuickReply to ConversionAuditMonitor](markdown/114-models.md)
- [Version 1 models · ConversionAuditMonitorAnswer to DmButton](markdown/115-models.md)
- [Version 1 models · EmailAddress to ForwardingRuleExcludedUserFields](markdown/116-models.md)
- [Version 1 models · ForwardingRuleValueCondition to GoogleSitelink](markdown/117-models.md)
- [Version 1 models · GoogleStructuredSnippet to ManagedAdReview](markdown/118-models.md)
- [Version 1 models · ManagedAdReviewState to PayoutBatch](markdown/119-models.md)
- [Version 1 models · PayoutBatchItem to RcsAgentProfile](markdown/120-models.md)
- [Version 1 models · RcsBrand to TikTokSmartPlusReviewStatus](markdown/121-models.md)
- [Version 1 models · TrackingLink to WebhookPayloadAccountPrivacyRequest](markdown/122-models.md)
- [Version 1 models · WebhookPayloadAccountRateLimited to WebhookPayloadEmailBounced](markdown/123-models.md)
- [Version 1 models · WebhookPayloadEmailDeleted to WhatsAppConversationalAutomation](markdown/124-models.md)
- [Version 1 models · WhatsAppFooterComponent to YouTubeVideoRetentionResponse](markdown/125-models.md)

- [Incoming events and their payloads](markdown/126-events.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`ecd706bf86b09504d7326ead36189fddbfd7e4b9` · Markdown · MIT License

The source contains 27 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-api`.
