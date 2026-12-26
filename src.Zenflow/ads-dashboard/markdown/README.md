# ads-dashboard · Constrain the browser to advertising reads

The dashboard proxies selected advertising reads through Next.js. The proxy chooses a credential for each request and restricts the upstream path.

[All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

## Reading order

- [Constrain the browser to advertising reads](00-overview.md)

## Source snapshot

`f7ee7129bb8f6f4c0aa5d28b8d648b14b51ae302` · TypeScript and React · MIT License

The source contains 64 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/ads-dashboard`.


```text
components                         25
lib                                16
Root files                         14
app                                 7
assets                              1
public                              1
```

## Declared scripts and runtime dependencies


```text
dev    next dev
build    next build
start    next start
lint    eslint
test    vitest run
class-variance-authority    ^0.7.1
clsx    ^2.1.1
lucide-react    ^1.26.0
next    16.2.11
radix-ui    ^1.6.5
react    19.2.4
react-dom    19.2.4
recharts    ^3.10.0
shadcn    ^4.14.0
sonner    ^2.0.7
tailwind-merge    ^3.6.0
tw-animate-css    ^1.4.0
```

## Test entry points

Examples of tracked test files and fixtures follow. These paths describe the source snapshot. No application tests were run for this documentation.


```text
lib/campaigns.test.ts
lib/map-with-concurrency.test.ts
lib/metrics.test.ts
lib/proxy-allowlist.test.ts
lib/zernio/client.test.ts
```
