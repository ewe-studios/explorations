# tensorblock-awesome-mcp-servers · Resolve duplicate server listings

This project builds a catalog of Model Context Protocol (MCP) servers from Markdown and metadata. Its builder tracks the source locations of entries.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Resolve duplicate server listings](00-overview.md)
- [catalog-builder](01-catalog-builder.md)
- [config-generator](02-config-generator.md)
- [profile-renderer](03-profile-renderer.md)
- [registry-api](04-registry-api.md)
- [registry-mcp](05-registry-mcp.md)

## Source snapshot

`b10887f98a1a7de0ffbc181900f13da6aa001566` · TypeScript and Markdown · MIT License

The source contains 8,632 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/tensorblock-awesome-mcp-servers`.


```text
data                             8513
docs                               40
.github                            36
packages                           32
Root files                          9
schemas                             2
```

## Declared scripts and runtime dependencies


```text
build    tsc -p tsconfig.base.json
test    vitest run --passWithNoTests
typecheck    tsc -p tsconfig.base.json --noEmit
catalog:build    tsx packages/catalog-builder/src/cli.ts
catalog:health    node .github/scripts/check-catalog-health.mjs
profiles:build    tsx packages/profile-renderer/src/cli.ts
config:generate    tsx packages/config-generator/src/cli.ts
registry:mcp    tsx packages/registry-mcp/src/server.ts
registry:api    node dist-ts/packages/registry-api/src/server.js
registry:api:dev    tsx packages/registry-api/src/server.ts
start    npm run registry:api
@modelcontextprotocol/sdk    ^1.0.0
ajv    ^8.0.0
ajv-formats    ^3.0.1
zod    ^3.0.0
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
packages/catalog-builder/test/buildCatalog.test.ts
packages/catalog-builder/test/metadata.test.ts
packages/catalog-builder/test/parseMarkdown.test.ts
packages/catalog-builder/test/schema.test.ts
packages/catalog-builder/test/sourceMetadata.test.ts
packages/config-generator/test/dbprintInstall.test.ts
packages/config-generator/test/generateConfig.test.ts
packages/config-generator/test/whooshInstall.test.ts
packages/profile-renderer/test/renderProfiles.test.ts
packages/registry-api/test/badge.test.ts
packages/registry-api/test/docsExamples.test.ts
packages/registry-api/test/profilePage.test.ts
packages/registry-api/test/search.test.ts
packages/registry-api/test/server.test.ts
```
