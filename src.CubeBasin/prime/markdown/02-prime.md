# prime

Prime is a PostgreSQL client in UltraLang. Its generated pool transitions illustrate the state a connection must track between queries.

Source `prime/lib/prime/lib.ultra:1`. This page covers `lib/prime` at `9350503d0495`.

## Where the code lives

`lib/prime/row.ultra`, `lib/prime/sql.ultra`, `lib/prime/pool.ultra`, `lib/prime/time.ultra`, `lib/prime/wire.ultra`, `lib/prime/scram.ultra`.


```mermaid
flowchart TD
    N0["prime source tree"] --> N1["lib/prime"] --> N2["lib.ultra"] --> N3["prime"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["prime"] --> N1["Selected code"] --> N2["row.ultra"]
```

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 5. The following files have the most matches. Counts include fields and test helpers.

- `lib/prime/sql.ultra` · 2 matches
- `lib/prime/lib.ultra` · 2 matches
- `lib/prime/wire.ultra` · 1 matches
- `lib/prime/scram.ultra` · 1 matches

## Read the implementation

Source `prime/lib/prime/sql.ultra:6`

```ultra
use ./time as tm

# op: 1 =  2 <>  3 >  4 <  5 and  6 or  7 everything  8 <> or no value
#     9 in a list  10 no value  11 has a value
```

Source `prime/lib/prime/wire.ultra:6`

```ultra
use ./pool
use ./row
use ./sql as sq
use ./scram
```

Source `prime/lib/prime/scram.ultra:20`

```ultra
const ROUND = [
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
  0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
```

## Verification

**Scope check.** Use `lib/prime/lib.ultra` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[prime](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
