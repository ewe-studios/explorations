# 10 · Design your own service

Start with a real conversation. Copy the question without personal details. Mark each sentence of your answer as a stable fact, a live fact or a judgment. A stable fact can become a fixed reply. A live fact needs a reliable source. A judgment needs an accountable person.

## A shop handling product questions

**Customer** · “Is the blue bag available for pickup today?”

**First release** · Put “Comment BAG for pickup information” on one product post. In Growth bind that post and keyword to a published answer. Say “Pickup is at the side desk. Reply STOCK for an availability check.” Create a separate STOCK acknowledgment and have staff check the inventory system. Keep the public reply free of order details.

**Next release** · A lookup receives the product code, location and current inventory time. Return a fixed staff referral when the result is missing, stale or ambiguous. A quantity greater than zero says nothing about whether stock is reserved. Have checkout confirm the reservation.

**Acceptance test** · Two people ask about the last bag. Both can receive pickup directions. Only the person with a verified reservation gets a confirmation. Measure correctly resolved requests and erroneous promises.

## A class with a waiting list

**Customer** · “Can I join Saturday if somebody cancels?”

**First release** · Use an exact WAITLIST trigger. Explain what joining means and link to your actual registration form. Have staff verify the submission. An incoming keyword can express interest without creating a place in the queue.

**Next release** · Let the booking service own queue order. Record a confirmed waitlist tag only after the form succeeds. For a practice audience require the waitlist tag, the correct day and the absence of a booked tag. Recheck stock before outreach. A single available seat calls for controlled invitations in queue order. A broadcast to everyone would create a race.

**Acceptance test** · A person who has booked since joining and a person who opted out both stay out of the next invitation. Measure confirmed seats against invitations, including expired offers.

## A support desk handling order problems

**Customer** · “My parcel never arrived.”

**First release** · Create exact TRACK and HELP entrances. TRACK explains where to find the secure tracking page. HELP tells the person when staff will respond. Avoid requesting addresses, passwords or payment details in a public thread. Use the [handoff routine](23-people.md) to assign responsibility outside the app.

**Next release** · A separate authenticated service checks order ownership and returns only the status needed for the reply. Escalate unknown or disputed results. Use a model only for wording after validating the facts. Leave refund decisions to staff.

**Acceptance test** · A second visitor who knows an order number cannot receive the first visitor's information. Repeat HELP during an open case and check whether the team accidentally opens two tickets. Measure time to first human response and unresolved cases.

## A course that teaches in short messages

**Customer** · “Send me the beginner lessons.”

**First release** · Publish LESSON1 and LESSON2 keyword replies. End each with a clear next word. Learners can stop, repeat or return at their own pace. This also works when you have no scheduler.

**Next release** · Offer an optional timed sequence to people who choose it. Verify one enrollment, one message, a wait, then the next message. Rehearse withdrawing mid-course. Keep the keyword route available for people who prefer it. Use the [follow-up lab](24-follow-up.md) to inspect enrollment and delivery separately.

**Acceptance test** · A learner who leaves after lesson one receives no further scheduled messages. A learner who types LESSON2 without enrolling still receives the requested lesson. Track the number who request a second lesson separately from the number sent one automatically.

## Capstone · Run a Saturday open day

You own a new venue. Build a desk for visitors who need a price, directions, opening times and a human. Begin with a blank practice workspace or the three [starter files](20-first-reply.md). Have a colleague play the visitor. Keep the answer key covered during the first attempt.

1. Create an exact **VISIT** menu with four choices. Give each choice its own rule. Make the directions readable without a map image.
2. Add one post-specific comment rule that opens the menu privately. Keep the public acknowledgment optional.
3. Ask a colleague to change the hours, then return to the original hours using History. Check the post rule again.
4. Add one advanced feature on paper. Describe its input, its effect, who owns the data and what happens when the input is missing.
5. Hand the service to someone else. Give them only the message scripts, the test sheet below and the escalation contact. Observe where they get stuck.

| Visitor test | Answer key |
|---|---|
| VISIT in a direct message | One menu listing PRICE, HOURS, MAP and HELP |
| MAP as the very first message | Plain directions with no dependency on the menu |
| “Can I visit later?” | No exact VISIT response. Staff can answer. |
| VISIT under the selected post | Private menu. Check the actual account that received it. |
| VISIT under a different post | No response from the campaign |
| HELP followed by a complex situation | One acknowledgment followed by one named responder |
| HOURS after restoration and republication | Original hours |
| A failed lookup in the advanced design | A verified fallback or staff follow-up. No raw placeholder. |

## Copy this worksheet for the next project

```text
Customer question in their own words
What the customer should be able to do afterwards
Account, channel and workspace
Trigger and exact examples that must match
Similar examples that must stay silent
Approved answer and who maintains it
Live facts, their owner and freshness requirement
What gets stored and what must stay private
Who takes over and how the visitor can stop
What counts as a successful outcome
How to detect a duplicate or a missing reply
Known-good version and recovery steps
Person who ran the rehearsal and date
```

If you can explain the result of every test, pick a path for further study. [Follow one reply through the code](00-overview.md), [inspect the API catalog](../../zernio-api/markdown/README.md) or [compare all 31 repositories](../../README.md).

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [9 · Operate the shop and recover from mistakes](27-operations.md)

Next · [11 · Turn a product into a TikTok video and an ad draft](29-tiktok-ads.md)
