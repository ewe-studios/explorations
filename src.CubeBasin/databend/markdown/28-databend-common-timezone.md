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
