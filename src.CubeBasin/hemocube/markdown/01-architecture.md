# hemocube source map

Hemocube implements a separate semantic model in Blood. It offers a useful comparison for agent queries. The TypeScript Worker does not import this planner.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/hemocube`

Remote `git@github.com:cliftonc/hemocube.git`

Revision `e67e6217b0add544e3aa9f97029edadd97ce7c26` · use revision for version · Blood, Python, JavaScript, TypeScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [hemocube.app](02-hemocube-app.md) — `apps/hemocube/package.blood`
- [company.server](03-company-server.md) — `examples/company-server/package.blood`
- [company.web](04-company-web.md) — `examples/company-web/package.blood`
- [company](05-company.md) — `examples/company/package.blood`
- [start](06-start.md) — `examples/start/package.blood`
- [hemocube](07-hemocube.md) — `pkg/core/package.blood`
- [hemocube.file](08-hemocube-file.md) — `pkg/file/package.blood`
- [hemocube.host](09-hemocube-host.md) — `pkg/host/package.blood`
- [hemocube.mcp](10-hemocube-mcp.md) — `pkg/mcp/package.blood`
- [hemocube.tests](11-hemocube-tests.md) — `pkg/tests/package.blood`

The inventory uses tracked files at the recorded revision. It counts 103 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["hemocube"] --> N1["apps/hemocube/package.blood"] --> N2["hemocube.app"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `pkg/` | 28 |
| `examples/` | 27 |
| `site/` | 24 |
| `scripts/` | 17 |
| `apps/` | 2 |

## Verification targets

Test paths include `pkg/tests/file_tests.blood`, `pkg/tests/oracle.blood`, `pkg/tests/package.blood`, `pkg/tests/questions.blood`, `pkg/tests/random_tests.blood`, `pkg/tests/unit_tests.blood`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["pkg/core/plan.blood:48"]
    N0 --> N2["pkg/core/plan.blood:122"]
    N0 --> N3["pkg/core/plan.blood:134"]
```

## Entry points

Source `hemocube/pkg/core/plan.blood:48`

```blood
pub fn Model.plan(m: Model, q: Query, scope: Scope, d: sql.Dialect, now: std.time.Timestamp) -> Plan fails { Refused } {
    if !supports(d) { fail Refused { problems: [Problem { code: "unsupported_database", message: "hemocube supports SQLite and Postgres so far" }] } }
    let problems = m.problems(q, now)
```

Source `hemocube/pkg/core/plan.blood:122`

```blood
priv fn check_scope(m: Model, q: Query, bases: Vec<str>, scope: Scope) fails { Refused } {
    if scope is .Tenant { id } {
        // A null tenant would match nothing, silently. Say so instead.
```

Source `hemocube/pkg/core/plan.blood:134`

```blood
priv fn totals_of(m: Model, q: Query) -> Vec<Total> {
    let wanted = q.measures.clone()
    for f in q.filters { if on_totals(m, f) { f.members(mut wanted) } }
```

## Continue

[First package](02-hemocube-app.md) · [All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
