# 1 · Open a practice shop

Your goal is to see one new message from a second account in the right inbox. Leave automation off while you prove that you can talk in both directions.

## Gather the pieces

Use a separate practice workspace, a shop account you can connect, and a different account to play the visitor. Pick one platform to begin. The person connecting the shop needs access to its Zernio profile and API key. A key authorizes software to act for the account. Keep it out of chat, screenshots, exported flows and version control.

If you have a dashboard login, sign in and check the workspace switcher. For this course prefer a test login with a single workspace. Some routes choose the first membership even when the switcher shows a different workspace. Ask the owner to add you under **Settings → Team** if needed. Once you have a practice workspace, skip the installation section. For a local installation, start with an empty test project. A local browser can preview a flow before a social account is connected.

## Install a private practice copy

**Self-hosting only.** The app lives in the source checkout. Use a Node release satisfying the locked Next.js package's minimum of 20.9.0. The app README's older 18+ suggestion falls below that minimum. From the machine used for this exploration run the following commands.

```bash
cd /Volumes/MacSSD/GitSources/src.Zernio/zernflow
node --version
npm ci
test -e .env.local || cp .env.example .env.local
```

1. Create a separate Supabase project. In its SQL editor run the numbered files in `supabase/migrations` from 00001 through 00017 in ascending order, once each. Stop on an error and check the failing migration. Leave the combined file alone. Migration 00016 adds WhatsApp and 00017 changes job permissions.
2. Fill in the settings below in `.env.local`. Replace the example values. Restart the server after changing them.
3. Run `npm run dev`. Open `http://localhost:3000/register`, create a test login and complete any requested email confirmation. Sign in at `/login`. Check the workspace shown on the dashboard.
4. To receive live callbacks, deploy the test app at a reachable HTTPS address and set that deployment's environment too. Set the public app URL before connecting. A remote service cannot call your laptop's localhost. For a production build the project provides `npm run build` and `npm start`.

| Setting | What goes there |
|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | Project URL from the same Supabase project you migrated |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | The project's public anonymous key |
| `SUPABASE_SERVICE_ROLE_KEY` | The project's privileged server credential. Keep server-side. |
| `NEXT_PUBLIC_APP_URL` | Base address for this installation, without the callback path |
| `CRON_SECRET` | A private random value shared with the scheduler for timed work |
| `AI_GATEWAY_API_KEY` | Optional fallback for the later AI lesson. Leave unset for PRICE. |

The Zernio key goes in workspace Settings. It is separate from all three Supabase values. The settings form writes the trimmed key to a column named `late_api_key_encrypted`. The form itself performs no encryption. Limit who can access the workspace and database.

## Check the first login

The registration form builds its return address from your browser origin plus `/auth/callback`. Check the allowed return addresses for the practice project if confirmation opens the wrong host. The callback exchanges a code for a session. A failed exchange returns to `/login?error=auth`.

The initial migration installs a database trigger called `handle_new_user` to create the workspace and membership. If signing in keeps returning you to login, check both the authenticated user and the membership row. The dashboard redirects when either is missing. Once inside, the workspace switcher offers **Create workspace**. Check the selected name before connecting any accounts.

## Connect one shop account

1. Open **Settings**. Find **Zernio API Key** and use its **Zernio dashboard** link to locate the practice key. Enter it back in the shop settings. Choose **Test Connection**. A successful result shows an account count. This test can also write the key and register a webhook, so use a dedicated test configuration.
2. Leave **Global Keywords** empty in this practice workspace. Select **Save Changes**. The form saves a list of strings. The receiver reads `kw.keyword.toLowerCase()` on objects before checking flow keywords. A plain string entry can interrupt matching for every incoming text. Use the flow's Keyword control in the next lesson.
3. Open **Channels**. If the account already belongs to Zernio, choose **Sync**. Otherwise choose **Connect Channel**, select the platform, authorize the intended shop and return to the dashboard. Sync again. Check the displayed identity and any failed or skipped accounts.
4. Confirm the active account is the one you will message. A returning account can retain an inactive local row after sync. Ask the operator to inspect `channels.is_active` if the account appears but receives nothing.

## Prove the path in both directions

Have the visitor send `test 481`. Open **Inbox** and look for that exact new text. Old conversations can arrive during a history import. They prove little about the new webhook. Reply manually with `received 481`. Verify it on the visitor's phone.

| Result | Next check |
|---|---|
| Key works but account count is zero | Check the profile and connect the shop. The connection path uses the first profile returned. |
| Shop appears but only old threads show | Check that Sync registered `/api/webhooks/late` at the correct public address for `message.received` and `comment.received`. Registration errors can be logged while Sync returns. |
| New thread arrives, manual reply fails | Verify the remote account and thread, provider permissions and the network's current messaging rules. |
| Both directions work | Keep this conversation for PRICE. Use a fresh sender later to test Welcome. |

The browser's authorization return and the server's webhook have different jobs. Keep test and production subscriptions separate. Registration can update an existing subscription by name or address.

**Source trail** · [Account sync and registration](02-channels.md) · [Membership and setup](11-workspaces.md) · [Migration order](16-storage.md). Compare `app/(dashboard)/dashboard/settings/settings-view.tsx` with `handleGlobalKeywords` in `app/api/webhooks/late/route.ts`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [Learn ZernFlow from your first reply to a working inbox](18-start.md)

Next · [2 · Make PRICE answer once](20-first-reply.md)
