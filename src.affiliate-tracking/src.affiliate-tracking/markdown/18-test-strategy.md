# Test strategy

Three test projects exercise the repository at different boundaries. Development tests use real local applications, databases, queues, and streams. Stripe tests use real Stripe test accounts. Protocol tests use a real Void stream application.

## Test-project inventory

`vite.config.ts` defines three projects. Files do not run in parallel because one program's reset, payout, and scheduled operations affect shared state.

| Project | Command | Test files | Timeout and hooks |
|---|---|---:|---|
| `dev` | `vp run test:dev` | 11 files with 31 tests | 120,000 milliseconds per test; 180,000 for hooks |
| `streams` | `vp run test:streams` | Two suites, including external conformance cases | 60,000 milliseconds per test; 120,000 for hooks |
| `stripe` | `vp run test:stripe` | One file with four tests | 120,000 milliseconds per test; 180,000 for hooks |

```ts
// vite.config.ts:60-101
test: {
  projects: [
    {
      test: {
        name: "dev",
        include: ["e2e/dev/*.test.ts"],
        globalSetup: ["e2e/dev/setup.ts"],
        setupFiles: ["e2e/dev/each-file.ts"],
        pool: "forks",
        testTimeout: 120_000,
        hookTimeout: 180_000,
        fileParallelism: false,
      },
    },
    {
      test: {
        name: "streams",
        include: ["packages/streams/test/*.test.ts"],
        pool: "forks",
        testTimeout: 60_000,
        hookTimeout: 120_000,
        fileParallelism: false,
      },
    },
    {
      test: {
        name: "stripe",
        include: ["e2e/stripe/*.test.ts"],
        globalSetup: ["e2e/stripe/setup.ts"],
        setupFiles: ["e2e/dev/each-file.ts"],
        pool: "forks",
        testTimeout: 120_000,
        hookTimeout: 180_000,
        fileParallelism: false,
      },
    },
  ],
},
```

The external conformance suite determines its own case count. The six repository subscription tests are separate from that external suite.

This document inventories tests at the source commit. It does not claim a new test execution during this exploration.

## Development-system lifecycle

`e2e/apps.ts` starts hub, affiliate service, and shop once per suite. It uses free local ports and unique Worker names ending in `e2e`. Service bindings therefore stay inside the test system.

The suite uses a retained `.e2e/{suite}` copy. Source files are refreshed each run. Generated files, local environment files, build output, local databases, and `void.lock.json` are excluded from copying.

An installed-package hash combines `pnpm-lock.yaml` and workspace package manifests. A changed hash removes the retained copy. Otherwise, the copy and its prepared resources are reused.

```ts
// e2e/apps.ts:166-175
function installed(): string {
  const hash = createHash("sha256").update(readFileSync(join(ROOT, "pnpm-lock.yaml")));
  for (const group of ["apps", "packages"])
    for (const name of readdirSync(join(ROOT, group)).sort()) {
      const manifest = join(ROOT, group, name, "package.json");
      if (existsSync(manifest)) hash.update(readFileSync(manifest));
    }
  return hash.digest("hex");
}
```

On a fresh copy, setup runs `void prepare` for hub, affiliate service, then shop. Database migrations run for a fresh copy or changed migration filenames. Seeds run only for a fresh copy.

The hub's `.void/v3` state is removed every run. Old stream cursors and wake addresses cannot leak into a new set of ports.

Each development server receives `NODE_OPTIONS=--max-old-space-size=1024`. This bounds memory growth from three concurrent Node.js processes.

`untilReady()` polls `/api/auth/get-session` through the affiliate service. It proves that the service can resolve identity through its shop binding before tests start.

## Deterministic environment and reset

The suite sets `AFFILIATES_NOW` to `2026-11-15T12:00:00.000Z`. `AFFILIATES_NOW_FROM` is the real run-start milliseconds. The pinned day advances with elapsed real time.

Other generated settings include random host, hub, salt, and email secrets. `AFFILIATES_HOLD_DAYS` is 30. `AFFILIATES_DEMO=on` enables reset.

Before every test file, `e2e/dev/each-file.ts` calls `resetDemo()`. That helper uses the administrator's real `/admin?resetDemo` action through the Activity bus.

```ts
// e2e/dev/each-file.ts:13-28
const system = inject("system");
if (system) {
  globalThis.apps = { ...system, now: () => systemNow(system) };
  const { closeBrowsers, startTest } = await import("./helpers.ts");
  const { closeBus, resetDemo } = await import("./bus.ts");
  beforeAll(resetDemo);
  beforeEach(() => {
    startTest();
    onTestFailed(() => {
      console.log(`--- what the apps printed ---\n${systemOutput(system)}`);
    });
  });
  afterAll(closeBrowsers);
  afterAll(closeBus);
}
```

Reset deletes changed business data and reloads fixtures. The shop subscriber removes non-demo users and clears opt-outs. Each file therefore starts from one known program state.

Failed tests print the last 20,000 characters of application logs. Browsers and Activity watchers close after each file.

```mermaid
sequenceDiagram
    participant R as Test runner
    participant C as Retained application copy
    participant D as Demo reset action
    participant T as Test file
    R->>C: Refresh source and settings
    R->>C: Start hub, service, and shop
    R->>C: Wait for identity binding
    R->>D: Reset through real admin action
    D-->>R: Activity reports done
    R->>T: Run tests sequentially
    T->>D: Next file resets again
    R->>C: Stop processes after suite
```

## Stream-based development tests

`e2e/dev/bus.ts` is the main non-browser interface. A watcher signs in through Better Auth and reads the same Activity and state streams as a page.

`watch()` starts Activity at offset `now` with Server-Sent Events. It folds each validated event into actions.

`during()` sends an operation and waits for a new titled action to leave `running`. Failed actions throw with their steps. No fixed sleep decides when business work is complete.

```ts
// e2e/dev/bus.ts:128-144
async during<T>(title: string, send: () => Promise<T>, { step }: { step?: string } = {}) {
  const before = new Set(actions.keys());
  const sent = await send();
  for (;;) {
    const action = [...actions.values()].find(
      (a) =>
        !before.has(a.id) &&
        a.title === title &&
        (!step || a.steps.some((s) => s.name === step)) &&
        a.state !== "running",
    );
    if (action?.state === "failed") throw new Error(`failed: ${text(action)}`);
    if (action) return sent;
    await new Promise<void>((resolve) => woken.push(resolve));
  }
},
```

`state()` reads new Durable State events and applies them to `MaterializedState`. Tests can inspect current sales, payouts, partners, links, referrals, and events without querying implementation databases directly.

This verifies the public outcome contract as well as business behavior. A test can fail if a database row changes but its expected outcome event never arrives.

## Development coverage by file

| File | Main behavior proved |
|---|---|
| `activity.test.ts` | Administrator pane shows completed actions |
| `demo.test.ts` | Seeded money, roles, and administrator view |
| `events.test.ts` | Venue-first publication, email, organiser and affiliate shares, role conflict |
| `flows.test.ts` | Applications, referral cookies, links, signup persistence, paid sales, disputes, fraud, suspension |
| `hold.test.ts` | Daily hold release selects only eligible sales |
| `money.test.ts` | Rule tiers, caps, renewals, and tax-exclusive commission |
| `pages.test.ts` | Impersonation, event pages, phone layout, click counting, event figures, organiser page |
| `payouts.test.ts` | Payout run and no duplicate second run |
| `refunds.test.ts` | Refund before payout and clawback after payout |
| `skeleton.test.ts` | Host-only interface rejects a missing or wrong token |
| `streams.test.ts` | Administrator live-stream reads and non-administrator rejection |

The 31 tests cover normal behavior and several failure paths. They do not prove every concurrent race or every configuration combination.

## Browser verification without false automation clicks

Playwright tests use a normal Chrome user-agent string. The referral route deliberately treats `HeadlessChrome` as automated. A default headless user agent would therefore suppress the click behavior under test.

```ts
// e2e/dev/helpers.ts:30-37
const USER_AGENT =
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36";

let launched: Promise<Browser> | undefined;
const browser = () => (launched ??= chromium.launch({ args: ["--disable-dev-shm-usage"] }));
```

The `--disable-dev-shm-usage` argument avoids small shared-memory failures in containers.

Browser helpers wait for `#app[data-hydrated="true"]` before interaction. Page actions wait for their actual HyperText Transfer Protocol response. Activity helpers wait for `data-state` and then `data-page=fresh`.

Any response with status 500 or above from either application fails the test immediately. Open pages close, and pending waits receive the failure. Browser console errors are collected for inspection.

## Development Stripe-event construction

Most development tests do not call Stripe. They create correctly signed test events with the installed Stripe Software Development Kit.

`sendStripeEvent()` constructs an event with random identifier, type, creation time, object, and installed application programming interface version. It generates a real webhook signature with the run's secret and posts to `/api/auth/stripe/webhook`.

```ts
// e2e/dev/helpers.ts:490-500
const signature = await Stripe.webhooks.generateTestHeaderStringAsync({
  payload,
  secret: globalThis.apps.webhookSecret,
});
const res = await fetch(`${SHOP}/api/auth/stripe/webhook`, {
  method: "POST",
  headers: { "stripe-signature": signature },
  body: payload,
});
if (!res.ok) throw new Error(`${type}: ${res.status} ${await res.text()}`);
return res;
```

The Better Auth plugin verifies that signature before publication. Tests then wait for the corresponding `Stripe {type}` Activity step. This tests the real verification and asynchronous route without requiring network access to Stripe.

`paidSession()` supplies a paid Checkout outline with amount 5,000 cents, no tax, random identifiers, customer data, discounts, and metadata. Individual tests override fields for their scenario.

## Real Stripe test mode

`vp run test:stripe` requires `STRIPE_TEST_SECRET_KEY` and `STRIPE_TEST_PAYOUTS_KEY`. Setup accepts only values beginning with `sk_test_` or `rk_test_`. Live keys are rejected.

```ts
// e2e/stripe/setup.ts:38-43
const testKey = (name: string) => {
  const key = process.env[name] ?? "";
  if (!/^(sk|rk)_test_/.test(key))
    throw new Error(`${name} must be a Stripe test-mode key (sk_test_… or rk_test_…)`);
  return key;
};
```

Setup creates a real 10-percent, single-use coupon in the selling test account. It reads the payouts account's available-balance currency. Both applications receive the appropriate keys and coupon.

The Stripe command-line tool supplies a webhook secret and forwards real Stripe events to the shop. Tests use Stripe's own Checkout page and test card. Refunds and promotion codes are real test-mode objects.

The four cases cover:

1. Partner-linked ticket purchase and pending commission.
2. Approval and payout conversion into the payouts account currency.
3. Real refund and sale status change.
4. Promotion-code creation, buyer discount, and discounted commission.

Cleanup deactivates active promotion codes for the coupon and deletes that coupon. The listener process stops after the suite.

These tests can mutate Stripe test-account objects. They must not run against live credentials.

## Protocol and subscription verification

`packages/streams/test/conformance.test.ts` calls `runConformanceTests({ baseUrl, subscriptions: true })`. The target is `packages/streams/app` under `vp dev`, not a mock.

The local subscription suite uses a real Node.js HyperText Transfer Protocol server as the webhook receiver. It adds six cases:

- Lease expiry creates a new generation and fences the old callback.
- Failed webhook delivery retries with the same wake identifier.
- Explicit links start at the current tail.
- Broad patterns discover new streams.
- Deleted subscriptions reject old callbacks and stop notifications.
- A failed delivery survives application stop and restart.

The test helper removes local `.void/v3` state before a suite. Restart testing deliberately retains later state to prove alarm recovery.

```mermaid
flowchart TD
    D[Development project] --> DB[Real D1, queues, Workers, identity]
    D --> SS[Activity and outcome streams]
    D --> BR[Playwright browser]
    S[Streams project] --> CF[External protocol conformance]
    S --> SUB[Six subscription behavior cases]
    T[Stripe project] --> API[Real Stripe test accounts]
    T --> WH[Real forwarded webhooks]
    T --> CK[Real Checkout and refunds]
```

## Continuous-integration scope

Continuous integration runs `vp check`, all TypeScript checks, browser installation, `test:streams`, and `test:dev`. It does not run `test:stripe`.

The development test task caches based on source inputs while excluding `.e2e`, `.wrangler`, `.void`, and Node.js cache output. Direct `vp test run --project dev` bypasses the task wrapper when needed.

The source plan records 31 development tests passing at 178 seconds on 2026-11-24. That is a historical measurement, not a result from this exploration.

## What these tests do not prove

- Live Stripe configuration and webhooks remain unverified.
- The current production demo script's missing venue and event tables are not covered.
- High-concurrency capacity races and click-insertion races are not stress-tested.
- Hub publication retries are not proven idempotent across uncertain responses.
- No load test establishes Cloudflare production latency or cost.
- No deployment test proves the hub lock-file migration sequence.
- No test proves that forged Activity trace headers are rejected.
- Manual payout status does not prove an external payment reached a partner.

**Aha:** Most development assertions wait on the same streams users see. This tests business state and its presentation contract together. It also means a missing outcome event can expose an observability defect that a database-only assertion would miss.

## Related documents

[Activity package](06-activity-package.md) explains the stream assertions. [Configuration and deployment](17-configuration-deployment.md) lists test credentials and continuous-integration commands. [Work-in-progress boundaries](20-work-in-progress.md) lists unverified deployment and operational areas.

## Next document

Continue to [Scripts and developer workflow](19-scripts-developer-workflow.md) for task usage and maintenance boundaries.
