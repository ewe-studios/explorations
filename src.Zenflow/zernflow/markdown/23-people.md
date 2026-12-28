# 5 · Work the inbox as a team

Jo writes HELP and then “I booked two places but only got one confirmation.” A second automatic price message would make things worse. The goal is one named person following this through to resolution.

## Run the handoff

1. **Before the shift**, name one person to watch Inbox and a backup. Invite a colleague through **Settings → Team → Invite a Member**. Choose Member for the practice responder. Check pending invitations, the signed-in address and actual membership. The owner can revoke a stale invite. An invitation record alone does not prove email delivery.
2. **When HELP arrives**, open the thread and read the question below the automatic acknowledgment. Check the shop account and the contact panel before replying. Record who owns the case in your team's existing work queue.
3. **Acknowledge it manually.** Try “I'm Sam. I'll check both places and reply here by 3 pm.” Set that deadline only when someone can honor it.
4. **While waiting**, use **Snooze conversation** and record a reminder outside the app. **Reopen conversation** when work resumes. Confirm the result with Jo before choosing **Close conversation**.
5. **Verify** the visitor sees one human response. Test what happens if they type PRICE during the exchange. With the three workshop rules still active, PRICE can interrupt.

There are three independent states. Mixing them up is the easiest way to surprise a customer.

| State | Changes | Does it stop a keyword reply? |
|---|---|---|
| Open, snoozed or closed | How staff organize the thread | The webhook checks a separate flag. |
| Automation paused | Whether this conversation enters normal direct-message automation | Yes for that path. Check scheduled work separately. |
| Contact subscribed | Eligibility for the broadcast audience | The ordinary keyword matcher does not use that flag. |

The HELP example is an acknowledgment only. A concrete `humanTakeover` runtime node sets `is_automation_paused` and completes its session. The palette can skip the operation. The thread shows **Bot paused** when the flag is set. I found no matching resume control in the reviewed thread view. Before relying on takeover, rehearse an authorized way to clear the flag and verify a fresh message. Closing and reopening the conversation changes its status.

## Understand the contact card

A contact represents a person as the application knows them. A channel mapping connects that record to a sender identity. Two matching display names on different networks are weak evidence. Verify identity before discussing a booking.

Open **Contacts**, search by name or email, and select a contact. Compare tags, subscription, last interaction and custom fields with the Inbox panel. A missing email can be normal for someone who only sent a social message.

| Information | Best place | Example |
|---|---|---|
| A group someone belongs to | Tag | `workshop-interest` |
| A value that changes | Custom field with a defined slug, the short key used by the engine | `preferred_day` holds `Saturday` |
| A temporary value for this run | Session variable | `message` holds the incoming text |
| A confirmed reservation | Booking system your staff can verify | Reservation reference and actual payment state |

The contact pages display existing data. For the exercise use existing test tags and fields, or the paper records below. [Advanced actions](25-branches.md) explains why the palette alone may leave these records unchanged.

## Build an audience on paper first

A **segment** is a set of rules for picking contacts. AND means both tests must pass. OR means either one can pass. Try to choose the people interested in Saturday who have yet to book.

| Contact | Subscribed | Interest tag | Preferred day | Booked tag |
|---|---|---|---|---|
| Jo | Yes | Yes | Saturday | No |
| Lin | Yes | Yes | Saturday | Yes |
| Mo | No | Yes | Saturday | No |
| Dee | Yes | Yes | Sunday | No |

In the segment builder choose an AND group with **Has tag** workshop-interest, **Custom field** preferred_day equals Saturday, and **Missing tag** booked. For the broadcast path only Jo qualifies. Lin is booked, Mo is outside the subscribed starting set, and Dee wants Sunday.

Try a second group for Sunday and join the groups with OR. Repeat the interest and missing-booked checks inside the Sunday group. Otherwise an already booked Sunday visitor could slip through. The builder also offers Platform, Subscribed and Last interaction.

**Important limitation** · The Contacts table applies name or email search and the selected tag pill. The Segment panel holds its own filter state. The table's filtering function never reads that state. Treat the visible table as a browsing tool. Verify the intended audience independently in a test workspace before sending.

## Practice a stop request

When someone asks to stop, record the request, exclude them from upcoming outreach and check active sequence enrollments and queued sends separately. Verify the actual subscription record before continuing. The global keyword form and generic unsubscribe action both have known gaps. Keep promotional automation off until your own stop procedure passes an end-to-end test. A database flag by itself says little about what the person agreed to receive.

**Source trail** · [Workspace and team actions](11-workspaces.md) · [Contact writes](12-actions.md) · `components/inbox/message-thread.tsx` · `app/(dashboard)/dashboard/contacts/contacts-view.tsx` · `components/segment-builder.tsx`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [4 · Turn a public comment into a private answer](22-growth.md)

Next · [6 · Choose a delay, a sequence or a broadcast](24-follow-up.md)
