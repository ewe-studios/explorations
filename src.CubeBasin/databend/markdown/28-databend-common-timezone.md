# databend-common-timezone

Timezone conversion helpers.

Source `databend/src/common/timezone/Cargo.toml:1`. This page covers `src/common/timezone` at `7b08e8480d1c`.

## Where the code lives

`src/common/timezone/src/lib.rs`, `src/common/timezone/src/lut.rs`, `src/common/timezone/src/civil.rs`, `src/common/timezone/src/resolve.rs`.

Selected declarations and module names in source order include `civil`, `lut`, `resolve`, `offset_seconds_at`, `local_datetime_at`, `components_from_timestamp`, `fast_utc_from_local`, `wall_clock_is_monotonic`, `DateTimeComponents`, `ResolvedLocalTime`, `LocalTimeResolution`, `resolve_local_datetime`.


```mermaid
flowchart TD
    N0["databend source tree"] --> N1["src/common/timezone"] --> N2["Cargo.toml"] --> N3["databend-common-timezone"]
```

## Dependency boundary

Other manifests here that declare this name include `databend-common-io`, `databend-common-expression`, `databend-common-functions`, `databend-functions-scalar-datetime`.

Declared dependencies include `chrono`, `chrono-tz`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["databend-common-io"] --> N1["databend-common-timezone"] --> N2["chrono"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Manifests that reference this package

- [databend / databend-common-expression](55-databend-common-expression.md) · `dependencies` · `src/common/timezone`
- [databend / databend-common-functions](57-databend-common-functions.md) · `dependencies` · `src/common/timezone`
- [databend / databend-common-io](23-databend-common-io.md) · `dependencies` · `src/common/timezone`
- [databend / databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) · `dependencies` · `src/common/timezone`

## Source coverage

This directory contains 5 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `src/common/timezone/src/lut.rs` · 42 matches
- `src/common/timezone/src/civil.rs` · 25 matches
- `src/common/timezone/src/resolve.rs` · 11 matches
- `src/common/timezone/src/lib.rs` · 9 matches

## Read the implementation

Source `databend/src/common/timezone/src/lib.rs:20`

```rs
mod civil;
mod lut;
mod resolve;
```

Source `databend/src/common/timezone/src/lut.rs:19`

```rs
use std::cell::RefCell;
use std::sync::Arc;
use std::sync::LazyLock;
use std::sync::RwLock;
```

Source `databend/src/common/timezone/src/lib.rs:24`

```rs
use chrono::DateTime;
use chrono::NaiveDateTime;
use chrono::Offset;
use chrono::TimeDelta;
```

## Verification

**Change impact.** Check the contract in `databend-common-io` when changing `databend-common-timezone`. A package test can pass while its caller still expects the earlier interface.

## Continue

[databend](00-overview.md) · [Local index](README.md) · [Next chapter](29-databend-common-tracing.md)
