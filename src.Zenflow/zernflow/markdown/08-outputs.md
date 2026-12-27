# Use a service response in the next node

Two actions can write values for later nodes. A web request can store a parsed response. A language model can store generated text. Their error paths differ.

```mermaid
flowchart TD
    N0_0["Request public address"] --> N0_1["Read response"] --> N0_2["Parse object or keep string"] --> N0_3["Save variable"] --> N0_4["Resolve nested field"]
```


## Read a nested value

Set the response variable to `quote`. A body of `{"data":{"cost":12}}` lets the next message use `{{quote.data.cost}}`. The helper checks the protocol and destination. It uses a ten second timeout. It collects response bytes without a response status check here. A server error body can therefore become data. A transport exception logs an error and allows traversal to continue. A missing path leaves the literal token.

`zernflow/lib/flow-engine/engine.ts:761`

```ts
async function executeHttpRequest(
  data: HttpRequestNodeData,
  context: FlowExecutionContext
) {
  try {
    const url = interpolateVariables(data.url, context.variables || {});
    const body = data.body
      ? interpolateVariables(data.body, context.variables || {})
      : undefined;

    const responseData = await requestPublicUrl({
      method: data.method,
      url,
      headers: {
        "Content-Type": "application/json",
        ...data.headers,
      },
      body: data.method !== "GET" ? body : undefined,
    });

    // Store response in variable if configured
    if (data.responseVariable && context.variables) {
      try {
        context.variables[data.responseVariable] = JSON.parse(responseData);
      } catch {
        context.variables[data.responseVariable] = responseData;
      }
    }
  } catch (error) {
    console.error("HTTP request failed:", error);
  }
}
```


`zernflow/lib/flow-engine/request-public-url.ts:68`

```ts
  const target = new URL(url);
  if (target.protocol !== "http:" && target.protocol !== "https:") {
    throw new Error(`unsupported protocol ${target.protocol}`);
  }

  const host = target.hostname.replace(/^\[|\]$/g, "");
  // IP-literal hosts skip the lookup hook, so they are checked here.
  if (isIP(host) && isPrivateAddress(host)) {
    throw new Error(`blocked private address ${host}`);
  }

  const transport = target.protocol === "https:" ? https : http;
  return new Promise((resolve, reject) => {
    const req = transport.request(
      target,
      {
        method,
        headers,
        lookup: publicOnlyLookup,
        signal: AbortSignal.timeout(10_000),
      },
      (res) => {
        const chunks: Buffer[] = [];
        res.on("data", (chunk: Buffer) => chunks.push(chunk));
        res.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
        res.on("error", reject);
      }
    );
    req.on("error", reject);
```


`zernflow/lib/flow-engine/engine.ts:1067`

```ts
function resolveVariablePath(
  variables: Record<string, unknown>,
  path: string
): unknown {
  let value: unknown = variables;
  for (const key of path.split(".")) {
    if (typeof value !== "object" || value === null) return undefined;
    value = (value as Record<string, unknown>)[key];
  }
  return value;
}

function interpolateVariables(
  text: string,
  variables: Record<string, unknown>
): string {
  // Supports dot paths ({{myvar.data.name}}) into object variables (e.g. parsed
  // httpRequest JSON responses). Unresolved paths leave the token literal.
  return text.replace(/\{\{(\w+(?:\.\w+)*)\}\}/g, (token, path: string) => {
    const value = resolveVariablePath(variables, path);
    if (value === null || value === undefined) return token;
    return typeof value === "object" ? JSON.stringify(value) : String(value);
  });
}
```


`zernflow/lib/flow-engine/engine.ts:289`

```ts
  // Persist variables written by output-producing nodes so they survive
  // pauses (resumeSession reloads them from the session row).
  if (node.type === "aiResponse" || node.type === "httpRequest") {
    await supabase
      .from("flow_sessions")
      .update({ variables: (context.variables ?? {}) as Json })
      .eq("id", sessionId);
  }

  // If the node pauses execution (delay, wait for input, human takeover), stop
  if (result === "pause") return;
```


## Construct the model input

The artificial intelligence node loads recent local messages. The default limit is ten. It reverses the rows and maps inbound text to the user role. The webhook relies on Zernio for inbound history. The current question can therefore be absent from this local context. Compare the actual rows with remote history when a reply seems unrelated.

`zernflow/app/api/webhooks/late/route.ts:267`

```ts
  // Messages are stored by Zernio (source of truth) — no local insert needed.

  // ── Flow engine ───────────────────────────────────────────────────────────

  if (!conversation.is_automation_paused) {
    const incomingMessage = {
```


`zernflow/lib/flow-engine/nodes/ai-response.ts:76`

```ts
  // Fetch last N messages from the conversation for context
  const contextMessages = data.contextMessages || 10;
  const { data: recentMessages } = await supabase
    .from("messages")
    .select("direction, text")
    .eq("conversation_id", context.conversationId)
    .order("created_at", { ascending: false })
    .limit(contextMessages);

  // Build messages array for the AI
  const aiMessages: Array<{ role: "user" | "assistant"; content: string }> = [];

  if (recentMessages && recentMessages.length > 0) {
    // Reverse to get chronological order (oldest first)
    const chronological = [...recentMessages].reverse();
    for (const msg of chronological) {
      if (!msg.text) continue;
      aiMessages.push({
        role: msg.direction === "inbound" ? "user" : "assistant",
        content: msg.text,
      });
    }
```


`zernflow/lib/flow-engine/nodes/ai-response.ts:100`

```ts
  try {
    const model = data.model || "openai/gpt-4o-mini";
    const aiGatewayKey = workspace.ai_api_key || process.env.AI_GATEWAY_API_KEY;
    const gw = createGateway({ apiKey: aiGatewayKey || undefined });
    const result = await generateText({
      model: gw(model),
      system: data.systemPrompt || "You are a helpful customer support agent.",
      messages: aiMessages,
      temperature: data.temperature ?? 0.7,
      maxOutputTokens: data.maxTokens ?? 500,
    });

    const text = result.text;
```


```mermaid
flowchart TD
    N0_0["Recent local messages"] --> N0_1["Reverse into time order"] --> N0_2["Generate text"] --> N0_3["Save ai_response"] --> N0_4["Optional direct reply"]
    N1_0["Generation failure"] --> N1_1["Cancel session"] --> N1_2["Stop traversal"]
```


## Choose one sender

The workspace gateway key takes precedence over AI_GATEWAY_API_KEY. The default model is openai/gpt-4o-mini. The default temperature is 0.7 and the output limit is 500 tokens. These settings cap generation length. This call does not calculate a price.

**Key insight** Direct sending is enabled unless explicitly false. Disable it when the next send node formats `{{ai_response}}`. Otherwise the contact can get two replies. Generation or send exceptions cancel the session.

`zernflow/lib/flow-engine/nodes/ai-response.ts:114`

```ts
    // Expose the generated text to downstream nodes as {{ai_response}}
    context.variables = { ...(context.variables ?? {}), ai_response: text };

    if (data.sendDirectly !== false) {
      // Send via Zernio REST API (same pattern as executeSendMessage)
      const response = await zernio.messages.sendInboxMessage({
        path: { conversationId: lateConversationId },
        body: { accountId: lateAccountId, message: text },
      });

      // Store outbound message
      await supabase.from("messages").insert({
        conversation_id: context.conversationId,
        direction: "outbound",
        text,
```


`zernflow/lib/flow-engine/nodes/ai-response.ts:143`

```ts
  } catch (error) {
    console.error("Failed to generate or send AI response:", error);

    await supabase.from("messages").insert({
      conversation_id: context.conversationId,
      direction: "outbound",
      text: "[AI response failed]",
      sent_by_flow_id: context.flowId,
      status: "failed",
    });

    await supabase.from("analytics_events").insert({
      workspace_id: context.workspaceId,
      flow_id: context.flowId,
      contact_id: context.contactId,
      event_type: "message_failed",
      metadata: { error: error instanceof Error ? error.message : "Unknown error" },
    });

    return cancelRun(supabase, sessionId);
  }
```


`zernflow/lib/flow-engine/nodes/ai-response.ts:10`

```ts
async function cancelRun(
  supabase: SupabaseClient<Database>,
  sessionId: string
): Promise<"pause"> {
  await supabase
    .from("flow_sessions")
    .update({ status: "cancelled" })
    .eq("id", sessionId);
  return "pause";
}
```

## Check prerequisites even for a variable-only response

The sendDirectly flag controls the final send. executeAiResponse resolves credentials and the conversation before generation. A flow that only wants text can still cancel for a missing Zernio key or missing thread. The fallback gateway key alone cannot satisfy those checks.


`zernflow/lib/flow-engine/nodes/ai-response.ts:21`

```ts
export async function executeAiResponse(
  supabase: SupabaseClient<Database>,
  data: AiResponseNodeData,
  context: FlowExecutionContext,
  sessionId: string
) {
  // Get workspace for Zernio API key + AI Gateway key
  const { data: workspace } = await supabase
    .from("workspaces")
    .select("late_api_key_encrypted, ai_api_key")
    .eq("id", context.workspaceId)
    .single();

  if (!workspace?.late_api_key_encrypted) {
    console.error("No Zernio API key for workspace:", context.workspaceId);
    return cancelRun(supabase, sessionId);
  }
```



`zernflow/lib/flow-engine/nodes/ai-response.ts:59`

```ts

  // Resolve late_conversation_id from conversation if not in context
  let lateConversationId = context.lateConversationId;
  if (!lateConversationId) {
    const { data: conversation } = await supabase
      .from("conversations")
      .select("late_conversation_id")
      .eq("id", context.conversationId)
      .single();

    if (!conversation?.late_conversation_id) {
      console.error("No late_conversation_id found for conversation:", context.conversationId);
      return cancelRun(supabase, sessionId);
    }
    lateConversationId = conversation.late_conversation_id;
  }
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Start a private conversation from a public comment](07-comments.md)

Next · [Recover a delayed job without repeating a broadcast](09-scheduling.md)
