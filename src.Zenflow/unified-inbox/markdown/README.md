# unified-inbox · Follow a manual inbox request

Unified Inbox exposes conversations to a browser through server routes. It is a separate client of Zernio. It does not need the ZernFlow graph to read a thread.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Follow a manual inbox request](00-overview.md)

## Source snapshot

`3d62be18923df6fa22fa01037a2057254553206d` · TypeScript · MIT License

The source contains 113 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/unified-inbox`.


```text
src                                98
Root files                         12
assets                              3
```

## Declared scripts and runtime dependencies


```text
dev    next dev --turbopack -p 4100
build    next build
start    next start -p 4100
lint    eslint
test    vitest run
typecheck    tsc --noEmit
@radix-ui/react-avatar    ^1.1.10
@radix-ui/react-dialog    ^1.1.14
@radix-ui/react-dropdown-menu    ^2.1.15
@radix-ui/react-label    ^2.1.7
@radix-ui/react-popover    ^1.1.14
@radix-ui/react-slot    ^1.2.3
@radix-ui/react-tabs    ^1.1.12
@radix-ui/react-tooltip    ^1.2.7
@tanstack/react-query    ^5.80.0
class-variance-authority    ^0.7.1
clsx    ^2.1.1
date-fns    ^4.1.0
lucide-react    ^0.515.0
next    ^15.3.3
react    ^19.1.0
react-dom    ^19.1.0
sonner    ^2.0.5
tailwind-merge    ^3.3.1
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
src/lib/__tests__/api-client.test.ts
src/lib/__tests__/capabilities.test.ts
src/lib/__tests__/format.test.ts
src/lib/__tests__/interactive.test.ts
src/lib/__tests__/media.test.ts
src/lib/__tests__/merge.test.ts
src/lib/__tests__/message-metadata.test.ts
src/lib/__tests__/notifications.test.ts
src/lib/__tests__/optimistic.test.ts
src/lib/__tests__/query-keys.test.ts
src/lib/__tests__/reactions.test.ts
src/lib/__tests__/search.test.ts
src/lib/__tests__/template-utils.test.ts
```
