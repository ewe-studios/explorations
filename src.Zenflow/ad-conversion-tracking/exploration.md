---
location: /Volumes/MacSSD/GitSources/src.Zernio/ad-conversion-tracking
repository: git@github.com:zernio-dev/ad-conversion-tracking.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 7029737f249815b2a3f119395e2959486a9ab5a0
language: Markdown
---

# ad-conversion-tracking · Keep browser and server conversions aligned

This repository packages instructions for measuring advertising outcomes. It describes work for an implementer. The files do not install a purchase listener in ZernFlow.

```mermaid
flowchart TD
    N0_0["Recorded order"] --> N0_1["Shared conversion identifier"] --> N0_2["Browser and server copies"]
```

## Trace the boundary

Consider an order named order_1042. The instructions use a stable business identifier across copies of a purchase. They distinguish the time of the purchase from the time of a retry. Preserve the consent decision at the point where the event is recorded.

`ad-conversion-tracking/skills/ad-conversion-tracking/SKILL.md:7`

```md
# Ad conversion tracking

## Overview
```


`ad-conversion-tracking/skills/ad-conversion-tracking/SKILL.md:18`

```md
2. **One id per conversion, shared by every copy.** Derive it from the record (`order_1042`). Same id and same event name in the tag and the server event. Meta pixel: `fbq('track', 'Purchase', data, { eventID })` (4th argument). Google: `transaction_id`. Two sources without a shared id double count.
```


```mermaid
flowchart TD
    N0_0["Consent check"] --> N0_1["Confirmed purchase"] --> N0_2["Queued server event"]
    N1_0["Same order"] --> N1_1["Same event name and identifier"] --> N1_2["Comparable copies"]
```

## What to check

**Key insight** A webhook event identifier belongs to a delivery. A conversion identifier belongs to the purchase. Two events about the same order can have different delivery identifiers. Inspect both copies before diagnosing an inflated count.

`ad-conversion-tracking/skills/ad-conversion-tracking/SKILL.md:20`

```md
4. **Send from where the fact is confirmed** (payment webhook, lead saved), with `event_time` = when it happened, through a retried outbox or queue. Fire-and-forget hooks (`after()`, `waitUntil`) are best-effort: back them with a retry.
```


`ad-conversion-tracking/skills/ad-conversion-tracking/SKILL.md:25`

```md
## Workflow

1. **Check what exists.** Read the is-bleeding report (`https://is-bleeding.com/scan.md?url=<domain>`, see references/verification.md) for an outside view of the live site (which pixels fire, consent timing, visible server paths). Then inventory the code and platform settings: every place that sends each conversion (theme, tag manager, platform apps, backend).
2. **Choose the path** per network: platform app, direct API from your backend, server-side GTM, or a conversions router. One path per network per event, or a shared id. See server-side-architecture.md.
3. **Implement** with the reference for each network and platform below.
4. **Verify** with each network's test tool, Accept and Reject runs, and a re-scan. See verification.md.
```


## Reading order

- [Keep browser and server conversions aligned](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`7029737f249815b2a3f119395e2959486a9ab5a0` · Markdown · MIT License

The source contains 18 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/ad-conversion-tracking`.
