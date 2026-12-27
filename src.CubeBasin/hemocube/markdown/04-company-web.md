# company.web

Shows the company example through the web interface.

Source `hemocube/examples/company-web/package.blood:1`. This page covers `examples/company-web` at `e67e6217b0ad`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["examples/company-web"] --> N2["package.blood"] --> N3["company.web"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `company`, `hemocube`, `hemocube.mcp`.

Declared dependencies include `company`, `hemocube`, `hemocube.mcp`, `sql`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["company.web"] --> N1["company"]
```

## Source coverage

This directory contains 9 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `examples/company-web/page.js` · 29 matches
- `examples/company-web/engine.js` · 15 matches
- `examples/company-web/worker.js` · 5 matches
- `examples/company-web/main.blood` · 4 matches

## Read the implementation

Source `hemocube/examples/company-web/package.blood:1`

```blood
Package {
    name: "company.web"
    entry: "company.web.main"
    caps: [.Clock, .Stdio]
```

Source `hemocube/examples/company-web/package.blood:6`

```blood
        Dep { name: "company", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube.mcp", source: .Workspace, caps: [.Clock, .Stdio] }
        Dep { name: "sql", source: .Blood, caps: [.Clock] }
```

Source `hemocube/examples/company-web/package.blood:11`

```blood
    ffi: Ffi {
        symbols: ["page_*"]
        common: Link { ld_flags: ["--allow-undefined"] }
    }
```

## Verification

**Integration check.** Resolve `company` in the environment that builds `company.web`. Record the version before comparing results across deployments.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](05-company.md)
