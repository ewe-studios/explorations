# Activity package

The `activity` package turns requests, queues, schedules, email, and stream delivery into a shared action model. It carries trace identity across asynchronous work. Pages reconstruct those actions from durable events and refresh after completion.

## Actions, steps, and events

An **action** is something a person, Stripe, or the clock started. A **step** is one unit of work caused by that action. Steps can run in different applications and still belong to one action.

`StepStatus` has four values: `queued`, `running`, `done`, and `failed`. An action has three derived states: `running`, `done`, and `failed`.

```ts
// packages/activity/src/model.ts:11-40
export const StepStatus = z.enum(["queued", "running", "done", "failed"]);
export type StepStatus = z.infer<typeof StepStatus>;

export const Step = z.object({
  id: z.string(),
  name: z.string(),
  app: z.string(),
  status: StepStatus,
  error: z.string().nullable(),
  at: z.number(),
  setCookies: z.boolean().optional(),
});

export const Action = z.object({
  id: z.string(),
  title: z.string(),
  by: z.string().nullable(),
  startedAt: z.number(),
  state: z.enum(["running", "done", "failed"]),
  steps: z.array(Step),
  changesSession: z.boolean().default(false),
});
```

The stream stores two event types, not complete action records. `started` introduces an action. `step` reports one step's current status. Clients fold those events into current action state.

```ts
// packages/activity/src/model.ts:43-57
export const ActivityEvent = z.discriminatedUnion("type", [
  z.object({
    type: z.literal("started"),
    actionId: z.string(),
    title: z.string(),
    by: z.string().nullable(),
    at: z.number(),
  }),
  z.object({
    type: z.literal("step"),
    actionId: z.string(),
    step: Step,
  }),
]);
```

This event model permits independent applications to report into the same action. Neither application needs to update a shared activity database.

## Folding events tolerates out-of-order arrival

`apply()` creates a placeholder when a step arrives before its `started` event. The later start fills in title, actor, and start time without discarding existing steps.

A step identifier replaces its earlier value. Steps are sorted by timestamp. One special rule prevents a late `queued` event from moving a running or finished step backward.

```ts
// packages/activity/src/model.ts:85-102
let next: Action;
if (event.type === "started") {
  next = { ...current, title: event.title, by: event.by, startedAt: event.at };
} else {
  const steps = current.steps.filter((s) => s.id !== event.step.id);
  const before = current.steps.find((s) => s.id === event.step.id);
  if (before && before.status !== "queued" && event.step.status === "queued") steps.push(before);
  else steps.push(event.step);
  steps.sort((a, b) => a.at - b.at);
  next = {
    ...current,
    steps,
    state: stateOf(steps),
    changesSession: current.changesSession || Boolean(event.step.setCookies),
  };
}
actions.set(next.id, next);
```

Action state is derived in this order:

1. Any failed step makes the action failed.
2. Otherwise, any queued or running step makes it running.
3. Otherwise, it is done.

A successful retry replaces the failed step with `done`. The action can therefore change from failed to done.

`shown()` sorts actions newest first. It keeps every running or failed action. It retains only the latest 20 finished actions.

```ts
// packages/activity/src/model.ts:60-67,106-111
export const KEEP_FINISHED = 20;

function stateOf(steps: Step[]): Action["state"] {
  if (steps.some((s) => s.status === "failed")) return "failed";
  if (steps.some((s) => s.status === "queued" || s.status === "running")) return "running";
  return "done";
}

export function shown(actions: Map<string, Action>): Action[] {
  const all = [...actions.values()].sort((a, b) => b.startedAt - a.startedAt);
  const old = new Set(all.filter((a) => a.state !== "running").slice(KEEP_FINISHED));
  return all.filter((a) => !old.has(a));
}
```

The filter treats failed actions as finished because their state is not `running`. They remain visible while they are among the latest 20 finished actions.

## Trace identity travels with the work

`Trace` contains only an action identifier and viewer identifiers. It does not contain business payloads or secrets.

```ts
// packages/activity/src/trace.ts:6-19
export type Viewers = string[];
export type Trace = { actionId: string; viewers: Viewers };

export const HEADER = "x-activity";
export const current = new AsyncLocalStorage<Trace>();

export function activityHeaders(): Record<string, string> {
  const trace = current.getStore();
  return trace ? { [HEADER]: JSON.stringify(trace) } : {};
}
```

Asynchronous Local Storage carries the trace through nested asynchronous calls in one Worker request or queue message. Queue envelopes carry it between queue production and consumption. The `x-activity` header carries it between applications.

A user-started action has two viewers: the user's identifier and `admins`. Stripe and scheduled actions have only `admins`. The same event can therefore be appended to several viewer streams.

```mermaid
flowchart LR
    R[Request starts action] --> A[AsyncLocalStorage trace]
    A --> Q[Queue envelope with activity]
    A --> H[x-activity header]
    A --> P[Published event with activity]
    Q --> S[Consumer step]
    H --> T[Other application step]
    P --> W[Waiting subscriber step]
    S --> V[Viewer streams]
    T --> V
    W --> V
```

## Reporting is best effort by design

`setupActivity()` sets the application name, event sink, and optional state sink. These are module-level settings initialized when each application imports its local `src/activity.ts`.

```ts
// apps/affiliates/src/activity.ts:9-18
setupActivity({
  app: "affiliates",
  sink: async (event, viewers) => {
    await hub.append(viewers, [event], event.type === "started");
  },
  state: async (changes, viewers) => {
    await hub.append(viewers.map(stateStreamOf), changes);
  },
});
```

The shop configures only the event sink. The affiliate service also publishes state changes. Both mark the stream before a `started` event. This keeps recent activity reads bounded to the retained mark window.

`report()` catches sink failures and logs them. It never rethrows. Activity failure cannot roll back business work that already succeeded.

```ts
// packages/activity/src/server.ts:57-64
async function report(event: ActivityEvent, viewers: Viewers) {
  try {
    await sink(event, viewers);
  } catch (error) {
    console.error("activity: couldn't record", event.type, error);
  }
}
```

This is a deliberate availability choice. It also means the pane is not a complete audit log. A failed event append can leave an action or step missing.

`outcome()` has the same rule for state changes. It returns immediately outside an active trace or with no changes. It writes outcomes before the surrounding step reports `done`.

## One step wrapper defines success and failure

`asStep()` reports `running`, executes work inside the trace, then reports `done`. A thrown error becomes a `failed` event and is rethrown.

```ts
// packages/activity/src/server.ts:94-105
async function asStep<T>(trace: Trace, id: string, name: string, work: () => Promise<T>) {
  await step(trace, id, name, "running", null);
  try {
    const result = await current.run(trace, work);
    await step(trace, id, name, "done", null);
    return result;
  } catch (error) {
    await step(trace, id, name, "failed", errorText(error));
    throw error;
  }
}
```

Every wrapper uses this same lifecycle. The application receives the original result or error. Reporting does not change control flow except for an error thrown while reading the initial trace header.

`waiting()` reports a queued step for work that another application will perform later. `runStep()` resumes that step under the publisher's original trace. The shared step identifier joins the two reports.

## Request middleware

`activityMiddleware()` ignores `GET`, `HEAD`, and `OPTIONS`. It also skips stream routes, Void internals, Cloudflare internals, and application-specific prefixes.

A mutating request with `x-activity` joins the supplied action. Otherwise, middleware creates a new action. The request itself receives a random step identifier.

The response determines final status. Status 400 or above is failed. Lower status is done. `reasonOf()` extracts a useful error from JavaScript Object Notation, serialized data, or up to 300 characters of text.

```ts
// packages/activity/src/server.ts:188-205
const sent = c.req.header(HEADER);
const trace: Trace = sent ? (JSON.parse(sent) as Trace) : await start(title, await who(c));
const id = crypto.randomUUID();
await step(trace, id, title, "running", null);
try {
  await current.run(trace, () => next());
} catch (error) {
  await step(trace, id, title, "failed", errorText(error));
  throw error;
}
const failed = c.res.status >= 400;
const reason = failed ? await reasonOf(c.res) : null;
const setCookies = c.res.headers.getSetCookie().length > 0;
c.executionCtx.waitUntil(
  step(trace, id, title, failed ? "failed" : "done", reason, setCookies),
);
```

The final event runs through `waitUntil` after the response. A page should receive the response before its completion event. `setCookies` marks session-changing actions so the pane does not trigger an incompatible refresh.

The trace header is parsed without a schema or local error conversion. A malformed header can therefore fail the request before business handling.

## Queue production and consumption

The `queues` proxy starts an action when a send occurs outside an existing trace. It reports a queued step and wraps the body in a `Traced` envelope.

```ts
// packages/activity/src/server.ts:217-234
export const queues = new Proxy(
  {} as { [Q in keyof QueueMap]: { send(body: BodyOf<Q>): Promise<void> } },
  {
    get(_target, name: string) {
      return {
        async send(body: unknown) {
          const trace = current.getStore() ?? (await start(words(name), null));
          const stepId = crypto.randomUUID();
          await step(trace, stepId, name, "queued", null);
          const queue = voidQueues[name as keyof QueueMap] as unknown as {
            send(message: Traced<unknown>): Promise<void>;
          };
          await queue.send({ body, activity: { ...trace, stepId } });
        },
      };
    },
  },
);
```

`defineQueue()` unwraps each message and runs its handler through `asStep()`. The application receives a one-message view even when Void supplies a larger batch.

The wrapper tracks an explicit `ack()` or `retry()` decision. Without either decision, successful return automatically acknowledges. A thrown error automatically retries when undecided.

```ts
// packages/activity/src/server.ts:253-281
return voidQueue<Traced<Body>>(async (batch, env) => {
  for (const msg of batch.messages) {
    const { body, activity } = msg.body;
    let decided = false;
    const one: Batch<Body> = {
      queue: batch.queue,
      messages: [
        {
          body,
          ack: () => {
            decided = true;
            msg.ack();
          },
          retry: (options) => {
            decided = true;
            msg.retry(options);
          },
        },
      ],
    };
    try {
      const name = options.step?.(body) ?? batch.queue;
      await asStep(activity, activity.stepId, name, () => handler(one, env));
      if (!decided) msg.ack();
    } catch {
      if (!decided) msg.retry();
    }
  }
});
```

The caught application error is not rethrown to Void after `msg.retry()` is called. Retry behavior is expressed through the queue message application programming interface.

## Scheduled work and email

`defineScheduled()` starts one administrator-visible action per run. It wraps the schedule handler as one step with the supplied title.

`sendEmail()` delegates to Void's email sender. A successful send adds no separate step. The surrounding batch remains one step. A refused result adds a failed email step with its subject and reason.

```ts
// packages/activity/src/server.ts:302-313
export async function sendEmail(
  options: Parameters<typeof voidSendEmail>[0],
): ReturnType<typeof voidSendEmail> {
  const result = await voidSendEmail(options);
  const trace = current.getStore();
  if (trace && !result.ok) {
    const reason =
      "error" in result ? `${result.error.code}: ${result.error.message}` : "not delivered";
    await step(trace, crypto.randomUUID(), `email: ${options.subject}`, "failed", reason);
  }
  return result;
}
```

The email wrapper returns the original result. The caller decides whether an unsuccessful delivery throws and retries the batch.

## The pane resumes from server-supplied history

Page middleware puts `viewer` and optional recent `activity` into shared data. The pane folds initial events before opening its live connection. It starts live reading at the supplied offset.

```ts
// packages/activity/src/pane.tsx:105-126
const stop = new AbortController();
const all = initial ? actionsOf(initial.events) : new Map<string, Action>();
let caughtUp = Boolean(initial);
void stream<unknown>({
  url: new URL(`/streams/${viewer}`, location.origin).href,
  offset: initial?.offset ?? "-1",
  live: "sse",
  signal: stop.signal,
  onError: (error) => {
    if (error instanceof FetchError && (error.status === 401 || error.status === 403)) return;
    setLive("reconnecting");
    return {};
  },
})
```

Server-Sent Events keep one connection open. Authorization occurs when it opens. A 401 or 403 stops reconnection. Other errors display `reconnecting`, and the client resumes from its current position.

Without initial history, the pane starts at `-1`. With initial history, events between page rendering and connection setup are read after that saved offset. This closes the connection-start gap.

```mermaid
sequenceDiagram
    participant P as Page middleware
    participant H as Hub recent read
    participant B as Browser pane
    participant S as Application stream route
    P->>H: Recent viewer events and offset
    H-->>P: History through offset 40
    P-->>B: Initial actions and offset 40
    B->>S: Server-Sent Events from offset 40
    S-->>B: Events after page rendering
    B->>B: Fold events and derive actions
    B->>B: Refresh page data after completion
```

Initial catch-up does not refresh page data. Only a later action-state transition to done or failed triggers refresh. Session-changing actions are excluded.

## Refresh coordination and test state

The pane waits for router navigation to become idle before refreshing. It runs one refresh at a time. A completion during refresh requests one more pass.

`data-live` reports `connecting`, `connected`, or `reconnecting`. `data-page` reports `fresh` or `reloading`. Each action exposes `data-action`, `data-title`, `data-by`, and `data-state`. Each step exposes `data-step` and `data-state`.

The pane stores only its open or closed preference in local browser storage. Durable action data remains in hub streams. On wide screens, the open pane occupies 24 rem at the right. On narrow screens, it overlays the page.

**Aha:** Activity is a projection, not a second transactional database. Events arrive independently and can be missing. The client rebuilds action state by identifier and timestamp. This avoids cross-application transactions but requires operators to treat the pane as observability, not proof of every business effect.

## Related documents

[Stream routes and clients](14-stream-routes-clients.md) explains viewer authorization and followed-work traces. [Domain and event models](08-domain-event-models.md) defines activity and outcome payloads. [Queues and scheduled work](12-queues-scheduled-work.md) shows every instrumented consumer.

## Next document

Continue to [Streams package](07-streams-package.md) for the durable delivery mechanism beneath activity reporting.
