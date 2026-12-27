# Verify the deployment one resource at a time

A valid deployment needs three separate proofs. The selected account contains the correct resources. Each Worker has the right bindings and credentials. A known event can travel from its sender to the chosen report. A successful deployment command alone establishes none of these end-to-end properties.

## Resolve names before creating resources

Source `icelight/scripts/setup/steps/config.ts:12`

```ts
export const DEFAULT_PROJECT_NAME = 'icelight';

/**
 * Get the saved project name from .env or use default
 */
export function getSavedProjectName(): string {
  const savedEnv = loadEnvFile();
  return savedEnv.ICELIGHT_PROJECT_NAME || savedEnv.CDPFLARE_PROJECT_NAME || DEFAULT_PROJECT_NAME;
}
```

The saved name takes precedence over the legacy name. The fallback is icelight. The derivation helper replaces hyphens with underscores only for pipeline resources. This difference is visible when the project name has more than one word.

Source `icelight/scripts/setup/steps/config.ts:26`

```ts
export function deriveConfig(projectName: string): Config {
  const underscoreName = projectName.replace(/-/g, '_');
  return {
    bucketName: `${projectName}-data`,
    streamName: `${underscoreName}_events_stream`,
    sinkName: `${underscoreName}_events_sink`,
    pipelineName: `${underscoreName}_events_pipeline`,
    kvCacheName: `${projectName}-query-cache`,
    d1DatabaseName: `${projectName}-dashboards`,
  };
}
```

For a project called shop-east, check the following exact resource names. These are predictions from the helper, independent of any live account.

| Resource | Derived name | What the application needs |
|---|---|---|
| Bucket | shop-east-data | Catalog on this bucket |
| Stream | shop_east_events_stream | Stream identifier for PIPELINE |
| Sink | shop_east_events_sink | Catalog token and analytics.events destination |
| Pipeline | shop_east_events_pipeline | Source stream and sink names |
| Key-value namespace | shop-east-query-cache | Live and optional preview identifiers |
| Dashboard database | shop-east-dashboards | Both name and database identifier |

The inventory code initializes flags and identifiers separately. A resource name in command output is weaker evidence than a usable identifier. For example, a database can match a line while the identifier parser fails. Inspect the resulting binding before starting a migration.

Source `icelight/scripts/setup/steps/resources.ts:22`

```ts
  // Check R2 bucket by name (`r2 bucket list` only returns the first 20 buckets)
  const bucketOutput = await runQuietAsync(`wrangler r2 bucket info ${config.bucketName}`);
  if (bucketOutput && bucketOutput.includes(config.bucketName)) {
    resources.bucket = true;

    // Check if catalog is enabled
    const catalogOutput = await runQuietAsync(`wrangler basin catalog get ${config.bucketName}`);
    if (catalogOutput && (catalogOutput.includes('active') || catalogOutput.includes('enabled'))) {
      resources.catalogEnabled = true;
    }
  }
```

The bucket check asks for a named bucket. It avoids relying on a truncated account listing. The catalog check looks for textual status markers. Treat this as a discovery hint when command output changes. Verify that the resolved warehouse belongs to the expected account.

## Follow creation order and failure policy

```mermaid
flowchart TD
    B["Bucket"] --> C["Enable catalog"]
    C --> S["Create schema stream"]
    S --> K["Create catalog sink"]
    K --> P["Create pipeline"]
    P --> Q["Cache namespace"]
    Q --> V["Preview namespace"]
    V --> D["Dashboard database"]
    D --> R["Return observed state"]
```

The diagram shows the order of the helper. Already-present objects skip their creation branches. The cache and database are separate facilities. They do not store the event stream.

Source `icelight/scripts/setup/steps/infrastructure.ts:115`

```ts
  // Create bucket if needed
  if (!resources.bucket) {
    const { success } = await createBucket(config.bucketName);
    report('bucket', success);
    if (success) updated.bucket = true;
    else return updated;
  }

  // Enable catalog if needed
  if (!resources.catalogEnabled) {
    const { success } = await enableCatalog(config.bucketName);
    report('catalog', success);
    if (success) updated.catalogEnabled = true;
    else return updated;
  }
```

A failure creating the bucket or enabling the catalog returns the state accumulated so far. The stream, sink and pipeline branches follow the same early-return convention. There is no rollback of the bucket after a sink failure. Inspect the current inventory before trying again.

Source `icelight/scripts/setup/steps/infrastructure.ts:139`

```ts
  // Create sink if needed
  if (!resources.sink.exists) {
    const { success } = await createSink(config.sinkName, config.bucketName, apiToken);
    report('sink', success);
    if (success) updated.sink.exists = true;
    else return updated;
  }

  // Create pipeline if needed
  if (!resources.pipeline.exists) {
    const { success } = await createPipeline(config.pipelineName, config.sinkName, config.streamName);
    report('pipeline', success);
    if (success) updated.pipeline.exists = true;
    else return updated;
  }
```

The stream is created with an event schema file. The pipeline statement projects all columns to the sink. There is no deduplication, tenant resolution or price conversion in that statement. Put those requirements in a trusted transformation or a curated table. An unverified client field must not become a trusted tenant label.

The checked-in createStream command requests an enabled web endpoint with authentication off. Verify the actual deployed access policy independently of AUTH_ENABLED on the Worker. Restrict direct ingestion before collecting data that has to come from a verified producer.

Source `icelight/scripts/setup/steps/infrastructure.ts:155`

```ts
  // Create KV namespace if needed
  if (!resources.kvCache.exists) {
    const result = await createKvNamespace(config.kvCacheName);
    report('kvCache', result.success);
    if (result.success && result.id) {
      updated.kvCache.exists = true;
      updated.kvCache.id = result.id;
    }
  }

  // Create KV preview namespace if needed
  if (!resources.kvCache.previewId) {
    const result = await createKvPreviewNamespace(config.kvCacheName);
    report('kvCachePreview', result.success);
    if (result.success && result.id) {
      updated.kvCache.previewId = result.id;
    }
```

Creation of the cache resources differs from the earlier steps. A failure can leave the cache identifier missing and still allow the database branch to run. The callback can report command success even when parsing did not recover an identifier. The caller must check the returned state. Inspect the actual Worker configuration, because successful resource creation alone does not make the binding available.

**Key insight.** The deployment helper checks existence. It does not compare every existing resource setting to the current desired configuration. A rerun that skips the stream can leave an older schema or authentication policy in effect. Use a canary event to validate the deployed projection after any change.

## Write the local Worker configuration

Source `icelight/scripts/setup/steps/event-ingest.ts:51`

```ts

    // Set worker name based on project
    config.name = getEventIngestWorkerName(projectName);

    // Add Basin Pipelines stream binding
    config.pipelines = [
      {
        binding: 'PIPELINE',
        stream: streamId,
      },
    ];
```

The event writer gets a stream binding named PIPELINE. Give it the stream identifier. A sink identifier identifies a destination. A pipeline identifier identifies the transfer definition. Neither substitutes for the stream identifier.

Source `icelight/scripts/setup/steps/query-api.ts:62`

```ts
    // Add or update WAREHOUSE_NAME in vars
    const vars = (config.vars as Record<string, unknown>) || {};
    vars.WAREHOUSE_NAME = warehouseName;
    config.vars = vars;

    // Public demo: anonymous Event Simulator ingest through the /v1/* proxy
    const savedEnv = loadEnvFile();
    if (savedEnv.ICELIGHT_PUBLIC_DEMO === 'true') {
      vars.PUBLIC_DEMO = 'true';
    }

    // Optional custom domain (e.g. try.icelight.dev) - the zone must be in your account
```

The query Worker receives WAREHOUSE_NAME as a variable. The saved ICELIGHT_PUBLIC_DEMO option sets PUBLIC_DEMO to the literal string true. ICELIGHT_QUERY_DOMAIN adds a custom route and enables the workers.dev address. Verify access policy on both addresses if a deployment uses them.

Source `icelight/scripts/setup/steps/query-api.ts:82`

```ts
    config.services = [
      {
        binding: 'INGEST_API',
        service: getEventIngestWorkerName(projectName),
        remote: true,
      },
    ];

    // Add KV namespace binding if IDs are provided
    if (options.kvCacheId) {
      config.kv_namespaces = [
        {
          binding: 'CACHE',
          id: options.kvCacheId,
          ...(options.kvCachePreviewId ? { preview_id: options.kvCachePreviewId } : {}),
        },
      ];
```

The service binding INGEST_API points at the project’s ingest Worker. It takes precedence over the fallback address. The local configuration requests the remote service. Check this setting before using a simulator against what looks like a local query interface. A development browser can otherwise send events to an unintended stream.

The CACHE entry is conditional on the key-value identifier. The DB entry needs both the database identifier and database name. These are independent of the history connection. An incomplete installation can load an Events chart but fail to save the chart. Test the read path and dashboard path separately.

## Distinguish credentials by direction

```mermaid
sequenceDiagram
    participant B as Browser
    participant Q as Query Worker
    participant I as Ingest Worker
    participant S as Basin
    B->>Q: Viewer API_TOKEN when required
    Q->>S: CF_API_TOKEN for warehouse reads
    S-->>Q: Result
    Q-->>B: Allowed representation
    B->>Q: Demonstration event
    Q->>I: INGEST_AUTH_TOKEN in public demo mode
    I->>I: Compare to AUTH_TOKEN
    I->>S: Send through stream binding
```

Source `icelight/scripts/setup/steps/query-api.ts:177`

```ts
export async function setQueryApiSecrets(accountId: string, apiToken: string): Promise<boolean> {
  const { localPath } = getPaths();
  const accountResult = await setSecretAsync('CF_ACCOUNT_ID', accountId, localPath);
  const tokenResult = await setSecretAsync('CF_API_TOKEN', apiToken, localPath);
  // Lets the cron (and the public demo /v1/* proxy) authenticate to the ingest worker
  const ingestResult = await setSecretAsync('INGEST_AUTH_TOKEN', getOrCreateIngestToken(), localPath);
  return accountResult && tokenResult && ingestResult;
}
```

The setup writes the account identifier, the upstream query token and the ingest credential. The optional viewer token is absent from this function. A fresh deployment should have a private gateway or an independently configured viewer policy before receiving customer data. Verify the decision with an unauthenticated request to metadata. A successful privileged request alone cannot establish that anonymous requests are denied.

The scheduled sender uses INGEST_AUTH_TOKEN when configured. The public demo proxy substitutes that credential only in public demo mode. Normal proxy requests forward the caller’s headers. When applications require distinct viewer and writer credentials, design an explicit server-side handoff. Do not give a browser the warehouse credential.

## Detect partial success

Source `icelight/scripts/setup/steps/query-api.ts:137`

```ts
  const migrationFiles = ['0000_create_dashboards.sql'];

  for (const file of migrationFiles) {
    const migrationPath = join(migrationsPath, file);
    if (existsSync(migrationPath)) {
      const success = await runCommandAsync(
        `wrangler d1 execute "${databaseName}" --file="${migrationPath}" --remote`
      );
      if (success) {
        applied.push(file);
      }
    }
  }

  return { success: applied.length > 0, applied };
```

The migration helper iterates a fixed list containing the dashboard creation script. It records successful files and returns whether any file was applied. Adding a new migration file to the folder does not add it to this list. Test the schema version independently when extending dashboard ownership.

Source `icelight/scripts/setup/steps/query-api.ts:224`

```ts
  if (shouldDeploy) {
    // Run migrations if D1 database exists (only when deploying)
    if (options.d1DatabaseId) {
      await runMigrations(databaseName);
    }

    const workerName = getQueryApiWorkerName(projectName);
    const result = await deployQueryApi();
    if (result.success) {
      // Use extracted URL or construct it from worker name and subdomain
      const url = result.url || constructWorkerUrl(workerName, subdomain);
      if (url) {
        deployedUrls.query = url;
      }
      // Set secrets after successful deploy
      await setQueryApiSecrets(accountId, apiToken);
      return { success: true, url: url || undefined };
    }
```

The caller awaits migrations when a database identifier is present. It does not branch on the returned success flag. After a successful deploy it awaits secret setup and returns success without checking that Boolean either. A thrown exception can still interrupt this flow. A false result and a thrown exception have different outcomes. A green deployment message can coexist with missing credentials or missing tables.

## Prove each boundary

1. Confirm project name, account, warehouse and namespace. Record the revision and explicit configuration without recording tokens.
2. Verify a missing credential fails at the expected boundary. Check that a viewer cannot submit an unapproved raw query.
3. Read the dashboard list on an isolated database. Create and retrieve a disposable layout. Verify an unrelated account cannot retrieve it.
4. Send a synthetic event with one stable message identifier and an explicit occurrence time. Record receipt separately from visibility.
5. Query for the exact key with a bounded period. Compare the stored fields to the stream schema. Check the count in an authorized semantic load.
6. Repeat the semantic load with a warm cache. Repeat it with an identity that must be denied. Confirm the denial occurs before a cached result can be returned.
7. Inspect scheduled triggers. The reference schedule generates demo traffic and updates a hard-coded dashboard identifier. Removing initial sample data does not turn the schedule off.

If the exact event does not appear, compare the send result, stream identifier, pipeline projection and warehouse in that order. Check the time filter against both occurrence and receipt time. Retry only while the observation deadline remains open. A general count greater than zero is insufficient on a previously seeded account.

## Continue

[Ingest contract](08-delivery.md) · [Dashboard state](10-state.md) · [Booking deployment](../../basin-cube/markdown/05-deployment.md)
