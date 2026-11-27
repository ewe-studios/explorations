# Scripts and developer workflow

Root `vp` tasks coordinate local setup, demo data, development, tests, screenshots, and deployment support. Most tasks are deliberately uncached because they mutate databases or start long-running processes.

## Task inventory

`vite.config.ts` defines nine root tasks.

| Task | Command and effect | Cache |
|---|---|---|
| `setup` | Write local environment files and migrate both databases | Disabled |
| `demo` | Seed shop then affiliate fixtures, resetting local data | Disabled |
| `demo:production` | Replace deployed data with demo rows | Disabled |
| `dev` | Start workspace development tasks in parallel | Disabled |
| `install:browser` | Install Chromium and operating-system dependencies | Disabled |
| `test:dev` | Run the 31 development tests | Source-based cache |
| `test:streams` | Run protocol and subscription suites | Disabled |
| `test:stripe` | Run four real Stripe test-mode cases | Disabled |
| `screens` | Capture desktop and phone screenshots | Disabled |

```ts
// vite.config.ts:11-27
setup: {
  command: ["vpx scripts/setup.ts", "vp run affiliates#db:migrate", "vp run shop#db:migrate"],
  cache: false,
},
demo: {
  command: ["vp run shop#db:seed", "vp run affiliates#db:seed"],
  cache: false,
},
"demo:production": { command: "vpx scripts/demo-production.ts", cache: false },
dev: { command: "vp run -r --parallel dev", cache: false },
"install:browser": { command: "playwright install --with-deps chromium", cache: false },
```

Run tasks from the repository root unless a package-specific command is named. `vp run <task>` can also locate root tasks from another workspace directory.

```mermaid
flowchart TD
    N[New clone] --> S[setup]
    S --> D[demo]
    D --> V[dev]
    V --> C[screens]
    W[Stream changes] --> TS[test:streams]
    W --> TD[test:dev]
    M[Money or application changes] --> TD
    P[Payment integration changes] --> TX[test:stripe with test keys]
    X[Demo deployment only] --> DP[demo:production after table-map repair]
```

The diagram separates read-only verification from commands that reset data or create external objects.

## Package-level commands

Shop and affiliate packages provide:

- `vp dev` through `dev`.
- `vp build` through `build`.
- `void prepare` through `postinstall`.
- `void db migrate` through `db:migrate`.
- `void db seed --yes` through `db:seed`.
- `tsc` through `typecheck`.

The hub omits `build`, `db:migrate`, and `db:seed`. It has `dev`, `postinstall`, and `typecheck`.

Root `check:types` runs package `typecheck` tasks in parallel across the workspace. Root `typecheck` checks the end-to-end project and root project directly.

## Setup is safe to rerun

`vp run setup` first runs `scripts/setup.ts`. It reads each application's `.env` when present. Missing files and values are created.

Shared host and hub tokens are selected once and copied to every required application. Other generated secrets are independent random 32-byte values encoded as hexadecimal.

```ts
// scripts/setup.ts:49-65
for (const [app, values] of Object.entries(wanted)) {
  let text = read(app);
  const added: string[] = [];
  for (const [key, value] of Object.entries(values)) {
    const current = valueIn(text, key);
    if (current !== undefined && (sharedOf(key) ?? current) === current) continue;
    text =
      current !== undefined
        ? text.replace(new RegExp(`^${key}=.*$`, "m"), `${key}=${value}`)
        : `${text}${text && !text.endsWith("\n") ? "\n" : ""}${key}=${value}\n`;
    added.push(key);
  }
  if (added.length) {
    writeFileSync(`${app}/.env`, text);
    console.log(`${app}/.env: ${added.join(", ")}`);
  }
}
```

The script changes only keys with missing or inconsistent values. It preserves unrelated file content. Run it after pulling new migrations because the task also migrates both databases.

Setup does not create Stripe selling or payout keys. Local development can still run without real payment calls.

## Local demo data

`vp run demo` resets and seeds both databases. Shop seed runs first because it creates host users through Better Auth. Affiliate seed then creates partner records linked to those user identifiers.

The fixture module supplies public demo accounts and `DEMO_PASSWORD`. The service clock uses `DEMO_NOW` when pinned. Otherwise, fixture dates are relative to seed execution time.

The affiliate seed batches inserts according to column count. It writes all timestamps explicitly. Generated clicks use fixed random seed 2026, while monetary fixtures are literal values.

Do not run this command against a database containing data you need. It is a reset, not an additive import.

## Development servers and screenshots

`vp run dev` starts workspace development tasks recursively and in parallel. Default public addresses are:

- Shop at `http://localhost:5173`.
- Affiliate service at `http://localhost:5174`.
- Hub reachable through local service bindings.

`vp run screens` requires that development system and demo data. It signs in as Maya, Sam, Chris, and the administrator through Better Auth.

The script deletes and recreates `.screens`. It captures full-page images at desktop size 1280 by 860 and through iPhone 15 emulation.

```ts
// scripts/screens.ts:47-61
const browser = await chromium.launch();
for (const [device, options] of [
  ["desktop", { viewport: { width: 1280, height: 860 }, userAgent: CHROME }],
  ["phone", devices["iPhone 15"]],
] as const) {
  const context = await browser.newContext(options);
  const page = await context.newPage();
  page.on("pageerror", (err) => console.error(`page error: ${err.message}`));
  const shot = async (name: string, url?: string) => {
    if (url) await page.goto(url, { waitUntil: "networkidle" });
    await page.screenshot({ path: `${OUT}/${name}-${device}.png`, fullPage: true });
    console.log(`${OUT}/${name}-${device}.png`);
  };
```

The script visits signed-out pages, application states, partner pages, and every administrator tab. Browser console page errors are logged. The screenshots are design aids, not image-comparison tests.

## Test workflow

Install Chromium once with `vp run install:browser`. Then use the narrowest relevant suite:

```sh
vp run test:streams
vp run test:dev
vp run test:stripe
```

`test:dev` uses source-aware caching. It excludes `.e2e`, `.wrangler`, `.void`, and Node.js cache paths. Delete `.e2e` manually when a fresh copied system is required.

`test:streams` has no task cache because it starts and restarts a real stream application. `test:stripe` requires two test-mode keys and creates external test objects.

Continuous integration runs type and lint checks, browser installation, streams tests, and development tests. It does not run real Stripe tests or deploy applications.

## Production demo replacement pipeline

`scripts/demo-production.ts` performs these steps for shop and affiliate applications:

1. Run local `void db seed --yes`.
2. Export rows without schema into `.demo/{app}.sql`.
3. Generate `.demo/{app}-production.sql` with deletes and reordered inserts.
4. Execute that file against the remote database with `--yes`.

The script requires `void cloudflare login`. It also changes local databases during seeding.

`parentsFirst()` reverses the deletion-oriented table list for insertion. Unknown exported tables cause an error instead of a partial remote plan.

```ts
// scripts/demo-production.ts:61-76
mkdirSync(".demo", { recursive: true });
for (const [app, tables] of Object.entries(APPS)) {
  const exported = `.demo/${app}.sql`;
  const load = `.demo/${app}-production.sql`;
  voidIn(app, ["db", "seed", "--yes"]);
  voidIn(app, ["db", "export", "--no-schema", "--output", `../../${exported}`]);
  writeFileSync(
    load,
    [
      ...[...tables.clear, ...tables.load].map((table) => `DELETE FROM "${table}";`),
      ...parentsFirst(readFileSync(exported, "utf8"), tables),
    ].join("\n"),
  );
  voidIn(app, ["db", "execute", "--remote", "--file", `../../${load}`, "--yes"]);
  console.log(`${app}: the deployed database now has the demo data`);
}
```

### Current schema drift blocks the script

The affiliate list lacks `venues` and `events`. Current seeds export both, so `parentsFirst()` rejects the unknown inserts.

A corrected deletion order must place `events` before `venues`, and both before `partners`. Reversal then inserts partners, venues, and events before dependent sales and other rows.

Do not run this script expecting the current schema to work unchanged. It is destructive even before its table-list defect is fixed.

## Deployment workflow

Deploy hub first so application bindings have a target. Synchronize each application's secrets with `void secret sync <file>`. Deploy with `void deploy --platform cloudflare`.

The current hub migration plan adds a shop `--atomic` deployment to remove moved Durable Objects from its lock state. The affiliate service follows the shop. Commit changed lock files after deployment.

No root task wraps deployment. This keeps secret synchronization and resource-changing commands explicit.

## Plans are historical evidence, not current behavior

`plans/` contains eight dated design documents. They record decisions, measurements, and unfinished work at their writing times.

Use source code for current behavior. The newest hub plan is especially useful for deployment order and test-performance history. Its measurements are not fresh verification.

## Recommended change workflow

```mermaid
flowchart TD
    C[Change source] --> S[Run setup after environment or migration changes]
    S --> T[Run narrow tests]
    T --> F[Run full checks and development suite]
    F --> R[Review Activity and outcome behavior]
    R --> X[Run Stripe tests when payment behavior changes]
    X --> D[Synchronize secrets and deploy hub first]
    D --> L[Commit updated lock files]
```

A practical sequence is:

1. Run `vp run setup` after dependency, environment, or migration changes.
2. Reset local fixtures with `vp run demo` when deterministic data is needed.
3. Use `vp run test:streams` for protocol work.
4. Use `vp run test:dev` for application and money work.
5. Use real Stripe tests only with designated test accounts.
6. Run `vp check` and `vp run check:types` before completion.
7. Treat deployment and production-demo commands as separate, destructive operations.

**Aha:** The task system distinguishes fast replay from real side effects. Development tests can use source-aware caching, while demo, screenshots, protocol, and Stripe tasks never replay a cached success. This reduces repeated setup without hiding changed external state.

## Related documents

[Test strategy](18-test-strategy.md) explains the environments behind each test task. [Configuration and deployment](17-configuration-deployment.md) explains secrets and resources. [Work-in-progress boundaries](20-work-in-progress.md) lists script and deployment defects.

## Next document

Continue to [Work-in-progress boundaries](20-work-in-progress.md) for the difference between working paths and unfinished operations.
