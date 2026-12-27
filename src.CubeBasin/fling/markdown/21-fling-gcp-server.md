# fling-gcp-server

Hosts the Fling service on Google Cloud.

Source `fling/platforms/gcp/server/package.json:1`. This page covers `platforms/gcp/server` at `22f3b9d0bb80`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["platforms/gcp/server"] --> N2["package.json"] --> N3["fling-gcp-server"]
```

## Dependency boundary

Declared dependencies include `@google-cloud/firestore`, `@google-cloud/storage`, `google-auth-library`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["fling-gcp-server"] --> N1["@google-cloud/firestore"]
```

## Read the implementation

Source `fling/platforms/gcp/server/package.json:1`

```json
{
  "name": "fling-gcp-server",
  "private": true,
```

Source `fling/platforms/gcp/server/package.json:4`

```json
  "type": "module",
  "dependencies": {
    "@google-cloud/firestore": "9.4.1",
```

Source `fling/platforms/gcp/server/package.json:7`

```json
    "@google-cloud/storage": "9.0.0",
    "google-auth-library": "11.3.4"
  }
```

## Verification

**Integration check.** Resolve `@google-cloud/firestore` in the environment that builds `fling-gcp-server`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
