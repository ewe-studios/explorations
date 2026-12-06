# Workerd and celld: the bucket as the coordination plane

This page explains how two implementations coordinate many server processes
without a control plane or a consensus service. The first is the new cluster
mode in `workerd`, the Cloudflare Workers runtime. The second is `celld`, the
self-hosted Workers platform.

The thesis is simple. The bucket is the shared memory. A small conditional
write is the only atomic operation. A lease is the timeout. An epoch is the
fence. A log is the durable state.

```mermaid
flowchart LR
  A["Node A lease<br/>nodes/A.json"] --> L["Leader record<br/>do/ns/actor/leader.json"]
  B["Node B lease<br/>nodes/B.json"] --> L
  L --> E["Epoch 6 log<br/>log/6/..."]
  E --> S["Snapshot<br/>snapshot/6/..."]
  L --> R["Route cache<br/>node + address"]
  R --> P["Peer HTTP"]
```

## 1. Two implementations, one pattern

`workerd` cluster mode runs several `workerd` server processes that share one
bucket:

```text
workerd --experimental --cluster-addr=<pod-ip>:7000 \
        --data-dir=/data
```

The bucket can be S3-compatible or Google Cloud Storage. The code lives in
`src/workerd/server/cluster/`.

`celld` runs several `celld` processes that share one bucket. The bucket can be
S3-compatible, Google Cloud Storage, or Azure Blob Storage. The code lives in
`crates/celld/`.

Both have the same rules:

- No serving control plane.
- No membership protocol beyond a lease record.
- No failure detector beyond the lease expiry.
- No consensus service.
- A conditional write decides the owner of one object.

Source: `src/workerd/server/cluster/lib.rs:5-11`,
`README.md`.

## 2. Identity: namespace, actor, cell

In `workerd`, the unit is one Durable Object instance:

```text
do/<namespace-hash>/<actor>/...
```

- `<namespace-hash>` is the first 16 bytes of a labelled SHA-256 of the
  Worker namespace, in base64url.
- `<actor>` is the Durable Object ID in hex.
- The path is the object's state.

Source: `src/workerd/server/cluster/lib.rs:170`, `object_prefix`.

In `celld`, the unit is one cell:

```text
cells/<cell>/...
```

A cell can be a Durable Object, a Key-Value namespace, a queue, a D1 database,
or another stateful service. Source: `README.md` at the celld repository root.

| Level | workerd | celld |
|---|---|---|
| Server process | A node | A node |
| Deployed program | A Worker namespace | A deployment |
| Stateful unit | A Durable Object (namespace, actor) | A cell |
| Owner | The node named in `leader.json` | The node named in `own.json` |

One script has many actors. One actor has one logical object. One object has
one leader at a time. One node can lead many objects.

## 3. The records

Both systems keep a small, fixed set of records in the bucket.

| Record | workerd | celld | Mutable? |
|---|---|---|---|
| Membership | `nodes/<node>.json` | `nodes/<node>.json` | Yes, conditional write |
| Ownership | `do/<ns>/<actor>/leader.json` | `cells/<cell>/own.json` | Yes, conditional write |
| Log | `do/<ns>/<actor>/log/<session>/<end>` | `cells/<cell>/ltx/e<epoch>/` | No, unique keys |
| Snapshot | `do/<ns>/<actor>/snapshot/<session>/<frame>` | LTX snapshots | No, unique keys |
| Messages | Not in the shipped cluster | `wake/`, `fleet/`, `telemetry/` | Some mutable |

`<session>` is the epoch. `<end>` is the frame number after the last commit in
the batch. `<frame>` is the frame where the snapshot starts. In `celld`, the
epoch is the `e<epoch>` part of the prefix, and the segment number orders the
objects inside it.

The ownership record is two fields in `celld`:

```rust
struct OwnerWire<'a> {
    node: &'a str,
    epoch: u64,
}
```

Source: `crates/celld/ownership_store.rs:21-26`.

The ownership record is three fields in `workerd`:

```rust
struct LeaderRecord {
    node: String,
    epoch: u64,
    from: u64,
}
```

Source: `src/workerd/server/cluster/leadership.rs`.

`from` is the epoch being recovered. A claim writes `epoch + 1` and keeps the
`from` of the record it replaces. The opening write sets `from = epoch`.

The sequence is:

```text
A opened:   {node: A, epoch: 6, from: 6}
B claims:   {node: B, epoch: 7, from: 6}   recover = 6
B opens:    {node: B, epoch: 7, from: 7}   recover = none
```

The rule exists for a claimant that dies during recovery. Suppose A claimed
epoch 6 from 5 and died before it opened 6. The record is
`{node: A, epoch: 6, from: 5}`. B's claim becomes
`{node: B, epoch: 7, from: 5}`, so B recovers epoch 5, not 6. Epoch 6 never
opened, so it has no state to recover.

Source: `leadership.rs`, `successor` and `open`.

`celld` has no `from` field. It builds an epoch chain from the `ltx/e<epoch>`
prefixes, from the newest epoch down to an epoch that opened with a whole
database snapshot. Source: `docs/guarantees.md`, "Epoch-chain
restore".

The membership record carries the address, the expiry, a process instance, a
draining flag, and a write counter:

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

Source: `src/workerd/server/cluster/registry.rs`, `NodeRecord`.

| Field | Meaning |
|---|---|
| `node` | The process identity: 16 random bytes, hex, new per start. |
| `address` | Where peers reach it, `host:port`. |
| `expires_ms` | The lease expiry. The node renews before it. |
| `instance` | A random value for this process. It separates a lost renewal from another writer's. |
| `draining` | The node is stopping and claims no new objects. |
| `write` | Counts this process's writes, so no two bodies are identical. |

`instance` is a random per-process value. On a failed renewal, the node reads
the record back. If `record.instance` is not its own, another process wrote the
record, and the node fences. The `write` counter makes every renewal body
distinct. S3's ETag is a hash of the body, so an identical body could reuse an
ETag; the counter prevents that.

## 4. Membership: the lease

Each node writes one lease record. A peer is live while the record has not
expired.

```text
{ "node": "...", "address": "host:port", "expires_ms": ..., "draining": false }
```

The `workerd` defaults:

| Value | Default |
|---|---|
| Lease | 20 seconds |
| Renewal interval | 3 seconds |
| Renewal request bound | 4 seconds |
| Listing bound | 2 seconds |
| Retry after a failed renewal | 1 second |
| Maximum clock skew | 2 seconds |
| Event-loop stall that fences the node | 60 seconds |

Source: `src/workerd/server/cluster/logic/lease.rs`, `Timing::DEFAULT`.

`celld` uses `CELLD_TTL_MS`, default 10 seconds.

`expires_ms` and `now_ms` are absolute wall-clock milliseconds. The holder uses
its own clock for its early stop. A peer uses its own clock to judge liveness.
The 2-second maximum skew bounds the difference between those clocks.

### The renewal is a conditional write

The first write uses `If-None-Match: *`. Every later write uses
`If-Match: <the previous ETag>`. If another writer replaced the record, the
write fails, and the node must stop serving.

### The listing is a cache

Each node periodically does this:

1. `LIST nodes/`.
2. Read each `nodes/<node>.json` record.
3. Replace its in-memory `listed` map.

Source: `src/workerd/server/cluster/registry.rs`, `peers_inner`.

Routing checks the map without a bucket read. If a node is missing from the
map, `Registry::live` reads that one record.

## 5. The request path

A request for one object follows this path:

1. Check the in-memory route cache for the object.
2. If the route's node is listed live, or the bucket listing is stalled, send
   the request to that peer.
3. Otherwise, read `leader.json`.
4. If it names a live peer, route to it and cache the route.
5. If it names this node, this node leads.
6. If it names no node, or the named node's lease is expired, try a conditional
   write:
   - absent record: `If-None-Match: *`,
   - present record: `If-Match: <ETag>` with `epoch + 1`.
7. One claimant wins. The others read the new record and route.

Source: `src/workerd/server/cluster/leadership.rs`, `claim` and
`acquire_or_route`.

The route cache holds the peer's node id and address. It is used while the
peer is listed live, or while the bucket is stalled. A route older than 5
seconds is marked stale, and the caller refreshes it in the background. It is
still used.

`stalled` means the latest listing failed (`list_err_seq > list_ok_seq`). The
route stands because no node can claim an object without the bucket. If the
cached peer is dead, it answers `NotHere`, which means "this node does not
serve the object." The caller reads the leader record and routes again.

There is no global leader. Each object has its own record. A node can lead
thousands of objects and route thousands more.

### One request, step by step

```mermaid
sequenceDiagram
  participant C as Client
  participant N as Node
  participant B as Bucket
  participant A as Leader
  C->>N: request object O
  N->>N: check route cache
  alt route is live
    N->>A: peer request
  else no route
    N->>B: read leader.json
    B-->>N: {node: A, epoch: 6}
    N->>A: peer request
  end
  A->>B: put log/6/...
  A->>B: read leader.json
  B-->>A: epoch 6
  A-->>N: result
  N-->>C: result
```

The claim reads the record and builds the guard:

```rust
let (previous, guard) = match self.bucket.get(&key).await? {
    None => (LeaderRecord::default(), Guard::Absent),
    Some((body, version)) => {
        let record: LeaderRecord = serde_json::from_slice(&body)?;
        // If a live peer leads, route to it instead.
        (record, Guard::Match(version))
    }
};
let record = previous.successor(me);
```

Source: `src/workerd/server/cluster/leadership.rs`, `claim`.

| Guard | HTTP condition | Meaning |
|---|---|---|
| `Absent` | `If-None-Match: *` | The object must not exist. |
| `Match(version)` | `If-Match: <ETag>` | The object must still be that version. |

The claim tries up to 8 times (`ATTEMPTS`). Each failure means another
claimant won. After 8, it returns `Error::Contended`.

An unknown write outcome is settled by reading the object back. If the object
holds the body that was sent, the write landed. If it holds another version
than the guarded one, the write was refused. `SETTLE_WRITES` is 3.

Source: `bucket.rs`, `put_if_settled`; `client.rs`, the `Sent::maybe_applied` field.

## 6. The leader path

The winning node opens the object at its epoch:

1. If `from` names an earlier epoch, restore that epoch.
2. Write a snapshot for the new epoch from the restored state.
3. Open the object's SQLite database.
4. Append batches under `log/<epoch>/...` as commits arrive.

In `workerd`, the log is a set of Cap'n Proto frames. Each frame holds the
SQLite pages that one transaction wrote. The files are gzipped.

Source: `src/workerd/server/cluster/capture.rs:1-20`,
`src/workerd/server/cluster/log.rs:16-26`.

In `celld`, the log is the Lite Transaction (LTX) format under
`cells/<cell>/ltx/e<epoch>/`.

### The acknowledgement

A commit is acknowledged only after two things happen:

1. The batch is in the bucket.
2. A re-read of `leader.json` still names this node at this epoch.

```rust
let file = put(&replica, round, staged).await?;
if leadership.current_epoch(&ns, &actor).await? != Some(epoch) {
    return Err(Error::Replica(...));
}
```

Source: `src/workerd/server/cluster/leader.rs`, `push`.

`celld` has the same rule. After a bucket proof, it reads the ownership record
and releases the client response only if the record still names the node at
that epoch. Source: `docs/guarantees.md`, "The acknowledgement
rule".

### One commit, step by step

1. SQLite writes frames to the database's WAL.
2. `capture.rs` cuts the WAL at the commit frame. One transaction becomes one
   `frames.capnp` frame on that database's lane.
3. The frames are merged into a batch, gzipped, and uploaded under
   `log/<session>/<end>`.
4. The leader reads `leader.json`.
5. If the record still names this node at this epoch, the commit is
   acknowledged.
6. The client receives success.

```rust
// capture.rs: one transaction becomes a frame with its pages
// log.rs: log/<session>/<end>, snapshot/<session>/<frame>
```

Source: `src/workerd/server/cluster/capture.rs:1-20`,
`src/workerd/server/cluster/log.rs:16-26`.

The leader also keeps the open SQLite database locally. The local database is
the materialized state that serves reads. The bucket holds the durable log.

`celld` adds a fleet proof. The owner sends each write to one or two follower
nodes, and each follower fsyncs it. The write is durable when the followers
hold it. The bucket upload happens afterwards. The output gate holds the
client response until a proof covers every write it can reveal.

Source: `docs/guarantees.md`, "The acknowledgement rule" and
"The ensemble needs two nodes".

### One takeover, step by step

1. Node B reads `leader.json` and sees that A's lease has expired.
2. B writes `{node: B, epoch: 7, from: 6}` with `If-Match`.
3. `led.recover` is `Some(6)`, because `from != epoch`.
4. B restores session 6:

```rust
let restored = crate::log::restore(&log, recover as u32, &spool).await;
```

5. `plan` selects the newest snapshot in session 6 and the batches after it.
6. B writes `snapshot/7/0` from the restored files.
7. B opens epoch 7 and writes `log/7/...`.

Source: `src/workerd/server/cluster/leader.rs`, `take_over`;
`src/workerd/server/cluster/log.rs`, `restore` and `plan`.

The new epoch starts with a snapshot of the state it inherited. Epoch 6 is not
rewritten. It stays in the bucket until compaction deletes it, after the new
snapshot covers it.

### The unacknowledged window

A stale leader can still write into its old epoch before it fences.

- `push` uploads a batch, then checks `current_epoch`.
- `compact` uploads a snapshot, then checks the in-memory epoch.

The upload happens before the check. So a batch or a snapshot can land in
session 6 after A lost leadership.

The new leader's `plan` takes the newest snapshot in session 6. If A's late
snapshot is present when B lists session 6, B can include it. B cannot tell
which leader wrote it.

Those writes were never acknowledged. The guarantee is:

> An acknowledged write is never lost.

It is not:

> An unacknowledged write never appears.

The client saw no success, so it must treat the outcome as unknown. A commit
watermark would close the window, but it would need a conditional write on
every acknowledgement. The current design avoids that cost. See
[15-s3-coordination-laws.md](15-s3-coordination-laws.md), BC-21, BC-22, BC-31,
and BC-32.

## 7. Failure and takeover

When a node cannot renew its lease, it fences itself. It stops serving and the
process exits. The supervisor restarts it.

The supervisor is external to the process:

- Kubernetes, in `samples/kubernetes/kubernetes.yaml`: three pods, a readiness
  probe on `/ready`, `terminationGracePeriodSeconds: 40`, a 20-second shutdown
  delay, and an 8-second stop timeout. The Deployment controller restarts a pod
  whose process exits.
- systemd, with `Restart=always`.
- Docker, with a restart policy such as `unless-stopped`.
- A test harness, which starts the binary again.

The supervisor must restart without an attempt limit. It should wait at least
one lease between attempts, so a node that keeps losing the bucket does not
spin.

A peer takes an object over when the recorded leader's lease has expired. It
writes the next epoch. It restores the previous epoch's log. It opens the new
epoch.

A planned handoff is different. The leader writes a released record: an empty
`node`, with the same epoch and `from`. The next claim increments the epoch.
A release does not wait for a lease expiry; a crash takeover does.

Source: `src/workerd/server/cluster/leadership.rs`, `release`;
`crates/celld/ownership_store.rs`, `release_owner`.

A stale leader can still write to its old epoch prefix. No one reads that
prefix after the takeover. It cannot write the new epoch, because it cannot
win the conditional write. It cannot acknowledge, because the leadership
record no longer names it.

The old leader's late writes may still be in the old epoch when the new leader
restores. They were never acknowledged. The guarantee is "no acknowledged
write is lost", not "no unacknowledged write ever appears". See
[15-s3-coordination-laws.md](15-s3-coordination-laws.md), BC-18 to BC-22.

### What the client sees

- **A request to a dead leader.** The peer connection fails, or the peer answers
  `NotHere`. The caller reads the leader record again and routes to the new
  leader. The client may retry.
- **A read during a takeover.** The new leader may still be restoring. The
  request waits or receives a not-ready answer. The client retries.
- **A write whose response is lost.** The write may have been acknowledged or
  not. The client sees an unknown outcome, the same as any network failure. It
  must retry with an idempotent operation or accept the ambiguity.
- **A draining node.** Readiness returns 503, so the load balancer stops sending
  new requests. The node hands its objects off and exits.

No client sees a partial write as success. The acknowledgement is the only
success signal, and it comes after the proof and the record check.

## 8. Efficiency

The coordination writes are small and rare.

- The leadership record is written only on a claim, release, or takeover. It
  is not written per request.
- The node lease is one small object per node, renewed every few seconds.
- The route cache removes the bucket read from the common request path.
- The log is append-only. Each batch is a new key. No object is updated.
- Snapshots are checkpoints. Compaction replaces many batches with one
  snapshot.
- Conditional writes use ETags, one round trip.
- The node record's `write` counter makes every renewal body distinct, so an
  S3 ETag cannot be reused by an identical body.

`celld` adds two costs for stronger durability:

- A fleet proof sends each write to one or two follower nodes, which fsync it.
  The write is acknowledged sooner than a bucket round trip.
- The node log holds acknowledged writes that are not yet in the per-cell
  prefix. A takeover recovers it.

Source: `docs/guarantees.md`.

### The two proofs

A durable write needs a proof before the client can see success.

| System | Proof | Check | Ack |
|---|---|---|---|
| workerd | The batch is in the bucket. | `leader.json` still names the node at the epoch. | The client response. |
| celld, bucket mode | The write is in the bucket. | The ownership record still names the node at the epoch. | The output gate releases the response. |
| celld, fleet mode | One or two followers fsync the write. | The ownership record check still runs for a bucket proof; a fleet proof uses the node log and the takeover seal. | The output gate releases the response. |

In workerd, the proof is always the bucket. In celld, the default is the fleet
proof: the owner sends the write to a follower, the follower fsyncs it, and the
write is durable sooner than a bucket round trip. The bucket upload happens
afterwards. A takeover seals the prior node-log session before it restores, so
a stale owner cannot complete another fleet proof.

Source: `docs/guarantees.md`, "The acknowledgement rule" and
"The takeover recovery gate".

### celld fleet mode

In fleet mode, the proof is not only the bucket. It is the follower ensemble.

- The node log is `log/<node>.json`. It is a compare-and-swap (CAS) record of
  the session's log epoch and its follower set. It is created before the first
  fleet-durable acknowledgement and never deleted.
- The owner sends each per-cell Level 0 (L0) LTX segment to one or two
  followers over signed peer HTTP.
- A write is acknowledged when every member holds its segment on disk, or when
  the bucket upload proves it first.
- A follower refuses an append at or below its persisted `sealed_to` epoch.
- On takeover, the recovery gate reads the dead owner's node log:
  - absent: the owner never acknowledged past the bucket;
  - sealed: recovery completed;
  - open or recovering: CAS the record to fence it, seal the reachable
    followers, upload their retained segments and bundles into the per-cell
    prefixes, and mark the record sealed.
- The seal is what stops a stale owner from completing another fleet proof.
  The successor seals the prior session before it restores.

Source: `crates/celld/node_log.rs:1-20`, `docs/guarantees.md`,
"The takeover recovery gate".

### The numbers

| Value | workerd | celld |
|---|---|---|
| Lease | 20 s | 10 s (`CELLD_TTL_MS`) |
| Renewal interval | 3 s | TTL / 3 |
| Renewal request bound | 4 s | — |
| Listing bound | 2 s | — |
| Retry after a failed renewal | 1 s | — |
| Maximum clock skew | 2 s | — |
| Holder stops before expiry | 4 s | — |
| Event-loop stall fence | 60 s | — |
| Route refresh hint | 5 s | — |
| Claim attempts | 8 | — |
| Unknown-write settle attempts | 3 | — |
| Waker lease (GC) | — | 3 ticks |

A typical request reads no bucket object. The route cache serves it. A typical
commit writes one batch. The coordination records change only on a claim,
release, renewal, or takeover.

## 9. Comparison

| | workerd cluster | celld |
|---|---|---|
| Unit | Durable Object `(namespace, actor)` | Cell |
| Ownership record | `leader.json` `{node, epoch, from}` | `own.json` `{node, epoch}` |
| Lease | 20s, renew 3s, skew margin 4s | `CELLD_TTL_MS`, default 10s |
| Log | Cap'n Proto SQLite page frames | LTX |
| Acknowledgement | Bucket batch + leadership re-read | Bucket or fleet proof + ownership re-read |
| Fleet-wide role | None; per-object leaders | A garbage-collection waker, by lease |
| Supervisor | External | External |
| Strongest guarantee | No acknowledged write lost | No acknowledged write lost (RPO=0) |

## 10. Aha

**Aha:** the bucket is not a database with a lock. It is shared memory with
one atomic operation: the conditional write. Every other rule follows from
that. The lease makes liveness a value with an expiry. The epoch makes a
takeover a new namespace for writes. The log makes the state append-only. The
acknowledgement is a response, not a bucket object.

The second insight is that the system chooses availability and at-least-once
semantics for unacknowledged writes. It does not try to make the old epoch
forget a late write. It makes the new epoch safe, and it never tells a client
that an unproven write succeeded.

## Related documents

- [06-ownership-failure-and-rebalancing.md](06-ownership-failure-and-rebalancing.md):
  celld's lease, ownership record, takeover, and handoff.
- [05-cell-storage-and-durability.md](05-cell-storage-and-durability.md):
  celld's LTX, epochs, proofs, and restore.
- [11-resonate-s3-and-celld.md](11-resonate-s3-and-celld.md): the storage
  comparison with Resonate.
- [15-s3-coordination-laws.md](15-s3-coordination-laws.md): the numbered laws
  for both systems.
