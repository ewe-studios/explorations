# money

Currency formatting.

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__upstream-broken-base-red/package.json:1`. This page covers `apps/evals/datasets/fix/repos-head/fix__upstream-broken-base-red` at `d3fc2143434c`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/evals/datasets/fix/repos-head/fix__upstream-broken-base"] --> N2["package.json"] --> N3["money"]
```

## Dependency boundary

Declared dependencies include `tiny-intl`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["money"] --> N1["tiny-intl"]
```

## Read the implementation

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__upstream-broken-base-red/package.json:1`

```json
{
  "name": "money",
  "version": "5.0.0",
  "type": "module",
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__upstream-broken-base-red/package.json:5`

```json
  "description": "Currency formatting.",
  "scripts": {
    "test": "node --test"
  },
```

Source `lastlight/apps/evals/datasets/fix/repos-head/fix__upstream-broken-base-red/package.json:9`

```json
  "dependencies": {
    "tiny-intl": "^7.0.0"
  }
}
```

## Verification

Declared script names include `test`.

**Integration check.** Resolve `tiny-intl` in the environment that builds `money`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](21-grouper.md)
