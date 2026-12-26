# workshop-quote

Demonstrates the workshop quote site server. Keep its example data separate from the shared site service.

Source `fling/examples/site-servers/workshop-quote/package.json:1`. This page covers `examples/site-servers/workshop-quote` at `22f3b9d0bb80`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["examples/site-servers/workshop-quote"] --> N2["package.json"] --> N3["workshop-quote"]
```

## Dependency boundary

Declared dependencies include `hono`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["workshop-quote"] --> N1["hono"]
```

## Read the implementation

Source `fling/examples/site-servers/workshop-quote/package.json:1`

```json
{
  "private": true,
  "type": "module",
  "dependencies": {
```

Source `fling/examples/site-servers/workshop-quote/package.json:5`

```json
    "hono": "^4.13.16",
    "zod": "^4.1.0"
  },
  "devDependencies": {
```

Source `fling/examples/site-servers/workshop-quote/package.json:9`

```json
    "@nearform/fling": "^0.13.0",
    "@types/node": "^24.0.0"
  }
}
```

## Verification

**Integration check.** Resolve `hono` in the environment that builds `workshop-quote`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](21-fling-gcp-server.md)
