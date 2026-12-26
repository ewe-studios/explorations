---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/prime
repository: git@github.com:cliftonc/prime.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, UltraLang, Python
---
# prime — Understand connection ownership

Prime is a PostgreSQL client in UltraLang. Its generated pool transitions illustrate the state a connection must track between queries.

[All repositories](../README.md) · [drizzle-snowflake](../drizzle-snowflake/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The pool tracks phase, owner, transaction state and the in-flight ticket. The wire layer checks transitions before socket operations. The pool source names its generator and template. Change the template if reproducing these checks.

```mermaid
flowchart TD
    N0["Closed"] --> N1["Connecting"] --> N2["Idle"] --> N3["Leased"]
```

## What to check in a product

**Key insight.** Return a connection while work remains outstanding. Test that the previous handle cannot issue a query under a new lease. A pooled session must also clear tenant state. Basin web requests have a different execution lifecycle.

```mermaid
flowchart TD
    N0["Lease owner"] --> N1["Query ticket"] --> N2["Wire operation"]
```

## Source evidence

Source `prime/lib/prime/pool.ultra:28`

```ultra
reg in_tx0 0..1 0
reg asked0 0..2 0
# Set by a transition if it ever does something a rule forbids.
reg early0 0..1 0
reg intruder0 0..1 0
reg wrong0 0..1 0
```

Source `prime/lib/prime/pool.ultra:42`

```ultra
reg wrong1 0..1 0
reg reused1 0..1 0
reg phase2 0..3 0
reg owner2 0..2 0
reg in_tx2 0..1 0
reg asked2 0..2 0
```

Source `prime/lib/prime/wire.ultra:28`

```ultra
io _LOGIN_MS () # @effects(pure)
  return 10000
# Postgres stops a slow query itself. It gets this much longer to say so before
# prime gives up on it.
io _GRACE_MS () # @effects(pure)
  return 2000
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/prime`

Remote `git@github.com:cliftonc/prime.git`

Revision `9350503d04955e933c61bdfda5fa78091cc8a4c7` · use revision for version · UltraLang, Python, JavaScript

Repository owner `cliftonc` · License record `LICENSE`
