# slugger

Slug helper.

Source `lastlight/apps/evals/datasets/fix/repos/fix__reproducible-api-removal/package.json:1`. This page covers `apps/evals/datasets/fix/repos/fix__reproducible-api-removal` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/fix/repos/fix__reproducible-api-removal/vendor/tiny-case/index.js`, `apps/evals/datasets/fix/repos/fix__reproducible-api-removal/src/slug.js`.

Selected declarations and module names in source order include `kebab`, `slug`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos/fix__reproducible-api-removal"] --> N2["package.json"] --> N3["slugger"]
```

## Dependency boundary

Declared dependencies include `tiny-case`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["slugger"] --> N1["tiny-case"]
```

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/datasets/fix/repos/fix__reproducible-api-removal/vendor/tiny-case/index.js` · 1 matches
- `apps/evals/datasets/fix/repos/fix__reproducible-api-removal/src/slug.js` · 1 matches

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos/fix__reproducible-api-removal/vendor/tiny-case/index.js:2`

```js
export function kebab(input) {
  return String(input).trim().toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__reproducible-api-removal/src/slug.js:1`

```js
import { kebab } from "#tiny-case";

/** Turn a title into a URL slug. */
export function slug(title) {
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__reproducible-api-removal/package.json:1`

```json
{
  "name": "slugger",
  "version": "1.4.0",
  "type": "module",
```

## Verification

Start with `apps/evals/datasets/fix/repos/fix__reproducible-api-removal/test/slug.test.js`.

Declared script names include `test`.

**Integration check.** Resolve `tiny-case` in the environment that builds `slugger`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](26-money.md)
