# Learn CubeBasin from the first row to production

Start as a shop owner. Follow a mixed basket, a broken mug, a declined payment and a repeat customer through the same business. The storefront introduction includes local SQL and Drizzle Cube examples. Then explore the booking playground and the technical lessons.

- [Storefront 1. Did we sell more T-shirts or mugs?](20-store.md)
- [Storefront 2. Where do shoppers get stuck?](21-friction.md)
- [Storefront 3. Did customers get what they came for?](22-loyalty.md)

## Six hands-on lessons

Start with a question anyone can answer on paper. Then send the same question to a Worker, follow a product event into history and build a report you can defend. The first lesson includes an interactive exercise in the HTML edition. The paper exercises and local checks require no cloud account. Testing a delivery against a real table needs an isolated deployment.

- [1. Your first answer in four rows](14-start.md)
- [2. Ask the real booking API](15-queries.md)
- [3. Follow a checkout from the product into Iceberg](16-collect.md)
- [4. Measure conversion, journeys and retention](17-journeys.md)
- [5. Put the numbers inside your product](18-ship.md)
- [6. Operate the system and prove the answers](19-operate.md)

## Rust on Cloudflare

[Start with the compiled shop example and proposed workspace](../rust-revision.md). Follow the port from named measures to physical execution and a measured rollout.

- [Rust 1. Keep the question and the answer stable](23-rust-model.md)
- [Rust 2. Connect the Cloudflare runtime](24-rust-cloud.md)
- [Rust 3. Prove performance and compatibility](25-rust-performance.md)

## Choose a route

| If you want to… | Start here | Finish by checking |
|---|---|---|
| Learn retail analytics | [Five receipts](20-store.md) | [Delivery and repeat buyers](22-loyalty.md) |
| Find lost sales | [Checkout evidence](21-friction.md) | [Event delivery](16-collect.md) |
| Understand the numbers without writing code | [Four rows](14-start.md) | [The five-person diary](17-journeys.md) |
| Embed a live dashboard | [Local API](15-queries.md) | [Product integration](18-ship.md) |
| Instrument a product | [Tracking plan](16-collect.md) | [Conversion and retention](17-journeys.md) |
| Run an analytical service | [Release sequence](19-operate.md) | [Acceptance tests](10-verification.md) |

The course distinguishes the booking Worker, Icelight and the local Drizzle Cube library. They use different releases. Proposed product APIs, tracking plans and ledger changes are exercises. For the exact source boundaries and failure cases use the reference chapters below.

## Engineering reference

- [Which system owns the answer?](00-overview.md)
- [Trace the real application boundaries](01-architecture.md)
- [Follow one event from the application to the stream](02-events.md)
- [From stream acceptance to an Iceberg snapshot](03-iceberg.md)
- [Read a query through the semantic compiler](04-compiler.md)
- [Translate a cube query into Basin SQL](05-basin-sql.md)
- [Give dashboards and tools one access policy](06-api.md)
- [Define conversion and revenue without double counting](07-metrics.md)
- [Combine live and historical data with a cutoff](08-live-history.md)
- [Measure freshness and control query cost](09-operations.md)
- [Acceptance tests and release gates](10-verification.md)
- [Add a tenant-safe cube from another plugin](11-contributions.md)
- [Trace a browser query and a saved dashboard](12-dashboard.md)
- [Compare the two Basin drivers before reuse](13-engine-parity.md)

[Browse all 41 repositories](../README.md)
