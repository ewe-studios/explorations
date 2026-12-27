# slugger

Slug helper.

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/package.json:1`. This page covers `apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/vendor/tiny-case/index.js`.

Selected declarations and module names in source order include `kebabCase`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos-head/fix__reproducible-api-rem"] --> N2["package.json"] --> N3["slugger"]
```

## Dependency boundary

Declared dependencies include `tiny-case`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["slugger"] --> N1["tiny-case"]
```

## Source coverage

This directory contains 2 tracked paths outside nested package directories. The index found declarations in 1. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/vendor/tiny-case/index.js` · 1 matches

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/vendor/tiny-case/index.js:2`

```js
export function kebabCase(input) {
  return String(input).trim().toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/package.json:1`

```json
{
  "name": "slugger",
  "version": "1.4.0",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__reproducible-api-removal/package.json:6`

```json
  "scripts": {
    "test": "node --test"
  },
  "imports": {
```

## Verification

Declared script names include `test`.

**Integration check.** Resolve `tiny-case` in the environment that builds `slugger`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](20-money.md)
