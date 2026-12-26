# zernio-node · Bind each request to its workspace

ZernFlow imports the Node software development kit (SDK). Its constructor holds the credential. The generated method supplies the route. The app owns the values that fill it.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-cli](../../zernio-cli/markdown/README.md)

## Reading order

- [Bind each request to its workspace](00-overview.md)
- [Decide when a version 2 write can repeat](01-retries.md)
- [Version 2 operation map](02-v2.md)

## Source snapshot

`0ec19250dc933358dd1c4b340a78e9910fbcc4b7` · TypeScript · Apache License

The source contains 47 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernio-node`.


```text
src                                19
tests                              10
Root files                          8
scripts                             5
.github                             3
examples                            2
```

## Declared scripts and runtime dependencies


```text
generate    openapi-ts -i openapi.yaml -o src/generated -c @hey-api/client-fetch && npm run generate:client
generate:client    npx tsx scripts/generate-client.ts
generate:v2    npx tsx scripts/generate-v2.ts
build    tsup src/index.ts --format cjs,esm --dts --clean
dev    tsup src/index.ts --format cjs,esm --dts --watch
lint    eslint src
typecheck    tsc --noEmit
test    vitest run
test:watch    vitest
test:deno    deno test --allow-read --allow-env tests/deno/smoke.ts
prepublishOnly    npm run build
fetch-spec    curl -o openapi.yaml https://zernio.com/openapi.yaml
fetch-spec:v2    curl -f -o openapi-v2.yaml https://zernio.com/openapi-v2.yaml
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
tests/client.test.ts
tests/deno/smoke.ts
tests/endpoints.test.ts
tests/errors.test.ts
tests/isolation.test.ts
tests/path-params.test.ts
tests/request-init.test.ts
tests/timeout.test.ts
tests/track.test.ts
tests/v2.test.ts
```
