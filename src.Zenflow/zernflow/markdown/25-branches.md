# 7 · Design decisions, waiting and reusable steps

Until now each visitor chose a path by typing a word. Suppose you want the system to choose instead. A booked visitor should get directions. An unbooked visitor should get the price. A missing booking record should send the visitor to staff.

**Runtime and design exercise.** Work through the decisions on paper. The editor in this revision can draw a plausible graph that runs differently. Keep the three independent keywords as the working customer experience until your application passes the tests below.

## Draw a decision that can admit uncertainty

```mermaid
flowchart TD
    A[Visitor asks about entry] --> B{Booking state known?}
    B -->|false| C[Ask staff to check]
    B -->|true| D{Confirmed?}
    D -->|true| E[Send directions]
    D -->|false| F[Explain pass options]
```

Assume an integration has written a custom field named `booking_state`. Give the first condition the operator **exists**. Give the second **equals** with value `confirmed`. This design works only if another system restricts the field to confirmed, unbooked or empty. The value `pending` would pass the first check and fail the second. Add a separate check for `unbooked` and refer everything else to staff when more states are possible.

A missing value can satisfy **not equals**. Always ask what “unknown” means before treating it as a negative answer.

## Translate a business question into a condition

| Question | Engine field | Operator and expected value |
|---|---|---|
| Did the visitor arrive on Instagram? | `platform` | equals `instagram` |
| Is the subscription flag set? | `is_subscribed` | equals the string `true` |
| Does the contact carry the booked tag? | `tag:booked` | equals the string `true` |
| Did the incoming text contain Saturday? | `variable:message` | contains `Saturday` |
| Did staff record a party size above four? | `party_size`, the custom field slug | gt `4` |

A condition can combine tests using **and** for all or **or** for any. The runtime compares equality strictly, uses case-sensitive substring checks and converts both sides to numbers for gt and lt. The keyword matcher lowercases input. A condition using `Saturday` may therefore disagree with a keyword rule using the same word.

The editor offers generic choices such as Tag and Variable. The engine needs the specific names above. Inspect the export. The condition panel's Last Interaction option also lacks a dedicated engine branch. The segment builder implements its own date logic.

## Read one working branch shape

These are two edge records taken as an illustration. The target IDs must identify boxes in the same graph.

```json
[
  {"id":"e1","source":"check","sourceHandle":"true","target":"directions"},
  {"id":"e2","source":"check","sourceHandle":"false","target":"offer"}
]
```

A **handle** is a named exit. The canvas condition box produces `yes` and `no`. The engine asks for `true` or `false`. If there is no exact exit, the session can end immediately. The simulator can choose the first line when neither name matches. In the [offline test](17-verification.md) both outcomes stop with the canvas names and both reach their intended targets with the engine names.

## Choose an action and prove its effect

The palette stores the following 11 choices under `type: "action"`. The runtime switch looks for the concrete types below. With the generic type it can log the visit, skip the work and continue. This table describes the behavior **after correct dispatch**. It also tells you what evidence to ask for.

| Intended action | Concrete type and inputs | Evidence of success |
|---|---|---|
| Add Tag | `addTag` with `tagName` and `action: "add"` | Contact has the tag. The workspace tag alone proves little. |
| Remove Tag | `removeTag` with `tagName` and `action: "remove"` | The association disappears for this contact only. |
| Set Field | `setCustomField` with existing `fieldSlug` and `value` | The contact record contains the new value. |
| Subscribe | `subscribe` | Contact flag becomes true after the person's request. |
| Unsubscribe | `unsubscribe` | Flag becomes false. Separately check queued work. |
| HTTP Request | `httpRequest` with method, URL and optional response variable | The next step reads the expected value. |
| Human Takeover | `humanTakeover` | Conversation is paused and session completes. |
| Go To Flow | `goToFlow` with a published `flowId` | Target starts. Original traversal pauses even with `returnAfter` set. |
| Smart Delay | `smartDelay` | Session records `waiting_for_input`. The engine case sets no timeout job. |
| A/B Split | `abSplit` with named, weighted paths | A line whose handle equals the selected name runs. |
| Enroll in Sequence | `enrollSequence` with active `sequenceId` | An enrollment exists for this contact and channel. |

The remaining palette boxes are Trigger, Send Message, AI Response, Condition and Delay. Their exercises are in [PRICE](20-first-reply.md), [follow-ups](24-follow-up.md) and [integrations](26-integrations.md). The engine also has `commentReply` and `privateReply` for comment context. They are absent from this palette. [Growth](22-growth.md) supplies the simpler campaign route.

## Understand a reply that wakes an older run

Imagine flow A asks “Saturday or Sunday?” and a properly dispatched Smart Delay waits. Jo replies HOURS, which selects flow B. Before loading B the engine looks for an active waiting session for this contact and channel. It can resume A with `message` updated to HOURS. The visit can be recorded under B while completion belongs to A. If a free-form reply matches no trigger, the usual webhook path may never call the engine at all.

Test “Saturday”, an unrelated keyword, a second sender and a message after a long silence. For a reliable workshop menu, explicit SATURDAY and SUNDAY keyword flows are easier to observe. Avoid linking flows in circles. The traversal guard ends a run at depth 50. That guard is no substitute for a deliberate exit.

## Run a small experiment

**Design exercise** · Compare “Reply HOURS for times” with “Planning a visit? Type HOURS.” Give paths A and B weights 1 and 1, with matching edge names. Each visit draws again. A repeat visitor can see both versions. Assign stable groups in your own system if the experiment requires that.

Keep price, channel and time window the same. Record which variant was actually sent and whether that visitor requested HOURS within your chosen window. If A gets 12 requests from 60 exposures and B gets 10 from 40, their observed rates are 20% and 25%. The sample alone gives little confidence about the winner. The standard flow completion chart cannot supply this visitor-level analysis.

**Source trail** · [Editor and dispatch evidence](10-editor.md) · [Action writes](12-actions.md) · [Flow types](15-types.md) · `components/flow-builder/panels/ConditionPanel.tsx` · `lib/flow-engine/engine.ts`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [6 · Choose a delay, a sequence or a broadcast](24-follow-up.md)

Next · [8 · Connect live data, an AI model and the messaging API](26-integrations.md)
