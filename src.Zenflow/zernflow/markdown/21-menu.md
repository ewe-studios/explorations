# 3 · Turn a single reply into a useful menu

Jo has just received the price. Next Jo types HOURS. Each word in this menu starts its own small flow. That lets a visitor ask for hours first, return later or start over without becoming stuck halfway through a script.

## Add two answers

Import [HOURS](../examples/hours.json) and [HELP](../examples/help.json) using **Flows → Import**. Alternatively repeat [lesson 2](20-first-reply.md) with these exact keyword rules. Review each sentence, simulate it and publish it separately.

| Keyword | Message | What the team still owns |
|---|---|---|
| `hours` | We open Saturday from 10 am to 4 pm, local time. Last entry is 3 pm. | Keep dates, location and holiday exceptions current. |
| `help` | Please leave your question here. A team member checks this inbox during opening hours. | Someone must actually watch Inbox. This message creates no assignment or pause. |

Play both sides of a conversation.

```text
Jo       PRICE
Shop     The pass costs $12. Reply HOURS for opening times or HELP for a person.
Jo       HOURS
Shop     We open Saturday from 10 am to 4 pm, local time. Last entry is 3 pm.
Jo       HELP
Shop     Please leave your question here. A team member checks this inbox during opening hours.
Jo       Can I bring a folding bike?
Staff    Yes. Please fold it before you come through reception.
```

Leave the final answer to staff. Test HOURS from a different conversation before sending PRICE there. It should still work. Three rules give you three independent entrances.

## Choose how forgiving to be

Try each match type on paper before changing the dashboard. The live matcher trims the incoming message and compares lowercase text. It keeps punctuation. The word `pass` illustrates the trade-off.

| Incoming text | Exact match | Starts with | Contains |
|---|---|---|---|
| PASS | Yes | Yes | Yes |
| pass please | No | Yes | Yes |
| passenger | No | Yes | Yes |
| a compass | No | No | Yes |
| price | No | No | No |

For a short menu, add `price?` and `how much` as separate exact entries on the PRICE trigger. Reopen and republish, then rerun the negative tests. The expected answer for `price?` has deliberately changed. When many people ask variants, review real unanswered questions before adding broad rules.

## Choose the right entrance

The dashboard offers six trigger types. For a direct message the receiver checks global actions first, then the matcher looks for the first eligible rule in this order. A higher priority sorts candidates within a category. Two overlapping rules with equal priority give you no dependable tie-breaker.

| Order | Trigger | Practice use |
|---|---|---|
| 1 | Button Click | Match a postback payload such as `SHOW_HOURS` |
| 2 | Quick Reply | Match the returned quick-reply payload |
| 3 | Keyword | Recognize typed HOURS |
| 4 | Welcome Message | Greet a new contact if no earlier rule wins |
| 5 | Default Reply | Answer remaining input with a short menu |
| Separate event | Comment Keyword | Respond to a public comment in [lesson 4](22-growth.md) |

A new visitor sending PRICE gets the price before a welcome. A previous contact returning to a fresh thread may receive no welcome because the handler uses whether the contact already existed. History import can create that record. Test with a truly new sender.

**Exercise** · In a separate practice workspace create a Welcome flow and a Default flow. Give them distinguishable replies. Send `hello` twice from a new account. Expect the greeting, then the fallback. Now try PRICE with the price rule enabled. Keep the fallback out of the staffed workshop until you can prevent it from interrupting free-form conversations.

## Make taps and typing both work

1. In a practice copy of PRICE, add a postback button titled **Hours** with payload `SHOW_HOURS`. A payload is the hidden value sent back when someone taps. A URL button instead takes them to a page.
2. Create a separate flow using the trigger box's **Button Click** option. Set its payload to `SHOW_HOURS` and connect the hours sentence. Keep the typed HOURS flow.
3. Test a real tap and a typed word separately. For a quick reply use **Quick Reply** and match its payload instead. On a text-only channel show the keyword in the sentence.
4. If a tap fails, inspect which metadata arrived. The matcher checks `postbackPayload` and `quickReplyPayload`. A lone `callbackData` value does not satisfy either comparison.

Why separate flows? Publishing can derive several triggers from one graph. Execution starts at the first trigger node and follows its first outgoing edge. Two disconnected trigger boxes on one canvas do not reliably select two answers.

**Source trail** · [Event selection](04-events.md) · [Session entry](05-sessions.md) · `lib/flow-engine/trigger-matcher.ts` · `components/flow-builder/panels/TriggerPanel.tsx`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [2 · Make PRICE answer once](20-first-reply.md)

Next · [4 · Turn a public comment into a private answer](22-growth.md)
