# zernio-api exploration record

This repository teaches callers how to use the Zernio application programming interface (API). Its rules describe client requests. The hosted service implementation is outside this collection.

## Source

- Location · `/Volumes/MacSSD/GitSources/src.Zernio/zernio-api`
- Maintainer namespace · zernio-dev
- Revision · `ecd706bf86b09504d7326ead36189fddbfd7e4b9`
- Version or commit · ecd706bf86b0
- Language · Markdown
- License · MIT License

## Reader outcomes

1. Read the contract before choosing a route.
2. Distinguish the repository's responsibilities from those of the hosted service.
3. Locate the source evidence and compare it with the adjacent projects.

## Tasks and files

- DONE · Inventory the checkout and record its revision.
- DONE · Write the repository guide and link the relevant chapters.
- DONE · Include the guide in the shared HTML build.



```text
exploration.md
spec.md
markdown/README.md
html/index.html
markdown/00-overview.md  →  html/00-overview.html
markdown/01-accounts.md  →  html/01-accounts.html
markdown/02-comments.md  →  html/02-comments.html
markdown/03-connect.md  →  html/03-connect.html
markdown/04-messages.md  →  html/04-messages.html
markdown/05-webhooks.md  →  html/05-webhooks.html
markdown/06-api-keys.md  →  html/06-api-keys.html
markdown/07-account-groups.md  →  html/07-account-groups.html
markdown/08-account-settings.md  →  html/08-account-settings.html
markdown/09-ad-accounts.md  →  html/09-ad-accounts.html
markdown/10-ad-audiences.md  →  html/10-ad-audiences.html
markdown/11-ad-campaign-results.md  →  html/11-ad-campaign-results.html
markdown/12-ad-campaigns.md  →  html/12-ad-campaigns.html
markdown/13-ad-changes.md  →  html/13-ad-changes.html
markdown/14-ad-creatives.md  →  html/14-ad-creatives.html
markdown/15-ad-insights.md  →  html/15-ad-insights.html
markdown/16-ad-library.md  →  html/16-ad-library.html
markdown/17-ad-rules.md  →  html/17-ad-rules.html
markdown/18-ad-targeting.md  →  html/18-ad-targeting.html
markdown/19-analytics.md  →  html/19-analytics.html
markdown/20-automations.md  →  html/20-automations.html
markdown/21-blogs.md  →  html/21-blogs.html
markdown/22-branded-calling.md  →  html/22-branded-calling.html
markdown/23-broadcasts.md  →  html/23-broadcasts.html
markdown/24-business-agent.md  →  html/24-business-agent.html
markdown/25-crm.md  →  html/25-crm.html
markdown/26-calendar.md  →  html/26-calendar.html
markdown/27-calls.md  →  html/27-calls.html
markdown/28-changelog.md  →  html/28-changelog.html
markdown/29-comment-automations.md  →  html/29-comment-automations.html
markdown/30-commerce.md  →  html/30-commerce.html
markdown/31-connected-apps.md  →  html/31-connected-apps.html
markdown/32-contacts.md  →  html/32-contacts.html
markdown/33-content-retention.md  →  html/33-content-retention.html
markdown/34-conversion-audit.md  →  html/34-conversion-audit.html
markdown/35-conversions.md  →  html/35-conversions.html
markdown/36-creator-campaigns.md  →  html/36-creator-campaigns.html
markdown/37-creator-portal.md  →  html/37-creator-portal.html
markdown/38-custom-fields.md  →  html/38-custom-fields.html
markdown/39-discord.md  →  html/39-discord.html
markdown/40-email.md  →  html/40-email.html
markdown/41-feedback.md  →  html/41-feedback.html
markdown/42-files.md  →  html/42-files.html
markdown/43-gmb-attributes.md  →  html/43-gmb-attributes.html
markdown/44-gmb-food-menus.md  →  html/44-gmb-food-menus.html
markdown/45-gmb-location-details.md  →  html/45-gmb-location-details.html
markdown/46-gmb-media.md  →  html/46-gmb-media.html
markdown/47-gmb-place-actions.md  →  html/47-gmb-place-actions.html
markdown/48-gmb-reviews.md  →  html/48-gmb-reviews.html
markdown/49-gmb-services.md  →  html/49-gmb-services.html
markdown/50-gmb-verifications.md  →  html/50-gmb-verifications.html
markdown/51-inbox-analytics.md  →  html/51-inbox-analytics.html
markdown/52-instagram.md  →  html/52-instagram.html
markdown/53-invites.md  →  html/53-invites.html
markdown/54-lead-gen.md  →  html/54-lead-gen.html
markdown/55-ledger.md  →  html/55-ledger.html
markdown/56-linkedin-mentions.md  →  html/56-linkedin-mentions.html
markdown/57-logs.md  →  html/57-logs.html
markdown/58-media.md  →  html/58-media.html
markdown/59-mentions.md  →  html/59-mentions.html
markdown/60-messaging-ads.md  →  html/60-messaging-ads.html
markdown/61-metrics.md  →  html/61-metrics.html
markdown/62-oauth-server.md  →  html/62-oauth-server.html
markdown/63-phone-numbers.md  →  html/63-phone-numbers.html
markdown/64-posts.md  →  html/64-posts.html
markdown/65-product-catalogs.md  →  html/65-product-catalogs.html
markdown/66-products.md  →  html/66-products.html
markdown/67-profiles.md  →  html/67-profiles.html
markdown/68-queue.md  →  html/68-queue.html
markdown/69-rcs.md  →  html/69-rcs.html
markdown/70-reach-and-frequency.md  →  html/70-reach-and-frequency.html
markdown/71-reddit-search.md  →  html/71-reddit-search.html
markdown/72-reviews.md  →  html/72-reviews.html
markdown/73-sms.md  →  html/73-sms.html
markdown/74-sequences.md  →  html/74-sequences.html
markdown/75-slack.md  →  html/75-slack.html
markdown/76-support-assistant.md  →  html/76-support-assistant.html
markdown/77-tracking-tags.md  →  html/77-tracking-tags.html
markdown/78-tracking-links.md  →  html/78-tracking-links.html
markdown/79-treasury.md  →  html/79-treasury.html
markdown/80-twitter-engagement.md  →  html/80-twitter-engagement.html
markdown/81-usage.md  →  html/81-usage.html
markdown/82-users.md  →  html/82-users.html
markdown/83-validate.md  →  html/83-validate.html
markdown/84-verify.md  →  html/84-verify.html
markdown/85-voice.md  →  html/85-voice.html
markdown/86-whatsapp.md  →  html/86-whatsapp.html
markdown/87-whatsapp-calling.md  →  html/87-whatsapp-calling.html
markdown/88-whatsapp-flows.md  →  html/88-whatsapp-flows.html
markdown/89-whatsapp-phone-numbers.md  →  html/89-whatsapp-phone-numbers.html
markdown/90-whatsapp-sandbox.md  →  html/90-whatsapp-sandbox.html
markdown/91-whatsapp-templates.md  →  html/91-whatsapp-templates.html
markdown/92-workflows.md  →  html/92-workflows.html
markdown/93-workspaces.md  →  html/93-workspaces.html
markdown/94-imessage.md  →  html/94-imessage.html
markdown/110-models.md  →  html/110-models.html
markdown/111-models.md  →  html/111-models.html
markdown/112-models.md  →  html/112-models.html
markdown/113-models.md  →  html/113-models.html
markdown/114-models.md  →  html/114-models.html
markdown/115-models.md  →  html/115-models.html
markdown/116-models.md  →  html/116-models.html
markdown/117-models.md  →  html/117-models.html
markdown/118-models.md  →  html/118-models.html
markdown/119-models.md  →  html/119-models.html
markdown/120-models.md  →  html/120-models.html
markdown/121-models.md  →  html/121-models.html
markdown/122-models.md  →  html/122-models.html
markdown/123-models.md  →  html/123-models.html
markdown/124-models.md  →  html/124-models.html
markdown/125-models.md  →  html/125-models.html
markdown/126-events.md  →  html/126-events.html
```

## Quality and review scope

Follow the [documentation directive](../../markdown_engineering/documentation_directive.md). Trace claims to the local snapshot. Keep example identifiers separate from observed values. Review actual branches and error handling. Check relative links, diagrams and navigation.

This is a source exploration. Coverage of a repository does not imply a review of every dependency, archive, generated accessor or unrelated marketplace listing.

## Resume

Compare the recorded revision with the checkout. Recheck changed sources and update excerpts. Run `python3 build.py` from src.Zenflow.
