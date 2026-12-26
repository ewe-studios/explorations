# Resolve duplicate server listings

This project builds a catalog of Model Context Protocol (MCP) servers from Markdown and metadata. Its builder tracks the source locations of entries.

```mermaid
flowchart TD
    N0_0["Readme and category files"] --> N0_1["Parse entries"] --> N0_2["Normalize addresses"] --> N0_3["Catalog"]
```

## Trace the boundary

The builder accepts optional metadata maps. It derives an identifier from an address. A repeated normalized address in category documents generates a duplicate_url diagnostic. The recorded path and line identify the earlier listing.

`tensorblock-awesome-mcp-servers/packages/catalog-builder/src/buildCatalog.ts:27`

```ts
export function buildCatalogFromMarkdown(
  readmeMarkdown: string,
  docsByPath: Map<string, string>,
  metadataById: Map<string, CatalogMetadataOverride> = new Map(),
  sourceMetadataByLocation: Map<string, CatalogSourceMetadata> = new Map(),
): CatalogBuildResult {
  const readmeEntries = parseMarkdownEntries(readmeMarkdown, "README.md");
  const docsEntries = parseDocsEntries(docsByPath);
  const errors: CatalogBuildError[] = [...docsEntries.errors];
  const readmeEntriesByUrl = normalizeReadmeEntries(readmeEntries, errors);
  const seenUrls = new Map<string, NormalizedParsedEntry>();
  const entries: CatalogEntry[] = [];
```


`tensorblock-awesome-mcp-servers/packages/catalog-builder/src/buildCatalog.ts:40`

```ts
  for (const docsEntry of docsEntries.entries) {
    const id = slugFromUrl(docsEntry.entry.url);
    const previous = seenUrls.get(docsEntry.normalizedUrl);
    if (previous) {
      errors.push({
        code: "duplicate_url",
        message: `Duplicate URL also appears at ${previous.entry.sourcePath}:${previous.entry.line}`,
        entryId: id,
        sourcePath: docsEntry.entry.sourcePath,
        line: docsEntry.entry.line,
      });
      continue;
    }

    seenUrls.set(docsEntry.normalizedUrl, docsEntry);
    entries.push(toCatalogEntry(
```


```mermaid
flowchart TD
    N0_0["Unique address"] --> N0_1["Catalog entry"]
    N1_0["Repeated address"] --> N1_1["Diagnostic with previous location"]
```

## What to check

**Key insight** A second mention can be a mirrored listing. Distinguish the readme mirror check from duplicate category entries. The catalog describes tools. Actual requests go to the server selected by the consumer.

`tensorblock-awesome-mcp-servers/packages/catalog-builder/src/buildCatalog.ts:165`

```ts
function isMirroredInDocs(normalizedUrl: string, docsEntries: NormalizedParsedEntry[]): boolean {
  return docsEntries.some((docsEntry) => docsEntry.normalizedUrl === normalizedUrl);
}

function toCatalogEntry(
  entry: ParsedMarkdownEntry,
  id: string,
  docsPath: string | null,
  featuredInReadme: boolean,
  metadata: CatalogMetadataOverride | undefined,
  sourceMetadata: CatalogSourceMetadata | undefined,
): CatalogEntry {
```


`tensorblock-awesome-mcp-servers/packages/catalog-builder/src/buildCatalog.ts:296`

```ts
function withDerivedSignals(entry: CatalogEntry): CatalogEntry {
  return {
    ...entry,
    installReady: isInstallReady(entry),
    verifiedAt: verifiedAt(entry),
  };
}

function isInstallReady(entry: CatalogEntry): boolean {
  const hasInstallTarget = entry.install.commands.length > 0 || Boolean(entry.links.endpoint);
  const hasKnownTransport = entry.transport.some((transport) => transport !== "unknown");

  return hasInstallTarget && hasKnownTransport && entry.install.confidence !== "low";
}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Next · [catalog-builder](01-catalog-builder.md)
