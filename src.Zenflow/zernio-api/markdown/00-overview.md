# Read the contract before choosing a route

This repository teaches callers how to use the Zernio application programming interface (API). Its rules describe client requests. The hosted service implementation is outside this collection.

```mermaid
flowchart TD
    N0_0["Inbox rules"] --> N0_1["Choose conversation"] --> N0_2["Prepare version 2 request"] --> N0_3["Hosted service"]
```

## Trace the boundary

For the price reply, use R8 from Zernio. The version 2 guide puts conversationId in the body and requires an Idempotency-Key. That key identifies one intended write across retries. A platform thread identifier and the local L9 refer to different records. Neither can replace R8.

`zernio-api/rules/inbox.md:9`

```md
| GET    | `/v2/conversations` | List conversations across all accounts (cursor) |
| GET    | `/v2/conversations/{conversationId}` | Conversation details |
| PATCH  | `/v2/conversations/{conversationId}` | Archive / reopen (`{"status": "archived"}` or `"active"`) |
| GET    | `/v2/conversations/{conversationId}/messages` | List messages (cursor, `sort=sent-asc` or `sent-desc`) |
| POST   | `/v2/messages` | Send a message in a conversation, or start one (`Idempotency-Key` required) |
| PATCH  | `/v2/conversations/{conversationId}/messages/{messageId}` | Edit a message you sent (Telegram, iMessage) |
```


`zernio-api/rules/inbox.md:20`

```md
The conversation `id` is Zernio's id and is enough on its own: v2 calls do not take `accountId` next to it. `platformConversationId` is the thread id on the platform.
```


```mermaid
flowchart TD
    N0_0["Version 1"] --> N0_1["R8 in path and A7 in body"]
    N1_0["Version 2"] --> N1_1["R8 in body and key in header"]
```

## What to check

**Key insight** The ZernFlow send uses version 1. Changing only the hostname would leave the identifier in the wrong place. Compare method, path, body, credentials and response before moving an integration. The reference chapters use the Python checkout for version 1 and the command definitions for version 2.

`zernio-api/rules/inbox.md:59`

```md
# Reply in a conversation: plain text + quick replies (Meta)
curl -X POST https://api.zernio.com/v2/messages \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "Content-Type: application/json" \
  -d '{
    "conversationId": "CONVERSATION_ID",
    "message": "Pick an option",
    "quickReplies": [
      { "title": "Pricing", "payload": "PRICING" },
      { "title": "Support", "payload": "SUPPORT" }
    ]
  }'
```

## Read the security field before constructing a request

The version 1 reference resolves each operation against the default bearerAuth scheme. An explicit security list replaces the default. In this snapshot, 21 operations have an empty list. Five allow anonymous or bearer access. Twenty-six accept either bearerAuth or connectToken. One requires oauth2. The remaining 1,476 use bearerAuth alone.

A connect token goes in X-Connect-Token. Its scope includes the profile and platform. Do not substitute it for a workspace key on an inbox send. Check the Deprecated marker before choosing an operation. The marker reflects this snapshot only.


`zernio-python/openapi.yaml:1041`

```yaml
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      description: "API key authentication: send your Zernio API key in the Authorization header, prefixed with Bearer. An OAuth access token (late_at_...) is sent the same way; see the oauth2 scheme."
    oauth2:
      type: oauth2
```



`zernio-python/openapi.yaml:1086`

```yaml
    connectToken:
      type: apiKey
      in: header
      name: X-Connect-Token
```



`zernio-python/openapi.yaml:1092`

```yaml
        Automatically generated when initiating OAuth without a browser session.
        Valid for 15 minutes. Connect tokens are scoped to the intended profile
        and platform and are accepted only by connection-flow endpoints that
        explicitly list this security scheme.
```



`zernio-python/openapi.yaml:41189`

```yaml
security:
  - bearerAuth: []
paths:
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-node](../../zernio-node/markdown/README.md)

Next · [Version 1 · Accounts](01-accounts.md)
