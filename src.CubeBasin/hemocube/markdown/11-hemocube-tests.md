# hemocube.tests

Exercises the Blood model and query behavior against example data.

Source `hemocube/pkg/tests/package.blood:1`. This page covers `pkg/tests` at `e67e6217b0ad`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["pkg/tests"] --> N2["package.blood"] --> N3["hemocube.tests"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `company`, `hemocube`, `hemocube.file`, `hemocube.mcp`.

Declared dependencies include `company`, `hemocube`, `hemocube.file`, `hemocube.mcp`, `sql`, `sql.pg`, `sql.sqlite`, `verify`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["hemocube.tests"] --> N1["company"]
```

## Source coverage

This directory contains 7 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `pkg/tests/oracle.blood` · 25 matches
- `pkg/tests/world.blood` · 16 matches
- `pkg/tests/questions.blood` · 9 matches
- `pkg/tests/unit_tests.blood` · 8 matches

## Read the implementation

Source `hemocube/pkg/tests/package.blood:1`

```blood
Package {
    name: "hemocube.tests"
    caps: [.Clock, .Env, .Fs, .Net, .Random, .Stdio]
    test_caps: [.Clock, .Env, .Fs, .Net, .Random, .Stdio]
```

Source `hemocube/pkg/tests/package.blood:6`

```blood
        Dep { name: "company", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube.file", source: .Workspace, caps: [.Clock] }
        Dep { name: "hemocube.mcp", source: .Workspace, caps: [.Clock, .Stdio] }
```

Source `hemocube/pkg/tests/package.blood:11`

```blood
        Dep { name: "sql.pg", source: .Blood, caps: [.Clock, .Fs, .Net, .Random] }
        Dep { name: "sql.sqlite", source: .Blood, caps: [.Clock, .Fs, .Stdio] }
        Dep { name: "verify", source: .Blood, caps: [] }
    ]
```

## Verification

Start with `pkg/tests/file_tests.blood`, `pkg/tests/oracle.blood`, `pkg/tests/package.blood`, `pkg/tests/questions.blood`.

**Integration check.** Resolve `company` in the environment that builds `hemocube.tests`. Record the version before comparing results across deployments.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
