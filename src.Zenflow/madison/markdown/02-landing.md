# Build the public pages

@madison/landing lives in `apps/landing`. The package uses a static Next.js export. Its build output supplies public pages without a running scheduler.

```mermaid
flowchart TD
    N0_0["Madison workspace"] --> N0_1["apps/landing"] --> N0_2["next.config.ts"]
```

## Trace the boundary

The production dependency list contains no direct @madison package. Check the entry point for the local modules it loads.

`madison/apps/landing/package.json:1`

```json
{
  "name": "@madison/landing",
  "version": "0.0.0",
  "private": true,
  "description": "Madison's public landing page, a static Next.js export.",
  "scripts": {
```


`madison/apps/landing/next.config.ts:1`

```ts
import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  reactStrictMode: true,
  // A static site: `next build` writes plain files to out/, with no server.
  output: 'export',
  images: { unoptimized: true },
};

export default nextConfig;
```


```mermaid
flowchart TD
    N0_0["Package manifest"] --> N0_1["Entry point"] --> N0_2["Local implementation"]
```

## What to check

**Key insight** A successful static build says nothing about the authenticated application or advertising jobs.

`madison/apps/landing/package.json:7`

```json
    "dev": "next dev -p 3100",
    "build": "next build",
    "test": "node --test 'test/*.test.mjs'",
    "typecheck": "next typegen && tsc --noEmit"
  },
  "dependencies": {
    "@phosphor-icons/react": "^2.1.10",
    "crisp-sdk-web": "^1.2.1",
    "geist": "^1.7.0",
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [ads-dashboard](../../ads-dashboard/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Install the local application](01-cli.md)

Next · [Route an unsigned visitor](03-web.md)
