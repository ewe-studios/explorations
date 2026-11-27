# Configuration and deployment

Three Void applications have different environment schemas and Cloudflare resources. Local setup generates shared development secrets. Deployment is manual. Current source still records hub and live-Stripe setup work.

## Runtime and package requirements

The root pins `pnpm@12.18.0`. `.node-version` pins Node.js 24.22.2. The root uses ECMAScript modules.

The continuous-integration setup installs Vite+, reads the Node.js version file, and installs packages from the lock file. Local development uses the same `vp` task runner.

```json
// package.json:5-8
  "scripts": {
    "check:types": "vp run --filter './**' --parallel typecheck",
    "typecheck": "tsc -p e2e && tsc -p ."
  },
```

```json
// package.json:25
  "packageManager": "pnpm@12.18.0"
```

The workspace includes `apps/*`, `packages/*`, and `packages/*/app`. The final pattern includes the streams protocol test application.

Each deployable application runs `void prepare` after installation. Shop and affiliate packages also provide `dev`, `build`, `db:migrate`, `db:seed`, and `typecheck`. The hub has no application build script or database migration script.

## Required shared values

Two secrets must match across process boundaries.

| Secret | Required in | Consumer |
|---|---|---|
| `AFFILIATES_HOST_TOKEN` | Shop and affiliate service | Affiliate bearer middleware for `/api/host/*` |
| `HUB_TOKEN` | Shop, affiliate service, and hub | Hub bearer middleware for ordinary Worker calls |

The local setup selects the first existing shared value across the three `.env` files. It generates 32 random bytes encoded as hexadecimal when no value exists. It then writes matching values where needed.

Existing values are preserved when consistent. A conflicting shared value is replaced with the selected common value.

```ts
// scripts/setup.ts:18-25
const sharedValue = (key: string) =>
  APPS.map((app) => valueIn(read(app), key)).find((value) => value !== undefined) ?? random();

const SHARED = {
  AFFILIATES_HOST_TOKEN: sharedValue("AFFILIATES_HOST_TOKEN"),
  HUB_TOKEN: sharedValue("HUB_TOKEN"),
};
```

Production secrets must be supplied separately. Do not copy development `.env` files into a public deployment.

## Shop environment

`apps/shop/env.ts` declares nine settings.

| Setting | Type and default | Purpose and constraint |
|---|---|---|
| `AFFILIATES_HOST_TOKEN` | Required string | Bearer token for direct affiliate host calls |
| `HUB_TOKEN` | Required string | Bearer token for hub calls |
| `SHOP_SITE_URL` | Address; default `http://localhost:5173` | Wake address and email-link base |
| `ADMIN_EMAILS` | String; default empty | Comma-separated administrator emails assigned at user creation |
| `STRIPE_SECRET_KEY` | Optional string | Selling-account key; absence disables real payment calls |
| `STRIPE_WEBHOOK_SECRET` | Optional string | Selling-account webhook verification secret |
| `EMAIL_LINK_SECRET` | Required string | Signs unsubscribe user identifiers; changing it invalidates old links |
| `AUTH_COOKIE_DOMAIN` | Optional string | Enables cross-subdomain session cookies in deployment |
| `AFFILIATES_SITE_URL` | Address; default `http://localhost:5174` | Trusted affiliate origin and partner-page destination |

The Stripe plugin remains configured without a key so schema generation stays stable. `createCustomerOnSignUp` is true only when `STRIPE_SECRET_KEY` is nonempty.

The shop Stripe client throws `STRIPE_SECRET_KEY isn't set: the shop has no payments` if code attempts a call without that key.

## Affiliate service environment

`apps/affiliates/env.ts` declares 17 settings.

| Setting | Type and default | Purpose and constraint |
|---|---|---|
| `AFFILIATES_HOST_TOKEN` | Required string | Must match the shop value |
| `HOST_SITE_URL` | Required address | Referral destination, sign-in redirect, and identity service |
| `HUB_TOKEN` | Required string | Must match hub and shop values |
| `AFFILIATES_SITE_URL` | Address; default `http://localhost:5174` | Affiliate wake address |
| `AFFILIATES_COOKIE_DOMAIN` | Optional string | Parent domain for the referral cookie |
| `AFFILIATES_IP_SALT` | Required string | Salt for visitor and partner Internet Protocol hashes |
| `STRIPE_SALES_KEY` | Optional string | Reads selling-account payments and writes promotion codes |
| `STRIPE_PAYOUTS_KEY` | Optional string | Creates Connect accounts, top-ups, and transfers |
| `STRIPE_PAYOUTS_WEBHOOK_SECRET` | Optional string | Verifies the payouts-account webhook |
| `AFFILIATES_RECURRING_MONTHS` | Optional number | Default 12; zero allows only the first payment |
| `AFFILIATES_HOLD_DAYS` | Optional number | Unset requires administrator approval for every sale |
| `AFFILIATES_PAYOUT_CURRENCY` | String; default `usd` | Target currency for settlement and transfer |
| `AFFILIATES_MIN_PAYOUT_CENTS` | Number; default zero | Minimum positive settled sum for a new payout |
| `AFFILIATES_COUPON_ID` | Optional string | Selling-account coupon used for partner promotion codes |
| `AFFILIATES_DEMO` | Optional string | Any set value enables destructive demo reset |
| `AFFILIATES_NOW` | Optional timestamp string | Pins the service clock for tests and demos |
| `AFFILIATES_NOW_FROM` | Optional number | Real milliseconds used to advance from the pinned instant |

The environment schema does not add range constraints to hold days, recurring months, or minimum payout. Application calculations use the supplied values directly. Administrator-facing validators apply stricter ranges to partner settings.

Without `STRIPE_SALES_KEY`, there are no Stripe-created promotion codes or settled exchange rates. Without `STRIPE_PAYOUTS_KEY`, payouts use manual completion. The payouts webhook returns 503 without its secret.

## Hub environment

The hub requires only `HUB_TOKEN`.

```ts
// apps/hub/env.ts:3-7
export default defineEnv({
  HUB_TOKEN: string(),
});
```

`apps/hub/void.config.ts` sets `workers_dev: false` and `preview_urls: false`. It has no public custom domain.

The stream test application uses default public development behavior because external conformance tests must call it. It is not deployed.

## Local setup tasks

Run `vp run setup` once per clone and after new migrations. It performs three actions:

1. Create or update each application's `.env`.
2. Run affiliate database migrations.
3. Run shop database migrations.

The setup task is not cached.

Default development-only values include:

- `HOST_SITE_URL=http://localhost:5173`.
- `AFFILIATES_HOLD_DAYS=30`.
- `ADMIN_EMAILS=admin@example.test`.
- Random `AFFILIATES_IP_SALT`, `EMAIL_LINK_SECRET`, and local Stripe webhook secret.

`vp run demo` seeds the shop first and affiliate service second. It resets local databases. The tasks use shared fixture people and deterministic business identifiers.

`vp run dev` starts workspace development tasks recursively and in parallel. The shop uses port 5173 and the affiliate service uses 5174 by default.

The current hub plan records a local development migration issue. The shop lock file still references Durable Objects moved to the hub. Test application copies exclude that lock file. Follow the plan's deployment repair before relying on that local path.

## Cloudflare service bindings and domains

The shop has two service bindings:

```ts
// apps/shop/void.config.ts:23-34
cloudflare: {
  name: "shop",
  services: [
    { binding: "AFFILIATES", service: "affiliates" },
    { binding: "HUB", service: "hub" },
  ],
  routes: [{ pattern: "shop.ubuntusoftware.net", custom_domain: true }],
  workers_dev: false,
  preview_urls: false,
},
```

The affiliate service binds `HOST` to `shop` and `HUB` to `hub`. Its custom domain is `affiliates.shop.ubuntusoftware.net`. It also disables development and preview addresses.

The hub has no bindings back to either application. Subscribers supply their wake addresses when registering. This keeps hub configuration independent of application topology.

```mermaid
flowchart LR
    B[Browser] --> D1[shop.ubuntusoftware.net]
    B --> D2[affiliates.shop.ubuntusoftware.net]
    D1 -->|AFFILIATES binding| A[affiliates Worker]
    D2 --> A
    D1 -->|HUB binding| H[hub Worker]
    A -->|HUB binding| H
    A -->|HOST binding| D1
    H -->|Signed HTTPS wake| D1
    H -->|Signed HTTPS wake| A
```

The public domains require parent-domain cookie configuration for cross-subdomain identity and referral behavior. Use the appropriate domain forms for Better Auth and the referral cookie independently.

## Database and email resources

Shop and affiliate applications each have their own D1 database and migrations. `void.lock.json` records deployed resources for those applications. The deployment guide says to commit updated lock files.

The affiliate configuration sets `database.casing` to `snake_case`. This must remain consistent with existing migrations.

The shop configuration enables typed routes and explicit email binding inference. Its sender is `Example shop <events@shop.ubuntusoftware.net>`.

```ts
// apps/shop/void.config.ts:15-20
email: { from: "Example shop <events@shop.ubuntusoftware.net>" },
// Email on, though no file here imports void/email itself: the shop sends through the control
// plane's wrapper (src/activity.ts), which Void's scan of the app doesn't see.
inference: { bindings: { email: true } },
```

Deployment configures sending from that domain on the Cloudflare account. Local development uses Void's development inbox.

## Deployment sequence

The deployment guide uses these commands in each application directory:

```sh
void cloudflare login
void secret sync <file>
void deploy --platform cloudflare
```

Deploy the hub before applications that bind to it. The current hub plan gives this migration-specific order:

1. Deploy the hub with `HUB_TOKEN`.
2. Deploy the shop with `void deploy --platform cloudflare --atomic` to remove moved Durable Objects from its lock state.
3. Deploy the affiliate service with `HUB_TOKEN` and `AFFILIATES_SITE_URL`.
4. Commit each changed `void.lock.json`.

The `--atomic` requirement comes from the current hub plan, not from a general flag in every application configuration. Verify the intended resource removals before using it.

There is no deployment workflow in `.github/workflows` at this commit. The existing workflow performs checks and tests only.

## Live Stripe setup remains open

The deployment guide says live Stripe settings and both webhooks are not configured at the explored commit.

A complete setup needs:

- Shop `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET`.
- Affiliate `STRIPE_SALES_KEY` and `STRIPE_PAYOUTS_KEY`.
- Affiliate `STRIPE_PAYOUTS_WEBHOOK_SECRET`.
- Selling-account webhook delivery to Better Auth's Stripe route.
- Payouts-account webhook delivery to `/api/stripe/payouts`.
- Optional `AFFILIATES_COUPON_ID` for buyer discounts.

The selling and payouts accounts must remain distinct. The selling account handles Managed Payments. The payouts account handles Connect funding and transfers.

## Stripe test settings differ from production settings

The Stripe test project reads two shell values:

- `STRIPE_TEST_SECRET_KEY` for the selling test account.
- `STRIPE_TEST_PAYOUTS_KEY` for the payouts test account.

`vp run test:stripe` uses Stripe test mode and the Stripe command-line tool for webhook forwarding. These shell variables are not substitutes for deployed application secrets.

## Continuous integration

`.github/workflows/ci.yml` runs on pushes and pull requests to `master`. It cancels superseded runs for the same reference. Job permissions are limited to repository content reads.

The job executes:

```yaml
# .github/workflows/ci.yml:25-33
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: ./.github/actions/setup
      - run: vp check
      - run: vp run check:types
      - run: vp run install:browser
      - run: vp run test:streams
      - run: vp run test:dev
```

The Stripe test project is not part of this workflow. It requires real test-account credentials and runs on demand.

## Production demo script has a current table-coverage defect

`vp run demo:production` is destructive and intended only for a demo deployment. It seeds locally, exports rows, deletes remote data, and executes generated inserts remotely.

Its affiliate table list does not include `venues` or `events`. `parentsFirst()` rejects any exported `INSERT` for an unknown table. The current seeded export includes those tables, so the script can fail before remote execution.

```ts
// scripts/demo-production.ts:43-54
function parentsFirst(sql: string, { clear, load, keep }: Tables): string[] {
  const statements = sql.split("\n").filter((line) => line.startsWith("INSERT INTO "));
  const tableOf = (line: string) => /^INSERT INTO "([^"]+)"/.exec(line)?.[1] ?? "";
  const known = [...clear, ...load, ...keep];
  const unknown = statements.filter((line) => !known.includes(tableOf(line)));
  if (unknown.length)
    throw new Error(`a table this script doesn't know: ${tableOf(unknown[0] ?? "")}`);
  return [...load]
    .reverse()
    .flatMap((table) => statements.filter((line) => tableOf(line) === table));
}
```

The script must account for `venues` and `events` in dependency order before use with the current schema. This exploration does not claim that production demo replacement works unchanged.

The script also modifies local databases during seed and export. It requires `void cloudflare login` and explicit `--yes` operations.

## Configuration-to-flow map

```mermaid
flowchart TD
    T[Shared tokens] --> H[Host and hub calls]
    C[Cookie domains] --> I[Identity and referral transport]
    S[Sales Stripe settings] --> P[Paid sales and commission]
    Y[Payout Stripe settings] --> O[Top-ups and transfers]
    D[Hold and payout thresholds] --> A[Approval and claim decisions]
    R[Recurring months] --> N[Renewal eligibility]
    M[Demo clock and fixtures] --> E[Deterministic development tests]
    B[Bindings and domains] --> W[Wake delivery]
```

**Aha:** Configuration is part of the trust and money models. Matching tokens enable Worker calls. Separate Stripe accounts enforce account responsibilities. Demo flags alter destructive capabilities and time, so they must never leak into a real deployment.

## Related documents

[Authentication and security](15-authentication-security.md) explains each secret's boundary. [Scripts and developer workflow](19-scripts-developer-workflow.md) details setup and maintenance tasks. [Work-in-progress boundaries](20-work-in-progress.md) lists deployment and script gaps.

## Next document

Continue to [Test strategy](18-test-strategy.md) for the environments that verify these flows.
