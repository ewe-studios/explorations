# hemocube

Compares a model with the live database before anyone asks a question.

Source `hemocube/pkg/core/package.blood:1`. This page covers `pkg/core` at `e67e6217b0ad`.

## Where the code lives

`pkg/core/fit.blood`, `pkg/core/plan.blood`, `pkg/core/check.blood`, `pkg/core/dates.blood`, `pkg/core/model.blood`, `pkg/core/names.blood`.

Selected declarations and module names in source order include `Model`, `Scope`, `Column`, `Plan`, `first_steps`, `is_number`, `BadSql`, `SqlPart`, `sql_parts`, `Grain`, `Span`, `span_of`, `floor_date`, `step_date`, `stamp`, `floor_ms`.


```mermaid
flowchart TD
    N0["hemocube source tree"] --> N1["pkg/core"] --> N2["package.blood"] --> N3["hemocube"]
```

## Dependency boundary

Other manifests here that declare this name include `hemocube.app`, `company.server`, `company.web`, `company`, `start`, `hemocube.file`, `hemocube.host`, `hemocube.mcp`, `hemocube.tests`.

Declared dependencies include `sql`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["hemocube.app"] --> N1["hemocube"] --> N2["sql"]
```

## Source coverage

This directory contains 14 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `pkg/core/plan.blood` · 28 matches
- `pkg/core/model.blood` · 22 matches
- `pkg/core/query.blood` · 21 matches
- `pkg/core/resolve.blood` · 20 matches

## Read the implementation

Source `hemocube/pkg/core/fit.blood:5`

```blood
pub fn Model.faults_in(m: Model, scope: Scope) -> Vec<str> needs { sql.Db } {
    let out: Vec<str> = []
    let d = sql.Db.dialect()
    let epoch = std.time.Timestamp { ns: 0 }
```

Source `hemocube/pkg/core/plan.blood:9`

```blood
pub enum Scope {
    /// Only rows whose tenant column equals this.
    Tenant { id: sql.Val },
    /// No tenant. Only cubes marked shared can be read.
```

Source `hemocube/pkg/core/check.blood:5`

```blood
pub fn Model.new(move cubes: Vec<CubeDef>) -> Model fails { BadModel } {
    let faults: Vec<str> = []
    if cubes.is_empty() { faults.push("a model needs at least one cube") }
    for i in 0..cubes.len() {
```

## Verification

**Change impact.** Check the contract in `hemocube.app` when changing `hemocube`. A package test can pass while its caller still expects the earlier interface.

## Continue

[hemocube](00-overview.md) · [Local index](README.md) · [Next chapter](08-hemocube-file.md)
