# state-machine-api source map

This Rust interface defines the state operations a storage implementation must supply. It separates normal keys from expiration bookkeeping.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/state-machine-api`

Remote `git@github.com:databendlabs/state-machine-api.git`

Revision `c8fa356e111df76ff0d38a392b0a8fde64e9ddcd` · 0.4.1 · Rust

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [state-machine-api](02-state-machine-api.md) — `Cargo.toml`

The inventory uses tracked files at the recorded revision. It counts 14 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["state-machine-api"] --> N1["Cargo.toml"] --> N2["state-machine-api"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 7 |
| `.github/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/state_machine_api.rs:29"]
    N0 --> N2["src/state_machine_api.rs:51"]
    N0 --> N3["src/state_machine_api.rs:79"]
```

## Entry points

Source `state-machine-api/src/state_machine_api.rs:29`

```rs
pub trait StateMachineApi<SysData>: Send + Sync {
    /// The map that stores application data.
    type UserMap: mvcc::ViewApi<UserKey> + Send + Sync + 'static;
```

Source `state-machine-api/src/state_machine_api.rs:51`

```rs
    fn expire_map(&self) -> &Self::ExpireMap;

    /// Returns a mutable reference to the map that stores expired key data.
```

Source `state-machine-api/src/state_machine_api.rs:79`

```rs
    fn with_sys_data<T>(&self, f: impl FnOnce(&mut SysData) -> T) -> T;

    async fn commit(self) -> Result<(), io::Error>;
```

## Continue

[First package](02-state-machine-api.md) · [All repositories](../../README.md) · [databend-meta](../../databend-meta/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
