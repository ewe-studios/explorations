# Read the flow data model

The editor serializes nodes and edges. Execution adds channel, contact and conversation context. Use the declared types below to distinguish saved data from state supplied at runtime.

**Key insight** A type assertion after a database read cannot validate a graph. Check identifiers and edge targets when a stored graph stops unexpectedly.

```mermaid
flowchart TD
    N0_0["FlowNode"] --> N0_1["NodeData"] --> N0_2["Action input"]
```


```mermaid
flowchart TD
    N0_0["FlowEdge"] --> N0_1["Source handle"] --> N0_2["Target identifier"]
    N1_0["FlowExecutionContext"] --> N1_1["Runtime identifiers"] --> N1_2["Remote send"]
```

## FlowNode

`zernflow/lib/flow-engine/types.ts:3`

```ts
export interface FlowNode {
  id: string;
  type: NodeType;
  data: NodeData;
  position: { x: number; y: number };
}
```

## FlowEdge

`zernflow/lib/flow-engine/types.ts:10`

```ts
export interface FlowEdge {
  id: string;
  source: string;
  target: string;
  sourceHandle?: string;
  label?: string;
}
```

## NodeData

`zernflow/lib/flow-engine/types.ts:18`

```ts
export type NodeData =
  | TriggerNodeData
  | SendMessageNodeData
  | ConditionNodeData
  | DelayNodeData
  | TagNodeData
  | SetFieldNodeData
  | HttpRequestNodeData
  | GoToFlowNodeData
  | HumanTakeoverNodeData
  | ABSplitNodeData
  | SmartDelayNodeData
  | SubscribeNodeData
  | CommentReplyNodeData
  | PrivateReplyNodeData
  | AiResponseNodeData
  | EnrollSequenceNodeData;
```

## TriggerNodeData

`zernflow/lib/flow-engine/types.ts:36`

```ts
export interface TriggerNodeData {
  triggerType: string;
  keywords?: Array<{
    value: string;
    matchType: "exact" | "contains" | "startsWith";
  }>;
  payload?: string;
}
```

## SendMessageNodeData

`zernflow/lib/flow-engine/types.ts:45`

```ts
export interface SendMessageNodeData {
  messages: Array<{
    text?: string;
    imageUrl?: string;
    quickReplies?: Array<{ title: string; payload: string }>;
    buttons?: Array<{
      title: string;
      type: "postback" | "url";
      payload?: string;
      url?: string;
    }>;
    carousel?: {
      elements: Array<{
        imageUrl?: string;
        title: string;
        subtitle?: string;
        buttons?: Array<{
          type: "postback" | "url";
          title: string;
          payload?: string;
          url?: string;
        }>;
      }>;
    };
  }>;
}
```

## ConditionNodeData

`zernflow/lib/flow-engine/types.ts:72`

```ts
export interface ConditionNodeData {
  conditions: Array<{
    field: string;
    operator: "equals" | "not_equals" | "contains" | "exists" | "gt" | "lt";
    value: string;
  }>;
  logic: "and" | "or";
}
```

## DelayNodeData

`zernflow/lib/flow-engine/types.ts:81`

```ts
export interface DelayNodeData {
  duration: number;
  unit: "seconds" | "minutes" | "hours" | "days";
}
```

## TagNodeData

`zernflow/lib/flow-engine/types.ts:86`

```ts
export interface TagNodeData {
  action: "add" | "remove";
  tagName: string;
}
```

## SetFieldNodeData

`zernflow/lib/flow-engine/types.ts:91`

```ts
export interface SetFieldNodeData {
  fieldSlug: string;
  value: string;
}
```

## HttpRequestNodeData

`zernflow/lib/flow-engine/types.ts:96`

```ts
export interface HttpRequestNodeData {
  method: "GET" | "POST" | "PUT" | "DELETE";
  url: string;
  headers?: Record<string, string>;
  body?: string;
  responseVariable?: string;
}
```

## GoToFlowNodeData

`zernflow/lib/flow-engine/types.ts:104`

```ts
export interface GoToFlowNodeData {
  flowId: string;
  returnAfter: boolean;
}
```

## HumanTakeoverNodeData

`zernflow/lib/flow-engine/types.ts:109`

```ts
export interface HumanTakeoverNodeData {
  message?: string;
}
```

## ABSplitNodeData

`zernflow/lib/flow-engine/types.ts:113`

```ts
export interface ABSplitNodeData {
  paths: Array<{ name: string; weight: number }>;
}
```

## SmartDelayNodeData

`zernflow/lib/flow-engine/types.ts:117`

```ts
export interface SmartDelayNodeData {
  timeout: number;
  timeoutUnit: "minutes" | "hours" | "days";
}
```

## SubscribeNodeData

`zernflow/lib/flow-engine/types.ts:122`

```ts
export interface SubscribeNodeData {
  action: "subscribe" | "unsubscribe";
}
```

## CommentReplyNodeData

`zernflow/lib/flow-engine/types.ts:126`

```ts
export interface CommentReplyNodeData {
  /** Text to reply to the comment with. Supports {{variable}} interpolation. */
  text: string;
}
```

## PrivateReplyNodeData

`zernflow/lib/flow-engine/types.ts:131`

```ts
export interface PrivateReplyNodeData {
  /** Text to send as a private DM to the commenter. Supports {{variable}} interpolation. */
  text: string;
  imageUrl?: string;
}
```

## AiResponseNodeData

`zernflow/lib/flow-engine/types.ts:137`

```ts
export interface AiResponseNodeData {
  label?: string;
  model: string;
  systemPrompt: string;
  temperature: number;
  maxTokens: number;
  contextMessages: number;
  /**
   * The generated text is always stored in the ai_response variable. When false,
   * the node ONLY stores it (no send), so a later Send Message node can use
   * {{ai_response}} without double-sending. Defaults to true for back-compat.
   */
  sendDirectly?: boolean;
}
```

## EnrollSequenceNodeData

`zernflow/lib/flow-engine/types.ts:152`

```ts
export interface EnrollSequenceNodeData {
  /** The ID of the sequence to enroll the contact into */
  sequenceId: string;
}
```

## FlowExecutionContext

`zernflow/lib/flow-engine/types.ts:157`

```ts
export interface FlowExecutionContext {
  triggerId: string;
  flowId: string;
  channelId: string;
  contactId: string;
  conversationId: string;
  workspaceId: string;
  /** The Zernio API conversation ID (from conversations.late_conversation_id) */
  lateConversationId?: string;
  /** The Zernio API account ID (from channels.late_account_id) */
  lateAccountId?: string;
  incomingMessage: {
    text?: string;
    postbackPayload?: string;
    quickReplyPayload?: string;
    callbackData?: string;
    sender?: { id: string; name?: string; username?: string };
  };
  variables?: Record<string, string>;
  platform?: Platform;
}
```

## Distinguish storage status from execution branches

ConversationStatus controls the inbox state. MessageDirection and MessageStatus describe individual local rows. BroadcastStatus and JobStatus describe separate delivery records. FlowSessionStatus includes expired even though the traversal branches shown here normally complete or cancel. SequenceStatus controls the definition. SequenceEnrollmentStatus belongs to a contact's progress.

The application type for a workspace omits webhook_secret in this snapshot. Migration 00011 adds it. Registration accesses it through a less specific client. Check migrations as well as the type declaration when tracing a missing setting.


`zernflow/lib/types/database.ts:10`

```ts

export type { Platform };

export type FlowStatus = "draft" | "published" | "archived";
export type ConversationStatus = "open" | "closed" | "snoozed";
export type MessageDirection = "inbound" | "outbound";
export type MessageStatus = "pending" | "sent" | "delivered" | "failed";
export type BroadcastStatus =
  | "draft"
  | "scheduled"
  | "sending"
  | "completed"
  | "cancelled";
export type JobStatus = "pending" | "processing" | "completed" | "failed";
export type TriggerType =
  | "keyword"
  | "postback"
  | "quick_reply"
  | "welcome"
  | "default"
  | "comment_keyword";
export type FlowSessionStatus =
  | "active"
  | "completed"
  | "expired"
  | "cancelled";
export type NodeType =
  | "trigger"
  | "sendMessage"
  | "condition"
  | "delay"
  | "addTag"
  | "removeTag"
  | "setCustomField"
  | "httpRequest"
  | "goToFlow"
  | "subscribe"
  | "unsubscribe"
  | "humanTakeover"
  | "commentReply"
  | "privateReply"
  | "abSplit"
  | "smartDelay"
  | "aiResponse"
  | "enrollSequence";

export type SequenceStatus = "draft" | "active" | "paused";
export type SequenceEnrollmentStatus = "active" | "completed" | "cancelled";

export interface SequenceStep {
  type: "message" | "delay";
  /** Message text (for message steps) */
  content?: string;
  /** Delay in minutes (for delay steps) */
  delayMinutes?: number;
}

export interface Database {
  public: {
    Tables: {
      workspaces: {
        Row: {
          id: string;
          name: string;
          slug: string;
          late_api_key_encrypted: string | null;
          ai_api_key: string | null;
          ai_provider: string;
          global_keywords: Json | null;
          created_at: string;
          updated_at: string;
        };
```



`zernflow/supabase/migrations/00011_workspace_webhook_secret.sql:1`

```sql
-- Add workspace-level webhook secret for Zernio HMAC signature verification.
-- Zernio exposes a single webhook per profile/API key, so the secret lives at the
-- workspace level (not per-channel). Used by /api/webhooks/late to verify signatures.
ALTER TABLE workspaces ADD COLUMN IF NOT EXISTS webhook_secret TEXT;
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Local route reference](14-routes.md)

Next · [Read the database in migration order](16-storage.md)
