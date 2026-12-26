# Local route reference

These handlers live inside the ZernFlow deployment. Paths with square brackets accept a resource identifier. Each entry lists the data stores, remote calls and literal error responses in the handler. Shared helpers can add checks.

**Key insight** A local route can read Supabase without making a Zernio request. Use the calls below to distinguish local changes from remote writes.

```mermaid
flowchart TD
    N0_0["Dashboard"] --> N0_1["Session route"] --> N0_2["Local data or external call"]
```


```mermaid
flowchart TD
    N0_0["Worker"] --> N0_1["Cron handler"] --> N0_2["Scheduled state"]
    N1_0["Provider"] --> N1_1["Webhook"] --> N1_2["Deferred processor"]
```

## GET /api/cron/jobs

```text
Tables    webhook_events, scheduled_jobs, flow_sessions, broadcast_recipients, workspaces, conversations, broadcasts
Zernio    messages.sendInboxMessage
Query    key
Response codes    401, 500
Errors    Unauthorized, Failed to fetch jobs
```


`zernflow/app/api/cron/jobs/route.ts:36`

```ts
export async function GET(request: NextRequest) {
  // Simple auth via query param or header
  const cronSecret = process.env.CRON_SECRET;
  const providedSecret =
    request.nextUrl.searchParams.get("key") ||
    request.headers.get("authorization")?.replace("Bearer ", "");

  if (!cronSecret || providedSecret !== cronSecret) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const supabase = await createServiceClient();

  // Prune the webhook idempotency ledger; ids only matter for Zernio's retry
```

## GET /api/cron/sequences

```text
Query    key
Response codes    401, 500
Errors    Unauthorized, Internal error
```


`zernflow/app/api/cron/sequences/route.ts:9`

```ts
export async function GET(request: NextRequest) {
  const cronSecret = process.env.CRON_SECRET;
  const providedSecret =
    request.nextUrl.searchParams.get("key") ||
    request.headers.get("authorization")?.replace("Bearer ", "");

  if (!cronSecret || providedSecret !== cronSecret) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  try {
    const result = await processSequenceSteps();
    return NextResponse.json(result);
  } catch (err) {
```

## POST /api/v1/broadcasts/[broadcastId]/send

```text
Tables    workspace_members, broadcasts, contact_channels, broadcast_recipients, contacts, tags, contact_tags, channels, custom_field_definitions, contact_custom_fields
Response codes    401, 404, 400, 500
Errors    Unauthorized, No workspace, Broadcast not found, Message content is required. Set message_content.text on the broadcast., No contacts match the segment filter, No contacts have active channel connections, Failed to create broadcast recipients
```


`zernflow/app/api/v1/broadcasts/[broadcastId]/send/route.ts:29`

```ts
export async function POST(
  request: NextRequest,
  { params }: { params: Promise<{ broadcastId: string }> }
) {
  const { broadcastId } = await params;
  const supabase = await createClient();

  // Auth check
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }
```

## GET /api/v1/broadcasts

```text
Tables    workspace_members, broadcasts
Response codes    401, 404, 500
Errors    Unauthorized, No workspace
```


`zernflow/app/api/v1/broadcasts/route.ts:4`

```ts
export async function GET() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();
```

## POST /api/v1/broadcasts

```text
Tables    workspace_members, broadcasts
Response codes    401, 404, 500, 201
Errors    Unauthorized, No workspace
```


`zernflow/app/api/v1/broadcasts/route.ts:31`

```ts
export async function POST(request: NextRequest) {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();
```

## DELETE /api/v1/channels/[channelId]

```text
Tables    channels
Zernio    accounts.deleteAccount
Response codes    401, 404, 502, 500
Errors    Unauthorized, Channel not found
```


`zernflow/app/api/v1/channels/[channelId]/route.ts:29`

```ts
export async function DELETE(
  _request: NextRequest,
  { params }: { params: Promise<{ channelId: string }> }
) {
  const { channelId } = await params;
  const supabase = await createClient();
  const workspace = await getWorkspace(supabase);
  if (!workspace)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: channel } = await supabase
    .from("channels")
    .select("id, late_account_id")
    .eq("id", channelId)
```

## POST /api/v1/channels/connect

```text
Zernio    profiles.listProfiles, connect.getConnectUrl
Response codes    401, 400, 500
Errors    Unauthorized, Zernio API key not configured. Go to Settings first., No Zernio profiles found. Create one in your Zernio dashboard first., Failed to get connect URL
Body fields    platform
```


`zernflow/app/api/v1/channels/connect/route.ts:30`

```ts
export async function POST(request: NextRequest) {
  const supabase = await createClient();
  const workspace = await getWorkspace(supabase);
  if (!workspace)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  if (!workspace.late_api_key_encrypted) {
    return NextResponse.json(
      { error: "Zernio API key not configured. Go to Settings first." },
      { status: 400 }
    );
  }

  const { platform } = await request.json();
```

## GET /api/v1/channels

```text
Tables    channels
Response codes    401, 500
Errors    Unauthorized
```


`zernflow/app/api/v1/channels/route.ts:21`

```ts
export async function GET() {
  const supabase = await createClient();
  const workspace = await getWorkspace(supabase);
  if (!workspace)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: channels, error } = await supabase
    .from("channels")
    .select("*")
    .eq("workspace_id", workspace.id)
    .order("created_at", { ascending: false });

  if (error)
    return NextResponse.json({ error: error.message }, { status: 500 });
```

## POST /api/v1/channels/sync

```text
Tables    channels
Zernio    accounts.listAccounts
Response codes    401, 400, 500
Errors    Unauthorized, Zernio API key not configured. Go to Settings first.
```


`zernflow/app/api/v1/channels/sync/route.ts:35`

```ts
export async function POST() {
  const supabase = await createClient();
  const workspace = await getWorkspace(supabase);
  if (!workspace)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  if (!workspace.late_api_key_encrypted) {
    return NextResponse.json(
      { error: "Zernio API key not configured. Go to Settings first." },
      { status: 400 }
    );
  }

  const zernio = createZernioClient(workspace.late_api_key_encrypted);
```

## POST /api/v1/channels/test-key

```text
Tables    workspaces, channels
Zernio    accounts.listAccounts
Response codes    400, 500
Errors    apiKey is required
Body fields    apiKey, workspaceId
```


`zernflow/app/api/v1/channels/test-key/route.ts:16`

```ts
export async function POST(request: NextRequest) {
  const body = await request.json();
  const { apiKey, workspaceId } = body;

  if (!apiKey || typeof apiKey !== "string") {
    return NextResponse.json(
      { error: "apiKey is required" },
      { status: 400 }
    );
  }

  // Validate the key by listing accounts
  let accounts: Array<{ _id?: string; platform?: string; username?: string; displayName?: string; profilePicture?: string }>;
  try {
```

## GET /api/v1/contacts

```text
Tables    workspace_members, contacts
Query    search, tag, subscribed, limit, offset
Response codes    401, 404, 500
Errors    Unauthorized, No workspace
```


`zernflow/app/api/v1/contacts/route.ts:4`

```ts
export async function GET(request: NextRequest) {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();
```

## POST /api/v1/flows/[flowId]/publish

```text
Tables    workspace_members, flows, flow_versions, triggers
Response codes    401, 404
Errors    Unauthorized, No workspace
```


`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:5`

```ts
export async function POST(
  _request: NextRequest,
  { params }: { params: Promise<{ flowId: string }> }
) {
  const { flowId } = await params;
  const supabase = await createClient();

  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: membership } = await supabase
```

## GET /api/v1/flows/[flowId]

```text
Tables    flows
Response codes    401, 404
Errors    Unauthorized, Flow not found
```


`zernflow/app/api/v1/flows/[flowId]/route.ts:20`

```ts
export async function GET(
  _request: NextRequest,
  { params }: { params: Promise<{ flowId: string }> }
) {
  const { flowId } = await params;
  const supabase = await createClient();
  const workspaceId = await getWorkspaceId(supabase);
  if (!workspaceId)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: flow, error } = await supabase
    .from("flows")
    .select("*, triggers(*)")
    .eq("id", flowId)
```

## PUT /api/v1/flows/[flowId]

```text
Tables    flows
Response codes    401, 500
Errors    Unauthorized
```


`zernflow/app/api/v1/flows/[flowId]/route.ts:43`

```ts
export async function PUT(
  request: NextRequest,
  { params }: { params: Promise<{ flowId: string }> }
) {
  const { flowId } = await params;
  const supabase = await createClient();
  const workspaceId = await getWorkspaceId(supabase);
  if (!workspaceId)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const body = await request.json();

  const update: Record<string, unknown> = {};
  if (body.name !== undefined) update.name = body.name;
```

## DELETE /api/v1/flows/[flowId]

```text
Tables    flows
Response codes    401, 500
Errors    Unauthorized
```


`zernflow/app/api/v1/flows/[flowId]/route.ts:76`

```ts
export async function DELETE(
  _request: NextRequest,
  { params }: { params: Promise<{ flowId: string }> }
) {
  const { flowId } = await params;
  const supabase = await createClient();
  const workspaceId = await getWorkspaceId(supabase);
  if (!workspaceId)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { error } = await supabase
    .from("flows")
    .delete()
    .eq("id", flowId)
```

## POST /api/v1/flows/[flowId]/versions/[versionId]/restore

```text
Tables    workspace_members, flow_versions, flows
Response codes    401, 404, 500
Errors    Unauthorized, No workspace, Version not found
```


`zernflow/app/api/v1/flows/[flowId]/versions/[versionId]/restore/route.ts:4`

```ts
export async function POST(
  _request: NextRequest,
  { params }: { params: Promise<{ flowId: string; versionId: string }> }
) {
  const { flowId, versionId } = await params;
  const supabase = await createClient();

  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  // Verify user has access
```

## GET /api/v1/flows/[flowId]/versions

```text
Tables    flow_versions
Response codes    401, 500
Errors    Unauthorized
```


`zernflow/app/api/v1/flows/[flowId]/versions/route.ts:4`

```ts
export async function GET(
  _request: NextRequest,
  { params }: { params: Promise<{ flowId: string }> }
) {
  const { flowId } = await params;
  const supabase = await createClient();

  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user)
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: versions, error } = await supabase
```

## GET /api/v1/flows

```text
Tables    workspace_members, flows
Response codes    401, 404, 500
Errors    Unauthorized, No workspace
```


`zernflow/app/api/v1/flows/route.ts:4`

```ts
export async function GET() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();
```

## POST /api/v1/flows

```text
Tables    workspace_members, flows
Response codes    401, 404, 500, 201
Errors    Unauthorized, No workspace
```


`zernflow/app/api/v1/flows/route.ts:31`

```ts
export async function POST(request: NextRequest) {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();
```

## GET /api/v1/messages

```text
Tables    conversations, workspaces
Zernio    messages.getInboxConversationMessages
Query    conversationId
Response codes    401, 400, 404, 500
Errors    Unauthorized, conversationId required, Conversation not found or missing Zernio ID, API key not configured, Channel not found, Failed to fetch messages
```


`zernflow/app/api/v1/messages/route.ts:11`

```ts
export async function GET(request: NextRequest) {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const conversationId = request.nextUrl.searchParams.get("conversationId");
  if (!conversationId) {
    return NextResponse.json({ error: "conversationId required" }, { status: 400 });
  }

  // Look up the Zernio conversation ID and workspace API key
  const { data: conversation } = await supabase
```

## POST /api/v1/messages

```text
Tables    conversations, workspaces
Zernio    messages.sendInboxMessage
Response codes    401, 400, 404, 201, 500
Errors    Unauthorized, conversationId and text required, Conversation not found, No Zernio conversation ID linked to this conversation, Channel not found or missing Zernio account ID, API key not configured
Body fields    conversationId, text
```


`zernflow/app/api/v1/messages/route.ts:96`

```ts
export async function POST(request: NextRequest) {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const body = await request.json();
  const { conversationId, text } = body;

  if (!conversationId || !text) {
    return NextResponse.json(
      { error: "conversationId and text required" },
      { status: 400 }
```

## POST /api/webhooks/late

```text
Tables    webhook_events, channels, conversations, workspaces, contacts
Response codes    500, 400, 404, 401
Errors    Invalid JSON, Channel not found, Invalid signature
```


`zernflow/app/api/webhooks/late/route.ts:80`

```ts
export async function POST(request: NextRequest) {
  try {
    return await handleWebhook(request);
  } catch (err) {
    console.error("Webhook handler error:", err);
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "Internal server error" },
      { status: 500 }
    );
  }
}

/**
 * Claim an event id for processing. Returns false when another delivery of the
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Compare the two requests and diagnose missing replies](13-data-flow.md)

Next · [Read the flow data model](15-types.md)
