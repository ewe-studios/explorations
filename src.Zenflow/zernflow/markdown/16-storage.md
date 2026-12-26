# Read the database in migration order

Each table definition below shows the initial columns and constraints. Later changes appear in migration order. Read these changes before treating an original constraint as current.

**Key insight** The event ledger uses the event identifier as its primary key. Conversation identity instead combines channel and contact. These keys suppress different kinds of duplicates.

```mermaid
flowchart TD
    N0_0["Workspace"] --> N0_1["Channel"] --> N0_2["Contact mapping"] --> N0_3["Conversation"] --> N0_4["Message"]
```


```mermaid
flowchart TD
    N0_0["Flow"] --> N0_1["Trigger"] --> N0_2["Session"]
    N1_0["Broadcast"] --> N1_1["Recipient"] --> N1_2["Scheduled job"]
    N2_0["Sequence"] --> N2_1["Enrollment"]
```

## 00001 initial schema


`zernflow/supabase/migrations/00001_initial_schema.sql:7`

```sql
create table workspaces (
  id uuid primary key default uuid_generate_v4(),
  name text not null,
  slug text not null unique,
  late_api_key_encrypted text,
  global_keywords jsonb default '[]'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:17`

```sql
create table workspace_members (
  workspace_id uuid not null references workspaces(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  role text not null default 'owner',
  created_at timestamptz not null default now(),
  primary key (workspace_id, user_id)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:25`

```sql
create index idx_workspace_members_user on workspace_members(user_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:30`

```sql
create table channels (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  platform text not null check (platform in ('facebook', 'instagram', 'twitter', 'telegram', 'bluesky', 'reddit')),
  late_account_id text not null,
  username text,
  display_name text,
  profile_picture text,
  webhook_id text,
  webhook_secret text,
  is_active boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (workspace_id, late_account_id)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:46`

```sql
create index idx_channels_workspace on channels(workspace_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:51`

```sql
create table contacts (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  display_name text,
  email text,
  avatar_url text,
  is_subscribed boolean not null default true,
  last_interaction_at timestamptz,
  metadata jsonb default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:64`

```sql
create index idx_contacts_workspace on contacts(workspace_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:65`

```sql
create index idx_contacts_last_interaction on contacts(workspace_id, last_interaction_at desc);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:67`

```sql
create table contact_channels (
  id uuid primary key default uuid_generate_v4(),
  contact_id uuid not null references contacts(id) on delete cascade,
  channel_id uuid not null references channels(id) on delete cascade,
  platform_sender_id text not null,
  platform_username text,
  created_at timestamptz not null default now(),
  unique (channel_id, platform_sender_id)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:77`

```sql
create index idx_contact_channels_contact on contact_channels(contact_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:79`

```sql
create table tags (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  name text not null,
  color text default '#6366f1',
  created_at timestamptz not null default now(),
  unique (workspace_id, name)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:88`

```sql
create table contact_tags (
  contact_id uuid not null references contacts(id) on delete cascade,
  tag_id uuid not null references tags(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (contact_id, tag_id)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:95`

```sql
create table custom_field_definitions (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  name text not null,
  slug text not null,
  type text not null default 'text' check (type in ('text', 'number', 'boolean', 'date', 'url', 'email')),
  created_at timestamptz not null default now(),
  unique (workspace_id, slug)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:105`

```sql
create table contact_custom_fields (
  contact_id uuid not null references contacts(id) on delete cascade,
  field_id uuid not null references custom_field_definitions(id) on delete cascade,
  value text not null,
  updated_at timestamptz not null default now(),
  primary key (contact_id, field_id)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:116`

```sql
create table flows (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  name text not null,
  description text,
  status text not null default 'draft' check (status in ('draft', 'published', 'archived')),
  nodes jsonb not null default '[]'::jsonb,
  edges jsonb not null default '[]'::jsonb,
  viewport jsonb,
  version integer not null default 1,
  published_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:131`

```sql
create index idx_flows_workspace on flows(workspace_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:132`

```sql
create index idx_flows_status on flows(workspace_id, status);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:134`

```sql
create table triggers (
  id uuid primary key default uuid_generate_v4(),
  flow_id uuid not null references flows(id) on delete cascade,
  channel_id uuid references channels(id) on delete set null,
  type text not null check (type in ('keyword', 'postback', 'quick_reply', 'welcome', 'default', 'comment_keyword')),
  config jsonb not null default '{}'::jsonb,
  priority integer not null default 0,
  is_active boolean not null default true,
  created_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:145`

```sql
create index idx_triggers_channel_type on triggers(channel_id, type, is_active);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:146`

```sql
create index idx_triggers_flow on triggers(flow_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:148`

```sql
create table flow_sessions (
  id uuid primary key default uuid_generate_v4(),
  contact_id uuid not null references contacts(id) on delete cascade,
  flow_id uuid not null references flows(id) on delete cascade,
  channel_id uuid not null references channels(id) on delete cascade,
  status text not null default 'active' check (status in ('active', 'completed', 'expired', 'cancelled')),
  current_node_id text,
  variables jsonb not null default '{}'::jsonb,
  flow_stack jsonb not null default '[]'::jsonb,
  waiting_until timestamptz,
  waiting_for_input boolean not null default false,
  human_takeover_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:164`

```sql
create index idx_flow_sessions_contact_active on flow_sessions(contact_id, channel_id) where status = 'active';
```


`zernflow/supabase/migrations/00001_initial_schema.sql:169`

```sql
create table conversations (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  channel_id uuid not null references channels(id) on delete cascade,
  contact_id uuid not null references contacts(id) on delete cascade,
  late_conversation_id text,
  platform text not null,
  status text not null default 'open' check (status in ('open', 'closed', 'snoozed')),
  assigned_to uuid references auth.users(id) on delete set null,
  last_message_at timestamptz,
  last_message_preview text,
  unread_count integer not null default 0,
  is_automation_paused boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (channel_id, contact_id)
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:187`

```sql
create index idx_conversations_workspace on conversations(workspace_id, last_message_at desc);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:188`

```sql
create index idx_conversations_status on conversations(workspace_id, status);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:190`

```sql
create table messages (
  id uuid primary key default uuid_generate_v4(),
  conversation_id uuid not null references conversations(id) on delete cascade,
  direction text not null check (direction in ('inbound', 'outbound')),
  text text,
  attachments jsonb,
  quick_reply_payload text,
  postback_payload text,
  callback_data text,
  platform_message_id text,
  sent_by_flow_id uuid references flows(id) on delete set null,
  sent_by_node_id text,
  sent_by_user_id uuid references auth.users(id) on delete set null,
  status text not null default 'sent' check (status in ('pending', 'sent', 'delivered', 'failed')),
  created_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:207`

```sql
create index idx_messages_conversation on messages(conversation_id, created_at);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:212`

```sql
create table broadcasts (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  name text not null,
  status text not null default 'draft' check (status in ('draft', 'scheduled', 'sending', 'completed', 'cancelled')),
  message_content jsonb not null default '{}'::jsonb,
  segment_filter jsonb,
  scheduled_for timestamptz,
  total_recipients integer not null default 0,
  sent integer not null default 0,
  delivered integer not null default 0,
  failed integer not null default 0,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:228`

```sql
create index idx_broadcasts_workspace on broadcasts(workspace_id);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:230`

```sql
create table broadcast_recipients (
  id uuid primary key default uuid_generate_v4(),
  broadcast_id uuid not null references broadcasts(id) on delete cascade,
  contact_id uuid not null references contacts(id) on delete cascade,
  channel_id uuid not null references channels(id) on delete cascade,
  status text not null default 'pending',
  sent_at timestamptz,
  error_message text
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:240`

```sql
create index idx_broadcast_recipients_broadcast on broadcast_recipients(broadcast_id, status);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:245`

```sql
create table scheduled_jobs (
  id uuid primary key default uuid_generate_v4(),
  type text not null,
  payload jsonb not null default '{}'::jsonb,
  run_at timestamptz not null,
  status text not null default 'pending' check (status in ('pending', 'processing', 'completed', 'failed')),
  attempts integer not null default 0,
  last_error text,
  created_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:256`

```sql
create index idx_scheduled_jobs_pending on scheduled_jobs(run_at) where status = 'pending';
```


`zernflow/supabase/migrations/00001_initial_schema.sql:258`

```sql
create table analytics_events (
  id uuid primary key default uuid_generate_v4(),
  workspace_id uuid not null references workspaces(id) on delete cascade,
  flow_id uuid references flows(id) on delete set null,
  contact_id uuid references contacts(id) on delete set null,
  event_type text not null,
  metadata jsonb,
  created_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:268`

```sql
create index idx_analytics_workspace on analytics_events(workspace_id, created_at desc);
```


`zernflow/supabase/migrations/00001_initial_schema.sql:269`

```sql
create index idx_analytics_flow on analytics_events(flow_id, created_at desc);
```

## 00002 rls policies


`zernflow/supabase/migrations/00002_rls_policies.sql:21`

```sql
alter table workspaces enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:23`

```sql
create policy "Users can view their workspaces"
  on workspaces for select
  using (is_workspace_member(id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:27`

```sql
create policy "Users can update their workspaces"
  on workspaces for update
  using (is_workspace_member(id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:34`

```sql
alter table workspace_members enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:38`

```sql
create policy "Members can view their workspace memberships"
  on workspace_members for select
  using (user_id = auth.uid());
```


`zernflow/supabase/migrations/00002_rls_policies.sql:42`

```sql
create policy "Owners can insert members"
  on workspace_members for insert
  with check (
    exists (
      select 1 from workspace_members wm
      where wm.workspace_id = workspace_members.workspace_id
        and wm.user_id = auth.uid()
        and wm.role = 'owner'
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:53`

```sql
create policy "Owners can update members"
  on workspace_members for update
  using (
    exists (
      select 1 from workspace_members wm
      where wm.workspace_id = workspace_members.workspace_id
        and wm.user_id = auth.uid()
        and wm.role = 'owner'
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:64`

```sql
create policy "Owners can delete members"
  on workspace_members for delete
  using (
    exists (
      select 1 from workspace_members wm
      where wm.workspace_id = workspace_members.workspace_id
        and wm.user_id = auth.uid()
        and wm.role = 'owner'
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:78`

```sql
alter table channels enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:80`

```sql
create policy "Users can view channels in their workspaces"
  on channels for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:84`

```sql
create policy "Users can manage channels in their workspaces"
  on channels for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:91`

```sql
alter table contacts enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:93`

```sql
create policy "Users can view contacts in their workspaces"
  on contacts for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:97`

```sql
create policy "Users can manage contacts in their workspaces"
  on contacts for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:104`

```sql
alter table contact_channels enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:106`

```sql
create policy "Users can view contact channels via contact"
  on contact_channels for select
  using (
    exists (
      select 1 from contacts c
      where c.id = contact_channels.contact_id
        and is_workspace_member(c.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:116`

```sql
create policy "Users can manage contact channels"
  on contact_channels for all
  using (
    exists (
      select 1 from contacts c
      where c.id = contact_channels.contact_id
        and is_workspace_member(c.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:129`

```sql
alter table tags enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:131`

```sql
create policy "Users can view tags in their workspaces"
  on tags for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:135`

```sql
create policy "Users can manage tags in their workspaces"
  on tags for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:142`

```sql
alter table contact_tags enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:144`

```sql
create policy "Users can view contact tags"
  on contact_tags for select
  using (
    exists (
      select 1 from contacts c
      where c.id = contact_tags.contact_id
        and is_workspace_member(c.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:154`

```sql
create policy "Users can manage contact tags"
  on contact_tags for all
  using (
    exists (
      select 1 from contacts c
      where c.id = contact_tags.contact_id
        and is_workspace_member(c.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:167`

```sql
alter table custom_field_definitions enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:169`

```sql
create policy "Users can view custom fields in their workspaces"
  on custom_field_definitions for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:173`

```sql
create policy "Users can manage custom fields in their workspaces"
  on custom_field_definitions for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:180`

```sql
alter table contact_custom_fields enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:182`

```sql
create policy "Users can view contact custom fields"
  on contact_custom_fields for select
  using (
    exists (
      select 1 from contacts c
      join contact_custom_fields ccf on ccf.contact_id = c.id
      where c.id = contact_custom_fields.contact_id
        and is_workspace_member(c.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:193`

```sql
create policy "Users can manage contact custom fields"
  on contact_custom_fields for all
  using (
    exists (
      select 1 from contacts c
      where c.id = contact_custom_fields.contact_id
        and is_workspace_member(c.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:206`

```sql
alter table flows enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:208`

```sql
create policy "Users can view flows in their workspaces"
  on flows for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:212`

```sql
create policy "Users can manage flows in their workspaces"
  on flows for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:219`

```sql
alter table triggers enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:221`

```sql
create policy "Users can view triggers via flow"
  on triggers for select
  using (
    exists (
      select 1 from flows f
      where f.id = triggers.flow_id
        and is_workspace_member(f.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:231`

```sql
create policy "Users can manage triggers via flow"
  on triggers for all
  using (
    exists (
      select 1 from flows f
      where f.id = triggers.flow_id
        and is_workspace_member(f.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:244`

```sql
alter table flow_sessions enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:246`

```sql
create policy "Users can view flow sessions via flow"
  on flow_sessions for select
  using (
    exists (
      select 1 from flows f
      where f.id = flow_sessions.flow_id
        and is_workspace_member(f.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:259`

```sql
alter table conversations enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:261`

```sql
create policy "Users can view conversations in their workspaces"
  on conversations for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:265`

```sql
create policy "Users can manage conversations in their workspaces"
  on conversations for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:272`

```sql
alter table messages enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:274`

```sql
create policy "Users can view messages via conversation"
  on messages for select
  using (
    exists (
      select 1 from conversations conv
      where conv.id = messages.conversation_id
        and is_workspace_member(conv.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:284`

```sql
create policy "Users can insert messages via conversation"
  on messages for insert
  with check (
    exists (
      select 1 from conversations conv
      where conv.id = messages.conversation_id
        and is_workspace_member(conv.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:297`

```sql
alter table broadcasts enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:299`

```sql
create policy "Users can view broadcasts in their workspaces"
  on broadcasts for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:303`

```sql
create policy "Users can manage broadcasts in their workspaces"
  on broadcasts for all
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:310`

```sql
alter table broadcast_recipients enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:312`

```sql
create policy "Users can view broadcast recipients"
  on broadcast_recipients for select
  using (
    exists (
      select 1 from broadcasts b
      where b.id = broadcast_recipients.broadcast_id
        and is_workspace_member(b.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00002_rls_policies.sql:325`

```sql
alter table scheduled_jobs enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:330`

```sql
alter table analytics_events enable row level security;
```


`zernflow/supabase/migrations/00002_rls_policies.sql:332`

```sql
create policy "Users can view analytics in their workspaces"
  on analytics_events for select
  using (is_workspace_member(workspace_id));
```


`zernflow/supabase/migrations/00002_rls_policies.sql:336`

```sql
create policy "Users can insert analytics in their workspaces"
  on analytics_events for insert
  with check (is_workspace_member(workspace_id));
```

## 00003 rpc functions

The database functions change counters in place. The webhook first writes unread_count as 1 in its conversation update. For an existing contact it then calls increment_unread. With both writes successful and no competing updates the result is 2. A repeated event with a new identifier can reset the value again. Do not use this count as an event ledger.

For broadcasts, increment_broadcast_sent increases both sent and delivered. This path records them together when the send call succeeds. The delivered column alone cannot prove an independent delivery receipt.


`zernflow/supabase/migrations/00003_rpc_functions.sql:5`

```sql
-- Increment unread count and update conversation preview
create or replace function increment_unread(conv_id uuid, preview text)
returns void as $$
begin
  update conversations
  set unread_count = unread_count + 1,
      last_message_at = now(),
      last_message_preview = preview,
      status = 'open'
  where id = conv_id;
end;
$$ language plpgsql security definer;

-- Increment broadcast sent counter
create or replace function increment_broadcast_sent(b_id uuid)
returns void as $$
begin
  update broadcasts
  set sent = sent + 1,
      delivered = delivered + 1
  where id = b_id;
end;
$$ language plpgsql security definer;

-- Increment broadcast failed counter
create or replace function increment_broadcast_failed(b_id uuid)
returns void as $$
begin
  update broadcasts
  set failed = failed + 1
  where id = b_id;
end;
$$ language plpgsql security definer;
```


`zernflow/app/api/webhooks/late/route.ts:242`

```ts
        late_conversation_id: conv.id,
        status: "open",
        last_message_at: new Date().toISOString(),
        last_message_preview: preview,
        unread_count: 1,
      },
      { onConflict: "channel_id,contact_id" }
    )
    .select("id, is_automation_paused")
    .single();

  if (!conversation) {
    console.error("Failed to upsert conversation for webhook message");
    return;
  }

  if (contact.existed) {
    await supabase
      .rpc("increment_unread", {
        conv_id: conversation.id,
        preview,
      })
      .then(() => {});
  }
```


`zernflow/app/api/cron/jobs/route.ts:596`

```ts
      try {
        await zernio.messages.sendInboxMessage({
          path: { conversationId: conv.late_conversation_id },
          body: { accountId: channel.late_account_id, message: messageContent?.text || "" },
        });

        await supabase
          .from("broadcast_recipients")
          .update({ status: "sent", sent_at: new Date().toISOString() })
          .eq("id", payload.recipientId);

        // Increment broadcast sent count
        await supabase.rpc("increment_broadcast_sent", {
          b_id: payload.broadcastId,
        });
      } catch (err) {
        await supabase
          .from("broadcast_recipients")
          .update({
            status: "failed",
            error_message: err instanceof Error ? err.message : String(err),
          })
          .eq("id", payload.recipientId);

        await supabase.rpc("increment_broadcast_failed", {
          b_id: payload.broadcastId,
        });
```

## 00004 comment automation


`zernflow/supabase/migrations/00004_comment_automation.sql:6`

```sql
alter table channels
  add column if not exists last_comment_cursor text,
  add column if not exists comment_rules jsonb default '[]'::jsonb;
```


`zernflow/supabase/migrations/00004_comment_automation.sql:11`

```sql
create table if not exists comment_logs (
  id uuid primary key default gen_random_uuid(),
  channel_id uuid not null references channels(id) on delete cascade,
  workspace_id uuid not null references workspaces(id) on delete cascade,
  post_id text, -- Late post ID the comment belongs to
  platform_comment_id text not null,
  author_id text,
  author_name text,
  author_username text,
  comment_text text not null,
  matched_trigger_id uuid references triggers(id) on delete set null,
  dm_sent boolean not null default false,
  reply_sent boolean not null default false,
  error text,
  created_at timestamptz not null default now()
);
```


`zernflow/supabase/migrations/00004_comment_automation.sql:29`

```sql
create index if not exists idx_comment_logs_channel_id on comment_logs(channel_id);
```


`zernflow/supabase/migrations/00004_comment_automation.sql:30`

```sql
create index if not exists idx_comment_logs_workspace_id on comment_logs(workspace_id);
```


`zernflow/supabase/migrations/00004_comment_automation.sql:31`

```sql
create index if not exists idx_comment_logs_platform_comment_id on comment_logs(platform_comment_id);
```


`zernflow/supabase/migrations/00004_comment_automation.sql:32`

```sql
create index if not exists idx_comment_logs_created_at on comment_logs(created_at desc);
```


`zernflow/supabase/migrations/00004_comment_automation.sql:35`

```sql
create unique index if not exists idx_comment_logs_unique_comment
  on comment_logs(channel_id, platform_comment_id);
```


`zernflow/supabase/migrations/00004_comment_automation.sql:39`

```sql
alter table comment_logs enable row level security;
```


`zernflow/supabase/migrations/00004_comment_automation.sql:41`

```sql
create policy "Users can view comment logs in their workspace"
  on comment_logs for select
  using (
    workspace_id in (
      select workspace_id from workspace_members where user_id = auth.uid()
    )
  );
```

## 00005 sequences


`zernflow/supabase/migrations/00005_sequences.sql:2`

```sql
CREATE TABLE IF NOT EXISTS sequences (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  workspace_id UUID NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  description TEXT,
  status TEXT NOT NULL DEFAULT 'draft',
  steps JSONB NOT NULL DEFAULT '[]',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);
```


`zernflow/supabase/migrations/00005_sequences.sql:13`

```sql
ALTER TABLE sequences ENABLE ROW LEVEL SECURITY;
```


`zernflow/supabase/migrations/00005_sequences.sql:15`

```sql
CREATE POLICY "sequences_workspace" ON sequences
  FOR ALL USING (
    workspace_id IN (SELECT workspace_id FROM workspace_members WHERE user_id = auth.uid())
  );
```


`zernflow/supabase/migrations/00005_sequences.sql:20`

```sql
CREATE TABLE IF NOT EXISTS sequence_enrollments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sequence_id UUID NOT NULL REFERENCES sequences(id) ON DELETE CASCADE,
  contact_id UUID NOT NULL REFERENCES contacts(id) ON DELETE CASCADE,
  channel_id UUID NOT NULL REFERENCES channels(id),
  current_step_index INT NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'active',
  enrolled_at TIMESTAMPTZ DEFAULT now(),
  next_step_at TIMESTAMPTZ,
  completed_at TIMESTAMPTZ,
  UNIQUE(sequence_id, contact_id)
);
```


`zernflow/supabase/migrations/00005_sequences.sql:33`

```sql
ALTER TABLE sequence_enrollments ENABLE ROW LEVEL SECURITY;
```


`zernflow/supabase/migrations/00005_sequences.sql:35`

```sql
CREATE POLICY "enrollments_via_sequence" ON sequence_enrollments
  FOR ALL USING (
    sequence_id IN (
      SELECT id FROM sequences WHERE workspace_id IN (
        SELECT workspace_id FROM workspace_members WHERE user_id = auth.uid()
      )
    )
  );
```

## 00006 workspace invites


`zernflow/supabase/migrations/00006_workspace_invites.sql:5`

```sql
CREATE TABLE IF NOT EXISTS workspace_invites (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  workspace_id UUID NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  email TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'member',
  invited_by UUID NOT NULL REFERENCES auth.users(id),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'accepted', 'revoked')),
  created_at TIMESTAMPTZ DEFAULT now(),
  expires_at TIMESTAMPTZ DEFAULT now() + interval '7 days'
);
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:16`

```sql
CREATE INDEX IF NOT EXISTS idx_workspace_invites_workspace ON workspace_invites(workspace_id);
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:17`

```sql
CREATE INDEX IF NOT EXISTS idx_workspace_invites_email ON workspace_invites(email);
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:19`

```sql
ALTER TABLE workspace_invites ENABLE ROW LEVEL SECURITY;
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:22`

```sql
CREATE POLICY "workspace_invites_select" ON workspace_invites
  FOR SELECT USING (
    workspace_id IN (
      SELECT workspace_id FROM workspace_members WHERE user_id = auth.uid()
    )
  );
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:30`

```sql
CREATE POLICY "workspace_invites_insert" ON workspace_invites
  FOR INSERT WITH CHECK (
    workspace_id IN (
      SELECT workspace_id FROM workspace_members WHERE user_id = auth.uid() AND role = 'owner'
    )
  );
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:38`

```sql
CREATE POLICY "workspace_invites_delete" ON workspace_invites
  FOR DELETE USING (
    workspace_id IN (
      SELECT workspace_id FROM workspace_members WHERE user_id = auth.uid() AND role = 'owner'
    )
  );
```


`zernflow/supabase/migrations/00006_workspace_invites.sql:46`

```sql
CREATE POLICY "workspace_invites_update" ON workspace_invites
  FOR UPDATE USING (
    workspace_id IN (
      SELECT workspace_id FROM workspace_members WHERE user_id = auth.uid() AND role = 'owner'
    )
    OR
    -- Allow the invited user to accept their own invite
    email = (SELECT email FROM auth.users WHERE id = auth.uid())
  );
```

## 00007 openai api key


`zernflow/supabase/migrations/00007_openai_api_key.sql:2`

```sql
ALTER TABLE workspaces ADD COLUMN IF NOT EXISTS openai_api_key TEXT;
```

## 00008 ai provider


`zernflow/supabase/migrations/00008_ai_provider.sql:2`

```sql
ALTER TABLE workspaces RENAME COLUMN openai_api_key TO ai_api_key;
```


`zernflow/supabase/migrations/00008_ai_provider.sql:3`

```sql
ALTER TABLE workspaces ADD COLUMN IF NOT EXISTS ai_provider TEXT NOT NULL DEFAULT 'openai';
```

## 00009 fix broadcast rls


`zernflow/supabase/migrations/00009_fix_broadcast_rls.sql:2`

```sql
CREATE POLICY "Users can insert broadcast recipients" ON broadcast_recipients
  FOR INSERT WITH CHECK (
    EXISTS (
      SELECT 1 FROM broadcasts b
      WHERE b.id = broadcast_recipients.broadcast_id
        AND is_workspace_member(b.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00009_fix_broadcast_rls.sql:11`

```sql
CREATE POLICY "Users can update broadcast recipients" ON broadcast_recipients
  FOR UPDATE USING (
    EXISTS (
      SELECT 1 FROM broadcasts b
      WHERE b.id = broadcast_recipients.broadcast_id
        AND is_workspace_member(b.workspace_id)
    )
  );
```


`zernflow/supabase/migrations/00009_fix_broadcast_rls.sql:22`

```sql
CREATE POLICY "Authenticated users can insert jobs" ON scheduled_jobs
  FOR INSERT WITH CHECK (auth.uid() IS NOT NULL);
```


`zernflow/supabase/migrations/00009_fix_broadcast_rls.sql:25`

```sql
CREATE POLICY "Authenticated users can read jobs" ON scheduled_jobs
  FOR SELECT USING (auth.uid() IS NOT NULL);
```


`zernflow/supabase/migrations/00009_fix_broadcast_rls.sql:28`

```sql
CREATE POLICY "Authenticated users can update jobs" ON scheduled_jobs
  FOR UPDATE USING (auth.uid() IS NOT NULL);
```

## 00010 flow versions


`zernflow/supabase/migrations/00010_flow_versions.sql:2`

```sql
create table flow_versions (
  id uuid primary key default uuid_generate_v4(),
  flow_id uuid not null references flows(id) on delete cascade,
  version integer not null,
  nodes jsonb not null,
  edges jsonb not null,
  viewport jsonb,
  name text not null,
  published_by uuid references auth.users(id) on delete set null,
  created_at timestamptz not null default now(),
  unique (flow_id, version)
);
```


`zernflow/supabase/migrations/00010_flow_versions.sql:15`

```sql
create index idx_flow_versions_flow on flow_versions(flow_id, version desc);
```


`zernflow/supabase/migrations/00010_flow_versions.sql:18`

```sql
alter table flow_versions enable row level security;
```


`zernflow/supabase/migrations/00010_flow_versions.sql:20`

```sql
create policy "flow_versions_select" on flow_versions for select
  using (exists (
    select 1 from flows f
    join workspace_members wm on wm.workspace_id = f.workspace_id
    where f.id = flow_versions.flow_id
      and wm.user_id = auth.uid()
  ));
```


`zernflow/supabase/migrations/00010_flow_versions.sql:28`

```sql
create policy "flow_versions_insert" on flow_versions for insert
  with check (exists (
    select 1 from flows f
    join workspace_members wm on wm.workspace_id = f.workspace_id
    where f.id = flow_versions.flow_id
      and wm.user_id = auth.uid()
  ));
```

## 00011 workspace webhook secret


`zernflow/supabase/migrations/00011_workspace_webhook_secret.sql:4`

```sql
ALTER TABLE workspaces ADD COLUMN IF NOT EXISTS webhook_secret TEXT;
```

## 00012 webhook events


`zernflow/supabase/migrations/00012_webhook_events.sql:5`

```sql
CREATE TABLE IF NOT EXISTS webhook_events (
  event_id TEXT PRIMARY KEY,
  received_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```


`zernflow/supabase/migrations/00012_webhook_events.sql:11`

```sql
CREATE INDEX IF NOT EXISTS webhook_events_received_at_idx ON webhook_events (received_at);
```


`zernflow/supabase/migrations/00012_webhook_events.sql:13`

```sql
ALTER TABLE webhook_events ENABLE ROW LEVEL SECURITY;
```

## 00013 sequence enrollments channel cascade


`zernflow/supabase/migrations/00013_sequence_enrollments_channel_cascade.sql:5`

```sql
ALTER TABLE sequence_enrollments
  DROP CONSTRAINT sequence_enrollments_channel_id_fkey,
  ADD CONSTRAINT sequence_enrollments_channel_id_fkey
    FOREIGN KEY (channel_id) REFERENCES channels(id) ON DELETE CASCADE;
```

## 00014 scheduled jobs claimed at


`zernflow/supabase/migrations/00014_scheduled_jobs_claimed_at.sql:5`

```sql
ALTER TABLE scheduled_jobs ADD COLUMN claimed_at timestamptz;
```


`zernflow/supabase/migrations/00014_scheduled_jobs_claimed_at.sql:7`

```sql
CREATE INDEX idx_scheduled_jobs_processing ON scheduled_jobs(claimed_at)
  WHERE status = 'processing';
```

## 00015 backfill claimed at


`zernflow/supabase/migrations/00015_backfill_claimed_at.sql:7`

```sql
UPDATE scheduled_jobs
SET claimed_at = now()
WHERE status = 'processing' AND claimed_at IS NULL;
```

## 00016 whatsapp channel platform


`zernflow/supabase/migrations/00016_whatsapp_channel_platform.sql:4`

```sql
ALTER TABLE channels DROP CONSTRAINT IF EXISTS channels_platform_check;
```


`zernflow/supabase/migrations/00016_whatsapp_channel_platform.sql:6`

```sql
ALTER TABLE channels ADD CONSTRAINT channels_platform_check
  CHECK (platform IN ('facebook', 'instagram', 'twitter', 'telegram', 'bluesky', 'reddit', 'whatsapp'));
```

## 00017 scheduled jobs service role only


`zernflow/supabase/migrations/00017_scheduled_jobs_service_role_only.sql:4`

```sql
DROP POLICY IF EXISTS "Authenticated users can insert jobs" ON scheduled_jobs;
```


`zernflow/supabase/migrations/00017_scheduled_jobs_service_role_only.sql:5`

```sql
DROP POLICY IF EXISTS "Authenticated users can read jobs" ON scheduled_jobs;
```


`zernflow/supabase/migrations/00017_scheduled_jobs_service_role_only.sql:6`

```sql
DROP POLICY IF EXISTS "Authenticated users can update jobs" ON scheduled_jobs;
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Read the flow data model](15-types.md)

Next · [Plan a test without contacting customers](17-verification.md)
