# shadcn-places-example

A bare consumer project. Proves the registry item actually installs and compiles.

Source `shadcn-places/example/package.json:1`. This page covers `example` at `ff2eb9dcc63e`.

## Where the code lives

`example/src/App.tsx`, `example/src/Typed.tsx`, `example/src/lib/utils.ts`.

Selected declarations and module names in source order include `App`, `Typed`, `cn`.


```mermaid
flowchart TD
    N0["shadcn-places source tree"] --> N1["example"] --> N2["package.json"] --> N3["shadcn-places-example"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `shadcn-places`.

Declared dependencies include `@orpc/client`, `@orpc/contract`, `@orpc/tanstack-query`, `@tanstack/react-query`, `cn`, `radix-ui`, `zod`, `shadcn-places`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["shadcn-places-example"] --> N1["@orpc/client"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [shadcn-places / shadcn-places](02-shadcn-places.md) · `dependencies` · `link:shadcn-places`

## Source coverage

This directory contains 11 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `example/src/Typed.tsx` · 5 matches
- `example/src/App.tsx` · 3 matches
- `example/src/lib/utils.ts` · 1 matches

## Read the implementation

Source `shadcn-places/example/src/App.tsx:17`

```tsx
import { useState } from "react"
import { PlacesPicker, type PlacesValue } from "@/components/places-picker"

/**
```

Source `shadcn-places/example/src/Typed.tsx:28`

```tsx
import { useState } from "react"
import { QueryClient, QueryClientProvider, useQuery } from "@tanstack/react-query"
import { createTanstackQueryUtils } from "@orpc/tanstack-query"
import { createPlacesClient } from "shadcn-places/client"
```

Source `shadcn-places/example/src/lib/utils.ts:1`

```ts
import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"

/** What every shadcn component expects to find at `@/lib/utils`. */
```

## Verification

Declared script names include `setup`, `install-picker`, `check`.

**Integration check.** Resolve `@orpc/client` in the environment that builds `shadcn-places-example`. Record the version before comparing results across deployments.

## Continue

[shadcn-places](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
