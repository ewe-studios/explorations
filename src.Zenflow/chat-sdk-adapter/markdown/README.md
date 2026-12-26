# chat-sdk-adapter · Translate a chat thread into a version 2 message

This adapter connects the Chat software development kit (SDK) to Zernio. It supplies the webhook and message methods that a Chat application expects. ZernFlow implements its own receiver.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Translate a chat thread into a version 2 message](00-overview.md)

## Source snapshot

`1e2e7757f141cd2dc397bde1f8cce986100c1919` · TypeScript · MIT License

The source contains 26 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/chat-sdk-adapter`.


```text
src                                15
Root files                          9
.github                             2
```

## Declared scripts and runtime dependencies


```text
build    tsup
dev    tsup --watch
typecheck    tsc --noEmit
test    vitest run --coverage
test:watch    vitest
clean    rm -rf dist
@chat-adapter/shared    ^4.0.0
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
src/adapter.test.ts
src/api-client.test.ts
src/card-mapper.test.ts
src/factory.test.ts
src/webhook.test.ts
```
