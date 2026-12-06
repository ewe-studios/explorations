# Laws of bucket coordination

This page states the laws that make a fleet coordinate through an object
store. It covers the new `workerd` cluster and `celld`. The prefix is BC, for
Bucket Coordination.

The laws are written against the protocol, not against one implementation.
Where the two implementations differ, the law says so.

The core idea: the bucket is shared memory. The only atomic operation is a
conditional write. The lease is the timeout. The epoch is the fence. The log
is the durable state. The acknowledgement is a response to the client.

## Terms

| Term | Meaning |
|---|---|
| Node | One server process. |
| Lease | A node record with an expiry, `nodes/<node>.json`. |
| Object | One Durable Object in `workerd`, or one cell in `celld`. |
| Leader | The node named in the object's ownership record. |
| Epoch | A counter that increases each time an object changes leader. |
| Log | The append-only record of committed SQLite pages. |
| Snapshot | A checkpoint of the log at a frame. |
| Acknowledgement | The success response to the client. |

```mermaid
flowchart TB
  R["Request for object O"] --> C{"Route cached and peer live?"}
  C -->|"yes"| P["Send to peer"]
  C -->|"no"| L["Read leader.json"]
  L -->|"live peer"| P
  L -->|"this node"| S["Serve as leader"]
  L -->|"no live leader"| W["Conditional write: epoch + 1"]
  W -->|"won"| S
  W -->|"lost"| L
```

## How to check a law

A law is a statement over two things:

- the bucket records, read at one instant,
- one transition: a renewal, a claim, a commit, a takeover, or a restore.

A **state** law checks one snapshot of the fleet. Example: no object has two
leaders.

A **transition** law checks one pair of snapshots. Example: an epoch increases
by exactly one on a claim.

The table turns six laws into scenarios.

| Law | Given | When | Then |
|---|---|---|---|
| BC-2 | A lease expires at `T`. | A peer checks at `T - 1` and at `T`. | The node is live at `T - 1` and dead at `T`. |
| BC-8 | Two claimants read the same version `v`. | Both send `If-Match: v`. | One write succeeds. The other gets 412 and reads the new record. |
| BC-19 | A leader uploads a batch. | The leader record changed before the check. | The leader does not acknowledge. |
| BC-21 | A write was acknowledged. | The leader dies and a new leader restores. | The write is present. |
| BC-22 | A stale leader writes a batch to its old epoch. | The new leader restores before or after the write. | Before: the write may be included. After: it is ignored. |
| BC-23 | A snapshot is at frame 10, and batches cover 11 to 15. | A restore runs. | The state is at frame 15. |

The laws do not cover four things:

- a clock skew larger than the allowed bound,
- a compromised bucket credential,
- an unacknowledged write that appears or does not,
- atomicity across two objects. Each object is independent.

## 1. Membership laws

### BC-1. One lease record per node

Each node has one record at `nodes/<node>.json`. The node id is fresh for each
process. A restart makes a new id and a new record.

### BC-2. A peer is live while its lease has not expired

A peer is live when `record.expires_ms > now_ms`.

Both values are absolute wall-clock milliseconds. The peer uses its own clock.
The holder uses its own clock for its early stop. The 2-second maximum skew
bounds the difference.

Source: `src/workerd/server/cluster/registry.rs`, `listed_live` and `live`;
`crates/celld/ownership_store.rs`, `NodeLeaseWire`.

### BC-3. A renewal is a conditional write on the previous version

The first write requires the key to be absent. Every later write requires the
version the node last wrote. If another writer replaced the record, the write
fails, and the node must stop serving.

```rust
let guard = self.own.borrow().clone().map_or(Guard::Absent, Guard::Match);
```

Source: `src/workerd/server/cluster/registry.rs`, `renew`.

### BC-4. A node that cannot renew its lease must stop serving

The lease holder stops before its lease expires. It stops serving and ends the
process. The supervisor restarts it.

The holder's stop point is earlier than the peer's expiry point. The difference
is twice the maximum allowed clock skew.

Source: `logic/lease.rs`, `Timing::holds` and `safety_ms`.

### BC-5. The listing is a cache, not the authority

A listing of `nodes/` fills an in-memory map. The map is used for routing. A
node missing from the map is read directly. A stale map never creates
ownership; the ownership record does.

Source: `registry.rs`, `peers_inner` and `live`.

## 2. Ownership laws

### BC-6. One object has one leader at a time

The object's ownership record names one node and one epoch.

```rust
struct LeaderRecord {
    node: String,
    epoch: u64,
    from: u64,
}
```

Source: `src/workerd/server/cluster/leadership.rs`.

`celld` uses a two-field record:

```rust
struct OwnerWire<'a> {
    node: &'a str,
    epoch: u64,
}
```

Source: `crates/celld/ownership_store.rs:21-26`.

### The `from` field

`from` is the epoch being recovered. A claim copies `from` from the record it
replaces and sets `epoch + 1`. The opening write sets `from = epoch`.

```text
A opened:   {node: A, epoch: 6, from: 6}
B claims:   {node: B, epoch: 7, from: 6}   recover = 6
B opens:    {node: B, epoch: 7, from: 7}   recover = none
```

If A claimed `{node: A, epoch: 6, from: 5}` and died before it opened, B's
claim is `{node: B, epoch: 7, from: 5}`. B recovers epoch 5, not 6, because
epoch 6 never opened.

Source: `src/workerd/server/cluster/leadership.rs`, `successor` and `open`.

`celld` has no `from`. It builds an epoch chain from the `ltx/e<epoch>`
prefixes. Source: `docs/guarantees.md`, "Epoch-chain restore".

### BC-7. The ownership record is the authority

Routing reads it. A claim writes it. A release writes it. No other object
decides who leads an object.

A release writes the same record with an empty `node`. The epoch does not
change. The next claim increments it. A release does not wait for the lease to
expire; a crash takeover does.

### BC-8. A claim is a conditional write

- If the record is absent, the claim uses `If-None-Match: *`.
- If the record is present, the claim uses `If-Match: <ETag>`.
- The body names the claimant and the next epoch.

Only one conditional write on the same version can succeed. That is the
election.

Source: `leadership.rs`, `claim` and `write_record`;
`bucket.rs`, `Guard::Absent` and `Guard::Match`.

### BC-9. The epoch increases and never decreases

A claim writes `previous.epoch + 1`. The epoch is the generation of the
leader.

### BC-10. A node may lead many objects

The ownership record is per object. A node can lead thousands of objects at
the same time. The node lease is per process.

## 3. Timeout laws

### BC-11. The node lease is the only timeout

There is no separate election timeout and no election round. A claim is allowed
when the record names no node, or the named node's lease has expired.

### BC-12. A claim does not wait for a timer

The claimant reads the named node's lease. If the lease is live, the claimant
routes. If the lease is dead, the claimant tries the conditional write. There
is no "wait N seconds and try again" election window.

### BC-13. A lost lease fences the node

A node that cannot keep its lease stops serving and exits. The supervisor
restarts it. Without a supervisor, the node stays down.

```rust
pub type Fence = Box<dyn FnOnce(String, Duration) + Send>;
```

Source: `src/workerd/server/cluster/keeper.rs:295`.

### BC-14. Clock skew is bounded by an early stop

The holder stops serving at `expires_ms - 2 * max_skew`. A peer considers the
node live until `expires_ms`. The gap covers clocks that differ.

Source: `logic/lease.rs`, `Timing::holds`.

## 4. Fence laws

### BC-15. The log key contains the epoch

`workerd`:

```text
do/<namespace>/<actor>/log/<session>/<end>
do/<namespace>/<actor>/snapshot/<session>/<frame>
```

`celld`:

```text
cells/<cell>/ltx/e<epoch>/
```

The session or epoch is part of the key. A write to one epoch cannot collide
with a write to another.

`<session>` is the epoch. `<end>` is the frame number after the last commit in
the batch. `<frame>` is the frame where the snapshot starts.

Source: `log.rs:16-26`, `docs/guarantees.md`.

### BC-16. A stale leader writes only its old epoch

A stale leader does not know the new epoch, and it cannot create one. Its
writes go to its old prefix. After the takeover, no reader selects that prefix.

### BC-17. A new epoch requires a conditional write on the record

A stale leader cannot bump the epoch. Its guard is its old version. The record
has changed, so the write fails.

### BC-18. The bucket does not enforce the epoch path

The log writes are unconditional PUTs. The bucket accepts any write to any key
that the credentials allow. The epoch fence is a protocol rule, not a storage
rule. The trust boundary is the bucket credential.

## 5. Durability and acknowledgement laws

### BC-19. A commit is acknowledged only after the proof and the check

`workerd`:

1. Upload the batch.
2. Re-read `leader.json`.
3. If it still names this node at this epoch, acknowledge.

```rust
let file = put(&replica, round, staged).await?;
if leadership.current_epoch(&ns, &actor).await? != Some(epoch) {
    return Err(Error::Replica(...));
}
```

Source: `leader.rs`, `push`.

`celld` does the same after a bucket proof or a fleet proof. It reads the
ownership record and releases the response only if the record still names the
node at that epoch.

Source: `docs/guarantees.md`, "The acknowledgement rule".

### BC-20. The acknowledgement is the client response

The acknowledgement is not a bucket object. It is the success response to the
client. The bucket proof is the batch. The check is the record read.

### BC-21. An acknowledged write is never lost

The batch is in the bucket, or in a follower's fsync, before the response.
A takeover restores at least that batch.

In `celld` fleet mode, the proof is every follower's disk. The node log
`log/<node>.json` records the session's log epoch and its follower set. A
write is acknowledged when every member holds its segment, or when the bucket
upload proves it first. A takeover seals the prior session before it restores,
so a stale owner cannot complete another fleet proof.

Source: `crates/celld/node_log.rs:1-20`, `docs/guarantees.md`,
"The takeover recovery gate".

### BC-22. An unacknowledged write may appear

A stale leader can write a batch or a snapshot to its old epoch before it
notices. It never acknowledges that write. The new leader may include it when
it restores the old epoch. The client saw no success, so the outcome is
unknown.

## 6. Recovery laws

### BC-23. A restore is the newest snapshot plus the batches after it

```text
newest snapshot in the session
+ every batch with a higher frame
```

Source: `log.rs`, `plan`, and the test
`a_plan_is_the_newest_snapshot_and_the_batches_past_it`.

### BC-24. A late snapshot before the restore may be included

The restore lists the session at takeover time. If the old leader wrote a
newer snapshot before that listing, the restore may select it. If it writes
after the restore, no one reads the old session again.

### BC-25. A takeover opens the next epoch with a snapshot

The new leader restores the `from` epoch, writes a frame-0 snapshot for the
new epoch, then appends batches under the new epoch.

Source: `leader.rs`, `take_over`.

```mermaid
sequenceDiagram
  participant A as Old leader
  participant B as New leader
  participant S as Bucket
  A->>S: log/6/40 batch
  A->>S: snapshot/6/40
  Note over A: lease lost
  B->>S: leader.json {node:B, epoch:7, from:6}
  B->>S: list snapshot/6, log/6
  B->>S: snapshot/7/0
  B->>S: log/7/1 batch
  A->>S: log/6/41 late write
  Note over B: ignores log/6 after restore
```

## 7. Efficiency laws

### BC-26. Coordination records are small and rare

The ownership record is written on a claim, release, or takeover. It is not
written per request.

### BC-27. The route cache removes the bucket read from the common path

A route holds the peer's node id and address. It is used while the peer is
listed live, or while the bucket is stalled. A route older than 5 seconds is
marked stale and refreshed in the background.

`stalled` means `list_err_seq > list_ok_seq`: the latest listing failed. The
route stands because no node can claim an object without the bucket. A dead
peer answers `NotHere`, and the caller reads the leader record again.

Source: `leadership.rs`, `ROUTE_REFRESH_MS`; `registry.rs`, `stalled`.

### BC-28. The log is append-only

Each batch and snapshot is a new key. No committed object is updated. A
snapshot replaces many batches during compaction.

### BC-29. Renewal bodies must differ

S3's ETag is a hash of the body. Two identical renewal bodies would produce the
same ETag. The node record has a `write` counter to make every body unique.

```rust
pub write: u64, // counts this process's writes of the record
```

Source: `registry.rs`, `NodeRecord`.

## 8. Limit laws

### BC-30. The bucket must support conditional writes and read-after-write

A store that accepts the conditional headers but ignores them can give one
object two leaders. Both systems test the store before serving.

Source: `docs/guarantees.md`, "The storage test";
`src/workerd/server/cluster/cluster.rs`, `check_conditional_writes`.

### BC-31. There is no exactly-once rule for unacknowledged writes

The system guarantees no lost acknowledged write. It does not guarantee that
an unacknowledged write is absent. A client must treat an unknown outcome as
unknown.

### BC-32. A commit watermark would need a write per acknowledgement

A per-object "last acknowledged frame" could exclude late writes from the old
epoch. It would need a conditional write on every acknowledgement, or a
storage-enforced epoch fence. The current design avoids that cost. A periodic
watermark leaves a window.

## The two implementations

The laws are the same. The names differ.

| Concept | workerd | celld |
|---|---|---|
| Membership record | `NodeRecord` | `NodeLeaseWire` |
| Ownership record | `LeaderRecord` | `OwnerWire` |
| Lease | 20 s, renew every 3 s | 10 s (`CELLD_TTL_MS`) |
| Log | Cap'n Proto SQLite page frames | LTX |
| Fleet-wide role | None; per-object leaders | A GC waker, by lease |
| Supervisor | External | External |

```rust
pub struct NodeRecord {
    pub node: String,
    pub address: String,
    pub expires_ms: u64,
    pub instance: u64,
    pub draining: bool,
    pub write: u64,
}
```

Source: `src/workerd/server/cluster/registry.rs`.

```rust
struct LeaderRecord {
    node: String,
    epoch: u64,
    from: u64,
}
```

Source: `src/workerd/server/cluster/leadership.rs`.

```rust
struct OwnerWire<'a> {
    node: &'a str,
    epoch: u64,
}
```

Source: `crates/celld/ownership_store.rs:21-26`.

```rust
pub const DEFAULT: Self = Self {
    lease_ms: 20_000,
    interval_ms: 3_000,
    renew_timeout_ms: 4_000,
    list_timeout_ms: 2_000,
    retry_ms: 1_000,
    max_skew_ms: 2_000,
    stall_ms: 60_000,
    ..
};
```

Source: `src/workerd/server/cluster/logic/lease.rs`, `Timing::DEFAULT`.

Celld's waker is a fleet-wide role for garbage collection. It is not the owner
of any cell:

```rust
pub async fn try_hold_waker(bucket: &Bucket, node: &str, now_ms: i64, ttl_ms: i64) -> bool {
    const KEY: &str = "wake/waker.json";
    ...
    bucket.put_cas(KEY, body(now_ms + ttl_ms), token.as_deref()).await
}
```

Source: `crates/celld/wake.rs:304`.

`token` is the ETag of `wake/waker.json` that the caller read before the CAS.
A tick is the garbage-collection tick; the waker lease is three ticks.

A cell's owner is in `cells/<cell>/own.json`. The waker does not own cells.

## The unacknowledged window

A stale leader can write its old epoch before it fences.

- `push` uploads a batch, then checks `current_epoch`.
- `compact` uploads a snapshot, then checks the in-memory epoch.
- The restore plan takes the newest snapshot in the session.

So a late snapshot or batch can be included if it lands before the new leader
lists the old session. The write was never acknowledged. The guarantee is
"no acknowledged write is lost", not "no unacknowledged write ever appears".

A commit watermark would close the window. There are three ways:

1. **A per-ack watermark write.** Exact. It adds one conditional write per
   acknowledgement and makes one small object a hot key.
2. **A storage-enforced epoch fence.** Every log write is conditional on the
   leadership record. Exact. It adds a conditional write per batch.
3. **A periodic watermark plus snapshot retention.** Approximate. It leaves the
   last interval open and needs an older snapshot at or before the watermark.

The current design chooses the cheaper path. It protects the new epoch and
accepts the old epoch's unacknowledged tail.

## The scope of the laws

The laws cover the coordination layer: who may write, what a write means, when
it is acknowledged, and how a new leader restores. They do not cover the Worker
runtime, the SQLite storage engine, or the application. Those have their own
guarantees.

| Law group | workerd source | celld source |
|---|---|---|
| Membership | `registry.rs`, `logic/lease.rs` | `ownership_store.rs`, `machine.rs` |
| Ownership | `leadership.rs` | `ownership_store.rs`, `logic/drain.rs` |
| Timeout and self-fence | `logic/lease.rs`, `keeper.rs` | `ownership_store.rs`, `docs/guarantees.md` |
| Fence | `log.rs`, `leader.rs` | `crates/ltx`, `docs/guarantees.md` |
| Acknowledgement | `leader.rs`, `client.rs` | `docs/guarantees.md` |
| Recovery | `leader.rs`, `log.rs` | `docs/guarantees.md` |

## The laws in one table

| Law | Statement |
|---|---|
| BC-1 | One lease record per node. |
| BC-2 | A peer is live while its lease is not expired. |
| BC-3 | A renewal is a conditional write on the previous version. |
| BC-4 | A node that cannot renew stops serving. |
| BC-5 | The listing is a cache, not the authority. |
| BC-6 | One object has one leader at a time. |
| BC-7 | The ownership record is the authority. |
| BC-8 | A claim is a conditional write. |
| BC-9 | The epoch increases and never decreases. |
| BC-10 | A node may lead many objects. |
| BC-11 | The node lease is the only timeout. |
| BC-12 | A claim does not wait for a timer. |
| BC-13 | A lost lease fences the node. |
| BC-14 | Clock skew is bounded by an early stop. |
| BC-15 | The log key contains the epoch. |
| BC-16 | A stale leader writes only its old epoch. |
| BC-17 | A new epoch requires a conditional write. |
| BC-18 | The bucket does not enforce the epoch path. |
| BC-19 | A commit is acknowledged after the proof and the check. |
| BC-20 | The acknowledgement is the client response. |
| BC-21 | An acknowledged write is never lost. |
| BC-22 | An unacknowledged write may appear. |
| BC-23 | A restore is the newest snapshot plus later batches. |
| BC-24 | A late snapshot before the restore may be included. |
| BC-25 | A takeover opens the next epoch with a snapshot. |
| BC-26 | Coordination records are small and rare. |
| BC-27 | The route cache removes the common bucket read. |
| BC-28 | The log is append-only. |
| BC-29 | Renewal bodies must differ. |
| BC-30 | The bucket must support conditional writes and read-after-write. |
| BC-31 | No exactly-once rule for unacknowledged writes. |
| BC-32 | A watermark needs a write per acknowledgement. |

## Aha

**Aha:** the entire coordination protocol fits in one sentence: a conditional
write picks one node, a lease is the timeout, an epoch is the fence, and an
acknowledgement is a response after a bucket proof. The bucket never runs an
election. The nodes never vote.

The second insight is the difference between the new epoch and the old epoch.
The new epoch is protected. The old epoch is history. The system accepts a
late write in history, as long as no client was told it succeeded. That is the
trade that makes the design cheap.

## Related documents

- [06-ownership-failure-and-rebalancing.md](06-ownership-failure-and-rebalancing.md):
  celld's ownership model in depth.
- [05-cell-storage-and-durability.md](05-cell-storage-and-durability.md):
  celld's LTX and proof model.
- [14-workerd-and-celld-s3-coordination.md](14-workerd-and-celld-s3-coordination.md):
  the overview of both systems.
- [11-resonate-s3-and-celld.md](11-resonate-s3-and-celld.md): the comparison
  with Resonate.
