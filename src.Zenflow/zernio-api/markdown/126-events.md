# Incoming events and their payloads

The application programming interface (API) defines two directions of traffic. A client calls a path. For a webhook, the service calls a receiver. The version 1 contract declares 193 webhook events separately from the 1,529 operations under paths.

**Key insight** A subscription determines which events the receiver can get. Its dispatch code determines which events it handles. The ZernFlow registration requests message.received and comment.received. A successful response to a webhook test does not establish that a message matched a rule.

```mermaid
flowchart TD
    A[Sync a channel] --> B[Register two event names]
    B --> C[Message received]
    B --> D[Comment received]
    C --> E[Contact and conversation]
    D --> F[Comment log and post filter]
```

## Follow an incoming message

The supplied example uses incoming. The schema also allows outgoing. A local database row uses another vocabulary. Keep the remote event identifier for duplicate detection. Use the account and conversation identifiers to address a reply.

```mermaid
sequenceDiagram
    participant Service as Zernio
    participant Handler as ZernFlow
    participant Store as Supabase
    Service->>Handler: message.received
    Handler->>Store: Resolve active channel and secret
    Handler->>Store: Claim event identifier
    Handler-->>Service: 200 on accepted delivery
    Handler->>Store: Update contact and thread after response
```

See [event checks and handover](../../zernflow/markdown/04-events.md) for differences between the contract and this receiver.


`zernio-python/openapi.yaml:33714`

```yaml
  message.received:
    post:
      operationId: onMessageReceived
      summary: Message received event
      description: |
        A new message arrived in the inbox; `message.text`, `message.attachments[]` and `message.sender` describe it.

        ### Standby

        While another app owns the conversation it carries `metadata.standby: true`. Zernio runs no workflow or keyword automation on it. A bot must skip standby messages, or on WhatsApp it takes the conversation from the agent.
```



`zernio-python/openapi.yaml:13838`

```yaml
              description: Platform's message ID
            direction:
              type: string
              enum: [incoming, outgoing]
            text:
```



`zernflow/app/api/webhooks/late/route.ts:125`

```ts
  const eventId = parsed.id || headerEventId;

  if (parsed.event === "comment.received") {
    return handleCommentWebhook(parsed as CommentWebhookPayload, body, signature, eventId);
  }

  // Everything else besides message.received is acknowledged and ignored
  if (parsed.event !== "message.received") {
    return NextResponse.json({ ok: true, skipped: true });
  }
```



`zernflow/app/api/v1/channels/sync/route.ts:140`

```ts
      await ensureWebhookRegistered(zernio, {
        appUrl: process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000",
        secret,
        events: ["message.received", "comment.received"],
      });
    } catch (err) {
```


## Read the delivery list

The rows below show event name, operation identifier and payload. The last column gives the source line in `zernio-python/openapi.yaml`. All entries declare POST and a 200 response. Inline entries list their top-level property names. Follow a model link to read the named fields.

### account

- `account.ads.initial_sync_completed` · `onAccountAdsInitialSyncCompleted` · [WebhookPayloadAccountAdsInitialSyncCompleted](122-models.md) · line 33401
- `account.ads.sync_failed` · `onAccountAdsSyncFailed` · [WebhookPayloadAccountAdsSyncFailed](122-models.md) · line 33463
- `account.ads.sync_recovered` · `onAccountAdsSyncRecovered` · [WebhookPayloadAccountAdsSyncRecovered](122-models.md) · line 33524
- `account.connected` · `onAccountConnected` · [WebhookPayloadAccountConnected](122-models.md) · line 32413
- `account.disconnected` · `onAccountDisconnected` · [WebhookPayloadAccountDisconnected](122-models.md) · line 33289
- `account.permissions_changed` · `onAccountPermissionsChanged` · [WebhookPayloadAccountPermissionsChanged](122-models.md) · line 33360
- `account.privacy_request` · `onAccountPrivacyRequest` · [WebhookPayloadAccountPrivacyRequest](122-models.md) · line 32446
- `account.rate_limited` · `onAccountRateLimited` · [WebhookPayloadAccountRateLimited](123-models.md) · line 32493
- `account.recovered` · `onAccountRecovered` · [WebhookPayloadAccountRecovered](123-models.md) · line 32578
- `account.restricted` · `onAccountRestricted` · [WebhookPayloadAccountRestricted](123-models.md) · line 32529

### ad

- `ad.created` · `onAdCreated` · [WebhookPayloadAdCreated](123-models.md) · line 36713
- `ad.delivery_issue` · `onAdDeliveryIssue` · [WebhookPayloadAdDeliveryIssue](123-models.md) · line 37151
- `ad.review.approved` · `onAdReviewApproved` · [WebhookPayloadAdReview](123-models.md) · line 37040
- `ad.review.rejected` · `onAdReviewRejected` · [WebhookPayloadAdReview](123-models.md) · line 37095
- `ad.status_changed` · `onAdStatusChanged` · [WebhookPayloadAdStatusChanged](123-models.md) · line 36658
- `ad.updated` · `onAdUpdated` · [WebhookPayloadAdUpdated](123-models.md) · line 36763
- `ad.video.processed` · `onAdVideoProcessed` · [WebhookPayloadAdVideoProcessed](123-models.md) · line 37358

### ad_account

- `ad_account.status_changed` · `onAdAccountStatusChanged` · [WebhookPayloadAdAccountStatusChanged](123-models.md) · line 37254

### ad_rule

- `ad_rule.triggered` · `onAdRuleTriggered` · [WebhookPayloadAdRuleTriggered](123-models.md) · line 37401

### ad_set

- `ad_set.created` · `onAdSetCreated` · [WebhookPayloadAdSetCreated](123-models.md) · line 36929
- `ad_set.updated` · `onAdSetUpdated` · [WebhookPayloadAdSetUpdated](123-models.md) · line 36979

### analytics

- `analytics.synced` · `onAnalyticsSynced` · [WebhookPayloadAnalyticsSynced](123-models.md) · line 33567

### api

- `api.changelog.published` · `onApiChangelogPublished` · [WebhookPayloadApiChangelogPublished](123-models.md) · line 39415

### automation

- `automation.action.applied` · `onAutomationActionApplied` · [WebhookPayloadAutomationAction](123-models.md) · line 37522
- `automation.action.failed` · `onAutomationActionFailed` · [WebhookPayloadAutomationAction](123-models.md) · line 37564
- `automation.action.unknown` · `onAutomationActionUnknown` · [WebhookPayloadAutomationAction](123-models.md) · line 37606
- `automation.alert.escalated` · `onAutomationAlertEscalated` · [WebhookPayloadAutomationAlert](123-models.md) · line 37684
- `automation.alert.opened` · `onAutomationAlertOpened` · [WebhookPayloadAutomationAlert](123-models.md) · line 37648
- `automation.alert.resolved` · `onAutomationAlertResolved` · [WebhookPayloadAutomationAlert](123-models.md) · line 37720
- `automation.check.completed` · `onAutomationCheckCompleted` · [WebhookPayloadAutomationCheckCompleted](123-models.md) · line 37485

### balance

- `balance.auto_recharge.failed` · `onBalanceAutoRechargeFailed` · [WebhookPayloadBalanceAutoRechargeFailed](123-models.md) · line 39578
- `balance.charged` · `onBalanceCharged` · [WebhookPayloadBalanceCharged](123-models.md) · line 39537
- `balance.empty` · `onBalanceEmpty` · [WebhookPayloadBalanceEmpty](123-models.md) · line 39502
- `balance.low` · `onBalanceLow` · [WebhookPayloadBalanceLow](123-models.md) · line 39468

### billing

- `billing.publishing_blocked` · `onBillingPublishingBlocked` · [WebhookPayloadBillingPublishingBlocked](123-models.md) · line 39622
- `billing.publishing_unblocked` · `onBillingPublishingUnblocked` · [WebhookPayloadBillingPublishingUnblocked](123-models.md) · line 39662

### blog

- `blog.article.failed` · `onBlogArticleFailed` · [WebhookPayloadBlogArticleFailed](123-models.md) · line 35688
- `blog.article.published` · `onBlogArticlePublished` · [WebhookPayloadBlogArticlePublished](123-models.md) · line 35641

### branded_calling

- `branded_calling.identity.action_required` · `onBrandedCallingIdentityActionRequired` · inline fields `test, truncated, id, event, timestamp, identity, reason, message` · line 39227
- `branded_calling.identity.status_updated` · `onBrandedCallingIdentityStatusUpdated` · inline fields `test, truncated, id, event, timestamp, identity, status, reason` · line 39173
- `branded_calling.number.status_updated` · `onBrandedCallingNumberStatusUpdated` · inline fields `test, truncated, id, event, timestamp, identity, number, reason` · line 39291

### calendar

- `calendar.event.created` · `onCalendarEventCreated` · [WebhookPayloadCalendarEvent](123-models.md) · line 32612
- `calendar.event.deleted` · `onCalendarEventDeleted` · [WebhookPayloadCalendarEvent](123-models.md) · line 33039
- `calendar.event.updated` · `onCalendarEventUpdated` · [WebhookPayloadCalendarEvent](123-models.md) · line 32650

### call

- `call.ended` · `onCallEnded` · [WebhookPayloadCallEnded](123-models.md) · line 34010
- `call.failed` · `onCallFailed` · [WebhookPayloadCallFailed](123-models.md) · line 34079
- `call.permission_request` · `onCallPermissionRequest` · [WebhookPayloadCallPermissionRequest](123-models.md) · line 34126
- `call.received` · `onCallReceived` · [WebhookPayloadCallReceived](123-models.md) · line 33960
- `call.recording_ready` · `onCallRecordingReady` · [WebhookPayloadCallRecordingReady](123-models.md) · line 34220
- `call.transcript_segment` · `onCallTranscriptSegment` · [WebhookPayloadCallTranscriptSegment](123-models.md) · line 34169

### campaign

- `campaign.budget.depleted` · `onCampaignBudgetDepleted` · [WebhookPayloadCampaignBudgetDepleted](123-models.md) · line 37206
- `campaign.created` · `onCampaignCreated` · [WebhookPayloadCampaignCreated](123-models.md) · line 36824
- `campaign.status_changed` · `onCampaignStatusChanged` · [WebhookPayloadCampaignStatusChanged](123-models.md) · line 37306
- `campaign.updated` · `onCampaignUpdated` · [WebhookPayloadCampaignUpdated](123-models.md) · line 36867

### campaign_draft

- `campaign_draft.approved` · `onCampaignDraftApproved` · [WebhookPayloadCampaignDraft](123-models.md) · line 40780
- `campaign_draft.rejected` · `onCampaignDraftRejected` · [WebhookPayloadCampaignDraft](123-models.md) · line 40874
- `campaign_draft.revision_requested` · `onCampaignDraftRevisionRequested` · [WebhookPayloadCampaignDraft](123-models.md) · line 40826
- `campaign_draft.submitted` · `onCampaignDraftSubmitted` · [WebhookPayloadCampaignDraft](123-models.md) · line 40734

### campaign_participant

- `campaign_participant.approved` · `onCampaignParticipantApproved` · [WebhookPayloadCampaignParticipant](123-models.md) · line 40586
- `campaign_participant.denied` · `onCampaignParticipantDenied` · [WebhookPayloadCampaignParticipant](123-models.md) · line 40623
- `campaign_participant.joined` · `onCampaignParticipantJoined` · [WebhookPayloadCampaignParticipant](123-models.md) · line 40512
- `campaign_participant.pending` · `onCampaignParticipantPending` · [WebhookPayloadCampaignParticipant](123-models.md) · line 40549
- `campaign_participant.removed` · `onCampaignParticipantRemoved` · [WebhookPayloadCampaignParticipant](123-models.md) · line 40697
- `campaign_participant.suspended` · `onCampaignParticipantSuspended` · [WebhookPayloadCampaignParticipant](123-models.md) · line 40660

### campaign_payout

- `campaign_payout.failed` · `onCampaignPayoutFailed` · [WebhookPayloadCampaignPayout](123-models.md) · line 40470
- `campaign_payout.payable` · `onCampaignPayoutPayable` · [WebhookPayloadCampaignPayout](123-models.md) · line 40389
- `campaign_payout.settled` · `onCampaignPayoutSettled` · [WebhookPayloadCampaignPayout](123-models.md) · line 40427

### campaign_sample

- `campaign_sample.approved` · `onCampaignSampleApproved` · [WebhookPayloadCampaignSample](123-models.md) · line 40970
- `campaign_sample.declined` · `onCampaignSampleDeclined` · [WebhookPayloadCampaignSample](123-models.md) · line 41078
- `campaign_sample.requested` · `onCampaignSampleRequested` · [WebhookPayloadCampaignSample](123-models.md) · line 40920
- `campaign_sample.shipped` · `onCampaignSampleShipped` · [WebhookPayloadCampaignSample](123-models.md) · line 41024

### campaign_submission

- `campaign_submission.approved` · `onCampaignSubmissionApproved` · [WebhookPayloadCampaignSubmission](123-models.md) · line 40265
- `campaign_submission.flagged` · `onCampaignSubmissionFlagged` · [WebhookPayloadCampaignSubmission](123-models.md) · line 40171
- `campaign_submission.pending_review` · `onCampaignSubmissionPendingReview` · [WebhookPayloadCampaignSubmission](123-models.md) · line 40219
- `campaign_submission.received` · `onCampaignSubmissionReceived` · [WebhookPayloadCampaignSubmission](123-models.md) · line 40129
- `campaign_submission.rejected` · `onCampaignSubmissionRejected` · [WebhookPayloadCampaignSubmission](123-models.md) · line 40311

### comment

- `comment.deleted` · `onCommentDeleted` · [WebhookPayloadCommentDeleted](123-models.md) · line 35027
- `comment.received` · `onCommentReceived` · [WebhookPayloadComment](123-models.md) · line 34891
- `comment.updated` · `onCommentUpdated` · [WebhookPayloadCommentUpdated](123-models.md) · line 34966

### commerce

- `commerce.order.created` · `onCommerceOrderCreated` · [WebhookPayloadCommerceOrder](123-models.md) · line 38933
- `commerce.order.refunded` · `onCommerceOrderRefunded` · [WebhookPayloadCommerceOrder](123-models.md) · line 39005
- `commerce.order.updated` · `onCommerceOrderUpdated` · [WebhookPayloadCommerceOrder](123-models.md) · line 38969
- `commerce.product.created` · `onCommerceProductCreated` · [WebhookPayloadCommerceProduct](123-models.md) · line 38834
- `commerce.product.deleted` · `onCommerceProductDeleted` · [WebhookPayloadCommerceProduct](123-models.md) · line 38900
- `commerce.product.updated` · `onCommerceProductUpdated` · [WebhookPayloadCommerceProduct](123-models.md) · line 38867

### contact

- `contact.deleted` · `onContactDeleted` · [WebhookPayloadContact](123-models.md) · line 33253
- `contact.field_changed` · `onContactFieldChanged` · [WebhookPayloadContactFieldChanged](123-models.md) · line 39814
- `contact.tag_added` · `onContactTagAdded` · [WebhookPayloadContactTag](123-models.md) · line 39748
- `contact.tag_removed` · `onContactTagRemoved` · [WebhookPayloadContactTag](123-models.md) · line 39783
- `contact.updated` · `onContactUpdated` · [WebhookPayloadContact](123-models.md) · line 33217

### conversation

- `conversation.control_changed` · `onConversationControlChanged` · [WebhookPayloadConversationControlChanged](123-models.md) · line 33811
- `conversation.started` · `onConversationStarted` · [WebhookPayloadConversationStarted](123-models.md) · line 33893

### conversion

- `conversion.received` · `onConversionReceived` · [WebhookPayloadConversion](123-models.md) · line 35485

### creator_campaign

- `creator_campaign.budget_exhausted` · `onCreatorCampaignBudgetExhausted` · [WebhookPayloadCreatorCampaign](123-models.md) · line 41132
- `creator_campaign.closed` · `onCreatorCampaignClosed` · [WebhookPayloadCreatorCampaign](123-models.md) · line 40357

### email

- `email.bounced` · `onEmailBounced` · [WebhookPayloadEmailBounced](123-models.md) · line 32858
- `email.deleted` · `onEmailDeleted` · [WebhookPayloadEmailDeleted](124-models.md) · line 32955
- `email.link_clicked` · `onEmailLinkClicked` · [WebhookPayloadEmailLinkClicked](124-models.md) · line 32731
- `email.opened` · `onEmailOpened` · [WebhookPayloadEmailOpened](124-models.md) · line 32684
- `email.send_failed` · `onEmailSendFailed` · [WebhookPayloadEmailSendFailed](124-models.md) · line 32823
- `email.sent` · `onEmailSent` · [WebhookPayloadEmailSent](124-models.md) · line 32987
- `email.thread_replied` · `onEmailThreadReplied` · [WebhookPayloadEmailThreadReplied](124-models.md) · line 32773
- `email.updated` · `onEmailUpdated` · [WebhookPayloadEmailUpdated](124-models.md) · line 32911

### file

- `file.created` · `onFileCreated` · [WebhookPayloadFile](124-models.md) · line 33077
- `file.deleted` · `onFileDeleted` · [WebhookPayloadFile](124-models.md) · line 33185
- `file.picked` · `onFilePicked` · [WebhookPayloadFilePicked](124-models.md) · line 33145
- `file.updated` · `onFileUpdated` · [WebhookPayloadFile](124-models.md) · line 33113

### lead

- `lead.received` · `onLeadReceived` · [WebhookPayloadLead](124-models.md) · line 36570

### managed_ads

- `managed_ads.account.budget_downsized` · `onManagedAdsAccountBudgetDownsized` · [WebhookPayloadManagedAds](124-models.md) · line 36259
- `managed_ads.account.closed` · `onManagedAdsAccountClosed` · [WebhookPayloadManagedAds](124-models.md) · line 36213
- `managed_ads.account.failed` · `onManagedAdsAccountFailed` · [WebhookPayloadManagedAds](124-models.md) · line 35984
- `managed_ads.account.opened` · `onManagedAdsAccountOpened` · [WebhookPayloadManagedAds](124-models.md) · line 35900
- `managed_ads.account.paused` · `onManagedAdsAccountPaused` · [WebhookPayloadManagedAds](124-models.md) · line 36027
- `managed_ads.account.ready` · `onManagedAdsAccountReady` · [WebhookPayloadManagedAds](124-models.md) · line 35942
- `managed_ads.account.resumed` · `onManagedAdsAccountResumed` · [WebhookPayloadManagedAds](124-models.md) · line 36083
- `managed_ads.account.settling` · `onManagedAdsAccountSettling` · [WebhookPayloadManagedAds](124-models.md) · line 36169
- `managed_ads.account.unused_warned` · `onManagedAdsAccountUnusedWarned` · [WebhookPayloadManagedAds](124-models.md) · line 36126
- `managed_ads.ad.review` · `onManagedAdsAdReview` · [WebhookPayloadManagedAds](124-models.md) · line 36524
- `managed_ads.application.approved` · `onManagedAdsApplicationApproved` · [WebhookPayloadManagedAdsWorkspace](124-models.md) · line 35818
- `managed_ads.application.needs_info` · `onManagedAdsApplicationNeedsInfo` · [WebhookPayloadManagedAdsWorkspace](124-models.md) · line 35777
- `managed_ads.application.rejected` · `onManagedAdsApplicationRejected` · [WebhookPayloadManagedAdsWorkspace](124-models.md) · line 35859
- `managed_ads.application.submitted` · `onManagedAdsApplicationSubmitted` · [WebhookPayloadManagedAdsWorkspace](124-models.md) · line 35736
- `managed_ads.balance.low` · `onManagedAdsBalanceLow` · [WebhookPayloadManagedAdsWorkspace](124-models.md) · line 36480
- `managed_ads.verification.action_needed` · `onManagedAdsVerificationActionNeeded` · [WebhookPayloadManagedAds](124-models.md) · line 36304
- `managed_ads.verification.failed` · `onManagedAdsVerificationFailed` · [WebhookPayloadManagedAds](124-models.md) · line 36436
- `managed_ads.verification.in_review` · `onManagedAdsVerificationInReview` · [WebhookPayloadManagedAds](124-models.md) · line 36348
- `managed_ads.verification.verified` · `onManagedAdsVerificationVerified` · [WebhookPayloadManagedAds](124-models.md) · line 36392

### mention

- `mention.received` · `onMentionReceived` · [WebhookPayloadMention](124-models.md) · line 35070

### message

- `message.deleted` · `onMessageDeleted` · [WebhookPayloadMessageDeleted](124-models.md) · line 34418
- `message.delivered` · `onMessageDelivered` · [WebhookPayloadMessageDeliveryStatus](124-models.md) · line 34487
- `message.edited` · `onMessageEdited` · [WebhookPayloadMessageEdited](124-models.md) · line 34345
- `message.failed` · `onMessageFailed` · [WebhookPayloadMessageDeliveryStatus](124-models.md) · line 34703
- `message.held` · `onMessageHeld` · [WebhookPayloadMessageDeliveryStatus](124-models.md) · line 34650
- `message.played` · `onMessagePlayed` · [WebhookPayloadMessageDeliveryStatus](124-models.md) · line 34597
- `message.read` · `onMessageRead` · [WebhookPayloadMessageDeliveryStatus](124-models.md) · line 34544
- `message.received` · `onMessageReceived` · [WebhookPayloadMessage](124-models.md) · line 33714
- `message.sent` · `onMessageSent` · [WebhookPayloadMessageSent](124-models.md) · line 34271

### notification

- `notification.sent` · `onNotificationSent` · [WebhookPayloadNotificationSent](124-models.md) · line 39687

### phone_number

- `phone_number.stock_available` · `onPhoneNumberStockAvailable` · [WebhookPayloadPhoneNumberStockAvailable](124-models.md) · line 38705

### post

- `post.authenticity_changed` · `onPostAuthenticityChanged` · [WebhookPayloadPostAuthenticityChanged](124-models.md) · line 33668
- `post.cancelled` · `onPostCancelled` · [WebhookPayloadPost](124-models.md) · line 32086
- `post.external.created` · `onPostExternalCreated` · [WebhookPayloadExternalPost](124-models.md) · line 35333
- `post.external.deleted` · `onPostExternalDeleted` · [WebhookPayloadExternalPost](124-models.md) · line 35431
- `post.external.updated` · `onPostExternalUpdated` · [WebhookPayloadExternalPost](124-models.md) · line 35386
- `post.failed` · `onPostFailed` · [WebhookPayloadPost](124-models.md) · line 31993
- `post.partial` · `onPostPartial` · [WebhookPayloadPost](124-models.md) · line 32038
- `post.pending_approval` · `onPostPendingApproval` · [WebhookPayloadPost](124-models.md) · line 31901
- `post.platform.deleted` · `onPostPlatformDeleted` · [WebhookPayloadPostPlatform](124-models.md) · line 32292
- `post.platform.failed` · `onPostPlatformFailed` · [WebhookPayloadPostPlatform](124-models.md) · line 32234
- `post.platform.published` · `onPostPlatformPublished` · [WebhookPayloadPostPlatform](124-models.md) · line 32170
- `post.published` · `onPostPublished` · [WebhookPayloadPost](124-models.md) · line 31943
- `post.recycled` · `onPostRecycled` · [WebhookPayloadPost](124-models.md) · line 32130
- `post.scheduled` · `onPostScheduled` · [WebhookPayloadPost](124-models.md) · line 31855
- `post.tiktok.url_resolved` · `onPostTikTokUrlResolved` · [WebhookPayloadPostPlatform](124-models.md) · line 32355
- `post.tracking_completed` · `onPostTrackingCompleted` · [WebhookPayloadPostTrackingCompleted](124-models.md) · line 33614

### rcs

- `rcs.agent.status_updated` · `onRcsAgentStatusUpdated` · inline fields `test, truncated, id, profiles, event, timestamp, agent, status, reason` · line 39351

### reaction

- `reaction.received` · `onReactionReceived` · [WebhookPayloadReaction](124-models.md) · line 34765

### referral

- `referral.received` · `onReferralReceived` · [WebhookPayloadReferral](124-models.md) · line 34833

### review

- `review.deleted` · `onReviewDeleted` · [WebhookPayloadReviewDeleted](124-models.md) · line 35237
- `review.new` · `onReviewNew` · [WebhookPayloadReviewNew](124-models.md) · line 35124
- `review.restored` · `onReviewRestored` · [WebhookPayloadReviewRestored](124-models.md) · line 35287
- `review.updated` · `onReviewUpdated` · [WebhookPayloadReviewUpdated](124-models.md) · line 35168

### sequence

- `sequence.enrolled` · `onSequenceEnrolled` · [WebhookPayloadSequenceEnrollment](124-models.md) · line 39851
- `sequence.exited` · `onSequenceExited` · [WebhookPayloadSequenceEnrollment](124-models.md) · line 39881

### sms

- `sms.registration.action_required` · `onSmsRegistrationActionRequired` · inline fields `test, truncated, id, profiles, event, timestamp, registration, reason, message` · line 39041
- `sms.registration.status_updated` · `onSmsRegistrationStatusUpdated` · inline fields `test, truncated, id, profiles, event, timestamp, registration, status, reason` · line 39106

### support

- `support.run.completed` · `onSupportRunCompleted` · [WebhookPayloadSupportRun](124-models.md) · line 40037
- `support.run.failed` · `onSupportRunFailed` · [WebhookPayloadSupportRun](124-models.md) · line 40086

### tracking_site

- `tracking_site.ready` · `onTrackingSiteReady` · [WebhookPayloadTrackingSite](124-models.md) · line 35541
- `tracking_site.status_changed` · `onTrackingSiteStatusChanged` · [WebhookPayloadTrackingSiteStatusChanged](124-models.md) · line 35586

### verification

- `verification.approved` · `onVerificationApproved` · inline fields `test, truncated, id, event, timestamp, verification` · line 38738
- `verification.failed` · `onVerificationFailed` · inline fields `test, truncated, id, event, timestamp, verification, reason` · line 38785

### webhook

- `webhook.test` · `onWebhookTest` · [WebhookPayloadTest](124-models.md) · line 41164

### whatsapp

- `whatsapp.account.alert_received` · `onWhatsAppAccountAlertReceived` · [WebhookPayloadWhatsAppAccountAlertReceived](124-models.md) · line 37998
- `whatsapp.account.health_updated` · `onWhatsAppAccountHealthUpdated` · [WebhookPayloadWhatsAppAccountHealthUpdated](124-models.md) · line 37896
- `whatsapp.account.name_status_updated` · `onWhatsAppAccountNameStatusUpdated` · [WebhookPayloadWhatsAppAccountNameStatusUpdated](124-models.md) · line 38101
- `whatsapp.account.quality_updated` · `onWhatsAppAccountQualityUpdated` · [WebhookPayloadWhatsAppAccountQualityUpdated](124-models.md) · line 37847
- `whatsapp.account.status_updated` · `onWhatsAppAccountStatusUpdated` · [WebhookPayloadWhatsAppAccountStatusUpdated](124-models.md) · line 37951
- `whatsapp.automatic_event` · `onWhatsAppAutomaticEvent` · inline fields `test, truncated, id, profiles, event, timestamp, accountId, conversationId, platformMessageId, eventName, ctwaClid, customData, detectedAt` · line 38147
- `whatsapp.contact.identity_changed` · `onWhatsAppContactIdentityChanged` · [WebhookPayloadWhatsAppContactIdentityChanged](124-models.md) · line 38042
- `whatsapp.number.action_required` · `onWhatsAppNumberActionRequired` · inline fields `test, truncated, id, profiles, event, timestamp, reason, requirements, reviewedAt, number` · line 38341
- `whatsapp.number.activated` · `onWhatsAppNumberActivated` · inline fields `test, truncated, id, profiles, event, timestamp, number` · line 38227
- `whatsapp.number.declined` · `onWhatsAppNumberDeclined` · inline fields `test, truncated, id, profiles, event, timestamp, number, reason` · line 38281
- `whatsapp.number.kyc_submitted` · `onWhatsAppNumberKycSubmitted` · inline fields `test, truncated, id, profiles, event, timestamp, number` · line 38647
- `whatsapp.number.reactivated` · `onWhatsAppNumberReactivated` · inline fields `test, truncated, id, profiles, event, timestamp, number` · line 38541
- `whatsapp.number.released` · `onWhatsAppNumberReleased` · inline fields `test, truncated, id, profiles, event, timestamp, number, reason` · line 38591
- `whatsapp.number.suspended` · `onWhatsAppNumberSuspended` · inline fields `test, truncated, id, profiles, event, timestamp, number, reason` · line 38481
- `whatsapp.number.verification_required` · `onWhatsAppNumberVerificationRequired` · inline fields `test, truncated, id, profiles, event, timestamp, number, verificationUrl` · line 38425
- `whatsapp.template.category_updated` · `onWhatsAppTemplateCategoryUpdated` · [WebhookPayloadWhatsAppTemplateCategoryUpdated](124-models.md) · line 37799
- `whatsapp.template.status_updated` · `onWhatsAppTemplateStatusUpdated` · [WebhookPayloadWhatsAppTemplateStatusUpdated](124-models.md) · line 37756

### workflow

- `workflow.run.completed` · `onWorkflowRunCompleted` · [WebhookPayloadWorkflowRun](124-models.md) · line 39960
- `workflow.run.failed` · `onWorkflowRunFailed` · [WebhookPayloadWorkflowRun](124-models.md) · line 40000
- `workflow.run.started` · `onWorkflowRunStarted` · [WebhookPayloadWorkflowRun](124-models.md) · line 39920

## Continue reading

[Repository index](README.md) · [Overview](00-overview.md) · [Collection](../../README.md)
