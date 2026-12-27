# money

Currency formatting.

Source `lastlight/apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/package.json:1`. This page covers `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red` at `d3fc2143434c`.

## Where the code lives

`apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/src/rates.js`, `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/src/format.js`.

Selected declarations and module names in source order include `convert`, `formatMoney`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos/fix__upstream-broken-base-red"] --> N2["package.json"] --> N3["money"]
```

## Dependency boundary

Declared dependencies include `tiny-intl`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["money"] --> N1["tiny-intl"]
```

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/src/rates.js` · 1 matches
- `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/src/format.js` · 1 matches

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/src/rates.js:2`

```js
export function convert(minorUnits, rate) {
  // Regression landed on main in #874: the rounding was dropped, so this
  // returns a fractional amount and every downstream total is wrong.
  return minorUnits * rate;
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/src/format.js:2`

```js
export function formatMoney(minorUnits, currency = "USD") {
  return new Intl.NumberFormat("en-US", { style: "currency", currency }).format(
    minorUnits / 100,
  );
```

Source `lastlight/apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/package.json:1`

```json
{
  "name": "money",
  "version": "5.0.0",
  "type": "module",
```

## Verification

Start with `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/test/format.test.js`, `apps/evals/datasets/fix/repos/fix__upstream-broken-base-red/test/rates.test.js`.

Declared script names include `test`.

**Integration check.** Resolve `tiny-intl` in the environment that builds `money`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
