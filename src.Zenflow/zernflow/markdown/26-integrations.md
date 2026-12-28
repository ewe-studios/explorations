# 8 · Connect live data, an AI model and the messaging API

When a workshop price never changes, a sentence is enough. When the price changes daily, choose a single system responsible for it. When a visitor wants a friendly explanation, you can consider a model. Keep those decisions separate so you can tell where an incorrect answer came from.

## Lab A · Read a price from another service

**Runtime exercise** · An HTTP request asks a service for information. GET reads a resource. POST usually submits something. Your workshop supplies a read-only endpoint. The following example uses a fictional address. The offline test supplies the response, so no server is needed.

```json
{
  "type": "httpRequest",
  "data": {
    "method": "GET",
    "url": "https://workshop.example/pass",
    "responseVariable": "quote"
  }
}
```

Imagine the response is `{"data":{"cost":12}}`. The engine parses it and stores it under `quote`. Each dot walks one level into that object. A later Send Message can use `Pass price in USD: {{quote.data.cost}}`. Compare these three outcomes from the offline exercise.

| Response | Text handed to the fake client | Decision |
|---|---|---|
| `{"data":{"cost":12}}` | Pass price in USD: 12 | Correct for the sample |
| `{"data":{"cost":0}}` | Pass price in USD: 0 | Valid zero. Do not replace it with the paid price. |
| `{"error":"Unavailable"}` | Pass price in USD: {{quote.data.cost}} | Stop the rollout. A customer would see a placeholder. |

The helper accepts a public destination, has a ten-second timeout and returns response content without enforcing a successful status here. A transport failure can leave the variable unset and traversal continues. Text substitution understands nested paths. The condition evaluator reads one variable by its exact key. Do not count on `variable:quote.data.cost` to validate a nested response.

**Design for production** · Have your own integration check status, currency, amount and freshness. Make a missing or invalid result choose a fixed sentence such as “Please ask our desk for today's pass price.” Test that choice before enabling automatic delivery. Keep credentials in your server. A flow export can carry request headers and bodies. Avoid inserting arbitrary visitor text directly into URLs or JSON.

## Lab B · Give a model one narrow job

**Dashboard with prerequisites** · Use fictional messages and a test gateway. A live call can send conversation text to a provider and consume paid usage. For a fixed answer, keep using the PRICE rule.

1. Configure the AI Gateway key under Settings if your deployment requires one. The workspace value takes precedence over `AI_GATEWAY_API_KEY`. Check the normal Zernio key and remote conversation too. Generation can stop without them even when automatic sending is off.
2. Create a practice keyword flow for `visit`. Add **AI Response** and select a model available through your gateway. Use the prompt below.
3. Turn off **Send response automatically**. Connect one **Send Message** with `Workshop desk — {{ai_response}}`. This sends the result through the next box. It provides no human approval step. For a private rehearsal end the graph at the AI node and have an authorized operator inspect the stored variable.
4. For a second test enable automatic sending and remove the extra Send Message. Expect one reply. Leaving both paths enabled can send the answer twice.

```text
Write one welcoming sentence for a Saturday workshop visitor.
The doors open at 10 am. Last entry is at 3 pm.
Use only these facts. For a booking question direct the visitor to HELP.
Never claim a place has been reserved.
```

The checkout defaults to `openai/gpt-4o-mini`, temperature 0.7, up to 500 output tokens and ten recent local message rows. Temperature affects variation. Tokens are chunks of generated text. A longer history increases the context supplied to the model only when those messages exist locally.

**Critical test** · Ask a question containing a unique fictional detail. Compare the input actually assembled from local `messages` rows with the remote inbox. This node reverses recent local rows into time order. It does not append the current webhook text separately. Incoming history can live only at Zernio. If the detail is absent, stop the personalized experiment. A better prompt cannot supply a missing conversation. A generation or send exception can cancel the session and log a failure.

## Lab C · Translate one reply into API requests

An operator clicks Send in Inbox. The browser knows local conversation `L9`. The server maps it to remote thread `R8` on remote shop account `A7`. These IDs are invented. The two calls below describe consecutive stages of **one** send. Issuing both manually could send twice.

```http
POST /api/v1/messages
Content-Type: application/json

{"conversationId":"L9","text":"The pass costs $12."}
```

The app authenticates the signed-in user, looks up the conversation and channel, gets the workspace key and calls `messages.sendInboxMessage` on the Node client. The corresponding version 1 request has this shape.

```http
POST /v1/inbox/conversations/R8/messages
Authorization: Bearer <workspace-key>
Content-Type: application/json

{"accountId":"A7","message":"The pass costs $12."}
```

The browser route accepts `text`. The remote body accepts `message`. Putting L9 in the remote URL or sending a shop's local channel ID in place of A7 breaks the mapping. An automatic flow calls the client from the engine directly. It does not need to impersonate a browser clicking Send.

To investigate a missing reply, begin with a read. The authenticated local `GET /api/v1/messages?conversationId=L9` resolves the remote thread and account. Check the timeline before considering another send. Keep remote credentials server-side.

## Choose a neighboring project

| You want to… | Read | First exercise |
|---|---|---|
| Add a custom staff screen | [Unified Inbox](../../unified-inbox/markdown/00-overview.md) and [local routes](14-routes.md) | Follow a history read and identify the account boundary. |
| Integrate a server | [Node](../../zernio-node/markdown/00-overview.md), [Python](../../zernio-python/markdown/00-overview.md), [PHP](../../zernio-php/markdown/00-overview.md) or [Rust](../../zernio-rust/markdown/00-overview.md) | Compare the installed client's operation and return shape with [v1 messages](../../zernio-api/markdown/04-messages.md). |
| Inspect an operation from a terminal | [CLI dispatch](../../zernio-cli/markdown/21-dispatch.md) | Locate the version and flags for a read before trying a write. |
| Use a chat framework or Dify | [Chat adapter](../../chat-sdk-adapter/markdown/00-overview.md) or [Dify plugin](../../zernio-dify-plugin/markdown/00-overview.md) | Trace an incoming event or tool input to its thread. Give one system responsibility for replies. |
| Understand other events and operations | [Webhook catalog](../../zernio-api/markdown/126-events.md) and [v2 map](../../zernio-node/markdown/02-v2.md) | Compare an event declaration with the events this app actually registers. |
| Measure purchases after a campaign | [Conversion tracking](../../ad-conversion-tracking/markdown/00-overview.md) and [tag manager](../../gtm-template/markdown/00-overview.md) | Decide which booking event counts once. A message sent is a different event. |

These are separate projects. Installing the flow builder does not install the other integrations. Before connecting another automated listener check which system controls the thread. The bundled contract describes a standby marker that the local receiver omits. Two systems can otherwise both respond.

**Source trail** · [HTTP and model outputs](08-outputs.md) · [Request comparison](13-data-flow.md) · [Version 2 retry decisions](../../zernio-node/markdown/01-retries.md) · `lib/flow-engine/nodes/ai-response.ts`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [7 · Design decisions, waiting and reusable steps](25-branches.md)

Next · [9 · Operate the shop and recover from mistakes](27-operations.md)
