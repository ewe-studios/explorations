# rocketflare-launch

Launch includes the analytics plugin in a company console. Its activity cubes separate detailed events from a daily reporting table.

[All repositories](../../README.md) · [rocketflare-plugins](../../rocketflare-plugins/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Reading order

- [Start here — Refresh analytical facts in a real host](00-overview.md)
- [Source map and tests](01-architecture.md)

## Packages and workspaces

- [launch](02-launch.md) — `package.json`
- [@launch/cli](03-launch-cli.md) — `apps/cli/package.json`
- [@launch/evals](04-launch-evals.md) — `apps/evals/package.json`
- [@launch/web](05-launch-web.md) — `apps/web/package.json`
- [@launch/shared](06-launch-shared.md) — `packages/shared/package.json`
- [s6-rp](07-s6-rp.md) — `spikes/s6-oidc-issuer/package.json`
- [rfspike-db](08-rfspike-db.md) — `spikes/s3-neon-hyperdrive/worker/package.json`
- [rfspike-deploy](09-rfspike-deploy.md) — `spikes/s5-deploy-via-launch/app-repo/package.json`
- [rfspike-gw](10-rfspike-gw.md) — `spikes/s5-deploy-via-launch/gateway/package.json`
- [rfspike-issuer](11-rfspike-issuer.md) — `spikes/s6-oidc-issuer/issuer/package.json`
- [rfspike-sbx](12-rfspike-sbx.md) — `spikes/s7-sandbox/worker/package.json`
