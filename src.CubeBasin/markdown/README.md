# Product analytics with Cube and Basin

Follow one booking from the application through ingestion, storage, query and reconciliation. The final chapters describe a proposed product design and its acceptance tests.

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
