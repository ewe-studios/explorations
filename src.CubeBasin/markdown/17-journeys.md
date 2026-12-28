# 4. Measure conversion, journeys and retention

A count answers “How many records?” A funnel asks “Which people completed a sequence?” A flow asks “What happened around this step?” Retention asks “Who came back?” Use the same small population for all four and watch the denominator change.

## Work from a tiny event diary

Assume all five users belong to one tenant, all timestamps use UTC and each checkout has a stable attempt key. Everyone starts on Monday. The observation period extends through Sunday. Treat only a verified purchase as a completion. The visit events in this exercise represent active use.

| User | Monday | Tuesday | Wednesday |
|---|---|---|---|
| Ada | Start 09:00, buy 09:10 | Visit | Visit |
| Ben | Start 09:00, view help 09:05 | Visit | Buy 09:00 |
| Chi | Start 09:00, buy 09:30, repeat delivery of same order | None | Visit |
| Dee | Buy 08:00 for an earlier attempt, start 09:00 | None | None |
| Eli | Start 09:00 | None | None |

There are five starts and five purchase deliveries across these three days. Dividing the two gives 100 percent. Deduplicating Chi leaves four orders. Dividing four by five still gives the wrong conversion for a one-hour checkout. Dee paid before this attempt. Ben paid two days later. Only Ada and Chi complete the specified journey in time. The answer is **2 of 5, or 40 percent**.

## Begin with descriptive counts

Use the query Worker’s semantic endpoint for named measures. Ask for activity grouped by event. The body goes to `POST /cubejs-api/v1/load` on the event host. Run it on a small isolated dataset or add an explicit time range. The diary above is a teaching fixture and is not preloaded in the application.

```json
{"query":{"measures":["Events.count","Events.uniqueUsers"],"dimensions":["Events.event"],"timeDimensions":[{"dimension":"Events.timestamp","dateRange":["2026-10-01","2026-10-07"]}]}}
```

A person can appear in several groups. Adding the unique-user counts for starts and purchases counts some people twice. Recompute distinct users over the desired population. The anonymous and identified counts also overlap when someone signs in. Identity stitching requires its own policy and evidence.

Source `icelight/workers/query-api/src/query/cubes/events.ts:122`

```ts
    measures: {
      count: {
        name: 'count',
        title: 'Total Events',
        type: 'count',
        sql: events.messageId as any,
      },
      uniqueUsers: {
        name: 'uniqueUsers',
        title: 'Unique Users',
        type: 'countDistinct',
        sql: events.userId as any,
      },
      uniqueAnonymous: {
        name: 'uniqueAnonymous',
        title: 'Unique Anonymous',
        type: 'countDistinct',
        sql: events.anonymousId as any,
      },
```

The purchase measure checks a specific event label. The revenue measure separately sums a property when configured. If an abandoned checkout records a price in `revenue`, that price can inflate the total. Use a different property for quoted prices, restrict the revenue population, deduplicate, and separate currencies. Verify the emitted SQL before naming a card “Sales”.

Source `icelight/workers/query-api/src/query/cubes/events.ts:141`

```ts
      purchases: {
        name: 'purchases',
        title: 'Purchases',
        description: 'Number of "Purchase Completed" track events',
        synonyms: ['orders', 'sales', 'conversions'],
        type: 'count',
        sql: events.messageId as any,
        filters: [() => eq(events.event, 'Purchase Completed') as any],
      },
      // Revenue measures (only if revenue field is configured)
      ...(revenueField ? {
        totalRevenue: {
          name: 'totalRevenue',
          title: 'Total Revenue',
          description: 'Sum of the revenue property, in USD',
          synonyms: ['revenue', 'sales'],
          type: 'sum',
          sql: jsonExtract('properties', revenueField.path, 'number') as any,
        },
```

## Build a funnel

The next examples describe the local Drizzle Cube library at 0.19.0. The two example Workers pin older releases. Confirm member availability, execution mode and SQL support against the actual service before relying on advanced modes. The following object is a funnel configuration fragment for the library. It is not a complete HTTP request.

```json
{
  "bindingKey": "Events.userId",
  "timeDimension": "Events.timestamp",
  "steps": [
    {"name":"Started","filter":{"member":"Events.event","operator":"equals","values":["Checkout Started"]}},
    {"name":"Paid","filter":{"member":"Events.event","operator":"equals","values":["Purchase Completed"]},"timeToConvert":"PT1H"}
  ],
  "includeTimeMetrics": true
}
```

`PT1H` means one hour. The binding key decides what progresses between steps. With user ID, a user can start on a phone and pay on a laptop. That can also accidentally match two different attempts. For an attempt-based metric, expose and validate the attempt dimension first. Exclude missing keys and report how many events were ineligible.

Source `drizzle-cube/src/server/types/funnel.ts:11`

```ts
export interface FunnelStepSingleCube {
  /** Step display name */
  name: string

  /** Filter conditions for this step */
  filter?: Filter | Filter[]

  /**
   * Time window constraint - max duration from previous step.
   * Format: ISO 8601 duration (e.g., "P7D" for 7 days, "PT1H" for 1 hour)
   */
  timeToConvert?: string
}
```

Source `drizzle-cube/src/server/types/funnel.ts:71`

```ts
  timeDimension: string | FunnelTimeDimensionMapping[]

  /** Ordered array of funnel steps (minimum 2) */
  steps: FunnelStep[]

  /** Include time-to-convert metrics in results (default: false) */
  includeTimeMetrics?: boolean

  /**
   * Global time window - all steps must complete within this duration
   * from the first step. Format: ISO 8601 duration.
   */
  globalTimeWindow?: string
}
```

```mermaid
flowchart TD
 A[Five Monday starts] --> B{Later purchase for this attempt?}
 B -->|No| C[Dee and Eli]
 B -->|Yes| D{Within an hour?}
 D -->|No| E[Ben]
 D -->|Yes| F[Ada and Chi]
```

For Ada and Chi the delays are 10 and 30 minutes. The mean among converters is 20 minutes. It excludes three starters. Report the conversion rate next to the delay. A product can appear faster when slow customers simply stop completing checkout. For a three-step funnel, also distinguish completion relative to the previous step from completion relative to all starters.

## Explore a flow

Center a flow on checkout start. Choose one preceding and one following action. Ben’s next action is help. Ada’s and Chi’s next action is purchase. Dee’s earlier purchase can appear on the left, which explains why the ordinary event counts were misleading. A diagram can suggest a usability investigation. It cannot establish that opening help caused a delay.

Source `drizzle-cube/src/server/types/flow.ts:36`

```ts
  startingStep: {
    /** Display name for the starting step */
    name: string
    /** Filter(s) that identify events for this starting step */
    filter?: Filter | Filter[]
  }

  /** Number of steps to explore BEFORE the starting step (0-5) */
  stepsBefore: number

  /** Number of steps to explore AFTER the starting step (0-5) */
  stepsAfter: number

  /**
   * Event dimension that categorizes events (e.g., 'Events.eventType')
   * This dimension's values become the node labels in the Sankey diagram
   */
  eventDimension: string
```

```mermaid
flowchart LR
 A[Earlier purchase] --> B[Start]
 C[Other previous state] --> B
 B --> D[Purchase next]
 B --> E[Help next]
 B --> F[No next action observed]
```

This diagram illustrates the diary. The missing-next-action branch is a reporting choice. Check how the actual engine represents terminal paths. Choose a consistent ordering for equal timestamps, decide whether repeated screen views collapse and cap high-cardinality labels. A URL containing one order ID per visit makes a chart unreadable and can expose private data.

## Measure return behavior

A cohort is a group that entered under the same rule during the same period. Use the five Monday starters as the cohort. Define qualifying activity narrowly as a visit. On Tuesday Ada and Ben return. On Wednesday Ada and Chi return. Classic day-one retention is 2/5 and classic day-two retention is also 2/5. The people changed.

Rolling day-one retention counts anyone with a qualifying visit on Tuesday or later in the observed window. Ada, Ben and Chi qualify, so the answer is 3/5. Ben’s purchase does not qualify as a visit under this definition. Changing the activity filter changes the answer.

Source `drizzle-cube/src/server/types/retention.ts:78`

```ts
  /**
   * Retention type:
   * - 'classic': User returned exactly in period N (bounded)
   * - 'rolling': User returned in period N or any later period (unbounded)
   */
  retentionType: 'classic' | 'rolling'

  /**
   * Optional filters on cohort entry events.
   * Applied when identifying which users enter the cohort.
   */
  cohortFilters?: Filter | Filter[]

  /**
   * Optional filters on return activity events.
   * Applied when checking for user activity in each period.
   */
  activityFilters?: Filter | Filter[]
```

A customer who started ten minutes ago cannot have completed a seven-day observation period. Display that cell as pending. Comparing an immature cohort with a mature one produces a predictable false decline. Write down the time zone, start rule, return rule, window and observation cutoff with the chart.

**Exercise.** Change the funnel window to 72 hours. Ben now qualifies. The answer becomes 3/5. Dee still fails because the purchase predates this attempt. Now add a sixth start thirty minutes before data collection stops. Keep it pending for the one-hour metric. Publish five eligible starts and one pending start so readers can see the missing observation.

[Revenue calculations](07-metrics.md) · [How the planner handles two facts](../drizzle-cube/markdown/11-plan.md)

[Previous lesson](16-collect.md) · [Course map](README.md) · [Next lesson](18-ship.md)
