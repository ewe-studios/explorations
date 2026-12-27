# company

Defines the sample company model shared by the example hosts.

Source `hemocube/examples/company/package.blood:1`. This page covers `examples/company` at `e67e6217b0ad`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["examples/company"] --> N2["package.blood"] --> N3["company"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `hemocube`.

Other manifests here that declare this name include `company.server`, `company.web`, `hemocube.tests`.

Declared dependencies include `hemocube`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["company.server"] --> N1["company"] --> N2["hemocube"]
```

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `examples/company/model.blood` · 7 matches
- `examples/company/schema.sql` · 6 matches

## Read the implementation

Source `hemocube/examples/company/package.blood:1`

```blood
Package {
```

Source `hemocube/examples/company/package.blood:2`

```blood
    name: "company"
```

Source `hemocube/examples/company/package.blood:4`

```blood
    deps: [Dep { name: "hemocube", source: .Workspace, caps: [.Clock] }]
```

## Verification

**Change impact.** Check the contract in `company.server` when changing `company`. A package test can pass while its caller still expects the earlier interface.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](06-start.md)
