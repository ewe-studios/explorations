# Repository map

This document maps every directory of the affiliate-tracking repository to its purpose. It lists the six workspace packages, their dependency links, and where each kind of file lives. Read [System overview](00-overview.md) first for the system's purpose and deployed topology. The applications use Void, the Cloudflare application framework, and `vp`, its command-line tool.

The repository is one pnpm workspace at commit `0448ca2`. The package manager is pnpm version 12.18.0 (`package.json:25`). The pinned Node.js version is 24.22.2 (`.node-version:1`).

## Workspace membership

Three globs admit directories into the workspace. The third glob exists only for package test applications.

```yaml
# pnpm-workspace.yaml:1-5
packages:
  - apps/*
  - packages/*
  # A package's own Void app, which its tests run it in (packages/streams/app).
  - packages/*/app
```

Six packages match these globs. Each one is private and uses ECMAScript modules.

| Package | Directory | Role |
|---|---|---|
| `shop` | `apps/shop` | Example host application. Sells event tickets. |
| `affiliates` | `apps/affiliates` | The affiliate service application. Owns partners and payouts. |
| `hub` | `apps/hub` | The stream hub Worker. Holds streams and subscriptions. |
| `activity` | `packages/activity` | Shared package. Reports actions and their steps to pages. |
| `streams` | `packages/streams` | Shared package. Stream subscriptions, offsets, and signing. |
| `streams-app` | `packages/streams/app` | Small deployable Void app. Hosts the streams tests. |

The root package is not a workspace member. It holds the repository-wide scripts and the task list.

```json
// package.json:5-8
  "scripts": {
    "check:types": "vp run --filter './**' --parallel typecheck",
    "typecheck": "tsc -p e2e && tsc -p ."
  },
```

The root also installs shared test tooling. That list includes Playwright, the Stripe command line tool, and the Durable Streams client packages (`package.json:9-24`).

## Dependency graph

Workspace links use `workspace:*`. Applications link to shared packages. They also link to other applications whose typed client modules they import. The shop imports the `affiliates` and `hub` clients. The affiliate service imports the `hub` client.

```mermaid
flowchart LR
    SHOP[shop] --> AFF[affiliates]
    SHOP --> HUB[hub]
    SHOP --> ACT[activity]
    AFF --> HUB
    AFF --> ACT
    AFF --> STR[streams]
    HUB --> STR
    ACT --> HUB
    ACT --> STR
    SAPP[streams-app] --> STR
```

The graph has three notable properties. First, the `streams` package depends on nothing else in the workspace. Second, the `shop` never imports `streams` directly. It reaches streams through the `affiliates` and `hub` packages. Third, the `activity` package links to the `hub` client and the `streams` subscriber helpers. Its default event sink therefore reaches the control plane through the hub.

```mermaid
flowchart TD
    DEV[Development tests] --> SHOP[Local shop instance]
    DEV --> AFF[Local affiliate instance]
    DEV --> HUB[Local hub instance]
    STREAMS[Protocol tests] --> SAPP[streams-app]
    SHOP --> ACT[activity package]
    AFF --> ACT
    ACT --> HUB
    HUB --> STR[streams package]
    SAPP --> STR
```

Development tests start real local copies of all three applications, not test doubles. Protocol tests isolate the shared stream package in its own deployable test application.

The `shop` package links the `affiliates` package to import its typed client. The host calls the service through a Cloudflare service binding with that client.

```json
// apps/shop/package.json:13-19
  "dependencies": {
    "@base-ui/react": "1.9.0",
    "@better-auth/stripe": "1.7.27",
    "@fontsource-variable/geist": "5.3.0",
    "activity": "workspace:*",
    "affiliates": "workspace:*",
    "better-auth": "catalog:",
```

A `catalog:` version is resolved from the workspace's central dependency catalog, not from the package file.

The `affiliates` package re-exports three entry points for other packages. The `shop` imports `./client`. The tests import `./demo` for the shared fixtures.

```json
// apps/affiliates/package.json:5-9
  "exports": {
    "./client": "./client.ts",
    "./demo": "./demo.ts",
    "./bind": "./src/components/bind.ts"
  },
```

## Annotated tree

The tree below accounts for every directory. Comments name what each directory holds.

```text
affiliate-tracking/
├── apps/
│   ├── affiliates/              # The affiliate service (a Void app)
│   │   ├── pages/               # React pages; admin/ holds the admin page
│   │   ├── routes/              # HTTP routes; api/ groups service endpoints
│   │   ├── middleware/          # Ordered middleware (hub, host API, user, activity)
│   │   ├── queues/              # Queue consumers: on-sale, payouts, wakes
│   │   ├── crons/               # The daily scheduled task
│   │   ├── db/                  # Schema, migrations, meta snapshots, seed
│   │   │   ├── schema/          # One file per table module
│   │   │   └── migrations/      # Seven migration files, plus meta/ snapshots
│   │   └── src/                 # Domain logic; components/ for React components
│   ├── shop/                    # The example host (a Void app)
│   │   ├── pages/               # React pages; events/ holds event pages
│   │   ├── routes/              # HTTP routes; api/hub/ is the hub wake route
│   │   ├── middleware/          # One middleware: the activity pane
│   │   ├── queues/              # Queue consumers: event emails, published, wakes
│   │   ├── db/                  # Schema, five migrations, seed
│   │   └── src/                 # Domain logic and user interface components
│   └── hub/                     # The stream hub (a Void app)
│       ├── durable-objects/     # Five Durable Object classes
│       ├── routes/              # Append, publish, recent, and stream follow routes
│       ├── middleware/          # The calling-worker token check
│       ├── crons/               # The daily recheck task
│       └── src/                 # The stream protocol implementation
├── packages/
│   ├── activity/src/            # The activity model, server, pane, trace, bus
│   └── streams/
│       ├── src/                 # Subscriptions, directory, signing, handler
│       ├── test/                # Conformance and subscription tests
│       └── app/                 # The streams test deployable (a Void app)
│           ├── durable-objects/ # The same four stream Durable Object classes
│           └── routes/          # The version one stream route
├── e2e/                         # Browser and protocol tests
│   ├── dev/                     # Eleven test files against locally running apps
│   └── stripe/                  # Tests against Stripe test mode
├── scripts/                     # Setup, demo-production, and screenshots
├── plans/                       # Eight dated design plans
├── .github/                     # Continuous integration workflows and a setup action
└── .claude/                     # Editor settings
```

## Per-directory tables

### `apps/affiliates`

This application holds the service. Its package exports the host client, the demo fixtures, and a bind helper. Its scripts are `dev`, `build`, `db:migrate`, `db:seed`, and `typecheck` (`apps/affiliates/package.json:10-17`).

| Directory | Holds |
|---|---|
| `pages/` | Public pages, the error page, and `admin/` with the admin page pair. |
| `routes/api/auth/` | One catch-all route that forwards every authentication path to the shop. |
| `routes/api/host/` | Host-to-service calls: checkout and events. |
| `routes/api/hub/` | The hub wake route. |
| `routes/api/stripe/` | The Stripe payouts route. |
| `routes/r/` | The referral redirect route, one file per partner slug. |
| `routes/streams/` | The route that follows the hub's streams. |
| `middleware/` | `00.hub.ts` registers subscriptions before other work; `01.host-api.ts` checks the host bearer token; `01.user.ts` resolves the shop user; `02.activity.ts` wraps requests as Activity steps. Two files share prefix `01` because host-token authentication and user resolution are independent. |
| `queues/` | `on-sale.ts`, `payouts.ts`, `wakes.ts`. |
| `crons/` | `daily.ts`, the daily hold and payout job. |
| `db/schema/` | Eleven table modules, plus `columns.ts` for shared columns. They group into people (`partners`, `partner_ip_hashes`), acquisition (`links`, `clicks`, `referrals`), events (`venues`, `events`), and money (`sales`, `payouts`, `refunded_payments`, `commission_rules`). |
| `db/migrations/` | Seven migration files and `meta/` snapshots. |
| `src/` | Domain logic such as referrals, commission, payouts, fraud. |

The service schema re-exports one file per table. `apps/affiliates/db/schema.ts:2-12` names the eleven tables, from partners to events.

### `apps/shop`

This application is the example host. Its scripts match the service, minus the exports block (`apps/shop/package.json:5-12`). Its dependencies add `@better-auth/stripe` and the `affiliates` workspace link.

| Directory | Holds |
|---|---|
| `pages/` | Home, layout, error, unsubscribe, and `events/` detail pages. |
| `routes/api/hub/` | The hub wake route. |
| `routes/streams/` | The route that follows the hub's streams. |
| `middleware/` | `00.activity.ts`, the activity pane middleware. |
| `queues/` | `event-emails.ts`, `published.ts`, `wakes.ts`. |
| `db/` | `schema.ts` (`email_opt_outs` beside Better Auth tables), five migrations, `seed.ts`. |
| `src/` | Event sales, event emails, publishing, Stripe, affiliates client glue, user interface. |

### `apps/hub`

This Worker has no database and no build script. Its scripts are only `dev`, `postinstall`, and `typecheck` (`apps/hub/package.json:8-12`). It exports one entry point, `./client` (`apps/hub/package.json:5-7`). Its configuration sets `workers_dev: false` because other Workers reach it through bindings (`apps/hub/void.config.ts:6-11`).

| Directory | Holds |
|---|---|
| `durable-objects/` | `streams.ts`, `stream-directory.ts`, `stream-subscriptions.ts`, `stream-signing.ts`, `marks.ts`. |
| `routes/api/` | `append.ts`, `publish.ts`, `recent.ts`. |
| `routes/streams/` | The stream follow route. |
| `middleware/` | `01.workers.ts`, the calling-worker token check. |
| `crons/` | `daily.ts`, which re-wakes lagging subscribers. |
| `src/` | `contract.ts` and `streams.ts`, the protocol core. |

### `packages/activity`

This package exports five entry points. Each entry point is one source file.

```json
// packages/activity/package.json:5-11
  "exports": {
    ".": "./src/model.ts",
    "./server": "./src/server.ts",
    "./pane": "./src/pane.tsx",
    "./trace": "./src/trace.ts",
    "./bus": "./src/bus.ts"
  },
```

Its only workspace links are `hub` and `streams` (`packages/activity/package.json:15-23`). It has no tests of its own. Its behavior is proven through the end-to-end tests.

### `packages/streams`

This package has two entry points, `.` and `./subscriber` (`packages/streams/package.json:5-8`). Its `typecheck` script also checks the test project: `tsc && tsc -p test` (`packages/streams/package.json:9-11`). Its development dependencies include the Durable Streams conformance test suite (`packages/streams/package.json:15-20`).

| Directory | Holds |
|---|---|
| `src/` | `index.ts`, `subscriber.ts`, `subscription.ts`, `directory.ts`, `signing.ts`, `keys.ts`, `handler.ts`, `glob.ts`. |
| `test/` | `conformance.test.ts`, `subscriptions.test.ts`, and `app.ts`. |
| `app/` | The `streams-app` package. See the Aha below. |

### `packages/streams/app`

This small Void app deploys the streams package inside a real Worker. It has four Durable Object classes: streams, directory, subscriptions, and signing. It omits the hub's `Marks` class because only the hub serves bounded recent-history reads. It has one route at `routes/v1/stream/[...path].ts`. It depends only on `streams` and `@durable-streams/server-cloudflare`, the external Durable Streams server package (`packages/streams/app/package.json:10-13`).

### `e2e`, `scripts`, `plans`

| Directory | Holds |
|---|---|
| `e2e/` | `apps.ts` starts all three apps from the demo fixtures. `dev/` holds eleven test files plus helpers. `stripe/` holds the Stripe test-mode suite. |
| `scripts/` | `setup.ts` (the setup task), `demo-production.ts` (demo data on the deployed apps), `screens.ts` (page screenshots). |
| `plans/` | Eight dated design plans, from `2026-11-22-01-void-service.md` to `2026-11-24-02-hub.md`. |

## Where each kind of file lives

| File kind | Location |
|---|---|
| Pages | `apps/shop/pages/`, `apps/affiliates/pages/` |
| Routes | `apps/*/routes/` |
| Middleware | `apps/*/middleware/` |
| Queues | `apps/shop/queues/`, `apps/affiliates/queues/` |
| Scheduled tasks | `apps/affiliates/crons/`, `apps/hub/crons/` |
| Durable Objects | `apps/hub/durable-objects/`, `packages/streams/app/durable-objects/` |
| Database schema | `apps/affiliates/db/schema.ts` with `db/schema/`, `apps/shop/db/schema.ts` |
| Migrations | `apps/*/db/migrations/` with `meta/` snapshots |
| Seeds | `apps/*/db/seed.ts`, fixtures in `apps/affiliates/demo.ts` |
| Tests | `e2e/dev/`, `e2e/stripe/`, `packages/streams/test/` |
| Root tasks | `vite.config.ts` tasks and three test projects |

## The root task list

`vite.config.ts` defines named tasks that `vp run` executes from any directory. Void's `vp` reads its task definitions from this file. The tasks are `setup`, `demo`, `demo:production`, `dev`, `install:browser`, `test:dev`, `test:streams`, `test:stripe`, and `screens` (`vite.config.ts:11-57`). The three test projects are `dev`, `streams`, and `stripe` (`vite.config.ts:60-101`). The [Test strategy](18-test-strategy.md) document explains what each proves. The [Scripts and developer workflow](19-scripts-developer-workflow.md) document explains the setup and demo tasks.

**Aha:** The streams package ships its own deployable Void app at `packages/streams/app`. Its protocol conformance tests run inside a real Worker, not against a mock. The root config names this at `vite.config.ts:52-54`, and the conformance suite is a development dependency at `packages/streams/package.json:17`. That is why the third workspace glob exists.

**Aha:** The hub has no database, no pages, and no build step. Its configuration even turns off its own development address. Other Workers call it only through service bindings, checked by a shared token (`apps/hub/env.ts:3-7`). This keeps stream storage separate from business rules in both applications.

## Related documents

- [System overview](00-overview.md) — the system's purpose, roles, and topology.
- [Architecture](02-architecture.md) — how the Workers and packages communicate.
- [Database schemas and migrations](13-database-migrations.md) — the tables behind `db/schema/`.
- [Test strategy](18-test-strategy.md) — the three test projects.

## Next document

Continue to [Architecture](02-architecture.md) for the communication paths between the shop, the service, the hub, and the two shared packages.
