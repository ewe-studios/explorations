# Separate browser actions, service work and remote calls

The same Next.js application accepts three kinds of requests. A person signs in through Supabase. Zernio calls the webhook. A clock calls the scheduled routes. Each path establishes authority differently.

```mermaid
flowchart TD
    N0_0["Browser session"] --> N0_1["Local /api/v1/messages"] --> N0_2["Workspace key"] --> N0_3["Remote /api/v1/inbox"]
    N1_0["Event"] --> N1_1["Webhook route"] --> N1_2["Service client"]
    N2_0["Clock"] --> N2_1["Cron secret"] --> N2_2["Service client"]
```


## Configure each boundary

Set `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` for session access. Keep `SUPABASE_SERVICE_ROLE_KEY` on the server. Service calls must scope their own reads. Set `CRON_SECRET` for the scheduler. Use a public `NEXT_PUBLIC_APP_URL` for callbacks. Enter the Zernio key in workspace settings. The code passes the column value directly to the client. Its name alone cannot establish encryption.

`zernflow/lib/supabase/server.ts:9`

```ts
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      cookies: {
        getAll() {
```


`zernflow/lib/supabase/server.ts:33`

```ts
    process.env.SUPABASE_SERVICE_ROLE_KEY!,
    {
      cookies: {
        getAll() {
```


`zernflow/app/api/cron/jobs/route.ts:38`

```ts
  const cronSecret = process.env.CRON_SECRET;
  const providedSecret =
    request.nextUrl.searchParams.get("key") ||
    request.headers.get("authorization")?.replace("Bearer ", "");

  if (!cronSecret || providedSecret !== cronSecret) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const supabase = await createServiceClient();
```


`zernflow/app/api/v1/messages/route.ts:50`

```ts
  try {
    const zernio = createZernioClient(workspace.late_api_key_encrypted);
    const res = await zernio.messages.getInboxConversationMessages({
      path: { conversationId: conversation.late_conversation_id },
      query: { accountId: channel.late_account_id },
    });
```


## Distinguish two versioned interfaces

The browser sends the local conversation identifier to the app. For history the server puts the account in the query. For sending it puts the account in the body. The Node client constructs the remote request. Both layers use a version number. Only the local layer understands L9.

**Key insight** The lockfile selects version 0.2.519. The adjacent Node checkout declares 0.4.498. Use the latter to study the client design. Verify compatibility before assuming identical behavior.

`zernflow/app/api/v1/messages/route.ts:24`

```ts
  const { data: conversation } = await supabase
    .from("conversations")
    .select("late_conversation_id, workspace_id, channels(late_account_id)")
    .eq("id", conversationId)
    .single();

  if (!conversation?.late_conversation_id) {
    return NextResponse.json({ error: "Conversation not found or missing Zernio ID" }, { status: 404 });
  }
```


`zernflow/app/api/v1/messages/route.ts:148`

```ts
    const zernio = createZernioClient(workspace.late_api_key_encrypted);
    const res = await zernio.messages.sendInboxMessage({
      path: { conversationId: conversation.late_conversation_id },
      body: { accountId: channel.late_account_id, message: text },
    });
```


`zernflow/lib/zernio-client.ts:8`

```ts
import Zernio from "@zernio/node";

export type { Zernio };

export function createZernioClient(apiKey: string): Zernio {
  return new Zernio({ apiKey });
}
```


`zernflow/package-lock.json:3403`

```json
    "node_modules/@zernio/node": {
      "version": "0.2.519",
```


```mermaid
flowchart TD
    N0_0["Editor saves graph"] --> N0_1["Publish writes snapshot"] --> N0_2["Matcher reads triggers"]
    N1_0["Message history request"] --> N1_1["Local conversation lookup"] --> N1_2["Remote conversation request"]
```


## Reproduce a local check

Install the locked packages with `npm ci`. Use the numbered migrations in order on an empty Supabase project. Avoid applying the combined file again. Run `npm test` for the Vitest suite and `npm run dev` for the editor. The platform adapter tests exercise conversion without a live account. A passing unit test leaves registration and actual delivery untested.

`zernflow/package.json:5`

```json
  "scripts": {
    "dev": "next dev --turbopack",
    "build": "next build",
    "start": "next start",
    "lint": "eslint .",
    "test": "vitest run",
    "test:watch": "vitest"
  },
```


`zernflow/lib/flow-engine/platform-adapter.test.ts:10`

```ts
  it("degrades a carousel to numbered text instead of a generic template", () => {
    const adapted = adaptMessage(
      {
        text: "Pick one",
        carousel: {
          elements: [
            { title: "Basic", subtitle: "10/mo", buttons: [{ title: "Buy", type: "url", url: "https://example.com/basic" }] },
```


`zernflow/vercel.json:1`

```json
{
  "crons": [
    {
      "path": "/api/cron/jobs",
      "schedule": "* * * * *"
    },
{
      "path": "/api/cron/sequences",
      "schedule": "* * * * *"
    }
  ]
}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Follow one reply through ZernFlow](00-overview.md)

Next · [Connect an account and prove that events can arrive](02-channels.md)
