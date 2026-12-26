# lastlight-deploy-tools

The tools the site deploy jobs run, installed from this lockfile with scripts off. Keep wrangler in step with pnpm-lock.yaml.

Source `lastlight/.github/deploy-tools/package.json:1`. This page covers `.github/deploy-tools` at `d3fc2143434c`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1[".github/deploy-tools"] --> N2["package.json"] --> N3["lastlight-deploy-tools"]
```

## Dependency boundary

Declared dependencies include `wrangler`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-deploy-tools"] --> N1["wrangler"]
```

## Read the implementation

Source `lastlight/.github/deploy-tools/package.json:1`

```json
{
  "name": "lastlight-deploy-tools",
```

Source `lastlight/.github/deploy-tools/package.json:3`

```json
  "private": true,
  "description": "The tools the site deploy jobs run, installed from this lockfile with scripts off. Keep wrangler in step with pnpm-lock.yaml.",
```

Source `lastlight/.github/deploy-tools/package.json:6`

```json
    "wrangler": "4.171.0"
  }
```

## Verification

**Integration check.** Resolve `wrangler` in the environment that builds `lastlight-deploy-tools`. Record the version before comparing results across deployments.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](04-lastlight-evals.md)
