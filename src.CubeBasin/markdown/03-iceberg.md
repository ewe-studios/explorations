# From stream acceptance to an Iceberg snapshot

Basin stores analytical data in R2 and uses a catalog to resolve Iceberg tables. A successful ingest response and a visible table row are different observations. See the [Cloudflare Basin overview](https://developers.cloudflare.com/basin/).

```mermaid
flowchart TD
    N0["Stream schema"] --> N1["Pipeline projection"] --> N2["Catalog sink"] --> N3["Iceberg table"]
```

## What the setup script requests

The Icelight setup enables the catalog on the bucket. It creates a stream from the event schema, a sink for analytics.events and a pipeline between them. These excerpts show the requested configuration in this checkout.


Source `icelight/scripts/setup/steps/infrastructure.ts:26`

```ts
  const schemaPath = getSchemaPath();
  const cmd = `wrangler basin pipelines streams create ${streamName} ` +
    `--schema-file "${schemaPath}" ` +
    `--http-enabled true ` +
    `--http-auth false`;
  return runCommandWithOutputAsync(cmd);
}
```


Source `icelight/scripts/setup/steps/infrastructure.ts:38`

```ts
  const cmd = `wrangler basin pipelines sinks create ${sinkName} ` +
    // Basin docs also list `basin-catalog`, but wrangler only accepts `r2-data-catalog` so far
    `--type r2-data-catalog ` +
    `--bucket ${bucketName} ` +
    `--namespace analytics ` +
    `--table events ` +
    `--roll-interval 60 ` + // Minimum for Basin Catalog sinks
```


Source `icelight/scripts/setup/steps/infrastructure.ts:52`

```ts
export async function createPipeline(pipelineName: string, sinkName: string, streamName: string): Promise<CommandResult> {
  const cmd = `wrangler basin pipelines create ${pipelineName} ` +
    `--sql "INSERT INTO ${sinkName} SELECT * FROM ${streamName}"`;
  return runCommandWithOutputAsync(cmd);
}

/**
```



```mermaid
flowchart TD
    N0["Catalog pointer"] --> N1["Table metadata"] --> N2["Snapshot"] --> N3["Manifest list"] --> N4["Manifests"] --> N5["Data files"]
```

**Key insight.** The stream creation command enables web ingestion and requests no authentication on that interface. Protecting the Worker alone cannot establish provenance if another write path remains open. Verify the deployed stream settings. Disable direct public writes or require authentication. Restrict the catalog token and keep setup output out of application logs.

The sink asks for a roll interval of 60 seconds. It does not promise a 60-second query latency. A queued batch, file creation, metadata commit and a cached answer each have their own clock. Record all four stages where possible.

## What a reader actually sees

The [Apache Iceberg specification](https://iceberg.apache.org/spec/) describes how a snapshot selects manifests and files. The catalog identifies the table metadata. A snapshot references a manifest list. Each manifest records files and metadata about them. Readers can avoid some files using partition values and statistics. A directory listing can include old or uncommitted files. Counting every object can therefore overstate the table.

A snapshot makes a set of files visible together. It does not enforce a unique business key. Two accepted copies of m-17 can be present in one consistent snapshot. Check the logical table with a query. Do not delete individual backing files during reconciliation.

## Schema evolution exercise

The stream template at `icelight/templates/schema.events.json:4` requires message_id, type, timestamp and received_at. The Worker emits properties, traits and context as nested values. The query schema maps them to text for extraction. Verify both the stored type and the extraction result on a real row.

For a new tenant field, create a versioned destination if the installed sink cannot evolve the schema safely. Update the producer, validator, flattened type, stream schema, sink, Drizzle mapping and cube predicate together. Backfill from a trusted mapping. Quarantine records with unknown ownership. Compare counts per tenant and day before switching readers. Keep the old reader available for rollback.

Use the [catalog guide](https://developers.cloudflare.com/basin/catalog/) to check supported maintenance operations. Set retention after considering replay needs and deletion obligations. Check old snapshots, caches, exports and backup copies separately. Verify compaction by comparing row counts and bytes scanned on the same time window.

## Continue

[Product guide](README.md) · [All repositories](../README.md) · [Next chapter](04-compiler.md)
