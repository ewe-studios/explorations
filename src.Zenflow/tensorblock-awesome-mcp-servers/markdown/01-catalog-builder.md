# catalog-builder

Parse Markdown and resolve duplicate addresses before creating entries.

```mermaid
flowchart TD
    N0_0["Source package"] --> N0_1["catalog-builder"] --> N0_2["buildCatalog.ts"]
```

## Trace the boundary

The imports below locate the data types and functions used by this package. Compare the input to the returned fields before interpreting the result.

`tensorblock-awesome-mcp-servers/packages/catalog-builder/src/buildCatalog.ts:1`

```ts
import type {
  CatalogBuildError,
  CatalogEntry,
  CatalogMetadataOverride,
  CatalogSourceMetadata,
  ParsedMarkdownEntry,
} from "./types.js";
import { CATEGORY_TO_DOCS_PATH } from "./category-map.js";
import { parseMarkdownEntries, slugFromUrl } from "./parseMarkdown.js";
```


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
```


```mermaid
flowchart TD
    N0_0["Input"] --> N0_1["Transform"] --> N0_2["Result"]
```

## What to check

**Key insight** A URL can occur in both the readme and a category. Duplicate category entries carry source locations.

`tensorblock-awesome-mcp-servers/packages/catalog-builder/src/buildCatalog.ts:37`

```ts
  const seenUrls = new Map<string, NormalizedParsedEntry>();
  const entries: CatalogEntry[] = [];

  for (const docsEntry of docsEntries.entries) {
    const id = slugFromUrl(docsEntry.entry.url);
    const previous = seenUrls.get(docsEntry.normalizedUrl);
    if (previous) {
      errors.push({
        code: "duplicate_url",
        message: `Duplicate URL also appears at ${previous.entry.sourcePath}:${previous.entry.line}`,
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Resolve duplicate server listings](00-overview.md)

Next · [config-generator](02-config-generator.md)
