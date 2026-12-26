---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/hemocube
repository: git@github.com:cliftonc/hemocube.git
explored_at: 2026-12-26T16:02:59+00:00
language: Blood, JavaScript, Python, TypeScript
---
# hemocube — Checked queries in Blood

Hemocube implements a separate semantic model in Blood. It offers a useful comparison for agent queries. The TypeScript Worker does not import this planner.

[All repositories](../README.md) · [drizzle-cube](../drizzle-cube/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

Model.plan takes a model, query, scope, dialect and clock. It can refuse the request before producing a plan. It derives base cubes and checks scope. The planner represents splits and totals separately. The core package declares a dependency on the Blood query library. The host and tool packages live outside the core.

```mermaid
flowchart TD
    N0["Model and query"] --> N1["Check problems"] --> N2["Check scope"] --> N3["Plan"]
```

## What to check in a product

**Key insight.** A derived measure can require data from a cube absent from the visible dimensions. Test scope using the full set of underlying cubes. Compare totals from the two planners on fixed input before sharing a metric name. Do not assume compatible wire formats.

```mermaid
flowchart TD
    N0["Measures"] --> N1["Base cubes"] --> N2["Required scope"]
```

## Source evidence

Source `hemocube/pkg/core/plan.blood:48`

```blood
pub fn Model.plan(m: Model, q: Query, scope: Scope, d: sql.Dialect, now: std.time.Timestamp) -> Plan fails { Refused } {
    if !supports(d) { fail Refused { problems: [Problem { code: "unsupported_database", message: "hemocube supports SQLite and Postgres so far" }] } }
    let problems = m.problems(q, now)
    if !problems.is_empty() { fail Refused { problems } }
    let bases = m.bases(q)
    check_scope(m, q, bases, scope)?
```

Source `hemocube/pkg/core/plan.blood:122`

```blood
priv fn check_scope(m: Model, q: Query, bases: Vec<str>, scope: Scope) fails { Refused } {
    if scope is .Tenant { id } {
        // A null tenant would match nothing, silently. Say so instead.
        if !(id is .Null) { return }
    }
    for name in m.cubes_read(q) {
```

Source `hemocube/pkg/core/plan.blood:134`

```blood
priv fn totals_of(m: Model, q: Query) -> Vec<Total> {
    let wanted = q.measures.clone()
    for f in q.filters { if on_totals(m, f) { f.members(mut wanted) } }
    let out: Vec<Total> = []
    for x in wanted {
        let .Some((cube, _)) = split_member(x) else { continue }
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/hemocube`

Remote `git@github.com:cliftonc/hemocube.git`

Revision `e67e6217b0add544e3aa9f97029edadd97ce7c26` · use revision for version · Blood, Python, JavaScript, TypeScript

Repository owner `cliftonc` · License record `LICENSE`
