# prime source map

Prime is a PostgreSQL client in UltraLang. Its generated pool transitions illustrate the state a connection must track between queries.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/prime`

Remote `git@github.com:cliftonc/prime.git`

Revision `9350503d04955e933c61bdfda5fa78091cc8a4c7` · use revision for version · UltraLang, Python, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [prime](02-prime.md) — `lib/prime/lib.ultra`

The inventory uses tracked files at the recorded revision. It counts 223 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["prime"] --> N1["lib/prime/lib.ultra"] --> N2["prime"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `tests/` | 149 |
| `examples/` | 25 |
| `site/` | 22 |
| `tools/` | 10 |
| `lib/` | 8 |
| `scripts/` | 5 |

## Verification targets

Test paths include `tests/broken/changes.txt`, `tests/broken/mutations.txt`, `tests/docs/changed.prime`, `tests/docs/check.py`, `tests/docs/main.ultra`, `tests/docs/more.prime`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["lib/prime/pool.ultra:28"]
    N0 --> N2["lib/prime/pool.ultra:42"]
    N0 --> N3["lib/prime/wire.ultra:28"]
```

## Entry points

Source `prime/lib/prime/pool.ultra:28`

```ultra
reg in_tx0 0..1 0
reg asked0 0..2 0
# Set by a transition if it ever does something a rule forbids.
```

Source `prime/lib/prime/pool.ultra:42`

```ultra
reg wrong1 0..1 0
reg reused1 0..1 0
reg phase2 0..3 0
```

Source `prime/lib/prime/wire.ultra:28`

```ultra
io _LOGIN_MS () # @effects(pure)
  return 10000
# Postgres stops a slow query itself. It gets this much longer to say so before
```

## Continue

[First package](02-prime.md) · [All repositories](../../README.md) · [drizzle-snowflake](../../drizzle-snowflake/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
