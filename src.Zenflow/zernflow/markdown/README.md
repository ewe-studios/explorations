# zernflow · Follow one reply through ZernFlow

ZernFlow runs a conversation as a graph of actions. Zernio provides the connected social accounts and delivers messages. Supabase stores the workspace, graph and progress. A workspace groups a team's settings and data. A channel links that workspace to one Zernio account.

[All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Hands-on course

- [Learn ZernFlow from your first reply to a working inbox](18-start.md)
- [1 · Open a practice shop](19-setup.md)
- [2 · Make PRICE answer once](20-first-reply.md)
- [3 · Turn a single reply into a useful menu](21-menu.md)
- [4 · Turn a public comment into a private answer](22-growth.md)
- [5 · Work the inbox as a team](23-people.md)
- [6 · Choose a delay, a sequence or a broadcast](24-follow-up.md)
- [7 · Design decisions, waiting and reusable steps](25-branches.md)
- [8 · Connect live data, an AI model and the messaging API](26-integrations.md)
- [9 · Operate the shop and recover from mistakes](27-operations.md)
- [10 · Design your own service](28-playbook.md)
- [11 · Turn a product into a TikTok video and an ad draft](29-tiktok-ads.md)

## Engineering reference

- [Follow one reply through ZernFlow](00-overview.md)
- [Separate browser actions, service work and remote calls](01-architecture.md)
- [Connect an account and prove that events can arrive](02-channels.md)
- [Turn a canvas into a rule the matcher can find](03-publishing.md)
- [Decide whether an incoming event can start work](04-events.md)
- [Follow branches, pauses and recovery](05-sessions.md)
- [Translate a reply for each platform](06-delivery.md)
- [Start a private conversation from a public comment](07-comments.md)
- [Use a service response in the next node](08-outputs.md)
- [Recover a delayed job without repeating a broadcast](09-scheduling.md)
- [Explain why a successful simulation can fail in production](10-editor.md)
- [Trace membership from login to a service action](11-workspaces.md)
- [Predict which state each action changes](12-actions.md)
- [Compare the two requests and diagnose missing replies](13-data-flow.md)
- [Local route reference](14-routes.md)
- [Read the flow data model](15-types.md)
- [Read the database in migration order](16-storage.md)
- [Plan a test without contacting customers](17-verification.md)

## Source snapshot

`e33ed4699b90b788fbebd8be38df437feebe2935` · TypeScript and React · MIT License

The source contains 162 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernflow`.


```text
app                                53
lib                                34
components                         32
supabase                           19
Root files                         13
public                             10
scripts                             1
```

## Source map


```text
.env.example
.gitignore
LICENSE
README.md
app/(auth)/login/page.tsx
app/(auth)/register/page.tsx
app/(dashboard)/dashboard/analytics/analytics-view.tsx
app/(dashboard)/dashboard/analytics/page.tsx
app/(dashboard)/dashboard/broadcasts/broadcasts-view.tsx
app/(dashboard)/dashboard/broadcasts/page.tsx
app/(dashboard)/dashboard/channels/callback/page.tsx
app/(dashboard)/dashboard/channels/channels-view.tsx
app/(dashboard)/dashboard/channels/page.tsx
app/(dashboard)/dashboard/contacts/[contactId]/page.tsx
app/(dashboard)/dashboard/contacts/contacts-view.tsx
app/(dashboard)/dashboard/contacts/page.tsx
app/(dashboard)/dashboard/flows/[flowId]/page.tsx
app/(dashboard)/dashboard/flows/page.tsx
app/(dashboard)/dashboard/flows/templates/page.tsx
app/(dashboard)/dashboard/flows/templates/templates-view.tsx
app/(dashboard)/dashboard/growth/growth-view.tsx
app/(dashboard)/dashboard/growth/page.tsx
app/(dashboard)/dashboard/inbox/inbox-view.tsx
app/(dashboard)/dashboard/inbox/page.tsx
app/(dashboard)/dashboard/loading.tsx
app/(dashboard)/dashboard/page.tsx
app/(dashboard)/dashboard/sequences/[sequenceId]/page.tsx
app/(dashboard)/dashboard/sequences/page.tsx
app/(dashboard)/dashboard/settings/page.tsx
app/(dashboard)/dashboard/settings/settings-view.tsx
app/(dashboard)/dashboard/settings/team/page.tsx
app/(dashboard)/layout.tsx
app/api/cron/jobs/route.ts
app/api/cron/sequences/route.ts
app/api/v1/broadcasts/[broadcastId]/send/route.ts
app/api/v1/broadcasts/route.ts
app/api/v1/channels/[channelId]/route.ts
app/api/v1/channels/connect/route.ts
app/api/v1/channels/route.ts
app/api/v1/channels/sync/route.ts
app/api/v1/channels/test-key/route.ts
app/api/v1/contacts/route.ts
app/api/v1/flows/[flowId]/publish/route.ts
app/api/v1/flows/[flowId]/route.ts
app/api/v1/flows/[flowId]/versions/[versionId]/restore/route.ts
app/api/v1/flows/[flowId]/versions/route.ts
app/api/v1/flows/route.ts
app/api/v1/messages/route.ts
app/api/webhooks/late/route.ts
app/auth/callback/route.ts
app/globals.css
app/invite/[inviteId]/accept-invite-view.tsx
app/invite/[inviteId]/page.tsx
app/layout.tsx
app/page.tsx
app/robots.ts
app/sitemap.ts
components/confirm-dialog.tsx
components/create-flow-button.tsx
components/flow-actions.tsx
components/flow-builder/flow-canvas.tsx
components/flow-builder/node-palette.tsx
components/flow-builder/nodes/AiResponseNode.tsx
components/flow-builder/nodes/action-node.tsx
components/flow-builder/nodes/condition-node.tsx
components/flow-builder/nodes/delay-node.tsx
components/flow-builder/nodes/send-message-node.tsx
components/flow-builder/nodes/trigger-node.tsx
components/flow-builder/panels/ActionPanel.tsx
components/flow-builder/panels/AiResponsePanel.tsx
components/flow-builder/panels/ConditionPanel.tsx
components/flow-builder/panels/DelayPanel.tsx
components/flow-builder/panels/EnrollSequencePanel.tsx
components/flow-builder/panels/NodeConfigSidebar.tsx
components/flow-builder/panels/SendMessagePanel.tsx
components/flow-builder/panels/TestPanel.tsx
components/flow-builder/panels/TriggerPanel.tsx
components/flow-builder/panels/VersionHistoryPanel.tsx
components/inbox/contact-panel.tsx
components/inbox/conversation-list.tsx
components/inbox/message-thread.tsx
components/platform-icon.tsx
components/segment-builder.tsx
components/sequences/create-sequence-button.tsx
components/sequences/enrollment-list.tsx
components/sequences/sequence-editor.tsx
components/settings/team-view.tsx
components/sidebar.tsx
components/workspace-switcher.tsx
eslint.config.mjs
lib/actions/sequences.ts
lib/actions/team.ts
lib/actions/workspace.ts
lib/comment-processor.test.ts
lib/comment-processor.ts
lib/flow-engine/engine.ts
lib/flow-engine/index.ts
lib/flow-engine/nodes/ai-response.ts
lib/flow-engine/platform-adapter.test.ts
lib/flow-engine/platform-adapter.ts
lib/flow-engine/request-public-url.test.ts
lib/flow-engine/request-public-url.ts
lib/flow-engine/simulator.ts
lib/flow-engine/trigger-matcher.ts
lib/flow-engine/types.ts
lib/flow-triggers.test.ts
lib/flow-triggers.ts
lib/inbox-sync.test.ts
lib/inbox-sync.ts
lib/message-preview.test.ts
lib/message-preview.ts
lib/platforms.test.ts
lib/platforms.ts
lib/scheduler.ts
lib/sequence-processor.ts
lib/supabase/client.ts
lib/supabase/middleware.ts
lib/supabase/server.ts
lib/types/database.ts
lib/utils.ts
lib/workspace.ts
lib/zernio-client.ts
lib/zernio-webhook.test.ts
lib/zernio-webhook.ts
middleware.ts
next.config.ts
package-lock.json
package.json
postcss.config.mjs
public/apple-touch-icon.png
public/favicon-16x16.png
public/favicon-32x32.png
public/favicon.ico
public/icon-192.png
public/icon-512.png
public/logo-full.png
public/logo.png
public/powered-by-zernio.svg
public/site.webmanifest
scripts/smoke-test.mjs
supabase/config.toml
supabase/migrations/00001_initial_schema.sql
supabase/migrations/00002_rls_policies.sql
supabase/migrations/00003_rpc_functions.sql
supabase/migrations/00004_comment_automation.sql
supabase/migrations/00005_sequences.sql
supabase/migrations/00006_workspace_invites.sql
supabase/migrations/00007_openai_api_key.sql
supabase/migrations/00008_ai_provider.sql
supabase/migrations/00009_fix_broadcast_rls.sql
supabase/migrations/00010_flow_versions.sql
supabase/migrations/00011_workspace_webhook_secret.sql
supabase/migrations/00012_webhook_events.sql
supabase/migrations/00013_sequence_enrollments_channel_cascade.sql
supabase/migrations/00014_scheduled_jobs_claimed_at.sql
supabase/migrations/00015_backfill_claimed_at.sql
supabase/migrations/00016_whatsapp_channel_platform.sql
supabase/migrations/00017_scheduled_jobs_service_role_only.sql
supabase/migrations/ALL_MIGRATIONS.sql
tsconfig.json
vercel.json
vitest.config.ts
```

## Declared scripts and runtime dependencies


```text
dev    next dev --turbopack
build    next build
start    next start
lint    eslint .
test    vitest run
test:watch    vitest
@icons-pack/react-simple-icons    ^13.11.2
@supabase/ssr    ^0.8.0
@supabase/supabase-js    ^2.95.3
@xyflow/react    ^12.10.0
@zernio/node    ^0.2.519
ai    ^6.0.85
clsx    ^2.1.1
lucide-react    ^0.563.0
next    ^16.1.6
react    ^19.2.4
react-dom    ^19.2.4
tailwind-merge    ^3.4.0
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
lib/comment-processor.test.ts
lib/flow-engine/platform-adapter.test.ts
lib/flow-engine/request-public-url.test.ts
lib/flow-triggers.test.ts
lib/inbox-sync.test.ts
lib/message-preview.test.ts
lib/platforms.test.ts
lib/zernio-webhook.test.ts
```
