---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/state-machine-api
repository: git@github.com:databendlabs/state-machine-api.git
explored_at: 2026-12-26T16:02:59+00:00
language: Rust
---
# state-machine-api — Store values and expiration state

This Rust interface defines the state operations a storage implementation must supply. It separates normal keys from expiration bookkeeping.

[All repositories](../README.md) · [databend-meta](../databend-meta/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The trait exposes immutable and mutable map access. A closure can update the cleanup position. A second closure accesses system data. Commit consumes the state handle and can report an input or output error.

```mermaid
flowchart TD
    N0["StateMachineApi"] --> N1["User map"] --> N2["Versioned values"]
```

## What to check in a product

**Key insight.** Replace a key before its original expiration. Test that cleanup cannot remove the new version. Repeat after a failed commit. These mechanisms govern metadata lifetime. Define event history retention separately at the table layer.

```mermaid
flowchart TD
    N0["Expiration map"] --> N1["Cleanup cursor"] --> N2["Commit"]
```

## Source evidence

Source `state-machine-api/src/state_machine_api.rs:29`

```rs
pub trait StateMachineApi<SysData>: Send + Sync {
    /// The map that stores application data.
    type UserMap: mvcc::ViewApi<UserKey> + Send + Sync + 'static;

    /// Returns a reference to the map that stores application data.
    ///
```

Source `state-machine-api/src/state_machine_api.rs:51`

```rs
    fn expire_map(&self) -> &Self::ExpireMap;

    /// Returns a mutable reference to the map that stores expired key data.
    fn expire_map_mut(&mut self) -> &mut Self::ExpireMap;

    /// The timestamp since which to start cleaning expired keys.
```

Source `state-machine-api/src/state_machine_api.rs:79`

```rs
    fn with_sys_data<T>(&self, f: impl FnOnce(&mut SysData) -> T) -> T;

    async fn commit(self) -> Result<(), io::Error>;

    /// Notify subscribers of a key-value change applied to the state machine.
    ///
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/state-machine-api`

Remote `git@github.com:databendlabs/state-machine-api.git`

Revision `c8fa356e111df76ff0d38a392b0a8fde64e9ddcd` · 0.4.1 · Rust

Repository owner `databendlabs` · License record `LICENSE`
