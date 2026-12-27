# drizzle-cube

Drizzle Cube translates business names into database operations. The host supplies tables, cube definitions, a database adapter and a function that resolves access for each caller.

[All repositories](../../README.md) · [basin-cube](../../basin-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)

## Reading order

- [Start here — How a named measure becomes a query](00-overview.md)
- [Source map and tests](01-architecture.md)

## Walkthroughs

- [When can two facts share a result?](11-plan.md)
- [What makes an answer reusable?](12-cache.md)

## Packages and workspaces

- [drizzle-cube](02-drizzle-cube.md) — `package.json`
- [consumer-server-express](03-consumer-server-express.md) — `consumers/server-express/package.json`
- [consumer-server-only](04-consumer-server-only.md) — `consumers/server-only/package.json`
- [consumer-vite-full-peers](05-consumer-vite-full-peers.md) — `consumers/vite-full-peers/package.json`
- [consumer-vite-minimal](06-consumer-vite-minimal.md) — `consumers/vite-minimal/package.json`
- [consumer-vite-react18](07-consumer-vite-react18.md) — `consumers/vite-react18/package.json`
- [consumer-vite-runtime](08-consumer-vite-runtime.md) — `consumers/vite-runtime/package.json`
- [consumer-webpack-full-peers](09-consumer-webpack-full-peers.md) — `consumers/webpack-full-peers/package.json`
- [consumer-webpack-minimal](10-consumer-webpack-minimal.md) — `consumers/webpack-minimal/package.json`
