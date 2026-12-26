# crisp-mcp · Expose Crisp conversations to a tool client

This Model Context Protocol (MCP) server provides tools over Crisp. It uses Crisp configuration and session identifiers. It runs independently of ZernFlow.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Expose Crisp conversations to a tool client](00-overview.md)

## Source snapshot

`2e850cef9f19ffb41294045a8a2a50de7704767e` · TypeScript · MIT License

The source contains 8 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/crisp-mcp`.


```text
Root files                          6
src                                 2
```

## Declared scripts and runtime dependencies


```text
build    tsc
dev    tsc --watch
start    node dist/index.js
prepare    npm run build
@modelcontextprotocol/sdk    ^1.0.0
```

## Verification

Review the cited excerpts against this revision. The exploration describes static behavior. No live service calls were made.
