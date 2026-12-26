---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/openraft
repository: git@github.com:databendlabs/openraft.git
explored_at: 2026-12-26T16:02:59+00:00
language: Python, Rust
---
# openraft — Build a replicated service

OpenRaft supplies the consensus machinery for a replicated application. The host supplies the storage and networking implementations.

[All repositories](../README.md) · [state-machine-api](../state-machine-api/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The construction path accepts node configuration and implementation handles. The runtime configuration handle controls a running instance. Separate directories contain replication, membership, voting and storage logic. The library cannot choose the business key for a purchase.

```mermaid
flowchart TD
    N0["Node configuration"] --> N1["Raft builder"] --> N2["Running node"]
```

## What to check in a product

**Key insight.** A service can agree on two distinct log entries that represent one retried payment. Test duplicate handling at the application boundary even when the log is consistent. Keep consensus out of the Worker deployment checklist.

```mermaid
flowchart TD
    N0["Node"] --> N1["Runtime configuration"] --> N2["Metrics inspection"]
```

## Source evidence

Source `openraft/openraft/src/raft/mod.rs:497`

```rs
    pub async fn new<LS, N>(
        id: C::NodeId,
        config: Arc<Config>,
        network: N,
        log_store: LS,
        state_machine: SM,
```

Source `openraft/openraft/src/raft/mod.rs:536`

```rs
    pub async fn build<LS, N>(
        id: C::NodeId,
        config: Arc<Config>,
        network: N,
        mut log_store: LS,
        mut state_machine: SM,
```

Source `openraft/openraft/src/raft/mod.rs:772`

```rs
    pub fn runtime_config(&self) -> RuntimeConfigHandle<'_, C> {
        RuntimeConfigHandle::new(self.inner.as_ref())
    }

    /// Return the config of this Raft node.
    pub fn config(&self) -> &Arc<Config> {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/openraft`

Remote `git@github.com:databendlabs/openraft.git`

Revision `a327dcadfdf61c36a93a329e968890517bd56caa` · use revision for version · Rust, Python

Repository owner `databendlabs` · License record `LICENSE-APACHE`
