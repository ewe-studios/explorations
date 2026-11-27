# Affiliate tracking exploration

This document set explains the affiliate service, example shop, stream hub, shared packages, tests, scripts, and configuration. It describes source at commit `0448ca2907a1a730317ed85576341f206408802b`. Hub event flow is work in progress at that commit.

## Reading path

Read the foundation documents first. Then follow the application and package documents. The domain documents explain money and attribution. The operations documents explain delivery, security, deployment, and tests.

| Order | Document | Main question |
|---:|---|---|
| 1 | [System overview](00-overview.md) | What does the repository implement? |
| 2 | [Repository map](01-repository-map.md) | Where does each file belong? |
| 3 | [Architecture](02-architecture.md) | How do the Workers and packages communicate? |
| 4 | [Shop application](03-shop-application.md) | How does the example host authenticate users and sell tickets? |
| 5 | [Affiliates application](04-affiliates-application.md) | How does the service expose pages and host operations? |
| 6 | [Hub application](05-hub-application.md) | How does the stream Worker store and deliver events? |
| 7 | [Activity package](06-activity-package.md) | How does work report its progress? |
| 8 | [Streams package](07-streams-package.md) | How do subscriptions, offsets, and Durable Objects work? |
| 9 | [Domain and event models](08-domain-event-models.md) | Which records and messages cross component boundaries? |
| 10 | [Referral attribution](09-referral-attribution.md) | How does a click become a partner referral? |
| 11 | [Orders, refunds, and commissions](10-orders-refunds-commissions.md) | How do Stripe events change sales and commission? |
| 12 | [Holds and payouts](11-holds-payouts.md) | When does commission become payable? |
| 13 | [Queues and scheduled work](12-queues-scheduled-work.md) | Which work runs asynchronously? |
| 14 | [Database schemas and migrations](13-database-migrations.md) | Which durable records exist? |
| 15 | [Stream routes and clients](14-stream-routes-clients.md) | How do Workers publish, follow, wake, and acknowledge? |
| 16 | [Authentication and security](15-authentication-security.md) | Which identity and trust checks protect each route? |
| 17 | [End-to-end flows](16-end-to-end-flows.md) | What happens for concrete user actions? |
| 18 | [Configuration and deployment](17-configuration-deployment.md) | Which settings and Cloudflare resources are required? |
| 19 | [Test strategy](18-test-strategy.md) | What do development, Stripe, and protocol tests prove? |
| 20 | [Scripts and developer workflow](19-scripts-developer-workflow.md) | How does a developer set up and operate the repository? |
| 21 | [Work-in-progress boundaries](20-work-in-progress.md) | Which behavior is incomplete or test-only? |
| 22 | [Critical assessment](21-critical-assessment.md) | What are the main strengths and risks? |
| 23 | [Glossary](22-glossary.md) | What do the domain and platform terms mean? |

## System at a glance

```mermaid
flowchart LR
    V[Visitor] --> S[Shop Worker]
    V --> A[Affiliates Worker]
    S -->|Service binding| A
    S -->|Signed events| H[Hub Worker]
    A -->|Signed events| H
    H -->|Signed wake| S
    H -->|Signed wake| A
    A --> D1A[(Affiliates D1 database)]
    S --> D1S[(Shop D1 database)]
    H --> DO[Durable Objects]
```

The shop owns users, Better Auth, ticket Checkout, and the selling Stripe account. The affiliates Worker owns partners, referrals, commission, and payouts. The hub owns streams and subscriptions. It does not own users or affiliate rules.

```mermaid
flowchart TD
    R[Root workspace] --> SHOP[apps/shop]
    R --> AFF[apps/affiliates]
    R --> HUB[apps/hub]
    R --> ACT[packages/activity]
    R --> STR[packages/streams]
    R --> E2E[e2e tests]
    R --> SCR[scripts]
    R --> PLAN[plans]
    SHOP --> ACT
    AFF --> ACT
    HUB --> STR
    ACT --> STR
```

## Workspace evidence

The root package is private and uses ECMAScript modules. Its typecheck covers end-to-end tests and the root project.

```json
// package.json:1-7
{
  "name": "affiliates-repo",
  "private": true,
  "type": "module",
  "scripts": {
    "check:types": "vp run --filter './**' --parallel typecheck",
    "typecheck": "tsc -p e2e && tsc -p ."
```

The workspace includes applications, shared packages, and each package test application. This is why `packages/streams/app` is a separate deployable test target.

```yaml
# pnpm-workspace.yaml:1-5
packages:
  - apps/*
  - packages/*
  # A package's own Void app, which its tests run it in (packages/streams/app).
  - packages/*/app
```

The root package fixes `pnpm@12.18.0`. It also installs the Durable Streams client and state packages at the workspace level.

```json
// package.json:9-25
  "devDependencies": {
    "@durable-streams/client": "0.2.7",
    "@durable-streams/state": "0.3.2",
    "@stripe/cli": "1.55.14",
    "@types/node": "26.6.6",
    "@void/edge": "catalog:",
    "better-auth": "catalog:",
    "devalue": "catalog:",
    "playwright": "1.65.0",
    "stripe": "catalog:",
    "typescript": "catalog:",
    "vite": "catalog:",
    "vite-plus": "catalog:",
    "vitest": "catalog:",
    "void": "catalog:"
  },
  "packageManager": "pnpm@12.18.0"
```

**Aha:** The hub is a separate Worker with no application bindings. That boundary keeps stream storage independent from shop and affiliate business rules. The source README states this design at `README.md:89-93`.

## Status vocabulary

- **Implemented** means an execution path exists in current source.
- **Test-only** means fixtures, helpers, routes, or settings exist to support tests.
- **Planned** means a plan or comment describes behavior that current code does not complete.
- **Work in progress** means parts exist, but the latest source identifies the full flow as unfinished.

Do not infer deployment health from a passing code path. Do not infer a live Stripe integration from Stripe test support. The README says live Stripe settings and webhooks are not set up at `README.md:229`.

## Source and navigation conventions

References use repository-relative paths and one-based line numbers. Code blocks preserve source spelling. Prose spells out abbreviations. Diagrams show implemented relationships unless their labels explicitly identify a plan.

The [work-in-progress boundaries](20-work-in-progress.md) document is essential for current status. The [critical assessment](21-critical-assessment.md) separates demonstrated strengths from operational risks. The [glossary](22-glossary.md) defines platform and domain terms.

## Next document

Continue to [System overview](00-overview.md) for the repository purpose, user roles, deployed topology, and current boundaries.
