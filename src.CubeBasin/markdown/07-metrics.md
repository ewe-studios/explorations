# Define conversion and revenue without double counting

A metric needs a population, a unit and a rule for repeated events. Apply the following example to the Icelight Events definition before displaying a currency symbol.

```mermaid
flowchart TD
    N0["Observed message"] --> N1["Deduplicate delivery"] --> N2["Link purchase"] --> N3["Reconcile payment"]
```

| Event row | Message | User | Event | Revenue |
|---|---|---|---|---|
| 1 | m1 | u1 | Purchase Completed | 50 |
| 2 | m1 | u1 | Purchase Completed | 50 |
| 3 | m2 | u1 | Quote Viewed | 20 |
| 4 | m3 | u2 | Checkout Started | absent |


Source `icelight/workers/query-api/src/query/cubes/events.ts:123`

```ts
      count: {
        name: 'count',
        title: 'Total Events',
        type: 'count',
        sql: events.messageId as any,
      },
      uniqueUsers: {
```


Source `icelight/workers/query-api/src/query/cubes/events.ts:145`

```ts
        synonyms: ['orders', 'sales', 'conversions'],
        type: 'count',
        sql: events.messageId as any,
        filters: [() => eq(events.event, 'Purchase Completed') as any],
      },
      // Revenue measures (only if revenue field is configured)
      ...(revenueField ? {
```


Source `icelight/workers/query-api/src/query/cubes/events.ts:153`

```ts
          name: 'totalRevenue',
          title: 'Total Revenue',
          description: 'Sum of the revenue property, in USD',
          synonyms: ['revenue', 'sales'],
          type: 'sum',
          sql: jsonExtract('properties', revenueField.path, 'number') as any,
        },
```

For four stored rows the count is four. There are two distinct known users. The purchase filter matches two rows. It compares the event name without an additional type predicate. When the revenue property is configured, the sum uses the extracted numeric property across the query population. With the illustrated values the sum is 120. Filtering to purchase names yields 100. Deduplicating m1 first yields 50. Settlement still requires provider confirmation.



```mermaid
flowchart TD
    N0["Eligible identities"] --> N1["Ordered checkout"] --> N2["Paid within window"] --> N3["Conversion rate"]
```

The local 0.10.1 compiler emitted a conditional count, a separate sum and a separate average for the three measures in one load. Only the count contained the Purchase Completed condition. The average expression used a zero fallback. For the sample, the three numeric entries give an average of 40. Show the number of qualifying values beside an average to distinguish a measured zero from no observations.

**Key insight.** Counting distinct identifiers repairs only a count. It leaves a duplicated sum unchanged. A distinct sum also loses separate payments of equal value. Produce one authoritative row per payment transition and then sum it.

## Proposed event contract

Keep the original event alongside a curated table. A curated row records tenant, producer, message identifier, event version, business key, effective time, receipt time and processing version. Resolve the tenant from a trusted sender. Never use a client property to select access. Use integer minor units and a currency code for payments. Keep each currency separate.

1. Use the tuple of tenant, producer and message identifier to detect repeated delivery.
2. Compare normalized payloads for the same key. Keep the first valid copy. Quarantine a conflicting copy instead of overwriting it.
3. Use the provider payment key and transition identifier to reconcile separate notifications about the same business action.
4. Apply reversals as signed corrections. Retain the original effective date and the correction date for separate reporting policies.

## Specify a reproducible funnel

Choose a cohort of signed-in users who started checkout in a fixed week in Coordinated Universal Time. Count the first start for each tenant and user. Require the same checkout key and a successful later payment within 24 hours. A payment before the start is ineligible. An unfinished 24-hour window is pending. Report pending users separately.

If 80 users have complete windows and 20 pay, conversion is 25 percent. A second successful payment by one buyer changes revenue only. Keep anonymous visitors in a separate funnel unless a verified identity link exists. Recompute the cohort when a late event changes the first start.

For retention, keep the original cohort as the denominator and count each returning identity once per interval. For averages, merge the sums and observation counts. For distinct users, compute the union of user keys or use a tested mergeable representation. Adding daily distinct counts repeats returning users.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](08-live-history.md)
