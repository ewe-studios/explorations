# Connect an account and prove that events can arrive

Connection gives Zernio access to a social account. Sync creates the local channel. Registration tells Zernio where to send new events. Backfill imports older conversations. Check each result separately.

```mermaid
flowchart TD
    N0_0["Select platform"] --> N0_1["First profile"] --> N0_2["Hosted authorization"] --> N0_3["Channels callback"] --> N0_4["Sync"]
```


## Return the person to the correct site

For Instagram the connect route uses the first returned profile. An empty list produces 400. It sends the platform in the path and the profile and return address in the query. A missing authorization link produces 500. The browser callback returns to the dashboard. Server events go to a different path. The localhost fallback cannot receive calls from a remote service without forwarding.

`zernflow/app/api/v1/channels/connect/route.ts:56`

```ts
    const profilesRes = await zernio.profiles.listProfiles();
    const profiles = profilesRes.data?.profiles ?? [];
    if (profiles.length === 0) {
      return NextResponse.json(
        { error: "No Zernio profiles found. Create one in your Zernio dashboard first." },
        { status: 400 }
      );
    }

    const profileId = profiles[0]._id!;
    const appUrl = process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000";
```


`zernflow/app/api/v1/channels/connect/route.ts:70`

```ts
    const res = await zernio.connect.getConnectUrl({
      path: { platform },
      query: { profileId, redirect_url: callbackUrl },
    });

    if (!res.data?.authUrl) {
      return NextResponse.json({ error: "Failed to get connect URL" }, { status: 500 });
    }

    return NextResponse.json({ authUrl: res.data.authUrl });
```


`zernflow/app/api/v1/channels/sync/route.ts:51`

```ts
    const res = await zernio.accounts.listAccounts();
    const lateAccounts = res.data?.accounts ?? [];

    // Get existing channels for this workspace
    const { data: existingChannels } = await supabase
      .from("channels")
      .select("*")
      .eq("workspace_id", workspace.id);
```


## Distinguish saving the key from running Sync

The test-key route first tries listAccounts. With a workspace identifier, it writes the trimmed key and tries to register the webhook before inserting missing channels. It skips known accounts. An existing inactive C3 can remain inactive in this path. The response contains accounts even if a later channel insert failed.

The separate sync route reconciles existing rows and reports failed inserts. It registers the callback after account reconciliation. For a returning account, inspect is_active. Sync changes the existing username, display name and picture. That update never sets is_active to true. Only the insert in this loop sets it. The same remote identifier can therefore reappear in listAccounts while the existing local channel remains inactive.


`zernflow/app/api/v1/channels/test-key/route.ts:30`

```ts
    const zernio = createZernioClient(apiKey.trim());
    const res = await zernio.accounts.listAccounts();
    accounts = (res.data?.accounts ?? []) as typeof accounts;
  } catch (err) {
    const message =
      err instanceof Error ? err.message : "Invalid API key or connection error";
    return NextResponse.json({ error: message }, { status: 400 });
  }

  // If workspaceId provided, save the key and sync channels
  if (workspaceId) {
    const supabase = await createClient();

    // Save the API key
    const { error: saveErr } = await supabase
      .from("workspaces")
      .update({ late_api_key_encrypted: apiKey.trim() })
      .eq("id", workspaceId)
      .select("id")
      .single();

    if (saveErr) {
```



`zernflow/app/api/v1/channels/test-key/route.ts:59`

```ts
    // messages/comments reach the Inbox. Best-effort: a failure here must not
    // block saving the key or syncing channels.
    try {
      const secret = await getOrCreateWorkspaceWebhookSecret(supabase, workspaceId);
      const appUrl = process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000";
      const zernio = createZernioClient(apiKey.trim());
      await ensureWebhookRegistered(zernio, {
        appUrl,
        secret,
        events: ["message.received", "comment.received"],
      });
    } catch (err) {
      console.error("[test-key] webhook auto-registration failed:", err);
    }
```



`zernflow/app/api/v1/channels/test-key/route.ts:80`

```ts
    const existingByLateId = new Map(
      (existingChannels ?? []).map((c) => [c.late_account_id, c])
    );

    for (const account of accounts) {
      if (!account._id) continue;
      if (existingByLateId.has(account._id)) continue;
      if (!isSupportedPlatform(account.platform)) continue;

      const { error: insertErr } = await supabase.from("channels").insert({
        workspace_id: workspaceId,
        platform: account.platform,
        late_account_id: account._id,
        username: account.username || null,
        display_name: account.displayName || account.username || null,
        profile_picture: account.profilePicture || null,
        is_active: true,
      });
      if (insertErr) {
        console.error("[test-key] channel insert failed:", insertErr);
      }
    }
```



`zernflow/app/api/v1/channels/sync/route.ts:80`

```ts
      const acc = account as typeof account & { profilePicture?: string };
      const profilePic = acc.profilePicture || null;

      const existing = existingByZernioId.get(account._id);

      if (existing) {
        if (
          existing.username !== (account.username || null) ||
          existing.display_name !== (account.displayName || account.username || null) ||
          existing.profile_picture !== profilePic
        ) {
          await supabase
            .from("channels")
            .update({
              username: account.username || null,
              display_name: account.displayName || account.username || null,
              profile_picture: profilePic,
            })
            .eq("id", existing.id);
          updated++;
        }
```

## Reconcile the subscription

Sync can preserve an existing channel identifier across account updates. Check the failed list for insert errors. A missing remote account causes deactivation. For events, the first matching origin and path or matching name wins. The lookup ignores query text and a trailing slash. The update compares the full address, required events and secret. An update sends the requested event list. Keep other subscriptions distinct.

`zernflow/app/api/v1/channels/sync/route.ts:122`

```ts
    // Deactivate channels whose Zernio accounts no longer exist
    let deactivated = 0;
    for (const channel of existingChannels ?? []) {
      if (!lateAccountIds.has(channel.late_account_id) && channel.is_active) {
        await supabase
          .from("channels")
          .update({ is_active: false })
          .eq("id", channel.id);
        deactivated++;
      }
```


`zernflow/lib/zernio-webhook.ts:49`

```ts
/** Normalizes a URL to origin+pathname, dropping query string and trailing slash. */
function normalizePath(u: string): string {
  try {
    const parsed = new URL(u);
    return `${parsed.origin}${parsed.pathname.replace(/\/$/, "")}`;
  } catch {
    return u.replace(/\?.*$/, "").replace(/\/$/, "");
  }
}

/** True when two webhook URLs share the same origin+path, ignoring query string. */
function samePath(a: string | undefined, b: string): boolean {
  return a !== undefined && normalizePath(a) === normalizePath(b);
}
```


`zernflow/lib/zernio-webhook.ts:83`

```ts
  const res = await zernio.webhooks.getWebhookSettings();
  const webhooks = (res?.data?.webhooks ?? []) as ZernioWebhook[];
  const mine = webhooks.find((w) => samePath(w.url, url) || w.name === WEBHOOK_NAME);

  if (!mine) {
    await zernio.webhooks.createWebhookSettings({
      body: { name: WEBHOOK_NAME, url, secret: opts.secret, events: opts.events },
    });
    return { action: "created" };
  }
```


`zernflow/lib/zernio-webhook.ts:99`

```ts
  const secretOk = (mine.secret || "") === opts.secret;
  if (mine.url !== url || !eventsOk || !secretOk) {
    await zernio.webhooks.updateWebhookSettings({
      body: { _id: mine._id!, name: WEBHOOK_NAME, url, secret: opts.secret, events: opts.events },
    });
    return { action: "updated" };
  }

  return { action: "unchanged" };
}
```


```mermaid
flowchart TD
    N0_0["Account list"] --> N0_1["Update or insert"] --> N0_2["Deactivate missing accounts"]
    N1_0["Webhook list"] --> N1_1["Find by path or name"] --> N1_2["Create or correct subscription"]
    N2_0["Active channels"] --> N2_1["Newest conversations first"] --> N2_2["One thread per participant"]
```


## Explain an inbox with old messages only

Suppose R8 and R7 belong to the same participant. The importer sees R8 first and skips R7. It requests at most four pages of 50 per channel. It stops early without a next cursor. This cap counts candidate conversations before filtering.

**Key insight** A successful import proves read access. Sync catches registration failures separately. Check the registration log, saved secret and public webhook address before changing a keyword.

`zernflow/app/api/v1/channels/sync/route.ts:140`

```ts
      await ensureWebhookRegistered(zernio, {
        appUrl: process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000",
        secret,
        events: ["message.received", "comment.received"],
      });
    } catch (err) {
      console.error("[channels/sync] webhook auto-registration failed:", err);
    }
```


`zernflow/lib/inbox-sync.ts:14`

```ts
/** Cap per channel: 4 pages x 50 conversations. */
const MAX_PAGES_PER_CHANNEL = 4;
const PAGE_SIZE = 50;
```


`zernflow/lib/inbox-sync.ts:172`

```ts
  for (let page = 0; page < MAX_PAGES_PER_CHANNEL; page++) {
    const res = await zernio.messages.listInboxConversations({
      query: {
        accountId: channel.late_account_id,
        limit: PAGE_SIZE,
        sortOrder: "desc",
        cursor,
      },
    });
```


`zernflow/lib/inbox-sync.ts:184`

```ts
    for (const conv of conversations) {
      if (!conv.id || !conv.participantId) continue;
      // A participant can have several Zernio conversations but the local
      // table is unique on (channel_id, contact_id). sortOrder desc means the
      // first conversation seen per participant is the most recent one; later
      // ones are dropped so they cannot overwrite it.
      if (seenParticipants.has(conv.participantId)) continue;
      seenParticipants.add(conv.participantId);
      if (known.has(conv.id)) continue;
      if (await importConversation({ supabase, workspaceId, channel, conv })) {
        imported++;
      }
    }

    const pagination = res.data?.pagination;
    if (!pagination?.hasMore || !pagination.nextCursor) break;
    cursor = pagination.nextCursor;
```

## Distinguish an excluded platform from a failed write

The account list can include TikTok or YouTube. Sync skips accounts outside the supported list. A skipped account never reaches the insert. Check the skipped and failed arrays separately.

`zernflow/lib/platforms.ts:6`

```ts
export const PLATFORMS = [
  "instagram",
  "facebook",
  "whatsapp",
  "twitter",
  "telegram",
  "bluesky",
  "reddit",
] as const;
```


`zernflow/app/api/v1/channels/sync/route.ts:71`

```ts
    for (const account of lateAccounts) {
      if (!account._id) continue;
      // A Zernio key also carries accounts we can't drive (TikTok, YouTube,
      // ads accounts...). Inserting those hit the channels platform check
      // constraint and, since the error was discarded, vanished silently.
      if (!isSupportedPlatform(account.platform)) {
        if (account.platform) skipped.push(account.platform);
        continue;
      }
      const acc = account as typeof account & { profilePicture?: string };
```

## Connect registration to the first sender lookup

EnsureWebhookOptions carries the base address, secret and list of WebhookEvent values. EnsureWebhookResult reports created, updated or unchanged. getOrCreateWorkspaceWebhookSecret reads the workspace first. On a miss, generateWebhookSecret makes 32 random bytes. The helper awaits the update but ignores its returned error. A returned secret alone cannot establish that a future request will find it through ChannelSecretRef.

BackfillChannel links a local channel to a remote account. Both the importer and receiver use upsertContactForSender. For a new sender it inserts a contact and then a mapping. The mapping insert has no returned error check. A contact without its mapping can cause a later lookup to miss the original identifier.


`zernflow/lib/zernio-webhook.ts:18`

```ts
export type WebhookEvent = "message.received" | "comment.received";

export interface EnsureWebhookOptions {
  /** Public base URL of this Zernflow deployment (e.g. NEXT_PUBLIC_APP_URL). */
  appUrl: string;
  /** Workspace-level HMAC secret used to verify webhook signatures. */
  secret: string;
  /** Events to subscribe to (at least one). */
  events: WebhookEvent[];
}

export interface EnsureWebhookResult {
  action: "created" | "updated" | "unchanged";
}
```



`zernflow/lib/zernio-webhook.ts:111`

```ts
export function generateWebhookSecret(): string {
  return randomBytes(32).toString("hex");
}

/**
 * Returns the workspace's webhook secret, generating and persisting one the first
 * time it is needed. The same secret is used both to register the webhook in Zernio
 * and to verify inbound signatures, so it must be stable per workspace.
 */
export async function getOrCreateWorkspaceWebhookSecret(
  supabase: SupabaseClient,
  workspaceId: string,
): Promise<string> {
  const { data } = await supabase
    .from("workspaces")
    .select("webhook_secret")
    .eq("id", workspaceId)
    .single();

  const existing = (data as { webhook_secret?: string | null } | null)?.webhook_secret;
  if (existing) return existing;

  const secret = generateWebhookSecret();
  await supabase.from("workspaces").update({ webhook_secret: secret }).eq("id", workspaceId);
  return secret;
}
```



`zernflow/lib/zernio-webhook.ts:156`

```ts
export interface ChannelSecretRef {
  workspace_id: string;
  webhook_secret?: string | null;
}
```



`zernflow/lib/inbox-sync.ts:18`

```ts
export interface BackfillChannel {
  id: string;
  late_account_id: string;
  platform: string;
}
```



`zernflow/lib/inbox-sync.ts:45`

```ts
export async function upsertContactForSender({
  supabase,
  channel,
  senderId,
  senderName,
  senderPicture,
  senderUsername,
  interactionAt,
  stampExisting = true,
}: {
  supabase: SupabaseClient;
  channel: { id: string; workspace_id: string };
  senderId: string;
  senderName: string;
  senderPicture: string | null;
  senderUsername?: string | null;
  interactionAt: string;
  stampExisting?: boolean;
```



`zernflow/lib/inbox-sync.ts:81`

```ts
  const { data: newContact } = await supabase
    .from("contacts")
    .insert({
      workspace_id: channel.workspace_id,
      display_name: senderName,
      avatar_url: senderPicture,
      last_interaction_at: interactionAt,
    })
    .select("id")
    .single();

  if (!newContact) return null;

  await supabase.from("contact_channels").insert({
    contact_id: newContact.id,
    channel_id: channel.id,
    platform_sender_id: senderId,
    platform_username: senderUsername ?? null,
  });

  await supabase.from("analytics_events").insert({
```

## Distinguish disconnect from a missing account

Omission from the remote list can deactivate a row. The explicit DELETE route instead verifies workspace ownership and tries to disconnect the account if it has a key. A returned 404 error is tolerated. A thrown exception reaches a separate 502 branch. The exact path depends on how the installed client represents the remote failure.

Local deletion follows the remote attempt. An error during deletion can leave a disconnected remote account and a local row. Without a saved key the route skips the remote call. Migration 00013 makes channel deletion cascade to sequence enrollments.


`zernflow/app/api/v1/channels/[channelId]/route.ts:39`

```ts
  const { data: channel } = await supabase
    .from("channels")
    .select("id, late_account_id")
    .eq("id", channelId)
    .eq("workspace_id", workspace.id)
    .single();

  if (!channel)
    return NextResponse.json({ error: "Channel not found" }, { status: 404 });

  if (workspace.late_api_key_encrypted) {
    const zernio = createZernioClient(workspace.late_api_key_encrypted);
    try {
      const res = await zernio.accounts.deleteAccount({
        path: { accountId: channel.late_account_id },
      });
      // A 404 means the account is already gone from Zernio; that's fine.
      if (res.error && res.response?.status !== 404) {
        return NextResponse.json(
          { error: `Failed to disconnect on Zernio: ${JSON.stringify(res.error)}` },
          { status: 502 }
        );
      }
    } catch (error) {
      console.error("Failed to disconnect Zernio account:", error);
      return NextResponse.json(
        { error: `Failed to disconnect on Zernio: ${error instanceof Error ? error.message : String(error)}` },
        { status: 502 }
      );
    }
  }

  const { error } = await supabase
    .from("channels")
    .delete()
    .eq("id", channelId)
    .eq("workspace_id", workspace.id);

  if (error)
    return NextResponse.json({ error: error.message }, { status: 500 });

  return NextResponse.json({ ok: true });
```



`zernflow/supabase/migrations/00013_sequence_enrollments_channel_cascade.sql:1`

```sql
-- sequence_enrollments.channel_id was declared without an ON DELETE action
-- (00005_sequences.sql), so deleting a channel with enrollments failed with a
-- 23503 FK violation. Every other channel FK cascades (or sets null); align
-- this one so channel deletion works.
ALTER TABLE sequence_enrollments
  DROP CONSTRAINT sequence_enrollments_channel_id_fkey,
  ADD CONSTRAINT sequence_enrollments_channel_id_fkey
    FOREIGN KEY (channel_id) REFERENCES channels(id) ON DELETE CASCADE;
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Separate browser actions, service work and remote calls](01-architecture.md)

Next · [Turn a canvas into a rule the matcher can find](03-publishing.md)
