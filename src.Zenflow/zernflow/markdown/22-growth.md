# 4 · Turn a public comment into a private answer

Imagine a photo of the workshop door with this caption.

> Curious about entry? Comment PASS and we will send the price privately.

A visitor should see a useful answer without sharing personal details in public. Start with a test post on a connected account that supports comment events and private replies. A channel offering direct messages does not guarantee either capability.

## Choose one way to listen

| Goal | Configure | Scope |
|---|---|---|
| One campaign on a specific account | **Growth → New Comment Rule** | One channel, optionally selected post IDs |
| A reusable comment rule in the flow | **Keyword Trigger → Comment Keyword** | Workspace-wide builder rule |
| Same word in direct messages and comments | Add keywords to Comment Keyword and enable the direct-message option | Publication creates a second keyword rule without post IDs or public reply text |

Use the first option here. Avoid overlapping listeners while testing. The comment matcher takes the first matching rule in priority order.

## Build a campaign in Growth

1. Check that Workshop PRICE is published. You can reuse its answer even though the public keyword will be PASS. Growth chooses the flow directly. The visitor need not type PRICE again.
2. Open **Growth → New Comment Rule**. Select the shop channel and **Workshop PRICE** as the Response Flow.
3. Enter `pass` and choose **Exact match**. The form accepts comma-separated keywords. Avoid `contains` here because “I'll pass” would also match.
4. For the first test leave the public reply empty. Later try “Thanks for asking about the workshop.” Avoid promising successful delivery before you have evidence.
5. Enter the test post ID. Use the ID received in the comment event. A post published outside Zernio may use `platformPostId` when `postId` is absent. A pasted browser URL is a different value. Blank means any post on the channel.
6. Save the rule. Check **Active Comment Rules**, then send a new comment from the visitor account. In **Recent Activity** compare the comment, match and DM columns with the actual visitor inbox.

```mermaid
flowchart TD
    A[New comment] --> B{Post and word match?}
    B -->|No| C[Log the nonmatch]
    B -->|Yes| D[Prepare contact and comment context]
    D --> E[Optional public acknowledgment]
    E --> F[Run the selected flow]
    F --> G[Check the private inbox separately]
```

The first private reply can use the post and comment IDs before a normal message thread exists. Put the essential answer in one short text message. During this run the engine has `comment_id`, `post_id`, `comment_text` and `commenter_name`. Keep private information out of public replies.

## Prove the boundary

| Fresh test | Expected |
|---|---|
| PASS on the chosen post | One match. Verify the $12 message privately. |
| PASS on a different post | No match for this rule |
| I'll pass on the chosen post | No exact match |
| PASS as a private message | No match from this Growth rule |
| PRICE as a private message | The original menu still works |

Use a **new comment** after changing the rule. The log can suppress an earlier comment even when it originally failed to match. The processor can mark `dm_sent` when flow execution returns without throwing. A skipped step can also return normally. Check the receiving phone before declaring success.

Toggle off the test rule when finished. Recheck its state after publishing the linked flow. Publication activates remaining triggers on that flow, including channel-specific ones.

## Make the same answer travel

Start with one sentence that still makes sense when buttons disappear. “Reply HOURS for opening times” survives more conversions than “Tap below.” Add an image, video or audio attachment only after the plain message works. Test that the visitor can open it. The normal send path uses a media URL and media type.

| Network | What this app prepares | What to test |
|---|---|---|
| Instagram and Facebook | Generic template for a carousel, otherwise buttons or quick replies | Try a single card first. A carousel takes precedence over ordinary controls. |
| WhatsApp | Up to three reply choices per list. A link button, overflow or carousel can become text. | Test the fourth choice and an actual URL. The checkout has no approved-template send path for late follow-ups. |
| Telegram | Inline keyboard for buttons, one-time keyboard for quick replies, text for carousels | Inspect whether a tap returns a title, callback data or a matching payload. |
| X, Bluesky and Reddit | Numbered text and visible button links | Type the displayed keyword. A list numbered 1 and 2 creates no matching rule for those numbers. |

A channel link is another entrance. Channels can show a messaging link such as `ig.me/m/handle`, or a profile link on some networks. Open it from a second account. Put “send PRICE” beside the link. Merely opening a profile supplies no incoming keyword.

**Source trail** · [Comment processing](07-comments.md) · [Message adaptation](06-delivery.md) · `app/(dashboard)/dashboard/growth/growth-view.tsx` · `lib/comment-processor.ts`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [3 · Turn a single reply into a useful menu](21-menu.md)

Next · [5 · Work the inbox as a team](23-people.md)
