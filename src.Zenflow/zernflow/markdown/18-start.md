# Learn ZernFlow from your first reply to a working inbox

Imagine you run a small Saturday workshop. Every week people ask the same three questions. How much is a pass? When can I come? Can I talk to a person? You want visitors to get quick answers and your team to see the questions that deserve a real conversation.

Begin with paper. Cover the right column. Read each message aloud and decide what you would do.

| Visitor writes | Shop should do |
|---|---|
| PRICE | Say the pass costs $12 and offer HOURS or HELP |
| HOURS | Give opening times and last entry |
| I paid the wrong amount | Leave this for a person. A price reminder would be frustrating. |
| HELP | Acknowledge the request and have a person pick up the conversation |

You have designed your first automation. The hardest decision was where it should stay silent.

## Follow the first visitor

```mermaid
sequenceDiagram
    participant Jo as Visitor
    participant IG as Shop on Instagram
    participant Z as Zernio
    participant F as ZernFlow
    participant DB as Supabase
    Jo->>IG: PRICE
    IG->>Z: New message
    Z->>F: Deliver event
    F->>DB: Find channel, contact and published rule
    DB-->>F: Price flow
    F->>Z: Reply on the same account and thread
    Z->>IG: Request delivery
    IG-->>Jo: The pass costs $12
```

Zernio connects to the social network and accepts requests to send. ZernFlow decides what to say. Supabase remembers the shop, people and instructions. An **API** is a set of requests one program can make to another. A **webhook** is a request sent to your app when something happens. That explains why sending a manual message and receiving a new one are two separate tests.

## Learn seven words by doing one job

| Word | In this workshop | Question it answers |
|---|---|---|
| Workspace | The shop and its team | Whose settings apply? |
| Channel | The shop's Instagram account | Where did Jo write? |
| Contact | Jo's local record | Who wrote? |
| Conversation | The thread between Jo and the shop | Where should the reply go? |
| Trigger | The rule that recognizes PRICE | When should we start? |
| Flow | The connected steps that produce the answer | What should happen? |
| Session | This particular run of the flow | How far did it get? |

A **node** is one box on the drawing board. An **edge** is the line leading to the next box. One flow can run hundreds of times. A customer can return tomorrow to the same conversation and start a fresh session.

## Pick a route

| Lesson | You finish with |
|---|---|
| [1 · Open a practice shop](19-setup.md) | A workspace, a test account and a checklist for incoming events |
| [2 · Build PRICE](20-first-reply.md) | A two-box flow, with a downloadable example and a negative test |
| [3 · Build a menu](21-menu.md) | HOURS and HELP, plus rules for clicks, greetings and fallbacks |
| [4 · Turn comments into conversations](22-growth.md) | A post-specific campaign and a message design for seven networks |
| [5 · Work the inbox](23-people.md) | A handoff routine, contact records and audience filters |
| [6 · Follow up over time](24-follow-up.md) | A delay, a two-message sequence and a targeted broadcast exercise |
| [7 · Design advanced branches](25-branches.md) | A map of actions, conditions, waiting, experiments and the current editor gaps |
| [8 · Bring in other systems](26-integrations.md) | A lookup design, an AI exercise and a map of the API clients |
| [9 · Run the service](27-operations.md) | A scorecard, diagnosis drills, rollback and a launch rehearsal |
| [10 · Adapt the workshop](28-playbook.md) | Four worked business designs and an independent build challenge |
| [11 · TikTok product ads](29-tiktok-ads.md) | A product video brief, creator inbox handoff, paid ad draft and optional chat flow |

If someone has already set up a practice workspace, go straight to [lesson 2](20-first-reply.md). Without an account you can still read the message examples and predict the answers. Developers with the checkout can run the [offline exercises](20-first-reply.md).

## Read the capability labels

**Dashboard** means you can configure this through the screens in the reviewed checkout. **Runtime** describes what the engine accepts when given the right data. Some editor controls save a different format. **Design exercise** means a person or an integration you supply must finish the job. All examples use fictional shop details. Test with accounts you control.

For a technical explanation after a lesson, use its source links. [The engineering guide](00-overview.md) follows the same $12 reply into the database and network requests.

## Continue reading

[Engineering index](README.md)

Previous · [All repositories](../../README.md)

Next · [1 · Open a practice shop](19-setup.md)
