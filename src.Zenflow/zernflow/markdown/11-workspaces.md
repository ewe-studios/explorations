# Trace membership from login to a service action

A workspace sets the scope for channels, contacts and automation. The dashboard can select a workspace using a cookie. Some route handlers make their own membership query.

```mermaid
flowchart TD
    N0_0["Authenticated user"] --> N0_1["Workspace cookie"] --> N0_2["Membership check"] --> N0_3["Selected workspace"]
    N1_0["Missing selection"] --> N1_1["First membership"] --> N1_2["Fallback workspace"]
```


## Reproduce a workspace mismatch

Suppose one user belongs to W1 and W2 and selects W2. The dashboard checks the cookie against membership. The publish route requests one membership without using that cookie. If it receives W1, a W2 flow can return 404. Compare the chosen identifier at each boundary before assuming deletion.

`zernflow/lib/workspace.ts:12`

```ts
export const getWorkspace = cache(async () => {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();

  if (!user) redirect("/login");

  const cookieStore = await cookies();
  const selectedId = cookieStore.get(WORKSPACE_COOKIE)?.value;

  // Try cookie workspace first
  if (selectedId) {
    const { data: membership } = await supabase
      .from("workspace_members")
      .select("workspace_id, role, workspaces(*)")
      .eq("user_id", user.id)
      .eq("workspace_id", selectedId)
      .single();

    if (membership?.workspaces) {
      return {
```


`zernflow/lib/workspace.ts:42`

```ts
  // Fallback to first workspace
  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id, role, workspaces(*)")
    .eq("user_id", user.id)
    .limit(1)
    .single();

  if (!membership?.workspaces) redirect("/login");

  return {
    user,
```


`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:18`

```ts
  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();

  if (!membership)
    return NextResponse.json({ error: "No workspace" }, { status: 404 });

  // Get current flow
  const { data: flow, error } = await supabase
    .from("flows")
    .select("*")
    .eq("id", flowId)
    .eq("workspace_id", membership.workspace_id)
    .single();

  if (error || !flow)
    return NextResponse.json(
      { error: error?.message || "Flow not found" },
```


## Trace an invitation

An owner can invite a member or administrator. The creation path checks the workspace, normalizes the address and validates the role. Acceptance checks that the invite exists, is pending, has not expired and matches the signed-in email. It checks existing membership before inserting another row.

`zernflow/lib/actions/team.ts:13`

```ts
  if (workspace.id !== workspaceId) {
    return { error: "Workspace mismatch" };
  }

  // Validate caller is owner
  const { data: membership } = await supabase
    .from("workspace_members")
    .select("role")
    .eq("workspace_id", workspaceId)
    .eq("user_id", user.id)
    .single();

  if (membership?.role !== "owner") {
    return { error: "Only workspace owners can invite members" };
  }

  const trimmedEmail = email.trim().toLowerCase();
  if (!trimmedEmail || !trimmedEmail.includes("@")) {
    return { error: "A valid email address is required" };
  }

  const validRoles = ["member", "admin"];
  if (!validRoles.includes(role)) {
    return { error: "Invalid role. Must be member or admin." };
  }
```


`zernflow/lib/actions/team.ts:133`

```ts
    .from("workspace_invites")
    .select("*")
    .eq("id", inviteId)
    .single();

  if (fetchError || !invite) {
    return { error: "Invite not found" };
  }

  if (invite.status !== "pending") {
    return { error: "This invite is no longer valid" };
  }

  if (new Date(invite.expires_at) < new Date()) {
    return { error: "This invite has expired" };
  }

  // Verify the invite email matches the current user's email
  if (invite.email !== user.email) {
    return { error: "This invite was sent to a different email address" };
  }
```


`zernflow/lib/actions/team.ts:156`

```ts
  const { data: existingMembership } = await serviceClient
    .from("workspace_members")
    .select("workspace_id")
    .eq("workspace_id", invite.workspace_id)
    .eq("user_id", user.id)
    .single();

  if (existingMembership) {
    // Already a member, just mark the invite as accepted
    await serviceClient
      .from("workspace_invites")
      .update({ status: "accepted" })
      .eq("id", inviteId);

    return { ok: true, workspaceId: invite.workspace_id, alreadyMember: true };
  }

  // Insert into workspace_members (service client bypasses owner-only RLS)
  const { error: insertError } = await serviceClient
    .from("workspace_members")
    .insert({
      workspace_id: invite.workspace_id,
      user_id: user.id,
      role: invite.role,
    });

  if (insertError) {
    return { error: insertError.message };
  }

  // Update invite status to accepted
  await serviceClient
    .from("workspace_invites")
```


```mermaid
flowchart TD
    N0_0["Invite"] --> N0_1["Owner and role checks"] --> N0_2["Pending invitation"] --> N0_3["Matching signed-in email"] --> N0_4["Membership"]
    N1_0["Scheduled job"] --> N1_1["Service client"] --> N1_2["Restricted table"]
```


## Read migrations in order

The initial schema gives the tables their shapes. Later migrations change permissions. The broadcast route hands off scheduling to the service client after checking the workspace. Migration 00017 removes authenticated job policies.

**Key insight** Reading one migration in isolation can give the wrong access model. Compare the final policy with the client used by the writer.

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

create index idx_scheduled_jobs_pending on scheduled_jobs(run_at) where status = 'pending';
```


`zernflow/supabase/migrations/00017_scheduled_jobs_service_role_only.sql:1`

```sql
-- scheduled_jobs is service-role only (00002). 00009 added user policies so
-- the broadcast send route could insert with its session client; that route
-- now uses the service client, so the policies go.
DROP POLICY IF EXISTS "Authenticated users can insert jobs" ON scheduled_jobs;
DROP POLICY IF EXISTS "Authenticated users can read jobs" ON scheduled_jobs;
DROP POLICY IF EXISTS "Authenticated users can update jobs" ON scheduled_jobs;
```


`zernflow/app/api/v1/broadcasts/[broadcastId]/send/route.ts:176`

```ts
  // scheduled_jobs is service-role only; the broadcast's workspace was checked above.
  await scheduleBroadcastDelivery(await createServiceClient(), broadcastId, recipientIds);

  return NextResponse.json({
    broadcastId,
    totalRecipients: recipientIds.length,
    status: "sending",
  });
}
```


`zernflow/lib/supabase/server.ts:33`

```ts
    process.env.SUPABASE_SERVICE_ROLE_KEY!,
    {
      cookies: {
        getAll() {
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Explain why a successful simulation can fail in production](10-editor.md)

Next · [Predict which state each action changes](12-actions.md)
